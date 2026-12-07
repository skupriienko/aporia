# aporia-competency-dag

[![CI](https://github.com/skupriienko/aporia-competency-dag/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/aporia-competency-dag/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Safe Rust](https://img.shields.io/badge/rust-forbid(unsafe__code)-orange.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
[![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

> Zero-dependency topological skill-prerequisite DAG solver (adjacent-possible frontier, transitive missing prerequisites, high-leverage unlocks), 1%-daily Kaizen planner, and Kawashima drill scorer with Pure Safe Rust core.

## Why It Exists

Learners and engineering teams stall when they tackle skills whose transitive prerequisites are missing, or when study plans lack daily compounding structure. `aporia-competency-dag` computes the exact "adjacent possible" frontier of a skill DAG, ranks high-leverage unlock nodes, generates 1%-daily Kaizen micro-habits, and scores 60-second prefrontal warm-up drills.

## First-Principles Architecture

- **`aporia_engine.py` & `models.py`**:
  - `analyze_competency_aporia` & `extract_unlock_frontier` — Detects DAG cycles, computes `adjacent_possible` nodes, `transitive_missing` prerequisites, and `high_leverage_unlocks`.
  - `build_study_bundle` — Combines DAG frontier analysis with 1%-daily Kaizen micro-habit compounding schedules and Kawashima arithmetic drill generation/scoring.
- **`rust_core/` & `rust/`**: `#![forbid(unsafe_code)]` Pure Safe Rust worker (`aporia-dag-worker`) with pure-Python fallback parity.
- **`cli.py` & `mcp_server.py`**: 9 CLI subcommands (`analyze-aporia`, `kaizen-plan`, `kawashima-drill`, `score-drill`, `unlock-frontier`, `study-bundle`, `verify-license`, `benchmark`, `mcp`) and 8 MCP tools.

## Installation

```bash
pip install "git+https://github.com/skupriienko/aporia-competency-dag.git"

# Optional: build the Pure Safe Rust worker core
cargo build --release --manifest-path rust/Cargo.toml
```

## CLI Quickstart

```bash
aporia-competency-dag kawashima-drill --seed 42 --count 10
aporia-competency-dag kaizen-plan --skill "Rust Borrow Checker" --days 14
aporia-competency-dag benchmark --iterations 200
```

## Python API Quickstart

```python
from aporia_competency_dag import extract_unlock_frontier

frontier = extract_unlock_frontier(
    edges=[("ownership", "lifetimes"), ("lifetimes", "async_rust")],
    mastered=["ownership"],
)
```

## MCP Server Configuration

Add `aporia-competency-dag-mcp` (`protocolVersion: 2026-07-28`) to any stdio-compatible MCP client:

```json
{
  "mcpServers": {
    "aporia-competency-dag": {
      "command": "aporia-competency-dag-mcp",
      "args": []
    }
  }
}
```

## License

Released under the **MIT** License. See [`LICENSE`](LICENSE) for full terms.
