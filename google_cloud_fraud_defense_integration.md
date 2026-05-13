# Google Cloud Fraud Defense Integration Notes

This note connects MemoryGuard-FSP with Google Cloud fraud-defense resources. The intended architecture is cooperative:

```text
on-device MemoryGuard
-> local warning and trust-memory gate
-> optional user-approved / partner backend signal
-> cloud-side fraud defense, account, transaction, SMS, AML, WAAP controls
```

MemoryGuard-FSP remains local-first. Google Cloud resources are optional partner/backend layers for banks, wallets, e-commerce, telecom, or reporting portals.

## 1. Fraud Defense and reCAPTCHA

Google Cloud Fraud Defense is positioned as the evolution of reCAPTCHA and covers account, transaction, SMS toll fraud, bot, and agentic-web protection.

Official resources:

- Google Cloud Fraud Defense: <https://cloud.google.com/security/products/fraud-defense>
- reCAPTCHA website security and fraud protection: <https://cloud.google.com/security/products/recaptcha>
- Introducing Google Cloud Fraud Defense: <https://cloud.google.com/blog/products/identity-security/introducing-google-cloud-fraud-defense-the-next-evolution-of-recaptcha>
- Fraud Defense documentation overview: <https://docs.cloud.google.com/recaptcha/docs/overview>
- Account Defender: <https://docs.cloud.google.com/recaptcha/docs/account-defender>
- Transaction defense: <https://docs.cloud.google.com/recaptcha/docs/fraud-prevention>
- SMS defense: <https://docs.cloud.google.com/identity-platform/docs/recaptcha-tfp>
- reCAPTCHA / Fraud Defense tier comparison: <https://docs.cloud.google.com/recaptcha/docs/compare-tiers>
- Community case note: <https://security.googlecloudcommunity.com/community-blog-42/a-recipe-for-success-with-google-cloud-fraud-defense-7310>

MemoryGuard-FSP fit:

- Use local Six-Axis output as a user-facing risk explanation.
- Use cloud Fraud Defense for partner-side account, checkout, sign-up, bot, or SMS-toll protection.
- Use reason codes and scores as another input to enterprise fraud workflows.
- Keep private chat content local unless a user or partner integration explicitly submits an evidence report.

## 2. AML AI and Vertex AI Fraud Detection

Google Cloud's AML AI and Vertex AI fraud-detection patterns are relevant for banking or enterprise-side detection, not the mobile MVP itself.

Official resources:

- AI-powered fraud detection in banking: <https://cloud.google.com/resources/content/fraud-detection-banking>
- AML AI overview: <https://docs.cloud.google.com/financial-services/anti-money-laundering/docs/concepts/overview>
- FraudFinder codelab with Vertex AI and BigQuery: <https://codelabs.developers.google.com/fraudfinder-bqml>
- Vertex AI AutoML tabular codelab: <https://codelabs.developers.google.com/vertex-automl-tabular>

Third-party reference:

- Real-time fraud detection with Vertex AI AutoML and Dataflow: <https://oneuptime.com/blog/post/2026-02-17-how-to-implement-real-time-fraud-detection-with-vertex-ai-automl-tables-and-dataflow/view>

MemoryGuard-FSP fit:

- Local MemoryGuard can identify suspicious scam-script progression before payment.
- A bank or wallet backend can combine local evidence summaries with transaction scoring.
- AML AI is for institutional risk scoring and investigation, not consumer chat monitoring.
- Vertex AI/Dataflow patterns are useful for partner-scale streaming fraud analytics.

## 3. WAAP and Cloud Armor

WAAP and Cloud Armor are infrastructure layers for websites, APIs, and bot management.

Official resources:

- Web App and API Protection: <https://cloud.google.com/security/solutions/web-app-and-api-protection>
- WAAP blog: <https://cloud.google.com/blog/products/api-management/better-app-security-with-google-clouds-waap>
- Cloud Armor bot management: <https://docs.cloud.google.com/armor/docs/bot-management>

MemoryGuard-FSP fit:

- Protect a public reporting portal from bots and abuse.
- Protect evidence-upload or SDK backend APIs.
- Add edge controls for phishing-report intake, account creation, and dashboard access.

## Suggested Hybrid Architecture

```text
Mobile SDK / local demo
  - triggered event intake
  - Gemma E2B semantic notes
  - Six-Axis gate
  - MemoryGuard commit/block
  - local evidence report

Partner backend
  - optional evidence report intake
  - Fraud Defense account / transaction / SMS checks
  - Vertex AI / BigQuery analytics
  - AML AI for regulated financial institutions
  - WAAP / Cloud Armor for API and portal protection
```

## Claim Boundary

Use:

```text
MemoryGuard-FSP can complement Google Cloud Fraud Defense-style backend protections by adding local scam-script and trust-memory safety signals before the user commits to a risky action.
```

Avoid:

```text
MemoryGuard-FSP replaces Fraud Defense, AML AI, Cloud Armor, or reCAPTCHA.
Private chats should be uploaded to the cloud by default.
Cloud-side fraud scores alone decide user safety.
```

## Submission Value

These links make the architecture more credible. The project now has:

- local-first mobile safety spine
- benchmark gap positioning
- Taiwan market context
- SDK feasibility boundary
- optional cloud fraud-defense integration path

This combination is stronger than a standalone demo because it shows how the MVP could connect to real institutional anti-fraud workflows without overclaiming full deployment readiness.
