# Android 17 and Android Scam-Protection Alignment

MemoryGuard-FSP should be framed as complementary to Android's growing AI safety stack, not as a replacement for Android, Messages, Phone, Safe Browsing, Play Protect, banks, telecoms, or law enforcement.

## Why It Helps the Submission

Recent Android safety updates validate the same product direction that MemoryGuard-FSP is pursuing:

- scam protection is moving on-device;
- scam defense must cover messages, calls, links, financial apps, screen sharing, and app installs;
- privacy boundaries matter;
- users need a pause-and-verify moment before irreversible action;
- AI warnings are useful, but high-risk trust needs auditable governance.

This strengthens the Gemma 4 Good story because MemoryGuard-FSP becomes a local-first, edge-ready trust-memory safety layer that matches where the mobile platform is already going.

## Official Signals From Android

Android's public security materials describe AI-powered scam protections across messages and calls, with on-device processing and privacy controls. Google also describes in-call scam-protection pilots for cases where a user is on a phone call, screen sharing, and opening a financial app. That pattern closely matches MemoryGuard-FSP's hard-boundary scam cases: urgency, impersonation, verifier suppression, screen sharing, and irreversible payment pressure.

Android 17 developer materials also add platform features that are useful for a production roadmap:

- Android Advanced Protection Mode can let apps detect a hardened security posture and restrict risky functions.
- The Android Contact Picker supports privacy-preserving contact access instead of broad contact permissions.
- Encrypted Client Hello strengthens network privacy, which reinforces why MemoryGuard should not depend on TLS/SNI interception.
- PQC APK signing and binary transparency trends support a broader trust-and-provenance story.
- On-device anomaly profiling and performance improvements help justify local, efficient safety checks.

## MemoryGuard-FSP Differentiator

Android scam detection can warn that a message, call, link, or app looks dangerous. MemoryGuard-FSP adds a different layer:

```text
mobile event -> Gemma 4 E2B semantic reader -> Six-Axis gate -> memory commit governance
```

The key question is not only:

```text
Is this message suspicious?
```

MemoryGuard asks:

```text
Should this sender, channel, instruction, or claimed identity be allowed to become a future trust prior?
```

That is the project's durable contribution: anti-fraud as memory safety.

## Practical Integration Contract

The repository now includes a standard-library adapter:

```text
src/memoryguard_fsp/android_event_adapter.py
```

It maps permissioned Android-side events into the existing `FraudCase` schema:

- `sms`
- `chat_notification`
- `phone_call`
- `financial_app_overlay`
- `circle_to_search`
- `browser_link`
- `app_install`

Example:

```python
from memoryguard_fsp.android_event_adapter import AndroidScamEvent, event_to_fraud_case
from memoryguard_fsp.pipeline import analyze_case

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
```

This proves a real application path without pretending to ship a full Android app inside the hackathon prototype.

## Safe Production Boundary

For a real Android implementation, the safest first build is user-triggered or permissioned:

1. User shares suspicious text, screenshot text, or link to MemoryGuard.
2. MemoryGuard runs local Gemma semantic extraction when available.
3. Six-Axis gate decides allow, verify, or block-memory-commit.
4. The app shows a warning and official verification steps.
5. The user controls whether any evidence summary is exported.

Avoid these for the hackathon claim:

- TLS interception or deep packet inspection of private traffic;
- fake clicking or platform data poisoning;
- active retaliation against scammers;
- claiming access to restricted call audio or private app content without OS-level permission;
- claiming production Android 17 integration before it exists.

## How To Use This In The Pitch

Suggested sentence:

> Android's latest scam-protection direction confirms that anti-fraud is moving on-device. MemoryGuard-FSP extends that direction from warning detection to governed trust-memory safety: Gemma reads scam semantics, the Six-Axis gate audits risk, and unsafe trust is blocked before it becomes a future prior.

## References

- [Android 17 features and APIs](https://developer.android.com/about/versions/17/features)
- [Strengthening Android's lead in scam protection](https://blog.google/security/strengthening-android-lead-in-scam-protection/)
- [Android expands pilot for in-call scam protection for financial apps](https://blog.google/security/android-expands-pilot-in-call-scam-protection-financial-apps/)
- [Check for text message scams with Circle to Search](https://www.android.com/articles/avoid-text-scams-with-circle-to-search/)
- [Google expands Binary Transparency for Android apps](https://blog.google/security/bringing-binary-transparency-to-the-android-ecosystem/)
