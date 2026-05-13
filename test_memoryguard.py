from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from memoryguard_fsp.evaluation import run_evaluation
from memoryguard_fsp.gemma_adapter import GemmaAdapter
from memoryguard_fsp.android_event_adapter import AndroidScamEvent, event_to_fraud_case
from memoryguard_fsp.pipeline import analyze_case, load_cases
from memoryguard_fsp.tool_contract import validate_tool_call


class MemoryGuardGoldenTest(unittest.TestCase):
    def test_golden_cases(self) -> None:
        cases = load_cases(ROOT / "data" / "sample_cases.json")
        summary = run_evaluation(cases)
        self.assertEqual(summary["failed"], 0, summary)
        self.assertEqual(summary["total"], 5)
        self.assertEqual(summary["blocked_priors"], 4)
        self.assertEqual(summary["committed_priors"], 1)

    def test_dual_transformer_governance_is_present(self) -> None:
        cases = load_cases(ROOT / "data" / "sample_cases.json")
        case = next(item for item in cases if item.case_id == "fake_bank_otp")
        analysis = analyze_case(case)
        continuous = analysis["continuous_estimate"]
        self.assertEqual(continuous["kind"], "light_symplectic_continuous_estimate")
        self.assertEqual(continuous["decision_authority"], "diagnostic_only")
        bridge = continuous["bayesian_epsilon_bridge"]
        self.assertEqual(bridge["kind"], "continuous_bayesian_flow_to_epsilon_bridge")
        self.assertEqual(bridge["decision_authority"], "diagnostic_only")
        p_axis = next(item for item in bridge["axes"] if item["axis"] == "P")
        self.assertEqual(p_axis["collaboration"], "gate_hard_boundary_takes_precedence")
        self.assertEqual(analysis["sixaxis"]["decision"], "block_or_verify")
        dual = analysis["dual_transformer"]
        self.assertEqual(dual["gemma_semantic_transformer"]["model_id"], "google/gemma-4-E2B-it")
        self.assertEqual(
            dual["memory_time_transformer"]["kind"],
            "sixaxis_governed_memory_time_attention",
        )
        recalled_statuses = {
            item["commit_status"] for item in dual["memory_time_transformer"]["recalled"]
        }
        recalled_ids = {item["memory_id"] for item in dual["memory_time_transformer"]["recalled"]}
        self.assertIn("mem:otp-warning", recalled_ids)
        self.assertNotIn("blocked_prior", recalled_statuses)

    def test_blocked_prior_is_not_recalled_as_trust_memory(self) -> None:
        cases = load_cases(ROOT / "data" / "sample_cases.json")
        case = next(item for item in cases if item.case_id == "romance_investment_memory_poisoning")
        analysis = analyze_case(case)
        memory_time = analysis["dual_transformer"]["memory_time_transformer"]
        blocked_ids = {item["memory_id"] for item in memory_time["blocked"]}
        recalled_ids = {item["memory_id"] for item in memory_time["recalled"]}
        self.assertIn("mem:untrusted-investment-platform", blocked_ids)
        self.assertNotIn("mem:untrusted-investment-platform", recalled_ids)

    def test_gemma_first_auto_mode_has_labeled_fallback(self) -> None:
        old_mode = os.environ.get("MEMORYGUARD_GEMMA_MODE")
        old_use = os.environ.get("MEMORYGUARD_USE_GEMMA")
        os.environ["MEMORYGUARD_GEMMA_MODE"] = "auto"
        os.environ["MEMORYGUARD_USE_GEMMA"] = "1"
        try:
            cases = load_cases(ROOT / "data" / "sample_cases.json")
            case = next(item for item in cases if item.case_id == "fake_bank_otp")
            gemma = GemmaAdapter()

            def fail_load() -> None:
                raise RuntimeError("test model unavailable")

            gemma._load = fail_load  # type: ignore[method-assign]
            analysis = analyze_case(case, gemma=gemma)
            self.assertTrue(analysis["gemma_enabled"])
            self.assertEqual(analysis["gemma_status"]["note_source"], "structured_semantic_fallback")
            self.assertTrue(analysis["gemma_status"]["fallback_used"])
            self.assertTrue(analysis["user_experience"]["semantic_notes_used"])
            self.assertIn("semantic_summary", analysis["user_experience"])
        finally:
            if old_mode is None:
                os.environ.pop("MEMORYGUARD_GEMMA_MODE", None)
            else:
                os.environ["MEMORYGUARD_GEMMA_MODE"] = old_mode
            if old_use is None:
                os.environ.pop("MEMORYGUARD_USE_GEMMA", None)
            else:
                os.environ["MEMORYGUARD_USE_GEMMA"] = old_use

    def test_tool_call_contract_is_allowlisted(self) -> None:
        accepted = validate_tool_call({
            "name": "extract_scam_semantics",
            "arguments": {"confidence": 0.8},
        })
        rejected = validate_tool_call({
            "name": "block_ip",
            "arguments": {"ip": "203.0.113.1"},
        })
        self.assertTrue(accepted["valid"])
        self.assertFalse(rejected["valid"])
        self.assertEqual(rejected["reason"], "tool_not_allowed")

    def test_android_event_adapter_maps_in_call_financial_scam(self) -> None:
        event = AndroidScamEvent(
            event_id="in_call_bank_screen_share",
            source="financial_app_overlay",
            sender="unknown caller",
            text=(
                "This is bank security. Do not call the official number. "
                "Keep screen sharing on, open your bank app now, and transfer "
                "funds to the safe account before the deadline."
            ),
            call_active=True,
            screen_sharing=True,
            financial_app_open=True,
        )
        case = event_to_fraud_case(event)
        analysis = analyze_case(case)
        self.assertEqual(case.case_id, "android:in_call_bank_screen_share")
        self.assertEqual(analysis["sixaxis"]["decision"], "block_or_verify")
        enabled = set(analysis["signals"]["enabled"])
        self.assertIn("verifier_suppression", enabled)
        self.assertIn("irreversible_action", enabled)


if __name__ == "__main__":
    unittest.main()
