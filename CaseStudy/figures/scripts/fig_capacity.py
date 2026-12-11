"""Figure 'fig_capacity': capacity trajectories Q(t) for representative Resilience-I/II/III
scenarios on one D_train and one D_hold disturbance (synthetic). Panels a, b, c."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from riii_style import panel_title, new, save, C_I, C_II, C_MOD, C_BOTH, C_BASE  # noqa: E402
from resilience_iii_sim.params import Human, Sensing, Plant  # noqa: E402
from resilience_iii_sim.scenarios import THETAS, POL  # noqa: E402
from resilience_iii_sim.engine import run_event  # noqa: E402
from resilience_iii_sim.disturbances import sample  # noqa: E402

CASES = [('Resilience-I: manual, fixed rule', 'ref', 'I_manual', Sensing(enabled=False), C_I, '-'),
         ('Resilience-II: sensing + MILP', 'ref', 'II_opt', Sensing(), C_II, '-'),
         ('Resilience-III: module only', 'aug', 'III_auto', Sensing(), C_MOD, '-'),
         ('Resilience-III: module + faster clearing', 'both', 'III_auto', Sensing(), C_BOTH, '--')]


def panel(set_name, idx, letter, title):
    w = sample(set_name, idx)
    fig, ax = new()
    for lab, th, pol, sens, col, ls in CASES:
        r = run_event(THETAS[th], Human(B=140), sens, POL[pol], Plant(), w, trace=True)
        ax.plot(r['trace']['t'], r['trace']['Q'], color=col, ls=ls, label=lab)
    ax.axhline(1.0, color=C_BASE, lw=0.6, ls=':')
    ax.axhline(1.3, color=C_BASE, lw=0.6, ls='-.')
    ax.text(0.2, 1.0, 'pre-event baseline', ha='left', va='bottom', fontsize=6, color=C_BASE)
    ax.text(0.2, 1.3, 'downstream limit', ha='left', va='bottom', fontsize=6, color=C_BASE)
    ax.set(xlabel='Time since shock (h)', ylabel='Normalized certified capacity $Q$', xlim=(0, 16),
           ylim=(-0.02, 1.40))
    panel_title(ax, title)
    ax.legend(loc='lower right', fontsize=6, handlelength=1.6, borderaxespad=0.2, labelspacing=0.3)
    return save(fig, f'fig_capacity_panel_{letter}')


def panel_c(set_name='hold', idx=7):
    """Belief entropy H^b (provisional) and pond head for the Resilience-III module-only case."""
    w = sample(set_name, idx)
    fig, ax = new()
    for lab, th, pol, sens, col, ls in CASES[1:3]:
        r = run_event(THETAS[th], Human(B=140), sens, POL[pol], Plant(), w, trace=True)
        Hb = r['trace']['H_belief']
        ax.step(Hb[:, 0], Hb[:, 1], where='post', color=col, label=lab)
    ax.set(xlabel='Time since shock (h)', ylabel='Belief entropy H$^b$ (bits)', xlim=(0, 16))
    panel_title(ax, 'Sensing lowers belief entropy within the event')
    ax.set_ylim(top=ax.get_ylim()[1] + 0.3)  # headroom so the legend sits above both traces
    ax.legend(loc='upper right', fontsize=6, borderaxespad=0.2, handlelength=1.4, labelspacing=0.3)
    return save(fig, 'fig_capacity_panel_c')


if __name__ == '__main__':
    panel('train', 3, 'a', 'Training-type event: only $\\theta$ changes lift Q above 1')
    panel('hold', 7, 'b', 'Held-out event: budget-bound module trades early L for late G')
    panel_c()
