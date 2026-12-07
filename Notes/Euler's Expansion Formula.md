---
tags:
  - mathematics
  - calculus
---

# Definition
> [!abstract] Theorem (Euler's Expansion Formula)[^1]
> Let $X(p, \theta)$ be a smooth motion of a reference domain with deformation gradient $\nabla_p X$, Jacobian $J = \det\nabla_p X > 0$, and velocity $v = \partial_\theta X$ (viewed as a field on the current domain). Then
> $$
> \begin{align}
> \dot J = J\,\operatorname{div} v .
> \end{align}
> $$
> Divergence is the rate of change of volume under a flow.

**Proof.** By Jacobi's formula for the derivative of a determinant, $\dot J = J\,\operatorname{tr}\big((\nabla_p X)^{-1}\,\partial_\theta\nabla_p X\big)$, and $\partial_\theta\nabla_p X = \nabla_p v = (\nabla_x v)\,\nabla_p X$. So the trace is $\operatorname{tr}(\nabla_x v) = \operatorname{div} v$. In one dimension, $J = \partial_p X$ and $\dot J = \partial_p v = (\partial_x v)\,J$.

# Properties
- Step 2 of the proof of the [[Reynolds Transport Theorem]]: after pulling back to the reference domain, $\partial_\theta[f(X, \theta)\,J] = \dot f\,J + f\,J\operatorname{div} v$, which pushes forward to $\partial_\theta f + \operatorname{div}(f v)$.[^1]
- On a surface, the area element obeys $\frac{d}{d\theta}dA = (\operatorname{div}_{\mathcal{M}}v)\,dA$ with the surface divergence ([[Surface Transport Theorem]]).[^1]
- Uses the [[Divergence of Vector Field|divergence]] of the velocity field.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L06: Leibniz, Reynolds, and the Interior/Boundary Decomposition (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
