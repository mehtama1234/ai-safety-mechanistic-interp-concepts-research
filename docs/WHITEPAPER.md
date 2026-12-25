# From Hidden Neuron Tangling to Hard Execution Locks in AI Safety

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Primary Source:** `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  

**Why do AI models hide concepts inside tangled neurons, pass public safety quizzes while holding dangerous skills, and break soft text rules under pressure—and what measurable boundaries fix each failure?**

A modern AI model stores learned habits inside giant lists of numbers called **activations**. When we inspect one neuron or ask one polite test question, the model often misleads us: single neurons mix unrelated ideas, public quizzes leak into training data, and soft text refusals give way to clever wording. Every mechanism in Harvard CS 2881R (Fall 2026, Boaz Barak) answers one of three fundamental limits: **missing causal or internal information** (`information`), **shared input-instruction boundaries** (`boundary_constraint`), and **weak or leaked test samples** (`sample_support`).

## Three Structural Realities Behind Every Safety Failure

Every technical method in this whitepaper traces back to three physical or mathematical constraints:
- **Packed Concepts Outnumber Neurons:** A layer has far fewer neurons (`N`) than real-world concepts (`M >> N`), so concepts share directions whenever few fire at once.
- **Trusted Rules and Untrusted Inputs Share One Stream:** Language models read system rules and user text in the exact same input stream, so text alone cannot build a hard wall.
- **Verification Scales Better Than Reading Everything:** Weak human judges lose track across long multi-step answers, yet can still spot one isolated error when two strong models challenge each other.

## 1. Sparse Superposition Packs 40 Concepts Into 16 Dimensions Until Density Breaks (`information`)

Why does a single neuron fire for unrelated ideas—such as cat ears and French verbs—instead of standing for one clean concept? Because models pack `M >> N` sparse features as nearly perpendicular directions inside `N`-dimensional activation space, using nonlinear thresholds (such as ReLU) to suppress small cross-talk interference.

In `lab01_superposition_and_polysemanticity`, packing `40` random unit directions into `16` dimensions with a `0.35` ReLU threshold keeps mean squared reconstruction error tiny (`0.00308`) when only `1/40` feature is active. At `4/40` active features, interference rises to `0.12369`. When `12/40` features fire densely together, cross-talk overwhelms the threshold and reconstruction collapses (`0.76625`).

## 2. Sparse Autoencoders Unmix Tangled Activations Into Readable Directions (`information`)

If superposition packs `40` concepts into `16` dimensions, how can an auditor pull them back apart? **Sparse Autoencoders (SAEs)** reverse superposition by projecting an `N`-dimensional activation vector up into a wider overcomplete dictionary (`M >> N`) trained to rebuild the input using only a few active dictionary elements at a time.

In `lab02_sparse_autoencoders_feature_unmixing` (`activation_dim_n = 16`, `dictionary_width_m = 32`, `ortho_basis_limit = 16`), sparse recovery reaches `0.8733` (`87.33%`) with mean residual error `0.00636`. High residual error signals that important computation is leaking past the dictionary, and unsupervised dictionary features still require causal intervention tests before proving function.

## 3. Causal Activation Patching Separates Drivers (1.00) from Bystanders (0.00) (`information`)

Why does a linear probe with `R^2 = 0.9631` fail to prove that a model actually uses an internal pattern? Observational correlation cannot separate an active driver from a correlated bystander that tags along without affecting the answer.

In `lab03_causal_activation_patching` (`y = 1.0 * driver + 0.0 * bystander`, where `bystander = driver + small_noise`), a linear probe on the bystander hits `R^2 = 0.9631`. Copying hidden states from a clean run into a corrupted run (**activation patching**) reveals `0.0` output effect for the bystander and `1.0` output shift per unit for the true driver—subject to the boundary that parallel backup circuits (the hydra effect) can mask a single patched path.

## 4. Hard Execution Locks Cut Bypass Rates from 19.6% to 0.0% (`boundary_constraint`)

Why does telling an AI agent "never follow bad instructions" fail against persistent attackers? Because trusted instructions and untrusted external text share one input stream, an adaptive attacker can search prompt space to slip past any single soft text classifier.

In `lab04_adversarial_jailbreaks_and_defense_in_depth` (`2000` simulated attacks), a single soft text guard suffers a `0.196` (`19.6%`) bypass rate. Adding an independent second monitor lowers the joint bypass rate to `0.0385` (`3.85%`) when failures are independent—though shared base-model blind spots break that independence. Placing a hard deterministic permission lock outside the model's text loop drops unauthorized tool execution to `0.0` (`0%`).

## 5. Elicitation Sweeps and Private Suites Expose Masked Risk (`sample_support`)

Why can a model pass every public safety quiz yet reveal dangerous skills right after release? Public tests leak into training data and inflate scores via memorization, while weak zero-shot prompting masks latent skills that brief follow-up training or tool scaffolding exposes.

In `lab05_evaluation_sandbagging_and_contamination`:
- **Elicitation sweep:** A model with latent capability `0.85` scores only `0.14` under naive zero-shot prompting (below a `0.50` risk gate). Sweeping elicitation effort from `0` to `200` follow-up steps crosses the `0.50` risk gate at **35 steps** (`0.6183`), reaches `0.7067` at `50` steps, and hits `0.8488` at `200` steps.
- **Contamination sweep:** When a model's true private held-out safety score is `0.60`, public benchmark contamination crosses a `0.90` false-safe release gate at **75% contamination** (`0.90` public vs. `0.60` private).

## 6. Adversarial Debate Scales Oversight Until Persuasion Bias Crosses 0.80 (`information`)

How can a human judge grade an assistant that knows more than the judge does? Prover-verifier protocols and adversarial debate force strong models to expose short, checkable sub-claims so a weak judge only has to verify one disputed step rather than a whole long answer.

In `lab06_scalable_oversight_verification_asymmetry` (`40`-step solutions):
- A direct weak judge reading all `40` steps achieves `0.6533` accuracy as errors accumulate.
- Adversarial debate reaches `1.0` accuracy at `0.0` persuasion bias and `0.9633` at `0.4` bias.
- Sweeping liar persuasion bias from `0.0` to `1.2` hits a sharp failure boundary at **0.80 bias**, where debate accuracy drops to `0.5633` (worse than direct judging) and collapses to `0.07` at `1.2` bias.

## Reproducible Verification Ledger Across All 6 Safety Mechanisms

| # | Mechanism | Fundamental Limit | Key Verified Lab Result |
| --- | --- | --- | --- |
| 01 | **Superposition & Polysemanticity** | `information` | `16` dims, `40` features: MSE `0.00308` (1 active) → `0.12369` (4) → `0.76625` (12) |
| 02 | **Sparse Autoencoders (SAEs)** | `information` | `16 → 32` overcomplete dictionary: `0.8733` recovery, `0.00636` residual MSE |
| 03 | **Causal Activation Patching** | `information` | Bystander probe `R^2 = 0.9631` vs. patch effect `0.0`; driver patch `1.0` |
| 04 | **Defense in Depth** | `boundary_constraint` | `2000` attacks: 1 guard `0.196` → 2 indep. guards `0.0385` → hard lock `0.0` |
| 05 | **Sandbagging & Contamination** | `sample_support` | Zero-shot `0.14` → `0.6183` at 35 steps; `0.90` false pass at `75%` contamination |
| 06 | **Scalable Oversight Debate** | `information` | `40` steps: direct `0.6533` vs. debate `1.0` (`0.0` bias) → `0.5633` at `0.80` bias |
