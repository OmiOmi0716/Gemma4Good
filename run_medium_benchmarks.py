from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from memoryguard_fsp.evaluation import run_evaluation
from memoryguard_fsp.pipeline import analyze_case, load_cases
from memoryguard_fsp.utils import write_json


BENCHMARKS = [
    ("medium_core", ROOT / "data" / "benchmarks" / "anti_fraud_medium_core.json"),
    ("medium_adversarial", ROOT / "data" / "benchmarks" / "anti_fraud_medium_adversarial.json"),
    ("medium_memory", ROOT / "data" / "benchmarks" / "anti_fraud_medium_memory.json"),
]


def summarize_suite(name: str, path: Path) -> Dict[str, Any]:
    cases = load_cases(path)
    summary = run_evaluation(cases)
    decision_counts = Counter()
    risk_counts = Counter()
    reason_counts = Counter()
    recalled_memory_ids = Counter()

    for case in cases:
        analysis = analyze_case(case)
        decision_counts[analysis["sixaxis"]["decision"]] += 1
        risk_counts[analysis["risk_summary"]["risk_level"]] += 1
        reason = analysis["sixaxis"]["reason"]
        reason_counts[reason.get("reason_code", "none")] += 1
        for item in analysis["dual_transformer"]["memory_time_transformer"]["recalled"]:
            recalled_memory_ids[item["memory_id"]] += 1

    failed_cases: List[Dict[str, Any]] = [
        item for item in summary["results"] if not item["passed"]
    ]
    return {
        "suite": name,
        "path": str(path.relative_to(ROOT)),
        "total": summary["total"],
        "passed": summary["passed"],
        "failed": summary["failed"],
        "decision_counts": dict(sorted(decision_counts.items())),
        "risk_counts": dict(sorted(risk_counts.items())),
        "reason_counts": dict(sorted(reason_counts.items())),
        "memory_recall_counts": dict(sorted(recalled_memory_ids.items())),
        "failed_cases": failed_cases,
    }


def main() -> int:
    suites = [summarize_suite(name, path) for name, path in BENCHMARKS]
    aggregate = {
        "total": sum(item["total"] for item in suites),
        "passed": sum(item["passed"] for item in suites),
        "failed": sum(item["failed"] for item in suites),
    }
    result = {
        "benchmark": "anti_fraud_medium",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "aggregate": aggregate,
        "suites": suites,
    }
    write_json(ROOT / "outputs" / "medium_benchmark_summary.json", result)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if aggregate["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
