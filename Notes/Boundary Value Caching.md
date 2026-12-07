---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Boundary Value Caching[^1]
> A variance-reduction scheme for [[Walk on Spheres|walk-on-spheres]] solvers that shares walks across evaluation points. For $\Delta u = -f$ in $\Omega$, [[Green's Representation Formula]] on the whole domain with the free-space kernels $G$ ($-\Delta G = \delta$) and $P = -\partial G/\partial n_z$,
> $$
> \begin{align}
> u(x) = \int_{\partial\Omega} P(x, z)\,u(z)\,dz + \int_{\partial\Omega} G(x, z)\,\frac{\partial u}{\partial n}(z)\,dz + \int_\Omega G(x, y)\,f(y)\,dy,
> \end{align}
> $$
> is estimated from a **cache**: $N$ boundary points $z_i \sim p$ and $M$ interior points $y_j \sim q$, drawn once,
> $$
> \begin{align}
> \langle u(x)\rangle = \frac1N\sum_{i=1}^N \frac{P(x, z_i)\,\langle u(z_i)\rangle + G(x, z_i)\,\big\langle \tfrac{\partial u}{\partial n}(z_i)\big\rangle}{p(z_i)} + \frac1M\sum_{j=1}^M \frac{G(x, y_j)\,f(y_j)}{q(y_j)},
> \end{align}
> $$
> where the unknown boundary values are estimated once by walks ([[Walk on Stars]] from the reflecting wall, where $\partial u/\partial n = h$ is known) and then reused at every $x$.

The formula needs no visibility: $P$ is a *signed* solid angle (in $\mathbb{R}^3$, $P = \cos\theta/(4\pi\rho^2)$), so a ray from $x$ that crosses the boundary three times counts $+, -, +$. Its kernels are known in closed form, so $x$ enters only through them. It is unbiased by linearity whenever the cached estimates are unbiased; caching adds no bias of its own.

# Properties
- **Dirichlet walls.** There $\partial u/\partial n$ is unknown and no walk can start on the wall, so cache points are moved to an offset surface at distance $\ell = 5\varepsilon$ inside, where $\partial u/\partial n$ comes from a small ball ([[Normal Derivative Estimation (Walk on Spheres)]]), with variance $\gtrsim 1/\ell^2$.[^1]
- **Error changes character.** Independent per-point speckle becomes one smooth, spatially correlated error that shrinks as the cache grows (analogous to irradiance caching / virtual point lights).[^1]
- **Kernel spikes and clamping.** $P \sim 1/\rho^{d-1}$ spikes for $x$ near a cache point. Split $P = P_c + (P - P_c)$ with $P_c = \max(-c, \min(c, P))$. Estimate the bounded part from the cache, and the remainder by uniform directions from $x$, summing over *every* crossing $z_m$ of the ray with sign $s_m = \pm 1$:
$$
\begin{align}
\int (P - P_c)\,u = \mathbb{E}_\nu\Big[\sum_m s_m\Big(1 - \frac{P_c}{P}\Big)(x, z_m)\,u(z_m)\Big].
\end{align}
$$
This is nonzero only for crossings close to $x$, so it stays unbiased at the cost of a few extra walks.[^1]
- Up to an order of magnitude lower error at equal time than walk on stars on mixed problems. On pure Dirichlet problems, [[Bidirectional Walk on Spheres|reverse walks]] win at equal time.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L22: Variance Reduction and Acceleration (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Miller, Sawhney, Crane & Gkioulekas (2023), *Boundary Value Caching for Walk on Spheres*, ACM TOG 42(4).
