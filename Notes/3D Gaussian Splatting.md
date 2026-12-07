---
tags:
  - computer_science
  - computer_vision
---

# Definition
> [!info] 3D Gaussian Splatting[^1]
> A scene represented as a cloud of 3D Gaussians, each with a center, a covariance, an opacity $o_i$ and a stored color $c_i$. A ray meets Gaussian $i$ with $\alpha_i = o_i\,G_i(x_i)$ at its point of closest approach, and the pixel is the front-to-back blend in depth order:
> $$
> \begin{align}
> C = \sum_i c_i\,\alpha_i\,\mathcal{T}_i, \qquad \mathcal{T}_i = \prod_{j \prec i}(1 - \alpha_j).
> \end{align}
> $$
> Its derivatives at a fixed order are
> $$
> \begin{align}
> \frac{\partial C}{\partial c_i} = \alpha_i\mathcal{T}_i, \qquad \frac{\partial C}{\partial\alpha_i} = \mathcal{T}_i\Big(c_i - \underbrace{\sum_{k\succ i}c_k\,\alpha_k\prod_{i\prec u\prec k}(1 - \alpha_u)}_{\text{the blend behind } i}\Big).
> \end{align}
> $$

# Properties
- **What it estimates.** The blend is the emission-only transfer integral $\int\mathcal{T}\mu_t c\,dt$ with one slab per primitive: exact if no Gaussians overlap along the ray, biased otherwise. NeRF ray-marches the same integral through a density field (bias $O(1/N)$, differentiated exactly).[^1]
- **Where the discontinuity went.** At a fixed order every primitive is smooth in its parameters, so AD is right, which is what splats buy. But the order is a discrete choice: two Gaussians swap under a small camera move and the image *pops*. The discontinuity set is hidden in the sort, where a fixed-order derivative never sees it: the exact gradient of an approximate model.[^1]
- **What is given up.** Color is stored, not reflected: a shadow is a dark emitter, and nothing can be relit until rays are traced to the light.[^1]
- **Sort-free gradients.** [[Stochastic Transparency]] estimates the blend and its derivative without sorting.[^1]
- Topology is free (clone, split and prune heuristics read gradient magnitudes).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L16: Representations and the Estimators Hiding Inside Them (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Kerbl, Kopanas, Leimkühler & Drettakis (2023), *3D Gaussian Splatting for Real-Time Radiance Field Rendering*, ACM TOG 42(4).
