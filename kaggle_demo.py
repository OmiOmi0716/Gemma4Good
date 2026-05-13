"""Kaggle entry script for Gemma 4 Good Hackathon.

Run in a Kaggle notebook:

    !python kaggle/kaggle_demo.py

Gemma-first semantic mode:

    The script defaults to MEMORYGUARD_GEMMA_MODE=auto. It attempts Gemma 4
    E2B semantic notes first, then uses a clearly labeled structured fallback
    if model weights or transformers are unavailable.

The safety decision remains governed by the rule + Six-Axis gate, so the demo
still runs without GPU/model access.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

os.environ.setdefault("MEMORYGUARD_USE_GEMMA", "1")
os.environ.setdefault("MEMORYGUARD_GEMMA_MODE", "auto")
os.environ.setdefault("MEMORYGUARD_ALLOW_MODEL_LOAD", "0")

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from memoryguard_fsp.evaluation import run_evaluation
from memoryguard_fsp.gemma_adapter import GemmaAdapter
from memoryguard_fsp.pipeline import analyze_case, load_cases
from memoryguard_fsp.utils import write_json


def main() -> int:
    cases = load_cases(ROOT / "data" / "sample_cases.json")
    gemma = GemmaAdapter()
    summary = run_evaluation(cases, gemma=gemma)
    showcase_case = next(case for case in cases if case.case_id == "fake_bank_otp")
    showcase = analyze_case(showcase_case, gemma=gemma)
    write_json(ROOT / "outputs" / "kaggle_demo_summary.json", summary)
    write_json(ROOT / "outputs" / "kaggle_gemma_showcase.json", showcase)
    summary["showcase"] = {
        "case_id": showcase["case_id"],
        "decision": showcase["sixaxis"]["decision"],
        "gemma_status": showcase["gemma_status"],
        "semantic_summary": showcase["user_experience"]["semantic_summary"],
        "recommended_action": showcase["risk_summary"]["recommended_action"],
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
