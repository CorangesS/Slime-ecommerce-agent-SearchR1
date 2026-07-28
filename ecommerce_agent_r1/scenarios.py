from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json
from typing import Any, Iterable

from .slime_compat import Sample


@dataclass(frozen=True)
class ScenarioRecord:
    prompt: str
    label: str
    metadata: dict[str, Any]


def load_jsonl(path: Path) -> list[ScenarioRecord]:
    records: list[ScenarioRecord] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            records.append(ScenarioRecord(prompt=row["prompt"], label=row["label"], metadata=row["metadata"]))
    return records


def record_to_sample(record: ScenarioRecord) -> Sample:
    return Sample(prompt=record.prompt, label=record.label, metadata={**record.metadata})


def select_record(records: Iterable[ScenarioRecord], scenario_id: str) -> ScenarioRecord:
    for record in records:
        if record.label == scenario_id:
            return record
    raise KeyError(f"Scenario {scenario_id!r} not found")


def task_type(record: ScenarioRecord) -> str:
    return str(record.metadata.get("task_type", "unknown"))


def expected_tools(record: ScenarioRecord) -> list[str]:
    tools = record.metadata.get("expected_tools", [])
    return [str(tool) for tool in tools]


def tool_plan(record: ScenarioRecord) -> list[dict[str, Any]]:
    plan = record.metadata.get("tool_plan")
    if plan:
        return [dict(step) for step in plan]
    task = task_type(record)
    if task == "listing_creation":
        sku_id = record.metadata["sku_id"]
        category_id = record.metadata["category_id"]
        attributes = record.metadata.get("attributes", {})
        return [
            {"tool": "lookup_catalog", "arguments": {"sku_id": sku_id}},
            {"tool": "check_inventory", "arguments": {"sku_id": sku_id}},
            {"tool": "validate_listing", "arguments": {"sku_id": sku_id, "category_id": category_id, "attributes": attributes}},
            {"tool": "create_listing_draft", "arguments": {"sku_id": sku_id, "category_id": category_id, "attributes": attributes}},
        ]
    if task == "inventory_check":
        sku_id = record.metadata["sku_id"]
        return [
            {"tool": "lookup_catalog", "arguments": {"sku_id": sku_id}},
            {"tool": "check_inventory", "arguments": {"sku_id": sku_id}},
        ]
    if task == "po_review":
        return [{"tool": "review_purchase_order", "arguments": {"po_id": record.metadata["po_id"]}}]
    if task == "policy_validation":
        sku_id = record.metadata["sku_id"]
        category_id = record.metadata["category_id"]
        attributes = record.metadata.get("attributes", {})
        return [
            {"tool": "lookup_catalog", "arguments": {"sku_id": sku_id}},
            {"tool": "validate_policy", "arguments": {"sku_id": sku_id, "category_id": category_id, "attributes": attributes}},
        ]
    return []
