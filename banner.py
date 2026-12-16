"""Builds the summary banner shown at the top of the portfolio README."""
import os
import pandas as pd
from chart_style import *

ROOT = os.path.dirname(os.path.abspath(__file__))
read = lambda p: pd.read_csv(os.path.join(ROOT, p))

sales = read('01_Regional_Sales_Analysis/data/sales_data.csv')
budget = read('02_Budget_vs_Actuals/data/budget_actuals.csv')
leak = read('03_Revenue_Leakage_Analysis/data/leakage_data.csv')
seg = read('04_RFM_Segmentation/report/segment_summary.csv').set_index('Segment')
forecast = read('05_Sales_Forecasting/report/6month_forecast.csv')

cards = [
    ('Regional sales', f'{sales.revenue.sum() / sales.target.sum():.0%}', 'target attainment', BLUE),
    ('Budget vs actuals', f'+{budget.variance.sum() / budget.budget.sum():.1%}', 'net overspend', AMBER),
    ('Revenue leakage', f'₹{leak.amount_lost.sum() / 1e7:.2f}Cr', 'leakage identified', CORAL),
    ('Customer RFM', f"{seg.loc['At Risk - High Value', 'Revenue_Share']:.0f}%", 'revenue at risk', TEAL),
    ('Forecast', f"₹{forecast.Seasonal_Adj_Forecast.sum() / 1e5:.1f}L", 'next 6 months', '#a78bfa'),
]

fig, axes = figure('Business Analyst Portfolio', 'Saswat Mishra  ·  Python, SQL, Pandas  ·  five projects on synthetic data', (13, 3.8), cols=5)
for ax, (name, value, label, colour) in zip(axes, cards):
    ax.add_patch(FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle='round,pad=0,rounding_size=0.08', fc=GRID, ec='none', transform=ax.transAxes))
    ax.add_patch(Rectangle((0.14, 0.86), 0.2, 0.035, color=colour, transform=ax.transAxes))
    ax.text(0.14, 0.68, name, fontsize=11.5, color=NAVY)
    ax.text(0.14, 0.36, value, fontsize=25, fontweight='bold', color=colour)
    ax.text(0.14, 0.17, label, fontsize=10.5, color=MUTED)
    ax.axis('off')
save(fig, ROOT, 'banner.png', rounded=False, reveal='fade')
