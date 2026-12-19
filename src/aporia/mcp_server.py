"""Zero-dependency Stdio JSON-RPC 2.0 MCP Server (protocolVersion 2026-07-28) for aporia."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .aporia_engine import build_study_bundle, extract_unlock_frontier
from .license_guard import verify_license_status
from .rust_core import (
    analyze_competency_aporia_raw,
    benchmark_backends,
    generate_kawashima_drill_raw,
    plan_kaizen_microstep_raw,
)

SERVER_NAME = "aporia-mcp"
SERVER_VERSION = "1.0.2"
PROTOCOL_VERSION = "2026-07-28"
MAX_STDIN_LINE_BYTES = 4_194_304

TOOLS: list[dict[str, Any]] = [
    {
        "name": "aporia_analyze_dag",
        "description": "Solve topological competency DAG for adjacent-possible frontier and transitive missing prereqs.",
        "inputSchema": {
            "type": "object",
            "required": ["edges", "mastered"],
            "properties": {
                "edges": {"type": "array"},
                "mastered": {"type": "array"},
                "target": {"type": "string"},
            },
        },
    },
    {
        "name": "aporia_kaizen_plan",
        "description": "Generate 1%-daily Kaizen compounding micro-habit schedule.",
        "inputSchema": {
            "type": "object",
            "required": ["skill"],
            "properties": {
                "skill": {"type": "string"},
                "days": {"type": "integer"},
                "base_minutes": {"type": "number"},
                "daily_gain": {"type": "number"},
            },
        },
    },
    {
        "name": "aporia_kawashima_drill",
        "description": "Generate deterministic 60-second arithmetic prefrontal warm-up sequence.",
        "inputSchema": {
            "type": "object",
            "properties": {"seed": {"type": "integer"}, "count": {"type": "integer"}},
        },
    },
    {
        "name": "aporia_score_drill",
        "description": "Score answers for a deterministic Kawashima drill.",
        "inputSchema": {
            "type": "object",
            "required": ["answers"],
            "properties": {
                "seed": {"type": "integer"},
                "count": {"type": "integer"},
                "answers": {"type": "array"},
                "elapsed_seconds": {"type": "number"},
            },
        },
    },
    {
        "name": "aporia_unlock_frontier",
        "description": "Extract adjacent-possible frontier and top high-leverage unlock skill.",
        "inputSchema": {
            "type": "object",
            "required": ["edges", "mastered"],
            "properties": {"edges": {"type": "array"}, "mastered": {"type": "array"}},
        },
    },
    {
        "name": "aporia_study_bundle",
        "description": "Build composite competency DAG, Kaizen schedule, and Kawashima warm-up bundle.",
        "inputSchema": {
            "type": "object",
            "required": ["edges", "mastered"],
            "properties": {
                "edges": {"type": "array"},
                "mastered": {"type": "array"},
                "target": {"type": "string"},
                "days": {"type": "integer"},
            },
        },
    },
    {
        "name": "aporia_verify_license",
        "description": "Verify MIT OSS license status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "aporia_benchmark",
        "description": "Benchmark Python fallback vs Pure Safe Rust worker.",
        "inputSchema": {"type": "object", "properties": {"iterations": {"type": "integer"}}},
    },
]


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "aporia_analyze_dag":
        return analyze_competency_aporia_raw(
            args["edges"],
            args["mastered"],
            target=str(args.get("target", "")),
        )
    if name == "aporia_kaizen_plan":
        return plan_kaizen_microstep_raw(
            str(args["skill"]),
            days=int(args.get("days", 30)),
            base_minutes=float(args.get("base_minutes", 5.0)),
            daily_gain=float(args.get("daily_gain", 0.01)),
        )
    if name == "aporia_kawashima_drill":
        return generate_kawashima_drill_raw(
            seed=int(args.get("seed", 42)),
            count=int(args.get("count", 12)),
        )
    if name == "aporia_score_drill":
        return generate_kawashima_drill_raw(
            seed=int(args.get("seed", 42)),
            count=int(args.get("count", 12)),
            answers=args["answers"],
            elapsed_seconds=float(args.get("elapsed_seconds", 60.0)),
        )
    if name == "aporia_unlock_frontier":
        return extract_unlock_frontier(args["edges"], args["mastered"])
    if name == "aporia_study_bundle":
        return build_study_bundle(
            edges=args["edges"],
            mastered=args["mastered"],
            target=str(args.get("target", "")),
            days=int(args.get("days", 30)),
        )
    if name == "aporia_verify_license":
        return verify_license_status()
    if name == "aporia_benchmark":
        return benchmark_backends(int(args.get("iterations", 200)))
    raise KeyError(f"Unknown tool {name!r}")


def handle_rpc_request(req: dict[str, Any]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method")
    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params") or {}
        try:
            payload = _call_tool(str(params.get("name", "")), dict(params.get("arguments") or {}))
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload)}],
                    "isError": False,
                },
            }
        except (KeyError, TypeError, ValueError, OSError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def run_stdio_server(stdin: TextIO | None = None, stdout: TextIO | None = None) -> None:
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        if len(line.encode("utf-8")) > MAX_STDIN_LINE_BYTES:
            resp: dict[str, Any] | None = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Request line exceeds 4 MiB guard"},
            }
        else:
            raw = line.strip()
            if not raw:
                continue
            try:
                req = json.loads(raw)
                resp = handle_rpc_request(req)
            except json.JSONDecodeError as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": str(exc)},
                }
        if resp is not None:
            out_stream.write(json.dumps(resp) + "\n")
            out_stream.flush()


def main() -> None:
    run_stdio_server()


if __name__ == "__main__":
    main()
