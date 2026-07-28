from __future__ import annotations

from typing import Any

from ..env.state import HermesState


def validate_policy(state: HermesState, sku_id: str, category_id: str, attributes: dict[str, Any]) -> dict[str, Any]:
    state.record(f"validate_policy:{sku_id}")
    policies = state.policies.get("categories", {})
    global_policy = state.policies.get("global", {})
    category_policy = policies.get(category_id, {})
    issues: list[str] = []

    required_attributes = category_policy.get("required_attributes", [])
    for field in required_attributes:
        if field not in attributes or attributes[field] in (None, ""):
            issues.append(f"missing_required_attribute:{field}")

    forbidden_keywords = [*(global_policy.get("banned_terms", [])), *(category_policy.get("forbidden_keywords", []))]
    rendered = " ".join(str(value) for value in attributes.values()).lower()
    for keyword in forbidden_keywords:
        if keyword.lower() in rendered:
            issues.append(f"forbidden_keyword:{keyword}")

    ok = not issues
    return {
        "ok": ok,
        "tool": "validate_policy",
        "sku_id": sku_id,
        "category_id": category_id,
        "required_attributes": required_attributes,
        "issues": issues,
    }


def validate_listing(state: HermesState, sku_id: str, category_id: str, attributes: dict[str, Any]) -> dict[str, Any]:
    state.record(f"validate_listing:{sku_id}")
    catalog_item = state.catalog.get(sku_id)
    issues: list[str] = []
    if catalog_item is None:
        issues.append("missing_catalog_item")
    elif catalog_item.get("category_id") != category_id:
        issues.append("category_mismatch")

    policy_result = validate_policy(state, sku_id, category_id, attributes)
    issues.extend(policy_result["issues"])
    return {
        "ok": not issues,
        "tool": "validate_listing",
        "sku_id": sku_id,
        "category_id": category_id,
        "attributes": attributes,
        "issues": issues,
    }


def create_listing_draft(state: HermesState, sku_id: str, category_id: str, attributes: dict[str, Any]) -> dict[str, Any]:
    state.record(f"create_listing_draft:{sku_id}")
    validation = validate_listing(state, sku_id, category_id, attributes)
    draft_id = f"DRF-{len(state.listings) + 1:04d}"
    draft = {
        "draft_id": draft_id,
        "sku_id": sku_id,
        "category_id": category_id,
        "attributes": attributes,
        "valid": validation["ok"],
    }
    if validation["ok"]:
        state.listings.append(draft)
        return {"ok": True, "tool": "create_listing_draft", **draft, "message": f"Created draft {draft_id}"}
    return {"ok": False, "tool": "create_listing_draft", **draft, "issues": validation["issues"], "message": "Draft rejected by policy"}
