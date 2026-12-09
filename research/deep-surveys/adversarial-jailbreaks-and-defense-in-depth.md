# Deep Survey: Adversarial Jailbreaks and Defense in Depth

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `adversarial-jailbreaks-and-defense-in-depth`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/adversarial-jailbreaks-and-defense-in-depth.json`  
> - `experiments/run_all.py` (`exp_defense_in_depth`)  

## 1. Core Question & First-Principles Mechanism
Why does telling an AI agent "never follow bad instructions" fail against persistent attackers, and what architectural boundary actually contains harm?

The local course synthesis (`analysis/why-ladder/adversarial-jailbreaks-and-defense-in-depth.json`) explains **defense in depth**:
- **What changed:** Safety engineering pairs refusal training with independent input/output monitors, sandboxed tool permissions, and least-privilege execution boundaries instead of relying on prompt refusal alone.
- **Why it helps:** An adaptive attacker can search vast prompt spaces to bypass any single soft text classifier, whereas hard execution boundaries still block unauthorized actions even when the model is fooled.
- **Fundamental limit (`boundary_constraint`):** Language models share one token stream for trusted instructions and untrusted external data, creating a permanent prompt-injection surface that cannot be eliminated inside the text loop alone.

## 2. Deterministic Verification Evidence (`experiments/run_all.py`)
In `experiments/run_all.py` (`exp_defense_in_depth`):
- A single soft text guard with a `20%` bypass rate leaves `20%` unauthorized action rate.
- Adding an independent second monitor reduces the joint bypass rate to `4%` (`0.20 * 0.20`), assuming independence.
- Enforcing a hard deterministic capability/permission lock outside the model drops unauthorized tool execution to `0%`.

## 3. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), Lectures on *Cyber Capabilities* and *AI Security / Model Policies* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Assumes deterministic sandboxes and least-privilege boundaries are correctly isolated outside the model's token loop.
- **Disproof condition:** If every safety layer uses the same base language model with the same blind spot, one shared attack string bypasses all layers at once rather than multiplying independent failure probabilities.
