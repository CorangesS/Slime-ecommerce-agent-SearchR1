from __future__ import annotations

SYSTEM_PROMPT = """You are Hermes Agent, a synthetic enterprise e-commerce assistant used for public RL examples.
Follow the mock tool plan, keep every tool call explicit, and never invent data that is not returned by the environment.
Only use fictional SKUs, fictional purchase orders, and fictional policy rules."""

TOOL_INSTRUCTIONS = {
    "listing_creation": "Use lookup_catalog, check_inventory, validate_listing, then create_listing_draft.",
    "inventory_check": "Use lookup_catalog and check_inventory, then summarize the stock position.",
    "po_review": "Use review_purchase_order and explain the approval or rejection reason.",
    "policy_validation": "Use lookup_catalog and validate_policy, then explain whether the item is publishable.",
}


def build_prompt(user_prompt: str, task_type: str, tool_names: list[str]) -> str:
    tool_line = ", ".join(tool_names)
    instruction = TOOL_INSTRUCTIONS.get(task_type, "Use the mock tools to answer the request.")
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"Task type: {task_type}\n"
        f"Available tools: {tool_line}\n"
        f"Instruction: {instruction}\n\n"
        f"User request: {user_prompt}"
    )
