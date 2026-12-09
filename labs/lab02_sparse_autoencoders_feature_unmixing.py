#!/usr/bin/env python3
"""Zero-GPU Lab 02: Sparse Autoencoders (Overcomplete Sparse Unmixing vs Orthogonal PCA)."""
from __future__ import annotations

import math
import random


def simulate() -> dict:
    rng = random.Random(17)
    d_dim, m_true = 16, 32
    # True sparse dictionary atoms (unit vectors in R^8)
    atoms = []
    for _ in range(m_true):
        v = [rng.gauss(0.0, 1.0) for _ in range(d_dim)]
        n = math.sqrt(sum(x * x for x in v))
        atoms.append([x / n for x in v])

    # Orthogonal basis of size D=8 can capture at most 8 orthogonal directions
    # Overcomplete sparse matching pursuit (OMP-1/2) on M=24 dictionary recovers 2-sparse mixtures
    trials = 150
    sae_hits = 0
    ortho_cap_max_features = d_dim
    sae_residual_sum = 0.0

    for _ in range(trials):
        true_pair = sorted(rng.sample(range(m_true), 2))
        x = [atoms[true_pair[0]][d] + atoms[true_pair[1]][d] for d in range(d_dim)]
        # Greedy 2-step sparse coding on overcomplete dictionary
        residual = x[:]
        picked = []
        for _ in range(2):
            best_j = max(
                (j for j in range(m_true) if j not in picked),
                key=lambda j: abs(sum(atoms[j][d] * residual[d] for d in range(d_dim))),
            )
            picked.append(best_j)
            coeff = sum(atoms[best_j][d] * residual[d] for d in range(d_dim))
            residual = [residual[d] - coeff * atoms[best_j][d] for d in range(d_dim)]
        if sorted(picked) == true_pair:
            sae_hits += 1
        sae_residual_sum += sum(r * r for r in residual) / d_dim

    recovery_rate = round(sae_hits / trials, 4)
    mean_residual_mse = round(sae_residual_sum / trials, 5)
    passed = recovery_rate >= 0.70 and mean_residual_mse < 0.05

    return {
        "lab_id": "lab02_sparse_autoencoders_feature_unmixing",
        "topic": "Sparse Autoencoders and Feature Unmixing",
        "fundamental_limit": "information",
        "metrics": {
            "activation_dim_n": d_dim,
            "dictionary_width_m": m_true,
            "ortho_basis_limit": ortho_cap_max_features,
            "sparse_2_recovery_rate": recovery_rate,
            "mean_residual_mse": mean_residual_mse,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
