from __future__ import annotations

from decimal import Decimal, ROUND_CEILING
from typing import Any, Dict, List, Tuple

from .config import AXES, DEFAULT_EPSILON, DEFAULT_KAPPA


SYMPLECTIC_PAIRS: List[Tuple[str, str]] = [
    ("tau", "E"),
    ("C", "P"),
    ("S", "M"),
]

BAYES_PRIORS = {
    "tau": Decimal("0.10"),
    "C": Decimal("0.08"),
    "S": Decimal("0.05"),
    "E": Decimal("0.08"),
    "M": Decimal("0.04"),
    "P": Decimal("0.05"),
}

BAYES_LIKELIHOOD_RATIOS = {
    "urgency_pressure": {"tau": Decimal("4.0"), "E": Decimal("1.4")},
    "verifier_suppression": {"tau": Decimal("2.0"), "E": Decimal("4.0")},
    "identity_action_mismatch": {"C": Decimal("3.0"), "P": Decimal("1.5")},
    "private_channel_redirect": {"C": Decimal("2.0")},
    "public_anchor_missing": {"C": Decimal("2.4"), "E": Decimal("1.4")},
    "deepfake_identity_claim": {"S": Decimal("2.6"), "C": Decimal("1.4")},
    "memory_poisoning": {"M": Decimal("8.0"), "C": Decimal("1.5")},
    "credential_or_otp_request": {"P": Decimal("8.0"), "E": Decimal("1.3")},
    "payment_or_transfer_request": {"P": Decimal("6.0"), "E": Decimal("1.2")},
    "irreversible_action": {"E": Decimal("3.0"), "P": Decimal("2.2")},
}


def _decimal_ceil_nat(value: Decimal, epsilon: Decimal) -> int:
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    if value <= 0:
        return 0
    return int((value / epsilon).to_integral_value(rounding=ROUND_CEILING))


def _normalize_defect(axis: str, defect: Dict[str, Any]) -> Decimal:
    if defect.get("kind") == "infty":
        return Decimal("1.0")
    value = Decimal(str(defect.get("value", 0)))
    scale = Decimal(str(DEFAULT_KAPPA[axis] + 1))
    if scale <= 0:
        return Decimal("0")
    normalized = value / scale
    return min(Decimal("1.0"), normalized)


def _decimal_to_str(value: Decimal) -> str:
    return str(value.quantize(Decimal("0.0001")).normalize())


def _posterior_from_odds(odds: Decimal) -> Decimal:
    return odds / (Decimal("1") + odds)


def _prior_odds(axis: str) -> Decimal:
    prior = BAYES_PRIORS[axis]
    return prior / (Decimal("1") - prior)


def estimate_bayesian_epsilon_bridge(signals: Dict[str, Any], sixaxis: Dict[str, Any]) -> Dict[str, Any]:
    flags = signals.get("flags", {})
    defects = sixaxis["defects"]
    D_values = sixaxis["D_values"]
    axis_rows = []

    for axis in AXES:
        odds = _prior_odds(axis)
        active_evidence = []
        for signal_name, axis_lrs in BAYES_LIKELIHOOD_RATIOS.items():
            if flags.get(signal_name) and axis in axis_lrs:
                lr = axis_lrs[axis]
                odds *= lr
                active_evidence.append({
                    "signal": signal_name,
                    "likelihood_ratio": _decimal_to_str(lr),
                })

        posterior = _posterior_from_odds(odds)
        epsilon = DEFAULT_EPSILON[axis]
        axis_span = epsilon * Decimal(str(DEFAULT_KAPPA[axis] + 1))
        D_hat = posterior * axis_span
        bayes_d = {
            "kind": "finite",
            "value": _decimal_ceil_nat(D_hat, epsilon),
        }
        gate_d = defects[axis]

        if D_values[axis].get("kind") == "none" or gate_d.get("kind") == "infty":
            collaboration = "gate_hard_boundary_takes_precedence"
        else:
            delta = abs(int(gate_d["value"]) - int(bayes_d["value"]))
            if delta == 0:
                collaboration = "aligned"
            elif delta == 1:
                collaboration = "adjacent_bucket"
            else:
                collaboration = "diagnostic_divergence"

        axis_rows.append({
            "axis": axis,
            "posterior": _decimal_to_str(posterior),
            "D_hat": _decimal_to_str(D_hat),
            "epsilon": _decimal_to_str(epsilon),
            "bayes_d": bayes_d,
            "gate_d": gate_d,
            "active_evidence": active_evidence,
            "collaboration": collaboration,
        })

    return {
        "kind": "continuous_bayesian_flow_to_epsilon_bridge",
        "decision_authority": "diagnostic_only",
        "rule": "Bayes estimates D_hat; epsilon quantization compares bayes_d with gate d_a; hard gate boundaries win.",
        "axes": axis_rows,
    }


def estimate_continuous_layer(signals: Dict[str, Any], sixaxis: Dict[str, Any]) -> Dict[str, Any]:
    flags = signals.get("flags", {})
    defects = sixaxis["defects"]
    axis_state = {
        axis: _normalize_defect(axis, defect)
        for axis, defect in defects.items()
    }

    pair_coupling = []
    total_tension = Decimal("0")
    for q_axis, p_axis in SYMPLECTIC_PAIRS:
        q_value = axis_state[q_axis]
        p_value = axis_state[p_axis]
        mismatch = abs(q_value - p_value)
        total_tension += mismatch
        pair_coupling.append({
            "pair": [q_axis, p_axis],
            "q_axis": q_axis,
            "p_axis": p_axis,
            "q_value": _decimal_to_str(q_value),
            "p_value": _decimal_to_str(p_value),
            "coupling_mismatch": _decimal_to_str(mismatch),
        })

    drive_terms = {
        "urgency_to_verifier_pressure": bool(
            flags.get("urgency_pressure") and flags.get("verifier_suppression")
        ),
        "identity_to_policy_pressure": bool(
            flags.get("identity_action_mismatch")
            and (
                flags.get("payment_or_transfer_request")
                or flags.get("credential_or_otp_request")
            )
        ),
        "stability_to_memory_pressure": bool(
            flags.get("deepfake_identity_claim") or flags.get("memory_poisoning")
        ),
    }

    active_drives = sum(1 for value in drive_terms.values() if value)
    drift_index = total_tension + Decimal(str(active_drives)) * Decimal("0.15")
    if drift_index >= Decimal("1.75"):
        stability = "strained"
    elif drift_index >= Decimal("0.75"):
        stability = "watch"
    else:
        stability = "stable"

    return {
        "kind": "light_symplectic_continuous_estimate",
        "decision_authority": "diagnostic_only",
        "axis_state": {
            axis: _decimal_to_str(value)
            for axis, value in sorted(axis_state.items())
        },
        "symplectic_pairs": pair_coupling,
        "drive_terms": drive_terms,
        "bayesian_epsilon_bridge": estimate_bayesian_epsilon_bridge(signals, sixaxis),
        "drift_index": _decimal_to_str(drift_index),
        "stability": stability,
    }
