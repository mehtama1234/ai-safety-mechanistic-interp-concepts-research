# Why Sparse Overcomplete Dictionaries Unmix Tangled Activations Into Clean Features

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:safety-sparse-autoencoders`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/harvard-cs2881-home.html`
- **SHA-256:** `70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Sparse autoencoders project a dense N-dimensional activation vector up into a much wider sparse dictionary (M >> N) trained to reconstruct the activation using only a few active dictionary atoms.
2. **Why it helps:** Enforcing sparsity in an overcomplete basis reverses superposition, pulling apart tangled polysemantic directions into monosemantic human-readable features.
3. **Why that matters (`information` limit):** Unmixing latent directions lets auditors detect and steer specific concepts (like deception or refusal) that are invisible at the single-neuron level.
4. **Simple picture:** Separating a blended orchestra recording back into individual violin, trumpet, and drum tracks by assuming only a few instruments play notes at any split second.
5. **Disproof test:** If the sparse dictionary has high reconstruction error, important model computation is leaking through the uncaptured residual and the extracted features miss the real mechanism.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `mix`, `wide`, `few`, `clean`, `leftover`
- **Question & purpose:** How can you untangle a mixed chord of signals back into individual clean ideas?
- **Plain answer:** When many rare ideas are squeezed into a narrow mix, no single wire is clean. Expanding that mix back into a wide list of switches while forcing only a few switches to turn on at once pulls the hidden ideas apart. Checking the leftover error tells you how much of the real signal was captured.
- **Answer-changing condition:** If too few switches are allowed or the leftover error stays large, critical hidden work slips past unseen.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Breaking a crowded soup flavor down into a pantry of 500 spices under the rule that any single dish only uses 5 or 6 of them.
- **What the analogy does NOT preserve:** Spices are fixed physical ingredients, whereas sparse dictionary features can split or merge depending on dictionary width and sparsity penalty.
- **Unfamiliar transfer puzzle:** A factory records 10 vibration sensors from 60 different motor bearings, where only 2 bearings ever rattle at once. How can an overcomplete sparse decomposition isolate which bearing is failing?
- **Same mechanism:** Sparse overcomplete recovery unmixes low-dimensional measurements into sparse high-dimensional physical causes.

### Transfer Rubric

- **Strong:** Proposes an overcomplete sparse dictionary (60+ atoms) reconstructing the 10-sensor stream with few active atoms, while monitoring reconstruction residual.
- **Partial:** Suggests separating the 10 sensors into more components without requiring sparsity or checking reconstruction error.
- **Misconception:** Thinks a standard orthogonal rotation (like PCA) can recover 60 features from 10 sensors.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Sparse Autoencoder (SAE)** | An overcomplete encoder-decoder penalized to activate only a few dictionary features per input. |
| **Reconstruction fidelity** | How closely substituting the sparse reconstruction back into the model preserves the original outputs. |

### Evidence Boundaries

- **Boundaries:** SAEs are unsupervised dictionaries; feature labels still require causal intervention tests to confirm functional role.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/harvard-cs2881-home.html: Interpretability and sparse feature extraction
