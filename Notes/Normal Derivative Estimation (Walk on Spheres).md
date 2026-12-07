---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Normal Derivative Estimation (Walk on Spheres)[^1][^2]
> Estimating the flux $\partial u/\partial n(z)$ at a Dirichlet wall point $z$ from walks that only read values of $u$ (a walk cannot start on the wall, where its first ball has radius zero). Three estimators:
> 1. **Step inside, difference.** With $z_\ell = z - \ell n$ and one walk:
> $$
> \begin{align}
> \Big\langle\frac{\partial u}{\partial n}(z)\Big\rangle = \frac{g(z) - \langle u(z_\ell)\rangle}{\ell}.
> \end{align}
> $$
> 2. **Step inside, small ball.** For $u$ harmonic on $B_r(z_\ell)$, $r \le \ell$: $\frac{\partial u}{\partial n}(z_\ell) = \frac{1}{|B_r|}\int_{\partial B_r} u(y)\,\nu\cdot n\, dy$, estimated with an antithetic pair $y_\pm = z_\ell \pm r\nu$: in $\mathbb{R}^2$, $\frac{1}{r}\big(\langle u(y_+)\rangle - \langle u(y_-)\rangle\big)\,\nu\cdot n$.
> 3. **Tangent ball.** Take the ball $B_R$ inside $\Omega$ tangent to the wall at $z$ (center $c = z - Rn$), differentiate the ball's [[Poisson Kernel]] representation as the point slides to the wall, subtract the wall value (a required [[Control Variates|control variate]]), and average with the mirror point $y^*$ (reflection across the line through $z$ and $c$). In $\mathbb{R}^2$, with $\varphi \sim \mathcal{U}(-\pi, \pi]$ the angle at $c$ from $z$ to $y$:
> $$
> \begin{align}
> \Big\langle -\frac{\partial u}{\partial n}(z)\Big\rangle = \frac{\tfrac12\big(\langle u(y)\rangle + \langle u(y^*)\rangle\big) - g(z)}{R\,(1 - \cos\varphi)} .
> \end{align}
> $$

# Properties
- **Step-in difference.** Biased by the chord ($O(\ell)$: the slope across $\ell$, not at the wall) and by the shell (order $\varepsilon/\ell$ of the slope, a few percent at $\ell = 10\varepsilon$ whatever $\varepsilon$ is). A walk starting $\ell$ from a Dirichlet wall has variance $\propto \ell$, so the estimator's variance is $\propto 1/\ell$. No choice of $\ell$ wins.[^1]
- **Small ball.** Variance $\sim 1/r^2 \ge 1/\ell^2$. With $\ell$ too small (e.g. $0.1\varepsilon$) most of the sphere lies in the shell and the estimate averages to zero.[^2]
- **Tangent ball.** At $t = 0$ the kernel derivative grows like $\|z - y\|^{-n}$ and is not integrable. Subtracting $g(z)$ (allowed because the kernel's $t$-derivative integrates to zero) leaves a principal-value integral with infinite variance. The mirror pair cancels the first-order tangential term and makes one sample bounded. No $\ell$ is needed, but the shell takes its place: a bias $\propto\sqrt\varepsilon$ and variance $\propto\varepsilon^{-1/2}$.[^1]
- Needed by [[Boundary Value Caching]] (Dirichlet wall data) and [[Differential Walk on Spheres]] (Hadamard's boundary data); the tangent ball is reused for $\partial^2u/\partial n^2$ in [[Gradient Walk on Stars]].[^1]

# Questions
> [!question]- Why does the tangent-ball flux estimator need both the subtraction of $g(z)$ and the mirror pair?
> The kernel $\partial_t P_{R,c}(z - tn, y)|_{t=0}$ grows like $\|z - y\|^{-n}$ near $y = z$, which is not integrable over the sphere, so $\int \partial_t P\,u$ does not exist as written. Subtracting the constant $g(z) = u(z)$ is legal because $\int\partial_t P = 0$ (the kernel integrates to 1 for every $t > 0$). Then $u(y) - u(z)$ vanishes at $z$, but only to first order, along the tangent, so the integrand behaves like (odd tangential offset) $\times\,\|z-y\|^{-n}$: the mean exists only as a principal value and the variance is infinite. Averaging $y$ with its reflection $y^*$ flips the sign of the tangential offset, so the first-order term cancels exactly and the remaining integrand is bounded ([[Antithetic Variates]]).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L23: Differentiating Grid-Free Solvers (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Yu, Wu, Zhou & Zhao (2024), *A Differential Monte Carlo Solver for the Poisson Equation*, SIGGRAPH.
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L22: Variance Reduction and Acceleration (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
