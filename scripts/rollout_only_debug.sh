# Hermes Agent synthetic debug
# use: bash scripts/rollout_only_debug.sh
DATA_FILE="${DATA_FILE:-$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)/data/train.jsonl}"
SCENARIO_ID="${SCENARIO_ID:-listing_0001}"
PYTHONPATH="${PYTHONPATH:-$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)}" python3 -m ecommerce_agent_r1.cli --data "$DATA_FILE" --scenario-id "$SCENARIO_ID" --pretty
