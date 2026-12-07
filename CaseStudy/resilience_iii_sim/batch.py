"""Monte Carlo evaluation over a disturbance set with common random numbers."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .engine import run_event
from .disturbances import sample_set

_SET_CACHE: dict = {}


def disturbances(set_name: str, n: int, seed: int = 2026, offset: int = 0):
    key = (set_name, n, seed, offset)
    if key not in _SET_CACHE:
        _SET_CACHE[key] = sample_set(set_name, n, seed, offset)
    return _SET_CACHE[key]


def evaluate(theta, human, sensing, policy, plant, set_name='hold', n=100, seed=2026,
             offset=0, keep_logs=False) -> pd.DataFrame:
    rows = []
    for w in disturbances(set_name, n, seed, offset):
        r = run_event(theta, human, sensing, policy, plant, w)
        lg = r.pop('log')
        row = {k: v for k, v in r.items() if k != 'trace'}
        row['unapproved_actuation'] = bool(r['actuated'] and not r['approved'])
        if keep_logs:
            row['log'] = lg
        rows.append(row)
    return pd.DataFrame(rows)


def bootstrap_mean_ci(x, n_boot=2000, level=0.95, seed=0):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    m = x[rng.integers(0, len(x), size=(n_boot, len(x)))].mean(axis=1)
    a = (1 - level) / 2
    return float(x.mean()), float(np.quantile(m, a)), float(np.quantile(m, 1 - a))


def _eval_chunk(args):
    theta, human, sensing, policy, plant, set_name, n, seed, offset = args
    return evaluate(theta, human, sensing, policy, plant, set_name, n, seed, offset)


def evaluate_parallel(theta, human, sensing, policy, plant, set_name='hold', n=100, seed=2026,
                      offset=0, nproc=None, chunk=250):
    """Same result as evaluate() (identical samples), split across processes when allowed."""
    import multiprocessing as mp
    import os
    if n < 2 * chunk or mp.current_process().daemon:
        return evaluate(theta, human, sensing, policy, plant, set_name, n, seed, offset)
    nproc = nproc or max(1, (os.cpu_count() or 2) - 1)
    tasks = [(theta, human, sensing, policy, plant, set_name, min(chunk, n - i), seed, offset + i)
             for i in range(0, n, chunk)]
    with mp.get_context('fork').Pool(nproc) as p:
        parts = p.map(_eval_chunk, tasks)
    return pd.concat(parts, ignore_index=True)
