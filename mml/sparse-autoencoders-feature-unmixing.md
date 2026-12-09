# Why Sparse Overcomplete Dictionaries Unmix Tangled Activations Into Clean Features

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** mix, wide, few, clean, leftover

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can you untangle a mixed chord of signals back into individual clean ideas?

When many rare ideas are squeezed into a narrow mix, no single wire is clean. Expanding that mix back into a wide list of switches while forcing only a few switches to turn on at once pulls the hidden ideas apart. Checking the leftover error tells you how much real signal was captured. If too few switches are allowed or leftover error stays large, critical work slips past unseen.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Sparse autoencoders project a dense N-dimensional activation vector up into a much wider sparse dictionary (M >> N) trained to reconstruct the activation using only a few active dictionary atoms.
2. **Why it helps:** Enforcing sparsity in an overcomplete basis reverses superposition, pulling apart tangled polysemantic directions into monosemantic human-readable features.
3. **Why that matters:** Unmixing latent directions lets auditors detect and steer specific concepts (like deception or refusal) that are invisible at the single-neuron level.
4. **Simple picture:** Separating a blended orchestra recording back into individual violin, trumpet, and drum tracks by assuming only a few instruments play notes at any split second.
5. **What would disprove it:** If the sparse dictionary has high reconstruction error, important model computation is leaking through the uncaptured residual and the extracted features miss the real mechanism.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Breaking a crowded soup flavor down into a pantry of 500 spices under the rule that any single dish only uses 5 or 6 of them.
- **Where the analogy breaks:** Spices are fixed physical ingredients, whereas sparse dictionary features can split or merge depending on dictionary width and sparsity penalty.
- **Boundary / counterexample:** SAEs are unsupervised dictionaries; feature labels still require causal intervention tests to confirm functional role, and high residual error means computation is missed.
- **Transfer puzzle:** A factory records 10 vibration sensors from 60 different motor bearings, where only 2 bearings ever rattle at once. *How can an overcomplete sparse decomposition isolate which bearing is failing, and what check prevents missed faults?*
  - *Strong answer:* Proposes an overcomplete sparse dictionary (60+ atoms) reconstructing the 10-sensor stream with few active atoms, while monitoring reconstruction residual.
  - *Common misconception:* Thinks a standard orthogonal rotation (like PCA) can recover 60 features from 10 sensors.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Sparse Autoencoder (SAE)** (a wide encoder-decoder that turns a dense mix into a few clean switches), **Reconstruction fidelity** (how small the leftover error is when swapping the sparse switches back into the model)
- **Source:** `raw-material/sources/harvard-cs2881-home.html` (SHA-256: `70ad6df9a917fcda…`)
- **What proof does not establish:** SAEs are unsupervised dictionaries; dictionary atoms can split or merge with width and do not prove causal role without patching.
