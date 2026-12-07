---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Stochastic Transparency[^1]
> An unbiased, sort-free estimator of a front-to-back alpha blend $C = \sum_i c_i\alpha_i\mathcal{T}_i$ ([[Alpha Compositing]], [[3D Gaussian Splatting]]): visit the primitives in any order and accept primitive $i$ with probability $\alpha_i$ if it is nearer than the current pick. The pick $I$ has mass $p_I = \alpha_I\mathcal{T}_I$, the blend's own weight, so $\langle C\rangle = c_I$ is unbiased.

> [!abstract] Proposition (Differentiate the Blend, Then Sample)[^1]
> With $I$ drawn as above and $K$ drawn by the same rule among the primitives behind $I$ ($c_K = 0$ if none is accepted),
> $$
> \begin{align}
> \Big\langle\frac{\partial C}{\partial\alpha_i}\Big\rangle = \frac{c_I - c_K}{\alpha_I}\,\mathbf{1}[I = i]
> \end{align}
> $$
> is unbiased for $\partial C/\partial\alpha_i = \mathcal{T}_i\,(c_i - B_i)$, where $B_i$ is the blend behind $i$.

The derivative carries the forward weight $\alpha_i\mathcal{T}_i$ in front of $(c_i - B_i)/\alpha_i$, so the forward draw importance-samples it exactly: for once the forward sampler is the right sampler. The remainder $B_i$ is itself a blend, which a second draw estimates.

# Properties
- **Against the score form.** Differentiating the sampler instead, $\partial_\alpha C = \mathbb{E}_I[c_I\,\partial_\alpha\log p_I]$ ([[Score Function Gradient Estimator]]), gives $\frac{c_I}{\alpha_I}\mathbf{1}[I = i] - \frac{c_I}{1 - \alpha_i}\mathbf{1}[i \prec I]$, which charges $1/(1 - \alpha_i)$ to every primitive in front of the pick: enormous, and rarely drawn, when a primitive is nearly opaque (about 16× the draws for equal variance in the paper's test).[^1]
- **AD through the draw** returns $\partial_\alpha = 0$ exactly: the acceptance test is a branch and the trace does not move ([[Pathwise Derivative Estimator]]).[^1]
- **Relighting.** Replacing stored colors by reflectance times incident light, with the transmittance to the light estimated by the same draw along a shadow ray, makes splats relightable.[^1]

# Questions
> [!question]- Prove that $\frac{c_I - c_K}{\alpha_I}\mathbf{1}[I = i]$ is unbiased for $\partial C/\partial\alpha_i$.
> The pick is $I = i$ with probability $\alpha_i\mathcal{T}_i$ (all nearer primitives rejected, $i$ accepted). Given $I = i$, the second draw among primitives behind $i$ picks $k$ with probability $\alpha_k\prod_{i\prec u\prec k}(1 - \alpha_u)$, so $\mathbb{E}[c_K \mid I = i] = B_i$. Hence the expectation is $\alpha_i\mathcal{T}_i\cdot\frac{c_i - B_i}{\alpha_i} = \mathcal{T}_i(c_i - B_i)$. This equals $\partial C/\partial\alpha_i$: the terms of $C$ that involve $\alpha_i$ are $c_i\alpha_i\mathcal{T}_i$ and, for each $k \succ i$, a factor $(1 - \alpha_i)$ inside $\mathcal{T}_k$, whose derivatives sum to $\mathcal{T}_i(c_i - B_i)$.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L16: Representations and the Estimators Hiding Inside Them (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Enderton et al. (2010), *Stochastic Transparency*; Xu et al. (2026), *Stochastic Ray Tracing for the Reconstruction of 3D Gaussian Splatting*, CVPR.
