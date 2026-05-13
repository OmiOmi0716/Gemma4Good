# Gemma4Good
Gemma4Good
# MemoryGuard-FSP for Gemma 4 Good Hackathon

MemoryGuard-FSP is a Gemma 4 E2B-first anti-fraud framework that detects scam semantics, prevents unsafe trust memory from becoming a future prior, and uses a Six-Axis gate to decide whether a user action should be allowed, blocked, or independently verified.

This project is designed for the Kaggle Gemma 4 Good Hackathon:

<https://www.kaggle.com/competitions/gemma-4-good-hackathon>

## What It Does

The system analyzes a conversation and proposed user action, then produces:

- fraud semantic signals
- light symplectic continuous estimate
- Six-Axis risk defects
- P_tau / U_a / P_6 gate result
- rho_tau status
- Six-Axis-governed Memory-Time recall
- recommended safe action
- MemoryGuard commit or block result

The Kaggle demo runs in Gemma-first semantic mode by default. It attempts Gemma 4 E2B notes first, then uses a clearly labeled structured fallback if model weights or `transformers` are unavailable. The safety gate remains deterministic and auditable in both modes.

The light symplectic estimate is diagnostic only. It pairs axes as `tau/E`, `C/P`, and `S/M` to show coupling tension and drift, and its Bayesian bridge estimates continuous `D_hat` values before comparing their epsilon buckets with the official `d_a`. It does not override the deterministic Six-Axis gate.

## Dual Transformer Governance

MemoryGuard-FSP uses two transformer-facing layers, both governed by the Six-Axis safety spine:

- Gemma 4 E2B semantic transformer: primary semantic reader for scam-script evidence and user-facing explanation.
- Memory-Time recall transformer: ranks candidate memory tokens, then applies Six-Axis telemetry penalties so unsafe priors cannot be recalled as trust anchors.

This is a practical hackathon integration. It does not modify Gemma internal weights; it wraps Gemma and the memory-recall path with an auditable safety gate. If model access is missing, the fallback is explicitly labeled so reviewers can still run the project without mistaking fallback notes for Gemma output.

## Gemma 4 Edge Updates

MemoryGuard-FSP is designed to benefit from recent Gemma 4 deployment capabilities:

- MTP drafters: a future low-latency deployment path for faster local semantic extraction before the Six-Axis gate.
- Native tool calling: a structured way for Gemma to propose scam-semantics and warning outputs, validated by a local allow-list before any app behavior occurs.
- E2B/E4B edge models: a natural fit for privacy-first mobile and endpoint anti-fraud workflows.

See [Gemma 4 Recent Updates Positioning](docs/gemma4_recent_updates_positioning.md).

## Track Fit

Primary track framing: Global Resilience / Digital Equity / Safety & Trust.

Scams can financially destroy households, push older adults and vulnerable users out of digital services, and weaken trust in online banking, messaging, and e-commerce. MemoryGuard-FSP protects users before irreversible transfer, credential-sharing, or trust-memory commit happens. This makes the project a resilience layer for safe digital participation, not only a message classifier.

## SDK Feasibility

The product path is a triggered, privacy-first SDK, not continuous cross-app surveillance. The intended mobile strategy is:

```text
cheap local trigger -> Gemma E2B semantic notes when available -> Six-Axis gate -> local warning/report
```

See [SDK Feasibility and MVP Roadmap](docs/sdk_feasibility_and_mvp_roadmap.md) for the power, privacy, platform, and active-countermeasure boundaries.

## Taiwan Market Context

MemoryGuard-FSP is designed to complement Taiwan's existing AI anti-fraud ecosystem, including AI call screening, AI scam-checking apps, and telecom anti-fraud services.

See [Taiwan AI Anti-Fraud Landscape](docs/taiwan_ai_anti_fraud_landscape.md).

## Benchmark Gap

Existing benchmarks are stronger for SMS spam and media deepfake detection than for cross-channel scam-script progression. MemoryGuard-FSP contributes replayable cases for the missing middle: trust-memory safety across time.

