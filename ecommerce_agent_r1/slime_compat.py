from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any
import sys


class SampleStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    TRUNCATED = "truncated"
    ABORTED = "aborted"
    FAILED = "failed"


@dataclass
class Sample:
    index: int | None = None
    rollout_id: int | None = None
    prompt: str = ""
    tokens: list[int] = field(default_factory=list)
    response: str = ""
    response_length: int = 0
    label: str | None = None
    reward: float | dict[str, Any] | None = None
    loss_mask: list[int] | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    status: SampleStatus = SampleStatus.PENDING

    class Status(Enum):
        PENDING = "pending"
        COMPLETED = "completed"
        TRUNCATED = "truncated"
        ABORTED = "aborted"
        FAILED = "failed"

    def to_dict(self) -> dict[str, Any]:
        return {
            "index": self.index,
            "rollout_id": self.rollout_id,
            "prompt": self.prompt,
            "tokens": list(self.tokens),
            "response": self.response,
            "response_length": self.response_length,
            "label": self.label,
            "reward": self.reward,
            "loss_mask": list(self.loss_mask) if self.loss_mask is not None else None,
            "metadata": dict(self.metadata),
            "status": self.status.value if isinstance(self.status, Enum) else str(self.status),
        }


try:
    repo_root = Path(__file__).resolve().parents[1]
    slime_root = repo_root / "third_party" / "slime"
    if slime_root.exists():
        slime_path = str(slime_root)
        if slime_path not in sys.path:
            sys.path.insert(0, slime_path)
    from slime.utils.types import Sample as SlimeSample  # noqa: E402
except Exception:
    SlimeSample = None
else:
    Sample = SlimeSample  # type: ignore[assignment]
