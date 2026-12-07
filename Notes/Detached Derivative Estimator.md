---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Detached Derivative Estimator[^1]
> Differentiate the integral first, then estimate the derivative integral like any other:
> $$
> \begin{align}
> I(\theta) = \int_\Omega f(x;\theta)\, d\mu(x) \ \xrightarrow{\ d/d\theta\ }\ \int_\Omega \frac{\partial f}{\partial\theta}(x;\theta)\, d\mu(x), \qquad \langle I'(\theta)\rangle = \frac{1}{p(x)}\frac{\partial f}{\partial\theta}(x;\theta), \quad x \sim p .
> \end{align}
> $$
> The density $p$ comes with the Monte Carlo step, not with the problem, and need not depend on $\theta$: the sample and its density are frozen numbers that the derivative never sees (*detached*).

Its expectation is exactly $\int_\Omega \partial_\theta f\, d\mu$, the *interior term* of the derivative of a parametric integral. When $f$ jumps across a $\theta$-dependent set or the domain moves with $\theta$, the true derivative also has a *boundary term* ([[Reynolds Transport Theorem]]), which this estimator omits. Recovering it is the job of [[Edge Sampling (Differentiable Monte Carlo)|boundary sampling]] or [[Reparameterization (Differentiable Monte Carlo)|reparameterization]].

# Properties
- Unbiased exactly when the [[Interchange of Differentiation and Expectation|interchange]] $\frac{d}{d\theta}\int f = \int \partial_\theta f$ holds, by the same domination theorem as the [[Pathwise Derivative Estimator]]. With a fixed sampler the two coincide.[^1]
- It is the default in differentiable Monte Carlo because the term it misses lives on a lower-dimensional set in $\Omega$ (an interface, a domain boundary, a silhouette) that can be named, parameterized and sampled. The pathwise estimator's missing terms live on preimages in [[Primary Sample Space|primary sample space]], which cannot.[^1]
- Naive AD of a discontinuous integrand with the sample held fixed returns zero for a geometric parameter, which sits in the biased-and-inconsistent cell of the [[Bias and Consistency of an Estimator|four quadrants]].[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
