from __future__ import annotations

from typing import Any

from ..env.state import HermesState
from .catalog import lookup_catalog
from .inventory import check_inventory
from .listing import create_listing_draft, validate_listing, validate_policy
from .purchase_order import review_purchase_order

TOOL_REGISTRY = {
    "lookup_catalog": lookup_catalog,
    "check_inventory": check_inventory,
    "validate_listing": validate_listing,
    "validate_policy": validate_policy,
    "create_listing_draft": create_listing_draft,
    "review_purchase_order": review_purchase_order,
}


def execute_tool(state: HermesState, tool: str, arguments: dict[str, Any]) -> dict[str, Any]:
    handler = TOOL_REGISTRY.get(tool)
    if handler is None:
        state.record(f"unknown_tool:{tool}")
        return {"ok": False, "tool": tool, "message": f"Unknown tool {tool}"}
    return handler(state, **arguments)
