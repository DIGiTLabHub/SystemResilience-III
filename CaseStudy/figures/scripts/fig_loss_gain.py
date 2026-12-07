"""Figure 'fig_loss_gain': L vs G (panel a) and expected cost vs Rbar (panel b) for the event
scenarios on D_hold (n = 200 events each, means with 95 % bootstrap CI; synthetic)."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

from riii_style import panel_title, new, save, RES, C_I, C_II, C_MOD, C_CLR, C_BOTH, C_BASE

COL = {'ref:I': C_I, 'ref:II': C_II, 'aug': C_MOD, 'aug_lowphi': C_MOD, 'aug_lowact': C_MOD,
       'clear': C_CLR, 'both': C_BOTH}
MARK = {'baseline': 'o', 'factorial': 's', 'ablation': 'D', 'stress': 'v', 'human': '^', 'demand': 'P'}
LABEL = ['E01', 'E05', 'E08', 'E11', 'E12', 'E17', 'E20', 'E21']


def colour(r):
    return COL.get(f"ref:{r['intended_class']}") if r['theta'] == 'ref' else COL[r['theta']]


def main():
    s = pd.read_csv(RES / 'scenario_event_summary.csv')
    s = s[(s.eval_set == 'hold')]
    fig, ax = new()
    for _, r in s.iterrows():
        ax.errorbar(r['L'], r['G'], xerr=[[r['L'] - r['L_lo']], [r['L_hi'] - r['L']]],
                    yerr=[[r['G'] - r['G_lo']], [r['G_hi'] - r['G']]], fmt=MARK[r['group']],
                    color=colour(r), ms=4, lw=0.6, mfc=colour(r) if r['G'] > 0 else 'white')
        if r['id'] in LABEL:
            ax.annotate(r['id'], (r['L'], r['G']), xytext=(3, 3), textcoords='offset points', fontsize=6)
    ax.set(xlabel='Lost-capacity area L (capacity-h)', ylabel='Gained-capacity area G (capacity-h)')
    panel_title(ax, 'Only production-capacity changes produce G > 0 (held-out set)')
    ax.margins(0.08)
    for g, m in MARK.items():
        ax.plot([], [], m, color=C_BASE, ms=4, mfc='white', label=g)
    ax.legend(loc='upper right', fontsize=6, ncol=2)
    save(fig, 'fig_loss_gain_panel_a')

    fig, ax = new()
    for _, r in s.iterrows():
        ax.errorbar(r['C'], r['Rbar'], xerr=[[r['C'] - r['C_lo']], [r['C_hi'] - r['C']]],
                    yerr=[[r['Rbar'] - r['Rbar_lo']], [r['Rbar_hi'] - r['Rbar']]], fmt=MARK[r['group']],
                    color=colour(r), ms=4, lw=0.6)
        if r['id'] in LABEL:
            ax.annotate(r['id'], (r['C'], r['Rbar']), xytext=(3, 3), textcoords='offset points', fontsize=6)
    ax.set(xlabel='Expected event cost E[C] (cost units)', ylabel='Mean normalised capacity $\\bar R$')
    panel_title(ax, 'Cost and capacity per scenario (B = 140)')
    ax.margins(0.08)
    for lab, c in [('Resilience-I', C_I), ('Resilience-II', C_II), ('module only', C_MOD),
                   ('clearing only', C_CLR), ('module + clearing', C_BOTH)]:
        ax.plot([], [], 'o', color=c, ms=4, label=lab)
    ax.legend(loc='center left', bbox_to_anchor=(1.0, 0.5), fontsize=6)
    save(fig, 'fig_loss_gain_panel_b')


if __name__ == '__main__':
    main()
