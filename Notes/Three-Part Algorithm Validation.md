---
tags:
  - computer_science
  - computer_vision
---

# Definition
> [!info] Three-Part Algorithm Validation[^1]
> Validate an algorithm in three stages:
> 1. **Clean synthetic data**, where the exact answer is known, to verify correctness.
> 2. **Synthetic data with added noise**, measuring how performance degrades as a function of the noise level.
> 3. **Real-world data** from a wide variety of sources, to test robustness to inputs that violate the model's simplifying assumptions.

Each stage removes one idealization. Stage 1 isolates implementation errors from modeling errors, stage 2 measures noise sensitivity under a correct model, and stage 3 measures model mismatch.

# Properties
- Synthetic data verifies correctness and noise sensitivity; real data should be typical of how the system will be used.[^2]
- In inverse-problem terms ([[Inverse Problem]]): stage 1 checks the inversion on  = F(\theta)$, stage 2 on  = F(\theta) + \varepsilon$, and stage 3 on data whose true forward model is not $.
- Part of the [[Computer Vision Problem-Solving Approaches|engineering and data-driven approaches]].

[^1]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=9&annotation=B8WLRJJE)
[^2]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=34&annotation=8FG3B6NY)
