---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Dual-Buffer Estimator[^1][^2]
> To estimate a product of two expectations, or a squared-error loss of an unknown $I$, use two **independent** estimates:
> $$
> \begin{align}
> \big\langle (I - I_0)^2\big\rangle = \big(\langle I\rangle_{K,1} - I_0\big)\big(\langle I\rangle_{K,2} - I_0\big), \qquad \mathbb{E} = (I - I_0)^2 .
> \end{align}
> $$
> The same holds for its gradient: $\langle\partial_\theta I\rangle_{K,1}\big(\langle I\rangle_{K,2} - I_0\big) + \big(\langle I\rangle_{K,1} - I_0\big)\langle\partial_\theta I\rangle_{K,2}$ has expectation $2(I - I_0)\,\partial_\theta I$.

The underlying fact: for estimators $X, Y$ of $x, y$, $\mathbb{E}[XY] = xy + \mathrm{Cov}(X, Y)$. Independence removes the covariance, while one estimate squared is biased by its variance ([[Expected Squared-Error Loss of a Noisy Monte Carlo Estimator]]).

# Properties
- **Not nonnegative.** The product is negative whenever the two estimates straddle $I_0$, which near the optimum happens about half the time. This is harmless to descent and only a nuisance in a loss plot.[^1]
- **Only for losses with linear derivative.** For a general loss $\ell$, $\partial_\theta\ell(I) = \ell'(I)\,\partial_\theta I$, and $\ell'(\langle I\rangle)$ is itself biased unless $\ell'$ is linear (quadratic $\ell$).[^2]
- Same-sample automatic differentiation of $\ell_2(\langle I\rangle_K)$ instead has expectation $2(I - I_0)\,\partial_\theta I + \frac{2}{K}\mathrm{Cov}(\langle I\rangle, \langle\partial_\theta I\rangle)$: a corrupted part of $\partial_\theta\mathrm{Var}$, which is neither the gradient of the loss nor of its noisy version.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L13: Variance — Reducing It, Estimating It, Differentiating It (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L23: Differentiating Grid-Free Solvers (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
