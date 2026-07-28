from __future__ import annotations

from dataclasses import dataclass, field
from hashlib import blake2s
import re
from typing import Any

from .constants import DEFAULT_ROLLOUT_ID
from .slime_compat import Sample

TOKEN_PATTERN = re.compile(r"\w+|[^\w\s]", re.UNICODE)


@dataclass(frozen=True)
class TranscriptEvent:
    role: str
    text: str
    trainable: bool = True
    metadata: dict[str, Any] = field(default_factory=dict)


def tokenize_text(text: str) -> list[int]:
    tokens = TOKEN_PATTERN.findall(text)
    ids: list[int] = []
    for token in tokens:
        digest = blake2s(token.encode("utf-8"), digest_size=4).digest()
        ids.append(int.from_bytes(digest, "big", signed=False))
    return ids


def build_sample(
    *,
    prompt: str,
    events: list[TranscriptEvent],
    label: str | None,
    reward: float | None,
    status: Sample.Status,
    metadata: dict[str, Any],
    rollout_id: int | None = None,
) -> Sample:
    response_parts: list[str] = []
    response_tokens: list[int] = []
    loss_mask: list[int] = []
    event_records: list[dict[str, Any]] = []

    for event in events:
        segment_text = event.text if event.text.endswith("\n") else f"{event.text}\n"
        segment_tokens = tokenize_text(segment_text)
        response_parts.append(event.text)
        response_tokens.extend(segment_tokens)
        loss_mask.extend([1 if event.trainable else 0] * len(segment_tokens))
        event_records.append({"role": event.role, "text": event.text, "trainable": event.trainable, **event.metadata})

    prompt_tokens = tokenize_text(prompt)
    sample = Sample(
        prompt=prompt,
        label=label,
        tokens=prompt_tokens + response_tokens,
        response="\n".join(response_parts),
        response_length=len(response_tokens),
        loss_mask=loss_mask,
        reward=reward,
        status=status,
        metadata={**metadata, "events": event_records},
        rollout_id=DEFAULT_ROLLOUT_ID if rollout_id is None else rollout_id,
    )
    return sample


def response_text(events: list[TranscriptEvent]) -> str:
    return "\n".join(event.text for event in events)
