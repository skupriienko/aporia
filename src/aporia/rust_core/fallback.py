"""Pure-Python fallback with exact algorithmic parity to Pure Safe Rust aporia_dag_core."""

from __future__ import annotations

import math
from collections import deque
from collections.abc import Mapping, Sequence
from typing import Any

_MASK64 = 0xFFFF_FFFF_FFFF_FFFF


class _SplitMix64:
    def __init__(self, seed: int) -> None:
        self.state = seed & _MASK64

    def next_u64(self) -> int:
        self.state = (self.state + 0x9E37_79B9_7F4A_7C15) & _MASK64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58_476D_1CE4_E5B9) & _MASK64
        z = ((z ^ (z >> 27)) * 0x94D0_49BB_1331_11EB) & _MASK64
        return z ^ (z >> 31)


def _round4(v: float) -> float:
    if v >= 0.0:
        return math.floor(v * 10000.0 + 0.5) / 10000.0
    return -(math.floor((-v) * 10000.0 + 0.5) / 10000.0)


def ping() -> dict[str, Any]:
    return {"worker": "python-fallback", "version": "1.0.0", "forbid_unsafe": True}


def analyze_competency_aporia(
    edges: Sequence[Mapping[str, Any]],
    mastered: Sequence[str],
    *,
    target: str = "",
) -> dict[str, Any]:
    """Solve topological competency DAG for adjacent-possible frontier and high-leverage unlocks."""
    nodes: set[str] = set()
    prereqs: dict[str, set[str]] = {}
    dependents: dict[str, set[str]] = {}

    for e in edges:
        pre = str(e.get("prereq") or "").strip()
        sk = str(e.get("skill") or "").strip()
        if not pre or not sk:
            continue
        nodes.add(pre)
        nodes.add(sk)
        prereqs.setdefault(sk, set()).add(pre)
        dependents.setdefault(pre, set()).add(sk)

    mastered_set = {str(s).strip() for s in mastered if str(s).strip()}
    nodes.update(mastered_set)
    target_trim = target.strip()
    if target_trim:
        nodes.add(target_trim)

    in_deg = {n: len(prereqs.get(n, set())) for n in sorted(nodes)}
    queue: deque[str] = deque(n for n in sorted(nodes) if in_deg[n] == 0)
    visited_topo = 0
    while queue:
        cur = queue.popleft()
        visited_topo += 1
        for nxt in dependents.get(cur, set()):
            in_deg[nxt] -= 1
            if in_deg[nxt] == 0:
                queue.append(nxt)
    has_cycle = visited_topo < len(nodes)

    adjacent_possible: list[str] = []
    for n in sorted(nodes):
        if n in mastered_set:
            continue
        ps = prereqs.get(n, set())
        if all(p in mastered_set for p in ps):
            adjacent_possible.append(n)

    transitive_missing: set[str] = set()
    if target_trim:
        q: deque[str] = deque([target_trim])
        seen: set[str] = {target_trim}
        while q:
            cur = q.popleft()
            if cur not in mastered_set:
                transitive_missing.add(cur)
            for p in prereqs.get(cur, set()):
                if p not in seen:
                    seen.add(p)
                    q.append(p)
    else:
        for n in nodes:
            if n not in mastered_set:
                transitive_missing.add(n)

    unlocks: list[tuple[int, str]] = []
    for cand in adjacent_possible:
        uq: deque[str] = deque([cand])
        reached: set[str] = set()
        while uq:
            cur = uq.popleft()
            for nxt in dependents.get(cur, set()):
                if nxt not in mastered_set and nxt not in reached:
                    reached.add(nxt)
                    uq.append(nxt)
        unlocks.append((len(reached), cand))

    unlocks.sort(key=lambda item: (-item[0], item[1]))
    high_leverage = [{"skill": sk, "unlock_count": cnt} for cnt, sk in unlocks]

    return {
        "has_cycle": has_cycle,
        "node_count": len(nodes),
        "mastered_count": len(mastered_set),
        "adjacent_possible": adjacent_possible,
        "transitive_missing": sorted(transitive_missing),
        "high_leverage_unlocks": high_leverage,
    }


def plan_kaizen_microstep(
    skill: str,
    *,
    days: int = 30,
    base_minutes: float = 5.0,
    daily_gain: float = 0.01,
) -> dict[str, Any]:
    """Compute 1%-daily compounding micro-habit schedule."""
    n_days = max(1, min(365, int(days)))
    safe_base = max(1.0, float(base_minutes))
    safe_gain = max(0.001, min(0.1, float(daily_gain)))
    compound_multiplier = _round4((1.0 + safe_gain) ** n_days)
    final_daily_minutes = _round4(min(90.0, safe_base * compound_multiplier))
    total = sum(min(90.0, safe_base * ((1.0 + safe_gain) ** d)) for d in range(n_days))
    total_invested_minutes = _round4(total)

    checkpoints = sorted({d for d in (1, 7, 14, 30) if d <= n_days} | {n_days})
    milestones = []
    for d in checkpoints:
        mult = _round4((1.0 + safe_gain) ** d)
        mins = _round4(min(90.0, safe_base * mult))
        milestones.append({"day": d, "multiplier": mult, "minutes": mins})

    return {
        "skill": skill,
        "days": n_days,
        "daily_gain": _round4(safe_gain),
        "compound_multiplier": compound_multiplier,
        "final_daily_minutes": final_daily_minutes,
        "total_invested_minutes": total_invested_minutes,
        "milestones": milestones,
    }


def generate_kawashima_drill(
    *,
    seed: int = 42,
    count: int = 12,
    answers: Sequence[int] = (),
    elapsed_seconds: float = 60.0,
) -> dict[str, Any]:
    """Generate and score a deterministic 60-second arithmetic warm-up sequence."""
    n = max(1, min(50, int(count)))
    rng = _SplitMix64(max(0, int(seed)))
    problems: list[dict[str, Any]] = []
    expected_vals: list[int] = []

    for idx in range(n):
        op_idx = rng.next_u64() % 3
        if op_idx == 0:
            x = 2 + (rng.next_u64() % 28)
            y = 2 + (rng.next_u64() % 28)
            op = "+"
            ans = x + y
        elif op_idx == 1:
            x = 10 + (rng.next_u64() % 30)
            y = 2 + (rng.next_u64() % (x - 1))
            op = "-"
            ans = x - y
        else:
            x = 2 + (rng.next_u64() % 11)
            y = 2 + (rng.next_u64() % 11)
            op = "*"
            ans = x * y
        expected_vals.append(ans)
        problems.append({"index": idx, "prompt": f"{x} {op} {y}", "expected": ans})

    answered_count = min(len(answers), n)
    correct_count = sum(1 for i in range(answered_count) if int(answers[i]) == expected_vals[i])
    accuracy = 0.0 if answered_count == 0 else _round4(correct_count / float(n))
    safe_elapsed = max(1.0, float(elapsed_seconds))
    throughput_per_min = _round4((answered_count / safe_elapsed) * 60.0)
    readiness = "primed" if (answered_count > 0 and accuracy >= 0.85) else "warming_up"

    return {
        "seed": max(0, int(seed)),
        "count": n,
        "problems": problems,
        "answered_count": answered_count,
        "correct_count": correct_count,
        "accuracy": accuracy,
        "throughput_per_min": throughput_per_min,
        "prefrontal_readiness": readiness,
    }
