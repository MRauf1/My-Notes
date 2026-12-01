---
tags:
  - mathematics
  - differential_geometry
---

# Definition

> [!info] Definition 1 (Natural Coordinate [[Function]])[^1]
> The natural coordinate functions of $\mathbb{R}^3$ are the [[Real Number|real-valued]] functions $x, y, z : \mathbb{R}^3 \to \mathbb{R}$ such that for each [[Point]] $\mathbf{p} = (p_1, p_2, p_3) \in \mathbb{R}^3$
> $$
> \begin{align}
> x(\mathbf{p}) = p_1, \quad y(\mathbf{p}) = p_2, \quad z(\mathbf{p}) = p_3
> \end{align}
> $$
> In index notation $x_1 = x$, $x_2 = y$, $x_3 = z$, so $x_i(\mathbf{p}) = p_i$ and
> $$
> \begin{align}
> \mathbf{p} = (p_1, p_2, p_3) = (x_1(\mathbf{p}), x_2(\mathbf{p}), x_3(\mathbf{p}))
> \end{align}
> $$

> [!info] Definition 2 (Natural Coordinate Functions of $\mathbb{R}^n$)[^2]
> The natural coordinate functions of [[Euclidean n-Space]] are $x_i : \mathbb{R}^n \to \mathbb{R}$, $x_i(\mathbf{p}) = p_i$ for $i = 1, \dots, n$, i.e., the coordinate projections.

Natural coordinate functions are a type of [[Euclidean Coordinate Function]].

O'Neill writes the index as a subscript. In modern differential geometry (Lee, do Carmo's manifold texts, physics) coordinate functions carry upper indices, $x^1, \dots, x^n$, so that the Einstein summation convention pairs them with lower-index components of covectors.

# Properties
- Each $x_i$ is a [[Linear Map]] $\mathbb{R}^n \to \mathbb{R}$ and hence a [[Smooth Function]]; $\partial x_i / \partial x_j = \delta_{ij}$ ([[Kronecker Delta]]).
- A function $f$ on $\mathbb{R}^n$ is written $f = f(x_1, \dots, x_n)$, meaning $f(\mathbf{p}) = f(x_1(\mathbf{p}), \dots, x_n(\mathbf{p}))$.

[^1]: [Elementary Differential Geometry](zotero://open-pdf/library/items/F6CCEWIU?page=19&annotation=IJSZ7XWF)
[^2]: [Elementary Differential Geometry](zotero://open-pdf/library/items/F6CCEWIU?page=20&annotation=2Y4QKBI7)
