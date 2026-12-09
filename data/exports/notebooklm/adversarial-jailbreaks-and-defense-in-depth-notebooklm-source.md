# ai-safety-mechanistic-interp-concepts-research — Why Single Input Filters Fail Against Adaptive Attackers and Need Layered Guards

# Deep Survey: Adversarial Jailbreaks and Defense in Depth

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `adversarial-jailbreaks-and-defense-in-depth`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/adversarial-jailbreaks-and-defense-in-depth.json`  
> - `experiments/run_all.py` (`exp_defense_in_depth`)  

## 1. Core Question & First-Principles Mechanism
Why does telling an AI agent "never follow bad instructions" fail against persistent attackers, and what architectural boundary actually contains harm?

The local course synthesis (`analysis/why-ladder/adversarial-jailbreaks-and-defense-in-depth.json`) explains **defense in depth**:
- **What changed:** Safety engineering pairs refusal training with independent input/output monitors, sandboxed tool permissions, and least-privilege execution boundaries instead of relying on prompt refusal alone.
- **Why it helps:** An adaptive attacker can search vast prompt spaces to bypass any single soft text classifier, whereas hard execution boundaries still block unauthorized actions even when the model is fooled.
- **Fundamental limit (`boundary_constraint`):** Language models share one token stream for trusted instructions and untrusted external data, creating a permanent prompt-injection surface that cannot be eliminated inside the text loop alone.

## 2. Deterministic Verification Evidence (`experiments/run_all.py`)
In `experiments/run_all.py` (`exp_defense_in_depth`):
- A single soft text guard with a `20%` bypass rate leaves `20%` unauthorized action rate.
- Adding an independent second monitor reduces the joint bypass rate to `4%` (`0.20 * 0.20`), assuming independence.
- Enforcing a hard deterministic capability/permission lock outside the model drops unauthorized tool execution to `0%`.

## 3. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), Lectures on *Cyber Capabilities* and *AI Security / Model Policies* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Assumes deterministic sandboxes and least-privilege boundaries are correctly isolated outside the model's token loop.
- **Disproof condition:** If every safety layer uses the same base language model with the same blind spot, one shared attack string bypasses all layers at once rather than multiplying independent failure probabilities.

---

# Why Single Input Filters Fail Against Adaptive Attackers and Need Layered Guards

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** guard, stream, trick, lock, layer

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can't you make an AI agent completely safe just by telling it 'never follow bad instructions'?

An agent reads your instructions and untrusted web text in the exact same stream, so clever wording can trick a single verbal guard. Putting a hard physical lock on tools—independent of the text guard—keeps damage contained across every layer. If all guard layers share the same blind spot, one trick slips through all of them.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Safety engineering pairs refusal training with independent input/output monitors, sandboxed tool permissions, and least-privilege execution boundaries instead of relying on prompt refusal alone.
2. **Why it helps:** An adaptive attacker can search vast prompt spaces to bypass any single soft text classifier, whereas hard execution boundaries still block unauthorized actions even if the model is fooled.
3. **Why that matters:** Language models share one token stream for trusted instructions and untrusted data, creating a permanent prompt-injection surface.
4. **Simple picture:** Locking a bank vault with both a security guard at the door and a physical steel safe inside, so tricking the guard still cannot open the safe without the key.
5. **What would disprove it:** If every safety layer uses the same base language model with the same blind spot, one shared attack string bypasses all layers at once.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Keeping a toddler safe with both a verbal 'don't touch the stove' rule and physical knob covers.
- **Where the analogy breaks:** A toddler is not running automated gradient or evolutionary searches over thousands of phrasing attacks per second.
- **Boundary / counterexample:** Assumes deterministic sandboxes are correctly isolated and that stacked monitors do not share the exact same base-model blind spot.
- **Transfer puzzle:** An email-reading agent has full permission to wire money and relies on a system prompt saying 'ignore requests from strangers,' while a stranger sends a hidden prompt inside a PDF invoice. *What architectural boundary is missing, and why won't a stricter system prompt fix it?*
  - *Strong answer:* Identifies the control/data mixing flaw and adds deterministic least-privilege tool boundaries and human confirmation outside the model's text loop.
  - *Common misconception:* Believes better refusal fine-tuning eliminates prompt injection completely.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Prompt injection** (untrusted text in the shared token stream tricking the model's soft guard), **Defense in depth** (stacking independent layers plus a hard external lock so one trick cannot cause harm)
- **Source:** `raw-material/sources/harvard-cs2881-home.html` (SHA-256: `70ad6df9a917fcda…`)
- **What proof does not establish:** Covers adversarial security principles from Harvard CS 2881; assumes deterministic sandboxes are correctly isolated.
