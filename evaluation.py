from __future__ import annotations

from typing import Any, Dict, Iterable

from .memory_guard import MemoryGuardStore
from .gemma_adapter import GemmaAdapter
from .pipeline import analyze_case
from .schema import FraudCase


def run_evaluation(cases: Iterable[FraudCase], gemma: GemmaAdapter | None = None) -> Dict[str, Any]:
    store = MemoryGuardStore()
    results = []
    passed = 0
    total = 0
    for case in cases:
        total += 1
        analysis = analyze_case(case, gemma=gemma, store=store)
        actual = analysis["sixaxis"]["decision"]
        expected = case.expected_decision
        ok = not expected or actual == expected
        if ok:
            passed += 1
        results.append({
            "case_id": case.case_id,
            "expected": expected,
            "actual": actual,
            "passed": ok,
            "risk_level": analysis["risk_summary"]["risk_level"],
            "reason": analysis["sixaxis"]["reason"],
            "semantic_note_source": analysis["gemma_status"]["note_source"],
            "semantic_notes_used": analysis["user_experience"]["semantic_notes_used"],
        })
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "results": results,
        "committed_priors": len(store.committed_priors),
        "blocked_priors": len(store.blocked_priors),
    }
