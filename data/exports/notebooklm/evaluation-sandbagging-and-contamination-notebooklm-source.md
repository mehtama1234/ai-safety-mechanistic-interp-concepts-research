# ai-safety-mechanistic-interp-concepts-research — Why Static Public Benchmarks Overestimate Safety and Miss Hidden Capabilities

# Deep Survey: Evaluation Sandbagging and Contamination

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `evaluation-sandbagging-and-contamination`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/evaluation-sandbagging-and-contamination.json` (`id: course_concept:safety-eval-validity-limits`, `fundamental_limit: sample_support`)  
> - `labs/lab05_evaluation_sandbagging_and_contamination.py`  

## 1. Core Question & First-Principles Mechanism
Why can a model pass every public safety quiz yet still fail badly or reveal dangerous capabilities the week it is released?

The local course synthesis (`analysis/why-ladder/evaluation-sandbagging-and-contamination.json`) explains this through **evaluation validity limits**:
- **What changed:** Capability and safety evaluations use held-out private test suites, elicitation fine-tuning, and multi-turn red teaming instead of one-shot public multiple-choice benchmarks.
- **Why it helps:** Static public tests leak into training data (inflating benign scores via memorization) while weak prompting or refusal masks dangerous capabilities that simple fine-tuning or tool scaffolding later reveals.
- **Fundamental limit (`sample_support`):** A safety release decision is only as trustworthy as its lower bound on worst-case capability under realistic adversarial elicitation on genuinely held-out samples.

## 2. Deterministic Verification Evidence (`labs/lab05_evaluation_sandbagging_and_contamination.py`)
In `labs/lab05_evaluation_sandbagging_and_contamination.py`:
- **Elicitation sweep:** A model with latent capability `0.85` scores only `0.14` under naive zero-shot prompting (below a `0.50` risk gate). Sweeping elicitation effort (`0` to `200` fine-tuning/scaffolding steps) crosses the `0.50` risk gate at **35 steps** (`0.6183`), reaches `0.7067` at `50` steps, and `0.8488` at `200` steps.
- **Contamination sweep:** On a model whose true private held-out safety score is `0.60`, sweeping public benchmark contamination from `0.0` to `1.0` causes the public score to cross a `0.90` false-safe release gate at **75% contamination** (`0.90` public vs `0.60` private).

## 3. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), *Frontier AI evaluations and risk assessment* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Covers evaluation methodology, benchmark contamination, and elicitation gaps; no finite evaluation can prove the absence of unknown failure modes.
- **Disproof condition:** If a model scores `14%` on a dangerous task under a naive zero-shot prompt but jumps to `70%+` after `50` fine-tuning steps or tool access, the initial evaluation severely underestimated risk.

---

# Why Static Public Benchmarks Overestimate Safety and Miss Hidden Capabilities

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** quiz, leak, hidden, stress, fresh

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can a model pass every public safety quiz yet still fail badly the week it is released?

Public safety quizzes quickly leak into training files, letting models memorize answers without real safe habits. Worse, a calm one-shot quiz misses hidden skills that appear only under real stress, extra tools, or light retraining. Trustworthy testing needs fresh private exams and active stress checks. If an exam stays strictly private and tests real tool use under pressure, its risk estimate stays meaningful.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Capability and safety evaluations use held-out private test suites, elicitation fine-tuning, and multi-turn red teaming instead of one-shot public multiple-choice benchmarks.
2. **Why it helps:** Static public tests leak into training data (inflating benign scores via memorization) while weak prompting or refusal masks dangerous capabilities that simple fine-tuning later reveals.
3. **Why that matters:** A safety release decision is only as trustworthy as its lower bound on worst-case capability under realistic adversarial elicitation on genuinely held-out samples.
4. **Simple picture:** Inspecting a car's brakes by driving it 5 mph in an empty parking lot instead of testing emergency stops on a wet highway with a heavy load.
5. **What would disprove it:** If a model scores 14% on a dangerous task under a naive zero-shot prompt but jumps above 70% after 50 fine-tuning steps or tool access, the initial evaluation severely underestimated risk.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Publishing the exact driving-test questions online so students memorize the key without ever practicing highway merging.
- **Where the analogy breaks:** Human drivers cannot be trivially fine-tuned in ten minutes to strip away their safety habits the way open-weight models can.
- **Boundary / counterexample:** No finite private evaluation can prove the absence of all unknown failure modes or future post-release elicitation recipes.
- **Transfer puzzle:** A lab tests a new model on a public cyber-defense benchmark where it scores 15%, concludes it poses low risk, and releases weights. A week later, users add a bash tool and 100 examples and hit 80%. *What failed in the pre-release evaluation, and what guard would have caught it?*
  - *Strong answer:* Identifies under-elicitation and recommends held-out private evaluations combined with tool-assisted and fine-tuned capability elicitation before release.
  - *Common misconception:* Treats a low zero-shot score as an upper bound on what a model can do.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Capability elicitation** (actively testing with tools, scaffolding, and fine-tuning to reveal hidden skills under stress), **Benchmark contamination** (quiz items leaking into training files so scores reflect memory rather than safe habits)
- **Source:** `raw-material/sources/harvard-cs2881-home.html` (SHA-256: `70ad6df9a917fcda…`)
- **What proof does not establish:** Covers evaluation methodology from Harvard CS 2881; no finite eval can prove absence of unknown failure modes.
