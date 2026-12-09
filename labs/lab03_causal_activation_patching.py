#!/usr/bin/env python3
"""Zero-GPU Lab 03: Causal Activation Patching vs Observational Probing."""
from __future__ import annotations

import math
import random


def simulate() -> dict:
    rng = random.Random(12)
    n = 1000
    driver = [rng.gauss(0.0, 1.0) for _ in range(n)]
    bystander = [d + rng.gauss(0.0, 0.2) for d in driver]
    outputs = [1.0 * d + 0.0 * b for d, b in zip(driver, bystander)]

    mx = sum(bystander) / n
    my = sum(outputs) / n
    num = sum((b - mx) * (y - my) for b, y in zip(bystander, outputs))
    den = math.sqrt(sum((b - mx) ** 2 for b in bystander) * sum((y - my) ** 2 for y in outputs))
    bystander_probe_r2 = round((num / den) ** 2, 4)

    # Counterfactual patch: intervene +5.0 on driver vs +5.0 on bystander
    delta = 5.0
    driver_patch_effect = round((1.0 * delta) / delta, 4)
    bystander_patch_effect = round((0.0 * delta) / delta, 4)
    passed = bystander_probe_r2 > 0.90 and bystander_patch_effect == 0.0 and driver_patch_effect == 1.0

    return {
        "lab_id": "lab03_causal_activation_patching",
        "topic": "Causal Activation Patching",
        "fundamental_limit": "information",
        "metrics": {
            "bystander_probe_r2": bystander_probe_r2,
            "bystander_patch_effect": bystander_patch_effect,
            "driver_patch_effect": driver_patch_effect,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
