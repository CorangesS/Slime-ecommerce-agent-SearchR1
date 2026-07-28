from __future__ import annotations

import argparse
import asyncio
from pathlib import Path
import json

from .generate import generate
from .scenarios import load_jsonl, record_to_sample, select_record


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the Hermes Agent synthetic rollout debug path.")
    parser.add_argument("--data", type=Path, required=True, help="Path to a JSONL dataset.")
    parser.add_argument("--scenario-id", required=True, help="Scenario label to run.")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print the generated sample.")
    return parser


async def run(data: Path, scenario_id: str):
    records = load_jsonl(data)
    record = select_record(records, scenario_id)
    sample = record_to_sample(record)
    return await generate(argparse.Namespace(), sample, {})


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    sample = asyncio.run(run(args.data, args.scenario_id))
    payload = sample.to_dict()
    text = json.dumps(payload, indent=2 if args.pretty else None, sort_keys=True, default=str)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
