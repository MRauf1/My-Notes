---
tags:
  - computer_science
  - computer_graphics
---

# Definition
> [!info] Signed Distance Function[^1]
> For a surface bounding a region, $\phi(x)$ is the distance from $x$ to the surface, negative inside and positive outside. The surface is its zero [[Level Set|level set]] $\phi = 0$, and no surface point is nearer to $x$ than $|\phi(x)|$.

# Properties
- **Eikonal property.** $|\nabla\phi| = 1$ wherever $\phi$ is differentiable. $\nabla\phi$ points along the line to the nearest surface point $x - \phi\,\nabla\phi$; on the surface it is the unit normal, and off it a normal field filling space, undefined where two surface points tie (the medial axis).[^1]
- **Motion.** If $\phi$ depends on $\theta$, the zero set moves with normal velocity $V = -\partial_\theta\phi$ ([[Normal Velocity of an Implicit Set]] with $|\nabla\phi| = 1$).[^1]
- **Topology is free.** The level set can merge and split (Osher & Sethian 1988), unlike a mesh; after optimization steps $\phi$ is re-distanced (e.g. by fast sweeping) to restore $|\nabla\phi| = 1$.[^1]
- **A distance bound for free.** $|\phi|$ is the distance query that [[Walk on Spheres]] and [[Sphere Tracing]] need; for any $\phi$ with $|\nabla\phi| \le 1$, $|\phi|$ is a lower bound. Combining signed functions by $\min$ (union) and $\max$ (intersection) keeps it a bound.[^2]
- **For differentiable rendering**, $|\phi|$ and $n\cdot\omega$ provide a boundary test at every point of space, so the field carries its own warp ([[Differentiable SDF Rendering]]).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L16: Representations and the Estimators Hiding Inside Them (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L20: Walk on Spheres in Depth (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
