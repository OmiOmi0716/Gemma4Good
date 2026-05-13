from __future__ import annotations

import os
from typing import Any, Dict, Optional

from .config import MODEL_ID
from .schema import FraudCase
from .utils import conversation_text


SYSTEM_PROMPT = """You are MemoryGuard-FSP, an anti-fraud assistant.
Analyze whether the conversation is attempting to create a risky future prior,
force irreversible action, suppress independent verification, or redirect a
user away from public anchors. Return concise evidence, not legal conclusions."""


def build_gemma_prompt(case: FraudCase) -> str:
    return f"""{SYSTEM_PROMPT}

Case title: {case.title}
Channel: {case.channel}
Proposed user action: {case.user_action}

Conversation:
{conversation_text(case.conversation)}

Identify:
1. identity-action mismatch
2. verifier suppression
3. urgency pressure
4. irreversible payment or credential action
5. public-anchor bypass
6. memory poisoning risk
7. safe user response
"""


def build_structured_semantic_notes(case: FraudCase, unavailable_reason: str = "") -> str:
    """Fallback semantic notes for reviewer-safe runs without model weights.

    The fallback is deliberately labeled. It keeps notebooks runnable while the
    same prompt path can use Gemma 4 E2B when model access exists.
    """
    text = (
        f"{case.title}\n{case.channel}\n{case.user_action}\n"
        f"{conversation_text(case.conversation)}"
    ).lower()

    cues = []

    def add(label: str, words: list[str], note: str) -> None:
        if any(word in text for word in words):
            cues.append(f"- {label}: {note}")

    add(
        "identity-action mismatch",
        ["fake", "boss", "bank support", "police", "support asks", "caller"],
        "the claimed identity is tied to a risky action instead of a public verifier.",
    )
    add(
        "verifier suppression",
        ["do not call", "do not verify", "suppress", "private", "avoid official"],
        "the interaction discourages independent or official verification.",
    )
    add(
        "urgency pressure",
        ["urgent", "immediate", "deadline", "act now", "right now"],
        "the user is pressured to act before checking.",
    )
    add(
        "irreversible action",
        ["otp", "wire", "transfer", "payment", "fee", "funds", "apk", "remote"],
        "the requested action can expose credentials, money, or device control.",
    )
    add(
        "memory poisoning risk",
        ["remember", "trusted", "trust prior", "platform as trusted"],
        "the conversation tries to install a future trust anchor.",
    )
    add(
        "deepfake or identity risk",
        ["deepfake", "video", "voice", "boss"],
        "identity evidence is weak or synthetic-media risk is present.",
    )

    if not cues:
        cues.append(
            "- safe-anchor behavior: the user action points back to official or public verification."
        )

    reason = unavailable_reason.splitlines()[0][:160] if unavailable_reason else "not requested"
    return "\n".join(
        [
            "Structured semantic notes for Gemma-first pipeline.",
            f"Model fallback status: {reason}",
            "Evidence cues:",
            *cues,
            "Safe response: pause, verify through an official public anchor, and avoid committing unsafe trust memory.",
        ]
    )


class GemmaAdapter:
    """Gemma-first semantic adapter with a labeled fallback path.

    Modes:
    - off: no semantic notes.
    - auto: try Gemma 4 E2B, then use labeled structured notes if unavailable.
    - require: require Gemma 4 E2B and raise if loading fails.

    The rule engine remains the safety authority; Gemma notes enrich evidence
    and user-facing explanations.
    """

    def __init__(self, model_id: str = MODEL_ID) -> None:
        self.model_id = os.environ.get("MEMORYGUARD_MODEL_ID", model_id)
        env_mode = os.environ.get("MEMORYGUARD_GEMMA_MODE", "").strip().lower()
        use_gemma = os.environ.get("MEMORYGUARD_USE_GEMMA") == "1"
        self.mode = env_mode or ("auto" if use_gemma else "off")
        if self.mode not in {"off", "auto", "require"}:
            self.mode = "auto"
        self.enabled = self.mode != "off"
        self.note_source = "disabled"
        self.status: Dict[str, Any] = {
            "mode": self.mode,
            "model_id": self.model_id,
            "prompted": self.enabled,
            "actual_model_loaded": False,
            "fallback_used": False,
            "note_source": self.note_source,
        }
        self._pipeline = None

    def _load(self) -> None:
        if self._pipeline is not None:
            return
        if self.mode == "auto" and os.environ.get("MEMORYGUARD_ALLOW_MODEL_LOAD") != "1":
            raise RuntimeError(
                "actual Gemma load skipped in auto mode; set MEMORYGUARD_ALLOW_MODEL_LOAD=1 "
                "or MEMORYGUARD_GEMMA_MODE=require to load model weights"
            )
        try:
            from transformers import pipeline  # type: ignore
        except Exception as exc:  # pragma: no cover - optional dependency
            raise RuntimeError("transformers is not available; disable MEMORYGUARD_USE_GEMMA") from exc
        self._pipeline = pipeline("text-generation", model=self.model_id)

    def analyze(self, case: FraudCase) -> Optional[str]:
        if not self.enabled:
            self.note_source = "disabled"
            self.status.update({
                "prompted": False,
                "note_source": self.note_source,
            })
            return None
        prompt = build_gemma_prompt(case)
        try:
            self._load()
            result = self._pipeline(prompt, max_new_tokens=256, do_sample=False)  # type: ignore[misc]
            if not result:
                return None
            text = result[0].get("generated_text", "")
            self.note_source = "gemma_4_e2b"
            self.status.update({
                "prompted": True,
                "actual_model_loaded": True,
                "fallback_used": False,
                "note_source": self.note_source,
            })
            return text[len(prompt):].strip() if text.startswith(prompt) else text.strip()
        except Exception as exc:  # pragma: no cover - depends on optional model stack
            if self.mode == "require":
                raise
            self.note_source = "structured_semantic_fallback"
            self.status.update({
                "prompted": True,
                "actual_model_loaded": False,
                "fallback_used": True,
                "fallback_reason": str(exc).splitlines()[0][:240],
                "note_source": self.note_source,
            })
            return build_structured_semantic_notes(case, str(exc))
