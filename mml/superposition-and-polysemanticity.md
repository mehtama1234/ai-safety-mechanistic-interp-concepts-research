# Why Models Pack More Features Than Neurons Using Almost-Orthogonal Directions

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** room, rare, share, clash, angle

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does a single neuron often light up for both cat ears and French verbs instead of one clean idea?

A model tracks far more ideas than it has room for separate wires. Because most ideas are rare and almost never happen together, the model lets them share wires along nearly right-angle directions. That packing causes tiny clash noise that a cutoff easily cleans up, so each wire looks mixed. If many ideas happen at once, sharing wires creates heavy clash and forces separate wires.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Superposition analysis explains why individual neurons fire for unrelated concepts: models pack M >> N sparse features as nearly perpendicular directions in N-dimensional activation space.
2. **Why it helps:** When features are rarely active at the same time, packing extra nearly perpendicular directions represents far more concepts with tiny cross-talk that nonlinearities filter out.
3. **Why that matters:** Inspecting single neurons one by one fails to reveal clean concepts because true concepts live along shared directions across many neurons.
4. **Simple picture:** Assigning five rare radio clubs to share three overlapping frequencies because almost never do two clubs broadcast at the exact same minute.
5. **What would disprove it:** If all M features fire densely at the same time, cross-talk interference destroys reconstruction and forces the model back to at most N orthogonal features.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Booking ten rarely used student clubs into three seminar rooms because two clubs almost never meet on the same evening.
- **Where the analogy breaks:** Clubs never overlap smoothly in linear combinations, whereas neural features add linearly as vectors and rely on a nonlinear threshold to suppress small cross-talk.
- **Boundary / counterexample:** If features fire densely at the same time, cross-talk interference overwhelms the threshold and collapses capacity back to N orthogonal directions.
- **Transfer puzzle:** An audio engineer tries to store 200 sparse alarm tones inside 40 sensor channels where only 2 alarms ever sound at once. *Why can almost-perpendicular tone vectors work when 2 alarms sound, and what breaks if 50 alarms fire together?*
  - *Strong answer:* Explains sparse near-orthogonal packing in 40D space and predicts interference collapse when 50 alarms sound simultaneously.
  - *Common misconception:* Assumes each channel can carry at most one single alarm tone.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Superposition** (packing more rare ideas than there is room for separate wires by using nearly right-angle directions), **Polysemantic neuron** (a single wire that looks mixed because several shared ideas tilt across it)
- **Source:** `raw-material/sources/harvard-cs2881-home.html` (SHA-256: `70ad6df9a917fcda…`)
- **What proof does not establish:** Covers sparse superposition geometry; exact feature counts and sparsity levels in frontier models remain empirically estimated.
