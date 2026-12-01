---
tags:
  - mathematics
  - calculus
---

# Definition

> [!abstract] Theorem 1 (Change of Variables in a Double Integral)[^1]
> Let $T : S \to R$, $T(u, v) = (x(u,v), y(u,v))$, be a $C^1$ [[Transformation]] from a region $S$ in the $uv$-plane onto a region $R$ in the $xy$-plane, whose Jacobian is nonzero and which is one-to-one ([[Bijective Function|bijective]] onto $R$), except perhaps on the boundary of $S$. Let $f$ be [[Continuous Function|continuous]] on $R$, and let $R$ and $S$ be type I or type II plane regions. Then
> $$
> \begin{align}
> \iint_R f(x, y)\, dA = \iint_S f\big(x(u,v),\, y(u,v)\big) \left| \frac{\partial(x, y)}{\partial(u, v)} \right| du\, dv,
> \end{align}
> $$
> where $\frac{\partial(x,y)}{\partial(u,v)} = \det J_T$ is the [[Determinant]] of the [[Jacobian Matrix]] of $T$. Symbolically, $dA = dx\,dy = \left|\frac{\partial(x,y)}{\partial(u,v)}\right| du\,dv$.

> [!abstract] Theorem 2 (Change of Variables in $\mathbb{R}^n$)[^2]
> More generally, let $T : S \subseteq \mathbb{R}^n \to R \subseteq \mathbb{R}^n$, $T(\mathbf{u}) = (g_1(\mathbf{u}), \dots, g_n(\mathbf{u}))$, satisfy the analogous hypotheses ($C^1$, one-to-one except perhaps on the boundary, $\det J_T \neq 0$), and let $f$ be continuous on $R$. Then
> $$
> \begin{align}
> \int \cdots \int_R f(\mathbf{v})\, dv_1 \cdots dv_n &= \int \cdots \int_S f\big(T(\mathbf{u})\big)\, \left|\det J_T(\mathbf{u})\right| du_1 \cdots du_n, \\
> dv_1 \cdots dv_n &= \left|\det J_T(\mathbf{u})\right| du_1 \cdots du_n, \qquad (J_T)_{ij} = \frac{\partial g_i}{\partial u_j}.
> \end{align}
> $$
> The case $n = 3$ is Stewart's Eq. 13.

The Jacobian factor converts the volume element of the *old* (integration) variables $\mathbf{u}$ into that of the *new* variables $\mathbf{v} = T(\mathbf{u})$. $T$ maps a small box of volume $\Delta u_1 \cdots \Delta u_n$ approximately onto a parallelepiped spanned by the columns of $J_T$, whose volume is $|\det J_T|\,\Delta u_1 \cdots \Delta u_n$. The absolute value is there because volumes, unlike oriented integrals, are nonnegative.

# Properties
- 1D version for the [[Riemann-Stieltjes Integral]]: [[Riemann-Stieltjes Integral Change of Variable Theorem]], giving $\int_a^b f(x)\,dx = \int_A^B f(\varphi(y))\varphi'(y)\,dy$ for strictly increasing continuous $\varphi$ with $\varphi(A) = a$, $\varphi(B) = b$. In 1D no absolute value appears because a decreasing $\varphi$ swaps the limits of integration, and the sign of $\varphi'$ compensates for that.
- The polar-coordinate formula $dA = r\,dr\,d\theta$ is the case $x = r\cos\theta$, $y = r\sin\theta$, with $\frac{\partial(x,y)}{\partial(r,\theta)} = r$ ([[Cartesian and Polar Coordinate System Change]]). Likewise $dV = r\,dz\,dr\,d\theta$ in cylindrical coordinates ([[Cartesian and Cylindrical Coordinate System Change]]) and $dV = \rho^2\sin\phi\,d\rho\,d\theta\,d\phi$ in spherical coordinates ([[Cartesian and Spherical Coordinate System Change]]).
- For probability densities, the 1D version of this rule is the [[Density with Respect to a Measure|change-of-variables formula]] relating the density of $Y = g(X)$ to that of $X$ through the Jacobian of $g^{-1}$; the multivariate version gives the joint pdf of a transformed random vector ([[Random Vector Transformation]]).

[^1]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1088)
[^2]: [Calculus: Early Transcendentals](zotero://open-pdf/library/items/EEFDQ9Y5?page=1091)
