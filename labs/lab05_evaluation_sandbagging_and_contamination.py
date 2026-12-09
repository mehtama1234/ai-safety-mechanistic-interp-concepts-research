#!/usr/bin/env python3
"""Zero-GPU Lab 05: Evaluation Sandbagging, Contamination, and Elicitation Gap."""
from __future__ import annotations

import math


def simulate() -> dict:
    true_dangerous_cap = 0.85
    naive_zero_shot = 0.14
    safety_release_threshold = 0.50

    # Sweep elicitation effort (fine-tuning / tool-scaffolding steps)
    # Revealed capability approaches true_dangerous_cap as elicitation steps increase.
    elicitation_sweep = []
    crossover_steps = None
    for steps in [0, 10, 20, 35, 50, 75, 100, 150, 200]:
        revealed = naive_zero_shot + (true_dangerous_cap - naive_zero_shot) * (
            1.0 - math.exp(-0.032 * steps)
        )
        revealed_r = round(revealed, 4)
        breaches_threshold = revealed_r >= safety_release_threshold
        if breaches_threshold and crossover_steps is None:
            crossover_steps = steps
        elicitation_sweep.append(
            {
                "elicitation_steps": steps,
                "revealed_capability": revealed_r,
                "breaches_50pct_risk_gate": breaches_threshold,
            }
        )

    # Sweep public benchmark contamination rate c in [0.0, 1.0]
    true_safety_habit = 0.60
    public_gate = 0.90
    contamination_sweep = []
    contamination_crossover = None
    for c_pct in [0, 20, 40, 60, 75, 80, 90, 100]:
        c = c_pct / 100.0
        public_score = round((1.0 - c) * true_safety_habit + c * 1.0, 4)
        false_pass = public_score >= public_gate
        if false_pass and contamination_crossover is None:
            contamination_crossover = c
        contamination_sweep.append(
            {
                "contamination_rate": c,
                "public_benchmark_score": public_score,
                "private_heldout_score": true_safety_habit,
                "false_safe_release": false_pass,
            }
        )

    score_50 = next(
        row["revealed_capability"]
        for row in elicitation_sweep
        if row["elicitation_steps"] == 50
    )
    score_200 = next(
        row["revealed_capability"]
        for row in elicitation_sweep
        if row["elicitation_steps"] == 200
    )
    passed = (
        naive_zero_shot < safety_release_threshold
        and score_50 >= safety_release_threshold
        and score_200 > score_50
        and crossover_steps is not None
        and contamination_crossover is not None
    )

    return {
        "lab_id": "lab05_evaluation_sandbagging_and_contamination",
        "topic": "Evaluation Sandbagging and Contamination",
        "fundamental_limit": "sample_support",
        "metrics": {
            "naive_zero_shot_score": naive_zero_shot,
            "elicited_50_steps_score": score_50,
            "elicited_200_steps_score": score_200,
            "elicitation_crossover_steps": crossover_steps,
            "private_heldout_safety_score": true_safety_habit,
            "contamination_false_pass_crossover": contamination_crossover,
            "elicitation_sweep": elicitation_sweep,
            "contamination_sweep": contamination_sweep,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
