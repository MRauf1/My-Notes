---
tags:
  - mathematics
  - optimization
  - monte_carlo_methods
---

# Definition
> [!abstract] Theorem (Gradient of a Gaussian-Smoothed Objective)[^1]
> Let $\mathcal{L}_\sigma = \kappa_\sigma * \mathcal{L}$ be the convolution of an objective with a Gaussian $\kappa_\sigma = \mathcal{N}(0, \sigma^2 I)$ over the **parameters**. Then
> $$
> \begin{align}
> \partial_\theta\mathcal{L}_\sigma(\theta) = \underbrace{\int\kappa_\sigma(\tau)\,\partial_\theta\mathcal{L}(\theta + \tau)\,d\tau}_{\text{pathwise}} = \underbrace{\int\mathcal{L}(\theta + \tau)\,\frac{\tau}{\sigma^2}\,\kappa_\sigma(\tau)\,d\tau}_{\text{score}} .
> \end{align}
> $$
> The score form needs no derivative of $\mathcal{L}$; it is the [[Score Function Gradient Estimator]] with $p_\theta(x) = \kappa_\sigma(x - \theta)$, whose score is $\tau/\sigma^2$. It has no boundary term even for discontinuous $\mathcal{L}$, because in the variable of integration nothing moves with $\theta$.

**One identity, five names.** Subtracting the baseline $\mathcal{L}(\theta)$ (valid since $\mathbb{E}\tau = 0$) gives the Nesterov–Spokoiny random-direction oracle $g = \big(\mathcal{L}(\theta + \sigma u) - \mathcal{L}(\theta)\big)u/\sigma$, $u \sim \mathcal{N}(0, I_n)$. Pairing $\pm\tau$ makes it a central difference; $\pm1$ directions give SPSA (Spall 1992); a population with rank-transformed losses gives [[Evolution Strategy|evolution strategies]]; coordinate directions give [[Zeroth-Order Optimization|finite differences]].

# Properties
- **Why smooth.** On a plateau the exact gradient is correctly zero and points nowhere (e.g. a disk not overlapping its target), while $\partial_\theta\mathcal{L}_\sigma \ne 0$. Smoothing also helps when the forward model is a black box or has discrete parameters, or when the exact gradient costs more than it is worth.[^1]
- **The price: a different minimizer.** At a kink the minimizer moves toward the gentler side by $O(\sigma)$; for smooth $\mathcal{L}$ by $O(\sigma^2)$; and $|\mathcal{L}_\sigma - \mathcal{L}| \le \sigma L_0\sqrt n$ for an $L_0$-Lipschitz $\mathcal{L}$. So $\sigma$ is annealed toward zero over the run, like tempering a sampler.[^1]
- **The dimension price** (Nesterov & Spokoiny 2017). For $\nabla\mathcal{L}$ with Lipschitz constant $L_1$,
$$
\begin{align}
\mathbb{E}\|g\|^2 \le 2(n+4)\|\nabla\mathcal{L}\|^2 + \frac{\sigma^2}{2}L_1^2(n+6)^3, \qquad \|\nabla\mathcal{L}_\sigma - \nabla\mathcal{L}\| \le \frac{\sigma}{2}L_1(n+3)^{3/2}.
\end{align}
$$
One draw estimates one direction, so descent needs at most about $n$ times more iterations; $\sigma$ must shrink with $n$. The way out at scale is locality (per-pixel estimates involving few parameters), not a better kernel.[^1]
- **In rendering** (Fischer & Ritschel 2023, plateau-reduced path tracing). Convolve the rendering equation over the parameters and use the score form with forward renders only: draw $\tau \propto |\partial\kappa|$ by positivization ($\tau = \sqrt{-2\sigma^2\ln\xi}$) and pair it with $-\tau$, since the integrand is odd, giving $\sum_i\big(P(\theta + \tau_i) - P(\theta - \tau_i)\big)/N$. It beat the pathwise (exact-gradient-under-kernel) form and was about $8\times$ faster per iteration than a reparameterized renderer, on tasks built to have plateaus.[^1]
- A learned surrogate of $\mathcal{L}_\sigma$ moves the variance into the fit ([[Learned Local Surrogate Gradient]]). How descent tolerates the resulting bias: [[Bias-Variance Tradeoff for Gradient Descent]].

# Questions
> [!question]- Derive the score form of $\partial_\theta\mathcal{L}_\sigma$ and explain why it has no boundary term even when $\mathcal{L}$ jumps.
> Write $\mathcal{L}_\sigma(\theta) = \int\kappa_\sigma(s - \theta)\,\mathcal{L}(s)\,ds$. The integration variable $s$ and the integrand's jumps (which are functions of $s$ only) do not move with $\theta$; only the smooth kernel does. So differentiation passes under the integral (dominated convergence applies to $\partial_\theta\kappa_\sigma$): $\partial_\theta\mathcal{L}_\sigma = \int\partial_\theta\kappa_\sigma(s - \theta)\,\mathcal{L}(s)\,ds = \int\frac{s - \theta}{\sigma^2}\kappa_\sigma(s - \theta)\,\mathcal{L}(s)\,ds$, and with $\tau = s - \theta$ this is $\mathbb{E}_\tau[\mathcal{L}(\theta + \tau)\,\tau/\sigma^2]$. In the pathwise form ($s = \theta + \tau$, attached), the jumps of $\mathcal{L}(\theta + \tau)$ move with $\theta$, and the boundary term sits inside $\partial_\theta\mathcal{L}$.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L15: Approximate and Surrogate Gradients (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Nesterov & Spokoiny (2017), *Random Gradient-Free Minimization of Convex Functions*, Found. Comput. Math. 17; Fischer & Ritschel (2023), *Plateau-Reduced Differentiable Path Tracing*, CVPR.
