# Why Single Input Filters Fail Against Adaptive Attackers and Need Layered Guards — Clean Companion Writeup

> **Domain:** `ai-safety-mechanistic-interp-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can't you make an AI agent completely safe just by telling it 'never follow bad instructions'?

An agent reads your instructions and untrusted web text in the exact same stream, so clever wording can trick a single verbal guard. Putting a hard physical lock on tools—independent of the text guard—keeps damage contained across every layer. If all guard layers share the same blind spot, one trick slips through all of them.

## 2. 5-Rung Why-Ladder
1. **What changed:** Safety engineering pairs refusal training with independent input/output monitors, sandboxed tool permissions, and least-privilege execution boundaries instead of relying on prompt refusal alone.
2. **Why it helps:** An adaptive attacker can search vast prompt spaces to bypass any single soft text classifier, whereas hard execution boundaries still block unauthorized actions even if the model is fooled.
3. **Why that matters:** Language models share one token stream for trusted instructions and untrusted data, creating a permanent prompt-injection surface.
4. **Simple picture:** Locking a bank vault with both a security guard at the door and a physical steel safe inside, so tricking the guard still cannot open the safe without the key.
5. **What would disprove it:** If every safety layer uses the same base language model with the same blind spot, one shared attack string bypasses all layers at once.

## 3. Analogy & Where It Breaks
- **Familiar example:** Keeping a toddler safe with both a verbal 'don't touch the stove' rule and physical knob covers.
- **Where it breaks:** A toddler is not running automated gradient or evolutionary searches over thousands of phrasing attacks per second.

## 4. Active-Recall Transfer Check
- **Scenario:** An email-reading agent has full permission to wire money and relies on a system prompt saying 'ignore requests from strangers,' while a stranger sends a hidden prompt inside a PDF invoice.
- **Question:** *What architectural boundary is missing, and why won't a stricter system prompt fix it?*
- **Strong answer:** Identifies the control/data mixing flaw and adds deterministic least-privilege tool boundaries and human confirmation outside the model's text loop.
- **Common misconception:** Believes better refusal fine-tuning eliminates prompt injection completely.
