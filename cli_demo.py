from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from memoryguard_fsp.evaluation import run_evaluation
from memoryguard_fsp.pipeline import analyze_case, load_cases
from memoryguard_fsp.utils import write_json


def main() -> int:
    parser = argparse.ArgumentParser(description="MemoryGuard-FSP Gemma 4 Good demo")
    parser.add_argument("--cases", default=str(ROOT / "data" / "sample_cases.json"))
    parser.add_argument("--case-id", default="")
    parser.add_argument("--output", default=str(ROOT / "outputs" / "demo_results.json"))
    parser.add_argument("--gemma-mode", choices=["off", "auto", "require"], default="")
    args = parser.parse_args()

    if args.gemma_mode:
        os.environ["MEMORYGUARD_GEMMA_MODE"] = args.gemma_mode
        os.environ["MEMORYGUARD_USE_GEMMA"] = "1" if args.gemma_mode != "off" else "0"

    cases = load_cases(args.cases)
    if args.case_id:
        selected = [case for case in cases if case.case_id == args.case_id]
        if not selected:
            print(json.dumps({"error": f"case_id not found: {args.case_id}"}, ensure_ascii=False))
            return 2
        result = analyze_case(selected[0])
        write_json(Path(args.output), result)
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0

    summary = run_evaluation(cases)
    write_json(Path(args.output), summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
