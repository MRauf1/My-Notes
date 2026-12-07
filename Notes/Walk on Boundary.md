---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Walk on Boundary[^1]
> A grid-free Monte Carlo method that writes $u$ as a **layer potential**: a density on $\partial\Omega$ spread into $\Omega$ by the free-space kernel. The density solves a boundary integral equation on $\partial\Omega$ alone; expanding its Neumann series gives a random walk that jumps **from boundary point to boundary point** along rays through the domain.

# Properties
- **What it buys.** There is no ε-shell and no closest-point query, only ray queries. Neumann, Robin and exterior problems fit into one form, and every step lands on the boundary, so a walk is a reusable path of boundary points.[^1]
- **Where it stalls.** On a nonconvex domain a ray crosses $\partial\Omega$ several times and the kernel changes sign from one crossing to the next. Keeping one random crossing and multiplying by their number makes the weights grow and cancel along the walk. Truncating the walk tames the variance but leaves a bias. The method is reliable on convex domains, where every ray crosses once.[^1]
- [[Walk on Stars]] avoids the problem by using regions that every ray from $x$ leaves exactly once.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L21: Boundary Conditions and General Operators (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Sabelfeld & Simonov (1994), *Random Walks on Boundary for Solving PDEs*, VSP; Sugimoto, Chen, Jiang, Batty & Hachisuka (2023), *A Practical Walk-on-Boundary Method for Boundary Value Problems*, ACM TOG 42(4).
