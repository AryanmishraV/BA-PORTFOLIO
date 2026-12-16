"""Animated 3D view of monthly revenue: one row of bars per year."""
import os
import sys
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, '../..'))
from chart_style import *
from PIL import Image

df = pd.read_csv(os.path.join(BASE, '../data/monthly_revenue.csv'))
colours = {2022: '#6366f1', 2023: BLUE, 2024: TEAL}

fig = plt.figure(figsize=(10, 6.5), dpi=100)
ax = fig.add_axes((-0.05, -0.04, 1.1, 1.0), projection='3d', computed_zorder=False)
fig.text(0.03, 0.95, 'Three years of monthly revenue', fontsize=18, fontweight='bold', va='top')
fig.text(0.03, 0.89, '₹ lakhs; June 2024 was the highest month', fontsize=12, color=MUTED, va='top')
for year, colour in colours.items():
    fig.text(0.74 + 0.08 * (year - 2022), 0.89, f'■ {year}', color=colour, fontsize=12, va='top')


def draw(grow, azim):
    ax.cla()
    for row, (year, colour) in reversed(list(enumerate(colours.items()))):
        d = df[df['year'] == year]
        for month, value in zip(d['month_num'], d['revenue'] / 1e5):
            t = np.clip(grow * 1.6 - month * 0.05, 0, 1)
            ax.bar3d(month - 1, row, 0, 0.65, 0.55, value * (1 - (1 - t) ** 3) + 0.01, color=colour, shade=True)
    ax.view_init(elev=24, azim=azim)
    ax.set_box_aspect((2.2, 1, 0.9))
    ax.set_zlim(0, 18)
    ax.set_xticks(np.arange(12) + 0.3, list('JFMAMJJASOND'))
    ax.set_yticks(np.arange(3) + 0.3, [str(y) for y in colours])
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_pane_color((0, 0, 0, 0))
        axis.line.set_color(GRID)
        axis._axinfo['grid']['color'] = GRID
    ax.tick_params(colors=MUTED, labelsize=9)
    fig.canvas.draw()
    return Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert('RGB')


N = 70
frames = [draw(min(i / 28, 1), -68 + 22 * np.sin(2 * np.pi * i / N)) for i in range(N)]
still = frames[-10]
still.save(os.path.join(BASE, '../visuals/revenue_skyline_3d.png'))
palette = still.quantize(255)
frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
frames[0].save(os.path.join(BASE, '../visuals/revenue_skyline_3d.gif'), save_all=True,
               append_images=frames[1:], duration=80, loop=0, optimize=True)
