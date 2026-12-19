"""Quickstart example for aporia: unlock frontier, study bundle, Kaizen plan, and Kawashima drill."""

from __future__ import annotations

from aporia import (
    build_study_bundle,
    extract_unlock_frontier,
    generate_kawashima_drill_raw,
    plan_kaizen_microstep_raw,
)


def main() -> None:
    edges = [
        {"prereq": "ownership", "skill": "lifetimes"},
        {"prereq": "lifetimes", "skill": "async_rust"},
        {"prereq": "ownership", "skill": "iterators"},
    ]
    mastered = ["ownership"]

    frontier = extract_unlock_frontier(edges=edges, mastered=mastered)
    assert frontier["has_cycle"] is False
    assert frontier["adjacent_possible"] == ["iterators", "lifetimes"]
    assert frontier["top_leverage_skill"] == "lifetimes"

    bundle = build_study_bundle(edges=edges, mastered=mastered, target="async_rust", days=14)
    assert bundle["ok"] is True
    assert bundle["recommended_next_skill"] == "lifetimes"
    assert bundle["aporia"]["transitive_missing"] == ["async_rust", "lifetimes"]

    kaizen = plan_kaizen_microstep_raw("lifetimes", days=14, base_minutes=5.0)
    assert kaizen["days"] == 14
    assert kaizen["compound_multiplier"] > 1.14

    drill = generate_kawashima_drill_raw(seed=42, count=6)
    answers = [int(p["expected"]) for p in drill["problems"]]
    scored = generate_kawashima_drill_raw(seed=42, count=6, answers=answers, elapsed_seconds=45.0)
    assert scored["correct_count"] == 6
    assert scored["prefrontal_readiness"] == "primed"

    print(
        "aporia quickstart passed:",
        {
            "top_leverage_skill": frontier["top_leverage_skill"],
            "adjacent_possible": frontier["adjacent_possible"],
            "kaizen_multiplier": kaizen["compound_multiplier"],
            "drill_readiness": scored["prefrontal_readiness"],
        },
    )


if __name__ == "__main__":
    main()
