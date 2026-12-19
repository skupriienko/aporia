"""Composite competency DAG, Kaizen micro-habit, and Kawashima warm-up study planner."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from .rust_core import (
    analyze_competency_aporia_raw,
    generate_kawashima_drill_raw,
    plan_kaizen_microstep_raw,
)


def extract_unlock_frontier(
    edges: Sequence[Mapping[str, Any]],
    mastered: Sequence[str],
    *,
    backend: str = "auto",
) -> dict[str, Any]:
    """Return the learner's adjacent-possible frontier and top leverage unlock."""
    aporia = analyze_competency_aporia_raw(edges, mastered, backend=backend)
    unlocks = aporia["high_leverage_unlocks"]
    top_skill = unlocks[0]["skill"] if unlocks else None
    return {
        "has_cycle": aporia["has_cycle"],
        "adjacent_possible": aporia["adjacent_possible"],
        "top_leverage_skill": top_skill,
        "high_leverage_unlocks": unlocks,
    }


def build_study_bundle(
    *,
    edges: Sequence[Mapping[str, Any]],
    mastered: Sequence[str],
    target: str = "",
    days: int = 30,
    drill_seed: int = 42,
    backend: str = "auto",
) -> dict[str, Any]:
    """Combine DAG aporia analysis, Kaizen schedule for top unlock, and Kawashima warm-up."""
    aporia = analyze_competency_aporia_raw(edges, mastered, target=target, backend=backend)
    unlocks = aporia["high_leverage_unlocks"]
    next_skill = str(unlocks[0]["skill"]) if unlocks else (target or "review")
    kaizen = plan_kaizen_microstep_raw(next_skill, days=days, backend=backend)
    drill = generate_kawashima_drill_raw(seed=drill_seed, count=8, backend=backend)
    return {
        "ok": not bool(aporia["has_cycle"]),
        "recommended_next_skill": next_skill,
        "aporia": aporia,
        "kaizen_plan": kaizen,
        "warmup_drill": drill,
    }
