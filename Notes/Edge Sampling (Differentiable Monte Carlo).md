---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Edge Sampling (Differentiable Monte Carlo)[^1]
> Estimate the boundary term of the [[Reynolds Transport Theorem]] by Monte Carlo sampling points $x$ directly on the moving discontinuity curves $\Gamma(\theta)$ of the integrand (e.g. silhouette edges in rendering):
> $$
> \begin{align}
> \int_{\Gamma(\theta)} \Delta f(x)\,\big(v(x)\cdot n(x)\big)\,ds \approx \frac{1}{N}\sum_{i=1}^N \frac{\Delta f(x_i)\,\big(v(x_i)\cdot n(x_i)\big)}{p_\Gamma(x_i)}, \qquad x_i \sim p_\Gamma
> \end{align}
> $$
> where $\Delta f$ is the jump of $f$ across $\Gamma$, $v$ the boundary's velocity with respect to $\theta$, $n$ its unit normal, and $p_\Gamma$ a density on $\Gamma$. The interior term is estimated separately by ordinary automatic differentiation.

**In a pixel.**[^2] A pixel is $I = \iint k\,L\,dx\,dy$. With triangles, every discontinuity lies on a projected edge $\alpha(x, y) = 0$, and across it $f = \mathbf{1}[\alpha > 0]f_u + \mathbf{1}[\alpha < 0]f_l$. Differentiating the step as a Dirac delta, $\partial\mathbf{1}[\alpha > 0] = \delta(\alpha)\,\partial\alpha$, and collapsing $\delta(\alpha)$ onto the line (paying $1/\|\nabla\alpha\|$) gives
$$
\begin{align}
\partial_\theta\int f = \int\partial_\theta f + \int_{\alpha = 0}\frac{\partial_\theta\alpha}{\|\nabla_{x,y}\alpha\|}(f_u - f_l)\,d\Gamma, \qquad \langle\partial_\theta I\rangle_\Gamma = \frac{\|E\|}{P(E)}\,\frac{\partial_\theta\alpha}{\|\nabla\alpha\|}\,(f_u - f_l),
\end{align}
$$
with an edge $E \sim P$ and a uniform point on it. The two sides $f_u, f_l$ are radiances, each estimated by a path traced from the edge point. This is the [[Reynolds Transport Theorem|interior/boundary decomposition]] with $V = \partial_\theta\alpha/\|\nabla\alpha\|$ ([[Normal Velocity of an Implicit Set]]).

**Details.**[^2]
- Only silhouette and boundary edges contribute (under smooth shading $f_u = f_l$ across interior edges). Occlusion is free in bias: a hidden edge point sees $f_u = f_l$, though it still costs variance.
- **Secondary visibility.** At each shading point the edge spans a plane $\alpha(p, m) = (m - p)\cdot((v_0 - p)\times(v_1 - p))$, and the edge integral runs along the curve where that plane cuts the scene. Silhouettes "from here" are found with a 6D hierarchy with normal cones; the chain rule carries edge terms back to the pixel.
- **Why the term matters.** An edge pixel of width $h$ changes at rate $\Delta f\,V/h$ (larger than the interior rate by $1/h$), and summed over the $\sim|\Gamma|/h$ edge pixels the total $\Delta f\,V|\Gamma|$ is independent of $h$: measure zero describes the set, not the term. With constant emission, it is the whole derivative.
- **Relaxations instead.** Smoothing the step (soft rasterization, OpenDR, the Neural 3D Mesh Renderer, or Gumbel–softmax and straight-through in ML) deletes the boundary term at the price of a bias. Relaxed renderers can, for example, report derivatives across a highlight on a translating plane where the true derivative is zero.
- **Limits.** No participating media or motion blur. The estimator is the path tracer with extra terms, so bidirectional sampling is unavailable; the [[Differential Path Integral]] removes that limit.

# Properties
- Captures the discontinuity contribution that naive automatic differentiation misses entirely.
- Requires explicitly finding and sampling the discontinuities, which is costly in complex scenes; generalized to light transport as path-space boundary integrals.
- The counterpart to [[Reparameterization (Differentiable Monte Carlo)|reparameterization]] in [[Differentiable Monte Carlo]].

[^1]: Monte Carlo Methods — Q&A Overview
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L07: Differential Light Transport (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Li, Aittala, Durand & Lehtinen (2018), *Differentiable Monte Carlo Ray Tracing through Edge Sampling*, ACM TOG 37(6).
