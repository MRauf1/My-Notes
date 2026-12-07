---
tags:
  - mathematics
  - optimization
---

# Definition
> [!info] Laplacian Preconditioning (Large Steps)[^1]
> For parameters on a graph (mesh vertices, texels) with uniform [[Graph Laplacian Matrix|Laplacian]] $L$, $(Lx)_i = \sum_{j\sim i}(x_i - x_j)$, reparameterize $u = (I + \lambda L)x \equiv Mx$ and descend in $u$:
> $$
> \begin{align}
> \nabla_u\mathcal{L} = M^{-1}\nabla_x\mathcal{L}, \qquad x \leftarrow x - \eta\,M^{-2}\,\nabla_x\mathcal{L}.
> \end{align}
> $$
> This is steepest descent in the norm $\|\delta\|_M = \|\delta + \lambda L\delta\|$: minimizing $\nabla\mathcal{L}^\top\delta + \frac{1}{2\eta}\|M\delta\|^2$ gives $\delta = -\eta M^{-2}\nabla\mathcal{L}$, so smooth steps are cheap and rough steps expensive.

Nothing is added to the objective: $M$ is invertible, so $\nabla_u\mathcal{L} = 0 \iff \nabla_x\mathcal{L} = 0$, and the fixed points are the data's. What changes is the path, which is smooth at every step: the prior lives in the metric, not in the loss.

# Properties
- **Why plain steps fold.** Mesh gradients are local and uneven (an outline vertex gets the boundary term, its neighbor nothing), so a plain step moves neighbors independently and flips triangles.[^1]
- **Against a Laplacian penalty.** Adding $\lambda\|Lx\|^2$ moves the minimizer, and its gradient step is a Jacobi-like iteration that spreads information two rings per step. On a closed polygon it is stable only for $\eta < 1/(16\lambda)$, since the largest eigenvalue of $L$ is $4$, so a weight large enough to smooth leaves a step too short to move. The preconditioner's $M^{-1}$ is dense: every vertex hears every vertex, at the cost of two sparse solves per step with one Cholesky factorization per topology.[^1]
- **Mode by mode.** A translation ($L\mathbf{1} = 0$) passes untouched; a pull on one vertex becomes a bump about $\sqrt\lambda$ rings wide; the roughest mode of an even closed polygon is divided by $(1 + 4\lambda)^2$.[^1]
- **The optimizer must not undo it.** Adam's per-coordinate rescaling re-roughens the step; *AdamUniform* normalizes all coordinates by one scalar.[^1]
- **Variance reduction for free.** $M^{-2}$ averages the Monte Carlo noise of neighboring gradients: a bias on the path, none at the fixed point.[^1]

# Questions
> [!question]- Application: in a fixed Laplacian eigenbasis (as in Track B's Neumann disk basis), what does the Large-Steps preconditioner do to each mode of the gradient?
> $L$ is symmetric with eigenpairs $(\lambda_k, \phi_k)$, $\lambda_1 = 0$, so $M = I + \lambda L$ is diagonal in that basis with eigenvalues $1 + \lambda\lambda_k$, and $M^{-2}$ multiplies the $k$-th gradient coefficient by $(1 + \lambda\lambda_k)^{-2}$. This is a smooth low-pass filter: the constant mode passes unchanged and high-frequency modes are damped like $\lambda_k^{-2}$. It is the soft counterpart of truncating the spectral expansion at level $K$ (a hard cutoff); the same filter appears as the Green's operator of the screened operator $(I + \lambda L)$, applied twice (a Sobolev-type metric).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L17: Appearance, Priors, and End-to-End Pipelines (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Nicolet, Jacobson & Jakob (2021), *Large Steps in Inverse Rendering of Geometry*, ACM TOG 40(6).
