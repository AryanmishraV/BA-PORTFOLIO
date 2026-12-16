"""Shared chart styling for all portfolio projects."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

# NAVY is the main text colour (light, for the dark background)
BG, NAVY, MUTED, GRID = '#0f172a', '#f1f5f9', '#94a3b8', '#1e293b'
BLUE, TEAL, CORAL, AMBER, GREY = '#60a5fa', '#2dd4bf', '#fb7185', '#fbbf24', '#475569'

plt.rcParams.update({
    'font.family': ['Inter', 'DejaVu Sans'], 'font.size': 11,
    'text.color': NAVY, 'axes.labelcolor': MUTED, 'xtick.color': MUTED, 'ytick.color': NAVY,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.spines.left': False, 'axes.spines.bottom': False,
    'xtick.major.size': 0, 'ytick.major.size': 0, 'grid.color': GRID, 'axes.axisbelow': True,
    'legend.frameon': False, 'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG, 'savefig.dpi': 200,
})


def figure(title, subtitle, size=(11, 6), cols=1, **kw):
    fig, axes = plt.subplots(1, cols, figsize=size, layout='constrained', **kw)
    fig.get_layout_engine().set(w_pad=0.25, h_pad=0.15, rect=(0, 0, 1, 1 - 0.95 / size[1]))
    fig.text(0.02, 1 - 0.18 / size[1], title, fontsize=17, fontweight='bold', va='top')
    fig.text(0.02, 1 - 0.58 / size[1], subtitle, fontsize=11.5, color=MUTED, va='top')
    fig.add_artist(plt.Rectangle((0, 0), 0.006, 1, color=TEAL, transform=fig.transFigure))
    return fig, axes


def round_bars(fig):
    """Swap each plain bar for a rounded one, keeping the same position and size."""
    fig.canvas.draw()
    for ax in fig.axes:
        px = ax.transData.transform([(0, 0), (1, 1)])
        sx, sy = abs(px[1] - px[0])
        for bar in [p for p in ax.patches if type(p) is Rectangle]:
            x, y, w, h = bar.get_x(), bar.get_y(), bar.get_width(), bar.get_height()
            x, w = min(x, x + w), abs(w)
            y, h = min(y, y + h), abs(h)
            radius = min(7 * fig.dpi / 72, w * sx / 2, h * sy / 2) / sx
            ax.add_artist(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={radius}',
                                        mutation_aspect=sx / sy, fc=bar.get_facecolor(), ec='none'))
            bar.set_visible(False)


def save(fig, folder, name, rounded=True):
    if rounded:
        round_bars(fig)
    fig.savefig(f'{folder}/{name}')
    plt.close(fig)
