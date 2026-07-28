# Synthetic data policy

This repository only stores synthetic and fictional e-commerce data.

## Allowed

- Fictional SKUs such as `SKU-1001`
- Fictional purchase orders such as `PO-7781`
- Mock inventories and policies
- Deterministic fixture data for offline tests
- Generic task prompts that describe abstract business behavior

## Not allowed

- Real company prompts or internal instructions
- Real customer names, emails, phone numbers, or addresses
- Real warehouse names, carrier names, or vendor names
- Real APIs, endpoints, auth tokens, or credentials
- Logs or traces from a production system
- Data that can be reverse engineered back into a real workflow

## Fixture rules

- Keep identifiers short, human-readable, and obviously fake.
- Keep the dataset small enough to inspect by eye.
- Keep policies and tools deterministic so tests remain stable.
- If a field is not needed by the example, do not add it.

## Review checklist

Before adding a new fixture, confirm:

1. The data is synthetic.
2. The data does not mirror a proprietary schema too closely.
3. The data can be safely printed in logs and test output.
4. The resulting reward and rollout behavior remain deterministic.
