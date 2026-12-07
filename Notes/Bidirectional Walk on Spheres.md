---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Bidirectional Walk on Spheres[^1]
> Estimate the source contribution $\int_\Omega G_\Omega(x, y)\,f(y)\,dy$ to $u(x)$ with walks started **at the source**, using the symmetry of the domain's Green's function, $G_\Omega(x, y) = G_\Omega(y, x)$. The ball identity at $z$ applied to $G_\Omega(\cdot, x)$,
> $$
> \begin{align}
> G_\Omega(z, x) = G_r(z, x)\,\mathbf{1}\big[x \in B_r(z)\big] + \int_{\partial B_r} P_r(z, w)\,G_\Omega(w, x)\,dw,
> \end{align}
> $$
> shows that a walk from $z$ estimates $G_\Omega(z, x)$ as $\sum_k G_{r_k}(x_k, x)$ over the balls of the walk that contain $x$. A walk started at $y \sim |f|$ therefore deposits into **every** evaluation point inside every ball it visits, like light tracing's splatting.

# Properties
- Wins for small or sparse sources, which forward walks rarely find. On pure Dirichlet problems it beats [[Boundary Value Caching]] at equal time, but it is limited to Dirichlet walls.[^1]
- The splat kernel $G_r(x_k, x)$ is unbounded when a walk passes close to $x$, the same spike as in virtual point lights.[^1]
- The PDE analogue of [[Bidirectional Path Tracing|light tracing]] in rendering.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L22: Variance Reduction and Acceleration (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Qi, Seyb, Bitterli & Jarosz (2022), *A Bidirectional Formulation for Walk on Spheres*, Computer Graphics Forum (EGSR).
