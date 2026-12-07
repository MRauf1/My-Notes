---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Poisson Kernel[^1]
> For the disk of radius $a$,
> $$
> \begin{align}
> P(r, \theta) = \frac{a^2 - r^2}{a^2 - 2ar\cos\theta + r^2} = 1 + 2\sum_{n=1}^\infty \left(\frac{r}{a}\right)^n \cos n\theta, \qquad 0 \le r < a,
> \end{align}
> $$
> so that [[Poisson's Formula]] reads $u(r, \theta) = \int_0^{2\pi} P(r, \theta - \phi)\, h(\phi)\, \frac{d\phi}{2\pi}$.

> [!info] General Case (Ball in $\mathbb{R}^3$)[^4]
> For the ball $B$ of radius $R$ and center $c$, and $x \in B$ with $d = \|x - c\|$, the Poisson kernel is the normal derivative $P_B = \partial G_B / \partial n$ of the ball's Green's function, and
> $$
> \begin{align}
> u(x) = \int_{\partial B} P_B(x, y)\, u(y)\, dy + \int_B G_B\, f, \qquad P_B(x, y) = \frac{R^2 - d^2}{4\pi R\,\|y - x\|^3}
> \end{align}
> $$
> for $\Delta u = f$ (see [[Green's Representation Formula]]). At $d = 0$ it is the uniform density $1/(4\pi R^2)$ (the [[Mean Value Property (Harmonic Function)|mean value property]]). Off center it peaks toward the near side, with peak-to-trough ratio $\left(\frac{R + d}{R - d}\right)^3$.

**Use in Monte Carlo.**[^4] Off-centered [[Walk on Spheres]] reuses one set of samples on $\partial B$ for every $x$ inside $B$, reweighting by the closed-form $P_B(x, \cdot)$. The cost is that the draw is no longer uniform, and as $x$ approaches $\partial B$ the kernel concentrates within $R - d$ of $x$, so a large ball helps little near its rim.

# Properties
- **Positive:** $P(r, \theta) > 0$ for $r < a$, since $a^2 - 2ar\cos\theta + r^2 \ge (a - r)^2 > 0$.[^1]
- **Unit mass:** $\int_0^{2\pi} P(r, \theta)\, \frac{d\theta}{2\pi} = 1$, since $\int_0^{2\pi}\cos n\theta\, d\theta = 0$ for $n \ge 1$.[^2]
- **Harmonic:** $P$ is harmonic inside the circle, since each $(r/a)^n\cos n\theta$ is.[^2]
- **Concentration:** as $r \to a^-$, $P(r, \theta) \to 0$ uniformly on $\delta \le |\theta| \le \pi$, so $P(r, \cdot)$ is an approximate identity tending to the [[Dirac Delta Function]]; this is why $u \to h$ at the boundary.[^3]
- Elliptic analogue of the [[Diffusion Kernel (Partial Differential Equations)|diffusion kernel]], with $r/a$ playing the role of the damping $e^{-kt}$ per frequency; contrast with the [[Dirichlet Kernel]], which lacks positivity.[^3]
- Its Fourier coefficients $(r/a)^{|n|}$ are the Abel summation weights of [[Abel's Theorem (Power Series Boundary Convergence)]].[^3]

[^1]: [Partial Differential Equations: An Introduction](zotero://open-pdf/library/items/NNYB7QVM?page=182&annotation=SFMWUDLF)
[^2]: [Partial Differential Equations: An Introduction](zotero://open-pdf/library/items/NNYB7QVM?page=183&annotation=KZBQLW6T)
[^3]: Added from general knowledge.
[^4]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
