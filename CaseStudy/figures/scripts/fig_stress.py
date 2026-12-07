"""Figure 'fig_stress': failure and stress outcomes (synthetic).
a: event-level stress scenarios on D_hold (n = 200): Rbar with 95 % CI and violation rate;
b: deployed value J_k on D_hold (B = 140, n = 200) across cycles for gated, ungated and
   harmful-proposal programmes (replicate means over 3 replicates);
c: evidence-gate statistics: lower confidence bound vs paired mean improvement."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from riii_style import panel_title, new, save, RES, C_I, C_II, C_MOD, C_CLR, C_BOTH, C_BASE, C_ALARM  # noqa: E402

S = pd.read_csv(RES / 'scenario_event_summary.csv')


def panel_a():
    ids = ['E05', 'E08', 'E09', 'E13', 'E14', 'E15', 'E16', 'E17', 'E18', 'E19', 'E20', 'E21', 'E22', 'E23', 'E24']
    names = {'E05': 'Resilience-II reference', 'E08': 'module only (reference III)', 'E09': 'static 3D insert only',
             'E13': 'crew clearing + install', 'E14': 'sensing off', 'E15': 'camera bias +0.15',
             'E16': 'camera bias −0.15', 'E17': 'print defects', 'E18': 'engineer vetoes all',
             'E19': 'slow approval (4 h)', 'E20': 'downstream limit 1.05', 'E21': 'robot unavailable',
             'E22': '4D actuation failures', 'E23': 'low trust', 'E24': 'risk tolerance 0.01'}
    g = S[(S.eval_set == 'hold') & S.id.isin(ids)].set_index('id').loc[ids[::-1]]
    fig, ax = new(3.3, 3.2)
    y = np.arange(len(g))
    cols = [C_II if i == 'E05' else C_MOD for i in g.index]
    ax.errorbar(g.Rbar, y, xerr=[g.Rbar - g.Rbar_lo, g.Rbar_hi - g.Rbar], fmt='none', ecolor=cols, lw=0.8)
    ax.scatter(g.Rbar, y, c=cols, s=12, zorder=3)
    ax.axvline(float(g.loc['E05', 'Rbar']), color=C_II, lw=0.6, ls='--')
    for yi, (i, r) in zip(y, g.iterrows()):
        if r['chi_rate'] > 0:
            ax.text(r['Rbar_hi'] + 0.004, yi, f"valve needed {r['chi_rate']:.1%}", va='center', fontsize=6, color=C_ALARM)
    ax.set_yticks(y, [names[i] for i in g.index])
    ax.set(xlabel='Mean normalised capacity $\\bar R$ (held-out)')
    panel_title(ax, 'Stress cases degrade toward, not below, Resilience-II')
    ax.margins(x=0.25)
    return save(fig, 'fig_stress_panel_a')


def panel_b():
    J = pd.read_csv(RES / 'J_k_deployed.csv')
    J = J[J.B == 140]
    fig, ax = new()
    for scen, c, ls, nm in [('P01', C_II, '-', 'R-II prior learning'), ('P03', C_MOD, '-', 'gated (bootstrap)'),
                            ('P12', '#6a51a3', '-', 'gated (Hoeffding, n = 10000)'),
                            ('P04', C_BOTH, ':', 'ungated'), ('P07', C_CLR, '-', 'harmful proposals, gated'),
                            ('P08', C_I, ':', 'harmful proposals, ungated'), ('P09', '#2c7f7f', '--', 'in-service defect + re-cert.')]:
        g = J[J.scenario == scen].groupby('k')['J'].mean()
        ax.plot(g.index.astype(int), g.values, ls=ls, color=c, marker='o', ms=2.5, label=nm)
    ax.axhline(1.0, color=C_BASE, lw=0.6, ls=':')
    ax.set(xlabel='Cycle k', ylabel='Deployed value J$_k$ on D$_{hold}$, $\\rho=\\bar R$')
    panel_title(ax, 'The gate blocks regressions that ungated learning deploys')
    ax.legend(loc='center left', bbox_to_anchor=(1.0, 0.5), fontsize=6)
    return save(fig, 'fig_stress_panel_b')


def panel_c():
    c = pd.read_csv(RES / 'programme_cycles.csv')
    c = c[c.gate_proposed == 1]
    fig, ax = new()
    for scen, col, m, nm in [('P03', C_MOD, 'o', 'bootstrap, n = 300'), ('P02', '#9e9ac8', 's', 'Hoeffding, n = 3000'),
                             ('P12', '#6a51a3', 'D', 'Hoeffding, n = 10000')]:
        g = c[c.scenario == scen]
        acc = g.gate_v == 1
        ax.scatter(g.gate_D_hat[acc], g.gate_LCB_D[acc], color=col, marker=m, s=14, label=f'{nm}: accepted')
        ax.scatter(g.gate_D_hat[~acc], g.gate_LCB_D[~acc], facecolors='white', edgecolors=col, marker=m, s=14,
                   label=f'{nm}: rejected')
    lim = [min(c.gate_D_hat.min(), c.gate_LCB_D.min()) - 0.01, c.gate_D_hat.max() + 0.01]
    ax.plot(lim, lim, color=C_BASE, lw=0.5, ls=':')
    ax.axhline(0.005, color=C_ALARM, lw=0.6, ls='--')
    ax.text(lim[0] + 0.002, 0.008, '$\\varepsilon_{min}$ = 0.005', fontsize=6)
    ax.set(xlabel='Paired mean improvement $\\hat D$ (fresh held-out draws)', ylabel='Lower confidence bound on D')
    panel_title(ax, 'Hoeffding bounds need about 10$^4$ paired trials')
    ax.legend(loc='upper left', fontsize=5.5)
    return save(fig, 'fig_stress_panel_c')


if __name__ == '__main__':
    panel_a(); panel_b(); panel_c()
