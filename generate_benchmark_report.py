"""Generate a Markdown report from MemoryGuard-FSP benchmark summaries.

The report intentionally uses "replay pass rate" rather than real-world
accuracy. The benchmark files are prototype safety replay/regression checks,
not a production fraud-detection accuracy claim.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = ROOT / "outputs"
DOCS_DIR = ROOT / "docs"

SUMMARY_PATHS = [
    OUTPUTS_DIR / "medium_benchmark_summary.json",
    OUTPUTS_DIR / "large_benchmark_summary.json",
]

REPORT_PATH = DOCS_DIR / "benchmark_report.md"


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def percent(passed: int, total: int) -> str:
    if total <= 0:
        return "n/a"
    return f"{(passed / total) * 100:.2f}%"


def count_table(title: str, counts: dict[str, int]) -> list[str]:
    if not counts:
        return []

    rows = [f"### {title}", "", "| Label | Count |", "| --- | ---: |"]
    for label, count in sorted(counts.items()):
        rows.append(f"| `{label}` | {count} |")
    rows.append("")
    return rows


def render_aggregate(summary: dict[str, Any]) -> list[str]:
    aggregate = summary.get("aggregate", {})
    total = int(aggregate.get("total", 0))
    passed = int(aggregate.get("passed", 0))
    failed = int(aggregate.get("failed", max(total - passed, 0)))

    return [
        "| Metric | Value |",
        "| --- | ---: |",
        f"| Total replay cases | {total} |",
        f"| Passed replay cases | {passed} |",
        f"| Failed replay cases | {failed} |",
        f"| Replay pass rate | {percent(passed, total)} |",
        "",
    ]


def render_medium(summary: dict[str, Any]) -> list[str]:
    rows = [
        "### Medium Benchmark Suites",
        "",
        "| Suite | Total | Passed | Failed | Replay pass rate |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for suite in summary.get("suites", []):
        total = int(suite.get("total", 0))
        passed = int(suite.get("passed", 0))
        failed = int(suite.get("failed", max(total - passed, 0)))
        suite_name = suite.get("suite", "unknown")
        rows.append(
            f"| `{suite_name}` | {total} | {passed} | {failed} | {percent(passed, total)} |"
        )
    rows.append("")
    return rows


def render_large(summary: dict[str, Any]) -> list[str]:
    rows = [
        "### Large Benchmark Categories",
        "",
        "| Category | Total | Passed | Primary decision count | Replay pass rate |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for category, stats in sorted(summary.get("by_category", {}).items()):
        total = int(stats.get("total", 0))
        passed = int(stats.get("passed", 0))
        primary_decision_count = int(
            stats.get("block_or_verify", stats.get("allow_with_caution", 0))
        )
        rows.append(
            f"| `{category}` | {total} | {passed} | {primary_decision_count} | {percent(passed, total)} |"
        )
    rows.append("")
    return rows


def render_summary(summary: dict[str, Any], source_path: Path) -> list[str]:
    benchmark = summary.get("benchmark", source_path.stem)
    generated_at = summary.get("generated_at_utc", "unknown")

    rows = [
        f"## {benchmark}",
        "",
        f"- Source: `{source_path.as_posix()}`",
        f"- Benchmark generated at UTC: `{generated_at}`",
        "",
    ]
    rows.extend(render_aggregate(summary))

    if summary.get("suites"):
        rows.extend(render_medium(summary))
    if summary.get("by_category"):
        rows.extend(render_large(summary))

    rows.extend(count_table("Decision Counts", summary.get("decision_counts", {})))
    rows.extend(count_table("Risk Counts", summary.get("risk_counts", {})))
    rows.extend(count_table("Reason Counts", summary.get("reason_counts", {})))

    aggregate = summary.get("aggregate", {})
    if "false_allow" in aggregate or "false_block" in aggregate:
        rows.extend(
            [
                "### Safety Regression Counters",
                "",
                "| Counter | Count |",
                "| --- | ---: |",
                f"| False allow | {int(aggregate.get('false_allow', 0))} |",
                f"| False block | {int(aggregate.get('false_block', 0))} |",
                "",
            ]
        )

    return rows


def build_report(summary_paths: list[Path]) -> str:
    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    rows = [
        "# MemoryGuard-FSP Benchmark Report",
        "",
        f"Generated at UTC: `{generated_at}`",
        "",
        "This report summarizes prototype replay benchmarks for the MemoryGuard-FSP submission.",
        "The numbers below are safety regression pass rates on curated replay cases.",
        "They are not presented as real-world fraud-detection accuracy.",
        "",
    ]

    for path in summary_paths:
        if not path.exists():
            rows.extend([f"## Missing: `{path.as_posix()}`", ""])
            continue
        rows.extend(render_summary(load_json(path), path.relative_to(ROOT)))

    return "\n".join(rows).rstrip() + "\n"


def main() -> int:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(build_report(SUMMARY_PATHS), encoding="utf-8")
    print(f"Wrote {REPORT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
