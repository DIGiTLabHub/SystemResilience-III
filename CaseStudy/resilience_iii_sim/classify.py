"""Classification of realised scenarios as Resilience-I, -II or -III (paper Section 3.6; Definition S6).

Event-level scenarios evaluate a fixed theta; their class is that of the production capacity
they evaluate, on the premise that a gated program reached it (paper Section 4.4):
  CAP   theta strictly dominates theta_ref (a production-capacity change that must have been gated);
  AUG   at least one event with a QA-passed, approved, G3-triggered module and G > 0;
  ADAPT adaptive operation within fixed theta (belief sensing, optimised scheduling, prior
        learning).
Programme level additionally uses REC: an update accepted at cycle k >= 1; in every reported
programme flagged REC at least two updates were accepted, so the formal recursion condition holds.
Realised level = III if AUG or CAP or REC; II if not III and ADAPT; I otherwise. An ungated
programme violates condition (b) of the definition and is labelled 'none' (ungated control),
whatever its flags. I and II never change theta and never reach Q > 1 (paper Section 3.7,
augmentation requirement; Proposition S4(a)).
"""
from __future__ import annotations


def classify_event_rows(df, adaptive: bool, theta=None, theta_ref=None) -> dict:
    aug = bool(df['augmented_verified'].any()) if len(df) else False
    cap = bool(theta is not None and theta_ref is not None
               and theta.dominates(theta_ref) and not theta_ref.dominates(theta))
    level = 'III' if (aug or cap) else ('II' if adaptive else 'I')
    sub = 'III-aug' if aug else ('III-cap (no augmentation realised)' if cap else level)
    return dict(realised_level=level, sublevel=sub, AUG=int(aug), CAP=int(cap), REC=0,
                ADAPT=int(adaptive), frac_events_augmented=float(df['augmented_verified'].mean()) if len(df) else 0.0,
                max_G=float(df['G'].max()) if len(df) else 0.0,
                max_peak_Q=float(df['peak_Q'].max()) if len(df) else 0.0)


def classify_program(cycles, adaptive: bool, gated: bool = True) -> dict:
    aug = bool(cycles['augmented_verified'].any())
    acc = cycles['gate_v'].fillna(0).astype(float)
    # Recursion flag (paper Section 4.4): an accepted update
    # after the first event. Acceptance at k = 0 (qualification from theta_ref) is augmentation.
    kk = cycles['k'].to_numpy()
    rec = bool(((acc.to_numpy() == 1) & (kk >= 1)).any())
    level = 'III' if (aug or rec) else ('II' if adaptive else 'I')
    sub = 'III-aug+rec' if aug and rec else 'III-rec' if rec else 'III-aug' if aug else level
    if not gated:   # condition (b) fails: no level, negative control
        level, sub = 'none', 'none (ungated control)'
    return dict(realised_level=level, sublevel=sub, AUG=int(aug), REC=int(rec), ADAPT=int(adaptive),
                frac_events_augmented=float(cycles['augmented_verified'].mean()),
                n_accepted=int((acc == 1).sum()), n_rollbacks=int(cycles['rollback'].sum()))
