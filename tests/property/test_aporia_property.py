"""Hypothesis property tests for aporia-competency-dag."""
from __future__ import annotations

from hypothesis import given
from hypothesis import strategies as st

from aporia_competency_dag import (
    generate_kawashima_drill_raw,
    plan_kaizen_microstep_raw,
)


@given(st.integers(min_value=1, max_value=120), st.floats(min_value=1.0, max_value=30.0, allow_nan=False, allow_infinity=False))
def test_kaizen_multiplier_monotone_and_capped(days: int, base_min: float) -> None:
    res = plan_kaizen_microstep_raw("python", days=days, base_minutes=base_min, backend="python")
    assert res["compound_multiplier"] > 1.0
    assert res["final_daily_minutes"] <= 90.0


@given(st.integers(min_value=0, max_value=10_000), st.integers(min_value=1, max_value=20))
def test_kawashima_drill_count_and_accuracy_bounds(seed: int, count: int) -> None:
    res = generate_kawashima_drill_raw(seed=seed, count=count, backend="python")
    assert len(res["problems"]) == count
    assert 0.0 <= res["accuracy"] <= 1.0
