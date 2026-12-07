"""Typed data models for aporia-competency-dag."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class CompetencyAporiaReport:
    """Topological competency DAG analysis report."""

    has_cycle: bool
    node_count: int
    mastered_count: int
    adjacent_possible: list[str] = field(default_factory=list)
    transitive_missing: list[str] = field(default_factory=list)
    high_leverage_unlocks: list[dict[str, int | str]] = field(default_factory=list)


@dataclass(frozen=True)
class KaizenMicrostepPlan:
    """1%-daily compounding micro-habit schedule."""

    skill: str
    days: int
    daily_gain: float
    compound_multiplier: float
    final_daily_minutes: float
    total_invested_minutes: float
    milestones: list[dict[str, float | int]] = field(default_factory=list)


@dataclass(frozen=True)
class KawashimaDrillReport:
    """Deterministic 60-second prefrontal warm-up drill and score."""

    seed: int
    count: int
    problems: list[dict[str, int | str]]
    answered_count: int
    correct_count: int
    accuracy: float
    throughput_per_min: float
    prefrontal_readiness: str
