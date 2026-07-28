# Verification

## Offline smoke path

Run the synthetic rollout debug command:

```bash
bash scripts/rollout_only_debug.sh
```

This exercises:

- dataset loading
- mock tool execution
- prompt assembly
- trajectory construction
- reward computation

## Import smoke path

The package entrypoints should import cleanly:

- `ecommerce_agent_r1.generate.generate`
- `ecommerce_agent_r1.reward.reward_func`

## Expected behavior

- generated samples stay synthetic
- tool call ordering follows the fixture plan
- reward is deterministic for the same record
- `loss_mask` aligns with the response-side token count
