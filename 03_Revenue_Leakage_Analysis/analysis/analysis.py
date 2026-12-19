"""
Revenue Leakage & Root Cause Analysis
Business Analyst Portfolio Project | Finance & Sales Reporting
Author: Saswat Mishra | github.com/AryanmishraV
"""

import pandas as pd
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE, '../data/leakage_data.csv'))

print("=" * 60)
print("  REVENUE LEAKAGE & ROOT CAUSE ANALYSIS")
print("=" * 60)

# ── Executive Summary ─────────────────────────────────────────────────────────
total_lost     = df['amount_lost'].sum()
total_recovered = df['recovery_amount'].sum()
net_leakage    = total_lost - total_recovered
recovery_rate  = (total_recovered / total_lost) * 100

print(f"\n📊 EXECUTIVE SUMMARY (FY 2024)")
print(f"  Total Revenue Lost   : ₹{total_lost:,.0f}")
print(f"  Amount Recovered     : ₹{total_recovered:,.0f}")
print(f"  Net Leakage          : ₹{net_leakage:,.0f}")
print(f"  Recovery Rate        : {recovery_rate:.1f}%")
print(f"  Avg Leakage/Incident : ₹{total_lost / len(df):,.0f}")

# ── By Leakage Type ───────────────────────────────────────────────────────────
print(f"\n🔍 ROOT CAUSE BREAKDOWN")
type_summary = (
    df.groupby('leakage_type')
    .agg(
        Incidents=('amount_lost', 'count'),
        Total_Loss=('amount_lost', 'sum'),
        Recovered=('recovery_amount', 'sum'),
        Avg_Loss=('amount_lost', 'mean')
    )
    .assign(
        Net_Loss=lambda x: x['Total_Loss'] - x['Recovered'],
        Recovery_Rate=lambda x: (x['Recovered'] / x['Total_Loss'] * 100).round(1),
        Share_Pct=lambda x: (x['Total_Loss'] / x['Total_Loss'].sum() * 100).round(1)
    )
    .sort_values('Total_Loss', ascending=False)
)
print(type_summary[['Incidents', 'Total_Loss', 'Recovered', 'Net_Loss', 'Recovery_Rate', 'Share_Pct']].to_string())

# ── By Region ─────────────────────────────────────────────────────────────────
print(f"\n📍 LEAKAGE BY REGION")
region_summary = (
    df.groupby('region')
    .agg(Incidents=('amount_lost', 'count'), Total_Loss=('amount_lost', 'sum'),
         Recovered=('recovery_amount', 'sum'))
    .assign(Net_Loss=lambda x: x['Total_Loss'] - x['Recovered'],
            Recovery_Rate=lambda x: (x['Recovered'] / x['Total_Loss'] * 100).round(1))
    .sort_values('Total_Loss', ascending=False)
)
print(region_summary.to_string())

# ── Detection Method Analysis ─────────────────────────────────────────────────
print(f"\n🔎 DETECTION METHODS EFFECTIVENESS")
detection = (
    df.groupby('detected_by')
    .agg(Incidents=('amount_lost', 'count'), Total_Flagged=('amount_lost', 'sum'),
         Recovered=('recovery_amount', 'sum'))
    .assign(Avg_Recovery=lambda x: (x['Recovered'] / x['Total_Flagged'] * 100).round(1))
    .sort_values('Incidents', ascending=False)
)
print(detection.to_string())

# ── Monthly Leakage Trend ─────────────────────────────────────────────────────
print(f"\n📅 MONTHLY LEAKAGE TREND")
df['month'] = pd.to_datetime(df['date']).dt.to_period('M').astype(str)
monthly = df.groupby('month').agg(
    Incidents=('amount_lost', 'count'), Loss=('amount_lost', 'sum'), Recovered=('recovery_amount', 'sum')
).assign(Net_Loss=lambda x: x['Loss'] - x['Recovered'])
print(monthly.to_string())

