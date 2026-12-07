# aporia-competency-dag

Zero-dependency topological skill-prerequisite DAG solver (identifying the learner's "adjacent possible" frontier, transitive missing prerequisites, and high-leverage unlock nodes), 1%-daily Kaizen micro-habit compounding planner, and deterministic 60-second Kawashima arithmetic prefrontal warm-up drill scorer.

Built with a Pure Safe Rust worker (`aporia-dag-worker`, `#![forbid(unsafe_code)]`, zero external crates), exact pure-Python fallback parity, a 9-command CLI, and an 8-tool MCP server (`protocolVersion 2026-07-28`).

## Features

1. **Competency Aporia DAG Solver (`analyze_competency_aporia`)**: Detects cycles, computes `adjacent_possible` frontier, `transitive_missing` prerequisites, and `high_leverage_unlocks`.
2. **Kaizen Micro-Habit Planner (`plan_kaizen_microstep`)**: Models 1%-daily compounding (`1.01^days`) with 90-minute daily cap and milestone checkpoints.
3. **Kawashima Prefrontal Drill (`generate_kawashima_drill`)**: Deterministic SplitMix64 60-second arithmetic warm-up generator and accuracy/throughput scorer.

## CLI Commands (9)

- `aporia-competency-dag analyze-aporia <dag_json> [--mastered ...] [--target ...]`
- `aporia-competency-dag kaizen-plan <skill> [--days 30] [--base-minutes 5.0]`
- `aporia-competency-dag kawashima-drill [--seed 42] [--count 12]`
- `aporia-competency-dag score-drill [--seed 42] [--count 12] [--answers ...] [--elapsed 60.0]`
- `aporia-competency-dag unlock-frontier <dag_json> [--mastered ...]`
- `aporia-competency-dag study-bundle <dag_json> [--mastered ...] [--target ...] [--days 30]`
- `aporia-competency-dag verify-license`
- `aporia-competency-dag benchmark [--iterations 200]`
- `aporia-competency-dag mcp`

## MCP Server (8 Tools)

Protocol version `2026-07-28` over stdio JSON-RPC 2.0 with a 4 MiB line guard:
`aporia_analyze_dag`, `aporia_kaizen_plan`, `aporia_kawashima_drill`, `aporia_score_drill`, `aporia_unlock_frontier`, `aporia_study_bundle`, `aporia_verify_license`, `aporia_benchmark`.

## License

MIT License. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
