from __future__ import annotations

from pathlib import Path
import asyncio

from ecommerce_agent_r1.generate import generate
from ecommerce_agent_r1.reward import compute_reward_breakdown, reward_func
from ecommerce_agent_r1.scenarios import load_jsonl, select_record
from ecommerce_agent_r1.slime_compat import Sample

NUM_GPUS = 0


def _make_sample(label: str) -> Sample:
    records = load_jsonl(Path(__file__).resolve().parents[1] / "data" / "train.jsonl")
    record = select_record(records, label)
    return Sample(prompt=record.prompt, label=record.label, metadata=dict(record.metadata))


def test_generate_builds_valid_sample():
    sample = _make_sample("listing_0001")
    result = asyncio.run(generate(object(), sample, {}))
    assert isinstance(result, Sample)
    assert result.status == Sample.Status.COMPLETED
    assert result.reward is not None
    assert len(result.loss_mask or []) == result.response_length
    assert result.metadata["tool_names"] == ["lookup_catalog", "check_inventory", "validate_listing", "create_listing_draft"]
    assert result.metadata["reward_breakdown"]["reward"] == result.reward


def test_reward_is_deterministic():
    sample = _make_sample("po_0001")
    generated = asyncio.run(generate(object(), sample, {}))
    first = asyncio.run(reward_func(object(), generated))
    second = asyncio.run(reward_func(object(), generated))
    assert first == second
    breakdown = compute_reward_breakdown(generated)
    assert breakdown["reward"] == first
    assert breakdown["actual_tools"] == ["review_purchase_order"]


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__]))
