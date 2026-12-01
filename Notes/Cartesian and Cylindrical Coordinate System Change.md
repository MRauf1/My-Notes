---
tags:
  - mathematics
  - calculus
---

# Definition

> [!info] Definition 1 ([[Cartesian Coordinate System]] to [[Cylindrical Coordinate System]])[^1]
> Given a [[Point]] $P = (x, y, z)$ in [[Cartesian Coordinate System]], its representation in the [[Cylindrical Coordinate System]] is $P = (r, \theta, z)$ where $r^2 = x^2 + y^2, \tan(\theta) = \frac{y}{x}, z = z$.
> Since [[Polar Coordinate System]] has multiple representations for a point, must make sure that the $\theta$ gives a point in the same [[Quadrant]] as the [[Cartesian Coordinate System]] representation.

> [!info] Definition 2 ([[Cylindrical Coordinate System]] to [[Cartesian Coordinate System]])[^1]
> Given a [[Point]] $P = (r, \theta, z)$ in [[Cylindrical Coordinate System]], its representation in the [[Cartesian Coordinate System]] is $P = (x, y, z)$ where $x = r \cos(\theta), y = r \sin(\theta), z = z$.

> [!abstract] Theorem 3 (Triple Integral in Cylindrical Coordinates)[^2]
> Let $E = \{(x, y, z) : (x, y) \in D,\ u_1(x, y) \le z \le u_2(x, y)\}$, where $D = \{(r, \theta) : \alpha \le \theta \le \beta,\ h_1(\theta) \le r \le h_2(\theta)\}$ in polar coordinates, and let $f$ be [[Continuous Function|continuous]] on $E$. Then
> $$
> \begin{align}
> \iiint_E f(x, y, z)\, dV = \int_\alpha^\beta \int_{h_1(\theta)}^{h_2(\theta)} \int_{u_1(r\cos\theta,\, r\sin\theta)}^{u_2(r\cos\theta,\, r\sin\theta)} f(r\cos\theta,\, r\sin\theta,\, z)\; r\, dz\, dr\, d\theta, \qquad dV = r\, dz\, dr\, d\theta.
> \end{align}
> $$

> [!info] Jacobian Determinant[^3]
> For $T(r, \theta, z) = (r\cos\theta, r\sin\theta, z)$,
> $$
> \begin{align}
> J_T = \begin{bmatrix} \cos\theta & -r\sin\theta & 0 \\ \sin\theta & r\cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad
> \frac{\partial(x, y, z)}{\partial(r, \theta, z)} = 1 \cdot (r\cos^2\theta + r\sin^2\theta) = r \ \ (\ge 0).
> \end{align}
> $$

Theorem 3 is the case $n = 3$ of [[Change of Variables]]. The $z$-coordinate is untouched, so the block-diagonal [[Jacobian Matrix]] gives the polar factor $r$ times $1$; see [[Cartesian and Polar Coordinate System Change]]. The cylindrical "box" has sides $\Delta r$, $r\,\Delta\theta$, $\Delta z$.

[^1]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1072)
[^2]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1074)
[^3]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1091)
