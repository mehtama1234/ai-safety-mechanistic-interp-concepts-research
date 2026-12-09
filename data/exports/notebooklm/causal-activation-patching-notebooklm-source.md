# ai-safety-mechanistic-interp-concepts-research — Why Swapping Internal States Proves Causation Where Correlation Probes Fail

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

---

# Why Swapping Internal States Proves Causation Where Correlation Probes Fail

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** swap, flip, bystander, driver, backup

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can you tell whether a model actually uses a pattern you spotted inside it, rather than just carrying it along as a bystander?

Spotting a pattern inside a model only proves the signal is present, not that it drives the output. To separate a real driver from a passive bystander, swap that internal part between two contrasting runs and watch whether the answer flips. If a backup wire computes the same answer in parallel, swapping only one wire hides its role until both are tested.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Activation patching copies a specific hidden state from a clean run into a corrupted run (and vice versa) and measures how much the final output flips back.
2. **Why it helps:** Direct counterfactual intervention distinguishes components that merely carry correlated information from components that actually drive the downstream decision.
3. **Why that matters:** A linear probe can achieve 99% accuracy reading a feature that the network completely ignores when generating its answer.
4. **Simple picture:** Testing which breaker controls the kitchen light by actually flipping switches one by one instead of just noticing which breakers feel warm.
5. **What would disprove it:** If two parallel backup circuits compute the same answer, patching only one circuit shows a tiny output change even though both circuits are real causal paths.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Swapping a suspected faulty spark plug from a working engine into a stalling engine to prove it actually causes the stall.
- **Where the analogy breaks:** Engines have cleanly modular replaceable parts, whereas neural activations can move off-distribution when patched from an unrelated prompt, creating artificial breakdowns.
- **Boundary / counterexample:** Off-distribution patches can break downstream layers artificially, and redundant backup circuits can hide a path's role under single-site patching.
- **Transfer puzzle:** An auditor trains a classifier on layer-8 activations and predicts a loan model's zip code with 95% accuracy, then concludes the model discriminates by zip code. *What causal test is missing before concluding the model uses zip code to decide loans?*
  - *Strong answer:* Distinguishes observational probing from causal intervention and proposes patching or ablating the zip-code subspace while checking for backup paths.
  - *Common misconception:* Treats high probe accuracy as proof that the model uses that feature in its decision.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Activation patching** (swapping hidden states between clean and corrupted runs to test whether the output flips), **Backup circuit** (a parallel backup path that compensates when a primary driver is blocked)
- **Source:** `raw-material/sources/harvard-cs2881-home.html` (SHA-256: `70ad6df9a917fcda…`)
- **What proof does not establish:** Covers counterfactual patching mechanics; off-distribution patches can break downstream layers artificially and single-site patching misses backup circuits.
