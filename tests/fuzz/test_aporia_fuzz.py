"""Fuzz tests for aporia-competency-dag."""
from __future__ import annotations

import io

from aporia_competency_dag import (
    analyze_competency_aporia_raw,
    generate_kawashima_drill_raw,
    plan_kaizen_microstep_raw,
)
from aporia_competency_dag.mcp_server import MAX_STDIN_LINE_BYTES, run_stdio_server


def test_fuzz_empty_and_extreme_inputs() -> None:
    assert analyze_competency_aporia_raw([], [])["node_count"] == 0
    assert plan_kaizen_microstep_raw("x", days=0, base_minutes=0.0)["days"] == 1
    assert generate_kawashima_drill_raw(seed=0, count=0)["count"] == 1


def test_fuzz_mcp_4mib_guard() -> None:
    oversized = "y" * (MAX_STDIN_LINE_BYTES + 10) + "\n"
    stdin = io.StringIO(oversized + "{broken\n")
    stdout = io.StringIO()
    run_stdio_server(stdin, stdout)
    lines = stdout.getvalue().strip().splitlines()
    assert len(lines) == 2
    assert "4 MiB" in lines[0]
    assert "-32700" in lines[1]
