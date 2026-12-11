"""Parameter containers. ALL numerical values are assumed/synthetic (see results/parameters.csv).

Notation (paper Section 3; Supplementary Tables S1-S2): theta_k = (rbar, nu, c^rate, phi, K, beta)
production-capacity state (latencies nu are named tau_* in the code);
y^H = (a, alpha, B, kappa, f) human decision vector; iota information structure (Sensing);
x_{k,t} = (d, z, h, ...) plant state; w disturbance; D disturbance distribution.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace, asdict
from typing import Optional


@dataclass(frozen=True)
class Plant:
    T: float = 16.0            # h, evaluation horizon (legacy)
    dt: float = 0.05           # h, integration step of the hybrid simulator
    q_safe: float = 1.30       # Qbar_safe: downstream safe discharge / q0 (legacy SAFE_CAPACITY)
    A_p: float = 1.0           # pond area: dh/dt = (q_in - q_out)/A_p; h in units of h0, q in q0
    h_max: float = 1.69        # overflow head / h0 (= q_safe^2: clean inlet alone stays safe)
    eps_clear: float = 0.02    # belief-mean blockage below which clearing stops
    eta_interf: float = 0.6    # crew clearing efficiency when robot clears concurrently
    h_c1: float = 1.0          # 4D programmed closure begins (head / h0)
    h_c2: float = 1.4          # 4D programmed closure complete
    tau_heal: float = 2.0      # h, designed self-healing seal time constant
    patrol_time: float = 8.0   # h, manual patrol inspection (sensing off)


@dataclass(frozen=True)
class Design:
    """Printed bypass insert in the qualified design library K_k."""
    name: str
    kind: str                  # '3D' static aperture or '4D' stimulus-responsive aperture
    beta: float                # A_a / A_0, added aperture ratio
    module_cost: float         # material + consumables, cost units
    print_factor: float = 1.0  # multiplies theta.tau_print
    qa_factor: float = 1.0     # multiplies theta.phi_print
    tau_resp: float = 0.0      # h, 4D first-order response time (0 for static)
    material_kg: float = 0.3


@dataclass(frozen=True)
class Capability:
    """theta_k: verified production capacity carried across cycles (code name: Capability)."""
    r_robot: float = 0.085     # robotic clearing productivity, blocked fraction / h (legacy II rate)
    r_manual: float = 0.070    # crew clearing productivity (legacy I rate)
    tau_print: float = 3.0     # h, mean print + post-process duration (factor 1)
    tau_qa: float = 0.5        # h, QA inspection (operator)
    tau_install: float = 0.75  # h, robot installation + leak check
    tau_plan: float = 0.25     # h, AI planner / digital-twin latency
    phi_print: float = 0.85    # QA pass probability per print attempt (factor 1)
    phi_act: float = 0.92      # 4D actuation success probability
    phi_reg: float = 0.95      # 4D programmed-closure reliability
    sigma_cam: float = 0.08    # camera blockage-estimate s.d. (sensor hardware; not learned)
    c_robot: float = 6.0       # cost units / robot-hour
    c_manual: float = 7.0      # cost units / crew-hour (legacy I)
    c_operator: float = 4.0    # cost units / operator-hour (review, QA, trigger, inspection)
    c_printer: float = 1.0     # cost units / printer-hour
    c_qa: float = 0.5          # qualification cost units per QA
    library: tuple = ()        # qualified designs K_k (tuple of Design)
    version: int = 0
    phi_reg_true: Optional[float] = None   # hidden physical value (latent-defect stress only)

    def design(self, name: str) -> Optional[Design]:
        for d in self.library:
            if d.name == name:
                return d
        return None

    @property
    def beta_max(self) -> float:
        return max([d.beta for d in self.library], default=0.0)

    def r_bar(self, eta_interf: float = 0.6) -> float:
        """Maximum clearing productivity rbar (robot + concurrent crew at nominal debris m = 1).
        The realised clearing rate r_k <= rbar is a policy choice (mode selection)."""
        return self.r_robot + eta_interf * self.r_manual

    def Q_max(self, q_safe: float = 1.30) -> float:
        return min(1.0 + self.beta_max, q_safe)

    def dominates(self, other: 'Capability', tol: float = 1e-12) -> bool:
        """Componentwise sufficient condition for other <= self in the capacity order."""
        lib_ok = set(d.name for d in other.library) <= set(d.name for d in self.library)
        return (lib_ok and self.r_robot >= other.r_robot - tol and self.r_manual >= other.r_manual - tol
                and self.tau_print <= other.tau_print + tol and self.tau_install <= other.tau_install + tol
                and self.tau_qa <= other.tau_qa + tol and self.tau_plan <= other.tau_plan + tol
                and self.phi_print >= other.phi_print - tol and self.phi_act >= other.phi_act - tol
                and self.phi_reg >= other.phi_reg - tol and self.c_robot <= other.c_robot + tol
                and self.c_manual <= other.c_manual + tol and self.c_printer <= other.c_printer + tol)

    def key(self):
        return (round(self.r_robot, 6), round(self.tau_print, 6), round(self.tau_install, 6),
                round(self.phi_print, 6), round(self.phi_act, 6), round(self.c_robot, 6),
                self.phi_reg_true, tuple(d.name for d in self.library))


# Design catalogue (synthetic). Larger apertures need more cumulative qualification trials.
D3_10 = Design('3D-b0.10', '3D', 0.10, 12.0, 0.8, 1.05, 0.0, 0.25)
D3_15 = Design('3D-b0.15', '3D', 0.15, 15.0, 0.9, 1.00, 0.0, 0.30)
D4_20 = Design('4D-b0.20', '4D', 0.20, 22.0, 1.0, 0.95, 1.3, 0.35)
D4_25 = Design('4D-b0.25', '4D', 0.25, 25.0, 1.1, 0.92, 1.3, 0.40)   # legacy beta
D4_30 = Design('4D-b0.30', '4D', 0.30, 28.0, 1.2, 0.90, 1.3, 0.45)   # = q_safe - 1, cert. limit
D3_25 = Design('3D-b0.25', '3D', 0.25, 18.0, 1.0, 0.98, 0.0, 0.40)
ALL_DESIGNS = {d.name: d for d in (D3_10, D3_15, D4_20, D4_25, D4_30, D3_25)}

# theta_ref: system as designed; empty qualified library -> Q_max(theta_ref) = 1 (baseline cap, paper Eq. (14); Assumption S1).
THETA_REF = Capability(library=())
K0 = (D3_10, D3_15, D4_20)
# Factorial capabilities (synthetic): module only / improved clearing only / both.
THETA_AUG = Capability(library=K0, version=1)
THETA_CLEAR = Capability(r_robot=0.120, c_robot=5.2, library=(), version=1)
THETA_BOTH = Capability(r_robot=0.120, c_robot=5.2, library=K0, version=1)
THETA0 = THETA_REF


@dataclass(frozen=True)
class CertifiedSet:
    """Theta_cert: certified limits used by Proj_{Theta_cert}."""
    r_robot_max: float = 0.15          # legacy validated_update cap
    tau_print_min: float = 1.0
    tau_install_min: float = 0.3
    phi_max: float = 0.99
    c_robot_min: float = 3.0
    beta_max: float = 0.30             # q_safe - 1


@dataclass(frozen=True)
class Human:
    """y^H = (a, alpha, B, kappa, f) and timing attributes of the engineer.

    a <- approval (veto with probability p_veto); alpha risk tolerance; B per-event budget;
    kappa <- design_override; f <- f_override (fallback policy). trust xi and tau_H shape the
    timing of a. C_learn is the learning allocation ell (paper Section 3.7; Proposition S7). approve_theta is a^gate_k.
    """
    alpha: float = 0.05
    tau_H: float = 0.5         # h, mean approval latency at neutral trust
    trust: float = 0.5         # xi in [0,1]; latency factor (1.5 - xi); xi < 0.3 adds checks
    p_veto: float = 0.0
    design_override: Optional[str] = None
    approve_theta: bool = True
    B: float = 60.0
    C_learn: float = 0.0
    trigger_latency: float = 0.1
    f_override: bool = False


@dataclass(frozen=True)
class Sensing:
    """Information structure iota."""
    enabled: bool = True       # camera + flow/head sensing with belief update
    bias: float = 0.0          # additive camera bias (stress)
    obs_interval: float = 0.5  # h
    sigma_forecast: float = 0.10
    n_bins: int = 101
    oracle: bool = False       # perfect information (clairvoyant approximation)


@dataclass(frozen=True)
class Policy:
    """Operational policy class pi in Pi(theta, iota)."""
    name: str = 'policy'
    mode: str = 'robot+manual'     # 'manual' | 'robot' | 'robot+manual'
    planner: str = 'milp'          # 'fixed' (Resilience-I rule) | 'milp' (optimised)
    fabrication: bool = True
    designs: Optional[tuple] = None
    seal_option: str = 'none'      # 'none' | 'robot' | 'self_heal'
    robot_available: bool = True
    learned_prior: Optional[tuple] = None   # (mean, sd) of d0 prior learnt across events (II)


def as_dict(obj) -> dict:
    d = asdict(obj)
    if 'library' in d:
        d['library'] = '|'.join(x['name'] for x in d['library'])
    return d


__all__ = ['Plant', 'Design', 'Capability', 'CertifiedSet', 'Human', 'Sensing', 'Policy',
           'THETA0', 'THETA_REF', 'THETA_AUG', 'THETA_CLEAR', 'THETA_BOTH', 'K0',
           'ALL_DESIGNS', 'replace', 'as_dict', 'field']
