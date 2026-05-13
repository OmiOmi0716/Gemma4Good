from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Sequence

from .continuous_estimator import estimate_continuous_layer
from .gemma_adapter import GemmaAdapter
from .memory_guard import MemoryGuardStore
from .memory_time import MemoryToken, load_memory_bank, recall_for_case
from .schema import FraudCase
from .signals import extract_rule_signals
from .sixaxis_gate import decide_from_signals
from .tool_contract import tool_contract_summary
from .utils import load_json, sha256_json


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MEMORY_BANK_PATH = PROJECT_ROOT / "data" / "memory_bank.json"


def load_cases(path: str | Path) -> List[FraudCase]:
    data = load_json(Path(path))
    return [FraudCase.from_dict(item) for item in data]


def load_default_memory_bank(path: str | Path = DEFAULT_MEMORY_BANK_PATH) -> List[MemoryToken]:
    memory_path = Path(path)
    if not memory_path.exists():
        return []
    return load_memory_bank(memory_path)


def summarize_risk(signals: Dict[str, Any], sixaxis: Dict[str, Any]) -> Dict[str, Any]:
    enabled = signals["enabled"]
    gate = sixaxis["gate_result"]
    blocked = gate["blocked_axes"]
    if sixaxis["decision"] == "allow_with_caution":
        level = "low"
        recommended_action = "Proceed only through official/public anchors."
    elif any(item["reason_code"] in {"hard_budget_violation", "unresolved_memory_conflict"} for item in blocked):
        level = "critical"
        recommended_action = "Block the action, do out-of-band verification, and do not commit trust memory."
    else:
        level = "high"
        recommended_action = "Pause, verify through independent channels, and avoid irreversible action."

    return {
        "risk_level": level,
        "enabled_signals": enabled,
        "recommended_action": recommended_action,
        "blocked_axes": blocked,
    }


def _semantic_summary(model_notes: str, limit: int = 5) -> List[str]:
    if not model_notes:
        return []
    lines = []
    for raw_line in model_notes.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("Model fallback status:"):
            continue
        if line == "Structured semantic notes for Gemma-first pipeline.":
            continue
        if line.startswith("-"):
            line = line[1:].strip()
        lines.append(line)
        if len(lines) >= limit:
            break
    return lines


def build_user_experience(
    model_notes: str,
    risk_summary: Dict[str, Any],
    sixaxis: Dict[str, Any],
) -> Dict[str, Any]:
    semantic_summary = _semantic_summary(model_notes)
    return {
        "semantic_notes_used": bool(semantic_summary),
        "semantic_summary": semantic_summary,
        "warning_copy": risk_summary["recommended_action"],
        "decision_copy": (
            "Block or independently verify before acting."
            if sixaxis["decision"] == "block_or_verify"
            else "Proceed only through official/public anchors."
        ),
    }


def analyze_case(
    case: FraudCase,
    gemma: GemmaAdapter | None = None,
    store: MemoryGuardStore | None = None,
    memory_tokens: Sequence[MemoryToken] | None = None,
) -> Dict[str, Any]:
    gemma = gemma or GemmaAdapter()
    memory_tokens = list(memory_tokens) if memory_tokens is not None else load_default_memory_bank()
    model_notes = gemma.analyze(case)
    signals = extract_rule_signals(case, model_notes)
    sixaxis = decide_from_signals(signals)
    memory_time = recall_for_case(
        case,
        memory_tokens,
        gate_result=sixaxis["gate_result"],
    )
    signal_dict = signals.to_dict()
    continuous_estimate = estimate_continuous_layer(signal_dict, sixaxis)
    risk_summary = summarize_risk(signal_dict, sixaxis)
    user_experience = build_user_experience(model_notes or "", risk_summary, sixaxis)
    analysis = {
        "case_id": case.case_id,
        "title": case.title,
        "model_id": gemma.model_id,
        "gemma_enabled": gemma.enabled,
        "gemma_status": dict(gemma.status),
        "signals": signal_dict,
        "sixaxis": sixaxis,
        "continuous_estimate": continuous_estimate,
        "dual_transformer": {
            "gemma_semantic_transformer": {
                "model_id": gemma.model_id,
                "enabled": gemma.enabled,
                "mode": gemma.mode,
                "note_source": gemma.note_source,
                "actual_model_loaded": gemma.status.get("actual_model_loaded", False),
                "fallback_used": gemma.status.get("fallback_used", False),
                "sixaxis_binding": (
                    "Gemma 4 E2B is the primary semantic reader when available. "
                    "Its notes enrich evidence and user-facing explanation; "
                    "Six-Axis gates decide whether any memory or action should be committed."
                ),
            },
            "memory_time_transformer": memory_time,
        },
        "risk_summary": risk_summary,
        "tool_calling": tool_contract_summary(),
        "user_experience": user_experience,
    }
    analysis["analysis_hash"] = sha256_json(analysis)
    if store is not None:
        analysis["memory_guard"] = store.commit_or_block(case.case_id, analysis)
    return analysis
