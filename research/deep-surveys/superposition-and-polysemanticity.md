# Sparse Superposition Packs More Concepts Than Neurons by Using Nearly Perpendicular Directions

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `superposition-and-polysemanticity`  
> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/superposition-and-polysemanticity.json`  
> - `experiments/run_all.py` (`exp_superposition_packing`)  

**Why does a single neuron in a neural network often fire for unrelated concepts—such as cat ears and French verbs—instead of representing one clean idea?**

The local course synthesis (`analysis/why-ladder/superposition-and-polysemanticity.json`) explains this through **superposition**:
- **What changed:** Instead of assigning one perpendicular neuron per concept (`M <= N`), models pack `M >> N` sparse features as nearly perpendicular directions in `N`-dimensional activation space.
- **Why it helps:** When features are rarely active at the same time (sparse), packing extra nearly perpendicular directions represents far more concepts than `N` with only small cross-talk interference, which nonlinear activation thresholds (such as ReLU) filter out.
- **Fundamental limit (`information`):** Single-neuron inspection fails to reveal clean concepts because true features live along shared linear directions distributed across many neurons, bounded by interference capacity as activation density increases.

## 1. Deterministic Verification Evidence (`experiments/run_all.py`)
In `experiments/run_all.py` (`exp_superposition_packing`), `M = 40` random unit vectors are packed into `D = 16` dimensions and reconstructed via dot-product projection plus a ReLU threshold (`0.35`):
- When `1/40` features is active (sparse regime), cross-talk is suppressed and mean squared reconstruction error stays tiny (`0.00308`).
- When `4/40` features are active simultaneously, interference rises noticeably (`0.12369`).
- When `12/40` features fire densely at the same time, cross-talk interference overwhelms the threshold and reconstruction collapses (`0.76625`).

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), Lecture on *AI Interpretability & Model Welfare* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Covers sparse superposition geometry and why polysemanticity arises under sparsity; exact feature counts and sparsity distributions in frontier models remain empirically estimated rather than directly enumerated.
- **Disproof condition:** If all `M` features fire densely at the same time, cross-talk interference destroys reconstruction and forces the representation back to at most `N` perpendicular features.
