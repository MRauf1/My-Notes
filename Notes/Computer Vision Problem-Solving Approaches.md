---
tags:
  - computer_science
  - computer_vision
---

# Definition
> [!info] Four Approaches to Computer Vision Problems[^1]
> - **Scientific**: build detailed models of the image formation process (scene, light transport, atmosphere, sensor noise) and develop mathematical techniques to invert them, making simplifying assumptions where needed for tractability.
> - **Statistical**: use probabilistic models for the prior on the unknowns and for the noisy measurement process, then infer the best estimates and quantify their uncertainty.
> - **Engineering**: develop techniques that are simple to describe and implement and known to work in practice, and test their limitations, failure modes, and computational cost.
> - **Data-driven**: collect representative test data (ideally with ground truth) and use it to tune or learn model parameters, or at least to validate and quantify performance.

# Properties
- The scientific and statistical approaches meet: the inference algorithms of the statistical approach are closely related to the optimization techniques that invert the image formation model, e.g. a negative log-posterior is a data term plus a regularizer ([[Inverse Problem (Analysis by Synthesis)]], [[Maximum a Posteriori Learning|MAP estimation]]).[^1]
- Statistical approaches give proven inference techniques for the best answer (or a distribution of answers) and its uncertainty.[^2]
- Algorithms must be robust to noise and to deviation from the model, and efficient in time and space. Bayesian techniques supply robustness; efficient search, minimization, and linear-system solvers supply efficiency.[^2]
- Validation: [[Three-Part Algorithm Validation]]. Data-driven methods additionally need representative, unbiased training data in sufficient quantity.[^3]
- All four address [[Computer Vision]] as an [[Inverse Problem]].

[^1]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=8&annotation=INHEECGX)
[^2]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=36&annotation=5BNSCQMJ); [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=36&annotation=QQVQDZ3D)
[^3]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=34&annotation=8FG3B6NY)
