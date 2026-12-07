---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Differential Walk on Spheres[^1]
> Monte Carlo estimation of $u' = \partial_\theta u$ for $\Delta u = -f$, $u = g$ on $\partial\Omega$, with ordinary [[Walk on Spheres|walks]] run on the *differentiated problem* rather than by differentiating the walk.
> - **Parameter in the data** (fixed $\Omega$): $\Delta u' = -\partial_\theta f$, $u' = \partial_\theta g$. One walk gives two readouts:
> $$
> \begin{align}
> \langle u(x_0)\rangle = \sum_{k<N}\frac{G_{r_k}(x_k, y_k)\,f(y_k;\theta)}{p_k(y_k)} + g(\bar x_N;\theta), \qquad \langle u'(x_0)\rangle = \sum_{k<N}\frac{G_{r_k}(x_k, y_k)\,\partial_\theta f(y_k;\theta)}{p_k(y_k)} + \partial_\theta g(\bar x_N;\theta),
> \end{align}
> $$
> so automatic differentiation of the walk is a correct estimator of $u'$: the balls, the points and the stopping test depend on $\Omega$ alone.
> - **Parameter in the shape**: $u'$ solves [[Hadamard's Shape Derivative Formula|Hadamard's problem]], with boundary data $\partial_\theta g + V\,\partial(g-u)/\partial n$. Estimate it with **two walks**: one from $x$ to a wall point $z$ (sampling the Poisson kernel $P_\Omega(x, \cdot)$), and a second near $z$ to estimate the flux $\partial u/\partial n(z)$ ([[Normal Derivative Estimation (Walk on Spheres)]]).

# Properties
- **Played probabilities.** A parameter inside a factor the walk *plays* (a survival probability $\sigma(\theta)$ under [[Russian Roulette]], a real/null collision in [[Delta Tracking]]) leaves weight $\kappa/\kappa = 1$, so the program has no $\theta$ left to differentiate. Hold the probability at the current $\theta_0$ and keep the weight $\kappa(\theta)/\kappa(\theta_0)$.[^1]
- **Memory.** When weights multiply along the walk, step $k$'s derivative needs everything after it. [[Path Replay Backpropagation|Replay]] the walk from its seed, recovering the suffix as total minus prefix, for constant memory.[^1]
- **Why not differentiate the walk itself.** For a moving domain every radius depends on $\theta$, and the stopping test (within $\varepsilon$ of the wall) is a step function of $\theta$. AD follows each branch and never the test: with no source and $g$ constant on each wall, the program's derivative is exactly zero while $u'$ is not. This is the failure of the [[Pathwise Derivative Estimator|pathwise derivative]], once per walk. Accounting for every ball's moving boundary works but is far noisier.[^1]
- **Losses.** $\partial_\theta\int_D \ell(u) = \int_D \ell'(u)\,u'$ is a product of two unknowns; estimating both from the same walks adds $\mathrm{Cov}(\langle u\rangle, \langle u'\rangle)$. Use independent walks ([[Dual-Buffer Estimator]]), which is unbiased only when $\ell'$ is linear (quadratic loss).[^1]
- Most first walks may end on walls that do not move ($V = 0$) and contribute nothing; the second (flux) walk carries most of the error.[^1]

# Questions
> [!question]- Why is automatic differentiation of a walk-on-spheres program correct for a parameter in the boundary data but wrong for a parameter in the shape?
> With fixed $\Omega$, the walk's random path (radii, landing points, stopping step) depends only on $\Omega$ and the random numbers, so $\theta$ enters the estimator smoothly through the weights $f(y_k;\theta)$ and $g(\bar x_N;\theta)$. The pathwise derivative then satisfies the domination hypothesis and equals the estimator of $u'$ for $\Delta u' = -\partial_\theta f$, $u' = \partial_\theta g$. When $\theta$ moves the wall, every radius $\operatorname{dist}(x_k, \partial\Omega(\theta))$ moves, and the step at which the walk enters the ε-shell changes discontinuously with $\theta$. Those jumps carry the boundary term ($V\,\partial(g - u)/\partial n$ in Hadamard's formula), which the pathwise derivative misses ([[Interchange of Differentiation and Expectation]]).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L23: Differentiating Grid-Free Solvers (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Yılmazer, Vicini & Jakob (2024), *Solving Inverse PDE Problems using Grid-Free Monte Carlo Estimators*, ACM TOG 43(6); Yu, Wu, Zhou & Zhao (2024), *A Differential Monte Carlo Solver for the Poisson Equation*, SIGGRAPH; Miller, Sawhney, Crane & Gkioulekas (2024), *Differential Walk on Spheres*, ACM TOG 43(6).