# ── Written Off Analysis ──────────────────────────────────────────────────────
written_off = df[df['status'] == 'Written Off']
print(f"\n💀 WRITTEN OFF AMOUNTS")
print(f"  Total Written Off: ₹{written_off['amount_lost'].sum():,.0f}")
print(f"  Incidents Written Off: {len(written_off)}")
print(f"\n  Top Leakage Type Written Off:")
print(written_off.groupby('leakage_type')['amount_lost'].sum().sort_values(ascending=False).to_string())

# ── Export ────────────────────────────────────────────────────────────────────
type_summary.to_csv(os.path.join(BASE, '../report/leakage_by_type.csv'))
region_summary.to_csv(os.path.join(BASE, '../report/leakage_by_region.csv'))
monthly.to_csv(os.path.join(BASE, '../report/monthly_leakage.csv'))
print(f"\n✅ Reports exported to /report/ folder")
print("=" * 60)

# ── Charts ────────────────────────────────────────────────────────────────────
import sys
sys.path.insert(0, os.path.join(BASE, '../..'))
from chart_style import *
VIS = os.path.join(BASE, '../visuals')

from matplotlib.patches import FancyBboxPatch
fig, axes = figure('Only a third of leaked revenue is recovered', 'Executive summary, FY 2024', (13, 3.6), cols=4)
cards = [('Total leakage', f'₹{total_lost / 1e7:.2f}Cr', CORAL), ('Recovered', f'₹{total_recovered / 1e7:.2f}Cr', TEAL),
         ('Net loss', f'₹{net_leakage / 1e7:.2f}Cr', AMBER), ('Recovery rate', f'{recovery_rate:.0f}%', BLUE)]
for ax, (label, value, colour) in zip(axes, cards):
    ax.add_patch(FancyBboxPatch((0.03, 0.03), 0.94, 0.94, boxstyle='round,pad=0,rounding_size=0.08', fc=GRID, ec=colour, lw=2, transform=ax.transAxes))
    ax.text(0.5, 0.58, value, ha='center', va='center', fontsize=27, fontweight='bold', color=colour)
    ax.text(0.5, 0.25, label, ha='center', fontsize=12, color=MUTED); ax.axis('off')
save(fig, VIS, 'kpi_dashboard.png', rounded=False, reveal='fade')

t = type_summary.sort_values('Total_Loss')
fig, ax = figure('Unauthorized discounts are the biggest leak', 'Amount lost by cause, split into recovered and still lost (FY 2024)')
ax.barh(t.index, t['Recovered'] / 1e5, 0.62, color=TEAL, label='Recovered')
bars = ax.barh(t.index, t['Net_Loss'] / 1e5, 0.62, left=t['Recovered'] / 1e5, color=CORAL, label='Still lost')
ax.bar_label(bars, labels=[f'₹{v / 1e5:.1f}L' for v in t['Total_Loss']], padding=6, fontweight='bold', fontsize=10)
ax.set_xticks([]); ax.margins(x=0.1); ax.legend(loc='lower right')
save(fig, VIS, 'leakage_by_type.png', rounded=False)

x = pd.to_datetime(monthly.index)
fig, ax = figure('Losses stay well above recoveries all year', 'Monthly leakage and recovery, ₹ lakhs (FY 2024)', (12, 5.5))
for col, label, colour in [('Loss', 'Lost', CORAL), ('Recovered', 'Recovered', TEAL)]:
    v = monthly[col] / 1e5
    ax.plot(x, v, marker='o', lw=2.5, ms=6, mfc=BG, mew=2, color=colour, label=label)
    ax.fill_between(x, v, alpha=0.1, color=colour)
    for xi, vi in zip(x, v):
        ax.annotate(f'{vi:.0f}', (xi, vi), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=9, color=colour)
ax.set_xticks(x, x.strftime('%b')); ax.set_ylim(0, 28); ax.grid(axis='y'); ax.legend(loc='upper right', ncols=2)
save(fig, VIS, 'monthly_trend.png')

print('✅ Charts saved to /visuals/ folder')
