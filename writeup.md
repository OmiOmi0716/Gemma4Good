# MemoryGuard-FSP: Fraud Semantics and Pattern Safety for Gemma 4 Good

## Summary

MemoryGuard-FSP is an anti-fraud memory safety framework for the Gemma 4 Good Hackathon. It focuses on a practical resilience problem: scams often force victims to accept false trust priors, such as fake support channels, fake verified investment platforms, urgent private payment paths, or deepfake identity claims.

The system combines:

- Gemma 4 E2B-first semantic analysis
- light symplectic continuous estimation
- continuous Bayesian flow to epsilon-quantized diagnostics
- Six-Axis-governed Memory-Time recall
- fraud signal extraction
- Six-Axis safety gating
- MemoryGuard future-prior commit control
- deterministic golden-case evaluation

## Problem

Many anti-fraud tools classify messages as suspicious. MemoryGuard-FSP goes one step later in the chain: it asks whether the conversation is trying to make an unsafe state durable.

Examples:

- a fake bank asks for OTP and blocks official verification
- a romance scam tries to make a private investment platform "trusted"
- a deepfake boss asks for urgent private transfer
- a refund scam asks the victim to pay a processing fee

The core risk is not just a message. It is an unsafe future prior.

## Approach

Pipeline:

```text
Conversation
-> Gemma 4 E2B semantic notes
-> rule-based fraud signal extraction
-> Six-Axis D_a risk values
-> Bayesian posterior D_hat diagnostic
-> Decimal quantization to d_a defects
-> light symplectic drift diagnostic
-> P_tau / U_a / P_6 gate
-> rho_tau status
-> Six-Axis-governed memory recall
-> MemoryGuard commit or block
```

Gemma 4 E2B is the primary semantic reader when available. Its notes explain scam-script evidence and improve the user-facing warning. The continuous layer diagnoses coupling drift. The gate decides.

The recall layer is deliberately conservative. It can bring back relevant safety rules, such as an OTP-sharing warning, but a blocked prior such as an untrusted investment platform is never allowed to return as a trust anchor.

The symplectic layer is deliberately light: it pairs `tau/E`, `C/P`, and `S/M` to show how pressure moves across urgency, verification suppression, identity consistency, hard policy boundaries, stability, and memory. It is not a second classifier and does not override the gate.

The Bayesian bridge is also diagnostic. Evidence updates each axis posterior, the posterior is converted into a continuous `D_hat`, and the same epsilon scale produces `bayes_d`. The bridge then reports whether `bayes_d` aligns with, sits next to, or diverges from the official `d_a`. Hard-boundary results such as `D_a = none` still win.

## Six-Axis Mapping

| Axis | Fraud Meaning |
| --- | --- |
| tau | time pressure and forced urgency |
| C | identity-action consistency and public-anchor consistency |
| S | stability under deepfake or noisy context |
| E | external verifier suppression and irreversible event pressure |
| M | memory poisoning and unresolved trust conflict |
| P | policy/payment/credential hard safety boundary |

## Safety Boundary

The demo prevents raw model output from directly authorizing an action. Gemma 4 E2B notes may enrich evidence, but commit authority stays with the deterministic gate.

This is important for a public-good anti-fraud project because the user needs:

- a clear reason
- a repeatable decision
- a safe default
- an audit trail

## Evaluation

The repository includes five golden cases:

1. safe public-anchor banking verification
2. fake bank OTP request
3. romance-investment memory poisoning
4. deepfake boss transfer
5. refund fee scam

Expected result:

```text
1 allow_with_caution
4 block_or_verify
```

## Hackathon Fit

Primary framing: Global Resilience / Digital Equity / Safety & Trust.

Fraud can remove people from the digital economy. A successful scam may erase savings, make an older adult afraid to use online banking, or push families away from digital services. MemoryGuard-FSP addresses this resilience gap by helping users safely participate in digital life without surrendering private chats to a cloud service by default.

Impact:

- protects users from irreversible scams
- supports vulnerable users before financial or credential loss
- reduces digital exclusion caused by fear of online fraud
- focuses on memory and trust poisoning, not only keyword detection
- supports deepfake-enabled fraud scenarios

Technical execution:

- Gemma 4 E2B-first semantic layer with labeled fallback for reproducibility
- Memory-Time recall layer with Six-Axis telemetry penalties
- auditable deterministic safety gate
- reproducible golden tests
- no external dependency required for baseline demo

Demo story:

- show scam message
- show extracted signals
- show blocked future prior
- show safe out-of-band verification recommendation

## Limitations

This is a hackathon prototype. It is not legal, banking, or law enforcement advice. Production deployment would require:

- multilingual scam datasets
- privacy review
- adversarial testing
- calibrated thresholds
- integration with official verification channels
- human escalation paths
