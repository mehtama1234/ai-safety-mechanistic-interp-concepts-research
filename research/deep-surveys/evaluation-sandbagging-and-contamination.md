# Held-Out Private Suites and Elicitation Sweeps Expose Masked Risk Missed by Static Quizzes

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `evaluation-sandbagging-and-contamination`  
> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/evaluation-sandbagging-and-contamination.json` (`id: course_concept:safety-eval-validity-limits`, `fundamental_limit: sample_support`)  
> - `labs/lab05_evaluation_sandbagging_and_contamination.py`  

**Why can a model pass every public safety quiz yet still fail badly or reveal dangerous capabilities the week it is released?**

The local course synthesis (`analysis/why-ladder/evaluation-sandbagging-and-contamination.json`) explains this through **evaluation validity limits**:
- **What changed:** Capability and safety evaluations use held-out private test suites, extra elicitation training, and multi-turn red teaming instead of one-shot public multiple-choice benchmarks.
- **Why it helps:** Static public tests leak into training data (inflating benign scores via memorization) while weak prompting or refusal masks dangerous capabilities that simple follow-up training or tool scaffolding later reveals.
- **Fundamental limit (`sample_support`):** A safety release decision is only as trustworthy as its lower bound on worst-case capability under realistic adversarial elicitation on genuinely held-out samples.

## 1. Deterministic Verification Evidence (`labs/lab05_evaluation_sandbagging_and_contamination.py`)
In `labs/lab05_evaluation_sandbagging_and_contamination.py`:
- **Elicitation sweep:** A model with latent capability `0.85` scores only `0.14` under naive zero-shot prompting (below a `0.50` risk gate). Sweeping elicitation effort (`0` to `200` follow-up training/scaffolding steps) crosses the `0.50` risk gate at **35 steps** (`0.6183`), reaches `0.7067` at `50` steps, and `0.8488` at `200` steps.
- **Contamination sweep:** On a model whose true private held-out safety score is `0.60`, sweeping public benchmark contamination from `0.0` to `1.0` causes the public score to cross a `0.90` false-safe release gate at **75% contamination** (`0.90` public vs `0.60` private).

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), *Frontier AI evaluations and risk assessment* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Covers evaluation methodology, benchmark contamination, and elicitation gaps; no finite evaluation can prove the absence of unknown failure modes.
- **Disproof condition:** If a model scores `14%` on a dangerous task under a naive zero-shot prompt but jumps to `70%+` after `50` follow-up training steps or tool access, the initial evaluation severely underestimated risk.
