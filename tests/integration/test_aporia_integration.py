"""Integration tests for aporia CLI, MCP server, and 0-Cyrillic purity."""

from __future__ import annotations

import io
import json
import re
from pathlib import Path

from aporia.cli import main as cli_main
from aporia.mcp_server import PROTOCOL_VERSION, TOOLS, run_stdio_server


def test_cli_and_mcp_roundtrip(tmp_path: Path) -> None:
    dag_f = tmp_path / "dag.json"
    dag_f.write_text(
        json.dumps([{"prereq": "a", "skill": "b"}, {"prereq": "b", "skill": "c"}]), encoding="utf-8"
    )

    assert cli_main(["analyze-aporia", str(dag_f), "--mastered", "a", "--target", "c"]) == 0
    assert cli_main(["kaizen-plan", "b", "--days", "14"]) == 0
    assert cli_main(["kawashima-drill", "--seed", "42", "--count", "4"]) == 0
    assert cli_main(["score-drill", "--seed", "42", "--count", "4", "--answers", "1", "2"]) == 0
    assert cli_main(["unlock-frontier", str(dag_f), "--mastered", "a"]) == 0
    assert cli_main(["study-bundle", str(dag_f), "--mastered", "a", "--target", "c"]) == 0
    assert cli_main(["verify-license"]) == 0
    assert cli_main(["benchmark", "--iterations", "10"]) == 0

    reqs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "aporia_verify_license", "arguments": {}},
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in reqs) + "\n")
    stdout = io.StringIO()
    run_stdio_server(stdin, stdout)
    resps = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
    assert len(resps) == 3
    assert resps[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert len(resps[1]["result"]["tools"]) == len(TOOLS) == 8
    assert resps[2]["result"]["isError"] is False


def test_zero_cyrillic_and_no_forbidden_substring_in_repo() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    cyrillic = re.compile(r"[\u0400-\u04FF]")
    for p in repo_root.rglob("*"):
        if not p.is_file() or ".git" in p.parts or "target" in p.parts or "__pycache__" in p.parts:
            continue
        if p.suffix in {".py", ".rs", ".md", ".toml"}:
            text = p.read_text(encoding="utf-8")
            assert not cyrillic.search(text), f"Cyrillic found in {p}"
            if p.suffix == ".py":
                assert ("shell" + "=") not in text, f"Forbidden substring found in {p}"
