---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Learned Local Surrogate Gradient[^1]
> For a non-differentiable objective $\mathcal{L}$, fit a small model $h(\rho, \phi)$ (a network or a quadratic) online to the [[Gaussian Smoothing Gradient|smoothed objective]] $\mathcal{L}_\sigma$ near the current $\theta$, under a locality weight $\lambda(\rho, \theta)$ (a Gaussian about $\theta$), and step $\theta$ along the analytic $\partial_\theta h$. The fitting loss is a square around an integral,
> $$
> \begin{align}
> l(\theta, \phi) = \int\lambda(\rho, \theta)\Big(\int\kappa(\tau)\,\mathcal{L}(\rho - \tau)\,d\tau - h(\rho, \phi)\Big)^2 d\rho,
> \end{align}
> $$
> but its $\phi$-gradient is **linear** in the inner integral, so the nesting collapses to one double integral with an unbiased $O(N)$ estimator:
> $$
> \begin{align}
> \partial_\phi l = \iint 2\lambda\,\partial_\phi h\,\big(h(\rho, \phi) - \mathcal{L}(\rho - \tau)\big)\,\kappa(\tau)\,d\tau\,d\rho .
> \end{align}
> $$

Sampling $\rho \sim \lambda$ and $\tau \sim \kappa$ cancels the weights: $N$ forward evaluations $\mathcal{L}(\rho - \tau)$ per step, and AD on the proxy's prediction error.

# Properties
- **Where the variance went.** $\partial_\theta h$ is analytic; the noise is in the proxy's updates, and the network's inertia low-pass filters it across steps. This is reuse across iterations in which the thing kept is a model ([[Resampled Importance Sampling|cf. sample reuse]]).[^1]
- Works for discrete parameters, black-box pipelines and 35K–200K-dimensional problems where derivative-free optimizers (CMA-ES, SPSA, GA) fail. Its gradients have higher variance than analytic ones where those exist, and nothing guarantees their correctness.[^1]
- The unbiased-gradient trick applies only to a quadratic outer loss (the derivative of a square is linear in what is inside), not to a KL or a hinge ([[Dual-Buffer Estimator]]; Rainforth et al. 2018 on nested estimation).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L15: Approximate and Surrogate Gradients (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Fischer & Ritschel (2024), *ZeroGrads: Learning Local Surrogates for Non-Differentiable Graphics*, ACM TOG 43(4).
