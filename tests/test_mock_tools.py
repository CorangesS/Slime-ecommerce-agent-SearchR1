from __future__ import annotations

import json
from pathlib import Path

from ecommerce_agent_r1.env.state import load_mock_state
from ecommerce_agent_r1.tools import execute_tool

NUM_GPUS = 0


def test_mock_tools_follow_synthetic_state():
    state = load_mock_state(Path(__file__).resolve().parents[1] / "data" / "mock_db")

    catalog = execute_tool(state, "lookup_catalog", {"sku_id": "SKU-1001"})
    assert catalog["ok"] is True
    assert catalog["item"]["category_id"] == "home-kitchen/bottles"

    inventory = execute_tool(state, "check_inventory", {"sku_id": "SKU-1001"})
    assert inventory["ok"] is True
    assert inventory["available"] == 120

    policy = execute_tool(
        state,
        "validate_listing",
        {
            "sku_id": "SKU-1001",
            "category_id": "home-kitchen/bottles",
            "attributes": {"material": "stainless steel", "capacity_ml": 750, "color": "silver"},
        },
    )
    assert policy["ok"] is True

    draft = execute_tool(
        state,
        "create_listing_draft",
        {
            "sku_id": "SKU-1001",
            "category_id": "home-kitchen/bottles",
            "attributes": {"material": "stainless steel", "capacity_ml": 750, "color": "silver"},
        },
    )
    assert draft["ok"] is True
    assert draft["draft_id"].startswith("DRF-")


def test_purchase_order_review_rejects_low_inventory():
    state = load_mock_state(Path(__file__).resolve().parents[1] / "data" / "mock_db")
    result = execute_tool(state, "review_purchase_order", {"po_id": "PO-7782"})
    assert result["ok"] is True
    assert result["decision"] == "reject"
    assert "insufficient_inventory" in result["reasons"]


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__]))
