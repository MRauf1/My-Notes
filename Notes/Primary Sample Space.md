---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Primary Sample Space[^1]
> A Monte Carlo sampler is a map $x(\theta, \xi)$ from uniform random numbers $\xi \in [0,1)^k$ to a sample $x \sim p(\cdot\,;\theta)$, with Jacobian $|\det \partial x/\partial\xi| = 1/p$. Changing variables from $x$ to $\xi$ in $I(\theta) = \int_\Omega f(x;\theta)\, d\mu(x)$ gives an integral over the unit cube with density 1:
> $$
> \begin{align}
> I(\theta) = \int_{[0,1)^k} h(\theta, \xi)\, d\xi, \qquad h(\theta, \xi) = \frac{f\big(x(\theta, \xi); \theta\big)}{p\big(x(\theta, \xi); \theta\big)} .
> \end{align}
> $$
> The integrand is the [[Monte Carlo Estimator|estimator]] $f/p$ itself, the variable of integration is the random numbers, and the domain is a cube that never moves. The cube $[0,1)^k$ (or $[0,1)^\infty$ for walks of unbounded length) is the *primary sample space*.

Every estimator is a program that consumes $\xi \sim \mathcal{U}[0,1)^k$ and returns $h(\theta, \xi)$, so $I(\theta) = \mathbb{E}[h(\theta, \xi)]$.

# Properties
- Differentiating $I(\theta)$ in primary sample space gives the [[Pathwise Derivative Estimator]], which is what [[Automatic Differentiation]] of the sampling program returns.[^1]
- A discontinuity of $f$ in $\Omega$ (an interface, a visibility boundary) becomes its preimage under $x(\theta, \cdot)$ in the cube: a sheet folded by every branch the sampler took, which cannot be written down or sampled. The sampler also adds discontinuities that $I$ never had: every discrete choice (which term, which event, [[Russian Roulette]]) is a jump of $h$ in $\xi$.[^1]
- Uses the same change of variables as [[Inverse Transform Sampling]] and [[Density with Respect to a Measure|densities with respect to a measure]].

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
