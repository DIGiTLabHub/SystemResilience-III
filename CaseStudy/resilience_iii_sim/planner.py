"""Event-level OPTIMIZATION routines (COMPUTE/PLAN module).

1. Chance-constrained design selection: design j in K_k is admissible only if
   P(q_down > q_safe | b) <= alpha (human risk tolerance); applied as a pre-filter.
2. Time-indexed MILP (scipy.optimize.milp / HiGHS) that jointly chooses the design, its
   installation slot and the clearing allocation of robot and crew over slots of width DELTA,
   maximising the planned capacity integral sum_s Q_s DELTA subject to
     d_s >= d_hat - DELTA sum_{s'<s} (r_r xr_s' + r_m xm_s'),  d_s >= 0,
     Q_s <= 1 - d_s + sum_j beta_j sum_s' y_js' zprof_j[s - s' - n_j],  Q_s <= q_safe,
     installer occupancy x_s + sum_j sum_{s'=s-n_j+1..s} y_js' <= 1,  sum y <= 1,
     committed cost <= remaining budget.
3. plan_enum: exhaustive (design, slot) search with greedy clearing. It is exact when the budget
   does not bind; the hybrid plan_cached() solves the MILP only when the budget binds.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

DELTA = 0.25
INSTALL_WINDOW = 8   # slots (2 h) after expected readiness in which installation may start


@dataclass(frozen=True)
class DesignOption:
    name: str
    beta: float
    kind: str
    tau_resp: float
    ready_time: float
    n_install: int
    cost: float


@dataclass(frozen=True)
class Plan:
    design: str | None
    install_time: float | None
    clear_robot_h: float
    clear_manual_h: float
    objective: float
    status: str
    spend: float = float('nan')


def _zprof(opt: DesignOption, n: int) -> np.ndarray:
    i = np.arange(n)
    if opt.kind == '3D' or opt.tau_resp <= 0:
        return np.ones(n)
    return 1.0 - np.exp(-(i + 0.5) * DELTA / opt.tau_resp)


def _N(t_plan, T):
    return max(int(round((T - t_plan) / DELTA)), 1)


def plan_milp(t_plan, T, d_hat, r_r, r_m, c_r, c_m, q_safe, budget, options: tuple,
              installer: str = 'robot', time_limit: float = 5.0,
              window: int | None = INSTALL_WINDOW) -> Plan:
    N = _N(t_plan, T); J = len(options)
    nx = 4 * N + J * N
    ixr, ixm, idd, iQ = 0, N, 2 * N, 3 * N
    iy = lambda j, s: 4 * N + j * N + s
    eps = 1e-4
    c = np.zeros(nx)
    c[iQ:iQ + N] = -DELTA
    c[ixr:ixr + N] = eps * DELTA * c_r
    c[ixm:ixm + N] = eps * DELTA * c_m
    for j, o in enumerate(options):
        c[iy(j, 0):iy(j, 0) + N] = eps * o.cost
    rows, lo, hi = [], [], []

    def add(row, l, h):
        rows.append(row); lo.append(l); hi.append(h)

    for s in range(N):
        row = np.zeros(nx); row[idd + s] = 1.0
        row[ixr:ixr + s] = DELTA * r_r; row[ixm:ixm + s] = DELTA * r_m
        add(row, d_hat, np.inf)
        row = np.zeros(nx); row[iQ + s] = 1.0; row[idd + s] = 1.0
        for j, o in enumerate(options):
            zp = _zprof(o, N)
            for sp in range(N):
                lag = s - sp - o.n_install
                if lag >= 0:
                    row[iy(j, sp)] -= o.beta * zp[lag]
        add(row, -np.inf, 1.0)
        row = np.zeros(nx)
        row[(ixr if installer == 'robot' else ixm) + s] = 1.0
        for j, o in enumerate(options):
            for sp in range(max(0, s - o.n_install + 1), s + 1):
                row[iy(j, sp)] = 1.0
        add(row, -np.inf, 1.0)
    if J:
        row = np.zeros(nx); row[4 * N:] = 1.0
        add(row, -np.inf, 1.0)
    row = np.zeros(nx)
    row[ixr:ixr + N] = DELTA * c_r; row[ixm:ixm + N] = DELTA * c_m
    for j, o in enumerate(options):
        row[iy(j, 0):iy(j, 0) + N] = o.cost
    add(row, -np.inf, max(budget, 0.0))

    lb = np.zeros(nx); ub = np.ones(nx)
    lb[iQ:iQ + N] = -1.0; ub[iQ:iQ + N] = q_safe
    if r_r <= 0:
        ub[ixr:ixr + N] = 0.0
    if r_m <= 0:
        ub[ixm:ixm + N] = 0.0
    integrality = np.zeros(nx)
    for j, o in enumerate(options):
        for s in range(N):
            integrality[iy(j, s)] = 1
            t_s = t_plan + s * DELTA
            if t_s + 1e-9 < o.ready_time or s + o.n_install >= N:
                ub[iy(j, s)] = 0.0
            if window is not None and t_s > o.ready_time + window * DELTA + 1e-9:
                ub[iy(j, s)] = 0.0
    res = milp(c, constraints=LinearConstraint(np.array(rows), lo, hi),
               integrality=integrality, bounds=Bounds(lb, ub),
               options={'time_limit': time_limit, 'disp': False, 'mip_rel_gap': 1e-4})
    if res.x is None:
        return Plan(None, None, 0.0, 0.0, float('nan'), 'infeasible')
    x = res.x
    design, t_inst = None, None
    for j, o in enumerate(options):
        ys = x[iy(j, 0):iy(j, 0) + N]
        if ys.max() > 0.5:
            design = o.name; t_inst = t_plan + int(np.argmax(ys)) * DELTA
    spend = float(sum(c[i] for i in []) or 0.0)
    return Plan(design, t_inst, float(x[ixr:ixr + N].sum() * DELTA),
                float(x[ixm:ixm + N].sum() * DELTA), float(DELTA * x[iQ:iQ + N].sum()),
                'optimal' if res.status == 0 else f'status{res.status}', spend)


def plan_enum(t_plan, T, d_hat, r_r, r_m, c_r, c_m, q_safe, budget, options: tuple,
              installer: str = 'robot', window: int | None = INSTALL_WINDOW) -> Plan:
    N = _N(t_plan, T)
    best = None; binding = False
    cands = [(None, None)] + [(o, s) for o in options for s in range(N)
                              if t_plan + s * DELTA + 1e-9 >= o.ready_time and s + o.n_install < N
                              and (window is None or t_plan + s * DELTA <= o.ready_time + window * DELTA + 1e-9)]
    for o, s0 in cands:
        occ = np.zeros(N); Z = np.zeros(N); spend = 0.0
        if o is not None:
            occ[s0:s0 + o.n_install] = 1.0
            zp = _zprof(o, N)
            for s in range(s0 + o.n_install, N):
                Z[s] = o.beta * zp[s - s0 - o.n_install]
            spend += o.cost
            if spend > budget + 1e-9:
                binding = True
                continue
        d = d_hat; obj = 0.0; hr = hm = 0.0
        for s in range(N):
            obj += min(q_safe, 1.0 - d + Z[s]) * DELTA
            cap_r = (1.0 - occ[s]) if installer == 'robot' else 1.0
            cap_m = (1.0 - occ[s]) if installer != 'robot' else 1.0
            if r_r > 0 and d > 0:
                xr = min(cap_r, d / (r_r * DELTA), max(budget - spend, 0) / (c_r * DELTA))
                d -= r_r * DELTA * xr; spend += c_r * DELTA * xr; hr += xr * DELTA
            if r_m > 0 and d > 1e-12:
                xm = min(cap_m, d / (r_m * DELTA), max(budget - spend, 0) / (c_m * DELTA))
                d -= r_m * DELTA * xm; spend += c_m * DELTA * xm; hm += xm * DELTA
            d = max(d, 0.0)
        if spend >= budget - 1e-6:
            binding = True
        if best is None or obj > best.objective + 1e-9:
            best = Plan(o.name if o else None, (t_plan + s0 * DELTA) if o else None, hr, hm, obj,
                        'enum', spend)
    return Plan(best.design, best.install_time, best.clear_robot_h, best.clear_manual_h,
                best.objective, 'enum-binding' if binding else 'enum', best.spend)


@lru_cache(maxsize=200000)
def plan_cached(t_plan, T, d_hat, r_r, r_m, c_r, c_m, q_safe, budget, options, installer,
                force_milp=False):
    """Enumeration when the budget is slack (exact); MILP when the budget binds."""
    pe = plan_enum(t_plan, T, d_hat, r_r, r_m, c_r, c_m, q_safe, budget, options, installer)
    if not force_milp and pe.status == 'enum':
        return pe
    try:
        pm = plan_milp(t_plan, T, d_hat, r_r, r_m, c_r, c_m, q_safe, budget, options, installer)
        if not np.isfinite(pm.objective):
            return pe
        return pm if pm.objective >= pe.objective - 1e-9 else pe
    except Exception:
        return pe
