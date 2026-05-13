# Demo Video Script

Target length: 3-5 minutes.

For a tighter pitch-first version, use `docs/pure_docking_video_script_90s.md`.

## 0:00 - 0:20 Opening

"Scams do not only trick people once. They try to rewrite what the victim will trust next time. MemoryGuard-FSP is a Gemma 4 E2B-first anti-fraud system that blocks unsafe trust memories before they become future priors."

## 0:20 - 0:50 Problem

Show fake bank OTP case and say:

"The attacker claims to be bank support, asks for OTP, and says not to call official customer service. A normal classifier might label this as suspicious. MemoryGuard asks a stronger question: should this identity and action be allowed to become trusted?"

Add track framing:

"This is a Global Resilience and Digital Equity problem. Fraud pushes vulnerable users out of safe digital participation."

## 0:50 - 1:30 System

Show pipeline:

```text
Conversation -> Gemma semantic notes -> fraud signals -> Six-Axis gate -> Memory-Time recall -> MemoryGuard
```

Explain:

"Gemma is the primary semantic reader. It produces scam-script evidence and explanation. The Memory-Time layer can recall relevant safety rules, but every memory token is scored through Six-Axis telemetry. The deterministic gate decides whether the state can be committed. This separation keeps the demo auditable."

Optional one-liner if there is time:

"The same architecture can use Gemma 4 MTP drafters for faster local inference and Gemma 4 tool calling for structured evidence, but tool calls are validated locally before anything happens."

## 1:30 - 2:10 Live Demo

Run:

```bash
python app/cli_demo.py --gemma-mode auto --case-id fake_bank_otp
```

Point out:

- Gemma status and semantic summary
- verifier suppression
- OTP request
- P-axis hard safety boundary
- OTP safety-rule recall
- MemoryGuard blocks future prior
- recommended action: out-of-band verification

## 2:10 - 2:40 Evaluation

Run:

```bash
python app/cli_demo.py
python kaggle/kaggle_demo.py
python scripts/run_medium_benchmarks.py
python scripts/run_large_fraud_benchmark.py
python -m unittest tests/test_memoryguard.py
```

Say:

"The demo passes all golden cases and benchmark replays. Kaggle mode attempts Gemma 4 E2B first and clearly labels fallback if model access is unavailable."

## 2:40 - 3:00 Closing

"MemoryGuard-FSP turns anti-fraud from message classification into governed memory safety. It helps users avoid not only bad actions today, but unsafe trust tomorrow, while keeping the default path local-first and auditable."
