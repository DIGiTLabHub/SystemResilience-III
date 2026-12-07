"""Launcher: python run_case_study.py <stage> ... (see resilience_iii_sim/run_all.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resilience_iii_sim import run_all  # noqa: E402

if __name__ == '__main__':
    args = sys.argv[1:] or ['all']
    if args == ['all']:
        args = list(run_all.STAGES)
    for a in args:
        run_all.log(f'stage {a} ...')
        run_all.STAGES[a]()
        run_all.log(f'stage {a} done')
