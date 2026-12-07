"""Embodied intelligence: SENSE and COMPUTE/PREDICT modules.

* Belief b_{k,t} over the debris-blocked fraction on a discrete grid (Bayes update B_iota with a
  Gaussian camera likelihood; prediction step shifts mass by commanded clearing and blurs it for
  the unknown clearability multiplier: process-noise s.d. 0.5 x shift + 0.01).
* H^b: Shannon entropy (bits) of the discretised belief. PROVISIONAL entropy metric pending the
  Entropy track.
* Short-horizon hydraulic prediction: P(q_down > q_safe | b) for a candidate design.
"""
from __future__ import annotations

import numpy as np


class Belief:
    def __init__(self, n_bins: int, prior_mean: float, prior_sd: float):
        self.grid = np.linspace(0.0, 1.0, n_bins)
        p = np.exp(-0.5 * ((self.grid - prior_mean) / max(prior_sd, 1e-3)) ** 2)
        self.p = p / p.sum()

    @property
    def mean(self) -> float:
        return float(self.grid @ self.p)

    @property
    def sd(self) -> float:
        m = self.mean
        return float(np.sqrt(max(self.p @ (self.grid - m) ** 2, 0.0)))

    def entropy_bits(self) -> float:
        p = self.p[self.p > 1e-15]
        return float(-(p * np.log2(p)).sum())

    def update(self, obs: float, sigma: float):
        post = self.p * np.exp(-0.5 * ((obs - self.grid) / sigma) ** 2)
        s = post.sum()
        if s > 1e-300:
            self.p = post / s

    def predict_clear(self, delta: float, blur_sd: float):
        g = self.grid
        newp = np.zeros_like(self.p)
        idx = np.clip(np.round((g - delta) / (g[1] - g[0])).astype(int), 0, len(g) - 1)
        np.add.at(newp, idx, self.p)
        if blur_sd > 1e-6:
            k = int(np.ceil(3 * blur_sd / (g[1] - g[0])))
            x = np.arange(-k, k + 1) * (g[1] - g[0])
            ker = np.exp(-0.5 * (x / blur_sd) ** 2); ker /= ker.sum()
            newp = np.convolve(newp, ker, mode='same')
        self.p = newp / newp.sum()


def exceedance_probability(design, belief_mean, belief_sd, t_now, t_ready, r_nom,
                           peak_forecast, t_peak_forecast, sigma_forecast, plant, phi_reg,
                           z_norm):
    """P(q_down > q_safe | b) for a candidate design (chance constraint, gate G3).

    Quasi-steady pond: un-throttled peak discharge = min(q_peak, Q_open sqrt(h_max)).
    Static insert: Q_open = 1 - d_res + beta. 4D insert: programmed closure keeps the discharge
    below q_safe unless closure fails (prob 1 - phi_reg). Fixed normal draws z_norm (n x 2).
    """
    if design is None:
        return 0.0
    d0 = np.clip(belief_mean + belief_sd * z_norm[:, 0], 0, 1)
    qpk = peak_forecast * np.exp(sigma_forecast * z_norm[:, 1] - 0.5 * sigma_forecast ** 2)
    t_active = max(t_ready, t_now)
    d_res = np.maximum(0.0, d0 - r_nom * max(t_peak_forecast - t_now, 0.0))
    if t_peak_forecast < t_active:
        d_res = np.zeros_like(d_res)   # conservative: a later peak may meet a cleared inlet
    q_open = 1.0 - d_res + design.beta
    q_un = np.minimum(qpk, q_open * np.sqrt(plant.h_max))
    p = float((q_un > plant.q_safe + 1e-9).mean())
    if design.kind == '4D':
        p *= (1.0 - phi_reg)
    return p
