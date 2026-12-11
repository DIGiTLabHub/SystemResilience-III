"""Figure 'fig_economics': cost comparison and amortisation (paper Eq. (16); Proposition S7; synthetic).
a: minimum per-event budget to reach target rho = Rbar on D_hold: Resilience-II C_II(rho) vs the
   gated programme P03 by cycle; above the II ceiling C_II is infinite.
b: cumulative cost over K events at equal target performance rho = 0.72, including the
   one-time investment I and the allocated learning cost ell."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from riii_style import panel_title, new, save, RES, C_II, C_MOD, C_BASE, cycle_colors  # noqa: E402

V = pd.read_csv(RES / 'frontier_V.csv'); V = V[V.objective == 'Rbar']
KM = pd.read_csv(RES / 'frontier_k_map.csv')
EB = pd.read_csv(RES / 'economics_breakeven.csv')
CII = pd.read_csv(RES / 'economics_C_II.csv')


def min_budget(label, rhos):
    g = V[V.label == label].sort_values('B')
    out = []
    for r in rhos:
        ok = g[g.V >= r]
        out.append(ok.B.min() if len(ok) else np.nan)
    return np.array(out, float)


def panel_a():
    rhos = np.round(np.arange(0.60, 0.97, 0.01), 2)
    fig, ax = new()
    h_ii, = ax.plot(rhos, min_budget('II|theta_ref', rhos), color=C_II, lw=1.6, drawstyle='steps-post', label='Resilience-II, $C_{II}(\\hat\\rho)$')
    ceiling = float(CII.II_ceiling.iloc[0])
    h_ceil = ax.axvline(ceiling, color=C_II, ls='--', lw=0.7, label='Resilience-II ceiling')
    km = KM[KM.scenario == 'P03']
    labs = list(dict.fromkeys(km.label))[1:]
    h_iii = []
    for lab, c in zip(labs, cycle_colors(len(labs))):
        ks = km[km.label == lab].k.tolist()
        h, = ax.plot(rhos, min_budget(lab, rhos), color=c, drawstyle='steps-post',
                     label=f'{ks[0]}' + (f'–{ks[-1]}' if len(ks) > 1 else ''))
        h_iii.append(h)
    ax.set(xlabel='Target performance $\\hat\\rho$ ($\\bar R$, held-out)', ylabel='Minimum budget per event\n(cost units)')
    panel_title(ax, 'Above the Resilience-II ceiling, only Resilience-III has a finite cost')
    ax.set_ylim(35, 172)
    leg1 = ax.legend(handles=[h_ii, h_ceil], loc='upper left', fontsize=6, borderaxespad=0.2,
                     handlelength=1.6, labelspacing=0.3)
    ax.add_artist(leg1)
    ax.legend(handles=h_iii, title='Resilience-III, cycle k', title_fontsize=6, fontsize=6, ncol=3,
              loc='upper left', bbox_to_anchor=(0.0, 0.80), borderaxespad=0.2, handlelength=1.2,
              columnspacing=0.8, labelspacing=0.3, alignment='left')
    return save(fig, 'fig_economics_panel_a')


def panel_b(rho=0.72):
    r = EB[np.isclose(EB.rho_hat, rho)].iloc[0]
    ck = np.array([float(x) for x in r['c_k'].split(';')])
    K = np.arange(1, 31)
    cII = r['C_II'] * K
    # III: one-time investment I, then per-event budgets c_k (cycles 1..8 from the frontier, last value carried)
    per = np.array([ck[min(k, len(ck) - 1)] for k in K])
    cIII = r['I'] + np.cumsum(per)
    fig, ax = new()
    ax.plot(K, cII, color=C_II, label=f'Resilience-II ({r["C_II"]:.0f} per event)')
    ax.plot(K, cIII, color=C_MOD, label=f'Resilience-III (I = {r["I"]:.0f}, incl. $\\ell$ = {r["ell"]:.0f})')
    cross = K[np.argmax(cIII <= cII)] if (cIII <= cII).any() else None
    if cross is not None:
        ax.axvline(cross, color=C_BASE, lw=0.6, ls=':')
        ax.text(cross + 8, cII.max() * 0.08, f'realized break-even K = {cross}\nbound K* = {int(r["K_star"])}', fontsize=6)
    ax.set(xlabel='Number of events K', ylabel='Cumulative cost (cost units)')
    panel_title(ax, f'Equal performance ($\\hat\\rho$ = {rho}): learning amortises')
    ax.legend(loc='upper left', fontsize=6)
    return save(fig, 'fig_economics_panel_b')


if __name__ == '__main__':
    panel_a(); panel_b()
