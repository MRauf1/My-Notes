---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Robin Walk on Stars[^1][^2]
> [[Walk on Stars]] for a [[Robin Boundary Condition|Robin]] wall $\partial u/\partial n + \mu u = h$ on $\partial\Omega_R$, $\mu \ge 0$. Substituting $\partial u/\partial n = h - \mu u$ into the star's identity (convention $\Delta u = -f$, $G_r, P_r \ge 0$) gives
> $$
> \begin{align}
> \alpha(x)\,u(x) = \int_{\partial\mathrm{St}} \kappa\,P_r\,u\; d\partial\mathrm{St} + \int_{\partial\mathrm{St}_R} G_r\,h\; d\partial\mathrm{St}_R + \int_{\mathrm{St}} G_r\,f\; d\mathrm{St}, \qquad \kappa = \begin{cases} 1 - \mu\,\dfrac{G_r}{P_r} & \text{on } \partial\mathrm{St}_R,\\[4pt] 1 & \text{on the sphere.}\end{cases}
> \end{align}
> $$
> The walk is unchanged (same star, same ray step, same flux sample); each step carries the weight $\kappa(x_k, x_{k+1}) \le 1$. The radius is chosen so that $\kappa \ge 0$ on all of the Robin wall inside the star; then $\kappa$ is a probability and is applied by [[Russian Roulette]]: continue with probability $\kappa$ at weight one, otherwise stop.

$\mu = 0$ is the Neumann wall (no absorption, $\kappa = 1$), and $\mu \to \infty$ with $h = \mu g$ is the Dirichlet wall $u = g$. On the Robin wall, $1 - \kappa$ is the fraction absorbed, so walks now end on the Robin wall, sooner the more it absorbs: the screened survival factor, played on the wall.

# Properties
- **Why the radius must shrink.** $G_r/P_r$ has $\cos\theta$ in its denominator, so at the Neumann radius a grazing hit sends $\kappa$ far below zero and the walk's weight changes sign and grows. In $\mathbb{R}^2$, $G_r/P_r = \rho\log(r/\rho)/\cos\theta$, so $\kappa \ge 0$ at every wall point at distance $\rho$ and angle $\theta$ requires
$$
\begin{align}
r \le \rho\,\exp\!\Big(\frac{\cos\theta}{\mu\rho}\Big).
\end{align}
$$
This bound decreases from the silhouette radius at $\mu = 0$ to the distance to the Robin wall as $\mu \to \infty$, so the Neumann and Dirichlet radii are its two limits.[^1]
- **Query.** The bound has a closed form per triangle; the normal-cone hierarchy of walk on stars, storing the range of $\mu$ per node, finds the smallest. At a point on the Robin wall the bound goes to zero, so a floor $r \ge \varepsilon$ is used and $\kappa$ is clamped to $[0,1]$, a bias that grows with $\mu\varepsilon$.[^1]
- **Guarantees.** Bounded variance and convergence for any mix of Dirichlet, Neumann and Robin walls, provided some wall absorbs. It does not handle $\mu < 0$.[^2]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L21: Boundary Conditions and General Operators (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Miller, Sawhney, Crane & Gkioulekas (2024), *Walkin' Robin: Walk on Stars with Robin Boundary Conditions*, ACM TOG 43(4).
