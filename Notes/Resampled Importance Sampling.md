---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Resampled Importance Sampling[^1]
> Draw $M$ candidates $x_m \sim p_c$ from a cheap density and keep one, $y$, with probability $\propto w_m = \hat p(x_m)/p_c(x_m)$, for any **target** $\hat p \ge 0$ that can be evaluated (but not necessarily normalized or sampled). The estimator
> $$
> \begin{align}
> \langle I\rangle = f(y)\,W, \qquad W = \frac{1}{\hat p(y)}\cdot\frac1M\sum_{m=1}^M w_m,
> \end{align}
> $$
> is unbiased for $\int f$ for any $M$, provided $\hat p$ and $p_c$ are positive wherever $f \ne 0$. As $M$ grows, $y$ is distributed as $\hat p/\int\hat p$.

A tournament instead of a [[Markov Chain Monte Carlo|chain]] for densities that can be evaluated but not sampled. $W$ is the *contribution weight*: $\frac1M\sum w_m$ estimates $\int\hat p$, and $1/\hat p(y)$ plays the role of $1/p$.

# Properties
- **Streaming.** Weighted reservoir sampling keeps one survivor, its weight sum and its count (a *reservoir*), so candidates can be processed one at a time.[^1]
- **Reuse (ReSTIR).** A reservoir's survivor with its $W$ can be a candidate for another reservoir (a spatial neighbor's, or the previous frame's), at weight $\hat p_{\text{new}}(y)\,W$: re-weighted because the target changed. Combined in proportion to counts, it stays unbiased where every target is positive. The count accumulates (capped, e.g. at $20M$, to follow a moving scene), and consecutive estimates become correlated.[^1]
- **In inverse rendering.** Gradient descent renders the same integral a thousand times with small changes, so last step's samples are this step's candidates. For the interior term the *primal* $L_e f_s G$ is the right target when $\partial_\theta\hat f = \hat f/\theta$ (e.g. an albedo). Reservoirs live on the surface and ride the mesh, the boundary terms are resampled too, and the reservoirs' average weights give free edge importance sampling. Antithetic pixel pairs must share one reservoir set, or nothing cancels. This is limited to direct illumination and static lights.[^1]
- Also used to seed [[Markov Chain Monte Carlo Boundary Sampling|MCMC boundary chains]] ($\propto F/p$).[^2]

# Questions
> [!question]- Prove that $f(y)\,W$ is unbiased for $\int f$ for one reservoir of $M$ i.i.d. candidates.
> Condition on the candidates $x_1, \dots, x_M$ and let $s = \sum_m w_m$. The survivor is $x_j$ with probability $w_j/s$, and then $W = \frac{s/M}{\hat p(x_j)}$, so $\mathbb{E}[f(y)W \mid x_{1:M}] = \sum_j\frac{w_j}{s}\,f(x_j)\,\frac{s}{M\,\hat p(x_j)} = \frac1M\sum_j\frac{f(x_j)}{p_c(x_j)}$, using $w_j/\hat p(x_j) = 1/p_c(x_j)$. This is the ordinary importance-sampling estimator with $p_c$, whose expectation is $\int f$ when $p_c > 0$ on the support of $f$. Positivity of $\hat p$ where $f \ne 0$ is needed so that every candidate that matters can survive.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L14: Reusing Computation — Memory, Replay, and Amortization (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Talbot et al. (2005); Bitterli et al. (2020), *Spatiotemporal Reservoir Resampling for Real-Time Ray Tracing with Dynamic Direct Lighting*, ACM TOG 39(4); Wang, Wyman, Wu & Zhao (2023), *Amortizing Samples in Physics-Based Inverse Rendering using ReSTIR*, ACM TOG 42(6).
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L11: Estimating Boundary Integrals (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
