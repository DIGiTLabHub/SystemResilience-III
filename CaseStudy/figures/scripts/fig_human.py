"""Figure 'fig_human': effect of human decision variables on held-out performance (synthetic).
Module-only production capacity theta_mod, B = 140 unless varied, D_hold n = 200 events per point.
a: risk tolerance alpha; b: approval latency nu_H; c: veto probability; d: budget B;
e: learning allocation ell (programme of 8 cycles, final production capacity evaluated at B = 100 and 140)."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from riii_style import panel_title, new, save, RES, C_II, C_MOD, C_BASE  # noqa: E402

H = pd.read_csv(RES / 'human_sweeps.csv')
REF = pd.read_csv(RES / 'scenario_event_summary.csv')
R_II = float(REF[(REF.id == 'E05') & (REF.eval_set == 'hold')]['Rbar'].iloc[0])


def sweep(var, letter, xlabel, title, logx=False, twin='aug_rate', twin_label='Share of events augmented',
          leg_loc='lower right', leg_anchor=(1.0, 0.07), twin_leg_label=None):
    g = H[H.variable == var].sort_values('value')
    fig, ax = new()
    ax.plot(g.value, g.Rbar, 'o-', color=C_MOD, ms=3, label='$\\bar R$ (module only)')
    ax.axhline(R_II, color=C_II, lw=0.9, ls='--', label='Resilience-II, B = 140')
    ax.set(xlabel=xlabel, ylabel='Mean normalized capacity $\\bar R$')
    if logx:
        ax.set_xscale('log')
    ax2 = ax.twinx()
    ax2.spines['right'].set_visible(True)
    ax2.plot(g.value, g[twin], 's:', color=C_BASE, ms=2.5, lw=0.8)
    ax2.set_ylabel(twin_label)
    ax2.set_ylim(-0.03, 1.03)
    ax.plot([], [], 's:', color=C_BASE, ms=2.5, lw=0.8, label=twin_leg_label or twin_label.lower())
    panel_title(ax, title)
    # legend inside the axes, in whitespace chosen per panel; drawn above the twin axis
    leg = ax.legend(loc=leg_loc, bbox_to_anchor=leg_anchor, fontsize=6, borderaxespad=0.2,
                    handlelength=1.8, labelspacing=0.3)
    ax.set_zorder(ax2.get_zorder() + 1); ax.patch.set_visible(False)
    return save(fig, f'fig_human_panel_{letter}')


def ell_panel():
    L = pd.read_csv(RES / 'human_learning_allocation.csv')
    g = L.groupby(['value', 'B'])['Rbar'].agg(['mean', 'min', 'max']).reset_index()
    fig, ax = new()
    for B, c in [(100, '#f2b47e'), (140, C_MOD)]:
        x = g[g.B == B]
        ax.errorbar(x.value, x['mean'], yerr=[x['mean'] - x['min'], x['max'] - x['mean']], fmt='o-',
                    color=c, ms=3, capsize=2, lw=1, label=f'B = {B}')
    ax.axhline(R_II, color=C_II, lw=0.9, ls='--', label='Resilience-II, B = 140')
    ax.axhline(1.0, color=C_BASE, lw=0.6, ls=':')
    ax.set(xlabel='Learning allocation $\\ell$ per event (cost units)',
           ylabel='$\\bar R$ of final production capacity $\\boldsymbol{\\theta}_8$')
    panel_title(ax, 'Budget allocated to learning raises the held-out frontier')
    ax.legend(loc='lower right', fontsize=6)
    return save(fig, 'fig_human_panel_e')


if __name__ == '__main__':
    sweep('alpha', 'a', 'Risk tolerance $\\alpha$', 'Low risk tolerance blocks augmentation', logx=True)
    sweep('tau_H', 'b', 'Mean approval latency $\\nu^H$ (h)', 'Slow approval delays the gain',
          leg_loc='lower left', leg_anchor=(0.0, 0.07))
    sweep('p_veto', 'c', 'Veto probability', 'Vetoes return the system to Resilience-II',
          leg_loc='lower left', leg_anchor=(0.0, 0.07))
    sweep('B', 'd', 'Budget B per event (cost units)', 'Fabrication is chosen only above B ≈ 80',
          twin='design_none', twin_label='Share of events without insert',
          leg_loc='lower right', leg_anchor=(1.0, 0.10), twin_leg_label='share of events\nwithout insert')
    ell_panel()
