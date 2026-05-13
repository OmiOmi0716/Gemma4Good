from __future__ import annotations

from typing import Any, Dict, List


GEMMA_TOOL_SCHEMAS: List[Dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "extract_scam_semantics",
            "description": "Extract structured scam-script evidence from a conversation.",
            "parameters": {
                "type": "object",
                "properties": {
                    "identity_action_mismatch": {"type": "boolean"},
                    "verifier_suppression": {"type": "boolean"},
                    "urgency_pressure": {"type": "boolean"},
                    "irreversible_action": {"type": "boolean"},
                    "public_anchor_bypass": {"type": "boolean"},
                    "memory_poisoning": {"type": "boolean"},
                    "evidence": {"type": "array", "items": {"type": "string"}},
                    "safe_action": {"type": "string"},
                    "confidence": {"type": "number"},
                },
                "required": [
                    "identity_action_mismatch",
                    "verifier_suppression",
                    "urgency_pressure",
                    "irreversible_action",
                    "public_anchor_bypass",
                    "memory_poisoning",
                    "evidence",
                    "safe_action",
                    "confidence",
                ],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "prepare_user_warning",
            "description": "Prepare a local user-facing warning. This does not execute external actions.",
            "parameters": {
                "type": "object",
                "properties": {
                    "risk_level": {"type": "string"},
                    "why_blocked": {"type": "array", "items": {"type": "string"}},
                    "unsafe_memory_prevented": {"type": "string"},
                    "safe_next_step": {"type": "string"},
                },
                "required": [
                    "risk_level",
                    "why_blocked",
                    "unsafe_memory_prevented",
                    "safe_next_step",
                ],
            },
        },
    },
]


ALLOWED_TOOL_NAMES = {
    item["function"]["name"]
    for item in GEMMA_TOOL_SCHEMAS
    if item.get("type") == "function" and "function" in item
}


def get_gemma_tool_schemas() -> List[Dict[str, Any]]:
    return GEMMA_TOOL_SCHEMAS


def validate_tool_call(tool_call: Dict[str, Any]) -> Dict[str, Any]:
    """Validate a Gemma tool-call-style object before the app handles it.

    Gemma proposes structured calls. MemoryGuard never lets model text execute
    arbitrary code; the app accepts only a small allow-list of local tools.
    """
    name = str(tool_call.get("name", ""))
    args = tool_call.get("arguments", {})
    if name not in ALLOWED_TOOL_NAMES:
        return {
            "valid": False,
            "reason": "tool_not_allowed",
            "allowed_tools": sorted(ALLOWED_TOOL_NAMES),
        }
    if not isinstance(args, dict):
        return {
            "valid": False,
            "reason": "arguments_must_be_object",
            "allowed_tools": sorted(ALLOWED_TOOL_NAMES),
        }
    return {
        "valid": True,
        "tool_name": name,
        "execution_policy": "local_allowlist_only",
    }


def tool_contract_summary() -> Dict[str, Any]:
    return {
        "kind": "gemma4_native_tool_calling_contract",
        "allowed_tools": sorted(ALLOWED_TOOL_NAMES),
        "safety_boundary": (
            "Gemma may propose structured tool calls, but MemoryGuard validates "
            "the call and maps it only to local allow-listed functions. No raw "
            "model output executes code or performs external counter-actions."
        ),
    }
