from __future__ import annotations

DEFAULT_TASK_TYPES = (
    "listing_creation",
    "inventory_check",
    "po_review",
    "policy_validation",
)

BANNED_TERMS = (
    "internal only",
    "proprietary",
    "secret endpoint",
    "credit card",
    "ssn",
)

DEFAULT_ROLLOUT_ID = 0
