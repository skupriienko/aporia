# aporia Technical Specification

## Overview
`aporia` is a zero-dependency topological competency-DAG solver, 1%-daily Kaizen micro-habit planner, and deterministic Kawashima prefrontal drill generator/scorer. It ships with a Pure Safe Rust (`#![forbid(unsafe_code)]`) stdio worker (`aporia-dag-worker --worker`) and a pure-Python fallback (`aporia.rust_core.fallback`) with strict output parity.

## Architecture
- **`src/aporia/__init__.py`**: Public package exports and `__version__` (`1.0.1`).
- **`src/aporia/models.py`**: Frozen dataclasses (`CompetencyAporiaReport`, `KaizenMicrostepPlan`, `KawashimaDrillReport`).
- **`src/aporia/aporia_engine.py`**: High-level orchestration (`extract_unlock_frontier`, `build_study_bundle`).
- **`src/aporia/rust_core/`**: Backend router (`__init__.py`), leak-free stdio JSON-line worker client (`worker.py`), and pure-Python fallback (`fallback.py`). Set `APORIA_DISABLE_RUST=1` to force the pure-Python backend.
- **`src/aporia/cli.py`**: 9-subcommand CLI (`aporia`).
- **`src/aporia/mcp_server.py`**: Zero-dependency stdio JSON-RPC 2.0 MCP server (`aporia-mcp`, `protocolVersion: 2026-07-28`, 8 tools, 4 MiB line limit).
- **`rust/`**: Pure Safe Rust crate (`aporia_dag_core`, binary `aporia-dag-worker`) with zero external crate dependencies.

## Core Algorithms
1. **Competency DAG Analysis (`analyze_competency_aporia_raw`)**:
   - Accepts `edges` as `Sequence[Mapping[str, Any]]` with `prereq` and `skill` keys, `mastered` skills, and optional `target`.
   - Detects cycles via Kahn's topological sort (`has_cycle`).
   - Computes `adjacent_possible` (unmastered skills whose direct prerequisites are all mastered), `transitive_missing` (all unmastered transitive prerequisites for `target`), and `high_leverage_unlocks` (adjacent-possible nodes ranked by downstream transitive unlock count).
2. **Kaizen Compounding Schedule (`plan_kaizen_microstep_raw`)**:
   - Models `1%-daily` (`daily_gain = 0.01`) compounding from `base_minutes` over `days`, reporting `compound_multiplier`, `final_daily_minutes`, `total_invested_minutes`, and `milestones`.
3. **Kawashima Prefrontal Drill (`generate_kawashima_drill_raw`)**:
   - Uses a deterministic LCG seeded by `seed` to generate `count` arithmetic problems (`+`, `-`, `*`), scores optional `answers` against `elapsed_seconds`, and classifies `prefrontal_readiness` (`primed`, `warming_up`, etc.).

## Verification
- `pytest -q`: Unit (Rust/Python parity), integration (CLI & MCP roundtrip, 0-Cyrillic check), property (Hypothesis), fuzz, and mutation tests.
- `cargo test --manifest-path rust/Cargo.toml`: Rust unit tests.
