from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class MemoryGuardStore:
    """Minimal future-prior store for demo use.

    The store deliberately separates observed evidence from committed trust.
    Fraudulent or unverified identities may be logged as evidence, but must not
    become future priors unless the gate allows them.
    """

    committed_priors: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    blocked_priors: List[Dict[str, Any]] = field(default_factory=list)

    def commit_or_block(self, case_id: str, analysis: Dict[str, Any]) -> Dict[str, Any]:
        decision = analysis["sixaxis"]["decision"]
        record = {
            "case_id": case_id,
            "decision": decision,
            "reason": analysis["sixaxis"]["reason"],
            "summary": analysis["risk_summary"],
        }

        if decision == "allow_with_caution":
            self.committed_priors[case_id] = record
            return {"commit_status": "strong_commit_mock", "record": record}

        self.blocked_priors.append(record)
        return {"commit_status": "blocked_future_prior", "record": record}
