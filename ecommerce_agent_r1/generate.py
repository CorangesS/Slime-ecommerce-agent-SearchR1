from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from .env.state import load_mock_state
from .parser import parse_message, render_final_answer, render_tool_call
from .prompts import build_prompt
from .reward import compute_reward_breakdown
from .scenarios import ScenarioRecord, tool_plan
from .slime_compat import Sample
from .tools import execute_tool
from .trajectory import TranscriptEvent, build_sample


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _render_observation(result: dict[str, Any]) -> str:
    return f"<observation>{result}</observation>"


def _normalise_plan(record: ScenarioRecord) -> list[dict[str, Any]]:
    return tool_plan(record)


async def generate(args, sample: Sample, sampling_params: dict[str, Any], evaluation: bool = False):
    if not isinstance(sample, Sample):
        raise TypeError("sample must be a slime Sample")

    metadata = dict(sample.metadata or {})
    task = str(metadata.get("task_type", "unknown"))
    current_record = ScenarioRecord(prompt=sample.prompt, label=str(sample.label or ""), metadata=metadata)
    plan = _normalise_plan(current_record)
    tool_names = [step["tool"] for step in plan]
    prompt = build_prompt(sample.prompt, task, tool_names)
    state = load_mock_state(_repo_root() / "data" / "mock_db")

    events: list[TranscriptEvent] = []
    tool_calls: list[dict[str, Any]] = []

    for step in plan:
        action_text = render_tool_call(step["tool"], step.get("arguments", {}))
        parsed_action = parse_message(action_text)
        tool_result = execute_tool(state, parsed_action.tool or "", parsed_action.arguments or {})
        tool_calls.append({"tool": parsed_action.tool, "arguments": parsed_action.arguments or {}, "result": tool_result})
        events.append(TranscriptEvent(role="assistant", text=action_text, trainable=True, metadata={"tool": parsed_action.tool}))
        events.append(TranscriptEvent(role="tool", text=_render_observation(tool_result), trainable=False, metadata={"tool": parsed_action.tool}))

    final_answer = str(metadata.get("expected_final", f"Completed {task} successfully."))
    final_text = render_final_answer(final_answer)
    events.append(TranscriptEvent(role="assistant", text=final_text, trainable=True, metadata={"final": True}))

    output_metadata = {
        **metadata,
        "user_prompt": sample.prompt,
        "tool_calls": tool_calls,
        "tool_names": tool_names,
        "expected_tools": metadata.get("expected_tools", tool_names),
        "expected_final": final_answer,
        "task_type": task,
        "context_prompt": prompt,
    }
    rollout_id = sample.rollout_id if sample.rollout_id is not None else (sample.index if sample.index is not None else 0)
    generated = build_sample(
        prompt=prompt,
        events=events,
        label=sample.label,
        reward=None,
        status=Sample.Status.COMPLETED,
        metadata=output_metadata,
        rollout_id=rollout_id,
    )
    breakdown = compute_reward_breakdown(generated)
    generated.reward = breakdown["reward"]
    generated.metadata["reward_breakdown"] = breakdown
    return generated
