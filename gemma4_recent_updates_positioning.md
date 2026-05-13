# Gemma 4 Recent Updates Positioning

This note adds two recent Gemma 4 capabilities to the MemoryGuard-FSP submission story: Multi-Token Prediction drafters and native tool calling. Both are useful, but they should be framed conservatively.

## 1. MTP Drafters for Low-Latency Edge Defense

Google released Multi-Token Prediction (MTP) drafters for Gemma 4 on 2026-05-05. MTP uses speculative decoding: a smaller drafter predicts future tokens, and the target Gemma model verifies those drafted tokens in parallel. Google describes up to 3x speedup without output-quality degradation when the target model accepts the drafts.

MemoryGuard-FSP fit:

- Fraud warnings are latency-sensitive. A warning must appear before the user shares an OTP, approves a transfer, or accepts a fake support channel.
- MTP supports the local-first story by making Gemma 4 more responsive on laptops, phones, and edge devices.
- Faster local inference can reduce battery and delay costs in a triggered mobile SDK.

Safe claim:

```text
MemoryGuard-FSP is designed to benefit from Gemma 4 MTP drafters as a deployment optimization: lower-latency local semantic extraction before the deterministic Six-Axis gate.
```

Avoid:

```text
This repository proves 3x speedup.
MemoryGuard already performs millisecond-level blocking on phones.
MTP lets any low-end device run every Gemma 4 model smoothly.
```

Current repository status:

- The prototype is standard-library runnable and does not benchmark MTP locally.
- MTP is documented as a deployment path, not as a measured result.

## 2. Native Tool Calling as a Safe Local Contract

Gemma 4 supports function calling through structured tool definitions. Google emphasizes that a model cannot execute code on its own; the application must parse, validate, and execute any generated tool call with safeguards.

MemoryGuard-FSP fit:

- Gemma can propose structured scam semantics, such as verifier suppression, irreversible action, public-anchor bypass, and memory poisoning.
- MemoryGuard validates only allow-listed local tools.
- The Six-Axis gate remains the authority for block/verify decisions.
- Tool calls are used for local warning and audit preparation, not offensive countermeasures.

Implemented local contract:

```text
extract_scam_semantics(...)
prepare_user_warning(...)
```

Explicitly rejected pattern:

```text
block_ip(...)
counter_attack(...)
auto_report_without_user_consent(...)
```

Safe claim:

```text
Gemma 4 can emit tool-call-style structured evidence, but MemoryGuard validates it against a local allow-list before any application behavior occurs.
```

Avoid:

```text
Gemma directly executes security actions.
Gemma autonomously blocks people, apps, IPs, or accounts.
The model's chain-of-thought is exposed as the audit trail.
```

## Corrected Technical Notes

- E2B and E4B are the edge/local models and support 128K context.
- 26B A4B and 31B support 256K context.
- E2B/E4B include audio support, which is relevant to future phone-scam and voice-scam detection.
- Thinking mode can improve tool-use reasoning, but the demo should show structured evidence and final decisions, not hidden chain-of-thought.
- Apache 2.0 licensing supports redistribution and practical deployment, but product release still requires privacy, security, and platform-permission review.

## Pitch Insert

```text
Gemma 4 gives MemoryGuard a practical edge path: E2B/E4B can run locally, MTP drafters can reduce semantic-extraction latency, and native tool calling can structure fraud evidence into safe local functions. The deterministic Six-Axis gate then audits the result before any trust memory is committed.
```

## Official References

- Gemma 4 model card: <https://ai.google.dev/gemma/docs/core/model_card_4>
- MTP drafters announcement: <https://blog.google/innovation-and-ai/technology/developers-tools/multi-token-prediction-gemma-4/>
- MTP documentation: <https://ai.google.dev/gemma/docs/mtp/overview>
- Gemma 4 function calling: <https://ai.google.dev/gemma/docs/capabilities/text/function-calling-gemma4>
