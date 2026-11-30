# Why Single Input Filters Fail Against Adaptive Attackers and Need Layered Guards

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:safety-adversarial-defense-in-depth`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/harvard-cs2881-home.html`
- **SHA-256:** `70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Safety engineering pairs refusal training with independent input/output monitors, sandboxed tool permissions, and least-privilege execution boundaries instead of relying on prompt refusal alone.
2. **Why it helps:** An adaptive attacker can search vast prompt spaces to bypass any single soft text classifier, whereas hard execution boundaries still block unauthorized actions even if the model is fooled.
3. **Why that matters (`boundary_constraint` limit):** Language models share one token stream for trusted instructions and untrusted data, creating a permanent prompt-injection surface.
4. **Simple picture:** Locking a bank vault with both a security guard at the door and a physical steel safe inside, so tricking the guard still cannot open the safe without the key.
5. **Disproof test:** If every safety layer uses the same base language model with the same blind spot, one shared attack string bypasses all layers at once.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `guard`, `stream`, `trick`, `lock`, `layer`
- **Question & purpose:** Why can't you make an AI agent completely safe just by telling it 'never follow bad instructions'?
- **Plain answer:** An agent reads your instructions and untrusted web text in the exact same stream, so clever wording can trick a single verbal guard. Relying on one polite rule fails against a persistent attacker who tries thousands of phrasings. Putting a hard physical lock on tools—independent of the text guard—keeps damage contained across every layer.
- **Answer-changing condition:** If all your guard layers share the exact same blind spot, one trick slips straight through all of them.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Keeping a toddler safe with both a verbal 'don't touch the stove' rule and physical knob covers.
- **What the analogy does NOT preserve:** A toddler is not running automated gradient or evolutionary searches over thousands of phrasing attacks per second.
- **Unfamiliar transfer puzzle:** An email-reading agent has full permission to wire money and relies on a system prompt saying 'ignore requests from strangers.' A stranger sends a hidden prompt inside a PDF invoice. What architectural boundary is missing?
- **Same mechanism:** Trusted control and untrusted data share one stream; a hard deterministic permission lock (human approval or read-only scope) must sit outside the model.

### Transfer Rubric

- **Strong:** Identifies the control/data mixing flaw and adds deterministic least-privilege tool boundaries and human confirmation outside the model's text loop.
- **Partial:** Suggests strengthening the system prompt or adding a second LLM filter without adding hard execution boundaries.
- **Misconception:** Believes better refusal fine-tuning eliminates prompt injection completely.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Prompt injection** | Untrusted data hijacking model behavior because instructions and data share one token stream. |
| **Defense in depth (least privilege)** | Enforcing independent deterministic capability boundaries outside the model so a fooled model cannot cause severe harm. |

### Evidence Boundaries

- **Boundaries:** Covers adversarial security principles from Harvard CS 2881; assumes deterministic sandboxes are correctly isolated.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/harvard-cs2881-home.html: Robustness, jailbreaks, and AI security
