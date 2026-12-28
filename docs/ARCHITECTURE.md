# Architecture — `aporia`

**`aporia`** (`v1.0.2`, `MIT`, `requires-python = ">=3.10"`, `dependencies = []`) stops learners from stalling on skills with hidden prerequisites. It is a **topological competency-DAG solver** that discovers your **adjacent-possible frontier**, ranks **high-leverage unlocks**, builds **1%-daily Kaizen plans**, and scores **Kawashima prefrontal drills**—exposed via CLI (`aporia`) and Stdio MCP server (`aporia-mcp`).

## Dual-Plane System Topology

```text
+------------------------------------------------------------------------------+
|                       Client & Agent Entrypoints                             |
|   CLI: aporia (aporia.cli:main)  |  MCP: aporia-mcp (aporia.mcp_server:main) |
+--------------------------------------+---------------------------------------+
                                       |
                                       v
+------------------------------------------------------------------------------+
|                  Python Competency Plane (src/aporia/)                       |
|   Competency-DAG Solver    — topological sort + cycle detection              |
|   Adjacent-Possible Gate   — finds ready frontier skills w/ met prereqs      |
|   High-Leverage Ranker     — scores unlocks by downstream fan-out            |
|   1%-Daily Kaizen Planner  — incremental compound learning schedules         |
|   Kawashima Drill Scorer   — deterministic prefrontal warm-up evaluation     |
+--------------------+----------------------------------+----------------------+
                     |                                  |
                     v                                  v
+------------------------------------+  +--------------------------------------+
|   Zero-Dependency Stdlib Engine    |  |   Actionable Unlock Frontier         |
|   requires-python = ">=3.10"       |  |   Ranked next steps + Kaizen plan    |
|   `py.typed` exported              |  |   Zero cloud sync or LLM required    |
+--------------------+---------------+  +------------------+-------------------+
                     |                                     |
                     +------------------+------------------+
                                        v
+------------------------------------------------------------------------------+
|                 Deterministic Frontier & Drill Report (CLI / MCP)            |
|   Eliminates wasted study on blocked skills with missing prerequisites       |
+------------------------------------------------------------------------------+
```

## Core Subsystems

### 1. Topological Competency-DAG Solver
- Models competencies as a Directed Acyclic Graph (`DAG`) of prerequisite edges and detects cycles deterministically before computing study order.

### 2. Adjacent-Possible Frontier Finder
- Identifies the exact set of unmastered skills whose prerequisites are 100% satisfied—preventing wasted effort on blocked advanced topics.

### 3. High-Leverage Unlock Ranker
- Ranks frontier skills by how many downstream competencies they unlock, maximizing learning leverage per hour invested.

### 4. 1%-Daily Kaizen Planner & Kawashima Drill Scorer
- Generates incremental daily Kaizen practice plans and scores short prefrontal cognitive drills deterministically.

### 5. Zero-Dependency CLI & Stdio MCP Server
- Ships with `dependencies = []` (`requires-python = ">=3.10"`), `py.typed`, CLI (`aporia`), and Stdio MCP server (`aporia-mcp`).

## Key Source Modules & Symbols

| Module / Path | Primary Responsibility | Key Symbols / Contracts |
| :--- | :--- | :--- |
| `src/aporia/` | Competency-DAG, frontier, unlock ranker, Kaizen & Kawashima | Pure Python stdlib |
| `src/aporia/cli.py` | CLI entrypoint | `aporia.cli:main` (`aporia`) |
| `src/aporia/mcp_server.py` | Stdio MCP server entrypoint | `aporia.mcp_server:main` (`aporia-mcp`) |
| `src/aporia/py.typed` | PEP 561 typing marker | `mypy` (`python_version = "3.10"`) |
| `tests/` | Unit & property test suites | `pytest -W error`, `hypothesis>=6.168.5` |

## AIAG-VDA FMEA Failure Mode Matrix

| Failure Mode | Potential Effect | Severity | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Cycle in competency graph | Non-terminating prerequisite sort | High | Low | High | Deterministic cycle detection |
| Starting blocked skill early | Frustration & stall | Medium | High | High | Adjacent-possible frontier gating |
| Low-leverage unlock chosen | Slow overall progression | Medium | Medium | High | Downstream fan-out unlock ranking |
| Unbounded daily study plan | Burnout / skipped sessions | Low | Medium | Medium | 1%-daily Kaizen incremental pacing |
| Misuse as spaced-repetition app | Missing decay-curve review dates | Medium | Medium | Medium | Pair with `mnemosyne` or `py-fsrs` |
| Non-deterministic ranking ties | Flaky CI assertions | Low | Low | High | Deterministic tie-breaking sort |
| Warning regressions in tests | Silent deprecation break | Low | Low | High | `pytest` with `addopts = "-W error"` |
| Missing mobile/web UI | Manual CLI interaction | Low | Low | High | Pair with `Obsidian` / `Interactive_Lab` |

## Verification & Quality Gates

- **Tests:** `pytest` (`testpaths = ["tests"]`, `python_files = ["test_*.py"]`, `addopts = "-W error"`, `pythonpath = ["src"]`, `hypothesis>=6.168.5`).
- **Static Checks:** `ruff` (`line-length = 100`, `target-version = "py310"`), `mypy` (`python_version = "3.10"`, `warn_return_any = true`).
- **License Files:** `LICENSE`, `NOTICE` (`MIT`).

## Operational & Scope Boundaries

- `aporia` is a **topological competency-DAG solver and Kaizen/Kawashima planner** with zero runtime dependencies.
- It does **not** perform spaced-repetition forgetting-curve scheduling (pair with `mnemosyne` or `py-fsrs`) or PKM note editing (pair with `Obsidian` / `Logseq`).

## Appendix: Package Metadata

- **Version:** `1.0.2` (`Development Status :: 4 - Beta`, `MIT`).
- **Python Support:** `3.10`, `3.11`, `3.12`, `3.13` (`dependencies = []`).
- **CLI Entrypoint:** `aporia = "aporia.cli:main"`.
- **MCP Entrypoint:** `aporia-mcp = "aporia.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/aporia`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/aporia/issues`.
- **Build Backend:** `setuptools>=84.2.1`.
- **Typing Marker:** `aporia = ["py.typed"]`.
- **License Files:** `LICENSE`, `NOTICE`.
- **Topic Classification:** `Education`.
- **Frontier Concept:** Adjacent-possible unmastered skills with 100% met prerequisites.
- **Leverage Metric:** Downstream unlock count guides study prioritization.
- **Kaizen Cadence:** Incremental 1%-daily plans sustain long-term consistency.
- **Kawashima Drills:** Deterministic scoring for prefrontal warm-up exercises.
- **Zero Egress:** Runs completely offline with zero external APIs.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with `docs/COMPETITIVE_RESEARCH.md`.
- **Review Cadence:** Re-evaluate learning-graph tooling and `py-fsrs` integration on release.
