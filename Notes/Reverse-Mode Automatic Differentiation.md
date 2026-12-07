---
tags:
  - computer_science
  - numerical_analysis
---

# Definition
> [!info] Reverse-Mode Automatic Differentiation[^1]
> [[Automatic Differentiation]] that, for one output $y$, carries an *adjoint* $\bar v_j = \partial y / \partial v_j$ (one number per value) and sweeps the computational graph backward:
> $$
> \begin{align}
> \bar v_j = \sum_{i \succ j} \frac{\partial\varphi_i}{\partial v_j}\,\bar v_i \quad \text{(over the consumers of } v_j), \qquad \bar y = 1, \qquad \bar\theta = \nabla_\theta y .
> \end{align}
> $$
> One pass computes one vector–[[Jacobian Matrix|Jacobian]] product $\bar y^\top J$, i.e. the whole gradient of a scalar loss, at $\lesssim 4\times$ the cost of evaluating the function, *independent of the number of inputs* $n$ (the cheap gradient principle).

**The price.** $\bar v_j$ sums over the consumers of $v_j$, which have not yet run when $v_j$ is computed. So the backward sweep can start only after the forward (primal) pass has finished, and every intermediate value that the local partials need must be recorded on a *tape*. Memory scales with the length of the computation, not with the number of variables. A fan-out in the forward graph becomes a fan-in (a sum of adjoints) in the reverse sweep.

# Properties
- **Cost model** for $F : \mathbb{R}^n \to \mathbb{R}^m$: the full Jacobian costs $\propto m$ reverse passes, versus $\propto n$ for [[Forward-Mode Automatic Differentiation|forward mode]]. Reverse mode suits many inputs and one loss, which is the setting of inverse problems with $10^4$–$10^7$ parameters ([[Reverse-Mode Automatic Differentiation for High-Dimensional Gradients]]).[^1]
- **Through loops.** For $u_{k+1} = \Phi(u_k, \theta)$, $k = 0, \dots, K-1$, seeding $\bar u_K$ gives the backward-in-time recursion
$$
\begin{align}
\bar u_k = \Phi_u(u_k, \theta)^\top\,\bar u_{k+1}, \qquad \bar\theta = \sum_k \Phi_\theta(u_k, \theta)^\top\,\bar u_{k+1},
\end{align}
$$
which needs every $u_k$ in reverse order. Storing them is the memory wall that [[Gradient Checkpointing]] trades against recomputation.[^1]
- **Through a solve.** When a value is defined by an equation rather than computed, the tape is the wrong object; the [[Adjoint State Method]] is reverse mode through the implicit function theorem.[^1]
- **Names.** Adjoint mode / the tape (AD texts); `vjp`, `backward()` (JAX, PyTorch); [[Backpropagation]] (machine learning); adjoint state method, adjoint model (scientific computing); costate, Lagrange multipliers (optimal control).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
