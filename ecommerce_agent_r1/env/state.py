from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import json
from typing import Any


@dataclass
class HermesState:
    catalog: dict[str, dict[str, Any]]
    inventory: dict[str, dict[str, Any]]
    policies: dict[str, Any]
    purchase_orders: dict[str, dict[str, Any]]
    listings: list[dict[str, Any]] = field(default_factory=list)
    audit_log: list[str] = field(default_factory=list)

    def record(self, message: str) -> None:
        self.audit_log.append(message)


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_mock_state(data_dir: Path | None = None) -> HermesState:
    root = data_dir or (_repo_root() / "data" / "mock_db")
    return HermesState(
        catalog=_load_json(root / "catalog.json"),
        inventory=_load_json(root / "inventory.json"),
        policies=_load_json(root / "policies.json"),
        purchase_orders=_load_json(root / "purchase_orders.json"),
    )
