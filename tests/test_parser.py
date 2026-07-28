from __future__ import annotations

from ecommerce_agent_r1.parser import is_parseable, parse_message, render_final_answer, render_tool_call

NUM_GPUS = 0


def test_render_and_parse_tool_call():
    text = render_tool_call("lookup_catalog", {"sku_id": "SKU-1001"})
    parsed = parse_message(text)
    assert parsed.kind == "tool"
    assert parsed.tool == "lookup_catalog"
    assert parsed.arguments == {"sku_id": "SKU-1001"}


def test_render_and_parse_final_answer():
    text = render_final_answer("done")
    parsed = parse_message(text)
    assert parsed.kind == "final"
    assert parsed.content == "done"


def test_parseability_guard():
    assert is_parseable(render_final_answer("ok"))
    assert not is_parseable("plain text only")


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__]))
