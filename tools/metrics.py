"""Single source of truth for every number quoted in the READMEs and the landing page.

Run `python tools/metrics.py` to print them; `python tools/build_site.py` embeds them
into docs/index.html. If a README number disagrees with this output, the README is wrong.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def _csv(project: str, name: str) -> pd.DataFrame:
    return pd.read_csv(ROOT / project / "data" / name)


def regional_sales() -> dict:
    d = _csv("01_Regional_Sales_Analysis", "sales_data.csv")
    reg = d.groupby("region").agg(revenue=("revenue", "sum"), target=("target", "sum"),
                                  discount=("discount_pct", "mean"), returns=("returns", "sum"))
    reg["attainment"] = reg.revenue / reg.target * 100
    reg["return_rate"] = reg.returns / reg.revenue * 100
    prod = d.groupby("product").revenue.sum().sort_values(ascending=False)
    d["band"] = pd.qcut(d.discount_pct, 2, labels=["low", "high"])
    band = d.groupby("band", observed=True).apply(
        lambda g: (g.returns.sum() / g.revenue.sum()) * 100, include_groups=False)
    rep = d.groupby("sales_rep").revenue.sum().sort_values(ascending=False)
    return {
        "revenue": float(d.revenue.sum()), "target": float(d.target.sum()),
        "attainment": float(d.revenue.sum() / d.target.sum() * 100),
        "avg_discount": float(d.discount_pct.mean()),
        "regions": {r: {k: round(float(v), 2) for k, v in row.items()} for r, row in reg.iterrows()},
        "best_region": reg.attainment.idxmax(), "worst_region": reg.attainment.idxmin(),
        "top2_product_share": float(prod.head(2).sum() / prod.sum() * 100),
        "top2_products": list(prod.head(2).index),
        "return_rate_low_discount": float(band["low"]), "return_rate_high_discount": float(band["high"]),
        "top_rep": rep.index[0], "top_rep_share": float(rep.iloc[0] / rep.sum() * 100),
    }


def budget_vs_actuals() -> dict:
    d = _csv("02_Budget_vs_Actuals", "budget_actuals.csv")
    dept = d.groupby("department").agg(budget=("budget", "sum"), actual=("actual", "sum"))
    dept["variance"] = dept.actual - dept.budget
    dept["variance_pct"] = dept.variance / dept.budget * 100
    d["quarter"] = pd.to_datetime(d.month).dt.quarter
    q = d.groupby("quarter").apply(lambda g: (g.actual.sum() / g.budget.sum() - 1) * 100,
                                   include_groups=False)
    d["line_var_pct"] = (d.actual - d.budget) / d.budget * 100
    cat = d.groupby("category").apply(lambda g: g.actual.sum() - g.budget.sum(), include_groups=False)
    return {
        "departments": int(dept.shape[0]),
        "over_budget_departments": int((dept.variance > 0).sum()),
        "total_budget": float(dept.budget.sum()), "total_actual": float(dept.actual.sum()),
        "overall_variance_pct": float(dept.variance.sum() / dept.budget.sum() * 100),
        "worst_department": dept.variance_pct.idxmax(),
        "worst_department_pct": float(dept.variance_pct.max()),
        "largest_abs_overspend": dept.variance.idxmax(),
        "high_risk_lines": int((d.line_var_pct > 10).sum()), "lines": int(len(d)),
        "high_risk_line_share": float((d.line_var_pct > 10).mean() * 100),
        "quarter_variance_pct": {int(k): round(float(v), 2) for k, v in q.items()},
        "worst_category": cat.idxmax(), "worst_category_amount": float(cat.max()),
        "worst_category_share_of_net": float(cat.max() / (d.actual.sum() - d.budget.sum()) * 100),
        "net_overspend": float(d.actual.sum() - d.budget.sum()),
        "lines_over_20": int((d.line_var_pct > 20).sum()),
        "dept_variance_pct": {k: round(float(v), 2) for k, v in dept.variance_pct.items()},
    }


def revenue_leakage() -> dict:
    d = _csv("03_Revenue_Leakage_Analysis", "leakage_data.csv")
    t = d.groupby("leakage_type").agg(lost=("amount_lost", "sum"), rec=("recovery_amount", "sum"),
                                      n=("amount_lost", "count"))
    t["rate"] = t.rec / t.lost * 100
    t["share"] = t.lost / t.lost.sum() * 100
    t["net"] = t.lost - t.rec
    m = d.groupby("detected_by").agg(lost=("amount_lost", "sum"), rec=("recovery_amount", "sum"))
    m["rate"] = m.rec / m.lost * 100
    return {
        "incidents": int(len(d)), "total_lost": float(d.amount_lost.sum()),
        "recovered": float(d.recovery_amount.sum()),
        "net_leakage": float(d.amount_lost.sum() - d.recovery_amount.sum()),
        "recovery_rate": float(d.recovery_amount.sum() / d.amount_lost.sum() * 100),
        "top_type": t.share.idxmax(), "top_type_share": float(t.share.max()),
        "lowest_recovery_type": t.rate.idxmin(), "lowest_recovery_rate": float(t.rate.min()),
        "highest_recovery_type": t.rate.idxmax(), "highest_recovery_rate": float(t.rate.max()),
        "largest_net_loss_type": t.net.idxmax(), "largest_net_loss": float(t.net.max()),
        "by_type": {k: {"lost": round(float(r.lost)), "rate": round(float(r.rate), 1),
                        "share": round(float(r.share), 1)} for k, r in t.iterrows()},
        "detection_recovery_rate": {k: round(float(v), 1) for k, v in m.rate.items()},
        "best_detection": m.rate.idxmax(), "worst_detection": m.rate.idxmin(),
    }


def rfm() -> dict:
    s = pd.read_csv(ROOT / "04_RFM_Segmentation" / "report" / "rfm_scored_customers.csv")
    seg = s.groupby("Segment").agg(n=("customer_id", "count"), rev=("monetary_value", "sum"))
    seg["cust_share"] = seg.n / seg.n.sum() * 100
    seg["rev_share"] = seg.rev / seg.rev.sum() * 100
    risk = s[s.Segment.isin(["At Risk - High Value", "Cannot Lose Them"])]
    return {
        "customers": int(len(s)), "revenue": float(s.monetary_value.sum()),
        "segments": {k: {"customers": int(r.n), "cust_share": round(float(r.cust_share), 1),
                         "rev_share": round(float(r.rev_share), 1)} for k, r in seg.iterrows()},
        "champions_customer_share": float(seg.loc["Champions", "cust_share"]),
        "champions_revenue_share": float(seg.loc["Champions", "rev_share"]),
        "high_value_at_risk_recency_days": float(s[s.Segment == "At Risk - High Value"].recency_days.mean()),
        "at_risk_customers": int(len(risk)), "at_risk_revenue": float(risk.monetary_value.sum()),
        "at_risk_revenue_share": float(risk.monetary_value.sum() / s.monetary_value.sum() * 100),
    }


def forecasting() -> dict:
    d = _csv("05_Sales_Forecasting", "monthly_revenue.csv")
    d["month"] = pd.to_datetime(d.month)
    yearly = d.groupby("year").revenue.sum()
    season = (d.groupby("month_num").revenue.mean() / d.revenue.mean())
    slope, intercept = np.polyfit(np.arange(len(d)), d.revenue, 1)
    f = pd.read_csv(ROOT / "05_Sales_Forecasting" / "report" / "6month_forecast.csv")
    names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return {
        "yearly_revenue": {int(k): float(v) for k, v in yearly.items()},
        "yoy_2023": float((yearly[2023] / yearly[2022] - 1) * 100),
        "yoy_2024": float((yearly[2024] / yearly[2023] - 1) * 100),
        "cagr_2022_2024": float(((yearly[2024] / yearly[2022]) ** 0.5 - 1) * 100),
        "peak_month": names[int(season.idxmax()) - 1], "peak_index": float(season.max()),
        "trough_month": names[int(season.idxmin()) - 1], "trough_index": float(season.min()),
        "seasonality": {names[int(k) - 1]: round(float(v), 3) for k, v in season.items()},
        "slope_per_month": float(slope),
        "trend_r2": float(np.corrcoef(np.arange(len(d)), d.revenue)[0, 1] ** 2),
        "forecast_6m": float(f.Seasonal_Adj_Forecast.sum()),
        "forecast_months": f.Month.tolist(),
        "forecast_values": [float(x) for x in f.Seasonal_Adj_Forecast],
        "avg_win_rate": float(d.win_rate_pct.mean()),
    }


def all_metrics() -> dict:
    return {"regional_sales": regional_sales(), "budget": budget_vs_actuals(),
            "leakage": revenue_leakage(), "rfm": rfm(), "forecast": forecasting()}


if __name__ == "__main__":
    import json
    print(json.dumps(all_metrics(), indent=2, default=str))
