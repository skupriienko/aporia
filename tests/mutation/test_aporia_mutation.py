"""Deterministic mutation tests for aporia."""

from __future__ import annotations

from aporia import (
    analyze_competency_aporia_raw,
    generate_kawashima_drill_raw,
)


def test_mutation_adding_back_edge_triggers_cycle() -> None:
    acyclic = [{"prereq": "a", "skill": "b"}, {"prereq": "b", "skill": "c"}]
    cyclic = [{"prereq": "a", "skill": "b"}, {"prereq": "b", "skill": "a"}]
    assert analyze_competency_aporia_raw(acyclic, ["a"])["has_cycle"] is False
    assert analyze_competency_aporia_raw(cyclic, [])["has_cycle"] is True


def test_mutation_wrong_answers_lower_readiness() -> None:
    drill = generate_kawashima_drill_raw(seed=7, count=4)
    good = [int(p["expected"]) for p in drill["problems"]]
    bad = [x + 1 for x in good]
    assert (
        generate_kawashima_drill_raw(seed=7, count=4, answers=good)["prefrontal_readiness"]
        == "primed"
    )
    assert (
        generate_kawashima_drill_raw(seed=7, count=4, answers=bad)["prefrontal_readiness"]
        == "warming_up"
    )
