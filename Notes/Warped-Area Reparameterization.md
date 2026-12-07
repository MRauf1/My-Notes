---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!abstract] Theorem (Boundary Term as a Flux)[^1]
> Let $w$ be a continuous, piecewise smooth vector field on $\Omega$ that is **boundary-consistent**: $w\cdot n = V$ on all of $\Gamma$ where $\Delta f \ne 0$, with $\Gamma$ including the domain boundary ($V = 0$ where it stands still). Then
> $$
> \begin{align}
> \int_{\Gamma(\theta)}\Delta f\,V\,d\Gamma = \int_\Omega\operatorname{div}(f w)\,d\Omega \qquad\Longrightarrow\qquad \frac{dI}{d\theta} = \int_\Omega\Big[\frac{\partial f}{\partial\theta} + \nabla f\cdot w + f\operatorname{div} w\Big]\,d\Omega .
> \end{align}
> $$
> If $w$ is continuous but **not** consistent, the same integral equals
> $$
> \begin{align}
> \frac{dI}{d\theta} - \int_\Gamma\Delta f\,(V - w\cdot n)\,d\Gamma .
> \end{align}
> $$

**Warped-area sampling** evaluates this interior integral at the primal's own samples, so no sampler for $\Gamma$ is needed. It is the [[Reynolds Transport Theorem|divergence form]] with the motion's velocity replaced by a designed field: the divergence theorem run backward. Equivalently, give $w$ a motion $T$ with $\partial_\theta T = w$ and differentiate the pulled-back integral through $T$ and its Jacobian. That is [[Reparameterization (Differentiable Monte Carlo)|reparameterization]] (Loubet et al.'s reading); both give the same number at every sample.

**What the field must be.** (1) Consistent on all of $\Gamma$: moving jumps and standing boundaries, where consistency means vanishing. (2) Continuous everywhere, since a jump in $w$ is an uncancelled boundary term of its own. (3) Differentiable a.e., with an affordable divergence, which enters the estimator. (4) Otherwise free. Building it without listing $\Gamma$ is a *blind interpolation* problem.

# Properties
- **The direct field** (differentiate each ray query for the hit's velocity and project it onto the sphere) is consistent on the occluder's side but jumps across $\Gamma$. Smoothing it with an ordinary kernel gives $w\cdot n \approx \tfrac12 V$ at $\Gamma$, a bias that more samples do not remove.[^1]
- **Harmonic weights** (Bangaru, Li & Durand 2020): $w(\omega) = \int k\,w^{\text{dir}}/\int k$ with $k = 1/\big(D(\omega, \omega') + B(\omega')\big)$, where $B$ is a **boundary test** that is zero exactly on $\Gamma$, read off the hit (does the struck triangle touch an outline edge?). Near $\Gamma$ the weights concentrate on the point's own side, so the field is consistent and continuous. A boundary test is much easier to compute than the boundary.[^1]
- **Estimator.** 4–64 auxiliary rays per vertex. The field is a ratio of sums, so the estimator is consistent; it becomes unbiased with Russian-roulette debiasing (McLeish 2010) at about twice the cost. The variance moves into $\operatorname{div}w$, including where nothing moves (flat emitters).[^1]
- **In path space** (Xu, Bangaru, Li & Zhao 2023): build the field on reference surfaces, one vertex and segment at a time, to turn the [[Differential Path Integral|boundary path integral]] into per-vertex divergence terms under one interior path integral,
$$
\begin{align}
\frac{dI}{d\theta} = \int_{\hat\Omega}\Big[\frac{\partial\hat f}{\partial\theta} + \sum_{K=0}^{N-1}\operatorname{div}_{\mathcal{B}}\big(\hat f_K w_K\big)(p_K)\Big]\,d\mu(\bar p),
\end{align}
$$
estimable by any path sampler (bidirectional included) at $O(1)$ per vertex.[^1]
- **Against boundary sampling.** No search for $\Gamma$, but extra queries at every sample, variance in $\operatorname{div}w$, and failures at interpenetrations and thin geometry. Boundary sampling wins where $\Gamma$ can be sampled well; area sampling wins where it cannot (caustics, emitters inside glass).[^1]
- **As a boundary value problem.** The gentlest consistent field is harmonic ($\Delta w = 0$ off $\Gamma$, $w = v_\Gamma$ on $\Gamma$), which minimizes $\int\|\nabla w\|^2$; in 1D it is $w = x/\theta$, with zero variance. [[Fixed-Step Walk on Spherical Caps]] builds a continuous approximation with walks.[^2]

# Questions
> [!question]- Why must the warp field be both consistent on $\Gamma$ and continuous everywhere, and what goes wrong if either fails?
> The derivation cuts $\Omega$ along $\Gamma$ and applies the divergence theorem to $f w$ on each piece. Every interface then appears twice with opposite normals, contributing $f^- w^-\cdot n - f^+ w^+\cdot n$. If $w$ is continuous this is $\Delta f\,(w\cdot n)$, which equals the true boundary term $\Delta f\,V$ only if $w\cdot n = V$ (consistency); otherwise the bias is $\int_\Gamma\Delta f\,(V - w\cdot n)$, independent of the sample count. If $w$ jumps, the interface term is not $\Delta f$ times anything, and where $f$ is continuous a jump in $w$ leaves $f\,\Delta(w\cdot n)$, an uncancelled boundary term. Consistency must also hold on standing boundaries ($w\cdot n = 0$), or the field pumps $f$ through them (e.g. $w \equiv 1$).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L09: Reparameterization and Warped-Area Sampling (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Bangaru, Li & Durand (2020), *Unbiased Warped-Area Sampling for Differentiable Rendering*, ACM TOG 39(6); Xu, Bangaru, Li & Zhao (2023), *Warped-Area Reparameterization of Differential Path Integrals*, ACM TOG 42(6).
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L24: Robustness, Mixed Conditions, and the Return Trip (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Roger, Blanco, El Hafi & Fournier (2005).
