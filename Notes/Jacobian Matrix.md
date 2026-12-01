---
tags:
  - mathematics
  - calculus
---

# Definition

> [!info] Definition 1 (Jacobian Matrix)[^2]
> Let $F = (f_1, \dots, f_m) : \mathbb{R}^n \to \mathbb{R}^m$ be a mapping whose components have [[Partial Derivative|partial derivatives]] at $\mathbf{p}$. The Jacobian matrix of $F$ at $\mathbf{p}$ is the $m \times n$ [[Matrix]]
> $$
> \begin{align}
> J_F(\mathbf{p}) = \left(\frac{\partial f_i}{\partial x_j}(\mathbf{p})\right)_{1 \le i \le m,\ 1 \le j \le n}
> = \begin{bmatrix}
> \dfrac{\partial f_1}{\partial x_1} & \dfrac{\partial f_1}{\partial x_2} & \cdots & \dfrac{\partial f_1}{\partial x_n} \\[2mm]
> \dfrac{\partial f_2}{\partial x_1} & \dfrac{\partial f_2}{\partial x_2} & \cdots & \dfrac{\partial f_2}{\partial x_n} \\[1mm]
> \vdots & \vdots & \ddots & \vdots \\
> \dfrac{\partial f_m}{\partial x_1} & \dfrac{\partial f_m}{\partial x_2} & \cdots & \dfrac{\partial f_m}{\partial x_n}
> \end{bmatrix}_{\mathbf{p}}
> \end{align}
> $$
> Row $i$ holds the partial derivatives of the component $f_i$, i.e. the transposed [[Gradient Vector]] $\nabla f_i^\top$. Column $j$ holds the partial derivatives of every component with respect to $x_j$. When $m = n = 1$, it reduces to the single number $F'(p)$.

> [!info] Definition 2 (Jacobian Determinant)[^1][^3]
> When $m = n$, the Jacobian (determinant) of the transformation is $\det J_F$. For $x = g(u,v)$, $y = h(u,v)$, and for $x, y, z$ as functions of $u, v, w$, it is
> $$
> \begin{align}
> \frac{\partial(x, y)}{\partial(u, v)} = \begin{vmatrix}
> \dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} \\[2mm]
> \dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v}
> \end{vmatrix}
> = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u},
> \qquad
> \frac{\partial(x, y, z)}{\partial(u, v, w)} = \begin{vmatrix}
> \dfrac{\partial x}{\partial u} & \dfrac{\partial x}{\partial v} & \dfrac{\partial x}{\partial w} \\[2mm]
> \dfrac{\partial y}{\partial u} & \dfrac{\partial y}{\partial v} & \dfrac{\partial y}{\partial w} \\[2mm]
> \dfrac{\partial z}{\partial u} & \dfrac{\partial z}{\partial v} & \dfrac{\partial z}{\partial w}
> \end{vmatrix}.
> \end{align}
> $$
> Its absolute value is the local volume scaling factor in the [[Change of Variables]] formula.

In differential geometry, the Jacobian is the coordinate representation of the differential/pushforward $df$ ([[Tangent Map]]); for a [[Smooth Surface]] the [[Induced Metric]] is $\mathrm{I} = J^TJ$.

In deep learning's [[Backpropagation]], one can think of a Jacobian as a locally linear approximation to the loss surface.[^4]

# Properties
- For differentiable $F$, $J_F(\mathbf{p})$ is the matrix of the best [[Linear Map|linear]] approximation of $F$ near $\mathbf{p}$: $F(\mathbf{p} + \mathbf{h}) \approx F(\mathbf{p}) + J_F(\mathbf{p})\,\mathbf{h}$ ([[Tangent Map]]).
- Chain rule: $J_{G \circ F}(\mathbf{p}) = J_G(F(\mathbf{p}))\, J_F(\mathbf{p})$ ([[Multivariable Chain Rule]]).
- $F$ is a [[Regular Mapping]] iff $J_F(\mathbf{p})$ has [[Rank]] $n$ at every $\mathbf{p}$.

[^1]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1087)
[^2]: [Elementary Differential Geometry](zotero://open-pdf/library/items/F6CCEWIU?page=54)
[^3]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1091)
[^4]: https://visionbook.mit.edu/backpropagation.html
