---
tags:
  - computer_science
  - numerical_analysis
---

# Definition
> [!info] Forward-Mode Automatic Differentiation[^1]
> [[Automatic Differentiation]] that carries a *tangent* $\dot v_i = \partial v_i / \partial\theta \cdot \dot\theta$ beside every value and updates it as each operation runs:
> $$
> \begin{align}
> \dot v_i = \sum_{j \prec i} \frac{\partial\varphi_i}{\partial v_j}\,\dot v_j, \qquad \dot\theta \text{ seeded (e.g. } \dot\theta = e_k).
> \end{align}
> $$
> One pass computes one [[Jacobian Matrix|Jacobian]]–vector product $J\dot\theta$ (a directional derivative) of $F : \mathbb{R}^n \to \mathbb{R}^m$, at $\lesssim 2.5\times$ the cost of evaluating $F$.

**Dual numbers.** Replacing each scalar $a$ by $a + \dot a\,\epsilon$ with $\epsilon^2 = 0$ and overloading the arithmetic implements forward mode: $f(a + \dot a\epsilon) = f(a) + f'(a)\,\dot a\,\epsilon$.

# Properties
- **Cost.** The full Jacobian costs work $\propto n$: $n$ scalar passes, or one pass with $n$-wide tangents. It suits few inputs and many outputs.[^1]
- **Memory.** One tangent per live value ($n$ if vectorized), no tape, and no graph: each tangent is computed as its operation runs, knowing nothing about later operations.[^1]
- **Through a solve.** If the state $u$ is defined implicitly by $g(u, \theta) = 0$, differentiating the constraint gives the forward sensitivity equations $g_u\,u_\theta = -g_\theta$, i.e. $g_u\,\dot u = -g_\theta\,\dot\theta$: one linear solve per direction, so $n$ solves for the full state sensitivity $u_\theta$. Scientific computing calls this forward sensitivity analysis, or the tangent linear model.[^1]
- Counterpart of [[Reverse-Mode Automatic Differentiation]], which pays per output instead of per input.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
