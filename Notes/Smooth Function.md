---
tags:
  - mathematics
  - differential_geometry
---

# Definition

> [!info] Definition 1 (Smooth [[Function]])[^1]
> Let $U \subseteq \mathbb{R}^n$ be an [[Open Set]]. A [[Real-Valued Function|real-valued function]] $f : U \to \mathbb{R}$ is smooth (infinitely differentiable, of class $C^{\infty}$) if all its [[Partial Derivative|partial derivatives]] of all orders exist and are continuous on $U$. The set of such functions is denoted $C^{\infty}(U)$.

O'Neill calls these functions "differentiable". In standard usage, *differentiable* is weaker (existence of the total derivative, see [[Differentiable Function]]), and $C^k$ means partial derivatives up to order $k$ exist and are continuous; O'Neill's "differentiable" is $C^{\infty}$. O'Neill also adopts the convention that "function" means "smooth real-valued function" unless stated otherwise.[^2]

The domain need only be open because differentiation is local: $\frac{\partial f}{\partial x_i}(\mathbf{p})$ depends only on the values of $f$ at points sufficiently near $\mathbf{p}$, and an open set contains such a neighbourhood of each of its points.[^3]

# [[Operation]]
- [[Smooth Function Addition]]
- [[Smooth Function Multiplication]]

# Properties
- Sums, products, and real multiples of smooth functions are smooth, so $C^{\infty}(U)$ is a commutative [[Algebra of Functions|algebra]] over $\mathbb{R}$ under pointwise operations.
- The [[Natural Coordinate Function|natural coordinate functions]] are smooth.

[^1]: [Elementary Differential Geometry](zotero://open-pdf/library/items/F6CCEWIU?page=19&annotation=SNF2FFBF)
[^2]: [Elementary Differential Geometry](zotero://open-pdf/library/items/F6CCEWIU?page=20&annotation=RVK4PSW6)
[^3]: [Elementary Differential Geometry](zotero://open-pdf/library/items/F6CCEWIU?page=20&annotation=7F4ZTMU7)
