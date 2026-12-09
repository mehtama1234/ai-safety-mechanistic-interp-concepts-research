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
