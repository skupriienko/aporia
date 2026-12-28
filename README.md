# aporia

[![CI](https://github.com/skupriienko/aporia/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/aporia/actions/workflows/ci.yml)
![Version 1.0.1](https://img.shields.io/badge/version-1.0.1-blue.svg)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![Pure Safe Rust](https://img.shields.io/badge/rust-forbid(unsafe__code)-orange.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
[![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

**Stop stalling on skills with hidden prerequisites.** `aporia` solves a competency dependency graph to pinpoint your exact *adjacent-possible* frontier, ranks the single highest-impact unlock, builds a 1%-daily Kaizen compounding schedule, and generates 60-second Kawashima prefrontal warm-up drills.

## The Problem
Picking a study target without checking its prerequisite graph wastes weeks on blocked concepts. `aporia` finds every transitive missing prerequisite for a target skill, separates what you can learn right now (`adjacent_possible`) from what is still blocked, and ranks unlocks by downstream impact—backed by a zero-dependency Pure Safe Rust worker with strict pure-Python fallback parity.

## Installation

```bash
pip install "git+https://github.com/skupriienko/aporia.git"

# Optional: build the Pure Safe Rust worker core
cargo build --release --manifest-path rust/Cargo.toml
```

## Quickstart

Deterministic `aporia` workflows and examples for **Quickstart** are documented below.

### Python API

```python
from aporia import build_study_bundle, extract_unlock_frontier

edges = [
    {"prereq": "ownership", "skill": "lifetimes"},
    {"prereq": "lifetimes", "skill": "async_rust"},
    {"prereq": "ownership", "skill": "iterators"},
]

frontier = extract_unlock_frontier(edges=edges, mastered=["ownership"])
print(frontier["adjacent_possible"])  # ['iterators', 'lifetimes']
print(frontier["top_leverage_skill"])  # 'lifetimes'

bundle = build_study_bundle(
    edges=edges,
    mastered=["ownership"],
    target="async_rust",
    days=14,
)
print(bundle["aporia"]["transitive_missing"])  # ['async_rust', 'lifetimes']
```

See [`examples/quickstart.py`](examples/quickstart.py) for a runnable end-to-end script including Kawashima drill scoring.

### CLI

```bash
aporia kawashima-drill --seed 42 --count 10
aporia kaizen-plan "Rust Borrow Checker" --days 14
aporia benchmark --iterations 200
```

Run `aporia --help` for all 9 subcommands (`analyze-aporia`, `kaizen-plan`, `kawashima-drill`, `score-drill`, `unlock-frontier`, `study-bundle`, `verify-license`, `benchmark`, `mcp`).

### MCP Server

Add `aporia-mcp` (`protocolVersion: 2026-07-28`, 8 tools) to any stdio-compatible MCP client:

```json
{
  "mcpServers": {
    "aporia": {
      "command": "aporia-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

- **`src/aporia/aporia_engine.py` & `models.py`**: High-level `extract_unlock_frontier` and `build_study_bundle` orchestration with frozen dataclasses (`CompetencyAporiaReport`, `KaizenMicrostepPlan`, `KawashimaDrillReport`).
- **`src/aporia/rust_core/`**: Automatic router (`__init__.py`) to a leak-free stdio JSON-line client (`worker.py`) for `aporia-dag-worker --worker`, with deterministic pure-Python parity (`fallback.py`). Set `APORIA_DISABLE_RUST=1` to force pure-Python execution.
- **`rust/`**: `#![forbid(unsafe_code)]` Rust crate (`aporia_dag_core`, binary `aporia-dag-worker`) using zero external crate dependencies.
- **`src/aporia/cli.py` & `mcp_server.py`**: 9-subcommand CLI (`aporia`) and stdio JSON-RPC 2.0 MCP server (`aporia-mcp`, 4 MiB line limit).
- See [`docs/spec.md`](docs/spec.md) for the full technical specification.

## Competitive Comparison Matrix

| Dimension | Static Checklists | Enterprise LMS | `aporia` |
| :--- | :--- | :--- | :--- |
| Transitive Prerequisite DAG Solver | No | Partial | Yes (`extract_unlock_frontier`) |
| Safe Rust Zero-Crate Worker | No | No | Yes (`aporia-dag-worker`) |
| Stdio MCP Server | No | No | Yes (`aporia-mcp`) |

## When NOT to Use

- **Cyclic curricula without a DAG structure**: If your competency graph has intentional mutual dependencies, `aporia` flags `has_cycle: true` and will not produce a topological unlock order.
- **Fuzzy or probabilistic skill mastery**: `aporia` models binary mastery (`mastered` vs. unmastered) rather than Bayesian knowledge tracing or spaced-repetition decay curves.
- **Large-scale enterprise LMS databases**: Designed as a fast, zero-dependency local/MCP solver rather than a persistent multi-tenant learning management system.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Released under the **MIT** License. See [`LICENSE`](LICENSE) for full terms.
