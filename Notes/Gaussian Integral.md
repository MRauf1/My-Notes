---
tags:
  - mathematics
  - calculus
---

# Definition
> [!info] Gaussian Integral[^1]
> $$
> \begin{align}
> \int_{-\infty}^{\infty} e^{-x^2/2}\,dx = \sqrt{2\pi}, \qquad \text{equivalently} \qquad \int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt{\pi}.
> \end{align}
> $$
> More generally, for $a > 0$ and $b \in \mathbb{R}$,
> $$
> \begin{align}
> \int_{-\infty}^{\infty} e^{-a x^2/2 + b x}\,dx = \sqrt{\frac{2\pi}{a}}\; e^{b^2/(2a)}.
> \end{align}
> $$

# Properties
- **Proof (polar coordinates)**:[^1] the [[Improper Riemann Integral]] converges because $0 < e^{-x^2/2} \le e^{-|x| + 1}$. Write $I = \int e^{-x^2/2}dx$. Then $I^2 = \iint_{\mathbb{R}^2} e^{-(x^2 + y^2)/2}\,dx\,dy$ ([[Fubini's Theorem]], valid because the integrand is nonnegative and integrable). Change to polar coordinates ([[Cartesian and Polar Coordinate System Change]], Jacobian $r$) to get $I^2 = \int_0^{2\pi}\!\int_0^\infty e^{-r^2/2}\,r\,dr\,d\theta = 2\pi$. The factor $r$ supplies the antiderivative that $e^{-x^2/2}$ lacks.
- **General form**: substitute $w = \sqrt{a}\,x$ for the scaling, and complete the square $-\tfrac{a}{2}x^2 + bx = -\tfrac{a}{2}(x - b/a)^2 + \tfrac{b^2}{2a}$ for the linear term.
- **Kernel recognition**: $e^{-a x^2/2}$ is the unnormalized pdf of $N(0, 1/a)$, so its integral is that pdf's normalizing constant $\sqrt{2\pi/a}$, with no integration needed. This is the standard shortcut for mgfs of functions of normals ([[Normal Distribution]]).
- **Multivariate**: for symmetric positive definite $A \in \mathbb{R}^{n \times n}$, $\int_{\mathbb{R}^n} e^{-\frac12 x^T A x + b^T x}\,dx = \sqrt{(2\pi)^n/\det A}\; e^{\frac12 b^T A^{-1} b}$. Diagonalize $A$ by an orthogonal change of variables ([[Change of Variables]], $|\det Q| = 1$), and the integral factors into $n$ one-dimensional Gaussian integrals ([[Multivariate Normal Distribution]]).
- **Gamma function**: the substitution $u = x^2$ turns $\int_0^\infty e^{-x^2}dx = \tfrac{\sqrt{\pi}}{2}$ into $\tfrac12\Gamma(\tfrac12)$, so $\Gamma(\tfrac12) = \sqrt{\pi}$ ([[Gamma Function]]).
- **Moments**: $\int x^{2n} e^{-x^2/2}\,dx = \sqrt{2\pi}\,(2n-1)!!$ and the odd moments vanish, by integration by parts or by differentiating the general form in $b$ at $b = 0$.
- $e^{-x^2/2}$ has no elementary antiderivative, which is why the definite integral over $\mathbb{R}$ needs the two-dimensional trick and the normal cdf $\Phi$ has no closed form.

# Questions
> [!question]- Why does squaring the integral help, and which hypothesis makes $I^2 = \iint e^{-(x^2+y^2)/2}\,dx\,dy$ legitimate?
> In one variable, $e^{-x^2/2}$ has no elementary antiderivative. In the plane, the polar area element $r\,dr\,d\theta$ supplies the factor $r$, and $r e^{-r^2/2}$ has the antiderivative $-e^{-r^2/2}$. Writing $I \cdot I$ as a double integral over $\mathbb{R}^2$ uses Fubini/Tonelli. It is valid because the integrand is nonnegative and the iterated integral is finite. For improper Riemann integrals one can also argue on squares $[-R, R]^2$ squeezed between the discs of radius $R$ and $\sqrt{2}R$, then let $R \to \infty$.

> [!question]- Application: the heat kernel $p_t(x) = (4\pi k t)^{-1/2} e^{-x^2/(4kt)}$ solves $u_t = k u_{xx}$. Why does $\int p_t\,dx = 1$ for all $t > 0$, and what does that say about the Neumann heat semigroup and $\lambda_1 = 0$?
> Take $a = 1/(2kt)$ in the general form. Then $\int e^{-x^2/(4kt)}dx = \sqrt{4\pi k t}$, so the total mass is $1$ at every $t$: heat is conserved. On a bounded domain with Neumann boundary conditions, the same conservation is the statement that the constant eigenfunction $\phi_1$ with $\lambda_1 = 0$ is fixed by $e^{t\Delta}$. The mass $\int u = \langle u, \mathbf 1\rangle$ is the coefficient on $\phi_1$, and it is invariant because $e^{-\lambda_1 t} = 1$.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=203)
