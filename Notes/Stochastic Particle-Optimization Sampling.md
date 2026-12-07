---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Stochastic Particle-Optimization Sampling[^1]
> A particle sampler for $\pi \propto e^{-U}$: $n$ particles $\theta_1, \dots, \theta_n$ move together under
> $$
> \begin{align}
> \theta_i \leftarrow \theta_i \underbrace{-\frac{\eta}{n}\sum_{j=1}^n k(\theta_j, \theta_i)\,\nabla U(\theta_j)}_{\text{shared descent}} \underbrace{+\frac{\eta}{n}\sum_{j=1}^n\nabla_{\theta_j}k(\theta_j, \theta_i)}_{\text{repulsion}} \underbrace{-\frac{\eta}{\beta}\nabla U(\theta_i) + \sqrt{\frac{2\eta}{\beta}}\,\xi_i}_{\text{Langevin step}},
> \end{align}
> $$
> with a kernel such as $k(\theta_j, \theta_i) = \exp\big(-\frac{\log n}{m^2}\|\theta_j - \theta_i\|^2\big)$ ($m$ the median inter-particle distance) and $\xi_i \sim \mathcal{N}(0, I)$. As $n$ grows and $\eta$ shrinks, the particles are distributed as $e^{-U}$.

The first two terms are Stein variational gradient descent (a kernel-weighted shared descent, plus a repulsion that keeps particles from collapsing onto the mode); the third is the [[Unadjusted Langevin Algorithm]]. With $k \equiv 0$ it is $n$ independent Langevin chains.

# Properties
- **Annealing.** With $U = -\gamma(t)\log p(\theta \mid y)$ and $\gamma$ rising from near $0$ to $1$, particles first spread over a flattened posterior, then settle.[^1]
- **In appearance acquisition** (Zhou et al. 2024), twenty particles with renderer gradients estimate per-texel posterior standard deviations and image-space uncertainty maps over tens of thousands of unknowns. These maps predict where point estimates err under novel light, and drive the choice of the next observation ([[Bayesian Experimental Design]]). Independent descents from random starts are "not a sampling algorithm."[^1]
- Each $\nabla U$ is itself a Monte Carlo estimate, so the spread mixes posterior uncertainty with estimator variance ([[Bayesian Inverse Problem]]).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L18: Bayesian Inverse Problems (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Zhang, Zhang, Carin & Chen (2020), *Stochastic Particle-Optimization Sampling and the Non-Asymptotic Convergence Theory*, AISTATS; Zhou, Zhang, Dong, Marshall & Zhao (2024), *Estimating Uncertainty in Appearance Acquisition*, EGSR.
