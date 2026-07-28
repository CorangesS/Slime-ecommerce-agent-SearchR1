# Synthetic dataset schema

The example reads small JSONL rows with the following shape:

```json
{
  "prompt": "Human-readable user request",
  "label": "scenario identifier",
  "metadata": {
    "task_type": "listing_creation",
    "sku_id": "SKU-1001",
    "category_id": "home-kitchen/bottles",
    "expected_tools": ["lookup_catalog", "check_inventory", "validate_listing", "create_listing_draft"],
    "tool_plan": [
      {"tool": "lookup_catalog", "arguments": {"sku_id": "SKU-1001"}},
      {"tool": "check_inventory", "arguments": {"sku_id": "SKU-1001"}}
    ],
    "expected_final": "Draft created for SKU-1001 with valid attributes and compliant policy.",
    "policy_tags": ["synthetic", "no_pii"]
  }
}
```

## Files

- `train.jsonl` — small training set for the offline example
- `eval.jsonl` — small evaluation set with the same schema
- `mock_db/*.json` — deterministic mock catalog, inventory, policy, and purchase-order data

## Notes

- Keep the rows short.
- Keep `tool_plan` explicit so the offline demo remains deterministic.
- The rollout code can fall back to task-type defaults if `tool_plan` is absent, but v0.1 uses explicit plans in the data.
