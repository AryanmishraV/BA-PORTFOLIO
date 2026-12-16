"""
Budget vs Actuals Variance Report
Business Analyst Portfolio Project | Finance & Sales Reporting
Author: Saswat Mishra | github.com/AryanmishraV
"""

import pandas as pd
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE, '../data/budget_actuals.csv'))

print("=" * 60)
print("  BUDGET VS ACTUALS VARIANCE ANALYSIS")
print("=" * 60)

# ── Overall Variance Summary ──────────────────────────────────────────────────
total_budget = df['budget'].sum()
total_actual = df['actual'].sum()
total_variance = df['variance'].sum()
over_budget_rows = df[df['variance'] > 0]
under_budget_rows = df[df['variance'] < 0]

print(f"\n📊 OVERALL SUMMARY (FY 2024)")
print(f"  Total Budget   : ₹{total_budget:,.0f}")
print(f"  Total Actual   : ₹{total_actual:,.0f}")
print(f"  Net Variance   : ₹{total_variance:,.0f} ({'OVER BUDGET' if total_variance > 0 else 'UNDER BUDGET'})")
print(f"  Over-Budget Instances  : {len(over_budget_rows)}")
print(f"  Under-Budget Instances : {len(under_budget_rows)}")

# ── Department-wise Variance ──────────────────────────────────────────────────
print(f"\n🏢 VARIANCE BY DEPARTMENT")
dept_summary = (
    df.groupby('department')
    .agg(Budget=('budget', 'sum'), Actual=('actual', 'sum'), Variance=('variance', 'sum'))
    .assign(Variance_Pct=lambda x: (x['Variance'] / x['Budget'] * 100).round(1),
            Status=lambda x: x['Variance'].apply(lambda v: '🔴 OVER' if v > 0 else '🟢 UNDER'))
    .sort_values('Variance', ascending=False)
)
print(dept_summary.to_string())

# ── Category Breakdown ────────────────────────────────────────────────────────
print(f"\n📂 VARIANCE BY EXPENSE CATEGORY")
cat_summary = (
    df.groupby('category')
    .agg(Budget=('budget', 'sum'), Actual=('actual', 'sum'), Variance=('variance', 'sum'))
    .assign(Variance_Pct=lambda x: (x['Variance'] / x['Budget'] * 100).round(1))
    .sort_values('Variance', ascending=False)
)
print(cat_summary.to_string())

# ── Monthly Variance Trend ────────────────────────────────────────────────────
print(f"\n📅 MONTHLY VARIANCE TREND")
monthly = (
    df.groupby('month')
    .agg(Budget=('budget', 'sum'), Actual=('actual', 'sum'), Variance=('variance', 'sum'))
    .assign(Variance_Pct=lambda x: (x['Variance'] / x['Budget'] * 100).round(1))
)
print(monthly.to_string())

# ── Top 10 Biggest Overruns ───────────────────────────────────────────────────
print(f"\n⚠️  TOP 10 BIGGEST BUDGET OVERRUNS")
overruns = df[df['variance'] > 0].nlargest(10, 'variance')[
    ['month', 'department', 'category', 'budget', 'actual', 'variance', 'variance_pct']
]
print(overruns.to_string(index=False))

# ── Risk Flagging ─────────────────────────────────────────────────────────────
print(f"\n🚨 HIGH-RISK FLAGS (Variance > 20%)")
high_risk = df[df['variance_pct'] > 20][['month', 'department', 'category', 'budget', 'actual', 'variance_pct']]
print(f"  Total flagged: {len(high_risk)} line items")
print(high_risk.head(15).to_string(index=False))

# ── Export ────────────────────────────────────────────────────────────────────
dept_summary.to_csv(os.path.join(BASE, '../report/dept_variance.csv'))
monthly.to_csv(os.path.join(BASE, '../report/monthly_variance.csv'))
high_risk.to_csv(os.path.join(BASE, '../report/high_risk_flags.csv'), index=False)
print(f"\n✅ Reports exported to /report/ folder")
print("=" * 60)

# ── Charts ────────────────────────────────────────────────────────────────────
import sys
sys.path.insert(0, os.path.join(BASE, '../..'))
from chart_style import *
VIS = os.path.join(BASE, '../visuals')

s = dept_summary.sort_values('Variance_Pct')
fig, ax = figure('Marketing has the largest overspend', f'Net variance +₹{total_variance / 1e5:.1f}L ({total_variance / total_budget:+.1%}) against budget')
bars = ax.barh(s.index, s['Variance_Pct'], 0.62, color=[CORAL if v > 0 else TEAL for v in s['Variance_Pct']])
ax.bar_label(bars, labels=[f'{p:+.1f}%  ({"+" if v > 0 else "−"}₹{abs(v) / 1e5:.1f}L)' for p, v in zip(s['Variance_Pct'], s['Variance'])], padding=6, fontsize=10)
ax.axvline(0, color=NAVY, lw=1); ax.set_xticks([]); ax.set_xlim(-4, 8)
save(fig, VIS, 'dept_variance.png')

print('✅ Charts saved to /visuals/ folder')
