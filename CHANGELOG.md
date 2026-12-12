# Changelog

All notable changes to `aporia` are documented in this file.

## [1.0.2] - 2026-12-12

### Changed
- Standardized CI matrix, packaging floors, 5-tier smoke tests, and release hygiene.

## [1.0.1] - 2026-12-08

### Changed
- Renamed Python distribution and package from `aporia-competency-dag` (`aporia_competency_dag`) to `aporia` (`aporia`), with CLI entrypoint `aporia` and MCP entrypoint `aporia-mcp`.
- Updated `pyproject.toml`, `rust/Cargo.toml`, `src/aporia/__init__.py`, `src/aporia/mcp_server.py`, `SECURITY.md`, `NOTICE`, and all test suites to `aporia` `1.0.1`.
- Rewrote `pyproject.toml` description and `README.md` with pain-first framing, verified dict-edge Python API examples, technical architecture reference, `When NOT to Use`, and maintainer details.

### Added
- Added `examples/quickstart.py` demonstrating unlock frontier extraction, study bundle generation, Kaizen scheduling, and Kawashima drill scoring.
- Added `docs/spec.md` documenting architecture, core algorithms, and verification.

## [1.0.0] - 2026-12-07

### Added
- Initial release with topological competency-DAG solver, 1%-daily Kaizen planner, Kawashima prefrontal drill scorer, Pure Safe Rust worker (`aporia-dag-worker`), 9-subcommand CLI, and stdio MCP server.
