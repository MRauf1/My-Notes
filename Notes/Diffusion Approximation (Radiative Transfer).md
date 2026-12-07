---
tags:
  - computer_science
  - computer_graphics
  - partial_differential_equations
---

# Definition
> [!info] Diffusion Approximation (Radiative Transfer)[^1]
> In a medium that scatters strongly and absorbs weakly, truncate the angular expansion of the [[Radiance|radiance]] after its first two terms (the P1 approximation):
> $$
> \begin{align}
> L(x, \omega) \approx \frac{1}{4\pi}\,\phi(x) + \frac{3}{4\pi}\,J(x)\cdot\omega, \qquad \phi = \int_{S^2} L\, d\sigma, \qquad J = \int_{S^2} L\,\omega\, d\sigma,
> \end{align}
> $$
> with fluence $\phi$ and flux $J$. Taking moments of the [[Radiative Transfer Equation]] against $1$ and against $\omega$, and discarding the second moment that P1 cannot represent, gives
> $$
> \begin{align}
> \nabla\cdot J + \mu_a \phi = q, \qquad J = -D\nabla\phi, \qquad D = \frac{1}{3(\mu_a + \mu_s')}, \qquad \mu_s' = (1-g)\,\mu_s,
> \end{align}
> $$
> where $J = -D\nabla\phi$ is Fick's law, $\mu_s'$ is the reduced scattering coefficient and $g$ the mean cosine of the phase function. Eliminating $J$:
> $$
> \begin{align}
> -\nabla\cdot(D\nabla\phi) + \mu_a\phi = q \quad\overset{D \text{ const}}{\Longrightarrow}\quad \Delta\phi - \frac{\mu_a}{D}\,\phi = -\frac{q}{D},
> \end{align}
> $$
> the [[Screened Poisson Equation]] with $\sigma = \mu_a / D$.

The truncation is an assumption about angular frequency: $L$ may have a mean and one direction of net flow, and nothing above the first spherical-harmonic band. A 5D unknown ($x, \omega$) becomes 3D fields of position only. This limit is where the light-transport lineage of Monte Carlo ([[Path Tracing (Recursive Estimator)|path tracing]]) and the PDE lineage ([[Walk on Spheres]]) meet as equations, not only by analogy: a diffusing random walk solves the limit of a scattering random walk.

# Properties
- **Validity.** Holds when $\mu_s' \gg \mu_a$, many scattering events in, away from sources and boundaries. Fails where angular frequency is high: an unscattered beam, an interface, a thin medium.[^1]
- It is the forward model inverted by diffuse optical tomography.[^1]

# Questions
> [!question]- Why does the P1 closure need $\mu_s' \gg \mu_a$, and which term of the moment hierarchy does it discard?
> The first moment equation involves the second angular moment $\int L\,\omega\omega^\top d\sigma$. Under the P1 ansatz this moment equals $\frac{\phi}{3} I$ exactly, so the closure discards its traceless (anisotropic) part. That part is small only when $L$ is nearly isotropic, i.e. after many scattering events with little absorption per event. Near sources, boundaries, or collimated beams, $L$ is strongly peaked in $\omega$, the higher bands carry real energy, and Fick's law $J = -D\nabla\phi$ fails.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
