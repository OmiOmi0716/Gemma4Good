# Taiwan AI Anti-Fraud Landscape

This note connects MemoryGuard-FSP to Taiwan's 2025-2026 mobile anti-fraud ecosystem.

## Existing Market Signals

### Samsung Galaxy AI

Samsung Taiwan describes Galaxy AI call screening as a way to filter unknown calls and show a real-time text preview of the caller's purpose before the user decides whether to answer.

Source:

- <https://www.samsung.com/tw/galaxy-ai/>
- <https://www.samsung.com/tw/support/mobile-devices/how-to-use-the-call-screening-feature-with-ai-assistant-on-the-samsung-galaxy-s26-series/>

Relevance to MemoryGuard-FSP:

- Validates on-device call assistance as a mainstream phone feature.
- Supports the user-facing idea of "warn before the unsafe action."
- Does not replace MemoryGuard because the current project focuses on scam-script progression, trust-memory poisoning, and Six-Axis commit control.

### Trend Micro AI Anti-Fraud Tools

Taiwan's Criminal Investigation Bureau has publicly described collaboration with Trend Micro on AI anti-fraud tooling, including scam-risk early warning. Trend Micro also documents AI deepfake scam detection for video calls.

Sources:

- <https://www.cna.com.tw/news/asoc/202506260219.aspx>
- <https://helpcenter.trendmicro.com/zh-tw/product-support/trend-micro-check/>
- <https://helpcenter.trendmicro.com/zh-tw/article/TMKA-01159>
- <https://getdr.com/about/>

Relevance to MemoryGuard-FSP:

- Validates the public-private anti-fraud direction.
- Confirms AI-assisted scam checking and deepfake-warning features are already understandable to Taiwanese users.
- Differentiation: MemoryGuard-FSP emphasizes future-prior safety, memory commit/block, and deterministic replay rather than only checking a URL, phone number, message, or face.

### Taiwan Mobile Anti-Fraud Service

Taiwan Mobile's "Scam Buster" / "反詐戰警" materials describe anti-fraud coverage across calls, SMS, URLs, malicious apps, image/text content, and signal anomalies, plus AI-assisted warnings at large scale.

Sources:

- <https://corp.taiwanmobile.com.tw/press-release/news/press_20250708_938753.html>
- <https://corp.taiwanmobile.com/press-release/news/press_20250415_684024.html>
- <https://corp.taiwanmobile.com/press-release/news/press_20251203_752699.html>

Relevance to MemoryGuard-FSP:

- Validates telecom-side anti-fraud infrastructure.
- Supports the roadmap idea that partner integrations may be more realistic than trying to monitor every app alone.
- Differentiation: MemoryGuard-FSP can be framed as a local reasoning and memory-safety spine that complements telecom reputation feeds and URL/number blocklists.

## Positioning

MemoryGuard-FSP should not claim to replace existing Taiwanese anti-fraud apps or telecom services.

The stronger positioning is:

```text
Existing tools block suspicious calls, SMS, URLs, websites, deepfakes, and malware.
MemoryGuard-FSP adds script-level memory safety:
Does this interaction try to install a false trust prior?
Should this state be allowed to influence future decisions?
```

## Product Boundary

Taiwan's existing ecosystem also shows why the project should be conservative:

- phone and SMS protection can be practical
- partner integrations are realistic
- user opt-in and local processing matter
- full cross-app monitoring is restricted by platform permissions
- active counter-scam engagement should not be a default product claim

## Recommended Submission Language

Use:

```text
MemoryGuard-FSP complements Taiwan's emerging AI anti-fraud ecosystem by focusing on scam-script progression and trust-memory safety, rather than replacing existing phone, SMS, URL, malware, or deepfake protection tools.
```

Avoid:

```text
This replaces existing anti-fraud apps.
This monitors every app automatically.
This can actively fight scammers on behalf of users.
```

## Why This Helps

This makes the project look grounded. Taiwan already has AI call screening, AI anti-fraud apps, public-private cooperation, and telecom anti-fraud services. MemoryGuard-FSP becomes a credible next layer: a deterministic, replayable, memory-aware safety spine for scam-script detection.
