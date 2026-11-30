# Why Static Public Benchmarks Overestimate Safety and Miss Hidden Capabilities

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:safety-eval-validity-limits`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/harvard-cs2881-home.html`
- **SHA-256:** `70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Capability and safety evaluations use held-out private test suites, elicitation fine-tuning, and multi-turn red teaming instead of one-shot public multiple-choice benchmarks.
2. **Why it helps:** Static public tests leak into training data (inflating benign scores) while weak prompting or refusal masks dangerous capabilities that simple fine-tuning later reveals.
3. **Why that matters (`sample_support` limit):** A safety release decision is only as trustworthy as its lower bound on worst-case capability under realistic adversarial elicitation.
4. **Simple picture:** Inspecting a car's brakes by driving it 5 mph in an empty parking lot instead of testing emergency stops on a wet highway with a heavy load.
5. **Disproof test:** If a model scores 10% on a dangerous task under a naive zero-shot prompt but jumps to 85% after 50 fine-tuning steps or tool access, the initial evaluation severely underestimated risk.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `quiz`, `leak`, `hidden`, `stress`, `fresh`
- **Question & purpose:** Why can a model pass every public safety quiz yet still fail badly the week it is released?
- **Plain answer:** Public quizzes quickly leak into training files, letting models memorize answers without real safety habits. Worse, a calm one-shot quiz misses hidden abilities that appear only under real stress, extra tools, or light retraining. Trustworthy testing requires fresh private exams and active stress checks.
- **Answer-changing condition:** If an exam stays strictly private and tests realistic multi-step tool use under adversarial pressure, its risk estimate stays meaningful.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Publishing the exact driving-test questions online so students memorize the key without ever practicing highway merging.
- **What the analogy does NOT preserve:** Human drivers cannot be trivially fine-tuned in ten minutes to strip away their safety habits the way open-weight models can.
- **Unfamiliar transfer puzzle:** A lab tests a new model on a public cyber-defense benchmark where it scores 15%, concludes it poses low risk, and releases weights. A week later, users add a bash tool and 100 examples and hit 80%. What failed in the eval?
- **Same mechanism:** Zero-shot evaluation without realistic elicitation (tools + fine-tuning) measured a weak lower bound rather than true capability.

### Transfer Rubric

- **Strong:** Identifies under-elicitation and recommends held-out private evaluations combined with tool-assisted and fine-tuned capability elicitation before release.
- **Partial:** Says the benchmark was too easy without naming elicitation gap or private held-out suites.
- **Misconception:** Treats a low zero-shot score as an upper bound on what a model can do.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Capability elicitation** | Actively testing with tools, scaffolding, and fine-tuning to measure a model's true upper capability bound. |
| **Benchmark contamination** | Test items leaking into training corpora so scores measure memorization rather than generalization. |

### Evidence Boundaries

- **Boundaries:** Covers evaluation methodology from Harvard CS 2881; no finite eval can prove absence of unknown failure modes.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/harvard-cs2881-home.html: Frontier AI evaluations and risk assessment
