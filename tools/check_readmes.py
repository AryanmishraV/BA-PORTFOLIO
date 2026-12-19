"""Fail if a README quotes a headline number that the data no longer supports. Run in CI."""
import sys
from metrics import ROOT, all_metrics

M = all_metrics()
r, b, l, q, f = M["regional_sales"], M["budget"], M["leakage"], M["rfm"], M["forecast"]
CHECKS = {
    "01_Regional_Sales_Analysis": [f"{r['attainment']:.1f}%", f"{r['top2_product_share']:.1f}%", f"{r['avg_discount']:.2f}%"],
    "02_Budget_vs_Actuals": [f"{b['overall_variance_pct']:+.1f}%", f"{b['high_risk_lines']} of {b['lines']}", f"{b['worst_department_pct']:+.1f}%"],
    "03_Revenue_Leakage_Analysis": [f"{l['recovery_rate']:.1f}%", f"{l['incidents']:,}", f"{l['top_type_share']:.1f}%"],
    "04_RFM_Segmentation": [f"{q['champions_customer_share']:.1f}%", f"{q['champions_revenue_share']:.1f}%", f"{q['at_risk_customers']}"],
    "05_Sales_Forecasting": [f"{f['cagr_2022_2024']:.1f}%", f"{f['peak_index']:.3f}", f"{f['slope_per_month']:,.0f}"],
}
bad = 0
for proj, needles in CHECKS.items():
    text = (ROOT / proj / "README.md").read_text(encoding="utf-8")
    for n in needles:
        if n not in text:
            print(f"MISSING in {proj}/README.md: {n}")
            bad += 1
print("READMEs match data" if not bad else f"{bad} mismatch(es)")
sys.exit(1 if bad else 0)
