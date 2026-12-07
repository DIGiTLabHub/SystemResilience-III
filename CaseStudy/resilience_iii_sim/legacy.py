"""Legacy v0.1 toy model (Preliminaries), kept verbatim as a regression baseline.

Formulas, constants and time grid are copied from ``resilience_iii_toy_model.py``
(Preliminaries, 21 Nov 2026); only file output and plotting were removed.
``legacy_results()`` must reproduce ``resilience_iii_results.csv`` to 1e-6.
All values are synthetic and illustrative.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import numpy as np

T = 16.0
DAMAGE = 0.60
ALPHA = 0.25            # legacy name for the aperture ratio beta = A_a / A_0
TAU_4D = 1.30
SAFE_CAPACITY = 1.30
TIME = np.linspace(0.0, T, 16001)

HEADERS = ['scenario', 'loss_area_capacity_hours', 'gain_area_capacity_hours',
           'net_auc_ratio', 'hours_to_restore_original_capacity',
           'total_cost_units', 'peak_capacity_ratio']


def reference_csv_path() -> Path:
    """Legacy reference CSV: $RIII_REFERENCE_CSV, or the copy in resilience_iii_sim/reference/."""
    for p in (os.environ.get('RIII_REFERENCE_CSV'),
              Path(__file__).resolve().parent / 'reference' / 'resilience_iii_results.csv'):
        if p and Path(p).exists():
            return Path(p)
    raise FileNotFoundError('Legacy reference CSV not found; set RIII_REFERENCE_CSV')


@dataclass(frozen=True)
class Scenario:
    name: str
    clearing_rate: float
    hourly_operating_cost: float
    install_hour: float | None = None
    module_cost: float = 0.0
    allocated_learning_cost: float = 0.0


@dataclass(frozen=True)
class ProductionCapability:
    clearing_rate: float
    install_hour: float
    hourly_operating_cost: float
    module_cost: float


def validated_update(current: ProductionCapability, evidence: dict) -> ProductionCapability:
    """Legacy synthetic placeholder; NOT a validated learner."""
    if not evidence.get('validated', False):
        return current
    return ProductionCapability(
        clearing_rate=min(0.15, current.clearing_rate + evidence['rate_improvement']),
        install_hour=max(3.0, current.install_hour - evidence['install_hours_saved']),
        hourly_operating_cost=max(0.0, current.hourly_operating_cost - evidence['hourly_cost_saved']),
        module_cost=max(0.0, current.module_cost - evidence['module_cost_saved']),
    )


def capacity_kernel(time, d0, r, install_hour, beta, tau, q_safe):
    """Q(t) = min(q_safe, 1 - d(t) + beta z(t)) with the legacy clearing and activation laws."""
    d_t = np.maximum(d0 - r * time, 0.0)
    base = 1.0 - d_t
    if install_hour is None:
        z_t = np.zeros_like(time)
    else:
        elapsed = np.maximum(time - install_hour, 0.0)
        z_t = 1.0 - np.exp(-elapsed / tau)
        z_t[time < install_hour] = 0.0
    return np.minimum(base + beta * z_t, q_safe), base, z_t


def simulate(s: Scenario) -> dict:
    capacity, base, z_t = capacity_kernel(TIME, DAMAGE, s.clearing_rate, s.install_hour,
                                          ALPHA, TAU_4D, SAFE_CAPACITY)
    loss = np.trapezoid(np.maximum(1.0 - capacity, 0.0), TIME)
    gain = np.trapezoid(np.maximum(capacity - 1.0, 0.0), TIME)
    auc = np.trapezoid(capacity, TIME) / T
    clearance_hours = DAMAGE / s.clearing_rate
    cost = clearance_hours * s.hourly_operating_cost + s.module_cost + s.allocated_learning_cost
    return {'scenario': s.name, 'loss_area_capacity_hours': loss, 'gain_area_capacity_hours': gain,
            'net_auc_ratio': auc, 'hours_to_restore_original_capacity': clearance_hours,
            'total_cost_units': cost, 'peak_capacity_ratio': float(np.max(capacity)),
            'capacity_trace': capacity, 'base_trace': base, 'actuation_trace': z_t}


def build_scenarios():
    v0 = ProductionCapability(0.095, 8.0, 6.0, 25.0)
    evidence = {'validated': True, 'rate_improvement': 0.025, 'install_hours_saved': 3.0,
                'hourly_cost_saved': 0.8, 'module_cost_saved': 5.0}
    v1 = validated_update(v0, evidence)
    return [
        Scenario('Resilience-I: conventional clearance', 0.070, 7.0),
        Scenario('Resilience-II: adaptive scheduling', 0.085, 6.5),
        Scenario('Resilience-III: production cycle 0', v0.clearing_rate, v0.hourly_operating_cost,
                 v0.install_hour, v0.module_cost),
        Scenario('Resilience-III: production cycle 1', v1.clearing_rate, v1.hourly_operating_cost,
                 v1.install_hour, v1.module_cost, allocated_learning_cost=8.0),
    ]


def legacy_results() -> list[dict]:
    return [{k: r[k] for k in HEADERS} for r in map(simulate, build_scenarios())]
