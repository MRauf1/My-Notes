---
tags:
  - computer_science
  - computer_graphics
---

# Definition
> [!info] Sphere Tracing[^1]
> Ray intersection against a [[Signed Distance Function|signed distance field]]: along $x_t = o + t\omega$, start at $t_0 = 0$ and step by the distance,
> $$
> \begin{align}
> t_{i+1} = t_i + \phi(x_{t_i}),
> \end{align}
> $$
> stopping at a hit when $\phi < \varepsilon$, or at a miss when the ray leaves the scene. Since no surface lies within $|\phi|$ of a point, a step of that length cannot jump over a surface.

# Properties
- A ray aimed at a surface arrives in a few steps; a ray that **grazes** a surface takes many short steps near the tangent point ($\phi$ small, never zero) and then moves on. The trail of points, distances and normals $\nabla\phi$ it leaves contains a boundary test for silhouettes ([[Differentiable SDF Rendering]]).[^1]
- **Differentiable sphere tracing** differentiates the hit by the implicit function theorem, $\partial_\theta t = -\partial_\theta\phi/(n\cdot\omega)$, which moves the hit but never the outline: it gives the interior term only ([[Reynolds Transport Theorem]]).[^1]
- The ray-marching analogue of [[Walk on Spheres]]: both step by the distance to the boundary.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L16: Representations and the Estimators Hiding Inside Them (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
