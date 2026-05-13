# External Benchmark References

This note records public benchmark and industry references that support the MemoryGuard-FSP positioning. The purpose is not to claim that MemoryGuard replaces these benchmarks. The purpose is to show where existing work is strong, and where MemoryGuard contributes a different replayable safety layer.

## Academic References

| Reference | Area | What It Supports | MemoryGuard-FSP Position |
| --- | --- | --- | --- |
| Combating Phone Scams with LLM-based Detection: Where Do We Stand? <https://arxiv.org/abs/2409.11643> | Phone scam dialogue detection | Phone-call scam detection with LLMs is an active emerging benchmark area. The paper directly discusses LLM-based fraudulent phone call detection and notes challenges such as dataset bias, low recall, and hallucinations. | MemoryGuard should not claim that phone-scam benchmarks do not exist. It should claim that phone-scam dialogue detection is emerging, while cross-channel trust-memory safety remains less standardized. |
| SpaLLM-Guard: Pairing SMS Spam Detection Using Open-source and Commercial LLMs <https://arxiv.org/abs/2501.04985> | SMS spam/scam text detection | SMS spam detection has more mature text-classification evaluation methods. The paper evaluates LLMs under zero-shot, few-shot, fine-tuning, and adversarial/concept-drift conditions. | MemoryGuard should not compete as a generic SMS classifier. It should use SMS as one entry channel in a broader scam-script progression benchmark. |

## Industry References

| Reference | Area | What It Supports | MemoryGuard-FSP Position |
| --- | --- | --- | --- |
| ACFE / SAS 2024 Anti-Fraud Technology Benchmarking Report <https://www.sas.com/content/dam/SAS/documents/marketing-whitepapers-ebooks/third-party-whitepapers/en/acfe-anti-fraud-technology-benchmark-report-113778.pdf> | Enterprise anti-fraud technology adoption | Anti-fraud programs are actively evaluating AI, ML, analytics, case management, digital forensics, and generative AI, but adoption and governance remain practical concerns. | MemoryGuard should be framed as a lightweight, auditable prototype that can complement institutional tools, not as a full enterprise fraud stack. |
| SAS press release on the ACFE/SAS 2024 report <https://www.sas.com/en_us/news/press-releases/2024/february/acfe-anti-fraud-tech-study-generative-ai.html> | Report context | SAS describes the 2024 study as the third ACFE/SAS global anti-fraud technology benchmarking study, based on nearly 1,200 ACFE members surveyed in late 2023. | This supports the claim that anti-fraud AI interest is high, but production adoption requires governance and responsible deployment. |
| Alloy 2024 State of Fraud Benchmark Report <https://www.alloy.com/reports/state-of-fraud-benchmark-report-2024> | Financial institution fraud trends | Alloy reports benchmark data for banks, fintechs, and credit unions, including fraud losses, attack frequency, and fraud prevention strategy. | MemoryGuard's strongest pitch is pre-transaction user-side prevention and safer evidence/risk summaries before institutional loss occurs. |
| Alloy 2024 State of Fraud Benchmark Report PDF <https://use.alloy.co/rs/915-RMN-264/images/2024-State-of-Fraud-Benchmark-Report_Alloy.pdf> | Financial fraud benchmark PDF | The PDF provides detailed financial-services fraud trend and investment data. | Use it for market urgency and institutional relevance, not as a direct accuracy benchmark. |

## Recommended Submission Claim

Use:

```text
Public benchmarks and reports already cover SMS spam detection, emerging phone-scam LLM detection, media deepfake detection, and enterprise fraud technology adoption. MemoryGuard-FSP targets the missing middle: cross-channel scam-script progression and trust-memory safety, with replayable cases and deterministic audit logs.
```

Avoid:

```text
No one has benchmarked anti-fraud LLMs.
Phone scam or SMS scam benchmarks do not exist.
Industry fraud technology reports prove this prototype is production-ready.
```

## Practical Evaluation Boundary

MemoryGuard-FSP evaluation should remain conservative:

- Compare against benchmark categories, not against every paper's exact score.
- Treat 200/200 local replay as prototype regression quality, not real-world deployment proof.
- Keep false-positive, privacy, platform-permission, evidence-export, and human-escalation limits visible.
- Use outside reports to justify the problem and gap, not to overstate readiness.
