"""Disturbance distributions D_train/ops, D_hold (held-out), D_gate (fresh held-out draws for
the evidence gate) and D_lowdem (demand below blocked capacity).

w = (debris blockage d0, debris clearability multiplier m, seal damage, inflow hydrograph).
D_hold differs from D_train: heavier, more matted debris, seal damage in 30 % of events and
compound (two-peak) inflow. D_late: held-out debris with a delayed main surge. Common random numbers: sample i of a set is a deterministic
function of (seed, set, i) and carries fixed uniform/normal streams for within-event randomness.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

SET_IDS = {'train': 1, 'val': 2, 'hold': 3, 'ops': 4, 'lowdem': 5, 'gate': 6, 'late': 7}

DISTRIBUTIONS = {
    'train': dict(d0=(0.40, 0.70), m=(0.85, 1.10), seal_p=0.0, seal=(0.0, 0.0),
                  base=(0.35, 0.50), n_peaks=1, peak=(0.90, 1.35), t1=(2.0, 6.0), gap=(0, 0),
                  peak2=(0, 0), width=(0.8, 1.5)),
    'hold':  dict(d0=(0.50, 0.85), m=(0.60, 0.95), seal_p=0.3, seal=(0.05, 0.15),
                  base=(0.35, 0.55), n_peaks=2, peak=(1.00, 1.50), t1=(1.5, 4.0), gap=(3.0, 6.0),
                  peak2=(0.80, 1.30), width=(0.8, 1.5)),
}
DISTRIBUTIONS['val'] = DISTRIBUTIONS['train']
DISTRIBUTIONS['ops'] = DISTRIBUTIONS['train']
DISTRIBUTIONS['gate'] = DISTRIBUTIONS['hold']
DISTRIBUTIONS['lowdem'] = dict(DISTRIBUTIONS['train'], base=(0.20, 0.28), n_peaks=0)
# Compound event with a delayed main surge: moderate first peak, larger second peak 5-8 h later.
DISTRIBUTIONS['late'] = dict(DISTRIBUTIONS['hold'], peak=(0.90, 1.10), t1=(1.5, 3.0), gap=(5.0, 8.0),
                             peak2=(1.20, 1.50))

N_UNIF = 32
N_NORM = 64


@dataclass(frozen=True)
class Disturbance:
    set_name: str
    index: int
    d0: float
    m: float
    d_seal0: float
    q_base: float
    peaks: tuple            # ((t_p, amplitude_above_base, width), ...)
    u: np.ndarray
    z: np.ndarray

    def inflow(self, t):
        t = np.asarray(t, dtype=float)
        q = np.full_like(t, self.q_base)
        for tp, a, wd in self.peaks:
            q = q + a * np.exp(-0.5 * ((t - tp) / wd) ** 2)
        return q

    @property
    def peak_inflow(self) -> float:
        return float(self.inflow(np.linspace(0, 16, 641)).max())


def sample(set_name: str, i: int, seed: int = 2026) -> Disturbance:
    p = DISTRIBUTIONS[set_name]
    rng = np.random.default_rng([seed, SET_IDS[set_name], i])
    U = lambda lo_hi: float(rng.uniform(*lo_hi)) if lo_hi[1] > lo_hi[0] else float(lo_hi[0])
    d0 = U(p['d0']); m = U(p['m'])
    seal = U(p['seal']) if rng.uniform() < p['seal_p'] else 0.0
    base = U(p['base'])
    t1 = U(p['t1']); pk1 = U(p['peak']); w1 = U(p['width'])
    peaks = [(t1, pk1 - base, w1)] if p['n_peaks'] >= 1 else []
    if p['n_peaks'] == 2:
        t2 = t1 + U(p['gap']); pk2 = U(p['peak2']); w2 = U(p['width'])
        peaks.append((t2, pk2 - base, w2))
    u = rng.uniform(size=N_UNIF)
    z = rng.standard_normal(size=N_NORM)
    return Disturbance(set_name, i, d0, m, seal, base, tuple(peaks), u, z)


def sample_set(set_name: str, n: int, seed: int = 2026, offset: int = 0) -> list:
    return [sample(set_name, offset + i, seed) for i in range(n)]


def prior_from(set_name: str = 'train') -> tuple:
    """Planner prior (mean, sd) of d0 implied by a distribution (uniform moments)."""
    lo, hi = DISTRIBUTIONS[set_name]['d0']
    return (0.5 * (lo + hi), (hi - lo) / np.sqrt(12.0))
