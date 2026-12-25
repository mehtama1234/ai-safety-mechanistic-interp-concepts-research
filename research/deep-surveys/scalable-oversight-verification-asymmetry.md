# Adversarial Debate Scales Human Oversight Only While Refutation Beats Persuasion Bias

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `scalable-oversight-verification-asymmetry`  
> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/scalable-oversight-verification-asymmetry.json` (`id: course_concept:safety-scalable-oversight`, `fundamental_limit: information`)  
> - `labs/lab06_scalable_oversight_verification_asymmetry.py`  

**Why can a human judge reliably grade an assistant that knows more about a complex topic than the judge does, and when does that oversight break?**

The local course synthesis (`analysis/why-ladder/scalable-oversight-verification-asymmetry.json`) explains this through **prover-verifier asymmetry**:
- **What changed:** Scalable oversight protocols (debate, recursive decomposition, prover-verifier games) force strong models to expose short checkable sub-claims or critique each other for a weaker human judge.
- **Why it helps:** When finding a flaw is easier than producing the whole solution from scratch, adversarial critique surfaces hidden errors that a weak judge would never spot alone.
- **Fundamental limit (`information`):** As AI tasks surpass human speed and domain depth, naive human reading of long outputs breaks down unless verification scales faster than generation.

## 1. Deterministic Verification Evidence (`labs/lab06_scalable_oversight_verification_asymmetry.py`)
In `labs/lab06_scalable_oversight_verification_asymmetry.py` (`600` deterministic trials):
- **Direct judging vs. debate:** On a `40`-step solution, a direct weak judge reading all steps achieves only `0.6533` accuracy because noise accumulates across steps. Adversarial debate isolates a single checkable step, achieving `1.0` accuracy when persuasion bias is `0.0` (`0.9633` at `0.4` bias).
- **Persuasion crossover failure-boundary:** Sweeping liar persuasion bias from `0.0` to `1.2` reveals a sharp crossover at **persuasion bias `0.80`**, where debate accuracy drops to `0.5633` (worse than direct judging) and collapses to `0.07` at `1.2` bias.

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), *Oversight, alignment, and evaluation* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** Covers theoretical and empirical oversight protocols; real-world persuasion gaps remain an open research problem.
- **Disproof condition:** If convincing rhetoric is easier to generate than refutation on a given topic, adversarial debate rewards the more persuasive liar instead of the truthful side.
