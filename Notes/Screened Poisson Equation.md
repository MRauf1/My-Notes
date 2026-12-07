---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Screened Poisson Equation[^1]
> The [[Poisson Equation]] with a decay (absorption) term $\sigma \geq 0$:
> $$
> \begin{align}
> \Delta u - \sigma u = f \ \text{in } \Omega, \qquad u = g \ \text{on } \partial\Omega .
> \end{align}
> $$
> For $\sigma = 0$ it reduces to the Poisson equation, and for $\sigma = f = 0$ to the [[Laplace Equation]].

# Properties
- **Ball representation.** On any ball $B_\rho(x) \subset \Omega$,
$$
\begin{align}
u(x) = P^\sigma_\rho \cdot \frac{1}{|\partial B_\rho|}\int_{\partial B_\rho(x)} u\, dS + \int_{B_\rho(x)} G^\sigma_\rho(x, y)\, f(y)\, dy, \qquad P^\sigma_\rho \leq 1,
\end{align}
$$
where $G^\sigma_\rho$ is the Green's function of $\Delta - \sigma$ on the ball (vanishing on $\partial B_\rho$). The factor $P^\sigma_\rho$ is below one whenever $\sigma > 0$: the particle may be absorbed before reaching the sphere.[^1]
	- In $\mathbb{R}^3$, $P^\sigma_\rho = \dfrac{\sqrt{\sigma}\,\rho}{\sinh(\sqrt{\sigma}\,\rho)}$, the value at the center of the radial solution of $\Delta v = \sigma v$ with $v = 1$ on the sphere.[^2]
- **Walk on spheres.** The representation turns [[Walk on Spheres]] into a walk with a survival probability $P^\sigma_\rho$ per step, which [[Russian Roulette]] applies verbatim: the walk can end before reaching the ε-shell, and no bias is added. The Laplace case $\sigma = 0$ is the hard one, since only the geometry stops the walk.[^1]
- **Probabilistic meaning.** Brownian motion killed at rate proportional to $\sigma$ (the Feynman–Kac formula, Kac 1949); see [[Kakutani's Theorem]].
- **Origin in transport.** The [[Diffusion Approximation (Radiative Transfer)|diffusion approximation]] of the [[Radiative Transfer Equation]] gives exactly this equation for the fluence, with $\sigma = \mu_a / D$.[^1]
- In the Neumann eigenbasis $(\lambda_k, \phi_k)$ of $-\Delta$, the operator $-\Delta + \sigma$ is diagonal with eigenvalues $\lambda_k + \sigma \geq \sigma$, so for $\sigma > 0$ the pure Neumann problem $-\Delta u + \sigma u = q$ is uniquely solvable: $\hat u_k = \hat q_k / (\lambda_k + \sigma)$.[^2]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Added from general knowledge.
