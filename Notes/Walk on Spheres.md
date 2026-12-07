---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Walk on Spheres[^1]
> To solve the Laplace equation $\Delta u = 0$ on $\Omega$ with Dirichlet boundary data $u = g$ on $\partial\Omega$ at a point $x_0$: repeatedly jump from $x_k$ to a uniformly random point $x_{k+1}$ on the largest sphere $S(x_k, r_k)$ centered at $x_k$ and contained in $\Omega$, $r_k = \operatorname{dist}(x_k, \partial\Omega)$, until $r_k < \epsilon$. Then
> $$
> \begin{align}
> u(x_0) \approx g(\bar{x}_K)
> \end{align}
> $$
> where $\bar{x}_K$ is the boundary point closest to the final $x_K$; averaging over walks estimates $u(x_0)$.

**As a Monte Carlo estimator.**[^2] Reading the mean value property as $u(x) = \mathbb{E}[u(x')]$, $x' \sim \mathrm{Unif}(\partial B_\rho(x))$, gives the recursive one-sample estimator $\langle u(x)\rangle = \langle u(x')\rangle$ with weight exactly 1: the uniform density and the $1/|\partial B_\rho|$ of the average cancel, unlike the throughput weights of [[Path Tracing (Recursive Estimator)|path tracing]]. A walk $\bar x = (x_0, \dots, x_N)$, $x_n \in \Omega$ for $n < N$, contributes
- per step: a uniform draw on the sphere of radius $r(x_n) = \operatorname{dist}(x_n, \partial\Omega)$ (largest ball, so fewest steps), with weight 1;
- per step, for $\Delta u = f$: an additive $G_\rho(x_n, y) f(y) / p(y)$ with $y \sim p$ in the ball, from $u(x) = \frac{1}{|\partial B_\rho|}\int_{\partial B_\rho} u\, dS + \int_{B_\rho} G_\rho(x, y) f(y)\, dy$, where $G_\rho$ is the Green's function of the ball ($\Delta G_\rho = \delta$, $G_\rho = 0$ on $\partial B_\rho$; one sign throughout the ball). The walk itself is unchanged;
- per step, for the [[Screened Poisson Equation]]: a survival factor $P^\sigma_\rho \leq 1$, applied by [[Russian Roulette]];
- at the end: $g$ at the closest boundary point.

**The ε-shell.**[^2] Each ball is tangent to $\partial\Omega$, so the walk reaches the boundary only in the limit. Stopping when $r(x) < \varepsilon$ costs $O(\log(1/\varepsilon))$ expected steps but is *biased*: the walk is stopped short and answered with a nearby value. The bias is $O(\varepsilon)$ for Lipschitz $g$ and a non-pathological boundary, so the estimator is [[Bias and Consistency of an Estimator|biased but consistent]] as $\varepsilon \to 0$. Unlike truncating a light path (which drops the unsampled tail and is fixed by unbiased [[Russian Roulette]]), the ε-shell bias has no roulette fix, because nothing is being thrown away: the walk has not finished.

**Generalizations.**[^2] Both the ball and the mean value property are special choices in [[Green's Representation Formula]]. Off-centered balls use the ball's [[Poisson Kernel]] in place of the uniform density, so one set of samples on $\partial B$ serves every $x$ inside $B$. Star-shaped regions handle Neumann boundaries ([[Walk on Stars]]).

**One walk, every case.**[^3] In the convention $\Delta u - \sigma u = -f$ (so $G \ge 0$, see [[Green's Function for Ball]]), with radii $r_k = r(x_k)$, source points $y_k \sim p_k$ and the shell at step $N$:
$$
\begin{align}
\langle u(x_0)\rangle = \sum_{k=0}^{N-1}\Big(\prod_{j<k} P^\sigma_{r_j}\Big)\frac{G^\sigma_{r_k}(x_k, y_k)\, f(y_k)}{p_k(y_k)} + \Big(\prod_{j<N} P^\sigma_{r_j}\Big)\, g(\bar x_N),
\end{align}
$$
the same shape as the light-transport path estimator (per-step factors multiplied, per-step contributions summed, a terminal term). With [[Russian Roulette]] the products become ones and zeros.

**What the walk never knew.**[^3] The step density depends on $\Omega$ alone; $g$, $f$ and $\sigma$ are weights read off a walk that would have been the same without them. So stored walks can be reused for new data (many right-hand sides for the price of one), and derivatives with respect to parameters of the data are obtained by differentiating the weights ([[Differential Walk on Spheres]]). A parameter that moves $\partial\Omega$, by contrast, moves every step.

**The ε-shell bias, precisely.**[^3] For the Laplace walk, $u_\varepsilon(x) - u(x) = \mathbb{E}[u(\bar x_N) - u(x_N)]$ with $\|x_N - \bar x_N\| < \varepsilon$, so $|u_\varepsilon - u| \le \omega_u(\varepsilon)$, the modulus of continuity of $u$ up to $\partial\Omega$: linear in $\varepsilon$ for smooth data on a smooth domain, $\varepsilon^{\pi/\alpha}$ for walks stopped near a reentrant corner of angle $\alpha > \pi$ (where $u \sim \rho^{\pi/\alpha}$). Features thinner than $2\varepsilon$ are invisible. More walks do not reduce it, so at fixed $\varepsilon$ the estimator is biased and *not* consistent; it is consistent only if $\varepsilon \to 0$ as the number of walks grows.

**The geometric query.**[^3]
- Any radius $0 < \tilde r \le \operatorname{dist}(x, \partial\Omega)$ keeps the estimator exact, so a *lower bound* on the distance suffices: $|\phi(x)|$ for an implicit surface with $|\nabla\phi| \le 1$ (exact for a [[Signed Distance Function|signed distance function]], and preserved by $\min$/$\max$ for unions and intersections). An *unsigned* distance suffices, because the walk never crosses the boundary.
- With $O(\log(1/\varepsilon))$ steps, the closest-point query is the whole cost. A bounding volume hierarchy makes it logarithmic in the number of primitives in practice.

**Variance and gradients.**[^3] For $0/1$ boundary data one walk returns a Bernoulli variable, so its standard deviation is $\sqrt{u(1-u)}$: largest where $u \approx \tfrac12$. The gradient follows from the ball: $\nabla u(x) = \frac{d}{r}\cdot\frac{1}{|\partial B_r|}\int_{\partial B_r} u(y)\,\nu(y)\, dy$ in $\mathbb{R}^d$, with $\nu$ the unit direction from $x$ to $y$. Its weight $d/r$ blows up near a wall, which motivates [[Gradient Walk on Stars]].

**Against finite elements.**[^3] FEM needs a volume mesh, costs once for the whole field, and has deterministic but *global* error $O(h^p)$. Walk on spheres needs only a distance query, costs per evaluation point, and has *local* error $O(N^{-1/2}) + O(\varepsilon)$ with an error bar per point. The walk wins when meshing is the problem, when few values are wanted, or when the geometry changes every iteration (inverse problems). The mesh wins on clean geometry, at high accuracy, and for operators the walk cannot reach (anisotropic, nonlinear, time-dependent). Sawhney & Crane (2020) brought walk on spheres to geometry processing together with rendering's variance-reduction toolkit.

**History.**[^2] Courant, Friedrichs & Lewy (1928) solved the discrete Dirichlet problem with a lattice random walk; [[Kakutani's Theorem|Kakutani]] (1944) and Kac (1949) gave the continuous statements; Muller (1956) introduced walk on spheres.

# Properties
- Justified by the [[Mean Value Property (Harmonic Function)|mean value property]] of [[Harmonic Function|harmonic functions]], $u(x) = \frac{1}{|S(x,r)|}\int_{S(x,r)} u$, applied recursively; equivalently $u(x_0) = \mathbb{E}[g(W_\tau)]$ where $W$ is a Brownian motion from $x_0$ and $\tau$ its first exit time from $\Omega$ ([[Kakutani's Theorem]]). Each jump samples exactly where Brownian motion first exits the sphere, skipping its intermediate [[Random Walk|random walk]].
- Extends to the Poisson equation $\Delta u = f$ by adding, at each step, a Monte Carlo estimate of the source term weighted by the sphere's Green's function.
- The expected number of steps grows only like $O(\log(1/\epsilon))$, and the method needs no mesh — only a distance query to $\partial\Omega$ — much like [[Path Tracing (Recursive Estimator)|path tracing]] needs only ray queries.
- Estimates $u$ pointwise, independently at each query point.

[^1]: Monte Carlo Methods — Q&A Overview
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L04: Stochastic Representations of PDEs (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^3]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L20: Walk on Spheres in Depth (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
