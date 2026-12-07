---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!abstract] Theorem (Differential Path Integral)[^1]
> Pull every vertex of the [[Path Integral (Light Transport)|path integral]] back through a motion $x_n = X(p_n, \theta)$ from reference surfaces (the **material form**):
> $$
> \begin{align}
> I(\theta) = \int_{\hat\Omega}\hat f(\bar p;\theta)\,d\mu(\bar p), \qquad \hat f := f\big(X(\bar p, \theta);\theta\big)\prod_{n=0}^N J(p_n, \theta), \qquad \hat\Omega = \bigcup_{N \ge 1}\mathcal{B}^{N+1}.
> \end{align}
> $$
> The domain no longer moves, and at a frozen $\bar p$ every factor is smooth in $\theta$ except visibility. Hence
> $$
> \begin{align}
> \frac{dI}{d\theta} = \underbrace{\int_{\hat\Omega}\frac{\partial\hat f}{\partial\theta}\,d\mu(\bar p)}_{\text{interior path integral}} + \underbrace{\int_{\partial\hat\Omega(\theta)}\Delta\hat f\,V\,d\mu'(\bar p)}_{\text{boundary path integral}},
> \end{align}
> $$
> where the **boundary path space** $\partial\hat\Omega(\theta)$ consists of paths with one segment grazing a surface ($x_K$ on a visibility-boundary curve, with length measure $d\mu'$ there); $\Delta\hat f = \pm\hat f$ (one side is dark); and $V$ is the curve's normal speed *within the reference surface*.

What no motion of surfaces can freeze is a line of sight. Far ends of segments, vertex velocities, and the near side of an outline all become interior terms; only visibility remains in the boundary term ([[Reynolds Transport Theorem|three forms, one derivative]]).

# Properties
- **Interior estimator: any sampler, then freeze.** With $\mathcal{B} = \mathcal{M}(\theta_0)$, sample $\bar x = \bar p$ by any forward strategy (path tracing, next-event, [[Bidirectional Path Tracing|bidirectional]], [[Multiple Importance Sampling|MIS]]), freeze it, and return $\partial_\theta\hat f/p$, differentiating through $X$ and $J$ ($J = 1$ but $\dot J \ne 0$). This is the [[Detached Derivative Estimator|detached]] order, made exact by the change of variables.[^1]
- **Boundary estimator: build the path from the middle.** Factor around the grazing segment into source and detector subpaths, and change variables to a point $x_B$ on an edge and a direction $\omega_B$ (Jacobian $J_B$). Then sample an edge point, sample a direction, cast both ways, and grow the subpaths by any strategy. The silhouette test disappears, and the result is one path per boundary sample rather than $O(K^2)$ side paths.[^1]
- **Costs.** A good density over edges × directions (guiding; [[Boundary Integral Guiding]]); $J_B$ is singular at grazing incidence; and a motion $X$ must be supplied for every surface. The boundary term is not reciprocal.[^1]
- **Participating media.** Volume vertices have $J = \det\nabla_p X$, and the boundary segment's ends may each be on a surface or in the volume (four kinds); for a volume end the discontinuity set is a surface in the reference volume. A motion must also be supplied *inside* the medium; the derivative does not depend on it, but the split and the variance do.[^1]
- **Implicit geometry.** For level sets there are no edges to enumerate: for a segment to a pinhole sensor at $x_N$, the outline is $\{\phi = 0\} \cap \{\nabla\phi\cdot(x_N - x) = 0\}$, found by casting from the bounding box. With $|\nabla\phi| = 1$, $V = -\partial_\theta\phi$.[^1]

# Questions
> [!question]- In the material form of path space, why is visibility the only remaining discontinuity, and why can no choice of motion remove it?
> Pulling each vertex back to a fixed reference surface makes the domain a fixed product of surfaces, and emission, scattering kernels, geometry terms and Jacobians are all smooth functions of $\theta$ at a frozen $\bar p$ (under the assumptions: no ideal specular surfaces, continuous $L_e$, $W_e$, $f_s$). A mesh rim or edge is a fixed curve in $\mathcal{B}$, so it does not move. Visibility $\mathbb{V}(x_{n-1}\leftrightarrow x_n)$ depends on whether the line between two vertices on two *different* surfaces is blocked by a *third*. A motion of each surface separately carries surfaces, not the relative configuration of three of them, so the grazing set moves through material coordinates at a speed set by their relative motion ($\dot u^\star = -v/J$ for a shadow edge). Freezing it would require a motion that depends on pairs of points along a line of sight, which is the warped-area idea ([[Warped-Area Reparameterization]]).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L08: Differential Path Integral (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Zhang, Miller, Yan, Gkioulekas & Zhao (2020), *Path-Space Differentiable Rendering*, ACM TOG 39(4); Zhang, Yu & Zhao (2021), *Path-Space Differentiable Rendering of Participating Media*, ACM TOG 40(4).
