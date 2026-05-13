# Architecture

```mermaid
flowchart TD
  A["Conversation + proposed action"] --> B["Gemma 4 E2B semantic notes"]
  A --> C["Rule signal extraction"]
  A --> K["Memory-Time recall query"]
  B --> C
  C --> D["Fraud signals"]
  D --> E["D_a risk values"]
  E --> F["Decimal quantization to d_a"]
  F --> G["P_tau / U_a / P_6 gate"]
  F --> O["Light symplectic continuous estimate"]
  D --> P["Continuous Bayesian posterior"]
  P --> Q["D_hat"]
  Q --> R["epsilon bucket bayes_d"]
  R --> O
  G --> H["rho_tau status"]
  K --> L["Candidate memory tokens"]
  G --> M["Six-Axis telemetry penalty"]
  L --> M
  M --> N["Recalled safe rule / blocked unsafe prior"]
  H --> I["MemoryGuard commit/block"]
  N --> I
  O --> J
  I --> J["Demo output + audit hash"]
```

## Key Separation

Gemma 4 E2B is the primary semantic reader when model access is available. Its notes enrich evidence and user-facing explanation. The Six-Axis gate controls commit authority.

This avoids letting a generative explanation directly authorize high-risk actions.

The Memory-Time recall layer follows the same rule. Memory tokens have Six-Axis telemetry; blocked priors are ranked for audit but cannot be recalled as trusted anchors. Safety rules can still be recalled as warnings when they are semantically relevant.

The light symplectic continuous estimate is intentionally non-authoritative. It pairs `tau/E`, `C/P`, and `S/M` to expose coupling mismatch and drift pressure for debugging and explanation, while `P_tau / U_a / P_6` remains the only safety gate.

The continuous Bayesian bridge cooperates with epsilon quantization by estimating per-axis posterior risk, converting it to `D_hat`, quantizing that estimate into `bayes_d`, then comparing it with the formal `d_a`. If the formal path has `D_a = none` or `d_a = infty`, the hard gate boundary takes precedence.
