"""Command-line interface for aporia (9 subcommands)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .aporia_engine import build_study_bundle, extract_unlock_frontier
from .license_guard import verify_license_status
from .rust_core import (
    analyze_competency_aporia_raw,
    benchmark_backends,
    generate_kawashima_drill_raw,
    plan_kaizen_microstep_raw,
)


def _emit(data: Any) -> None:
    print(json.dumps(data, indent=2))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="aporia",
        description="Topological competency DAG solver, 1-percent-daily Kaizen planner, and Kawashima prefrontal drill.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_apo = sub.add_parser("analyze-aporia", help="Analyze skill-prerequisite DAG JSON")
    p_apo.add_argument("dag_json", type=Path)
    p_apo.add_argument("--mastered", nargs="*", default=[])
    p_apo.add_argument("--target", default="")

    p_kz = sub.add_parser(
        "kaizen-plan", help="Generate 1-percent-daily Kaizen compounding schedule"
    )
    p_kz.add_argument("skill")
    p_kz.add_argument("--days", type=int, default=30)
    p_kz.add_argument("--base-minutes", type=float, default=5.0)

    p_kw = sub.add_parser(
        "kawashima-drill", help="Generate deterministic 60-second prefrontal drill"
    )
    p_kw.add_argument("--seed", type=int, default=42)
    p_kw.add_argument("--count", type=int, default=12)

    p_sc = sub.add_parser("score-drill", help="Score answers for a deterministic Kawashima drill")
    p_sc.add_argument("--seed", type=int, default=42)
    p_sc.add_argument("--count", type=int, default=12)
    p_sc.add_argument("--answers", nargs="*", type=int, default=[])
    p_sc.add_argument("--elapsed", type=float, default=60.0)

    p_uf = sub.add_parser(
        "unlock-frontier", help="Extract adjacent-possible frontier and top leverage unlock"
    )
    p_uf.add_argument("dag_json", type=Path)
    p_uf.add_argument("--mastered", nargs="*", default=[])

    p_sb = sub.add_parser(
        "study-bundle", help="Build composite DAG, Kaizen, and warm-up drill bundle"
    )
    p_sb.add_argument("dag_json", type=Path)
    p_sb.add_argument("--mastered", nargs="*", default=[])
    p_sb.add_argument("--target", default="")
    p_sb.add_argument("--days", type=int, default=30)

    sub.add_parser("verify-license", help="Verify MIT OSS license status")

    p_bench = sub.add_parser("benchmark", help="Benchmark Python fallback vs Pure Safe Rust worker")
    p_bench.add_argument("--iterations", type=int, default=200)

    sub.add_parser("mcp", help="Run stdio JSON-RPC 2.0 MCP server (2026-07-28)")

    args = parser.parse_args(argv)
    if args.command == "analyze-aporia":
        edges = json.loads(args.dag_json.read_text(encoding="utf-8"))
        _emit(analyze_competency_aporia_raw(edges, args.mastered, target=args.target))
        return 0
    if args.command == "kaizen-plan":
        _emit(plan_kaizen_microstep_raw(args.skill, days=args.days, base_minutes=args.base_minutes))
        return 0
    if args.command == "kawashima-drill":
        _emit(generate_kawashima_drill_raw(seed=args.seed, count=args.count))
        return 0
    if args.command == "score-drill":
        _emit(
            generate_kawashima_drill_raw(
                seed=args.seed,
                count=args.count,
                answers=args.answers,
                elapsed_seconds=args.elapsed,
            )
        )
        return 0
    if args.command == "unlock-frontier":
        edges = json.loads(args.dag_json.read_text(encoding="utf-8"))
        _emit(extract_unlock_frontier(edges, args.mastered))
        return 0
    if args.command == "study-bundle":
        edges = json.loads(args.dag_json.read_text(encoding="utf-8"))
        res = build_study_bundle(
            edges=edges, mastered=args.mastered, target=args.target, days=args.days
        )
        _emit(res)
        return 0 if res["ok"] else 1
    if args.command == "verify-license":
        _emit(verify_license_status())
        return 0
    if args.command == "benchmark":
        _emit(benchmark_backends(args.iterations))
        return 0
    if args.command == "mcp":
        from .mcp_server import run_stdio_server

        run_stdio_server()
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
