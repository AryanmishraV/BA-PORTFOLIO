"""Shared chart styling for all portfolio projects."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

NAVY, BLUE, TEAL, CORAL, AMBER = '#14213d', '#3a6ff7', '#12a594', '#f0605d', '#f5a524'
GREY, MUTED, GRID = '#c9ced8', '#667085', '#eaecf0'

plt.rcParams.update({
    'font.family': ['Inter', 'DejaVu Sans'], 'font.size': 11,
    'text.color': NAVY, 'axes.labelcolor': MUTED, 'xtick.color': MUTED, 'ytick.color': NAVY,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.spines.left': False, 'axes.spines.bottom': False,
    'xtick.major.size': 0, 'ytick.major.size': 0, 'grid.color': GRID, 'axes.axisbelow': True,
    'legend.frameon': False, 'figure.facecolor': 'white', 'savefig.dpi': 200,
})


def figure(title, subtitle, size=(11, 6), cols=1, **kw):
    fig, axes = plt.subplots(1, cols, figsize=size, layout='constrained', **kw)
    fig.get_layout_engine().set(w_pad=0.25, h_pad=0.15, rect=(0, 0, 1, 1 - 0.95 / size[1]))
    fig.text(0.02, 1 - 0.18 / size[1], title, fontsize=17, fontweight='bold', va='top')
    fig.text(0.02, 1 - 0.58 / size[1], subtitle, fontsize=11.5, color=MUTED, va='top')
    return fig, axes


def save(fig, folder, name):
    fig.savefig(f'{folder}/{name}')
    plt.close(fig)
