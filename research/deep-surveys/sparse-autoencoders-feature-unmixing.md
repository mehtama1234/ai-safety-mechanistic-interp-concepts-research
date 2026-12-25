# Sparse Autoencoders Untangle Mixed Activations Into Individual Readable Features

> **Repository:** `ai-safety-mechanistic-interp-concepts-research`  
> **Topic Slug:** `sparse-autoencoders-feature-unmixing`  
> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Primary Local Sources:**  
> - `raw-material/sources/harvard-cs2881-home.html` (`sha256: 70ad6df9a917fcdafbd83415bb8379d9cf73648697a418371d724af3c116ffec`, `selected_sections_read`)  
> - `analysis/why-ladder/sparse-autoencoders-feature-unmixing.json`  
> - `experiments/run_all.py`  

**Why can an auditor not read concepts directly from single neurons, and how can an overcomplete sparse dictionary untangle a dense activation vector back into individual human-readable features?**

The local course synthesis (`analysis/why-ladder/sparse-autoencoders-feature-unmixing.json`) frames **Sparse Autoencoders (SAEs)** as the inverse operation to superposition:
- **What changed:** SAEs project a dense `N`-dimensional activation vector up into a much wider overcomplete dictionary (`M >> N`) trained to reconstruct the original activation using only a few active dictionary elements per input.
- **Why it helps:** Enforcing sparsity in an overcomplete basis reverses superposition, pulling apart tangled polysemantic directions into monosemantic, human-readable features.
- **Fundamental limit (`information`):** Unmixing latent directions lets auditors detect and steer specific concepts (such as deception or refusal) that are invisible at the single-neuron level, subject to reconstruction fidelity.

## 1. Mechanism & Diagnostic Boundaries
- **Encoder-Decoder Dictionary:** An overcomplete dictionary (`M >> N`) encodes activations into sparse codes and decodes them back to `R^N`. In `lab02_sparse_autoencoders_feature_unmixing` (`activation_dim_n = 16`, `dictionary_width_m = 32`, `ortho_basis_limit = 16`), sparse recovery reaches `0.8733` with mean residual error `0.00636`.
- **Reconstruction Residual Check:** If the sparse dictionary has high reconstruction error, important model computation is leaking through the uncaptured residual and the extracted features miss the real mechanism.
- **Feature Splitting Limit:** Unlike fixed physical parts, sparse dictionary features are learned and can split or merge depending on dictionary width and sparsity penalty.

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** Harvard CS 2881R (Fall 2026, Boaz Barak), Lecture on *AI Interpretability & Model Welfare* (`raw-material/sources/harvard-cs2881-home.html`).
- **Scope & boundaries:** SAEs are unsupervised dictionaries; finding a correlated dictionary feature does not by itself prove causal function without downstream intervention tests.
- **Disproof condition:** High reconstruction error or failure to preserve model outputs when substituting the SAE reconstruction back into the forward pass falsifies claims that the dictionary captures the active computation.
