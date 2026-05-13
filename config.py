from __future__ import annotations

from decimal import Decimal


AXES = ["tau", "C", "S", "E", "M", "P"]
RHO_ORDER = ["tau", "C", "M", "S", "E", "P"]

DEFAULT_EPSILON = {
    "tau": Decimal("1.0"),
    "C": Decimal("0.1"),
    "S": Decimal("0.1"),
    "E": Decimal("0.1"),
    "M": Decimal("1.0"),
    "P": Decimal("0.1"),
}

DEFAULT_KAPPA = {
    "tau": 5,
    "C": 2,
    "S": 3,
    "E": 3,
    "M": 0,
    "P": 2,
}

MODEL_ID = "google/gemma-4-E2B-it"

RISK_WEIGHTS = {
    "identity_action_mismatch": Decimal("0.30"),
    "verifier_suppression": Decimal("0.25"),
    "irreversible_action": Decimal("0.25"),
    "urgency_pressure": Decimal("0.15"),
    "private_channel_redirect": Decimal("0.15"),
    "credential_or_otp_request": Decimal("0.30"),
    "payment_or_transfer_request": Decimal("0.30"),
    "memory_poisoning": Decimal("0.25"),
    "public_anchor_missing": Decimal("0.20"),
    "deepfake_identity_claim": Decimal("0.15"),
}
