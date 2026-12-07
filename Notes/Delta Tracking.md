---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Delta Tracking[^1][^2]
> To simulate a random walk in a medium whose interaction coefficient $\sigma(x) \ge 0$ varies in space, choose a constant **majorant** $\bar\sigma \ge \sigma(x)$ everywhere and add a fictitious ("null") coefficient $\bar\sigma - \sigma(x) \ge 0$, so that the total coefficient is the constant $\bar\sigma$. Draw collisions with the homogeneous rate $\bar\sigma$ (closed form), and at each collision point $y$:
> - with probability $\sigma(y)/\bar\sigma$ it is a **real** collision (the walk interacts: absorbs, scatters, or dies);
> - otherwise it is a **null** collision, and the walk continues as if nothing happened.
>
> The result samples interactions exactly as the heterogeneous process would, without inverting a varying exponential.

This is Woodcock tracking (Woodcock et al. 1965), from neutron transport. It is unbiased and needs no discretization, but it produces samples whose density cannot be evaluated, so it cannot be combined by [[Multiple Importance Sampling]] ([[Free-Flight Distance Sampling]]).

# Properties
- **In PDE solvers.**[^1] For $\nabla\cdot(a\nabla u) - \sigma u = -f$ with $a > 0$ and $\sigma \ge 0$ varying, no ball has closed-form kernels. First substitute $u = U/\sqrt{a}$, which gives $\Delta U - \tilde\sigma U = -f/\sqrt a$ with $\tilde\sigma = \sigma/a + \Delta\sqrt{a}/\sqrt{a}$ (needs $a \in C^2$). Then move $\bar\sigma - \tilde\sigma$ to the source side:
$$
\begin{align}
U(x) = P_r^{\bar\sigma}\cdot\frac{1}{|\partial B_r|}\int_{\partial B_r} U + \int_{B_r} G_r^{\bar\sigma}\,\frac{f}{\sqrt a} + \int_{B_r} \bar\sigma\, G_r^{\bar\sigma}\Big(1 - \frac{\tilde\sigma}{\bar\sigma}\Big)\, U .
\end{align}
$$
Read as a walk: with probability $P^{\bar\sigma}_r$ jump to the sphere; otherwise collide at $y \propto G^{\bar\sigma}_r$, which is real (the walk dies) with probability $\tilde\sigma(y)/\bar\sigma$ and fictitious otherwise (continue from $y$). Setting $U \equiv 1$ shows $\int_{B_r}\bar\sigma G^{\bar\sigma}_r = 1 - P^{\bar\sigma}_r$, so the collision probability is right.
- **Where it breaks.**[^1] If $\tilde\sigma < 0$ somewhere (where $\sqrt a$ curves down fast enough), $1 - \tilde\sigma/\bar\sigma > 1$ is a weight rather than a probability, and it is unbounded along a walk. A Neumann wall also becomes a Robin wall with $\mu = -\partial_n\sqrt a/\sqrt a$, which can have either sign.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L21: Boundary Conditions and General Operators (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Sawhney, Seyb, Jarosz & Crane (2022), *Grid-Free Monte Carlo for PDEs with Spatially Varying Coefficients*, ACM TOG 41(4).
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L03: Light Transport and the Path Integral (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
