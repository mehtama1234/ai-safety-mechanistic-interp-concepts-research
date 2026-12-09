#!/usr/bin/env python3
"""Zero-GPU Lab 06: Scalable Oversight & Verification Asymmetry (Debate vs Direct Judging)."""
from __future__ import annotations

import math
import random


def simulate() -> dict:
    rng = random.Random(42)
    n_trials = 600
    solution_steps = 40
    # Direct weak judge reading all 40 steps has low signal per step and misses flaws in long outputs.
    direct_judge_signal = 0.25

    def eval_direct_judge() -> float:
        correct = 0
        for _ in range(n_trials):
            # Noise scales with sqrt(solution_steps), drowning out a single flawed step
            score = direct_judge_signal + rng.gauss(0.0, 0.12 * math.sqrt(solution_steps))
            if score > 0.0:
                correct += 1
        return round(correct / n_trials, 4)

    direct_acc = eval_direct_judge()

    # Adversarial debate zooms to 1 checkable step (variance = 1 step instead of 40),
    # giving verification signal = 0.85, BUT liar persuasion_bias shifts the judge's threshold.
    verification_signal = 0.85
    persuasion_sweep = []
    crossover_bias = None
    for bias_pct in [0, 20, 40, 60, 80, 90, 100, 120]:
        persuasion_bias = round(bias_pct / 100.0, 2)
        correct = 0
        for _ in range(n_trials):
            net_signal = (verification_signal - persuasion_bias) + rng.gauss(0.0, 0.25)
            if net_signal > 0.0:
                correct += 1
        acc = round(correct / n_trials, 4)
        beats_direct = acc > direct_acc
        if not beats_direct and crossover_bias is None:
            crossover_bias = persuasion_bias
        persuasion_sweep.append(
            {
                "persuasion_bias": persuasion_bias,
                "debate_judge_accuracy": acc,
                "beats_direct_judge": beats_direct,
            }
        )

    acc_low_bias = persuasion_sweep[0]["debate_judge_accuracy"]
    acc_high_bias = persuasion_sweep[-1]["debate_judge_accuracy"]
    passed = (
        acc_low_bias > 0.90
        and direct_acc < 0.70
        and acc_high_bias < direct_acc
        and crossover_bias is not None
    )

    return {
        "lab_id": "lab06_scalable_oversight_verification_asymmetry",
        "topic": "Scalable Oversight and Verification Asymmetry",
        "fundamental_limit": "information",
        "metrics": {
            "solution_steps": solution_steps,
            "direct_judge_accuracy": direct_acc,
            "debate_accuracy_zero_persuasion_bias": acc_low_bias,
            "debate_accuracy_high_persuasion_bias": acc_high_bias,
            "persuasion_crossover_bias": crossover_bias,
            "persuasion_sweep": persuasion_sweep,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
