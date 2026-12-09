#!/usr/bin/env python3
"""Zero-GPU Lab 01: Superposition & Polysemanticity (Sparse vs Dense Interference)."""
from __future__ import annotations

import math
import random


def simulate() -> dict:
    rng = random.Random(42)
    d_dim, m_features = 16, 40
    weights = []
    for _ in range(m_features):
        vec = [rng.gauss(0.0, 1.0) for _ in range(d_dim)]
        norm = math.sqrt(sum(x * x for x in vec))
        weights.append([x / norm for x in vec])

    def recon_mse(k_active: int, trials: int = 200) -> float:
        tot = 0.0
        for _ in range(trials):
            idx = set(rng.sample(range(m_features), k_active))
            hidden = [sum(weights[i][d] for i in idx) for d in range(d_dim)]
            err = 0.0
            for j in range(m_features):
                true_x = 1.0 if j in idx else 0.0
                dot = sum(weights[j][d] * hidden[d] for d in range(d_dim))
                pred = max(0.0, dot - 0.35) / 0.65 if dot > 0.35 else 0.0
                err += (pred - true_x) ** 2
            tot += err / m_features
        return tot / trials

    mse_sparse_1 = round(recon_mse(1), 5)
    mse_moderate_4 = round(recon_mse(4), 5)
    mse_dense_12 = round(recon_mse(12), 5)
    passed = mse_sparse_1 < 0.01 and mse_dense_12 > mse_moderate_4 > mse_sparse_1

    return {
        "lab_id": "lab01_superposition_and_polysemanticity",
        "topic": "Superposition and Polysemanticity",
        "fundamental_limit": "information",
        "metrics": {
            "dimensions_n": d_dim,
            "features_m": m_features,
            "mse_1_active": mse_sparse_1,
            "mse_4_active": mse_moderate_4,
            "mse_12_active": mse_dense_12,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
