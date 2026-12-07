---
tags:
  - mathematics
  - stochastic_processes
  - partial_differential_equations
---

# Definition
> [!abstract] Theorem (Kakutani's Theorem)[^1][^2]
> Let $\Omega \subset \mathbb{R}^N$ be a bounded domain and $u$ the solution of the [[Dirichlet Boundary Condition|Dirichlet problem]] for the [[Laplace Equation]],
> $$
> \begin{align}
> \Delta u = 0 \ \text{in } \Omega, \qquad u = g \ \text{on } \partial\Omega .
> \end{align}
> $$
> Let $W_t$ be a [[Brownian Motion]] started at $W_0 = x \in \Omega$ and $\tau = \inf\{t \geq 0 : W_t \notin \Omega\}$ its first exit time. Then
> $$
> \begin{align}
> u(x) = \mathbb{E}\big[g(W_\tau)\big],
> \end{align}
> $$
> i.e. $u(x)$ is the expected boundary value where a Brownian particle started at $x$ first leaves $\Omega$. Equivalently, the harmonic measure of $\Omega$ seen from $x$ is the law of the exit point $W_\tau$.

The [[Mean Value Property (Harmonic Function)|mean value property]] and the uniform exit distribution of Brownian motion from a ball are the same fact, read analytically and probabilistically. Brownian motion started at the center of a ball leaves it at a uniformly distributed point of the sphere (rotational symmetry), so by the strong Markov property, stopping the diffusion at the exit times of a nested sequence of balls loses nothing. This is why one [[Walk on Spheres]] step is the diffusion observed when it leaves the ball, with no discretization error.

# Properties
- **Killing.** With a decay term ($\Delta u - \sigma u = 0$, the [[Screened Poisson Equation]] with $f = 0$), the representation gains a survival factor: in the normalization $\tfrac12\Delta u - c\,u = 0$, $u(x) = \mathbb{E}[e^{-c\tau} g(W_\tau)]$ (Kac 1949, the Feynman–Kac formula). This is Brownian motion killed at rate $c$.[^2]
- **Sources.** For $\tfrac12\Delta u = -f$ the representation becomes $u(x) = \mathbb{E}\big[g(W_\tau) + \int_0^\tau f(W_t)\,dt\big]$ (Dynkin's formula).[^2]
- Neumann conditions correspond to *reflecting* Brownian motion, which is not absorbed at that part of the boundary; [[Walk on Stars]] simulates it.
- Needs $\tau < \infty$ a.s. and enough boundary regularity for the Dirichlet problem to be solvable (every boundary point regular, e.g. an exterior cone condition).[^2]

# Questions
> [!question]- Why does the uniform exit distribution from a ball, together with the strong Markov property, give the mean value property of $u(x) = \mathbb{E}_x[g(W_\tau)]$?
> Let $B_\rho(x) \subset \Omega$ and $\sigma$ the exit time of $W$ from $B_\rho(x)$, so $\sigma \le \tau$. By the strong Markov property at $\sigma$, $\mathbb{E}_x[g(W_\tau) \mid \mathcal{F}_\sigma] = u(W_\sigma)$. Taking expectations gives $u(x) = \mathbb{E}_x[u(W_\sigma)]$, and $W_\sigma \sim \mathrm{Unif}(\partial B_\rho(x))$ by rotational invariance of Brownian motion. So $u(x) = \frac{1}{|\partial B_\rho|}\int_{\partial B_\rho(x)} u\, dS$ for every ball in $\Omega$, and a continuous function with this property is harmonic.

> [!question]- Application: Paper 2 compares spectral and random-walk estimators of $u(x)$. What does Kakutani's representation give that a truncated eigenexpansion does not, and what does it cost?
> It gives an estimate of $u$ at a single point $x$ with no mesh, no basis, and no truncation level: the only geometric input is the exit-point law, sampled by [[Walk on Spheres]] using distance queries. Its error is Monte Carlo error, $O(N^{-1/2})$ in the number $N$ of walks, plus the $O(\varepsilon)$ bias of stopping in the ε-shell, and it has no dependence on spectral smoothness. A truncated eigenexpansion instead gives the whole field at once, but needs the eigenpairs of the domain, and its truncation error depends on how fast the coefficients of $g$ decay. A hybrid can use the spectral expansion as a [[Control Variates|control variate]] for the walk.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: [Stochastic Differential Equations: An Introduction with Applications, 6th ed. (Øksendal)](https://doi.org/10.1007/978-3-642-14394-6), Ch. 7 and 9.
