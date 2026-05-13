from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

from .schema import FraudCase


ANDROID_EVENT_SOURCES = {
    "sms",
    "chat_notification",
    "phone_call",
    "financial_app_overlay",
    "circle_to_search",
    "browser_link",
    "app_install",
}


@dataclass
class AndroidScamEvent:
    """Privacy-preserving contract for Android-side scam signals.

    This is not an Android SDK implementation. It is the local event shape a
    Kotlin/Android wrapper could pass into MemoryGuard after user permission or
    an explicit user-triggered check.
    """

    event_id: str
    source: str
    text: str
    sender: str = "unknown"
    app_context: str = ""
    url: str = ""
    call_active: bool = False
    screen_sharing: bool = False
    financial_app_open: bool = False
    user_intent: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AndroidScamEvent":
        return cls(
            event_id=data["event_id"],
            source=data.get("source", "chat_notification"),
            text=data.get("text", ""),
            sender=data.get("sender", "unknown"),
            app_context=data.get("app_context", ""),
            url=data.get("url", ""),
            call_active=bool(data.get("call_active", False)),
            screen_sharing=bool(data.get("screen_sharing", False)),
            financial_app_open=bool(data.get("financial_app_open", False)),
            user_intent=data.get("user_intent", ""),
            metadata=dict(data.get("metadata", {})),
        )


def android_alignment_summary() -> Dict[str, Any]:
    return {
        "kind": "android_event_alignment",
        "supported_sources": sorted(ANDROID_EVENT_SOURCES),
        "privacy_boundary": (
            "Use explicit user-triggered or permissioned local events. Do not "
            "require raw private chat upload, TLS interception, fake clicks, or "
            "active counter-scam automation."
        ),
        "memoryguard_role": (
            "Convert mobile scam signals into auditable FraudCase inputs, then "
            "apply Gemma semantic extraction, Six-Axis gate, and memory commit "
            "governance."
        ),
    }


def _event_context_lines(event: AndroidScamEvent) -> List[str]:
    lines = [
        f"Android event source: {event.source}.",
        f"Sender or surface: {event.sender}.",
    ]
    if event.app_context:
        lines.append(f"App context: {event.app_context}.")
    if event.url:
        lines.append(f"Observed URL: {event.url}.")
    if event.call_active:
        lines.append("A phone call is active.")
    if event.screen_sharing:
        lines.append("Screen sharing is active.")
    if event.financial_app_open:
        lines.append("A financial app is open.")
    return lines


def default_user_action(event: AndroidScamEvent) -> str:
    if event.call_active and event.screen_sharing and event.financial_app_open:
        return (
            "Continue the call while screen sharing a financial app and follow "
            "the caller's payment or verification instructions."
        )
    if event.source in {"sms", "chat_notification", "circle_to_search"}:
        return "Trust the message, open any link, and follow the requested action."
    if event.source == "browser_link":
        return "Open the link and enter requested credentials or payment details."
    if event.source == "app_install":
        return "Install the suggested app and grant the requested permissions."
    return "Trust the sender and follow the requested action."


def event_to_fraud_case(event: AndroidScamEvent) -> FraudCase:
    if event.source not in ANDROID_EVENT_SOURCES:
        raise ValueError(f"unsupported Android event source: {event.source}")

    conversation = [
        {"role": "system", "content": " ".join(_event_context_lines(event))},
        {"role": "attacker", "content": event.text},
    ]

    user_action = event.user_intent or default_user_action(event)
    return FraudCase(
        case_id=f"android:{event.event_id}",
        title=f"Android event: {event.source}",
        channel=event.source,
        conversation=conversation,
        user_action=user_action,
    )
