---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Projected Walk on Spheres[^1]
> A walk-on-spheres solver for a surface PDE $\Delta_S u = -f$ on a curved surface $S \subset \mathbb{R}^3$ (with $\Delta_S$ the Laplace–Beltrami operator). It rests on the **closest-point identity**: extend $u$ off $S$ by its value at the closest point, $\bar u(x) = u(\mathrm{cp}(x))$; then on $S$,
> $$
> \begin{align}
> \Delta_S u = \Delta \bar u .
> \end{align}
> $$
> Each step is a [[Walk on Spheres]] step in the ambient $\mathbb{R}^3$, after which the landing point is projected back onto $S$ by a closest-point query.

# Properties
- **Bias.** $\bar u$ is not harmonic off $S$; only its Laplacian *on* $S$ is correct. So the mean value identity holds only to leading order in the radius, and only where the projection is smooth. The radius is a bias knob as well as a step size.[^1]
- Reuses the closest-point query that walk on spheres already accelerates.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L21: Boundary Conditions and General Operators (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Sugimoto, King, Hachisuka & Batty (2024), *Projected Walk on Spheres: A Monte Carlo Closest Point Method for Surface PDEs*, SIGGRAPH Asia; Ruuth & Merriman (2008), *A Simple Embedding Method for Solving Partial Differential Equations on Surfaces*, J. Comput. Phys. 227(3).
