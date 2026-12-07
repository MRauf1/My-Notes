---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Fixed-Step Walk on Spherical Caps[^1]
> A walk-on-spheres construction of the [[Warped-Area Reparameterization|warp field]] $w$ needed to turn a boundary term into an interior one. Interpolating the boundary velocity $v_\Gamma$ off the discontinuity set $\Gamma$ is a Dirichlet problem ($\Delta w = 0$ away from $\Gamma$, $w = v_\Gamma$ on $\Gamma$), but $w$ only has to be **continuous** and consistent, not harmonic. So the walk stops after $M$ steps, averaging over **solid** balls:
> $$
> \begin{align}
> w^{(0)}(p) = v_\Gamma(\bar p), \qquad w^{(M)}(p) = \frac{1}{|B|}\int_B w^{(M-1)}\,dB, \qquad B = B_{d_\Gamma(p)}(p),
> \end{align}
> $$
> with $\bar p$ the closest point of $\Gamma$ and $d_\Gamma$ the distance to it. On the sphere of directions, distance is angle, the balls are spherical caps of half-angle $a(\omega)$, and the closest point of $\Gamma$ is the **closest silhouette**, found by a cone query.

$w^{(0)}$ is right on $\Gamma$ but jumps where the closest point switches. $w^{(M)}$ is continuous for every $M \ge 1$ (when $v_\Gamma$ is continuous along $\Gamma$) and still right on $\Gamma$, where the ball shrinks to a point. The solid ball is essential: in one dimension the sphere is two points and the jumps survive, and in the plane the circle average is continuous but has unbounded slope.

# Properties
- **Its divergence is a boundary term on a chosen ball.** $w^{(M)}(p)$ averages over a ball whose center and radius depend on $p$, so by the [[Reynolds Transport Theorem]] applied to the ball, in the plane,
$$
\begin{align}
\partial_e w^{(M)}(p) = -\frac{2\,\partial_e d_\Gamma}{d_\Gamma}\,w^{(M)}(p) + \frac{1}{|B|}\int_{\partial B} w^{(M-1)}(z)\; e\cdot\big(n(z) + \nabla d_\Gamma(p)\big)\,dz,
\end{align}
$$
with $\nabla d_\Gamma = (p - \bar p)/d_\Gamma$ returned by the query. It is unbiased, since everything is linear in the next fixed-step walk.[^1]
- No $\varepsilon$-shell and a fixed cost of $M$ uniform points in $M$ balls; the paper uses $M = 1$, since a cone query costs about ten rays.[^1]
- An instance of methods crossing from PDE solvers back into rendering: [[Walk on Spheres]] solves a problem that [[Differentiable Monte Carlo|differentiable rendering]] had left to heuristic kernels.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L24: Robustness, Mixed Conditions, and the Return Trip (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Wu, Morrical, Bangaru, Sawhney, Zhao, Wyman, Ramamoorthi & Lefohn (2025), *Unbiased Differential Visibility Using Fixed-Step Walk-on-Spherical-Caps and Closest Silhouettes*, SIGGRAPH.
