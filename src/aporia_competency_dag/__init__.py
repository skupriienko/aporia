"""aporia-competency-dag: Topological skill-prerequisite DAG solver, Kaizen planner, and Kawashima drill scorer."""
from __future__ import annotations

from .aporia_engine import build_study_bundle, extract_unlock_frontier
from .license_guard import verify_license_status
from .models import CompetencyAporiaReport, KaizenMicrostepPlan, KawashimaDrillReport
from .rust_core import (
    analyze_competency_aporia_raw,
    benchmark_backends,
    generate_kawashima_drill_raw,
    ping_raw,
    plan_kaizen_microstep_raw,
    using_rust_backend,
)

__all__ = [
    "CompetencyAporiaReport",
    "KaizenMicrostepPlan",
    "KawashimaDrillReport",
    "analyze_competency_aporia_raw",
    "benchmark_backends",
    "build_study_bundle",
    "extract_unlock_frontier",
    "generate_kawashima_drill_raw",
    "ping_raw",
    "plan_kaizen_microstep_raw",
    "using_rust_backend",
    "verify_license_status",
]

__version__ = "1.0.0"
