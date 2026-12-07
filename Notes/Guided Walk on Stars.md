---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Guided Walk on Stars[^1]
> [[Walk on Stars]] with directions drawn from a learned density $p_g(\nu \mid x_k)$ instead of uniformly. With $x_{k+1} = y(\nu_k)$ the first hit of the ray along $\nu_k$,
> $$
> \begin{align}
> \langle u(x_k)\rangle = \frac{\langle u(x_{k+1})\rangle}{\alpha(x_k)\,|\mathbb{S}|\,p_g(\nu_k \mid x_k)} + (\text{flux and source terms}),
> \end{align}
> $$
> which reduces to weight one for the uniform $p_u = 1/(\alpha|\mathbb{S}|)$. The ideal density for one step is $p^\star(\nu) \propto |u(y(\nu))|$, which gives that term zero variance where $u$ keeps one sign. The guide approximates it with a mixture of [[Von Mises-Fisher Distribution|von Mises–Fisher]] lobes,
> $$
> \begin{align}
> p_g(\nu \mid x) = \sum_{i=1}^K \lambda_i(x)\,v\big(\nu; m_i(x), \kappa_i(x)\big),
> \end{align}
> $$
> whose parameters are output by a small network on a multiresolution grid. It is trained online by minimizing $\mathrm{KL}(p^\star \,\|\, p_g)$ on the walks' own estimates.

# Properties
- **Unbiased while learning.** Within a batch the guide is fixed and each direction is divided by the density it was drawn from, so training walks also count toward the answer.[^1]
- **Folding at reflecting walls.** Only directions into $\Omega$ are valid. Mirror the outside mass back with $\nu^{R} = \nu - 2(\nu\cdot n)n$: $p_g(\nu) = V(\nu) + V(\nu^R)$ for $\nu\cdot n < 0$. A cosine factor, as in rendering, would be wrong here, since grazing directions that run along the wall can carry the most.[^1]
- **Defensive mixture.** One-sample [[Multiple Importance Sampling|MIS]] with uniform, $\tilde p = c\,p_g + (1-c)\,p_u$, bounds the weight by $p_u/\tilde p \le 1/(1-c)$. So whatever the guide learned, a step costs at most $1/(1-c)$ times uniform's second moment.[^1]
- **Limits.** A density $\propto |u|$ cannot remove the variance from sign changes of $u$; only the direction is guided. The guide is learned for one problem, so an inverse problem that changes $g$ or $\Omega$ every iteration must relearn it or reuse it.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L22: Variance Reduction and Acceleration (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Huang, Ling, Zhao & Xu (2025), *Guiding-Based Importance Sampling for Walk on Stars*, SIGGRAPH.
