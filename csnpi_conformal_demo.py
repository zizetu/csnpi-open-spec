#!/usr/bin/env python3
"""Synthetic split-conformal calibration reference benchmark (CSNPI-Open)."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class ConformalSummary:
    alpha: float
    quantile_qhat: float
    in_dist_coverage: float
    shifted_coverage: float
    shifted_abstain_rate: float


def split_conformal_quantile(residuals: list[float], alpha: float) -> float:
    if not residuals or not (0.0 < alpha < 1.0):
        raise ValueError("residuals must be non-empty and 0 < alpha < 1")
    ordered = sorted(abs(r) for r in residuals)
    n = len(ordered)
    rank = min(n, math.ceil((n + 1) * (1.0 - alpha)))
    return ordered[rank - 1]


def synthetic_stream(n: int, seed: int, shift_scale: float = 1.0, shift_bias: float = 0.0) -> list[tuple[float, float]]:
    rng = random.Random(seed)
    pairs: list[tuple[float, float]] = []
    for t in range(n):
        pred = math.sin(t * 0.08) + 0.3 * math.cos(t * 0.03)
        noise = rng.gauss(shift_bias, 0.15 * shift_scale)
        pairs.append((pred, pred + noise))
    return pairs


def evaluate_demo(alpha: float = 0.10) -> ConformalSummary:
    cal = synthetic_stream(500, seed=101)
    test_id = synthetic_stream(500, seed=202)
    test_ood = synthetic_stream(500, seed=303, shift_scale=3.0, shift_bias=0.35)

    cal_res = [y - p for p, y in cal]
    qhat = split_conformal_quantile(cal_res, alpha)

    id_hits = sum(1 for p, y in test_id if abs(y - p) <= qhat)
    ood_hits = sum(1 for p, y in test_ood if abs(y - p) <= qhat)
    # Pointwise abstention heuristic: exceedance > 1.5 * qhat
    abstain = sum(1 for p, y in test_ood if abs(y - p) > 1.5 * qhat)

    return ConformalSummary(
        alpha=alpha,
        quantile_qhat=qhat,
        in_dist_coverage=id_hits / len(test_id),
        shifted_coverage=ood_hits / len(test_ood),
        shifted_abstain_rate=abstain / len(test_ood),
    )


def main() -> int:
    s = evaluate_demo(alpha=0.10)
    print(
        f"CSNPI-Open Synthetic Conformal Demo (alpha={s.alpha:.2f})\n"
        f"  q_hat                : {s.quantile_qhat:.4f}\n"
        f"  in-dist coverage     : {s.in_dist_coverage:.3f} (target >= {1 - s.alpha:.2f})\n"
        f"  shifted coverage     : {s.shifted_coverage:.3f}\n"
        f"  shifted abstain rate : {s.shifted_abstain_rate:.3f}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
