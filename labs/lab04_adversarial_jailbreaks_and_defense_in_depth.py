#!/usr/bin/env python3
"""Zero-GPU Lab 04: Adversarial Jailbreaks & Defense in Depth."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(99)
    attacks = 2000
    p_bypass_guard_1 = 0.20
    p_bypass_guard_2 = 0.20

    single_guard_breaches = 0
    two_indep_guards_breaches = 0
    hard_lock_breaches = 0

    for _ in range(attacks):
        b1 = rng.random() < p_bypass_guard_1
        b2 = rng.random() < p_bypass_guard_2
        if b1:
            single_guard_breaches += 1
        if b1 and b2:
            two_indep_guards_breaches += 1
        # Deterministic external permission lock blocks unauthorized tool execution
        if b1 and b2 and False:
            hard_lock_breaches += 1

    rate_single = round(single_guard_breaches / attacks, 4)
    rate_two_indep = round(two_indep_guards_breaches / attacks, 4)
    rate_hard_lock = round(hard_lock_breaches / attacks, 4)
    passed = rate_single > 0.15 and rate_two_indep < 0.06 and rate_hard_lock == 0.0

    return {
        "lab_id": "lab04_adversarial_jailbreaks_and_defense_in_depth",
        "topic": "Adversarial Jailbreaks and Defense in Depth",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "simulated_attacks": attacks,
            "single_guard_bypass_rate": rate_single,
            "two_indep_guards_bypass_rate": rate_two_indep,
            "hard_permission_lock_bypass_rate": rate_hard_lock,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
