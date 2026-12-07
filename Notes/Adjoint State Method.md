---
tags:
  - computer_science
  - numerical_analysis
  - optimization
---

# Definition
> [!abstract] Theorem (Adjoint State Method)[^1]
> Let the state $u \in \mathbb{R}^N$ be defined implicitly by $g(u, \theta) = 0$ with $g_u = \partial g / \partial u$ invertible ($N \times N$) and $\theta \in \mathbb{R}^n$, e.g. a linear system $A(\theta)u = b(\theta)$ or a discretized PDE. For a downstream cotangent $\bar u = \partial y / \partial u$, the gradient $\bar\theta = \nabla_\theta y$ is
> $$
> \begin{align}
> \bar\theta = u_\theta^\top\,\bar u = -g_\theta^\top\,g_u^{-\top}\,\bar u, \qquad\text{computed as}\qquad g_u^\top\,\lambda = -\bar u, \quad \bar\theta = g_\theta^\top\,\lambda,
> \end{align}
> $$
> where $u_\theta = -g_u^{-1}g_\theta$ is the state sensitivity (implicit function theorem). The *adjoint state* $\lambda$ is the state's cotangent pulled back through the equation. The cost is **one transposed solve, independent of $n$**, then $n$ inner products; the $N \times n$ matrix $u_\theta$ is never formed.

Of the three factors $g_\theta^\top\, g_u^{-\top}\, \bar u$, everything depends on which pair is multiplied first. Forming $u_\theta = -g_u^{-1}g_\theta$ first ([[Forward-Mode Automatic Differentiation|forward sensitivities]]) costs one solve per parameter, $n$ solves. Contracting $g_u^{-\top}\bar u$ first costs one solve. $g_\theta$ is also $N \times n$, but it costs no solve. This is [[Reverse-Mode Automatic Differentiation|reverse mode]] with one node made wider: differentiate the *equation* the solver solved, not the iterations it ran. Taping a conjugate-gradient solver would record every iteration, which is correct but absurd.

# Properties
- **History.** Lions (1971) in optimal control and Chavent (1974) in parameter identification, before "backpropagation" was a word; used in aerodynamic wing design by 1988.[^1]
- **Loops to convergence.** AD through a fixed-point iteration differentiates the $K$-step map, not the fixed point; the adjoint method of the fixed-point equation gives the exact derivative ([[Automatic Differentiation]]).[^1]
- **Lagrangian form.** $\lambda$ is the Lagrange multiplier of the constraint $g(u, \theta) = 0$ in $\mathcal{L} = y(u) + \lambda^\top g(u, \theta)$: stationarity in $u$ gives the adjoint equation, and $\bar\theta = \partial_\theta\mathcal{L} = g_\theta^\top\lambda$. In optimal control, $\lambda$ is the costate.[^2]
- Monte Carlo solvers have no equation to differentiate, only a program, so this method does not apply directly to them, and memory ([[Gradient Checkpointing]]) is their binding constraint.[^1]

# Questions
> [!question]- For $A u = b(\theta)$ with $A$ fixed and loss cotangent $\bar u$, derive $\bar\theta$ and identify $\lambda$ with the cotangent of $b$, sign included.
> Here $g(u, \theta) = Au - b(\theta)$, so $g_u = A$ and $g_\theta = -b_\theta$. The adjoint equation $A^\top\lambda = -\bar u$ gives $\lambda = -A^{-\top}\bar u$, and $\bar\theta = g_\theta^\top\lambda = -b_\theta^\top\lambda = b_\theta^\top A^{-\top}\bar u$. Since $u = A^{-1}b$, the cotangent of $b$ is $\bar b = A^{-\top}\bar u = -\lambda$. So the adjoint state is minus the cotangent of the right-hand side; the sign comes from writing the constraint as $Au - b = 0$.

> [!question]- Connection: what is the dictionary between the adjoint state method and backpropagation through a feedforward network?
> [[Backpropagation]] is the adjoint state method for the constraint system $g_k(u, \theta) = u_{k+1} - \Phi_k(u_k, \theta_k) = 0$. Here $g_u$ is block lower-bidiagonal with identity diagonal blocks, so the transposed solve $g_u^\top\lambda = -\bar u$ is back-substitution: $\bar u_k = \Phi_{k,u}^\top\,\bar u_{k+1}$, which is the backward pass. In this dictionary the adjoint $\lambda_k$ is (up to sign) the activation gradient $\bar u_{k+1}$, the transposed solve is the backward sweep, and $g_\theta^\top\lambda$ is the per-layer weight gradient $\Phi_{k,\theta}^\top\bar u_{k+1}$. The analogy breaks for general implicit layers: when $g_u$ is not triangular, the transposed solve is a genuine linear solve (as in deep equilibrium models) and cannot be done by one backward sweep.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Added from general knowledge.
