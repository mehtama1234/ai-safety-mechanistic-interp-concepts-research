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
