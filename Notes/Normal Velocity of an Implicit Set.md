---
tags:
  - mathematics
  - calculus
---

# Definition
> [!info] Normal Velocity of an Implicit Set[^1]
> For a moving hypersurface given implicitly, $\Gamma(\theta) = \{x : \psi(x, \theta) = 0\}$ with $\nabla\psi \ne 0$ on it, the unit normal is $n = \nabla\psi/|\nabla\psi|$ and the **normal velocity** is
> $$
> \begin{align}
> V = v\cdot n = -\frac{\partial\psi/\partial\theta}{|\nabla\psi|},
> \end{align}
> $$
> obtained by differentiating $\psi(x(\theta), \theta) = 0$ along any point that stays on $\Gamma$: $\nabla\psi\cdot v + \partial_\theta\psi = 0$.

$V$ is determined by $\psi$ alone. The tangential part of the velocity, which the condition does not fix, never enters the derivative of an integral ([[Reynolds Transport Theorem]]).

# Properties
- The one-dimensional case is $\dot x^\star = -\partial_\theta\psi/\partial_x\psi$ ([[Leibniz Integral Rule]]).[^1]
- $V$ blows up where $|\nabla\psi| \to 0$, i.e. where the condition becomes tangent; boundary-sampling estimators carry this denominator.[^1]
- For a [[Signed Distance Function]] $\phi$, $|\nabla\phi| = 1$, so $V = -\partial_\theta\phi$.[^2]
- For paths of fixed length $\tau = s$, $V_\tau = -\partial_\theta\tau/\|\nabla\tau\|$ ([[Time-Gated Path Integral]]).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L06: Leibniz, Reynolds, and the Interior/Boundary Decomposition (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L16: Representations and the Estimators Hiding Inside Them (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
