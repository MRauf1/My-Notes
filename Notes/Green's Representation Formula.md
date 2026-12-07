---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!abstract] Theorem (Green's Representation Formula)[^1][^2]
> Let $\Delta u = f$ in $\Omega$, let $A \subseteq \Omega$ be any subdomain, and let $C$ be any region with a known Green's function $G_C$ ($\Delta_y G_C(x, \cdot) = \delta_x$ in $C$) and Poisson kernel $P_C = \partial G_C / \partial n$ ($n$ the outward normal of $\partial A$). Then
> $$
> \begin{align}
> \alpha(x)\, u(x) = \int_{\partial A}\Big[P_C(x, z)\, u(z) - G_C(x, z)\,\frac{\partial u}{\partial n}(z)\Big]\, dz + \int_A G_C(x, y)\, f(y)\, dy,
> \end{align}
> $$
> with $\alpha = 1$ inside $A$, $\alpha = \tfrac12$ on a smooth part of $\partial A$, and $\alpha = 0$ outside $A$. The domain of integration ($A$) and the kernels ($C$) are chosen separately.
>
> **Classical case** ($C = \mathbb{R}^3$, $f = 0$): with the [[Fundamental Solution of Laplace Equation|fundamental solution]] $\Phi(x, y) = -\frac{1}{4\pi|x - y|}$ and $x \in A$,
> $$
> \begin{align}
> u(x) = \int_{\partial A}\Big[u\,\frac{\partial \Phi}{\partial n} - \Phi\,\frac{\partial u}{\partial n}\Big]\, dS .
> \end{align}
> $$

It follows from [[Green's Second Identity]] $\int_A (u\,\Delta G - G\,\Delta u) = \int_{\partial A}(u\,\partial_n G - G\,\partial_n u)$ with $\Delta G = \delta_x$. The factor $\alpha$ is the fraction of a small ball around $x$ that lies in $A$.

# Properties
- **Walk on spheres** takes $A = C = $ one ball in $\Omega$ centered at $x$. The ball's Green's function vanishes on its own boundary, so the $\partial_n u$ term drops out, and its Poisson kernel at the center is the constant $1/|\partial B|$: this is the [[Mean Value Property (Harmonic Function)|mean value property]], plus a source term ([[Walk on Spheres]]).[^1]
- **Off-centered balls.** Taking $A = C = B$ a ball with $x$ anywhere inside gives the ball's [[Poisson Kernel]] instead of the uniform density.[^1]
- **Walk on stars** takes $C$ = a ball and $A$ = the star-shaped part of the ball visible from $x$, so part of $\partial A$ lies on a Neumann wall where $\partial_n u$ is given ([[Walk on Stars]]).[^1]
- **Boundary element methods** take $A = \Omega$ and $C = \mathbb{R}^N$ (free space) and pay for it with a dense linear system for the unknown boundary data.[^1]
- On the whole domain with free-space kernels it is an exact interpolant used by [[Boundary Value Caching]]; written as a layer potential it gives [[Walk on Boundary]].

# Questions
> [!question]- Why does every walk-type Monte Carlo use of this formula choose $A$ and $C$ so that the $\partial_n u$ term is known or annihilated on all of $\partial A$?
> A recursive estimator can carry only one unknown, $u$, which it estimates by recursing at the sampled boundary point. The $\partial_n u$ term would be a second unknown with no equation of its own. So every piece of $\partial A$ must have either $G_C = 0$ (a sphere of the ball $C$) or $\partial_n u$ given (a Neumann wall). On the Dirichlet boundary $u$ is known but $\partial_n u$ is not, and $G_C \neq 0$ there, so such a piece is not allowed in $\partial A$. This is why the ball in [[Walk on Stars]] must stop short of the Dirichlet boundary ($r \leq d_{\text{Dirichlet}}$), and why the walk ends only when it comes within $\varepsilon$ of it.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Strauss, *Partial Differential Equations: An Introduction* (2nd ed.), §7.2. Added from general knowledge.
