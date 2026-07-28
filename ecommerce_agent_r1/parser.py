from __future__ import annotations

from dataclasses import dataclass
import json
import re
from typing import Any, Literal

ACTION_OPEN = "<action>"
ACTION_CLOSE = "</action>"
FINAL_OPEN = "<final>"
FINAL_CLOSE = "</final>"
ACTION_PATTERN = re.compile(r"<action>(.*?)</action>", re.DOTALL)
FINAL_PATTERN = re.compile(r"<final>(.*?)</final>", re.DOTALL)


@dataclass(frozen=True)
class ParsedMessage:
    kind: Literal["tool", "final"]
    tool: str | None = None
    arguments: dict[str, Any] | None = None
    content: str | None = None


def render_tool_call(tool: str, arguments: dict[str, Any]) -> str:
    payload = {"tool": tool, "arguments": arguments}
    return f"{ACTION_OPEN}{json.dumps(payload, sort_keys=True)}{ACTION_CLOSE}"


def render_final_answer(content: str) -> str:
    return f"{FINAL_OPEN}{content}{FINAL_CLOSE}"


def parse_message(text: str) -> ParsedMessage:
    action_match = ACTION_PATTERN.search(text)
    if action_match:
        payload = json.loads(action_match.group(1))
        tool = payload.get("tool")
        arguments = payload.get("arguments")
        if not isinstance(tool, str) or not isinstance(arguments, dict):
            raise ValueError(f"Invalid tool payload: {payload!r}")
        return ParsedMessage(kind="tool", tool=tool, arguments=arguments)

    final_match = FINAL_PATTERN.search(text)
    if final_match:
        content = final_match.group(1).strip()
        return ParsedMessage(kind="final", content=content)

    raise ValueError(f"Could not parse message: {text!r}")


def is_parseable(text: str) -> bool:
    try:
        parse_message(text)
    except Exception:
        return False
    return True
