"""Rust-first dispatch layer with exact pure-Python fallback parity."""

from __future__ import annotations

import time
from collections.abc import Mapping, Sequence
from typing import Any

from . import fallback
from .worker import call_worker, find_worker_binary


def using_rust_backend() -> bool:
    return find_worker_binary() is not None


def _dispatch(op: str, payload: dict[str, Any], backend: str) -> dict[str, Any] | None:
    if backend == "python":
        return None
    if backend in ("auto", "rust"):
        res = call_worker(op, payload)
        if res is not None:
            return res
        if backend == "rust":
            raise RuntimeError("Rust worker binary 'aporia-dag-worker' is unavailable")
        return None
    raise ValueError(f"Unknown backend {backend!r}")


def ping_raw(*, backend: str = "auto") -> dict[str, Any]:
    res = _dispatch("ping", {}, backend)
    return res if res is not None else fallback.ping()


def analyze_competency_aporia_raw(
    edges: Sequence[Mapping[str, Any]],
    mastered: Sequence[str],
    *,
    target: str = "",
    backend: str = "auto",
) -> dict[str, Any]:
    norm_e = [dict(e) for e in edges]
    norm_m = [str(m) for m in mastered]
    res = _dispatch(
        "analyze_competency_aporia",
        {"edges": norm_e, "mastered": norm_m, "target": target},
        backend,
    )
    return (
        res
        if res is not None
        else fallback.analyze_competency_aporia(norm_e, norm_m, target=target)
    )


def plan_kaizen_microstep_raw(
    skill: str,
    *,
    days: int = 30,
    base_minutes: float = 5.0,
    daily_gain: float = 0.01,
    backend: str = "auto",
) -> dict[str, Any]:
    res = _dispatch(
        "plan_kaizen_microstep",
        {"skill": skill, "days": days, "base_minutes": base_minutes, "daily_gain": daily_gain},
        backend,
    )
    return (
        res
        if res is not None
        else fallback.plan_kaizen_microstep(
            skill, days=days, base_minutes=base_minutes, daily_gain=daily_gain
        )
    )


def generate_kawashima_drill_raw(
    *,
    seed: int = 42,
    count: int = 12,
    answers: Sequence[int] = (),
    elapsed_seconds: float = 60.0,
    backend: str = "auto",
) -> dict[str, Any]:
    norm_a = [int(a) for a in answers]
    res = _dispatch(
        "generate_kawashima_drill",
        {"seed": seed, "count": count, "answers": norm_a, "elapsed_seconds": elapsed_seconds},
        backend,
    )
    return (
        res
        if res is not None
        else fallback.generate_kawashima_drill(
            seed=seed,
            count=count,
            answers=norm_a,
            elapsed_seconds=elapsed_seconds,
        )
    )


def benchmark_backends(iterations: int = 200) -> dict[str, Any]:
    iters = max(1, min(int(iterations), 5000))
    edges = [{"prereq": "algebra", "skill": "calculus"}, {"prereq": "calculus", "skill": "ml"}]
    mastered = ["algebra"]

    t0 = time.perf_counter()
    for _ in range(iters):
        fallback.analyze_competency_aporia(edges, mastered, target="ml")
        fallback.plan_kaizen_microstep("calculus", days=30)
        fallback.generate_kawashima_drill(seed=42, count=8)
    py_us = ((time.perf_counter() - t0) / iters) * 1_000_000.0

    rust_avail = using_rust_backend()
    rust_us: float | None = None
    if rust_avail:
        r_iters = min(iters, 100)
        t1 = time.perf_counter()
        for _ in range(r_iters):
            analyze_competency_aporia_raw(edges, mastered, target="ml", backend="rust")
            plan_kaizen_microstep_raw("calculus", days=30, backend="rust")
            generate_kawashima_drill_raw(seed=42, count=8, backend="rust")
        rust_us = ((time.perf_counter() - t1) / r_iters) * 1_000_000.0

    speedup = round(py_us / rust_us, 2) if (rust_us is not None and rust_us > 0) else None
    return {
        "ok": True,
        "iterations": iters,
        "rust_available": rust_avail,
        "rust_forbid_unsafe": True,
        "backend_active": "rust" if rust_avail else "python",
        "python_us_per_call": round(py_us, 2),
        "rust_us_per_call": round(rust_us, 2) if rust_us is not None else None,
        "speedup": speedup,
    }
