# Why Models Pack More Features Than Neurons Using Almost-Orthogonal Directions

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:safety-superposition-polysemanticity`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/harvard-cs2881-home.html`
- **SHA-256:** `70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Superposition analysis explains why individual neurons fire for unrelated concepts: models pack M >> N sparse features as nearly perpendicular directions in N-dimensional activation space.
2. **Why it helps:** When features are rarely active at the same time, packing extra nearly perpendicular directions represents far more concepts with tiny cross-talk that nonlinearities filter out.
3. **Why that matters (`information` limit):** Inspecting single neurons one by one fails to reveal clean concepts because true concepts live along shared directions across many neurons.
4. **Simple picture:** Assigning five rare radio clubs to share three overlapping frequencies because almost never do two clubs broadcast at the exact same minute.
5. **Disproof test:** If all M features fire densely at the same time, cross-talk interference destroys reconstruction and forces the model back to at most N orthogonal features.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `room`, `rare`, `share`, `clash`, `angle`
- **Question & purpose:** Why does a single neuron often light up for both cat ears and French verbs instead of one clean idea?
- **Plain answer:** A model tracks far more ideas than it has room for separate wires. Because most ideas are rare and almost never happen together, the model lets them share wires along nearly right-angle directions. That packing causes tiny clash noise that a cutoff easily cleans up, so each wire looks mixed.
- **Answer-changing condition:** If many ideas happen at the exact same moment, sharing wires creates heavy clash and forces the model to dedicate separate wires.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Booking ten rarely used student clubs into three seminar rooms because two clubs almost never meet on the same evening.
- **What the analogy does NOT preserve:** Clubs never overlap smoothly in linear combinations, whereas neural features add linearly as vectors and rely on a nonlinear threshold to suppress small cross-talk.
- **Unfamiliar transfer puzzle:** An audio engineer tries to store 200 sparse alarm tones inside 40 sensor channels. Why can almost-perpendicular tone vectors work when only 2 alarms ever sound at once, and what breaks if 50 alarms fire together?
- **Same mechanism:** High-dimensional near-orthogonality allows compressed superposition of sparse signals until simultaneous density overwhelms interference.

### Transfer Rubric

- **Strong:** Explains sparse near-orthogonal packing in 40D space (Johnson-Lindenstrauss geometry) and predicts interference collapse when 50 alarms sound simultaneously.
- **Partial:** Says 200 tones can share 40 channels when rare without explaining near-orthogonal directions or dense interference.
- **Misconception:** Assumes each channel can carry at most one single alarm tone.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Superposition** | Packing more sparse features than dimensions by assigning them nearly perpendicular directions. |
| **Polysemantic neuron** | A single basis coordinate that responds to multiple unrelated concepts because true features sit at tilted angles. |

### Evidence Boundaries

- **Boundaries:** Covers sparse superposition geometry; exact feature counts in frontier models remain empirically estimated.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/harvard-cs2881-home.html: Mechanistic interpretability and representation structure
