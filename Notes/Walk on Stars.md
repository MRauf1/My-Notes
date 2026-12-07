---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Walk on Stars[^1][^2]
> A grid-free Monte Carlo method for $\Delta u = f$ in $\Omega$ with mixed boundary conditions: $u = g$ on $\partial\Omega_D$ (absorbing) and $\partial u/\partial n = h$ on $\partial\Omega_N$ (reflecting). At $x$, let $B$ be a ball centered at $x$ and $\mathrm{St}$ the star-shaped part of $B \cap \Omega$ visible from $x$, bounded by a spherical part $\partial\mathrm{St}_B$ and a Neumann-wall part $\partial\mathrm{St}_N$. By [[Green's Representation Formula]] with $C = B$, $A = \mathrm{St}$:
> $$
> \begin{align}
> \alpha(x)\,u(x) = \int_{\partial\mathrm{St}} P_B(x, y)\,u(y)\,dy - \int_{\partial\mathrm{St}_N} G_B\, h + \int_{\mathrm{St}} G_B\, f .
> \end{align}
> $$
> Since $P_B \geq 0$ on a star-shaped region and $\int_{\partial\mathrm{St}} P_B = \alpha(x)$ (set $u \equiv 1$), draw $y \sim p = P_B(x, \cdot)/\alpha(x)$ on $\partial\mathrm{St}$, $y' \sim p'$ on $\partial\mathrm{St}_N$, and $z \sim q$ in $\mathrm{St}$, and recurse:
> $$
> \begin{align}
> \langle u(x)\rangle = \underbrace{\frac{P_B(x, y)}{\alpha(x)\,p(y)}}_{=1}\langle u(y)\rangle - \frac{G_B(x, y')\,h(y')}{\alpha(x)\, p(y')} + \frac{G_B(x, z)\,f(z)}{\alpha(x)\,q(z)} .
> \end{align}
> $$
> **The step is a ray.** A uniformly random direction, traced from $x$ to where it first leaves $\mathrm{St}$ (sphere or wall), lands with density
> $$
> \begin{align}
> p(y) = \frac{1}{4\pi}\cdot\frac{|\cos\theta_y|}{\|y - x\|^2} = \frac{n_y\cdot(y - x)}{4\pi\|y - x\|^3} = P_B(x, y)
> \end{align}
> $$
> (in $\mathbb{R}^3$), the [[Geometric Term (Light Transport)|solid-angle-to-area Jacobian]] of light transport, which equals the ball's Poisson kernel. On the wall $\alpha = \tfrac12$: only half the directions are available, so the density doubles.
>
> **Radius.** $r = \min(d_{\text{Dirichlet}}, d_{\text{silhouette}})$: the ball must stop short of $\partial\Omega_D$ (where $\partial_n u$ is unknown), and short of the closest silhouette point of the Neumann wall (where $n_y \perp y - x$), so that every ray leaves $\mathrm{St}$ exactly once. A walk that lands on the wall is reflected, not absorbed; only reaching within $\varepsilon$ of $\partial\Omega_D$ ends it.

A walk that lands on the Neumann wall continues as another sample of the same recursion, so the walk simulates *reflecting* Brownian motion, which [[Walk on Spheres]] cannot do because its balls must lie inside $\Omega$. With no Neumann boundary, walk on stars reduces to walk on spheres.

**Details of the method.**[^3]
- **The flux term gets its own sample.** Reusing the ray's hit $y$ for $\int G_B h$ would weight it by $G_B/P_B$, which in $\mathbb{R}^2$ is $\rho\log(r/\rho)/\cos\theta$ and is unbounded at grazing hits. Worse, from a point on a flat wall $P_B = 0$ along the wall, so the wall next to $x$, where $G_B$ is largest, is never hit. So a separate point $z$ is drawn on the Neumann wall through the hierarchy, nearer nodes first.
- **Silhouette query.** On a mesh, a silhouette edge is one whose two faces face $x$ differently, $(n_1\cdot v)(n_2\cdot v) \le 0$, or a boundary edge. Each node of the bounding volume hierarchy stores a cone of its faces' normals. If no direction in the cone the node's box spans from $x$ is perpendicular to any normal in the normal cone, the node contains no silhouette and is skipped.
- **A floor and its bias.** Near concave walls $d_{\text{sil}} \to 0$ and the walk stalls. Clamping $r \ge r_{\min}$ treats the hidden wall as if $u = 0$ there: a second bias knob beside $\varepsilon$.
- **Cost of reflection.** Only $\partial\Omega_D$ ends a walk, so mostly reflecting domains give walks of hundreds of steps. In a corridor of width $w$ and length $L$, balls need about $(L/w)^2$ steps but stars (rays running along the corridor) about $L/w$.
- **Pure Neumann problems** have a solution (up to a constant) only if $\int_\Omega f + \int_{\partial\Omega} h = 0$, and no walk ends. The paper turns on a small screening $\sigma$ after a set walk length and ends walks by [[Russian Roulette]], which introduces a controlled bias.
- **Extensions.** Robin walls by a weight on the same walk ([[Robin Walk on Stars]]); derivatives of $u$ ([[Gradient Walk on Stars]]); variance reduction by [[Boundary Value Caching]] and [[Guided Walk on Stars|guiding]].

# Properties
- **Bias.** Unbiased by the same induction as walk on spheres, apart from the same $O(\varepsilon)$ ε-shell bias. Ignoring the silhouette condition is a second source of bias: past a silhouette the wall hides part of itself, and "first hit" skips the hidden part.[^1]
- **Geometric queries.** Each step needs a closest-point query to $\partial\Omega_D$, a closest-silhouette query to $\partial\Omega_N$, and a ray intersection against $\partial\Omega_N$.[^1]

# Questions
> [!question]- Why must the ball stop at the closest silhouette point of the Neumann wall?
> The estimator samples $y$ as the *first* hit of a uniform ray, which has density $P_B(x, y)$ on $\partial\mathrm{St}$ only if each ray from $x$ crosses $\partial\mathrm{St}$ exactly once, i.e. only if the region is star-shaped with respect to $x$. Beyond a silhouette point (where $n_y \perp y - x$) the wall folds back and occludes part of itself. A ray then hits the wall more than once, and first-hit sampling never reaches the hidden parts, which still appear in the integral. Those parts get zero sampling density, which is [[Zero-Density Bias (Importance Sampling)|zero-density bias]].

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: [Sawhney, Miller, Gkioulekas & Crane (2023), Walk on Stars: A Grid-Free Monte Carlo Method for PDEs with Neumann Boundary Conditions, ACM TOG 42(4)](https://doi.org/10.1145/3592398)
[^3]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L21: Boundary Conditions and General Operators (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
