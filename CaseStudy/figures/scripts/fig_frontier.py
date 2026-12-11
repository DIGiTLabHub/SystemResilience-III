"""Figure 'fig_frontier': safe resilience-resource frontiers V_k(B; D_hold) (synthetic).
a: bootstrap-gated programme (P03, replicate 0) across cycles vs the Resilience-II frontier;
b: Hoeffding-gated programme (P12, n = 10000 per gate);
c: factorial capabilities (theta_ref, module only, clearing only, both) with clairvoyant approximation;
d: served-demand frontiers V(B) with rho = S for three demand regimes.
Bands: 95 % bootstrap CI of the mean over n = 100 held-out events."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from riii_style import panel_title, new, save, RES, C_II, C_MOD, C_CLR, C_BOTH, C_BASE, cycle_colors  # noqa: E402

V = pd.read_csv(RES / 'frontier_V.csv')
KM = pd.read_csv(RES / 'frontier_k_map.csv')
CV = pd.read_csv(RES / 'frontier_clairvoyant.csv')


def curve(ax, label, color, name, obj='Rbar', df=V, ls='-', band=True, lw=1.2):
    g = df[(df.label == label) & (df.objective == obj)].sort_values('B')
    ax.plot(g.B, g.V, color=color, ls=ls, lw=lw, marker='o', ms=2.2, label=name)
    if band:
        ax.fill_between(g.B, g.lo, g.hi, color=color, alpha=0.15, lw=0)


def programme_panel(scen, letter, title, cmap):
    fig, ax = new()
    km = KM[KM.scenario == scen]
    labs = list(dict.fromkeys(km.label))
    cols = cycle_colors(len(labs), cmap)
    curve(ax, 'II|theta_ref', C_II, 'Resilience-II', lw=1.6)
    for lab, c in zip(labs[1:], cols[1:]):
        ks = km[km.label == lab].k.tolist()
        kk = f'k = {ks[0]}' if len(ks) == 1 else f'k = {ks[0]}–{ks[-1]}'
        curve(ax, lab, c, kk)
    ax.axhline(1.0, color=C_BASE, lw=0.6, ls=':')
    ax.set(xlabel='Budget B per event (cost units)', ylabel='Frontier V$_k$(B; D$_{hold}$), $\\rho=\\bar R$')
    panel_title(ax, title)
    ax.legend(loc='lower right', fontsize=6, ncol=2, borderaxespad=0.2, handlelength=1.4,
              columnspacing=0.8, labelspacing=0.3)
    return save(fig, f'fig_frontier_panel_{letter}')


def factorial_panel():
    fig, ax = new()
    for lab, c, n in [('II|theta_ref', C_II, '$\\boldsymbol{\\theta}_{ref}$ (Resilience-II)'),
                      ('F|module_only', C_MOD, 'module only'), ('F|clearing_only', C_CLR, 'clearing only'),
                      ('F|both', C_BOTH, 'module + clearing')]:
        curve(ax, lab, c, n)
    for lab, c in [('II|theta_ref', C_II), ('F|module_only', C_MOD), ('F|both', C_BOTH)]:
        g = CV[CV.label == lab].sort_values('B')
        ax.plot(g.B, g.Vbar_R, color=c, ls=':', lw=0.9)
    ax.plot([], [], color=C_BASE, ls=':', lw=0.9, label='clairvoyant approx. $\\bar V$')
    ax.set(xlabel='Budget B per event (cost units)', ylabel='Frontier V(B; D$_{hold}$), $\\rho=\\bar R$')
    panel_title(ax, 'Factorial: module and clearing shift the frontier differently')
    ax.legend(loc='lower right', fontsize=6)
    return save(fig, 'fig_frontier_panel_c')


def demand_panel():
    H = pd.read_csv(RES / 'frontier_V_highdem.csv')
    fig, ax = new()
    for tag, ls, df, nm in [('lowdem', ':', V, 'demand < blocked capacity'),
                            ('highdem', '--', H, 'storage-limited, D$_{hold}$'),
                            ('late', '-', H, 'storage-limited, delayed surge')]:
        for lab, c in [('II|theta_ref', C_II), ('F|module_only', C_MOD)]:
            curve(ax, f'{lab}|{tag}', c, None, obj='S', df=df, ls=ls, band=(tag == 'late'))
        ax.plot([], [], color=C_BASE, ls=ls, label=nm)
    ax.plot([], [], color=C_II, label='$\\boldsymbol{\\theta}_{ref}$'); ax.plot([], [], color=C_MOD, label='module only')
    ax.set(xlabel='Budget B per event (cost units)', ylabel='Served-demand frontier, $\\rho$ = S')
    panel_title(ax, 'Served-demand gain from augmentation is small and needs a delayed surge')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 0.965), fontsize=6, ncol=2, borderaxespad=0.2,
              handlelength=1.8, columnspacing=1.0, labelspacing=0.3)
    return save(fig, 'fig_frontier_panel_d')


if __name__ == '__main__':
    programme_panel('P03', 'a', 'Gated programme shifts the held-out frontier (bootstrap gate)', 'Oranges')
    programme_panel('P12', 'b', 'Same programme under the Hoeffding gate, n = 10000', 'Purples')
    factorial_panel()
    demand_panel()
