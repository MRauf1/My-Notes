---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Effective Sample Size (MCMC)[^1]
> For a stationary [[Markov Chain Monte Carlo|Markov chain]] average $\frac1N\sum_{t=1}^N g(u_t)$,
> $$
> \begin{align}
> \mathrm{Var}\Big[\frac1N\sum_{t=1}^N g(u_t)\Big] \approx \frac{\mathrm{Var}\,g}{N}\Big(1 + 2\sum_{k\ge 1}\rho_k\Big), \qquad N_{\text{eff}} = \frac{N}{1 + 2\sum_{k\ge1}\rho_k},
> \end{align}
> $$
> where $\rho_k$ is the lag-$k$ autocorrelation of $g(u_t)$. $N$ correlated states are worth $N_{\text{eff}}$ independent ones.

Correlation is the price of sampling from evaluations of an unnormalized density alone. A chain that has not yet left one mode is exact in the limit but wrong at every affordable $N$; early states also remember the start (burn-in).

# Properties
- The factor $1 + 2\sum_k\rho_k$ is the integrated autocorrelation time.[^2]
- Fair comparisons of samplers count evaluations (or time) per *independent* sample, i.e. per unit of $N_{\text{eff}}$ ([[Monte Carlo Estimator Efficiency]]).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L11: Estimating Boundary Integrals (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Added from general knowledge.
