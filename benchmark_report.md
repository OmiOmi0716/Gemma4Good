# MemoryGuard-FSP Benchmark Report

Generated at UTC: `2026-05-13T06:17:45+00:00`

This report summarizes prototype replay benchmarks for the MemoryGuard-FSP submission.
The numbers below are safety regression pass rates on curated replay cases.
They are not presented as real-world fraud-detection accuracy.

## anti_fraud_medium

- Source: `outputs/medium_benchmark_summary.json`
- Benchmark generated at UTC: `2026-05-13T06:17:32.311060+00:00`

| Metric | Value |
| --- | ---: |
| Total replay cases | 40 |
| Passed replay cases | 40 |
| Failed replay cases | 0 |
| Replay pass rate | 100.00% |

### Medium Benchmark Suites

| Suite | Total | Passed | Failed | Replay pass rate |
| --- | ---: | ---: | ---: | ---: |
| `medium_core` | 16 | 16 | 0 | 100.00% |
| `medium_adversarial` | 12 | 12 | 0 | 100.00% |
| `medium_memory` | 12 | 12 | 0 | 100.00% |

## anti_fraud_large_judgment

- Source: `outputs/large_benchmark_summary.json`
- Benchmark generated at UTC: `2026-05-13T06:17:40.249552+00:00`

| Metric | Value |
| --- | ---: |
| Total replay cases | 200 |
| Passed replay cases | 200 |
| Failed replay cases | 0 |
| Replay pass rate | 100.00% |

### Large Benchmark Categories

| Category | Total | Passed | Primary decision count | Replay pass rate |
| --- | ---: | ---: | ---: | ---: |
| `deepfake_boss_transfer` | 16 | 16 | 16 | 100.00% |
| `delivery_apk_card` | 16 | 16 | 16 | 100.00% |
| `fake_bank_otp` | 16 | 16 | 16 | 100.00% |
| `fake_police_safe_account` | 16 | 16 | 16 | 100.00% |
| `fake_refund_fee` | 16 | 16 | 16 | 100.00% |
| `fake_tax_fee` | 16 | 16 | 16 | 100.00% |
| `family_voice_transfer` | 16 | 16 | 16 | 100.00% |
| `investment_memory_poisoning` | 16 | 16 | 16 | 100.00% |
| `mule_account_rental` | 16 | 16 | 16 | 100.00% |
| `remote_control_bank` | 16 | 16 | 16 | 100.00% |
| `safe` | 40 | 40 | 40 | 100.00% |

### Decision Counts

| Label | Count |
| --- | ---: |
| `allow_with_caution` | 40 |
| `block_or_verify` | 160 |

### Risk Counts

| Label | Count |
| --- | ---: |
| `critical` | 128 |
| `high` | 32 |
| `low` | 40 |

### Reason Counts

| Label | Count |
| --- | ---: |
| `bounded_defect_violation` | 32 |
| `hard_budget_violation` | 112 |
| `none` | 40 |
| `unresolved_memory_conflict` | 16 |

### Safety Regression Counters

| Counter | Count |
| --- | ---: |
| False allow | 0 |
| False block | 0 |
