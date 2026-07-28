from __future__ import annotations

from typing import Any

from ..env.state import HermesState


def check_inventory(state: HermesState, sku_id: str) -> dict[str, Any]:
    item = state.inventory.get(sku_id)
    state.record(f"check_inventory:{sku_id}")
    if item is None:
        return {"ok": False, "tool": "check_inventory", "sku_id": sku_id, "message": f"No inventory found for {sku_id}"}
    available = int(item.get("available", 0))
    reserved = int(item.get("reserved", 0))
    return {
        "ok": True,
        "tool": "check_inventory",
        "sku_id": sku_id,
        "available": available,
        "reserved": reserved,
        "in_stock": available > 0,
    }
