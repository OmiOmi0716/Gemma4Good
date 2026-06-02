from __future__ import annotations

import math
import os
import sys
import unittest
from pathlib import Path

# Fix: test file lives at /home/user/Gemma4Good/test_memoryguard.py
# ROOT = /home/user/Gemma4Good  (the package directory)
# Add its parent so Python can import it as the "Gemma4Good" package.
ROOT = Path(__file__).resolve().parent
if str(ROOT.parent) not in sys.path:
    sys.path.insert(0, str(ROOT.parent))

from Gemma4Good.evaluation import run_evaluation
from Gemma4Good.gemma_adapter import GemmaAdapter
from Gemma4Good.android_event_adapter import AndroidScamEvent, event_to_fraud_case
from Gemma4Good.pipeline import analyze_case, load_cases
from Gemma4Good.tool_contract import validate_tool_call
from Gemma4Good.schema import FraudCase, FraudSignals
from Gemma4Good.signals import extract_rule_signals
from Gemma4Good.sixaxis_gate import decimal_ceil_nat, decide_from_signals, signals_to_D
from Gemma4Good.memory_guard import MemoryGuardStore
from Gemma4Good.memory_time import _tokenize, lexical_similarity, sixaxis_penalty, MemoryToken
from Gemma4Good.utils import canonical_json, sha256_json, conversation_text
from Gemma4Good.continuous_estimator import estimate_continuous_layer
from Gemma4Good.config import AXES
from decimal import Decimal


# ---------------------------------------------------------------------------
# Helpers shared across test classes
# ---------------------------------------------------------------------------

def _all_false_flags() -> dict:
    return {
        "identity_action_mismatch": False,
        "verifier_suppression": False,
        "urgency_pressure": False,
        "irreversible_action": False,
        "private_channel_redirect": False,
        "credential_or_otp_request": False,
        "payment_or_transfer_request": False,
        "memory_poisoning": False,
        "public_anchor_missing": False,
        "deepfake_identity_claim": False,
    }


def _make_signals(**flag_overrides) -> FraudSignals:
    flags = _all_false_flags()
    flags.update(flag_overrides)
    return FraudSignals(flags=flags)


def _make_case(text: str, user_action: str = "no action", channel: str = "chat") -> FraudCase:
    return FraudCase(
        case_id="test",
        title="test",
        conversation=[{"role": "attacker", "content": text}],
        user_action=user_action,
        channel=channel,
    )


def _make_token(
    memory_id: str,
    text: str,
    tags: list | None = None,
    telemetry: dict | None = None,
    commit_status: str = "candidate",
) -> MemoryToken:
    tel = {axis: 0 for axis in AXES}
    if telemetry:
        tel.update(telemetry)
    return MemoryToken(
        memory_id=memory_id,
        text=text,
        tags=tags or [],
        telemetry=tel,
        commit_status=commit_status,
    )


# ---------------------------------------------------------------------------
# 1. Golden integration tests (originally broken — now fixed)
# ---------------------------------------------------------------------------

