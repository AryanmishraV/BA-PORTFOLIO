"""Build docs/index.html (GitHub Pages) from the verified metrics. Usage: python tools/build_site.py"""
import json, shutil
from metrics import ROOT, all_metrics

DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
CHARTS = {
    "regional": "01_Regional_Sales_Analysis/visuals/regional_performance.png",
    "budget": "02_Budget_vs_Actuals/visuals/dept_variance.png",
    "leakage": "03_Revenue_Leakage_Analysis/visuals/leakage_by_type.png",
    "rfm": "04_RFM_Segmentation/visuals/rfm_segmentation.png",
    "forecast": "05_Sales_Forecasting/visuals/forecast_chart.png",
}


def cr(x):
    return f"₹{x/1e7:.2f}Cr" if x >= 1e7 else f"₹{x/1e5:.1f}L"


def main():
    M = all_metrics()
    ASSETS.mkdir(parents=True, exist_ok=True)
    for key, rel in CHARTS.items():
        shutil.copy(ROOT / rel, ASSETS / f"{key}.png")
    r, b, l, f, q = M["regional_sales"], M["budget"], M["leakage"], M["forecast"], M["rfm"]
    cards = [
        dict(n="01", key="regional", title="Regional Sales Performance", tag="KPI tracking · target attainment",
             stat=f'{r["attainment"]:.0f}%', statlabel="of target achieved",
             points=[f'Every region beat target; {r["worst_region"]} was lowest at {r["regions"][r["worst_region"]]["attainment"]:.1f}%, {r["best_region"]} highest at {r["regions"][r["best_region"]]["attainment"]:.1f}%',
                     f'Top 2 products ({" + ".join(r["top2_products"])}) bring {r["top2_product_share"]:.0f}% of revenue',
                     f'Return rate is {r["return_rate_high_discount"]:.1f}% on high-discount orders vs {r["return_rate_low_discount"]:.1f}% on low-discount ones'],
             link="01_Regional_Sales_Analysis"),
        dict(n="02", key="budget", title="Budget vs Actuals Variance", tag="variance analysis · risk flags",
             stat=f'{b["overall_variance_pct"]:+.1f}%', statlabel="overall overspend",
             points=[f'{b["over_budget_departments"]} of {b["departments"]} departments overspent; {b["worst_department"]} worst at {b["worst_department_pct"]:+.1f}%',
                     f'{b["high_risk_lines"]} of {b["lines"]} budget lines ({b["high_risk_line_share"]:.0f}%) ran over 10%',
                     f'Q1 was the worst quarter ({b["quarter_variance_pct"][1]:+.1f}%), not Q4 ({b["quarter_variance_pct"][4]:+.1f}%)'],
             link="02_Budget_vs_Actuals"),
        dict(n="03", key="leakage", title="Revenue Leakage & Root Cause", tag="root cause · recovery tracking",
             stat=f'{l["recovery_rate"]:.1f}%', statlabel="of leakage recovered",
             points=[f'{cr(l["total_lost"])} lost across {l["incidents"]:,} incidents; {cr(l["net_leakage"])} still unrecovered',
                     f'{l["top_type"]} is the biggest cause ({l["top_type_share"]:.0f}% of loss)',
                     f'Lowest recovery: {l["lowest_recovery_type"]} ({l["lowest_recovery_rate"]:.1f}%); best: {l["highest_recovery_type"]} ({l["highest_recovery_rate"]:.1f}%)'],
             link="03_Revenue_Leakage_Analysis"),
        dict(n="04", key="rfm", title="Customer RFM Segmentation", tag="segmentation · churn risk",
             stat=f'{q["at_risk_revenue_share"]:.0f}%', statlabel="of revenue sits with at-risk customers",
             points=[f'Champions are {q["champions_customer_share"]:.1f}% of customers but {q["champions_revenue_share"]:.1f}% of revenue',
                     f'{q["at_risk_customers"]} high-value customers are slipping away ({cr(q["at_risk_revenue"])})',
                     f'{q["segments"]["Needs Attention"]["customers"]} more sit in Needs Attention'],
             link="04_RFM_Segmentation"),
        dict(n="05", key="forecast", title="Sales Forecasting & Seasonality", tag="trend · seasonality · forecast",
             stat=f'{f["cagr_2022_2024"]:.1f}%', statlabel="annual growth, 2022–24",
             points=[f'Peak month {f["peak_month"]} (index {f["peak_index"]:.2f}); trough {f["trough_month"]} ({f["trough_index"]:.2f})',
                     f'6-month forecast: {cr(f["forecast_6m"])}, trend +{f["slope_per_month"]:,.0f} per month',
                     "Linear trend × seasonal index; ±7% band is a rule of thumb, not a statistical interval"],
             link="05_Sales_Forecasting"),
    ]
    payload = dict(cards=cards, seasonality=f["seasonality"], peak=f["peak_month"], trough=f["trough_month"])
    tpl = (DOCS / "index.template.html").read_text(encoding="utf-8")
    (DOCS / "index.html").write_text(tpl.replace("/*__DATA__*/null", json.dumps(payload, ensure_ascii=False)),
                                     encoding="utf-8")
    print("docs/index.html built")


if __name__ == "__main__":
    main()
