from __future__ import annotations

from pathlib import Path

from ecommerce_agent_r1.scenarios import load_jsonl, select_record, tool_plan

NUM_GPUS = 0


def test_dataset_loads_and_plans_match():
    records = load_jsonl(Path(__file__).resolve().parents[1] / "data" / "train.jsonl")
    assert len(records) >= 4
    listing = select_record(records, "listing_0001")
    plan = tool_plan(listing)
    assert [step["tool"] for step in plan] == ["lookup_catalog", "check_inventory", "validate_listing", "create_listing_draft"]


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__]))
