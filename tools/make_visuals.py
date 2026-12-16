"""Regenerate every chart in the portfolio from the CSVs. Usage: python tools/make_visuals.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from metrics import ROOT, _csv, all_metrics

INK, MUTED, GRID = "#E8ECF4", "#8A94A8", "#232B3D"
BG, PANEL = "#0B0F1A", "#121829"
C1, C2, C3, C4 = "#5B8CFF", "#22D3A6", "#FFB547", "#FF6B8B"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": PANEL, "savefig.facecolor": BG,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.grid": True, "axes.axisbelow": True, "grid.color": GRID,
    "grid.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
    "font.size": 10, "axes.titleweight": "bold", "axes.titlesize": 12, "axes.titlelocation": "left",
})
M = all_metrics()


def save(fig, project, name):
    out = ROOT / project / "visuals"
    out.mkdir(exist_ok=True)
    fig.savefig(out / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def cr(x):  # rupees -> crore/lakh label
    return f"₹{x/1e7:.2f}Cr" if x >= 1e7 else f"₹{x/1e5:.1f}L"


def regional():
    r = pd.DataFrame(M["regional_sales"]["regions"]).T.sort_values("attainment")
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
    ax[0].barh(r.index, r.attainment, color=C1)
    ax[0].axvline(100, color=C4, ls="--", lw=1)
    for i, v in enumerate(r.attainment):
        ax[0].text(v + 0.4, i, f"{v:.1f}%", va="center", color=INK)
    ax[0].set_title("Target attainment by region"); ax[0].set_xlim(90, 130)
    ax[1].bar(r.index, r.discount, color=C3)
    ax[1].axhline(M["regional_sales"]["avg_discount"], color=C2, ls="--", lw=1,
                  label=f'national avg {M["regional_sales"]["avg_discount"]:.2f}%')
    ax[1].set_title("Average discount by region (%)"); ax[1].legend(frameon=False)
    save(fig, "01_Regional_Sales_Analysis", "regional_performance.png")


def budget():
    d = pd.Series(M["budget"]["dept_variance_pct"]).sort_values()
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.barh(d.index, d.values, color=
            [C2 if v < 0 else (C4 if v > 5 else C3) for v in d.values])
    for i, v in enumerate(d.values):
        ax.text(v + (0.1 if v >= 0 else -0.1), i, f"{v:+.1f}%", va="center",
                ha="left" if v >= 0 else "right", color=INK)
    ax.axvline(0, color=MUTED, lw=1)
    ax.set_title("Budget variance by department (actual vs budget)")
    ax.set_xlim(-3, 7.5)
    save(fig, "02_Budget_vs_Actuals", "dept_variance.png")


def leakage():
    L = M["leakage"]
    d = _csv("03_Revenue_Leakage_Analysis", "leakage_data.csv")
    # KPI dashboard
    fig, ax = plt.subplots(1, 4, figsize=(12, 2.6)); fig.subplots_adjust(wspace=.15)
    kp = [("Total lost", cr(L["total_lost"]), C4), ("Recovered", cr(L["recovered"]), C2),
          ("Net leakage", cr(L["net_leakage"]), C3), ("Recovery rate", f'{L["recovery_rate"]:.1f}%', C1)]
    for a, (k, v, c) in zip(ax, kp):
        a.set_facecolor(PANEL); a.set_xticks([]); a.set_yticks([]); a.grid(False)
        for s in a.spines.values(): s.set_color(c); s.set_linewidth(1.2)
        a.text(.5, .58, v, ha="center", va="center", fontsize=22, color=c, fontweight="bold")
        a.text(.5, .22, k, ha="center", va="center", fontsize=10, color=MUTED)
    save(fig, "03_Revenue_Leakage_Analysis", "kpi_dashboard.png")
    # by type
    t = pd.DataFrame(L["by_type"]).T.sort_values("lost")
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.barh(t.index, t.lost / 1e5, color=C1)
    for i, (lost, rate) in enumerate(zip(t.lost, t.rate)):
        ax.text(lost / 1e5 + 1, i, f"₹{lost/1e5:.1f}L · {rate:.0f}% recovered", va="center", color=INK)
    ax.set_xlim(0, t.lost.max() / 1e5 * 1.45)
    ax.set_title("Leakage by root cause (₹ lakh) and recovery rate")
    save(fig, "03_Revenue_Leakage_Analysis", "leakage_by_type.png")
    # monthly
    d["m"] = pd.to_datetime(d.date).dt.to_period("M").astype(str)
    m = d.groupby("m").agg(lost=("amount_lost", "sum"), rec=("recovery_amount", "sum"))
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(m.index, m.lost / 1e5, color=C4, marker="o", label="Lost")
    ax.plot(m.index, m.rec / 1e5, color=C2, marker="o", label="Recovered")
    ax.set_title("Monthly leakage vs recovery (₹ lakh)"); ax.legend(frameon=False)
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    save(fig, "03_Revenue_Leakage_Analysis", "monthly_trend.png")


def rfm():
    s = pd.DataFrame(M["rfm"]["segments"]).T.sort_values("rev_share")
    fig, ax = plt.subplots(figsize=(10, 4.6))
    y = np.arange(len(s)); h = .38
    ax.barh(y + h / 2, s.cust_share, h, color=C1, label="% of customers")
    ax.barh(y - h / 2, s.rev_share, h, color=C2, label="% of revenue")
    ax.set_yticks(y); ax.set_yticklabels(s.index)
    ax.set_title("RFM segments: customer share vs revenue share"); ax.legend(frameon=False)
    save(fig, "04_RFM_Segmentation", "rfm_segmentation.png")


def forecast():
    F = M["forecast"]
    d = _csv("05_Sales_Forecasting", "monthly_revenue.csv"); d["month"] = pd.to_datetime(d.month)
    f = pd.read_csv(ROOT / "05_Sales_Forecasting" / "report" / "6month_forecast.csv")
    f["Month"] = pd.to_datetime(f.Month)
    fig, ax = plt.subplots(figsize=(11, 4.4))
    ax.plot(d.month, d.revenue / 1e5, color=C1, label="Actual")
    ax.plot(d.month, d.revenue.rolling(3).mean() / 1e5, color=C3, lw=1.2, label="3-mo avg")
    ax.plot(f.Month, f.Seasonal_Adj_Forecast / 1e5, color=C2, marker="o", label="Forecast")
    ax.fill_between(f.Month, f.Lower_Bound / 1e5, f.Upper_Bound / 1e5, color=C2, alpha=.18)
    ax.set_title(f'Revenue and 6-month forecast ({cr(F["forecast_6m"])} total, ₹ lakh/month)')
    ax.legend(frameon=False)
    save(fig, "05_Sales_Forecasting", "forecast_chart.png")
    s = pd.Series(F["seasonality"])
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(s.index, s.values, color=[C2 if v == s.max() else (C4 if v == s.min() else C1) for v in s.values])
    ax.axhline(1, color=MUTED, ls="--", lw=1)
    ax.set_ylim(.7, 1.25); ax.set_title(f'Seasonality index (peak {F["peak_month"]}, trough {F["trough_month"]})')
    save(fig, "05_Sales_Forecasting", "seasonality_index.png")


if __name__ == "__main__":
    for fn in (regional, budget, leakage, rfm, forecast):
        fn()
    print("charts regenerated")
