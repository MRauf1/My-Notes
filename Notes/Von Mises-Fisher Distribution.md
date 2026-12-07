---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!info] Von Mises-Fisher Distribution[^1][^2]
> A distribution on the unit sphere $S^{d-1} \subset \mathbb{R}^d$ with mean direction $m$ ($\|m\| = 1$) and concentration $\kappa \ge 0$:
> $$
> \begin{align}
> v(\nu; m, \kappa) = C_d(\kappa)\,e^{\kappa\, m\cdot\nu}, \qquad C_3(\kappa) = \frac{\kappa}{4\pi\sinh\kappa} = \frac{\kappa}{2\pi(1 - e^{-2\kappa})}e^{-\kappa} .
> \end{align}
> $$
> $\kappa = 0$ is the uniform distribution; large $\kappa$ gives a bump around $m$ of angular width about $1/\sqrt\kappa$.

The spherical analogue of an isotropic normal distribution. On $S^2$ it can be sampled and evaluated in closed form, which makes mixtures of vMF lobes a standard parametric density for directional importance sampling (path guiding, [[Guided Walk on Stars]]).

# Properties
- **Sampling on $S^2$.** With $\xi \sim \mathcal{U}[0,1]$, $w = 1 + \frac{1}{\kappa}\log\big(\xi + (1-\xi)e^{-2\kappa}\big)$ is the cosine of the angle to $m$ (by [[Inverse Transform Sampling|inversion]]), and the azimuth is uniform.[^2]
- The von Mises distribution on the circle is the case $d = 2$.[^2]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L22: Variance Reduction and Acceleration (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Added from general knowledge.
