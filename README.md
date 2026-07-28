# slime-ecommerce-agent-r1

This repository is a desensitized, public teaching example for enterprise e-commerce Agent RL post-training.

It follows the same customization pattern used by slime's Search-R1 example:

- custom multi-turn rollout generation
- custom reward computation
- synthetic tool calls and environment state
- token-based samples with `loss_mask` separation

Nothing in this repo should be treated as an internal Hermes Agent implementation. The code is intentionally synthetic and safe to open source.

## Repository layout

- `ecommerce_agent_r1/` — repo-local example package
- `data/` — synthetic prompts and mock business state
- `scripts/` — rollout/debug/training launchers
- `configs/` — slim configuration templates
- `third_party/slime/` — upstream framework submodule

## Quick start

Run the offline debug path first:

```bash
bash scripts/rollout_only_debug.sh
```

That command runs one synthetic rollout through the example package, prints the generated trajectory, and computes the reward locally.

## Slime integration

The training hook entrypoints are:

- `ecommerce_agent_r1.generate.generate`
- `ecommerce_agent_r1.reward.reward_func`

These are designed to be wired through slime's `--custom-generate-function-path` and `--custom-rm-path` flags.

## Training template

A training launcher template lives in:

- `scripts/run_hermes_agent_r1.sh`

It mirrors the Search-R1 layout while keeping the domain logic synthetic and repo-local.

## Safety boundary

This project uses fictional SKUs, fictional purchase orders, and mock tool outputs only. See `docs/synthetic-data-policy.md` for the data boundary.
