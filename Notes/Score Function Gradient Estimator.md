---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Score Function Gradient Estimator[^1]
> For an expectation over a fixed domain $\Omega$ whose density depends on $\theta$,
> $$
> \begin{align}
> \nabla_\theta\int_\Omega f(x, \theta)\,p_\theta(x)\,dx = \mathbb{E}_{x\sim p_\theta}\big[f\,\nabla_\theta\log p_\theta + \nabla_\theta f\big],
> \end{align}
> $$
> using $\nabla_\theta p_\theta = p_\theta\nabla_\theta\log p_\theta$, where $\nabla_\theta\log p_\theta$ is the [[Score Function|score]]. Also called the likelihood-ratio estimator, and [[REINFORCE]] in reinforcement learning.

It is the interior term of the [[Reynolds Transport Theorem|interior/boundary decomposition]] for the integrand $g = f\,p_\theta$ sampled with a detached $p_\theta$. The first step (moving $\nabla_\theta$ inside the integral) requires that no discontinuity of $f\,p_\theta$ moves with $\theta$: neither the edge of the support nor a jump inside it. Otherwise a boundary integral $\int_\Gamma\Delta(f p_\theta)\,V$ must be added.

# Properties
- $f$ is differentiated in $\theta$ only, never in $x$, so it survives black-box, discontinuous and discrete $f$. This is why machine learning uses it where the [[Pathwise Derivative Estimator|pathwise estimator]] cannot go.[^1]
- The pathwise estimator is the same integral in the attached variables $x = T(\theta, \xi)$: also an interior term, over a domain of random numbers with its own discontinuity set. Every choice of variables carries both terms; ML's hypothesis deletes the second.[^1]
- High variance driven by the size of $f$; reduced by baselines ([[Control Variates]]), since $\mathbb{E}[\nabla_\theta\log p_\theta] = 0$ ([[Score Function Expectation]]).[^2]
- Differentiating the second moment with respect to a sampler parameter gives the same form with $\langle I\rangle^2$ in place of $f$ ([[Variance-Aware Inverse Rendering]]).

# Questions
> [!question]- Why does the score-function estimator for $\frac{d}{d\theta}\mathbb{E}_{x\sim\mathcal{U}[0,\theta]}[f(x)]$ fail, and what is missing?
> The density $p_\theta = \mathbf{1}[0 \le x \le \theta]/\theta$ has a support edge that moves with $\theta$, violating the hypothesis of the interchange. The score on the support is $-1/\theta$, so the estimator has expectation $-\frac1\theta\,\mathbb{E}[f] = -\frac{1}{\theta^2}\int_0^\theta f$. The true derivative of $\frac1\theta\int_0^\theta f$ is $-\frac{1}{\theta^2}\int_0^\theta f + \frac{f(\theta)}{\theta}$, so the missing term is $f(\theta)/\theta$: the [[Leibniz Integral Rule|Leibniz]] endpoint term (integrand $f\,p_\theta = f(\theta)/\theta$ at the edge, times its speed $1$).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L07: Differential Light Transport (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Mohamed, Rosca, Figurnov & Mnih (2020), *Monte Carlo Gradient Estimation in Machine Learning*, JMLR 21.
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L13: Variance — Reducing It, Estimating It, Differentiating It (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
