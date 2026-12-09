# Deep Survey: Causal Activation Patching

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `causal-activation-patching`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/causal-activation-patching.json`  
> - `experiments/run_all.py` (`exp_probe_vs_causal_patch`)  

## 1. Core Question & First-Principles Mechanism
How can an auditor tell whether a model actually uses an internal pattern to compute its output, rather than merely carrying it along as a correlated bystander?

The local course synthesis (`analysis/why-ladder/causal-activation-patching.json`) distinguishes **observational probing** from **causal mediation**:
- **What changed:** Activation patching copies a specific hidden state from a clean run into a corrupted run (and vice versa) and measures how much the final output flips back.
- **Why it helps:** Direct counterfactual intervention separates components that merely carry correlated information from components that actually drive the downstream decision.
- **Fundamental limit (`information`):** Observational correlation cannot identify causal direction or mechanism; a linear probe can achieve very high accuracy on a feature that the network completely ignores when generating its answer.

## 2. Deterministic Verification Evidence (`experiments/run_all.py`)
In `experiments/run_all.py` (`exp_probe_vs_causal_patch`), a toy circuit sets `y = 1.0 * driver + 0.0 * bystander` where `bystander = driver + small_noise`:
- A linear probe on the bystander feature achieves `R^2 ≈ 0.96` (high observational correlation).
- Yet causal activation patching shows the bystander has `0.00` direct output effect, whereas patching the true driver produces `1.00` output shift per unit.

## 3. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), Lecture on *AI Interpretability & Model Welfare* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Off-distribution patches from unrelated prompts can break downstream layers artificially; redundant **backup circuits** (the hydra effect) can mask a primary circuit's role if only one path is patched at a time.
- **Disproof condition:** If two parallel backup circuits compute the same answer, patching only one circuit shows a tiny output change even though both circuits are real causal paths.
