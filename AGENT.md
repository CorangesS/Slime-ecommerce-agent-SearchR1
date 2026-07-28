# AGENT.md

This repository is intended to be read and edited by agents. Make changes directly in the codebase; do not ask the user to hand-edit files or copy/paste code blocks back into the repo.

## Project shape

- `ecommerce_agent_r1/` is the repo-local example package.
- `data/` contains synthetic fixtures only.
- `scripts/` contains debug and training launchers.
- `configs/` contains launch templates.
- `third_party/slime/` is the vendored framework submodule; prefer keeping it untouched unless a change must integrate with slime itself.

## Non-negotiables

- Keep all data synthetic, fictional, and safe to print.
- Do not add proprietary Hermes details, real endpoints, real prompts, or internal business traces.
- Preserve slime compatibility: `generate`, `reward_func`, `Sample`, `loss_mask`, and `rollout_id` must stay consistent.
- Prefer the smallest possible change that solves the task.
- Keep functions small, explicit, and typed.
- If behavior changes, update tests and docs in the same change.

## Editing workflow

1. Read the project docs first:
   - `README.md`
   - `docs/1.md`
   - `docs/synthetic-data-policy.md`
   - `docs/architecture.md`
2. Make the change in the repo directly.
3. Run the targeted tests.
4. Run the offline debug path:
   - `bash scripts/rollout_only_debug.sh`
5. If a change touches slime integration, confirm the custom hook import paths still resolve.

## Style rules

- Match the surrounding file style and naming.
- Use descriptive names over clever abstractions.
- Keep rollout and reward behavior deterministic.
- Prefer explicit mock tools and explicit scenario metadata.
- Do not add new external dependencies unless they are required.

## Repository hygiene

- Ignore generated files such as `__pycache__/`, `*.pyc`, and `.DS_Store`.
- Avoid committing generated artifacts or transient debug output.
- If you need to introduce a new file layout, document it in the README or AGENT.md.

## Success criteria

A change is done when:

- the code is synthetic and self-contained,
- the tests pass,
- the debug rollout path works,
- and the new behavior is easy for another agent to understand.
