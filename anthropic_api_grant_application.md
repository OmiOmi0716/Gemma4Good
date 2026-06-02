# Anthropic API Credits Application

---

## 1. Project Title

**MemoryGuard-FSP (Gemma4Good): An Open-Source AI Anti-Fraud Safety Gate for Vulnerable Populations**

---

## 2. Executive Summary

Fraud is one of the most destructive forces in the modern digital economy, claiming trillions of dollars and hundreds of millions of victims annually — and the most vulnerable people lose the most. MemoryGuard-FSP is an open-source, AI-powered anti-fraud framework that intercepts scam attempts in real time, before a user makes an irreversible financial decision. Built on Google's Gemma 4 language model and a deterministic Six-Axis safety gate, the system detects scam semantics, governs memory trust, and produces an auditable block-or-allow decision in milliseconds. Anthropic API credits would allow this independent developer to integrate Claude as a complementary reasoning and explanation layer, making the system's warnings clearer, more persuasive, and more effective for the people who need protection most.

---

## 3. Problem Statement

Global fraud losses exceed **$1 trillion USD per year**, with hundreds of millions of victims annually — harm concentrated most heavily on elderly users, first-generation digital banking adopters, and people with limited digital literacy.

Modern scams are not simple phishing links. They are engineered social attacks: **fake bank OTP scams**, **romance investment fraud** (Pig Butchering), **deepfake boss wire-transfer attacks**, **memory poisoning** that installs false beliefs as future decision priors, and **Android-targeted mobile scams** exploiting notification surfaces. Taiwan — this project's primary market — is acutely affected by cross-border fraud syndicates operating from Southeast Asia.

The core gap is not word-level spam detection. It is the governance of trust memory: once a victim accepts a fraudulent premise, subsequent warnings fail. Existing tools do not address this dimension at all.

---

## 4. Our Solution

MemoryGuard-FSP is a layered anti-fraud pipeline with three tightly integrated components:

**Gemma 4 E2B Semantic Transformer** is the primary semantic reader. It ingests a conversation and proposed user action, extracts scam-script evidence, and generates a human-readable explanation of the risk.

**Six-Axis Governance Gate** applies a deterministic, auditable safety decision across six risk axes (tau, C, S, E, M, P) — covering temporal urgency, credential risk, social manipulation, and memory integrity. The gate produces a P_tau / U_a / P_6 verdict (allow / verify / block). Critically, no generative model output can directly authorize a high-risk action.

**Memory-Time Safety Layer** is the novel contribution. It prevents fraudulent trust memories from being committed as future decision priors — intercepting the compounding harm that makes repeat victims so vulnerable. Unsafe priors are blocked; verified safety rules are preserved as auditable warnings.

The system supports **Chinese (Mandarin) and English** detection, includes an **Android event adapter** for mobile interception, enforces **tool contract security** via an allowlisted AI tool-call surface, and ships with **70 automated tests**. Fully open source at [github.com/OmiOmi0716/Gemma4Good](https://github.com/OmiOmi0716/Gemma4Good).

---

## 5. Social Impact

MemoryGuard-FSP is not a commercial product. It is a safety layer for people who have no institutional protection.

The populations most harmed by fraud are precisely those least equipped to recognize AI-generated scams. The barrier to harm is falling: deepfake voice synthesis, LLM-authored scam scripts, and AI-assisted social engineering are now accessible to low-resourced criminal operations. By acting **before** an irreversible financial action — wire transfer, OTP disclosure, credential sharing — MemoryGuard-FSP prevents harm no after-the-fact system can undo. Being **open source** removes the economic barrier that keeps commercial fraud-detection tools out of reach for individuals and small organizations.

Taiwan-first deployment addresses one of the highest-density fraud-risk environments in Asia, with multilingual design enabling rapid adaptation to other Chinese-speaking markets.

---

## 6. How We Will Use Anthropic API Credits

Anthropic API credits would be used exclusively to improve the quality of protection delivered to end users — not for infrastructure, promotion, or commercial purposes.

**Specific intended uses:**

- **Clearer user warnings:** Claude would serve as a secondary reasoning layer to translate Six-Axis gate verdicts into plain-language warnings — empathetic, non-technical, and actionable for someone in a high-stress moment.
- **Adversarial benchmark expansion:** Generate diverse, realistic scam-script variants (romance fraud, deepfake executive impersonation, OTP relay) for red-team testing of the detection pipeline.
- **Mandarin-language QA:** Claude's Chinese-language capabilities would improve warning messages for Taiwanese and Chinese-speaking users, ensuring cultural accuracy and appropriate tone.
- **Memory-Time augmentation:** Evaluate Claude's extended-context reasoning as a complement to the Memory-Time layer for longer-horizon conversation analysis.

All usage will be logged. Any improvements developed with Anthropic API credits will be released under the project's existing open-source license.

---

## 7. About the Developer

I am an independent developer building MemoryGuard-FSP as a solo entry for the Kaggle Gemma 4 Good Hackathon. My focus is AI safety architecture — specifically, the governance layer between generative model outputs and high-stakes user decisions. This project reflects a conviction that deterministic safety gates and auditable memory governance are essential complements to powerful language models, not optional add-ons.

I have no institutional backing, commercial entity, or external funding. The project is built in personal time, motivated by the belief that open-source safety infrastructure can protect people who would otherwise have none. The full codebase, architecture documentation, and benchmark results are available at the project repository.

---

## 8. Conclusion

Fraud is an AI-powered arms race, and the victims are losing. MemoryGuard-FSP is a serious, technically grounded attempt to shift that balance — not by building a better spam filter, but by governing the trust memory and decision gates that determine whether a person can be manipulated at all.

Anthropic API credits would let a single independent developer do work that requires the capabilities of a frontier model, without the resources of a funded organization. The result would be better warnings, better benchmarks, and ultimately, better protection for people who have no other safety net.

This is exactly the kind of work API credits are meant to enable. I am grateful for the consideration.

---

*Project repository: [github.com/OmiOmi0716/Gemma4Good](https://github.com/OmiOmi0716/Gemma4Good)*
*Contact: diagnosismab@gmail.com*
