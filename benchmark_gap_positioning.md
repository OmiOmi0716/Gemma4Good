# Benchmark Gap Positioning

MemoryGuard-FSP should be positioned against a clear benchmark gap: many narrow anti-fraud or media-forensics benchmarks exist, but cross-channel scam-script progression and deployable memory-safety evaluation are still not standardized.

## Landscape

| Area | Benchmark Maturity | Notes |
| --- | --- | --- |
| SMS spam/scam text detection | Mature | Public datasets such as UCI SMS Spam Collection support repeatable text classification. SpaLLM-Guard further shows LLM evaluation methods for SMS spam under zero-shot, few-shot, fine-tuning, adversarial, and concept-drift settings. |
| Phone call scam / robocall detection | Emerging | Robocall and spam-call audio datasets exist, and recent LLM phone-scam work evaluates fraudulent call detection. Phone-scam dialogue benchmarks that combine transcript, intent, payment pressure, verification suppression, and memory poisoning are still less standardized. |
| Audio/video deepfake detection | Mature for media forensics | DFDC, ASVspoof, DeepfakeBench, and newer deepfake benchmarks evaluate synthetic media detection. |
| Deepfake scam-context detection | Gap | Media authenticity benchmarks usually do not evaluate the full fraud script: impersonation, urgency, payment request, verification suppression, and memory poisoning. |
| Cross-channel anti-fraud benchmark | Gap | There is no widely adopted public benchmark that connects ad entry, messaging escalation, phone/video pressure, payment request, and memory poisoning into one replayable case. |
| Real deployment safety evaluation | Gap | Mobile power, privacy, platform permission, false-warning burden, evidence export, and human escalation are rarely evaluated as one system-level benchmark. |
| Enterprise anti-fraud technology benchmarking | Mature as industry survey | ACFE/SAS and Alloy reports track fraud technology adoption, losses, and institutional strategy. These are market and deployment references, not direct model-accuracy benchmarks. |

## Why MemoryGuard-FSP Is Different

The project does not compete only on message classification accuracy. It evaluates whether an interaction should be allowed to become a future trust prior.

The current repository includes:

- small golden replay: 5 cases
- medium anti-fraud benchmark: 40 cases
- large fraud judgment benchmark: 200 cases
- memory-recall checks
- deterministic Six-Axis gate outputs
- local replay artifacts
- external benchmark reference mapping

This makes the demo closer to a system-safety benchmark than a single-channel classifier benchmark.

## Recommended Claim

Use:

```text
SMS spam detection and media deepfake detection already have public benchmark traditions. The open gap is cross-channel scam-script progression and trust-memory safety. MemoryGuard-FSP contributes a runnable benchmark spine for that gap.
```

Avoid:

```text
No anti-fraud benchmarks exist.
No deepfake benchmarks exist.
Our benchmark proves real-world deployment safety.
```

## Reference Anchors

- UCI SMS Spam Collection: <https://archive.ics.uci.edu/ml/datasets/SMS%2BSpam%2BCollection>
- Phone Scam LLM Detection: <https://arxiv.org/abs/2409.11643>
- SpaLLM-Guard SMS Spam LLM Evaluation: <https://arxiv.org/abs/2501.04985>
- Meta Deepfake Detection Challenge Dataset: <https://ai.meta.com/datasets/dfdc/>
- ASVspoof 2021: <https://www.asvspoof.org/index2021.html>
- DeepfakeBench: <https://arxiv.org/abs/2307.01426>
- Microsoft-Northwestern-WITNESS Benchmark: <https://www.microsoft.com/en-us/research/publication/the-microsoft-northwestern-witness-benchmark-for-deepfake-detection/>
- Robocall Audio Dataset: <https://github.com/wspr-ncsu/robocall-audio-dataset>
- ACFE / SAS 2024 Anti-Fraud Technology Benchmarking Report: <https://www.sas.com/content/dam/SAS/documents/marketing-whitepapers-ebooks/third-party-whitepapers/en/acfe-anti-fraud-technology-benchmark-report-113778.pdf>
- Alloy 2024 State of Fraud Benchmark Report: <https://www.alloy.com/reports/state-of-fraud-benchmark-report-2024>

See also [External Benchmark References](external_benchmark_references.md).

## Submission Framing

MemoryGuard-FSP should be described as an early benchmark contribution for the missing middle:

```text
not just SMS spam,
not just call blocking,
not just deepfake media detection,
but scam-script memory safety across time.
```
