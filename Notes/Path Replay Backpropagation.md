---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Path Replay Backpropagation[^1]
> A constant-memory, linear-time reverse-mode differentiation of a light-transport walk. For a walk with throughputs $\beta_k$, step weights $w_k$ ($\beta_{k+1} = \beta_k w_k$), emission $e_k$ collected at every vertex, total $L = \sum_k\beta_k e_k$ and prefix $S_k = \sum_{j \le k}\beta_j e_j$, the adjoint of the throughput satisfies $\bar\beta_k = e_k + w_k\bar\beta_{k+1}$ and equals the **suffix**
> $$
> \begin{align}
> R_k = \bar\beta_{k+1} = \frac{L - S_k}{\beta_{k+1}},
> \end{align}
> $$
> the incident radiance this walk realized beyond vertex $k$. So: pass 1 runs the walk and keeps $L$ and the seed; pass 2 replays the same walk from the seed, subtracts each path's contribution as it ends, and scatters $\partial_I\mathcal{L}\cdot(L - S_k)\,\partial_\theta\log w_k$ into the parameters at each vertex.

The loss gradient is a path integral, $\partial_\theta\mathcal{L} = \int_\Omega\sum_q(\partial_I\mathcal{L})[q]\,\partial_\theta(h_q f)\,d\mu$: a vector–Jacobian product computed path by path, so the pixels × parameters Jacobian is never formed. Each factor's adjoint is the whole path's $f/p$ divided by that factor, times the filtered gradient image, which is known only when the path ends; replay recovers it from the total. This uses the structure of the estimator (a sum of products), not of the code. Unlike [[Gradient Checkpointing|checkpointing]], which still sweeps backward, replay sweeps forward.

# Properties
- **Three places to get the suffix.** The tape ([[Reverse-Mode Automatic Differentiation|reverse-mode AD]]: $N$ states per walk); a second simulation (radiative backpropagation: a fresh walk per vertex, quadratic, or biased with $R_k := 1$, which can flip the gradient's sign); or the same walk again (replay: one number and a seed, $2N$ steps, AD's numbers to rounding).[^1]
- **Costs and limits.** About $1.6$–$2.8\times$ AD's time at a hundredth of the memory. In practice it takes three passes, since $\partial_I\mathcal{L}$ comes from a decorrelated primal render. The subtraction $L - S_k$ can suffer catastrophic cancellation. It assumes static discontinuities (no boundary term); an *attached* variant handles specular chains.[^1]
- **In PDE solvers.** The same replay gives constant-memory derivatives of walk-on-spheres estimators with multiplicative weights ([[Differential Walk on Spheres]]).[^2]

# Questions
> [!question]- Derive the suffix identity $\bar\beta_{k+1} = (L - S_k)/\beta_{k+1}$ from $L = \sum_k\beta_k e_k$ with $\beta_{k+1} = \beta_k w_k$.
> Every term $\beta_j e_j$ with $j > k$ contains $\beta_{k+1}$ as a factor, since $\beta_j = \beta_{k+1}\prod_{i=k+1}^{j-1}w_i$. Treating $\beta_{k+1}$ as the variable, $\partial L/\partial\beta_{k+1} = \sum_{j \ge k+1}\beta_j e_j/\beta_{k+1} = (L - S_k)/\beta_{k+1}$. Equivalently, reverse-mode accumulation gives $\bar\beta_k = e_k + w_k\bar\beta_{k+1}$, and the closed form satisfies it: $e_k + w_k\,\frac{L - S_k}{\beta_{k+1}} = e_k + \frac{L - S_k}{\beta_k} = \frac{L - S_{k-1}}{\beta_k}$. So the backward recursion's values are available in a forward pass from the total, which is why replay needs no tape.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L14: Reusing Computation — Memory, Replay, and Amortization (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Vicini, Speierer & Jakob (2021), *Path Replay Backpropagation: Differentiating Light Paths using Constant Memory and Linear Time*, ACM TOG 40(4).
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L23: Differentiating Grid-Free Solvers (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
