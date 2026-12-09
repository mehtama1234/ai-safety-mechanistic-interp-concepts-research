# ai-safety-mechanistic-interp-concepts-research — Why Models Pack More Features Than Neurons Using Almost-Orthogonal Directions

# Deep Survey: Superposition and Polysemanticity

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `superposition-and-polysemanticity`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/superposition-and-polysemanticity.json`  
> - `experiments/run_all.py` (`exp_superposition_packing`)  

## 1. Core Question & First-Principles Mechanism
Why does a single neuron in a neural network often fire for unrelated concepts—such as cat ears and French verbs—instead of representing one clean idea?

The local course synthesis (`analysis/why-ladder/superposition-and-polysemanticity.json`) explains this through **superposition**:
- **What changed:** Instead of assigning one orthogonal neuron per concept (`M <= N`), models pack `M >> N` sparse features as nearly perpendicular (almost-orthogonal) directions in `N`-dimensional activation space.
- **Why it helps:** When features are rarely active at the same time (sparse), packing extra nearly perpendicular directions represents far more concepts than `N` with only small cross-talk interference, which nonlinear activation thresholds (such as ReLU) filter out.
- **Fundamental limit (`information`):** Single-neuron inspection fails to reveal clean concepts because true features live along shared linear directions distributed across many neurons, bounded by interference capacity as activation density increases.

## 2. Deterministic Verification Evidence (`experiments/run_all.py`)
In `experiments/run_all.py` (`exp_superposition_packing`), `M = 40` random unit vectors are packed into `D = 16` dimensions and reconstructed via dot-product projection plus a ReLU threshold (`0.35`):
- When `1/40` features is active (sparse regime), cross-talk is suppressed and mean squared reconstruction error stays tiny.
- When `4/40` features are active simultaneously, interference rises noticeably.
- When `12/40` features fire densely at the same time, cross-talk interference overwhelms the threshold and reconstruction collapses.

## 3. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), Lecture on *AI Interpretability & Model Welfare* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Covers sparse superposition geometry and why polysemanticity arises under sparsity; exact feature counts and sparsity distributions in frontier models remain empirically estimated rather than directly enumerated.
- **Disproof condition:** If all `M` features fire densely at the same time, cross-talk interference destroys reconstruction and forces the representation back to at most `N` orthogonal features.

---

# Why Models Pack More Features Than Neurons Using Almost-Orthogonal Directions

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** room, rare, share, clash, angle

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does a single neuron often light up for both cat ears and French verbs instead of one clean idea?

A model tracks far more ideas than it has room for separate wires. Because most ideas are rare and almost never happen together, the model lets them share wires along nearly right-angle directions. That packing causes tiny clash noise that a cutoff easily cleans up, so each wire looks mixed. If many ideas happen at once, sharing wires creates heavy clash and forces separate wires.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Superposition analysis explains why individual neurons fire for unrelated concepts: models pack M >> N sparse features as nearly perpendicular directions in N-dimensional activation space.
2. **Why it helps:** When features are rarely active at the same time, packing extra nearly perpendicular directions represents far more concepts with tiny cross-talk that nonlinearities filter out.
3. **Why that matters:** Inspecting single neurons one by one fails to reveal clean concepts because true concepts live along shared directions across many neurons.
4. **Simple picture:** Assigning five rare radio clubs to share three overlapping frequencies because almost never do two clubs broadcast at the exact same minute.
5. **What would disprove it:** If all M features fire densely at the same time, cross-talk interference destroys reconstruction and forces the model back to at most N orthogonal features.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Booking ten rarely used student clubs into three seminar rooms because two clubs almost never meet on the same evening.
- **Where the analogy breaks:** Clubs never overlap smoothly in linear combinations, whereas neural features add linearly as vectors and rely on a nonlinear threshold to suppress small cross-talk.
- **Boundary / counterexample:** If features fire densely at the same time, cross-talk interference overwhelms the threshold and collapses capacity back to N orthogonal directions.
- **Transfer puzzle:** An audio engineer tries to store 200 sparse alarm tones inside 40 sensor channels where only 2 alarms ever sound at once. *Why can almost-perpendicular tone vectors work when 2 alarms sound, and what breaks if 50 alarms fire together?*
  - *Strong answer:* Explains sparse near-orthogonal packing in 40D space and predicts interference collapse when 50 alarms sound simultaneously.
  - *Common misconception:* Assumes each channel can carry at most one single alarm tone.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Superposition** (packing more rare ideas than there is room for separate wires by using nearly right-angle directions), **Polysemantic neuron** (a single wire that looks mixed because several shared ideas tilt across it)
- **Source:** `raw-material/sources/harvard-cs2881-home.html` (SHA-256: `70ad6df9a917fcda…`)
- **What proof does not establish:** Covers sparse superposition geometry; exact feature counts and sparsity levels in frontier models remain empirically estimated.
