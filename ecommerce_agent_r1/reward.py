from __future__ import annotations

from typing import Any

from .constants import BANNED_TERMS
from .slime_compat import Sample


def _contains_banned_terms(text: str) -> bool:
    lower = text.lower()
    return any(term in lower for term in BANNED_TERMS)


def _tool_coverage(expected: list[str], actual: list[str]) -> float:
    if not expected:
        return 1.0
    hits = sum(1 for tool in expected if tool in actual)
    return hits / len(expected)


def compute_reward_breakdown(sample: Sample) -> dict[str, Any]:
    metadata = sample.metadata or {}
    expected_tools = [str(tool) for tool in metadata.get("expected_tools", [])]
    tool_calls = metadata.get("tool_calls", [])
    actual_tools = [str(call.get("tool", "")) for call in tool_calls]
    expected_final = str(metadata.get("expected_final", ""))
    response_text = sample.response or ""
    final_score = 1.0 if expected_final and expected_final.lower() in response_text.lower() else 0.0
    tool_score = _tool_coverage(expected_tools, actual_tools)
    format_score = 1.0 if all(call.get("tool") and isinstance(call.get("arguments"), dict) for call in tool_calls) else 0.0
    policy_score = 0.0 if _contains_banned_terms(sample.prompt + "\n" + response_text) else 1.0
    efficiency_score = 1.0 if len(actual_tools) <= max(len(expected_tools), 1) + 1 else 0.5
    reward = round(
        0.40 * final_score
        + 0.30 * tool_score
        + 0.15 * format_score
        + 0.10 * policy_score
        + 0.05 * efficiency_score,
        4,
    )
    return {
        "reward": reward,
        "final_score": final_score,
        "tool_score": round(tool_score, 4),
        "format_score": format_score,
        "policy_score": policy_score,
        "efficiency_score": efficiency_score,
        "actual_tools": actual_tools,
        "expected_tools": expected_tools,
    }


async def reward_func(args, sample: Sample, **kwargs) -> float:
    if not isinstance(sample, Sample):
        raise TypeError("sample must be a slime Sample")
    breakdown = compute_reward_breakdown(sample)
    return float(breakdown["reward"])
