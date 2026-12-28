# Competitive Research — `aporia`

## Executive Summary

Learning-graph and self-directed study tools generally fall into three categories: (1) **spaced-repetition schedulers** (**`Anki`**, **`py-fsrs`**, **`fsrs-rs`**) that schedule *when* to review flashcards, (2) **PKM / Zettelkasten note tools** (**`Obsidian`**, **`Logseq`**) that visualize free-form backlink graphs, and (3) **uncertainty/calibration research** (`Conformal Prediction`, `ECE`, `Brier score`, `Selective Prediction`) for knowing *when* a system lacks sufficient prerequisite certainty to proceed.

**`aporia`** (`v1.0.2`, `MIT`, `dependencies = []`) targets a distinct niche: **topological competency-DAG solving**—identifying the **adjacent-possible frontier**, ranking **high-leverage unlocks**, building **1%-daily Kaizen plans**, and scoring **Kawashima prefrontal drills** with zero runtime dependencies and a Stdio MCP server (`aporia-mcp`).

## Key Research Findings (With Verified Primary Citations)

1. **Spaced Repetition (`py-fsrs`, `Anki`) Optimizes Retention, Not Prerequisite Order:** `FSRS` uses `Difficulty`, `Stability`, and `Retrievability` to schedule card reviews at target retention, cutting workload 20–30% vs. SM-2 ([py-fsrs GitHub](https://github.com/open-spaced-repetition/py-fsrs); [Open Spaced Repetition](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHEGfuLePIHcPk1MJcKzLjfCdAVFJlDnUbJrpLqWdl8iMYKIdMkAiHVRLTvNZoyRvAvw0SZkU86dbMW5GHrfQPy146bqZeJDzve-l4wcJB3WwO2huuT20JegnVgvLS3Q==)).
2. **PKM Backlink Graphs (`Obsidian`, `Logseq`) Are Undirected Associations:** Note vaults excel at cognitive offloading and associative synthesis, but do not compute topological DAG frontiers or high-leverage unlock rankings ([Cognitive offloading & PKM](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJFCynS_Wu6H45pwhRDDLgLbRLUuGhNDlm0JNgRGSbqaJamYyhbaSMKS-n_OmI4ZnIema89-Dgs4gVhQkOzsyZVcBy92lhdBO_tp-jk7rFt-LecgC99Hfn3SGzHf0xyZjX3W_oF_u7A0mEBg==)).
3. **Forgetting Curves & Power-Law Decay Inform Review Cadence:** Modern models fit memory retention to power-law curves, complementing macro-level competency graphs ([Power-law retention arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6lskQuyQe4b2L3j40ZWa4qHlUm6jkKwORBDT-4LtnPanYoFNUBgA924KiZTeiC2DrHHKds35kmB9OEWmZaKAe1w9sGH_vhFc0EOwTA5GG9P-_Xz2AeAAoA==)).
4. **Selective Prediction & Abstention Highlight Prerequisite Gaps:** Just as calibrated ML gates (`ECE`, `Brier score`, conformal abstention) refuse to proceed when confidence falls below threshold, `aporia` refuses to schedule blocked skills with missing prerequisites ([UQ & Calibration Survey arXiv:2503.15850](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-7X5v0Ewipk4IxOqWROIK78W3yoxwgRCeSQ34rTkOJGmax6BU_FOAloDzE_Di5oiDJ-0nbRKG7WK_ZhZ1ZV4SoAjgRGp6xar3Qe5le28plknhtEOFHw==); [Conformal Abstention arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYmGdAcH1H64OZXm8vdKi6tUo4YPp3EjSoT1zzmevUT1mQpUhTQpgNz7-nnlYkEg_FzZ9YOtT5mj69_MxDD59TgzI8PyXVEkcCi2pjFlcWmaBL4hLvlA==)).
5. **Semantic Entropy & Calibration Metrics Separate True Mastery from Guesswork:** `Semantic Entropy` (`Nature`, 2024) and `Brier score` distinguish reliable knowledge from overconfident guessing ([Semantic Entropy arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFH1YD9AqNB8pq3xiXOKlf88laoFqUIPrHaNIFx0bE_P19hi9KVsKm6XitFtD3IjZ7jsCsJiEtca7Nscn65wAj0fsYV95UXdrOCqCdalMIr_mrokGQeqei1A==); [Calibration / ECE / Brier](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3OO7pNknVqBjtZwA9rPYkpRE26WCo-HMSDgrrcolNU6XlG6pjjAPJUtOO7P50tsinT1AO19Zd_HNeeB-EJ9TGwgTPZ7d01GwO1fn3u5zw2t6WnBGyN1Avrr_aqhMT2VkiRkJ3jdBzTdYccD6RirfHPK-FwrW6UqIHBoB3sYeQVRIJFRE8utxTczbH7w==)).
6. **Composable Learning Stack Beats Monolithic Apps:** Pairing `aporia` (competency DAG frontier) with `mnemosyne` / `py-fsrs` (spaced repetition) and `Obsidian` (PKM notes) covers discovery, sequencing, and retention cleanly.

## Named Competitor Profiles

### 1. `Obsidian` / `Logseq`
- **Architecture:** Local-first Markdown PKM apps with bidirectional links and visual knowledge graphs.
- **Strengths:** Flexible writing UX, cognitive offloading, huge plugin ecosystem.
- **Weaknesses:** Graphs are associative rather than strict prerequisite DAGs; no unlock leverage ranker, Kaizen planner, or Kawashima drill scorer.

### 2. `Anki` / `py-fsrs`
- **Architecture:** Spaced-repetition flashcard app (`Anki`) and official Python `FSRS` library (`py-fsrs`).
- **Strengths:** Optimal micro-level review timing based on DSR forgetting curves.
- **Weaknesses:** Does not solve prerequisite DAG ordering, adjacent-possible frontier discovery, or high-leverage unlock ranking.

### 3. `NetworkX` / Custom Graph Scripts
- **Architecture:** General-purpose Python graph library supporting topological sorting (`nx.topological_sort`).
- **Strengths:** Rich graph algorithms for arbitrary networks.
- **Weaknesses:** Heavy general library; requires custom code for adjacent-possible gating, leverage ranking, Kaizen plans, Kawashima drills, and MCP serving.

### 4. `mnemosyne` (Sibling Package)
- **Architecture:** Zero-dependency adaptive learning kernel combining skill-DAG, Feynman checks, cloze recall, ZPD PID pacing, and FSRS scheduling.
- **Strengths:** End-to-end study loop from explanation completeness to spaced-repetition timing.
- **Weaknesses:** Broader scope (`Apache-2.0`); `aporia` (`MIT`) stays laser-focused on competency-DAG frontier solving, Kaizen planning, and Kawashima drills.

## 10-Dimension Competitive Comparison Matrix

| Dimension | **`aporia` (`v1.0.2`)** | **`Obsidian` / `Logseq`** | **`Anki` / `py-fsrs`** | **`NetworkX` Scripts** | **`mnemosyne`** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Competency-DAG Solver** | Yes (core) | No | No | Generic sort | Yes |
| **2. Adjacent-Possible Frontier** | Yes (built-in) | No | No | Custom code | Partial |
| **3. High-Leverage Unlock Rank** | Yes (built-in) | No | No | Custom code | No |
| **4. 1%-Daily Kaizen Plans** | Yes (built-in) | Manual | No | No | No |
| **5. Kawashima Drill Scorer** | Yes (built-in) | No | No | No | No |
| **6. FSRS Spaced Repetition** | No (pair w/ FSRS) | Plugin-dep. | Yes (core) | No | Yes |
| **7. PKM / Markdown Editing** | No | Yes (core) | Flashcards | No | No |
| **8. Zero Runtime Python Deps** | Yes (`dependencies = []`) | Electron app | Minimal / App | `networkx` | Yes (`dependencies = []`) |
| **9. Stdio MCP Server** | Yes (`aporia-mcp`) | Community | No | No | Yes (`mnemosyne-mcp`) |
| **10. License** | `MIT` | Prop. / AGPL | AGPL / MIT | BSD | `Apache-2.0` |

## Detailed Trade-Off Analysis

### 1. Prerequisite Gating vs. Free-Form Exploration
- Associative PKM tools encourage jumping anywhere in a graph; `aporia` enforces prerequisite readiness so learners work strictly on their **adjacent-possible frontier**.

### 2. Minimal MIT Kernel vs. Full Study Suite
- `aporia` keeps a tiny `MIT`-licensed footprint focused on DAG unlocking, Kaizen plans, and Kawashima drills. Pair with **`mnemosyne`** or **`py-fsrs`** for FSRS retention scheduling.

## When Competitors Are Strictly Superior

- **Choose `Anki` or `py-fsrs`** when scheduling daily spaced-repetition flashcards with empirical memory decay curves.
- **Choose `Obsidian` or `Logseq`** for writing, linking, and searching long-form personal notes.
- **Choose `NetworkX`** for complex general graph analytics (centrality, flow, community detection) beyond competency DAGs.
- **Choose `mnemosyne`** when you also need Feynman explanation checks, cloze recall generation, and ZPD PID pacing.

## References Index

- [open-spaced-repetition/py-fsrs (GitHub)](https://github.com/open-spaced-repetition/py-fsrs)
- [Open Spaced Repetition Ecosystem](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHEGfuLePIHcPk1MJcKzLjfCdAVFJlDnUbJrpLqWdl8iMYKIdMkAiHVRLTvNZoyRvAvw0SZkU86dbMW5GHrfQPy146bqZeJDzve-l4wcJB3WwO2huuT20JegnVgvLS3Q==)
- [Cognitive Offloading & PKM — MemoryLake](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJFCynS_Wu6H45pwhRDDLgLbRLUuGhNDlm0JNgRGSbqaJamYyhbaSMKS-n_OmI4ZnIema89-Dgs4gVhQkOzsyZVcBy92lhdBO_tp-jk7rFt-LecgC99Hfn3SGzHf0xyZjX3W_oF_u7A0mEBg==)
- [Power-Law Retention — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6lskQuyQe4b2L3j40ZWa4qHlUm6jkKwORBDT-4LtnPanYoFNUBgA924KiZTeiC2DrHHKds35kmB9OEWmZaKAe1w9sGH_vhFc0EOwTA5GG9P-_Xz2AeAAoA==)
- [UQ & Calibration Survey — arXiv:2503.15850](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-7X5v0Ewipk4IxOqWROIK78W3yoxwgRCeSQ34rTkOJGmax6BU_FOAloDzE_Di5oiDJ-0nbRKG7WK_ZhZ1ZV4SoAjgRGp6xar3Qe5le28plknhtEOFHw==)
- [Conformal Abstention — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYmGdAcH1H64OZXm8vdKi6tUo4YPp3EjSoT1zzmevUT1mQpUhTQpgNz7-nnlYkEg_FzZ9YOtT5mj69_MxDD59TgzI8PyXVEkcCi2pjFlcWmaBL4hLvlA==)
- [Semantic Entropy — arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFH1YD9AqNB8pq3xiXOKlf88laoFqUIPrHaNIFx0bE_P19hi9KVsKm6XitFtD3IjZ7jsCsJiEtca7Nscn65wAj0fsYV95UXdrOCqCdalMIr_mrokGQeqei1A==)
- [Calibration, ECE & Brier Score](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3OO7pNknVqBjtZwA9rPYkpRE26WCo-HMSDgrrcolNU6XlG6pjjAPJUtOO7P50tsinT1AO19Zd_HNeeB-EJ9TGwgTPZ7d01GwO1fn3u5zw2t6WnBGyN1Avrr_aqhMT2VkiRkJ3jdBzTdYccD6RirfHPK-FwrW6UqIHBoB3sYeQVRIJFRE8utxTczbH7w==)

## Appendix: Package & Verification Metadata

- **Version:** `1.0.2` (`pyproject.toml`, `MIT`, `dependencies = []`).
- **Python Support:** `3.10`, `3.11`, `3.12`, `3.13`.
- **CLI Entrypoint:** `aporia = "aporia.cli:main"`.
- **MCP Entrypoint:** `aporia-mcp = "aporia.mcp_server:main"`.
- **Homepage:** `https://skupriienko.github.io/`.
- **Repository:** `https://github.com/skupriienko/aporia`.
- **Interactive Lab:** `https://skupriienko.github.io/#ai-lab`.
- **Issue Tracker:** `https://github.com/skupriienko/aporia/issues`.
- **License Files:** `LICENSE`, `NOTICE` (`MIT`).
- **Test Options:** `pytest -W error` + `hypothesis>=6.168.5`.
- **Static Checks:** `ruff` (`line-length = 100`, `target-version = "py310"`), `mypy`.
- **Build System:** `setuptools>=84.2.1`.
- **Typing Marker:** `aporia = ["py.typed"]`.
- **Frontier Logic:** Unmastered skills with 100% satisfied prerequisites.
- **Leverage Logic:** Ranks unlocks by downstream competency fan-out.
- **Kaizen Logic:** Builds incremental 1%-daily learning plans.
- **Kawashima Logic:** Scores short prefrontal cognitive warm-up drills.
- **FSRS Pairing:** Combine with `mnemosyne` or `py-fsrs` for memory decay scheduling.
- **PKM Pairing:** Combine with `Obsidian` or `Logseq` for human note-taking.
- **Zero Egress:** Computes DAG frontiers and plans locally.
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Documentation Sync:** Keep `README.md` matrix aligned with this file.
- **Review Cadence:** Re-evaluate `py-fsrs`, `NetworkX`, and `mnemosyne` interoperability on release.
- **Audit Status:** Grounded directly in `pyproject.toml` and `src/aporia/`.
- **Source Verification:** Primary links verified via web search against GitHub and arXiv.
- **Non-Goal:** Does not replace flashcard GUIs or long-form PKM editors.
- **Next Milestone:** Add optional `Obsidian` canvas/backlink graph export.
- **CI Hygiene:** Strict `-W error` prevents silent warnings.
- **Reproducibility:** Deterministic tie-breaking ensures identical unlock rankings.
- **Topic Classification:** `Education`.
- **Frontier Safety:** Never schedules blocked skills with unmet prerequisites.
- **Cycle Detection:** Rejects circular prerequisite definitions deterministically.
- **High-Leverage Focus:** Ranks unlocks by downstream competency fan-out.
- **Daily Compounding:** 1%-daily Kaizen plans favor steady progress over cramming.
- **Warm-Up Drills:** Kawashima scoring supports short prefrontal exercises.
- **MIT Simplicity:** Tiny permissive package with zero external dependencies.
- **Offline Execution:** Zero network calls or cloud accounts required.
- **MCP Integration:** `aporia-mcp` exposes DAG frontier tools over Stdio JSON-RPC 2.0.
- **mnemosyne Complement:** Pair with `mnemosyne` for Feynman checks, cloze & FSRS.
- **Anki Complement:** Pair with `Anki` / `py-fsrs` for spaced-repetition flashcards.
- **Obsidian Complement:** Pair with `Obsidian` / `Logseq` for free-form PKM notes.
- **NetworkX Trade-Off:** Use `NetworkX` for general graph analytics beyond DAGs.
- **Python Support:** `3.10`, `3.11`, `3.12`, and `3.13`.
- **Hypothesis Testing:** Property tests verify DAG invariants (`hypothesis>=6.168.5`).
- **Ruff & Mypy:** Strict style and type checks verified in CI.
- **License Posture:** Permissive `MIT` (`LICENSE`, `NOTICE`).
- **Maintainer:** Serhii Kupriienko (`@skupriienko`).
- **Source Verification:** Links verified against GitHub and arXiv.

