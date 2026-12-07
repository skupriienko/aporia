"""Unit tests for aporia-competency-dag."""
from __future__ import annotations

from aporia_competency_dag import (
    analyze_competency_aporia_raw,
    build_study_bundle,
    extract_unlock_frontier,
    generate_kawashima_drill_raw,
    ping_raw,
    plan_kaizen_microstep_raw,
    using_rust_backend,
    verify_license_status,
)


def test_rust_parity_across_all_engines() -> None:
    assert using_rust_backend()
    assert ping_raw(backend="rust")["forbid_unsafe"] is True

    edges = [
        {"prereq": "algebra", "skill": "calculus"},
        {"prereq": "calculus", "skill": "ml"},
        {"prereq": "algebra", "skill": "stats"},
    ]
    mastered = ["algebra"]
    r_apo = analyze_competency_aporia_raw(edges, mastered, target="ml", backend="rust")
    p_apo = analyze_competency_aporia_raw(edges, mastered, target="ml", backend="python")
    assert r_apo == p_apo
    assert r_apo["has_cycle"] is False
    assert r_apo["adjacent_possible"] == ["calculus", "stats"]
    assert r_apo["transitive_missing"] == ["calculus", "ml"]

    r_kz = plan_kaizen_microstep_raw("calculus", days=30, base_minutes=5.0, backend="rust")
    p_kz = plan_kaizen_microstep_raw("calculus", days=30, base_minutes=5.0, backend="python")
    assert r_kz == p_kz

    r_kw = generate_kawashima_drill_raw(seed=42, count=6, backend="rust")
    p_kw = generate_kawashima_drill_raw(seed=42, count=6, backend="python")
    assert r_kw == p_kw
    answers = [int(p["expected"]) for p in r_kw["problems"]]
    r_sc = generate_kawashima_drill_raw(seed=42, count=6, answers=answers, elapsed_seconds=45.0, backend="rust")
    p_sc = generate_kawashima_drill_raw(seed=42, count=6, answers=answers, elapsed_seconds=45.0, backend="python")
    assert r_sc == p_sc
    assert r_sc["prefrontal_readiness"] == "primed"


def test_frontier_bundle_and_license() -> None:
    edges = [{"prereq": "a", "skill": "b"}, {"prereq": "b", "skill": "c"}]
    fr = extract_unlock_frontier(edges, ["a"])
    assert fr["top_leverage_skill"] == "b"

    bundle = build_study_bundle(edges=edges, mastered=["a"], target="c")
    assert bundle["ok"] is True
    assert bundle["recommended_next_skill"] == "b"

    lic = verify_license_status()
    assert lic["valid"] is True
    assert lic["license"] == "MIT"
