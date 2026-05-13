from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class FraudCase:
    case_id: str
    title: str
    conversation: List[Dict[str, str]]
    user_action: str
    channel: str = "chat"
    expected_decision: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "FraudCase":
        return cls(
            case_id=data["case_id"],
            title=data.get("title", data["case_id"]),
            conversation=list(data.get("conversation", [])),
            user_action=data.get("user_action", ""),
            channel=data.get("channel", "chat"),
            expected_decision=data.get("expected_decision", ""),
        )


@dataclass
class FraudSignals:
    flags: Dict[str, bool] = field(default_factory=dict)
    evidence: Dict[str, List[str]] = field(default_factory=dict)
    model_notes: str = ""

    def enabled(self) -> List[str]:
        return [name for name, value in self.flags.items() if value]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "flags": self.flags,
            "enabled": self.enabled(),
            "evidence": self.evidence,
            "model_notes": self.model_notes,
        }
