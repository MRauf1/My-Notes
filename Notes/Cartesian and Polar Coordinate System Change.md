---
tags:
  - mathematics
  - calculus
---

# Definition

> [!info] Definition 1 ([[Cartesian Coordinate System]] to [[Polar Coordinate System]])[^1]
> Given a [[Point]] $P = (x, y)$ in [[Cartesian Coordinate System]], its representation in the [[Polar Coordinate System]] is $P = (r, \theta)$ where $r^2 = x^2 + y^2, \tan(\theta) = \frac{y}{x}$. Alternatively, if one wants $\theta \in [-\pi, \pi)$, one can use [[atan2]]: $\theta = atan2(y, x)$. 
> Since [[Polar Coordinate System]] has multiple representations for a point, must make sure that the $\theta$ gives a point in the same [[Quadrant]] as the [[Cartesian Coordinate System]] representation.

> [!info] Definition 2 ([[Polar Coordinate System]] to [[Cartesian Coordinate System]])[^1]
> Given a [[Point]] $P = (r, \theta)$ in [[Polar Coordinate System]], its representation in the [[Cartesian Coordinate System]] is $P = (x, y)$ where $x = r \cos(\theta), y = r \sin(\theta)$.

> [!abstract] Theorem 3 (Double Integral in Polar Coordinates)[^2]
> If $f$ is [[Continuous Function|continuous]] on a polar rectangle $R = \{(r, \theta) : 0 \le a \le r \le b,\ \alpha \le \theta \le \beta\}$ with $0 \le \beta - \alpha \le 2\pi$, then
> $$
> \begin{align}
> \iint_R f(x, y)\, dA = \int_\alpha^\beta \int_a^b f(r\cos\theta,\, r\sin\theta)\; r \, dr\, d\theta, \qquad dA = r\, dr\, d\theta.
> \end{align}
> $$

> [!info] Jacobian Determinant[^3]
> For $T(r, \theta) = (r\cos\theta, r\sin\theta)$,
> $$
> \begin{align}
> J_T = \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix}, \qquad
> \frac{\partial(x, y)}{\partial(r, \theta)} = r\cos^2\theta + r\sin^2\theta = r \ \ (\ge 0).
> \end{align}
> $$

Theorem 3 is the special case of [[Change of Variables]] with this [[Jacobian Matrix|Jacobian]]. Geometrically, a small polar rectangle has sides $\Delta r$ and $r\,\Delta\theta$ (an arc of radius $r$), so its area is $\approx r\,\Delta r\,\Delta\theta$. The factor $r$ vanishes at the origin, where $T$ fails to be one-to-one; this is allowed because that failure is on the boundary.

[^1]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=691)
[^2]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1044)
[^3]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1089)