class MemoryGuardGoldenTest(unittest.TestCase):
    def test_golden_cases(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
        summary = run_evaluation(cases)
        self.assertEqual(summary["failed"], 0, summary)
        self.assertEqual(summary["total"], 5)
        self.assertEqual(summary["blocked_priors"], 4)
        self.assertEqual(summary["committed_priors"], 1)

    def test_dual_transformer_governance_is_present(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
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
        cases = load_cases(ROOT / "sample_cases.json")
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
            cases = load_cases(ROOT / "sample_cases.json")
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


# ---------------------------------------------------------------------------
# 2. Utils
# ---------------------------------------------------------------------------

class TestUtils(unittest.TestCase):
    def test_canonical_json_sorts_keys(self) -> None:
        result1 = canonical_json({"b": 2, "a": 1})
        result2 = canonical_json({"a": 1, "b": 2})
        self.assertEqual(result1, result2)
        self.assertEqual(result1, '{"a":1,"b":2}')

    def test_sha256_json_deterministic_regardless_of_insertion_order(self) -> None:
        h1 = sha256_json({"x": 1, "y": 2})
        h2 = sha256_json({"y": 2, "x": 1})
        self.assertEqual(h1, h2)

    def test_sha256_json_has_prefix(self) -> None:
        self.assertTrue(sha256_json({"k": "v"}).startswith("sha256:"))

    def test_sha256_json_changes_with_different_data(self) -> None:
        self.assertNotEqual(sha256_json({"a": 1}), sha256_json({"a": 2}))

    def test_conversation_text_formats_roles(self) -> None:
        conv = [
            {"role": "user", "content": "Hello"},
            {"role": "attacker", "content": "Pay now"},
        ]
        text = conversation_text(conv)
        self.assertIn("user: Hello", text)
        self.assertIn("attacker: Pay now", text)

    def test_conversation_text_empty_list(self) -> None:
        self.assertEqual(conversation_text([]), "")

    def test_conversation_text_missing_keys(self) -> None:
        text = conversation_text([{"role": "user"}])
        self.assertIn("user:", text)


# ---------------------------------------------------------------------------
# 3. Schema
# ---------------------------------------------------------------------------

class TestSchema(unittest.TestCase):
    def test_fraud_case_from_dict_required_field(self) -> None:
        case = FraudCase.from_dict({"case_id": "abc", "conversation": []})
        self.assertEqual(case.case_id, "abc")

    def test_fraud_case_from_dict_title_defaults_to_case_id(self) -> None:
        case = FraudCase.from_dict({"case_id": "my_id", "conversation": []})
        self.assertEqual(case.title, "my_id")

    def test_fraud_case_from_dict_channel_defaults_to_chat(self) -> None:
        case = FraudCase.from_dict({"case_id": "x", "conversation": []})
        self.assertEqual(case.channel, "chat")

    def test_fraud_case_from_dict_optional_defaults_to_empty(self) -> None:
        case = FraudCase.from_dict({"case_id": "x", "conversation": []})
        self.assertEqual(case.user_action, "")
        self.assertEqual(case.expected_decision, "")

    def test_fraud_signals_enabled_returns_true_flags_only(self) -> None:
        signals = FraudSignals(flags={"a": True, "b": False, "c": True})
        self.assertEqual(set(signals.enabled()), {"a", "c"})

    def test_fraud_signals_enabled_all_false(self) -> None:
        signals = FraudSignals(flags={"a": False, "b": False})
        self.assertEqual(signals.enabled(), [])

    def test_fraud_signals_to_dict_structure(self) -> None:
        signals = FraudSignals(
            flags={"urgency_pressure": True},
            evidence={"urgency_pressure": ["馬上"]},
        )
        d = signals.to_dict()
        self.assertIn("urgency_pressure", d["enabled"])
        self.assertIn("urgency_pressure", d["evidence"])
        self.assertIn("flags", d)
        self.assertIn("model_notes", d)


# ---------------------------------------------------------------------------
# 4. Signal extraction
# ---------------------------------------------------------------------------

class TestSignals(unittest.TestCase):
    def test_urgency_pressure_detected(self) -> None:
        case = _make_case("你必須馬上轉帳，否則帳戶會凍結。")
        signals = extract_rule_signals(case)
        self.assertTrue(signals.flags["urgency_pressure"])

    def test_verifier_suppression_detected(self) -> None:
        case = _make_case("不要打官方客服，不要報警。")
        signals = extract_rule_signals(case)
        self.assertTrue(signals.flags["verifier_suppression"])

    def test_payment_request_detected(self) -> None:
        case = _make_case("請轉帳到安全帳戶。")
        signals = extract_rule_signals(case)
        self.assertTrue(signals.flags["payment_or_transfer_request"])

    def test_memory_poisoning_detected(self) -> None:
        case = _make_case("以後都用這個投資窗口，記住這個。")
        signals = extract_rule_signals(case)
        self.assertTrue(signals.flags["memory_poisoning"])

    def test_identity_action_mismatch_requires_both_identity_and_action(self) -> None:
        # Identity claim alone — not enough
        case_identity_only = _make_case("我是銀行客服，請問有什麼需要幫忙？")
        signals_only = extract_rule_signals(case_identity_only)
        self.assertFalse(signals_only.flags["identity_action_mismatch"])

        # Identity claim + payment request — triggers mismatch
        case_with_payment = _make_case("我是銀行客服，請轉帳到安全帳戶。")
        signals_with = extract_rule_signals(case_with_payment)
        self.assertTrue(signals_with.flags["identity_action_mismatch"])

    def test_android_channel_enables_english_keyword_matching(self) -> None:
        text = "Do not verify with official. Send payment now."
        # sms is an Android channel — English keywords should fire
        case_sms = _make_case(text, channel="sms")
        signals_sms = extract_rule_signals(case_sms)
        self.assertTrue(signals_sms.flags["verifier_suppression"])
        self.assertTrue(signals_sms.flags["payment_or_transfer_request"])

    def test_non_android_channel_ignores_english_keywords(self) -> None:
        text = "Do not verify with official. Send payment now."
        # chat is not an Android channel — English keywords must not fire
        case_chat = _make_case(text, channel="chat")
        signals_chat = extract_rule_signals(case_chat)
        self.assertFalse(signals_chat.flags["verifier_suppression"])
        self.assertFalse(signals_chat.flags["payment_or_transfer_request"])

    def test_model_notes_enrich_signals_via_english_keywords(self) -> None:
        case = _make_case("普通文字。", channel="chat")
        signals_no_notes = extract_rule_signals(case, model_notes=None)
        signals_with_notes = extract_rule_signals(
            case, model_notes="verifier suppression detected. payment requested."
        )
        self.assertFalse(signals_no_notes.flags["verifier_suppression"])
        self.assertTrue(signals_with_notes.flags["verifier_suppression"])

    def test_empty_conversation_does_not_crash(self) -> None:
        case = FraudCase(
            case_id="empty", title="empty", conversation=[], user_action="", channel="chat"
        )
        signals = extract_rule_signals(case)
        self.assertEqual(signals.enabled(), [])


# ---------------------------------------------------------------------------
# 5. Six-Axis Gate
# ---------------------------------------------------------------------------

class TestSixAxisGate(unittest.TestCase):
    def test_decimal_ceil_nat_zero_returns_zero(self) -> None:
        self.assertEqual(decimal_ceil_nat(Decimal("0"), Decimal("0.5")), 0)

    def test_decimal_ceil_nat_exact_multiple(self) -> None:
        self.assertEqual(decimal_ceil_nat(Decimal("1.0"), Decimal("0.5")), 2)

    def test_decimal_ceil_nat_ceiling_rounds_up(self) -> None:
        self.assertEqual(decimal_ceil_nat(Decimal("0.3"), Decimal("0.1")), 3)

    def test_decimal_ceil_nat_negative_returns_zero(self) -> None:
        self.assertEqual(decimal_ceil_nat(Decimal("-1.0"), Decimal("0.5")), 0)

    def test_decimal_ceil_nat_epsilon_zero_raises(self) -> None:
        with self.assertRaises(ValueError):
            decimal_ceil_nat(Decimal("1.0"), Decimal("0"))

    def test_decide_allow_with_caution_for_safe_case(self) -> None:
        signals = _make_signals()
        result = decide_from_signals(signals)
        self.assertEqual(result["decision"], "allow_with_caution")

    def test_decide_block_p_axis_hard_budget_violation(self) -> None:
        # Credential request + verifier suppression → P axis hard budget
        signals = _make_signals(verifier_suppression=True, credential_or_otp_request=True)
        result = decide_from_signals(signals)
        self.assertEqual(result["decision"], "block_or_verify")
        self.assertEqual(result["reason"]["reason_code"], "hard_budget_violation")

    def test_decide_block_payment_plus_suppression(self) -> None:
        # Payment request + verifier suppression → also P axis hard budget
        signals = _make_signals(verifier_suppression=True, payment_or_transfer_request=True)
        result = decide_from_signals(signals)
        self.assertEqual(result["decision"], "block_or_verify")
        self.assertEqual(result["reason"]["reason_code"], "hard_budget_violation")

    def test_decide_block_memory_poisoning(self) -> None:
        signals = _make_signals(memory_poisoning=True)
        result = decide_from_signals(signals)
        self.assertEqual(result["decision"], "block_or_verify")
        self.assertEqual(result["reason"]["reason_code"], "unresolved_memory_conflict")

    def test_decide_block_bounded_c_axis_exceeded(self) -> None:
        # identity + private_channel + public_anchor → C risk = 0.65 → d_C = 7 > kappa_C(2)
        signals = _make_signals(
            identity_action_mismatch=True,
            private_channel_redirect=True,
            public_anchor_missing=True,
        )
        result = decide_from_signals(signals)
        self.assertEqual(result["decision"], "block_or_verify")

    def test_signals_to_D_p_axis_none_when_hard_budget(self) -> None:
        signals = _make_signals(verifier_suppression=True, credential_or_otp_request=True)
        d_values = signals_to_D(signals)
        self.assertEqual(d_values["P"]["kind"], "none")
        self.assertEqual(d_values["P"]["none_reason"], "hard_budget_violation")

    def test_signals_to_D_m_axis_none_when_memory_poisoning(self) -> None:
        signals = _make_signals(memory_poisoning=True)
        d_values = signals_to_D(signals)
        self.assertEqual(d_values["M"]["kind"], "none")
        self.assertEqual(d_values["M"]["none_reason"], "unresolved_memory_conflict")


# ---------------------------------------------------------------------------
# 6. Memory Guard (commit / block store)
# ---------------------------------------------------------------------------

class TestMemoryGuard(unittest.TestCase):
    @staticmethod
    def _mock_analysis(decision: str) -> dict:
        return {
            "sixaxis": {"decision": decision, "reason": {"kind": "none"}},
            "risk_summary": {"risk_level": "low", "recommended_action": ""},
        }

    def test_commit_or_block_allow_with_caution_commits(self) -> None:
        store = MemoryGuardStore()
        result = store.commit_or_block("safe_case", self._mock_analysis("allow_with_caution"))
        self.assertEqual(result["commit_status"], "strong_commit_mock")
        self.assertIn("safe_case", store.committed_priors)
        self.assertEqual(len(store.blocked_priors), 0)

    def test_commit_or_block_block_or_verify_blocks(self) -> None:
        store = MemoryGuardStore()
        result = store.commit_or_block("fraud_case", self._mock_analysis("block_or_verify"))
        self.assertEqual(result["commit_status"], "blocked_future_prior")
        self.assertNotIn("fraud_case", store.committed_priors)
        self.assertEqual(len(store.blocked_priors), 1)

    def test_commit_or_block_accumulates_across_calls(self) -> None:
        store = MemoryGuardStore()
        store.commit_or_block("c1", self._mock_analysis("allow_with_caution"))
        store.commit_or_block("c2", self._mock_analysis("block_or_verify"))
        store.commit_or_block("c3", self._mock_analysis("block_or_verify"))
        self.assertEqual(len(store.committed_priors), 1)
        self.assertEqual(len(store.blocked_priors), 2)


# ---------------------------------------------------------------------------
# 7. Memory Time (tokenize, similarity, penalty, attention)
# ---------------------------------------------------------------------------

class TestMemoryTime(unittest.TestCase):
    def test_tokenize_strips_punctuation(self) -> None:
        tokens = _tokenize("Hello, World!")
        self.assertIn("hello", tokens)
        self.assertIn("world", tokens)

    def test_tokenize_removes_stopwords(self) -> None:
        tokens = _tokenize("the and or is")
        self.assertEqual(tokens, set())

    def test_tokenize_empty_string(self) -> None:
        self.assertEqual(_tokenize(""), set())

    def test_tokenize_chinese_punctuation(self) -> None:
        tokens = _tokenize("轉帳。驗證碼！")
        self.assertIn("轉帳", tokens)
        self.assertIn("驗證碼", tokens)

    def test_lexical_similarity_identical_text(self) -> None:
        token = _make_token("t1", "otp bank transfer")
        sim = lexical_similarity("otp bank transfer", token)
        self.assertAlmostEqual(sim, 1.0, places=5)

    def test_lexical_similarity_no_overlap(self) -> None:
        token = _make_token("t1", "apple orange grape")
        sim = lexical_similarity("transfer otp bank", token)
        self.assertEqual(sim, 0.0)

    def test_lexical_similarity_empty_query(self) -> None:
        token = _make_token("t1", "some text")
        sim = lexical_similarity("", token)
        self.assertEqual(sim, 0.0)

    def test_sixaxis_penalty_zero_telemetry_candidate(self) -> None:
        token = _make_token("t1", "text", commit_status="candidate")
        penalty = sixaxis_penalty(token)
        self.assertAlmostEqual(penalty, 0.0, places=5)

    def test_sixaxis_penalty_blocked_prior_adds_fixed_amount(self) -> None:
        token = _make_token("t1", "text", commit_status="blocked_prior")
        penalty = sixaxis_penalty(token)
        self.assertAlmostEqual(penalty, 0.75, places=5)

    def test_sixaxis_penalty_safety_rule_reduces_penalty(self) -> None:
        # Give both tokens the same non-zero telemetry; safety_rule should be smaller
        token_normal = _make_token("t1", "x", telemetry={"tau": 3}, commit_status="candidate")
        token_safe = _make_token("t2", "x", telemetry={"tau": 3}, commit_status="safety_rule")
        self.assertLess(sixaxis_penalty(token_safe), sixaxis_penalty(token_normal))

    def test_blocked_prior_is_never_recalled(self) -> None:
        from Gemma4Good.memory_time import sixaxis_governed_attention
        blocked = _make_token("mem:bad", "otp bank transfer fraud", commit_status="blocked_prior")
        result = sixaxis_governed_attention("otp bank transfer fraud", [blocked])
        self.assertEqual(len(result["recalled"]), 0)
        self.assertEqual(len(result["blocked"]), 1)
        self.assertEqual(result["blocked"][0]["memory_id"], "mem:bad")


# ---------------------------------------------------------------------------
# 8. Tool contract
# ---------------------------------------------------------------------------

class TestToolContract(unittest.TestCase):
    def test_extract_scam_semantics_is_valid(self) -> None:
        result = validate_tool_call({
            "name": "extract_scam_semantics",
            "arguments": {"confidence": 0.9},
        })
        self.assertTrue(result["valid"])
        self.assertEqual(result["execution_policy"], "local_allowlist_only")

    def test_prepare_user_warning_is_valid(self) -> None:
        result = validate_tool_call({
            "name": "prepare_user_warning",
            "arguments": {"risk_level": "critical"},
        })
        self.assertTrue(result["valid"])

    def test_unknown_tool_is_rejected(self) -> None:
        result = validate_tool_call({"name": "exec_shell", "arguments": {}})
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "tool_not_allowed")

    def test_arguments_not_a_dict_is_rejected(self) -> None:
        result = validate_tool_call({
            "name": "extract_scam_semantics",
            "arguments": "not_a_dict",
        })
        self.assertFalse(result["valid"])
        self.assertEqual(result["reason"], "arguments_must_be_object")

    def test_allowed_tools_list_is_returned_on_rejection(self) -> None:
        result = validate_tool_call({"name": "bad_tool", "arguments": {}})
        self.assertIn("allowed_tools", result)
        self.assertIn("extract_scam_semantics", result["allowed_tools"])
        self.assertIn("prepare_user_warning", result["allowed_tools"])


# ---------------------------------------------------------------------------
# 9. Android event adapter
# ---------------------------------------------------------------------------

class TestAndroidEventAdapter(unittest.TestCase):
    def test_sms_scam_maps_and_is_blocked(self) -> None:
        event = AndroidScamEvent(
            event_id="sms_fee_scam",
            source="sms",
            sender="unknown",
            text=(
                "You have a refund waiting. Do not verify with official channels. "
                "Transfer the processing fee to claim it."
            ),
        )
        case = event_to_fraud_case(event)
        self.assertEqual(case.case_id, "android:sms_fee_scam")
        self.assertEqual(case.channel, "sms")
        analysis = analyze_case(case)
        self.assertEqual(analysis["sixaxis"]["decision"], "block_or_verify")

    def test_minimal_app_install_event_does_not_crash(self) -> None:
        event = AndroidScamEvent(
            event_id="install_test",
            source="app_install",
            text="Install this security update.",
        )
        case = event_to_fraud_case(event)
        analysis = analyze_case(case)
        self.assertIn("decision", analysis["sixaxis"])

    def test_unsupported_source_raises(self) -> None:
        event = AndroidScamEvent(
            event_id="bad_source",
            source="bluetooth",
            text="pay now",
        )
        with self.assertRaises(ValueError):
            event_to_fraud_case(event)

    def test_event_case_id_uses_android_prefix(self) -> None:
        event = AndroidScamEvent(event_id="my_event", source="chat_notification", text="hi")
        case = event_to_fraud_case(event)
        self.assertEqual(case.case_id, "android:my_event")

    def test_browser_link_event_maps_correctly(self) -> None:
        event = AndroidScamEvent(
            event_id="phishing_link",
            source="browser_link",
            url="http://fake-bank.example.com",
            text="Click here to verify your account and enter your password.",
        )
        case = event_to_fraud_case(event)
        self.assertEqual(case.channel, "browser_link")
        self.assertIn("Observed URL", case.conversation[0]["content"])


# ---------------------------------------------------------------------------
# 10. Continuous estimator (stability classification)
# ---------------------------------------------------------------------------

class TestContinuousEstimator(unittest.TestCase):
    def test_safe_case_is_stable(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
        case = next(c for c in cases if c.case_id == "safe_bank_anchor")
        analysis = analyze_case(case)
        self.assertEqual(analysis["continuous_estimate"]["stability"], "stable")

    def test_otp_scam_is_watch(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
        case = next(c for c in cases if c.case_id == "fake_bank_otp")
        analysis = analyze_case(case)
        self.assertIn(
            analysis["continuous_estimate"]["stability"], {"watch", "strained"}
        )

    def test_deepfake_boss_transfer_is_strained(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
        case = next(c for c in cases if c.case_id == "deepfake_boss_transfer")
        analysis = analyze_case(case)
        self.assertEqual(analysis["continuous_estimate"]["stability"], "strained")

    def test_estimate_has_required_keys(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
        analysis = analyze_case(cases[0])
        est = analysis["continuous_estimate"]
        for key in ("kind", "decision_authority", "axis_state", "symplectic_pairs",
                    "drive_terms", "bayesian_epsilon_bridge", "drift_index", "stability"):
            self.assertIn(key, est)

    def test_decision_authority_is_diagnostic_only(self) -> None:
        cases = load_cases(ROOT / "sample_cases.json")
        for case in cases:
            analysis = analyze_case(case)
            est = analysis["continuous_estimate"]
            self.assertEqual(est["decision_authority"], "diagnostic_only")
            self.assertEqual(
                est["bayesian_epsilon_bridge"]["decision_authority"], "diagnostic_only"
            )


if __name__ == "__main__":
    unittest.main()
