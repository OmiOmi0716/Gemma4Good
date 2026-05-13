# Final Submission Draft

## Title

MemoryGuard-FSP: Gemma 4 Anti-Fraud Memory Safety Gate

## Short Description

MemoryGuard-FSP uses Gemma 4 E2B-first semantic analysis plus Six-Axis-governed Memory-Time recall to detect scam patterns and block unsafe trust memories before they become future priors.

## Track Fit

Global Resilience / Digital Equity / Safety & Trust.

Fraud is a resilience problem, not only a spam problem. High-pressure scams can destroy household finances, isolate older adults from online services, and make vulnerable users afraid to use banking, messaging, and e-commerce. MemoryGuard-FSP protects safe digital participation by warning before irreversible payment, credential-sharing, device-control, or unsafe trust-memory commit occurs.

## Problem

Scammers do more than send suspicious messages. They manipulate identity, urgency, verification channels, and memory. A victim may be pushed to believe:

- this fake support channel is official
- this private account is safe
- this investment platform is verified
- normal verification should be ignored

Those false beliefs become future priors. MemoryGuard-FSP is designed to stop that commit.

## Solution

MemoryGuard-FSP turns a conversation into fraud semantics and then into a governed safety decision:

```text
Conversation
-> Gemma 4 E2B semantic notes
-> fraud signal extraction
-> Six-Axis D_a risks
-> Bayesian D_hat / epsilon diagnostic
-> d_a defects
-> P_tau / U_a / P_6 gate
-> Six-Axis-governed memory recall
-> MemoryGuard commit/block
```

Gemma 4 is the primary semantic reader for scam-script evidence and user-facing explanation. The Memory-Time layer recalls relevant prior rules while blocking unsafe priors. The deterministic gate controls whether the state can influence future decisions.

## What Is Built

- CLI demo
- optional Gradio demo
- Kaggle entry script
- SDK-ready MVP roadmap
- Gemma 4-first adapter with labeled reviewer-safe fallback
- light continuous Bayes-to-epsilon diagnostic
- Six-Axis Memory-Time recall layer
- memory bank example
- five golden anti-fraud cases
- unit tests
- writeup
- demo video script
- submission checklist

## Results

Current golden evaluation:

```text
5/5 cases passed
1 benign case allowed with caution
4 scam cases blocked or sent to verification
```

Additional replay benchmarks:

```text
medium anti-fraud benchmark: 40/40
large fraud judgment benchmark: 200/200
false_allow: 0
false_block: 0
```

## Benchmark Gap

SMS spam detection and media deepfake detection already have public benchmark traditions. The harder gap is cross-channel scam-script progression: ad or message entry, private-channel escalation, urgency pressure, payment or credential request, verification suppression, and false trust-memory installation. MemoryGuard-FSP contributes a runnable benchmark spine for that missing middle.

Recent public references strengthen this framing: phone-scam LLM detection is emerging, SMS spam LLM evaluation is comparatively more mature, and industry reports from ACFE/SAS and Alloy show that fraud technology adoption is an active institutional concern. MemoryGuard-FSP is therefore positioned as a complementary trust-memory safety benchmark, not as a replacement for SMS classifiers, phone-call detectors, deepfake forensics, or enterprise fraud platforms.

## Gemma 4 Role

The Kaggle demo defaults to Gemma-first semantic mode:

```text
Gemma 4 E2B semantic reader
-> scam-script evidence notes
-> fraud signal extraction and explanation
-> deterministic Six-Axis gate
```

If the judging environment has model access, the adapter loads Gemma 4 E2B. If the environment lacks model weights or `transformers`, it uses a clearly labeled structured fallback so the notebook remains runnable. The fallback is not presented as model output.

The project also aligns with recent Gemma 4 deployment capabilities. MTP drafters provide a future path for lower-latency local semantic extraction on edge devices, and Gemma 4 native tool calling maps naturally to MemoryGuard's allow-listed local functions for structured evidence and user warnings. The model proposes structure; the app validates it; the Six-Axis gate decides.

## Demo Commands

```bash
python -B app/cli_demo.py
python -B kaggle/kaggle_demo.py
python -B scripts/run_medium_benchmarks.py
python -B scripts/run_large_fraud_benchmark.py
python -B -m unittest tests/test_memoryguard.py
```

Optional:

```bash
python app/gradio_app.py
```

## Public Impact

MemoryGuard-FSP helps users avoid irreversible scam actions such as OTP sharing, unsafe wire transfers, fake refund fees, and deepfake boss payment instructions. Its main contribution is not only detection; it prevents fraudulent trust from being stored as durable future memory.

## Taiwan Context

Taiwan already has AI-enabled anti-fraud efforts across phone screening, scam-checking apps, deepfake warnings, telecom number/SMS/URL protection, and public-private cooperation. MemoryGuard-FSP is positioned as a complementary layer: it focuses on scam-script progression and trust-memory safety, not replacing phone, URL, malware, or deepfake protection tools.

## Cloud Integration Path

MemoryGuard-FSP is local-first by default. For banks, wallets, e-commerce platforms, telecoms, or reporting portals, it can export user-approved evidence summaries or risk summaries that complement Google Cloud Fraud Defense, reCAPTCHA, AML AI, Vertex AI, WAAP, and Cloud Armor controls. Private chats should not be uploaded by default.

## Android Alignment

Recent Android scam-protection updates strengthen the submission's feasibility story. Android is moving toward on-device, AI-assisted defenses for scam messages, suspicious calls, financial-app screen-sharing situations, risky links, app installs, and high-risk user states.

MemoryGuard-FSP does not claim to replace those native protections. It complements them by asking a memory-safety question after a mobile event is detected:

```text
Should this sender, channel, instruction, or claimed identity be allowed to become a future trust prior?
```

The repository includes `src/memoryguard_fsp/android_event_adapter.py`, a small integration contract that maps permissioned Android-side events into the existing `FraudCase` schema. This gives the prototype a real mobile application path while preserving the hackathon boundary: no TLS interception, no fake clicks, no platform data poisoning, and no claim of private Android API access.

## Product Boundary

The practical deployment path is a triggered, privacy-first SDK. The system should wake on suspicious user-permissioned events, run local analysis, warn the user, and generate user-controlled evidence reports. It should not claim full cross-platform surveillance or active counter-scam automation.

## Limitations

This is a hackathon prototype. It is not legal, financial, or banking advice. Production use requires privacy review, adversarial testing, calibrated thresholds, official verification-channel integration, platform-permission review, and human escalation policies.
