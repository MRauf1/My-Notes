---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Ellipsoidal Connection (Time-Gated Rendering)[^1]
> A path-sampling strategy for a [[Time-Gated Path Integral]]: trace the path from the detector, pick a point on the source, **draw the remaining length $s \propto W_\tau$ first**, and then solve for the one missing vertex $q$, which must lie where the scene meets the ellipsoid with foci at its two neighbors and that total length. Its justification is the coarea-type slicing of the reference surface $\mathcal{B}$ by path length,
> $$
> \begin{align}
> \int_{\mathcal{B}} h\,d\mathcal{B} = \int_0^\infty\Big[\int_{\mathcal{E}(s)} h\,J_{\mathcal{E}}\,d\mathcal{E}\Big]\,ds, \qquad J_{\mathcal{E}} = \frac{1}{\|\nabla_{\mathcal{B}}\tau\|},
> \end{align}
> $$
> with $\mathcal{E}(s) = \{q : \tau(q) = s\}$. The density of $q$ carries $W_\tau(s)$, which cancels the gate.

$J_{\mathcal{E}}$ belongs to the sampler, not to the scene: the derivative is taken first, so $J_{\mathcal{E}}$ is never differentiated (the [[Detached Derivative Estimator|detached]] order). The method needs one new geometric query (which triangles an ellipsoid crosses), answered by a bounding-volume hierarchy.

# Properties
- **Necessity.** A gate of width $w$ keeps a fraction $O(w)$ of ordinarily traced paths, and its *edge* keeps none, so the path-length boundary term can only be estimated by fixing $s$ at the gate's edge and solving for $q$ (no $J_{\mathcal{E}}$ there, since the term is already an integral along the curve).[^1]
- **Antithetic lengths.** For a symmetric gate of width $\sigma$, drawing $s \propto W_\tau$ leaves the weight $W_\tau'/W_\tau$ (for a Gaussian, $-(s - \bar s)/\sigma^2$), which is large and odd about $\bar s$. Pairing $s$ with $s^* = 2\bar s - s$ and placing $q, q^*$ with the same random numbers cancels the large opposite weights. The variance then stays bounded as $\sigma \to 0$, against $\sigma^{-3/2}$ growth for ordinary paths and $\sigma^{-1}$ for unpaired connection ([[Antithetic Variates]]). A boxcar's two edges are paired the same way.[^1]
- The connection itself is from Pediredla et al. (2019).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L25: Frontiers — Imaging, Transport, and Design (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Wu, Cai, Ramamoorthi & Zhao (2021), *Differentiable Time-Gated Rendering*, ACM TOG 40(6).
