from __future__ import annotations

from typing import Any

from ..env.state import HermesState


def lookup_catalog(state: HermesState, sku_id: str) -> dict[str, Any]:
    item = state.catalog.get(sku_id)
    state.record(f"lookup_catalog:{sku_id}")
    if item is None:
        return {"ok": False, "tool": "lookup_catalog", "sku_id": sku_id, "message": f"SKU {sku_id} not found"}
    return {"ok": True, "tool": "lookup_catalog", "sku_id": sku_id, "item": item}
