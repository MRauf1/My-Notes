---
tags:
  - computer_science
  - numerical_analysis
---

# Definition

> [!info] Definition 1 (Inverse Problem)[^1]
> For a given problem, the inverse problem is to determine what input would yield a given output.

# Properties
- The [[Relative Condition Number]] of the inverse problem is the reciprocal of that of the original problem, so if the condition number is near $1$, both the problem and its inverse are well-conditioned; if it is much larger or smaller than $1$, then either the problem or its inverse, respectively, is ill-conditioned.
- Recovering a scene $\ell_w$ from a camera's sensor measurements $\ell_s$ in the [[Camera as Linear System|linear camera model]] $\ell_s = \mathbf{A}\ell_w$ is an inverse problem, addressed by [[Regularized Image Reconstruction]] when $\mathbf{A}$ is not directly invertible.
- When the inverse problem is ill-posed (many inputs yield the same output), more observations of the same kind cannot resolve the ambiguity, so a prior is necessary; modern approaches use large learned generative priors with an exact forward model ([[Priors in Light of the Bitter Lesson]]).
- [[Computer Vision]] is the inverse problem of image formation, with physics and graphics ([[Rendering]]) supplying the forward model. The data underdetermine the unknowns, so they are disambiguated by physics-based models, probabilistic models, or learning from examples.[^2] Stereo, optical flow, shape-from-X, and edge detection were unified in the 1980s as variational problems made [[Well-Posed Problem|well-posed]] by [[Regularization]] (Poggio, Torre & Koch 1985), or equivalently as discrete Markov random fields solved by global optimization such as simulated annealing (Geman & Geman 1984). The two views are the same MAP problem: energy = negative log-posterior.[^2]
- Its probabilistic formulation is the [[Bayesian Inverse Problem]].

[^1]: [Scientific Computing](zotero://open-pdf/library/items/EP5UUXW5?page=35)
[^2]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=29&annotation=MZQ6I7GQ); [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=41&annotation=MDZKUNM5)
