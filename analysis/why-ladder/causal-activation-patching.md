# Why Swapping Internal States Proves Causation Where Correlation Probes Fail

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:safety-causal-activation-patching`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/harvard-cs2881-home.html`
- **SHA-256:** `70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Activation patching copies a specific hidden state from a clean run into a corrupted run (and vice versa) and measures how much the final output flips back.
2. **Why it helps:** Direct counterfactual intervention distinguishes components that merely carry correlated information from components that actually drive the downstream decision.
3. **Why that matters (`information` limit):** A linear probe can achieve 99% accuracy reading a feature that the network completely ignores when generating its answer.
4. **Simple picture:** Testing which breaker controls the kitchen light by actually flipping switches one by one instead of just noticing which breakers feel warm.
5. **Disproof test:** If two parallel backup circuits compute the same answer, patching only one circuit shows a tiny output change even though both circuits are real causal paths.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `swap`, `flip`, `bystander`, `driver`, `backup`
- **Question & purpose:** How can you tell whether a model actually uses a pattern you spotted inside it, rather than just carrying it along as a bystander?
- **Plain answer:** Spotting a pattern inside a model only proves the signal is present, not that it drives the output. To separate a real driver from a passive bystander, swap that internal part between two contrasting runs and watch whether the answer flips. If the answer flips reliably, that part plays a real causal role.
- **Answer-changing condition:** If a second backup wire computes the exact same answer in parallel, swapping only one wire hides its role until both are tested together.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Swapping a suspected faulty spark plug from a working engine into a stalling engine to prove it actually causes the stall.
- **What the analogy does NOT preserve:** Engines have cleanly modular replaceable parts, whereas neural activations can move off-distribution when patched from an unrelated prompt, creating artificial breakdowns.
- **Unfamiliar transfer puzzle:** An auditor trains a classifier on layer-8 activations and predicts a loan model's zip code with 95% accuracy, then concludes the model discriminates by zip code. What causal test is missing?
- **Same mechanism:** Observational probing detects correlation; counterfactual patching tests whether altering the zip-code direction actually changes the loan decision.

### Transfer Rubric

- **Strong:** Distinguishes observational probing from causal intervention and proposes patching/ablating the zip-code subspace while checking for backup paths.
- **Partial:** Says correlation is not causation without proposing an internal counterfactual swap test.
- **Misconception:** Treats high probe accuracy as proof that the model uses that feature in its decision.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Activation patching (causal mediation)** | Swapping hidden activations between clean and corrupted runs to measure direct causal effect on outputs. |
| **Backup circuit (hydra effect)** | Redundant downstream components that compensate when a primary circuit is ablated. |

### Evidence Boundaries

- **Boundaries:** Covers counterfactual patching mechanics; off-distribution patches can break downstream layers artificially.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/harvard-cs2881-home.html: Causal interpretability and probing vs intervention
