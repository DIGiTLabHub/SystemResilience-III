"""Shared figure style for the Resilience-III case-study figures (vector PDF, one file per panel).

rcParams reproduce apply_figure_style(sizes=(8, 7, 6), frame='open') of the figure-style skill.
All plotted values are SYNTHETIC simulation results.
"""
import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RES = HERE.parent.parent / 'results'
OUT = Path(os.environ.get('RIII_FIG_OUT', HERE.parent))
# Panel titles are off by default: the panel content is stated in the figure caption.
# Set RIII_TITLES=1 to draw the original titles again.
SHOW_TITLES = os.environ.get('RIII_TITLES', '0') == '1'

RC = {'axes.labelsize': 8.0, 'axes.linewidth': 0.6, 'axes.spines.right': False,
      'axes.spines.top': False, 'axes.titlelocation': 'left', 'axes.titlesize': 8.0,
      'font.size': 8.0, 'legend.fontsize': 7.0, 'legend.frameon': False, 'lines.linewidth': 1.2,
      'patch.linewidth': 0.6, 'pdf.fonttype': 42, 'ps.fonttype': 42, 'savefig.bbox': 'tight',
      'savefig.dpi': 300.0, 'xtick.labelsize': 6.0, 'xtick.major.size': 3.0,
      'xtick.major.width': 0.6, 'ytick.labelsize': 6.0, 'ytick.major.size': 3.0,
      'ytick.major.width': 0.6, 'figure.dpi': 200.0}

# Colour threading (fixed across all figures)
C_I = '#8c8c8c'        # Resilience-I
C_II = '#3b75af'       # Resilience-II (theta_ref)
C_MOD = '#e1812c'      # module only (augmentation)
C_CLR = '#7f5aa2'      # improved clearing only
C_BOTH = '#8c3d00'     # module + improved clearing
C_BASE = '#444444'     # baseline reference lines
C_ALARM = '#000000'    # violation markers (x)
W1, H1 = 3.3, 2.3      # single panel size, inches


def setup():
    mpl.rcParams.update(RC)


def new(w=W1, h=H1):
    setup()
    return plt.subplots(figsize=(w, h))


def panel_title(ax, text):
    """Draw a panel title only when SHOW_TITLES is True."""
    if SHOW_TITLES:
        ax.set_title(text)


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f'{name}.pdf')
    plt.close(fig)
    return OUT / f'{name}.pdf'


def cycle_colors(n, cmap='Oranges', lo=0.35, hi=0.95):
    cm = mpl.colormaps[cmap]
    return [cm(lo + (hi - lo) * i / max(n - 1, 1)) for i in range(n)]
