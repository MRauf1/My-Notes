---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Green's Function for Ball[^1][^2]
> The Dirichlet Green's function of the ball $B_r$: the solution of $-\Delta_y G_r(x, \cdot) = \delta_x$ in $B_r$ with $G_r(x, \cdot) = 0$ on $\partial B_r$. For the evaluation point at the **center** $x$, with $\rho = \|y - x\|$,
> $$
> \begin{align}
> B_r \subset \mathbb{R}^2:\quad G_r(x, y) = \frac{1}{2\pi}\log\frac{r}{\rho}, \qquad\qquad B_r \subset \mathbb{R}^3:\quad G_r(x, y) = \frac{1}{4\pi}\left(\frac{1}{\rho} - \frac{1}{r}\right).
> \end{align}
> $$
> For a general point $x$ in the ball $|x| < R$ centered at $0$ (in $\mathbb{R}^3$), the method of images gives
> $$
> \begin{align}
> G(x, y) = \frac{1}{4\pi|y - x|} - \frac{R}{|x|}\,\frac{1}{4\pi|y - x^*|}, \qquad x^* = \frac{R^2}{|x|^2}\,x,
> \end{align}
> $$
> which reduces to the centered formula as $x \to 0$.

# Properties
- **Positive** inside the ball, with an integrable singularity at $x$: $\int_{B_r} G_r(x, y)\, dy = r^2/4$ in $\mathbb{R}^2$ and $r^2/6$ in $\mathbb{R}^3$. Sampling $y \propto G_r$ (a radial, one-variable draw) makes the source term of [[Walk on Spheres]] a single number, $\frac{r^2}{4}f(y)$ or $\frac{r^2}{6}f(y)$.[^1]
- **Poisson kernel.** $P_r = -\partial G_r/\partial n = 1/|\partial B_r|$ on the sphere about its own center, which is the [[Mean Value Property (Harmonic Function)|mean value property]]. Off center, $-\partial G/\partial n$ is the ball's [[Poisson Kernel]].[^1]
- **Differs from free space by a constant.** For $x$ at the center, $G_r$ is the free-space Green's function ([[Fundamental Solution of Laplace Equation|fundamental solution]]) plus a constant, so on any subregion through which the sphere passes the two have the same normal derivative. This is why [[Walk on Stars]] and [[Boundary Value Caching]] can use the same Poisson kernel.[^3]
- **Screened version.** For $-\Delta u + \sigma u = f$, $k = \sqrt\sigma$, in $\mathbb{R}^3$:
$$
\begin{align}
G^\sigma_r = \frac{1}{4\pi\rho}\left(e^{-k\rho} - e^{-kr}\,\frac{\sinh k\rho}{\sinh kr}\right) \xrightarrow{k \to 0} \frac{1}{4\pi}\left(\frac1\rho - \frac1r\right), \qquad P^\sigma_r = \frac{kr}{\sinh kr} < 1,
\end{align}
$$
and in $\mathbb{R}^2$ the sphere factor is $P^\sigma_r = 1/I_0(kr)$, with $I_0$ the modified Bessel function. See [[Screened Poisson Equation]].[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L20: Walk on Spheres in Depth (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Strauss, *Partial Differential Equations: An Introduction* (2nd ed.), §7.4. Added from general knowledge.
[^3]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L22: Variance Reduction and Acceleration (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
