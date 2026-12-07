---
tags:
  - mathematics
  - optimization
---

# Definition
> [!abstract] Proposition (Bias and Variance of a Noisy Gradient Descent)[^1]
> Descend a quadratic bowl $\mathcal{L}(\theta) = \tfrac{\mu}{2}(\theta - \theta^\star)^2$ with a gradient estimate $g_t = \nabla\mathcal{L}(\theta_t) + b + \varepsilon_t$ (bias $b$, zero-mean noise of variance $V$) at step size $\eta$, $0 < \eta\mu < 2$. Then
> $$
> \begin{align}
> \mathbb{E}[\theta_t] - \theta^\star \to -\frac{b}{\mu}, \qquad \mathrm{Var}[\theta_t] \to \frac{\eta V}{2\mu - \eta\mu^2} \approx \frac{\eta V}{2\mu}, \qquad \text{steps to converge} \propto \frac{1}{\eta\mu}.
> \end{align}
> $$

**Proof.** The mean obeys $m_{t+1} - \theta^\star = (1 - \eta\mu)(m_t - \theta^\star) - \eta b$, with fixed point $-b/\mu$. The variance obeys $v_{t+1} = (1 - \eta\mu)^2 v_t + \eta^2 V$, with fixed point $\eta^2V/(1 - (1-\eta\mu)^2)$.

**Bias costs an offset, once**: it does not depend on $\eta$ and no step size removes it, but it does not grow with the run, and a bias that comes from a smoothing kernel can be annealed to zero. **Variance costs steps, every step**: the jitter shrinks only with $\eta$, and then the run takes $1/(\eta\mu)$ times longer. So descent tolerates a controllable bias much better than variance.

# Properties
- **A bias you choose versus a bias you inherit.** A smoothing width $\sigma$ ([[Gaussian Smoothing Gradient]]) or the variance term of [[Variance-Aware Inverse Rendering]] is a knob that can be annealed. A dropped boundary term (a [[Pathwise Derivative Estimator|pathwise gradient]] through a discontinuous simulator, "empirical bias" in Suh et al. 2022) has zero variance but leads to a different minimum.[^1]
- Unlike the [[Bias-Variance-MSE Decomposition of an Estimator|bias–variance decomposition]] of a single estimate, here the two errors are consumed by an iteration and enter the result differently.[^1]

# Questions
> [!question]- Why can a descent tolerate a biased gradient better than a noisy one at a fixed compute budget, and when does this fail?
> With bias $b$ the iterate converges to an offset $-b/\mu$ that is independent of $\eta$ and of the number of steps; if the bias comes from a tunable approximation (e.g. a smoothing width), it can be driven to zero as the run proceeds. Noise of variance $V$ leaves a stationary spread $\approx\eta V/(2\mu)$, which shrinks only by lowering $\eta$, and that multiplies the number of steps by $1/(\eta\mu)$: variance is paid in every iteration. It fails when the bias is not a knob (an inherited, structural bias such as a missing boundary term), which shifts the minimizer permanently, possibly to a different basin.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L15: Approximate and Surrogate Gradients (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Suh, Simchowitz, Zhang & Tedrake (2022), *Do Differentiable Simulators Give Better Policy Gradients?*, ICML.
