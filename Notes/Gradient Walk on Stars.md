---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Gradient Walk on Stars[^1]
> A walk that estimates a directional derivative $\partial_e u = e\cdot\nabla u$ of the solution of $\Delta u = -f$, $u = g$ on $\partial\Omega_D$, $\partial u/\partial n = h$ on $\partial\Omega_N$. Since $\Delta(\partial_e u) = -\partial_e f$, the [[Walk on Stars|walk-on-stars]] identity holds for $\partial_e u$. On the reflecting wall it has two unknowns, $\partial_e u$ and its normal derivative. Splitting $e = (e\cdot n)n + e_\partial$, using the PDE to eliminate $\partial^2u/\partial n^2$, and integrating by parts along the wall leaves one unknown:
> $$
> \begin{align}
> \alpha\,\partial_e u(x) = \int_{\partial\mathrm{St}} P_r(x, z)\,\partial_{\kappa(x,z)}u(z)\,dz + \int_{\partial\mathrm{St}_N}\big[P_r\,(e\cdot n)\,h + G_r\,\eta\big]\,dz + \int_{\mathrm{St}} G_r\,\partial_e f,
> \end{align}
> $$
> $$
> \begin{align}
> \kappa(x, z) = e \ \text{on the sphere}, \qquad \kappa(x, z) = e - (e\cdot n)\,\frac{z - x}{(z - x)\cdot n} \ \text{on the wall},
> \end{align}
> $$
> with known data $\eta = e\cdot\nabla_{\partial\Omega}h - (e\cdot n)(Hh + f)$ ($H = \operatorname{div} n$). The weight is a **vector**: the walk continues estimating the derivative along $\kappa/\|\kappa\|$, which is tangent to the wall ($\kappa\cdot n = 0$).

# Properties
- **Why not the ball estimator.** The usual $\nabla u(x) = \frac{d}{r}\frac{1}{|\partial B_r|}\int u\,\nu$ carries weight $d/r$, which blows up as $x$ nears a wall (and $1/r^2$ for second derivatives), and fails on the wall itself.[^1]
- **Grazing rays.** $\|\kappa\| \to \infty$ where $(z - x)\cdot n = 0$, i.e. at the wall's silhouette as seen from $x$, which is exactly where walk on stars' radius reaches. So the star is shrunk until $\|\kappa\| \le 1$ on every piece of reflecting wall it contains. Then [[Russian Roulette]] continues with probability $\|\kappa\|$ at weight one.[^1]
- **Walks end on reflecting walls** (unlike the solution's walks), and no weight exceeds one, even near or on a wall. The derivative is unique even in pure Neumann problems, where $u$ is defined only up to a constant.[^1]
- **Missing values** at the end of a walk ($\partial u/\partial n$ on the Dirichlet wall) and the second normal derivative $\partial^2u/\partial n^2$ for shape derivatives come from the tangent ball ([[Normal Derivative Estimation (Walk on Spheres)]]) over derivative walks.[^1]
- Needed for derivatives with respect to the geometry of a reflecting wall, whose [[Hadamard's Shape Derivative Formula|shape-derivative data]] involves $\partial^2u/\partial n^2$ and $\nabla_{\partial\Omega}u$ on the wall.[^1]
- Biased at sharp inward corners; it needs a wall smooth enough to have a curvature.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L24: Robustness, Mixed Conditions, and the Return Trip (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Yu, Sawhney, Miller, Wu & Zhao (2025), *Robust Derivative Estimation with Walk on Stars*, SIGGRAPH Asia.
