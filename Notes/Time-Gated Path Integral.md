---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Time-Gated Path Integral[^1]
> The measurement of a time-resolved (transient) detector: the [[Path Integral (Light Transport)|path integral]] weighted by a **gate** $W_\tau$ of the path's length,
> $$
> \begin{align}
> I = \int_\Omega W_\tau\big(\|\bar x\|\big)\,f(\bar x)\,d\mu(\bar x), \qquad \|\bar x\| = \sum_{n=1}^N \|x_n - x_{n-1}\|,
> \end{align}
> $$
> since light on path $\bar x$ arrives at time $\|\bar x\|/c$. $W_\tau \equiv 1$ is the steady-state measurement; a boxcar on $(a, b)$ or a Gaussian gives one time bin of a transient.

> [!abstract] Theorem (Derivative of a Time-Gated Measurement)[^1]
> Pull the path back to material paths $\bar p$ on a reference surface (so the length becomes $\tau(\bar p, \theta)$, always measured in the moved scene). For a gate with finitely many jumps at lengths $s$, $\Delta W_\tau(s) = W_\tau(s^-) - W_\tau(s^+)$:
> $$
> \begin{align}
> \frac{dI}{d\theta} = \underbrace{\int_{\hat\Omega}\partial_\theta\big[W_\tau(\tau)\,\hat f\big]\,d\mu}_{\text{interior}} + \underbrace{\int_{\partial\hat\Omega(\theta)} W_\tau(\tau)\,\Delta\hat f\,V\,d\mu'}_{\text{visibility boundary}} + \underbrace{\sum_s \Delta W_\tau(s)\int_{\Gamma_s(\theta)}\hat f\,V_\tau\,d\Gamma_s}_{\text{path-length boundary}},
> \end{align}
> $$
> where $\Gamma_s(\theta) = \{\bar p : \tau(\bar p, \theta) = s\}$ is the set of paths of length exactly $s$, moving with normal velocity $V_\tau = -\partial_\theta\tau/\|\nabla\tau\|$ (the velocity of an implicit set, oriented toward longer paths).

The derivative is the [[Reynolds Transport Theorem|interior/boundary decomposition]] applied to an integrand with two factors that can jump: visibility in $\hat f$, and the gate in $W_\tau$. The interior term also gains the gate's slope, since a path's length changes with $\theta$.

# Properties
- **Free one vertex.** With one vertex $q$ free between fixed neighbors $x_0, x_1$, $\Gamma_s$ restricted to $q$ is the intersection of the surface with an ellipsoid with foci $x_0, x_1$ (arcs of ellipses on a triangle). Any vertex can play $q$: the curve changes, but the value of the term does not.[^1]
- **For smooth gates** (a Gaussian) the path-length term vanishes; for boxcars and truncated Gaussians omitting it gives a wrong gradient.[^1]
- **Estimation** needs paths of a prescribed length, which ordinary path sampling essentially never produces; see [[Ellipsoidal Connection (Time-Gated Rendering)]].[^1]
- **Why time helps inverse problems.** A steady-state image sums over arrival times, so a delay that keeps the total is invisible; each time bin is an extra measurement (e.g. around corners, or through scattering media).[^1]

# Questions
> [!question]- Why does a time gate add a boundary term even when nothing in the scene's visibility changes?
> The integrand $W_\tau(\tau(\bar p, \theta))\,\hat f$ has a factor that jumps where the path length crosses a gate edge $s$. That jump set $\Gamma_s = \{\tau = s\}$ moves whenever $\theta$ changes path lengths (moving surfaces, or moving foci of the ellipsoids), at normal velocity $V_\tau = -\partial_\theta\tau/\|\nabla\tau\|$. By the Reynolds/Leibniz rule, every moving jump contributes jump × normal velocity integrated over the set, so the term is $\Delta W_\tau(s)\int_{\Gamma_s}\hat f\,V_\tau$. It vanishes only if the gate is continuous ($\Delta W_\tau = 0$) or if lengths do not depend on $\theta$.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L25: Frontiers — Imaging, Transport, and Design (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Wu, Cai, Ramamoorthi & Zhao (2021), *Differentiable Time-Gated Rendering*, ACM TOG 40(6).
