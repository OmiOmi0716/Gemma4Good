# Gemma 4 Integration Notes

The Kaggle demo is Gemma-first. It attempts Gemma 4 E2B semantic notes first, then uses a clearly labeled structured fallback if model weights or `transformers` are unavailable. Memory-Time recall remains standard-library and reproducible.

## Environment Variables

```bash
MEMORYGUARD_USE_GEMMA=1
MEMORYGUARD_GEMMA_MODE=auto
MEMORYGUARD_ALLOW_MODEL_LOAD=1
MEMORYGUARD_MODEL_ID=google/gemma-4-E2B-it
```

Modes:

```text
off     no Gemma semantic notes
auto    use Gemma-first interface; load weights only when MEMORYGUARD_ALLOW_MODEL_LOAD=1, otherwise use labeled fallback
require require Gemma 4 E2B and fail if loading is unavailable
```

## Kaggle Notebook Setup

```python
import os
os.environ["MEMORYGUARD_USE_GEMMA"] = "1"
os.environ["MEMORYGUARD_GEMMA_MODE"] = "auto"
os.environ["MEMORYGUARD_ALLOW_MODEL_LOAD"] = "1"  # set when Gemma 4 model weights are attached
os.environ["MEMORYGUARD_MODEL_ID"] = "google/gemma-4-E2B-it"
```

If the notebook has `transformers` and model access, the adapter adds Gemma 4 E2B notes to each analysis. If not, the safety gate still runs and the fallback is marked as `structured_semantic_fallback` in `gemma_status`.

## Safety Boundary

Gemma 4 output is not treated as direct commit authority. It provides semantic notes, evidence, and UX explanation, but the deterministic Six-Axis gate decides:

```text
allow_with_caution
block_or_verify
reject
```

This makes the submission safer and easier to audit.

## Recent Gemma 4 Deployment Capabilities

MemoryGuard-FSP tracks two useful Gemma 4 updates:

- Multi-Token Prediction drafters: useful for future lower-latency local inference. The current repository does not claim measured MTP speedup; it documents MTP as a deployment optimization path.
- Native tool calling: useful for structured scam-semantics extraction and safe local warning preparation. MemoryGuard validates tool calls against a small allow-list and never lets raw model output execute code.

Local tool-call contract:

```text
extract_scam_semantics(...)
prepare_user_warning(...)
```

Rejected by design:

```text
block_ip(...)
counter_attack(...)
auto_report_without_user_consent(...)
```

See [Gemma 4 Recent Updates Positioning](gemma4_recent_updates_positioning.md).

## Dual Transformer Boundary

The project treats the two transformer-facing components differently:

- Gemma 4 E2B semantic transformer: primary semantic reader for scam-script evidence when available.
- Memory-Time recall transformer: local recall over `data/memory_bank.json`, with Six-Axis penalties applied before a memory token can be recalled.

This does not require fine-tuning or editing Gemma internals. The safety contribution is the governed runtime spine around model notes, memory recall, and commit authority.
