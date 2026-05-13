# Kaggle Submission Checklist

Competition:

<https://www.kaggle.com/competitions/gemma-4-good-hackathon>

## Required

- [ ] Public Kaggle writeup or notebook is readable.
- [ ] Demo video link is included.
- [ ] Repository link is included.
- [ ] README explains the problem and quick start.
- [ ] Project states how Gemma 4 E2B is used.
- [ ] Kaggle demo defaults to Gemma-first semantic mode or clearly labeled fallback.
- [ ] Project states how Memory-Time recall is governed.
- [ ] Track fit explicitly names Global Resilience / Digital Equity / Safety & Trust.
- [ ] SDK/product boundary is clear.
- [ ] Taiwan market context and differentiation are clear.
- [ ] Benchmark gap and benchmark limits are stated conservatively.
- [ ] External benchmark references include SMS LLM, phone-scam LLM, and industry anti-fraud reports.
- [ ] Optional cloud integration path is documented without overriding the local-first privacy boundary.
- [ ] Cover image / media asset is attached.
- [ ] Baseline demo runs without private data.
- [ ] Golden tests pass.
- [ ] Sensitive personal information is not included.

## Technical

- [ ] `python app/cli_demo.py` passes.
- [ ] `python -m unittest tests/test_memoryguard.py` passes.
- [ ] `outputs/demo_results.json` is generated.
- [ ] Gemma mode `off` / `auto` / `require` is documented.
- [ ] Six-Axis memory recall is documented.
- [ ] Triggered inference, opt-in privacy, and platform-permission limits are documented.
- [ ] Model output is not the sole safety authority.
- [ ] Deterministic gate decisions are auditable.
- [ ] Medium and large replay benchmark results are included.

## Story

- [ ] Demo shows one benign case.
- [ ] Demo shows one fake bank OTP case.
- [ ] Demo shows one memory poisoning case.
- [ ] Demo explains "future prior" in plain language.
- [ ] Demo ends with safe out-of-band verification.

## Risk Notes

- [ ] Clarify this is a prototype.
- [ ] Clarify it is not legal/financial advice.
- [ ] Clarify real deployment needs privacy/security review.
- [ ] Do not claim full cross-platform monitoring or active counter-scam automation.
