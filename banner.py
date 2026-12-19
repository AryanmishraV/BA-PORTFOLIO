"""Builds the summary banner shown at the top of the portfolio README."""
import os
import pandas as pd
import numpy as np
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont
from chart_style import BG, NAVY, MUTED, GRID, BLUE, TEAL, CORAL, AMBER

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

W, H, CW, CH = 1200, 400, 200, 230  # banner and card size in pixels


def font(size, bold=False):
    path = font_manager.findfont(font_manager.FontProperties(family=['Inter', 'DejaVu Sans'], weight='bold' if bold else 'normal'))
    f = ImageFont.truetype(path, size)
    if bold:
        try:
            f.set_variation_by_name('Bold')  # variable fonts need the weight set explicitly
        except (OSError, ValueError):
            pass
    return f


def card(name, value, label, colour):
    im = Image.new('RGBA', (CW * 2, CH * 2))  # drawn at 2x for smooth edges after warping
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, CW * 2 - 1, CH * 2 - 1), 36, fill=GRID, outline=colour, width=4)
    d.rounded_rectangle((40, 40, 130, 54), 7, fill=colour)
    d.text((40, 100), name, font=font(30), fill=NAVY)
    size = 66
    while d.textlength(value, font=font(size, True)) > CW * 2 - 70:
        size -= 2
    d.text((40, 215), value, font=font(size, True), fill=colour)
    d.text((40, 360), label, font=font(27), fill=MUTED)
    return im


def project(cx, cy, angle, z=0):
    """Screen corners of a card turned about its vertical axis, seen in perspective."""
    pts = []
    for x, y in [(-CW / 2, -CH / 2), (CW / 2, -CH / 2), (CW / 2, CH / 2), (-CW / 2, CH / 2)]:
        depth = x * np.sin(angle) + z * np.cos(angle)
        k = 700 / (700 + depth)
        pts.append((cx + (x * np.cos(angle) - z * np.sin(angle)) * k, cy + y * k))
    return pts


def warp(im, corners):
    w, h = im.size
    rows, rhs = [], []
    for (u, v), (x, y) in zip([(0, 0), (w, 0), (w, h), (0, h)], corners):
        rows += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        rhs += [u, v]
    return im.transform((W, H), Image.PERSPECTIVE, np.linalg.solve(rows, rhs), Image.BICUBIC)


faces = [(card(*c), c[3]) for c in cards]


def frame(i, total):
    im = Image.new('RGBA', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 7, H), fill=TEAL)
    d.text((30, 20), 'Business Analyst Portfolio', font=font(34, True), fill=NAVY)
    d.text((30, 70), 'Saswat Mishra  \u00b7  Python, SQL, Pandas  \u00b7  five projects on synthetic data', font=font(19), fill=MUTED)
    for n, (face, colour) in enumerate(faces):
        t = np.clip((i - n * 4) / 22, 0, 1)
        if t == 0:
            continue
        back = 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2  # ease out with a small overshoot
        phase = 2 * np.pi * i / total - n * 0.7
        angle = (1 - back) * 1.5 + 0.22 * np.sin(phase) * t
        cx, cy = 132 + n * 234, 250 + 8 * np.cos(phase) * t + (1 - back) * 50
        # thickness: stacked slices behind the face
        side = Image.new('RGBA', face.size)
        shade = tuple(int(int(colour[j:j + 2], 16) * 0.45) for j in (1, 3, 5))
        ImageDraw.Draw(side).rounded_rectangle((0, 0, CW * 2 - 1, CH * 2 - 1), 36, fill=shade)
        for z in range(14, 0, -2):
            im.alpha_composite(warp(side, project(cx, cy, angle, z)))
        im.alpha_composite(warp(face, project(cx, cy, angle)))
        d = ImageDraw.Draw(im)
    return im.convert('RGB')


TOTAL = 90
frames = [frame(i, TOTAL) for i in range(TOTAL)]
still = frame(45, TOTAL)
still.save(os.path.join(ROOT, 'banner.png'))
palette = still.quantize(255)
frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
frames[0].save(os.path.join(ROOT, 'banner.gif'), save_all=True, append_images=frames[1:], duration=60, loop=0, optimize=True)
