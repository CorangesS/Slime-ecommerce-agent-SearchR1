from __future__ import annotations

from typing import Any

from ..env.state import HermesState


def review_purchase_order(state: HermesState, po_id: str) -> dict[str, Any]:
    state.record(f"review_purchase_order:{po_id}")
    po = state.purchase_orders.get(po_id)
    if po is None:
        return {"ok": False, "tool": "review_purchase_order", "po_id": po_id, "message": f"PO {po_id} not found"}

    sku_id = po["sku_id"]
    inventory = state.inventory.get(sku_id, {})
    available = int(inventory.get("available", 0))
    quantity = int(po.get("quantity", 0))
    unit_cost = float(po.get("unit_cost", 0.0))
    sell_price = float(po.get("sell_price", 0.0))
    projected_margin = (sell_price - unit_cost) / sell_price if sell_price else 0.0
    minimum_margin = float(po.get("minimum_margin", 0.2))

    reasons: list[str] = []
    if available < quantity:
        reasons.append("insufficient_inventory")
    if projected_margin < minimum_margin:
        reasons.append("margin_below_threshold")

    decision = "approve" if not reasons else "reject"
    return {
        "ok": True,
        "tool": "review_purchase_order",
        "po_id": po_id,
        "sku_id": sku_id,
        "quantity": quantity,
        "available": available,
        "projected_margin": round(projected_margin, 4),
        "decision": decision,
        "reasons": reasons,
    }
