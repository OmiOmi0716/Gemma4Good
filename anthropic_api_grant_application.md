# Anthropic API Credits Application

---

## 1. Project Title

**MemoryGuard-FSP (Gemma4Good): Open-Source AI Anti-Fraud Protection for Vulnerable Populations**

---

## 2. Executive Summary

Every minute, somewhere in the world, a person hands their life savings to a fraudster they have been made to trust. Global fraud losses now exceed **$1 trillion USD per year**, and conventional tools fail at the exact moment they are needed most — when a victim already believes the scam is real. MemoryGuard-FSP is an open-source, AI-powered anti-fraud framework that intercepts scam attempts *before* an irreversible financial action occurs, governing not just suspicious messages but the poisoned trust memories that make repeat victims so devastatingly vulnerable. Built for a Google AI competition and freely available to anyone, the system needs Anthropic API credits to sharpen its user-facing warnings into plain, empathetic language that can reach the people who need protection most.

---

## 3. Problem Statement

Fraud is no longer the domain of clumsy phishing emails. Today's scams are engineered social attacks, powered by the same AI advances that have transformed every other industry:

- **Fake bank OTP scams** impersonate financial institutions with convincing precision.
- **Romance investment fraud (Pig Butchering)** grooms victims over weeks before the kill.
- **Deepfake boss wire-transfer attacks** clone executive voices and video to authorize fraudulent transfers.
- **Memory poisoning** installs false trust premises so that later warnings are dismissed as interference.
- **Android-targeted mobile scams** exploit notification surfaces on the devices most people use for banking.

Taiwan — this project's primary market — is acutely exposed to cross-border fraud syndicates operating out of Southeast Asia. But the vulnerability is universal: elderly users, first-generation digital banking adopters, and people with limited digital literacy face these threats with no institutional protection and no safety net.

The critical gap is not word-level spam detection. It is *trust memory governance*: once a victim accepts a fraudulent premise as true, every subsequent warning arrives too late.

---

## 4. Our Solution

MemoryGuard-FSP addresses the full fraud chain through three integrated components.

**Gemma 4 E2B Semantic Transformer** is the primary reader. It ingests a conversation and a proposed user action, extracts scam-script evidence across Chinese (Mandarin) and English, and generates a human-readable risk explanation.

**Six-Axis Governance Gate** applies a deterministic, auditable safety decision across six risk dimensions — temporal urgency (tau), credential exposure (C), social manipulation (S), environmental context (E), memory integrity (M), and policy compliance (P) — producing a block, verify, or allow verdict. No generative model output can directly authorize a high-risk action. The gate is the authority; the model is the reader.

**Memory-Time Safety Layer** is the novel contribution. It prevents fraudulent trust memories from being committed as future decision priors, intercepting the compounding harm cycle. Unsafe priors are blocked; verified safety rules persist as auditable anchors.

The system includes an **Android event adapter** for mobile interception, **tool contract security** via an allowlisted AI call surface, and **70 automated tests** covering all core modules. Fully open source at [github.com/OmiOmi0716/Gemma4Good](https://github.com/OmiOmi0716/Gemma4Good).

---

## 5. Social Impact

MemoryGuard-FSP is not a commercial product. It is a safety layer for people who otherwise have none.

The populations most harmed by fraud are the same ones least equipped to recognize AI-generated scams. By acting *before* an irreversible action — wire transfer, OTP disclosure, credential sharing — the system prevents harm that no after-the-fact remedy can undo. Being open source removes the cost barrier that keeps commercial fraud-detection tools out of reach for individuals and small organizations. Taiwan-first deployment targets one of Asia's highest-density fraud-risk environments, with multilingual design enabling rapid adaptation to other Chinese-speaking markets and beyond.

---

## 6. How We Will Use Anthropic API Credits

Credits would be used exclusively to improve the quality of protection delivered to end users.

- **Clearer user warnings.** Claude would translate deterministic gate verdicts into plain, empathetic, actionable warnings — written for someone in a high-stress moment, not a security analyst.
- **Adversarial benchmark expansion.** Generate diverse, realistic scam-script variants (romance fraud, deepfake executive impersonation, OTP relay attacks) to red-team and harden the detection pipeline.
- **Mandarin-language quality assurance.** Claude's Chinese-language capabilities would ensure warning messages carry culturally accurate tone and phrasing for Taiwanese users.
- **Extended-context memory analysis.** Evaluate Claude as a complement to the Memory-Time layer for longer-horizon conversation analysis that Gemma's context window cannot cover alone.

All usage will be logged. Any improvements funded by Anthropic credits will be released under the project's existing open-source license.

---

## 7. About the Developer

I am an independent developer building MemoryGuard-FSP as a solo entry for the Kaggle Gemma 4 Good Hackathon. My focus is AI safety architecture — specifically, the governance layer between generative model outputs and high-stakes user decisions. I have no institutional backing, commercial entity, or external funding. This project is built in personal time, from a conviction that open-source safety infrastructure can protect people who would otherwise have none.

---

## 8. Conclusion

Fraud is an AI-powered arms race, and right now the victims are losing. MemoryGuard-FSP is a technically grounded attempt to shift that balance — not by building a better spam filter, but by governing the trust memory and decision gates that determine whether a person can be manipulated at all.

Anthropic API credits would let a single independent developer wield the capabilities of a frontier model in service of people with no other safety net. The result is better warnings, a stronger benchmark, and ultimately, lives protected before harm is done.

This is exactly the kind of work API credits are meant to enable.

---

*Project repository: [github.com/OmiOmi0716/Gemma4Good](https://github.com/OmiOmi0716/Gemma4Good)*
*Contact: diagnosismab@gmail.com*
