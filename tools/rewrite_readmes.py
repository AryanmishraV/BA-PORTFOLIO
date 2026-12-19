"""One-off helper that replaced the hand-written insight blocks with computed ones.
Kept so the wording stays reproducible: python tools/rewrite_readmes.py"""
import re
from metrics import ROOT, all_metrics

M = all_metrics()
r, b, l, q, f = M["regional_sales"], M["budget"], M["leakage"], M["rfm"], M["forecast"]
cr = lambda x: f"₹{x/1e7:.2f}Cr" if x >= 1e7 else f"₹{x/1e5:.1f}L"
reg = r["regions"]

BLOCKS = {
"01_Regional_Sales_Analysis": f"""## 📈 Key Insights

- All five regions beat target: overall attainment is **{r['attainment']:.1f}%**. {r['worst_region']} is lowest at {reg[r['worst_region']]['attainment']:.1f}% and {r['best_region']} highest at {reg[r['best_region']]['attainment']:.1f}%.
- Discounting is fairly even: the national average is **{r['avg_discount']:.2f}%**, and the highest region (East, {reg['East']['discount']:.2f}%) is under 1pp above it.
- The top 2 products ({r['top2_products'][0]} and {r['top2_products'][1]}) bring **{r['top2_product_share']:.1f}%** of revenue.
- Orders in the high-discount half have a **{r['return_rate_high_discount']:.2f}%** return rate against **{r['return_rate_low_discount']:.2f}%** in the low-discount half. This is a small gap, and there is no cost column, so margin is not analysed.

## 💡 Recommendations

- Track attainment monthly at rep level. The best rep ({r['top_rep']}) contributes only {r['top_rep_share']:.1f}% of revenue, so performance is broad rather than concentrated.
- Review whether the East discount level (highest) buys extra volume.
- Test the return-rate gap on a longer history before changing discount rules.
""",
"02_Budget_vs_Actuals": f"""## 📈 Key Insights

- Spend ran **{b['overall_variance_pct']:+.1f}%** over budget overall ({cr(b['total_actual'])} actual against {cr(b['total_budget'])} budget).
- **{b['over_budget_departments']} of {b['departments']} departments** overspent. {b['worst_department']} is worst at **{b['worst_department_pct']:+.1f}%**; Finance is the only department under budget ({b['dept_variance_pct']['Finance']:+.1f}%).
- At line level, **{b['high_risk_lines']} of {b['lines']} budget lines ({b['high_risk_line_share']:.0f}%)** ran more than 10% over, even though department totals look mild. Departments hide the overruns.
- Q1 was the worst quarter ({b['quarter_variance_pct'][1]:+.1f}%) and Q4 the best ({b['quarter_variance_pct'][4]:+.1f}%). There is no Q4 overspend pattern in this data.
- {b['worst_category']} accounts for {cr(b['worst_category_amount'])}, about {b['worst_category_share_of_net']:.0f}% of the net overspend of {cr(b['net_overspend'])}.
- **{b['lines_over_20']} lines** are more than 20% over budget.

## 💡 Recommendations

- Report variance by budget line, not only by department, since 35% of lines breach 10%.
- Review lines more than 20% over budget every month.
- Add a pre-approval step for lines trending past 10% over.
- Review {b['worst_category']} and Marketing budgets first.
""",
"03_Revenue_Leakage_Analysis": f"""## 📈 Key Insights

- **Total leakage:** {cr(l['total_lost'])} across {l['incidents']:,} incidents in FY2024. **{cr(l['recovered'])}** was recovered, leaving **{cr(l['net_leakage'])}** net.
- **Recovery rate: {l['recovery_rate']:.1f}%.** The lowest is {l['lowest_recovery_type']} ({l['lowest_recovery_rate']:.1f}%) and the highest is {l['highest_recovery_type']} ({l['highest_recovery_rate']:.1f}%).
- **Top root cause:** {l['top_type']}, at {l['top_type_share']:.1f}% of the value lost. It is also the largest unrecovered amount ({cr(l['largest_net_loss'])}).
- **Detection method:** recovery is best when the leak is found through a {l['best_detection']} ({l['detection_recovery_rate'][l['best_detection']]:.1f}%) and weakest through {l['worst_detection']} ({l['detection_recovery_rate'][l['worst_detection']]:.1f}%). Audit ({l['detection_recovery_rate']['Audit']:.1f}%) and System Flag ({l['detection_recovery_rate']['System Flag']:.1f}%) are within 1.5pp of each other.

## 💡 Recommendations

- Start with {l['top_type']}: biggest value and the biggest unrecovered amount.
- Fix {l['lowest_recovery_type']} recovery, the weakest by rate.
- Find out why complaint-detected leaks recover better, then copy that process to the other channels.
- Add alerts for single incidents above ₹50K.
""",
"04_RFM_Segmentation": f"""## 📈 Key Insights

- Champions are **{q['champions_customer_share']:.1f}%** of customers but **{q['champions_revenue_share']:.1f}%** of revenue, about twice their share.
- **{q['at_risk_customers']} high-value customers are at risk** (At Risk - High Value and Cannot Lose Them). They hold **{cr(q['at_risk_revenue'])}**, or **{q['at_risk_revenue_share']:.1f}%** of revenue. The high-value at-risk group has gone **{q['high_value_at_risk_recency_days']:.0f} days** without a purchase on average.
- {q['segments']['Needs Attention']['customers']} more customers sit in Needs Attention, with {q['segments']['Needs Attention']['rev_share']:.1f}% of revenue.
- Only {q['segments']['New Customers']['customers']} customers qualify as New Customers, so the new-customer segment is too small to act on.

## 💡 Recommendations

- Reactivate the {q['at_risk_customers']} at-risk customers first, ranked by monetary value (`report/at_risk_customers.csv`).
- Keep Champions on a retention programme.
- Use low-cost email for Hibernating customers to test responsiveness before writing them off.
""",
"05_Sales_Forecasting": f"""## 📈 Key Insights

- Revenue grew **{f['yoy_2023']:.1f}%** in 2023 and **{f['yoy_2024']:.1f}%** in 2024, a **{f['cagr_2022_2024']:.1f}%** annual rate. Yearly totals: {cr(f['yearly_revenue'][2022])}, {cr(f['yearly_revenue'][2023])}, {cr(f['yearly_revenue'][2024])}.
- **Peak:** {f['peak_month']} (seasonality index {f['peak_index']:.3f}). **Trough:** {f['trough_month']} ({f['trough_index']:.3f}).
- **6-month forecast (Jan–Jun 2025):** {cr(f['forecast_6m'])}, from a linear trend of +₹{f['slope_per_month']:,.0f} per month, multiplied by each month's seasonal index.
- **Fit:** the linear trend alone explains little of the variation (R² = {f['trend_r2']:.2f}), so seasonality carries the forecast.
- The ±7% forecast band is a fixed rule of thumb, not a statistical prediction interval.

## 💡 Recommendations

- Build inventory and staffing ahead of the April–August high season (May–July is the peak).
- Plan promotions for the low season (November to February).
- Treat the forecast as a planning baseline, not a precise target, and back-test it before using it in budgets.
""",
}

for proj, block in BLOCKS.items():
    p = ROOT / proj / "README.md"
    s = p.read_text(encoding="utf-8")
    new, n = re.subn(r"## 📈 Key Insights.*?(?=\n---\n\n## 📁)", block.rstrip() + "\n", s, flags=re.S)
    assert n == 1, proj
    p.write_text(new, encoding="utf-8")
print("rewrote", len(BLOCKS), "READMEs")
