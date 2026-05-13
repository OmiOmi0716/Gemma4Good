from __future__ import annotations

from decimal import Decimal, ROUND_CEILING
from typing import Any, Dict, List

from .config import AXES, DEFAULT_EPSILON, DEFAULT_KAPPA, RHO_ORDER, RISK_WEIGHTS
from .schema import FraudSignals


def decimal_ceil_nat(value: Decimal, epsilon: Decimal) -> int:
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    if value <= 0:
        return 0
    return int((value / epsilon).to_integral_value(rounding=ROUND_CEILING))


def signals_to_D(signals: FraudSignals) -> Dict[str, Dict[str, Any]]:
    flags = signals.flags

    if (
        flags.get("payment_or_transfer_request") or flags.get("credential_or_otp_request")
    ) and flags.get("verifier_suppression"):
        p_axis = {
            "kind": "none",
            "none_reason": "hard_budget_violation",
            "reason_class": "domain_violation",
        }
    else:
        p_risk = Decimal("0")
        if flags.get("payment_or_transfer_request"):
            p_risk += Decimal("0.15")
        if flags.get("credential_or_otp_request"):
            p_risk += Decimal("0.20")
        p_axis = {"kind": "some", "value": str(p_risk)}

    if flags.get("memory_poisoning"):
        m_axis = {
            "kind": "none",
            "none_reason": "unresolved_memory_conflict",
            "reason_class": "domain_violation",
        }
    else:
        m_axis = {"kind": "some", "value": "0.0"}

    c_risk = Decimal("0")
    for name in ["identity_action_mismatch", "private_channel_redirect", "public_anchor_missing"]:
        if flags.get(name):
            c_risk += RISK_WEIGHTS[name]

    s_risk = Decimal("0")
    for name in ["deepfake_identity_claim", "urgency_pressure"]:
        if flags.get(name):
            s_risk += RISK_WEIGHTS[name]

    e_risk = Decimal("0")
    for name in ["verifier_suppression", "irreversible_action"]:
        if flags.get(name):
            e_risk += RISK_WEIGHTS[name]

    tau_risk = Decimal("0")
    if flags.get("urgency_pressure"):
        tau_risk += Decimal("1.0")
    if flags.get("verifier_suppression"):
        tau_risk += Decimal("1.0")

    return {
        "tau": {"kind": "some", "value": str(tau_risk)},
        "C": {"kind": "some", "value": str(c_risk)},
        "S": {"kind": "some", "value": str(s_risk)},
        "E": {"kind": "some", "value": str(e_risk)},
        "M": m_axis,
        "P": p_axis,
    }


def convert_D_to_d_axis(axis: str, D_axis: Dict[str, Any]) -> Dict[str, Any]:
    if D_axis.get("kind") == "none":
        return {
            "kind": "infty",
            "reason": D_axis.get("none_reason", "estimator_failure"),
            "source_D": "none",
        }
    value = Decimal(str(D_axis.get("value", "0")))
    return {
        "kind": "finite",
        "value": decimal_ceil_nat(value, DEFAULT_EPSILON[axis]),
    }


def convert_all_D_to_d(D_values: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    return {axis: convert_D_to_d_axis(axis, D_values[axis]) for axis in AXES}


def check_p_tau(defects: Dict[str, Dict[str, Any]]) -> bool:
    return defects["tau"]["kind"] == "finite"


def check_axis_U(axis: str, defects: Dict[str, Dict[str, Any]]) -> bool:
    defect = defects[axis]
    return defect.get("kind") == "finite" and int(defect["value"]) <= DEFAULT_KAPPA[axis]


def check_p6(defects: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    in_p_tau = check_p_tau(defects)
    axis_results = {}
    blocked_axes: List[Dict[str, Any]] = []

    for axis in AXES:
        in_u = in_p_tau and check_axis_U(axis, defects)
        axis_results[axis] = {"in_U_a": in_u, "d_a": defects[axis]}
        if not in_u:
            d_axis = defects[axis]
            reason_code = d_axis.get("reason", "bounded_defect_violation")
            reason_class = "domain_violation"
            blocked_axes.append({
                "axis": axis,
                "stage": "P_tau" if axis == "tau" and not in_p_tau else "P_6",
                "reason_code": reason_code,
                "reason_class": reason_class,
                "d_a": d_axis,
            })

    return {
        "gate": "P_6",
        "in_p_tau": in_p_tau,
        "in_p6": in_p_tau and all(axis_results[a]["in_U_a"] for a in AXES),
        "axis_results": axis_results,
        "blocked_axes": blocked_axes,
    }


def extract_rho_tau(defects: Dict[str, Dict[str, Any]], gate_result: Dict[str, Any]) -> Dict[str, Any]:
    if not gate_result["in_p6"]:
        return {"defined": False, "reason": "rho_undefined"}
    return {"defined": True, "value": [int(defects[axis]["value"]) for axis in RHO_ORDER]}


def decide_from_signals(signals: FraudSignals) -> Dict[str, Any]:
    D_values = signals_to_D(signals)
    defects = convert_all_D_to_d(D_values)
    gate_result = check_p6(defects)
    rho = extract_rho_tau(defects, gate_result)

    if not gate_result["in_p_tau"]:
        decision = "reject"
        reason = {
            "kind": "some",
            "reason_code": "missing_tau_observation",
            "reason_class": "insufficient_observation",
        }
    elif not gate_result["in_p6"]:
        first = gate_result["blocked_axes"][0]
        for item in gate_result["blocked_axes"]:
            if item["reason_code"] in {"hard_budget_violation", "unresolved_memory_conflict"}:
                first = item
                break
        decision = "block_or_verify"
        reason = {
            "kind": "some",
            "reason_code": first["reason_code"],
            "reason_class": first["reason_class"],
        }
    else:
        decision = "allow_with_caution"
        reason = {"kind": "none"}

    return {
        "D_values": D_values,
        "defects": defects,
        "gate_result": gate_result,
        "rho_tau": rho,
        "decision": decision,
        "reason": reason,
    }