See [Benchmark Gap Positioning](docs/benchmark_gap_positioning.md).

See [External Benchmark References](docs/external_benchmark_references.md) for the Phone Scam LLM, SpaLLM-Guard SMS LLM, ACFE/SAS, and Alloy references used to keep the benchmark claim conservative.

## Cloud Integration Path

MemoryGuard-FSP remains local-first, but it can connect to partner backend defenses such as Google Cloud Fraud Defense, reCAPTCHA, AML AI, Vertex AI, WAAP, and Cloud Armor through user-approved evidence or risk-summary APIs.

See [Google Cloud Fraud Defense Integration Notes](docs/google_cloud_fraud_defense_integration.md).

## Android Alignment

Android's recent scam-protection direction strengthens the MemoryGuard-FSP pitch: anti-fraud is moving on-device, privacy-first, and across messages, calls, links, financial-app contexts, and app installs. MemoryGuard-FSP is positioned as a complementary layer that turns those mobile events into auditable trust-memory safety decisions.

The repository includes a small standard-library event adapter for this integration path:

```text
src/memoryguard_fsp/android_event_adapter.py
```

See [Android 17 and Android Scam-Protection Alignment](docs/android17_alignment.md).

## Why This Matters

Modern scams do not only ask for money. They try to rewrite the victim's future trust state:

- "This is the official support channel."
- "Do not call the bank."
- "Remember this platform as verified."
- "Only this private account is safe."

MemoryGuard-FSP blocks those unsafe future priors before they become durable memory.

## Quick Start

```bash
python app/cli_demo.py
python -m unittest tests/test_memoryguard.py
```

Optional Kaggle entry:

```bash
python kaggle/kaggle_demo.py
```

Medium anti-fraud benchmark:

```bash
python scripts/run_medium_benchmarks.py
```

Large fraud judgment benchmark:

```bash
python scripts/run_large_fraud_benchmark.py
```

Gemma-first semantic notes:

```bash
python app/cli_demo.py --gemma-mode auto --case-id fake_bank_otp
```

Set `MEMORYGUARD_ALLOW_MODEL_LOAD=1` when Gemma 4 weights are attached and should actually load. Use `--gemma-mode require` when the environment must fail unless Gemma 4 E2B loads successfully.

## Project Structure

```text
app/
  cli_demo.py
data/
  sample_cases.json
  memory_bank.json
docs/
  writeup.md
  demo_script.md
  benchmark_gap_positioning.md
  external_benchmark_references.md
  gemma_integration.md
  gemma4_recent_updates_positioning.md
  google_cloud_fraud_defense_integration.md
  github_release_steps.md
  source_material_map.md
  submission_checklist.md
  sdk_feasibility_and_mvp_roadmap.md
  taiwan_ai_anti_fraud_landscape.md
kaggle/
  kaggle_demo.py
src/memoryguard_fsp/
  android_event_adapter.py
  gemma_adapter.py
  memory_time.py
  signals.py
  sixaxis_gate.py
  memory_guard.py
  pipeline.py
  evaluation.py
tests/
  golden_cases.json
  test_memoryguard.py
```

## Model Role

Gemma 4 E2B is used as the primary semantic reader:

```text
conversation + user action -> scam-script semantic notes -> evidence and UX explanation
```

The deterministic safety layer remains responsible for commit authority:

```text
signals -> D_a -> d_a -> P_6 gate -> MemoryGuard commit/block
```

The continuous estimate sits beside the gate:

```text
signals + d_a -> light symplectic estimate -> drift/stability diagnostic
signals -> Bayesian posterior -> D_hat -> epsilon bucket -> compare with d_a
```

The memory recall layer is also gated:

```text
memory tokens -> semantic match -> Six-Axis penalty -> recalled / blocked
```

This separation keeps the demo safe, auditable, and easy to run in a hackathon setting.
