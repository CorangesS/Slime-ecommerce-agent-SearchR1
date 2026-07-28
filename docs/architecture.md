# Architecture

This example keeps the slime integration thin and the domain logic synthetic.

## Flow

```text
synthetic JSONL row
  -> ecommerce_agent_r1.scenarios.sample_from_record()
  -> ecommerce_agent_r1.generate.generate()
  -> mock tools / mock environment
  -> transcript blocks + loss_mask
  -> ecommerce_agent_r1.reward.reward_func()
  -> slime Sample for training
```

## Design rules

- Keep the prompt and tool vocabulary synthetic.
- Keep the rollout deterministic for offline debugging.
- Keep the `Sample` contract compatible with slime.
- Preserve `loss_mask` boundaries around tool observations.
- Use shared `rollout_id` if one prompt ever fans out into multiple samples.

## Files to inspect first

- `ecommerce_agent_r1/generate.py`
- `ecommerce_agent_r1/reward.py`
- `ecommerce_agent_r1/trajectory.py`
- `third_party/slime/examples/search-r1/generate_with_search.py`
- `third_party/slime/docs/en/get_started/customization.md`
