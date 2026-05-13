# SDK Feasibility and MVP Roadmap

## Position

MemoryGuard-FSP should be presented as a privacy-first anti-fraud SDK path, not as an always-on surveillance app.

The feasible near-term shape is:

```text
low-cost trigger
-> local semantic analysis
-> Six-Axis gate
-> MemoryGuard prior control
-> user warning / evidence report
```

The demo repository implements the core detection spine. A production SDK would wrap this spine behind mobile-safe event APIs.

## What Is Feasible

### Core Detection Logic

Feasible now. The current pipeline already demonstrates:

- fraud signal extraction
- Six-Axis `D_a -> d_a -> P_6` gating
- Memory-Time recall
- blocked unsafe trust priors
- reproducible benchmark replay

This is the core value. The system detects scam scripts as evolving patterns, not only as isolated suspicious words.

### Triggered On-Device Inference

Feasible as an MVP design.

The SDK should not run continuous model inference. It should use a staged trigger path:

```text
notification / shared text / URL / user report
-> cheap rule prefilter
-> optional embedding or hash match
-> Gemma E2B notes only when suspicious
-> Six-Axis decision
```

This keeps compute bounded. The model wakes only on suspicious events, then returns to idle.

### SDK, Not Standalone-Only App

The preferred product surface is an SDK that a wallet, bank, messaging helper, browser, or security app can integrate.

Minimal API shape:

```text
analyze_event(event) -> decision + reason + safe_action
commit_or_block_memory(case_id, analysis) -> memory result
export_evidence_report(case_id) -> user-controlled report
```

The standalone app can still exist as a demo, but the SDK is the scalable integration path.

## What Must Be Constrained

### Cross-Platform Full Monitoring

Hard. LINE, WhatsApp, Meta apps, browser views, and ads do not expose uniform message content APIs.

Production routes must be explicit:

- user-shared text or screenshot
- notification summaries where platform policy allows
- browser extension / web SDK integration
- partner integration with banks or security apps
- Android Accessibility only with strict disclosure and narrow scope

The public claim should be "triggered and permissioned analysis," not "monitor every app."

### Active Counter-Scam Automation

High risk. Automatic replies to scammers can create legal, safety, and platform-policy problems.

Default MVP behavior should be defensive:

- warn the user
- recommend official/public verification
- block unsafe memory commits
- generate a user-controlled evidence report

Active engagement, deception, or scammer interaction should remain out of scope unless handled by authorized investigators.

### Raw Data Upload

Avoid by default. The safer claim is local-first:

- raw messages stay on device
- reports are generated locally
- user chooses whether to export
- no silent upload of private chats

## Mobile Resource Strategy

| Layer | Runtime Cost | MVP Strategy |
| --- | --- | --- |
| Rule prefilter | Very low | Always available |
| Memory hash / template check | Low | Local cache |
| Gemma E2B semantic notes | Medium | Triggered only |
| Six-Axis gate | Low | Deterministic |
| Evidence report | Low | On demand |

The project should emphasize triggered inference rather than always-on inference.

## MVP Roadmap

### Phase 0: Current Hackathon Spine

Done in this repository:

- CLI demo
- Kaggle demo
- Gradio demo
- Six-Axis gate
- Memory-Time recall
- medium and large anti-fraud benchmarks

### Phase 1: SDK Interface Prototype

Next feasible step:

- define event schema for text, URL, sender, app source, and user action
- expose `analyze_event`
- return JSON decision with reason and recommended action
- keep all processing local

### Phase 2: Android Trigger Prototype

Android is the more realistic first platform:

- user share-sheet intake
- notification listener where policy allows
- optional Accessibility proof of concept only for consenting test devices
- local evidence report export

### Phase 3: Partner Integrations

Higher-value path:

- bank app warning integration
- browser extension for suspicious landing pages
- security app plugin
- official reporting workflow

## Public Claim Boundary

Recommended claim:

```text
MemoryGuard-FSP is a runnable anti-fraud safety spine and SDK-ready architecture for triggered, privacy-first scam detection.
```

Avoid overclaiming:

```text
Monitors every app automatically.
Actively fights scammers.
Guarantees detection of all scams.
Bypasses platform privacy boundaries.
```

## Why This Helps the Submission

This roadmap shows that the project is not only a benchmark demo. It has a plausible product path while respecting mobile power limits, platform permission boundaries, privacy expectations, and legal safety.
