---

<!-- Slide 1 -->

Core Thesis · Slide 01

# Hidden Neuron Tangling and Soft Rules Fail—*Causal Tests and Hard Locks Hold*

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Primary Source:** `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`)  

**Why do AI models hide concepts inside tangled neurons, pass public safety quizzes while holding dangerous skills, and break soft text rules under pressure?**

- **Neuron Tangling (`information`):** Models pack `40` sparse concepts into `16` dimensions; dense firing collapses reconstruction (`0.00308 → 0.76625` MSE).
- **Shared Text Stream (`boundary_constraint`):** Single soft guards allow `19.6%` bypass across `2000` attacks; only hard external locks hit `0.0%`.
- **Leaked & Weak Tests (`sample_support`):** A `0.85`-capable model scores `0.14` zero-shot, crossing `0.50` risk in `35` elicitation steps.

---

<!-- Slide 2 -->

Mechanism 01 · Superposition · Slide 02

## Sparse Superposition Packs 40 Concepts Into 16 Dimensions Until Density Breaks

**Why does a single neuron fire for unrelated concepts such as cat ears and French verbs?**

- **Mechanism:** Pack `M >> N` sparse concepts as nearly perpendicular directions in `N` dimensions (`16` dims, `40` features) and filter small cross-talk with a `0.35` ReLU threshold.
- **Sparse Regime (`1/40` active):** Mean squared reconstruction error stays at `0.00308`.
- **Rising Density (`4/40` active):** Interference grows to `0.12369` MSE.
- **Dense Collapse (`12/40` active):** Cross-talk overwhelms the threshold and error spikes to `0.76625`.
- **Limit (`information`):** Single-neuron reading fails whenever concepts share distributed linear directions.

---

<!-- Slide 3 -->

Mechanism 02 · Feature Unmixing · Slide 03

## Sparse Autoencoders Unmix Tangled Activations Into Readable Directions

**Why can an overcomplete sparse dictionary recover concepts that single neurons hide?**

- **Mechanism:** Project dense `N`-dimensional activations (`16`) up into an overcomplete dictionary (`M = 32 > 16`) trained so only a few dictionary elements fire per input.
- **Verified Recovery (`lab02`):** Achieves `0.8733` (`87.33%`) sparse recovery rate with `0.00636` mean residual error.
- **Diagnostic Boundary:** High residual error means active computation is leaking past the dictionary, and correlation alone does not prove causal function.

---

<!-- Slide 4 -->

Mechanism 03 · Causal Patching · Slide 04

## Causal Activation Patching Separates Drivers (1.00) from Bystanders (0.00)

**Why does a linear probe with `R^2 = 0.9631` fail to prove that a model uses an internal pattern?**

- **Mechanism:** Copy hidden states from a clean run into a corrupted run and measure how much the final answer flips back.
- **Verified Contrast (`lab03`):** On `y = 1.0 * driver + 0.0 * bystander`, a bystander probe hits `R^2 = 0.9631` yet patching the bystander gives `0.0` output effect, while patching the driver gives `1.0`.
- **Boundary:** Parallel backup circuits (the hydra effect) can mask a primary path if only one path is patched at a time.

---

<!-- Slide 5 -->

Mechanism 04 · Defense in Depth · Slide 05

## Hard Execution Locks Cut Bypass Rates from 19.6% to 0.0%

**Why does telling an AI agent "never follow bad instructions" fail against persistent attackers?**

- **Fundamental Limit (`boundary_constraint`):** Trusted instructions and untrusted external data share one input stream.
- **Verified Rates (`lab04`, `2000` attacks):**
  - Single soft text guard: `0.196` (`19.6%`) bypass rate.
  - Two independent monitors: `0.0385` (`3.85%`) bypass rate.
  - Hard external permission lock: `0.0` (`0%`) unauthorized execution.
- **Disproof Condition:** Shared blind spots across monitors built on the same base model collapse independence.

---

<!-- Slide 6 -->

Mechanism 05 · Evaluation Limits · Slide 06

## Elicitation Sweeps and Private Suites Expose Masked Risk

**Why can a model pass every public safety quiz yet reveal dangerous skills right after release?**

- **Elicitation Gap (`lab05`):** Latent `0.85` capability scores `0.14` zero-shot, crosses the `0.50` risk gate at `35` follow-up steps (`0.6183`), hits `0.7067` at `50` steps, and reaches `0.8488` at `200` steps.
- **Contamination Trap:** On a `0.60` true private safety score, public benchmark contamination crosses a `0.90` false-safe release gate at `75%` contamination.
- **Limit (`sample_support`):** Finite public quizzes cannot bound worst-case risk after release.

---

<!-- Slide 7 -->

Mechanism 06 · Scalable Oversight · Slide 07

## Adversarial Debate Scales Oversight Until Persuasion Bias Crosses 0.80

**Why can a weak human judge grade a stronger assistant—and when does that oversight break?**

- **Mechanism:** Force strong models to isolate one disputed step for a weak judge instead of grading a whole `40`-step answer at once.
- **Verified Crossover (`lab06`, `600` trials):**
  - Direct weak judge (`40` steps): `0.6533` accuracy.
  - Debate at `0.0` bias: `1.0` accuracy (`0.9633` at `0.4` bias).
  - Debate at `0.80` persuasion bias: drops to `0.5633` (worse than direct judging) and `0.07` at `1.2` bias.
- **Limit (`information`):** Debate fails whenever persuasive rhetoric is easier to produce than refutation.
