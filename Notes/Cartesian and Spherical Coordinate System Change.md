---
tags:
  - mathematics
  - calculus
---

# Definition

> [!info] Definition 1 ([[Cartesian Coordinate System]] to [[Spherical Coordinate System]])[^1]
> Given a [[Point]] $P = (x, y, z)$ in [[Cartesian Coordinate System]], its representation in the [[Spherical Coordinate System]] is $P = (\rho, \theta, \phi)$ where $\rho^2 = x^2 + y^2 + z^2, \cos(\theta) = \frac{x}{\rho \sin(\phi)} \lor \sin(\theta) = \frac{y}{\rho \sin(\phi)}, \cos(\phi) = \frac{z}{\rho}$.
> Since [[Polar Coordinate System]] has multiple representations for a point, must make sure that the $\theta$ gives a point in the same [[Quadrant]] as the [[Cartesian Coordinate System]] representation.

> [!info] Definition 2 ([[Spherical Coordinate System]] to [[Cartesian Coordinate System]])[^1]
> Given a [[Point]] $P = (\rho, \theta, \phi)$ in [[Spherical Coordinate System]], its representation in the [[Cartesian Coordinate System]] is $P = (x, y, z)$ where $x = \rho \sin(\phi) \cos(\theta), y = \rho \sin(\phi) \sin(\theta), z = \rho \cos(\phi)$.

> [!abstract] Theorem 3 (Triple Integral in Spherical Coordinates)[^2]
> Let $E = \{(\rho, \theta, \phi) : a \le \rho \le b,\ \alpha \le \theta \le \beta,\ c \le \phi \le d\}$ be a spherical wedge with $a \ge 0$, $\beta - \alpha \le 2\pi$, and $d - c \le \pi$, and let $f$ be [[Continuous Function|continuous]] on $E$. Then
> $$
> \begin{align}
> \iiint_E f(x, y, z)\, dV = \int_c^d \int_\alpha^\beta \int_a^b f(\rho\sin\phi\cos\theta,\, \rho\sin\phi\sin\theta,\, \rho\cos\phi)\; \rho^2 \sin\phi \; d\rho\, d\theta\, d\phi, \qquad dV = \rho^2\sin\phi\, d\rho\, d\theta\, d\phi.
> \end{align}
> $$
> The formula extends to more general regions, e.g. $g_1(\theta, \phi) \le \rho \le g_2(\theta, \phi)$.

> [!info] Jacobian Determinant[^3]
> For $T(\rho, \theta, \phi) = (\rho\sin\phi\cos\theta,\ \rho\sin\phi\sin\theta,\ \rho\cos\phi)$,
> $$
> \begin{align}
> J_T = \begin{bmatrix}
> \sin\phi\cos\theta & -\rho\sin\phi\sin\theta & \rho\cos\phi\cos\theta \\
> \sin\phi\sin\theta & \rho\sin\phi\cos\theta & \rho\cos\phi\sin\theta \\
> \cos\phi & 0 & -\rho\sin\phi
> \end{bmatrix}.
> \end{align}
> $$
> Expanding along the last row gives
> $$
> \begin{align}
> \frac{\partial(x, y, z)}{\partial(\rho, \theta, \phi)}
> &= \cos\phi\,\big(-\rho^2\sin\phi\cos\phi\big) - \rho\sin\phi\,\big(\rho\sin^2\phi\big) = -\rho^2\sin\phi,
> \end{align}
> $$
> so $\left|\frac{\partial(x,y,z)}{\partial(\rho,\theta,\phi)}\right| = \rho^2 \sin\phi$, since $0 \le \phi \le \pi$.

Theorem 3 is the case $n = 3$ of [[Change of Variables]], with the absolute value of the [[Jacobian Matrix|Jacobian]] [[Determinant]]. The sign of the determinant depends only on the order of the variables: with the order $(\rho, \phi, \theta)$, the determinant is $+\rho^2\sin\phi$. Geometrically, a small spherical wedge has sides $\Delta\rho$, $\rho\,\Delta\phi$ (an arc of radius $\rho$), and $\rho\sin\phi\,\Delta\theta$ (an arc of a circle of radius $\rho\sin\phi$ around the $z$-axis). The factor vanishes on the $z$-axis ($\phi \in \{0, \pi\}$) and at the origin, where $T$ is not one-to-one.

[^1]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1077)
[^2]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1080)
[^3]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1091)
