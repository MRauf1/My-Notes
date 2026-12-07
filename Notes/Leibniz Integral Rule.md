---
tags:
  - mathematics
  - real_analysis
---

# Definition
> [!abstract] Theorem (Leibniz Integral Rule)[^1]
> If $f(x, \theta)$ is smooth in $\theta$ and in $x$ on $[a(\theta), b(\theta)]$, then
> $$
> \begin{align}
> \frac{d}{d\theta}\int_{a(\theta)}^{b(\theta)} f(x, \theta)\,dx = \int_a^b \frac{\partial f}{\partial\theta}\,dx + f(b, \theta)\,\dot b - f(a, \theta)\,\dot a .
> \end{align}
> $$
> The first term is differentiation under the integral sign on a fixed interval ([[Interchange of Differentiation and Expectation|interchange]], justified by the [[Dominated Convergence Theorem]]); the endpoint terms are the fundamental theorem of calculus. Each endpoint term is *the integrand times the outward speed of the endpoint*.

> [!abstract] General Case (Jumps)[^1]
> If $f(\cdot, \theta)$ is smooth on $[a, b]$ except at finitely many jumps $x^\star_1(\theta) < \dots < x^\star_m(\theta)$, with $\Delta f(x^\star) = f(x^{\star-}) - f(x^{\star+})$, then splitting at every jump and applying the rule to each piece gives
> $$
> \begin{align}
> \frac{d}{d\theta}\int_a^b f\,dx = \int_a^b \frac{\partial f}{\partial\theta}\,dx + \sum_{i=1}^m \dot x^\star_i\,\Delta f(x^\star_i) + (\text{endpoint terms}).
> \end{align}
> $$
> Each jump is an endpoint twice, with opposite normals. If the jump is given implicitly by $\psi(x^\star(\theta), \theta) = 0$, the [[Implicit Differentiation|implicit function theorem]] gives $\dot x^\star = -\dfrac{\partial\psi/\partial\theta}{\partial\psi/\partial x}$.

The $n$-dimensional version is the [[Reynolds Transport Theorem]]: the jump times the *normal* velocity, integrated over the moving discontinuity set.

# Properties
- **The sliver.** For $\theta \to \theta + \varepsilon$ the integral changes by a slab ($\varepsilon\,\partial_\theta f$ over the domain, seen by every frozen sample) and by slivers of width $\dot x^\star\varepsilon$ and height $\Delta f$ where the jumps swept. Both are $O(\varepsilon)$, but no fixed sample ever lands in a sliver, so naive automatic differentiation returns only the interior term ([[Pathwise Derivative Estimator]]).[^1]
- **When naive AD is right.** The boundary term is a product (velocity × jump), so it vanishes if nothing moves ($\dot x^\star = 0$: radiometric and most material parameters) or nothing jumps ($\Delta f = 0$; a moving *kink* reappears one derivative later).[^1]
- **Tangency.** Where $\partial\psi/\partial x \to 0$ the jump moves infinitely fast; in $n$ dimensions this denominator is $|\nabla\psi|$ ([[Normal Velocity of an Implicit Set]]), and boundary-sampling estimators hide their variance there.[^1]
- **The velocity is the density.** For $x \sim p_x$ and a jump at $x^\star(\theta)$, the $\theta$ at which a frozen sample crosses has density $p_\tau(\theta) = p_x(x^\star)\,|\dot x^\star|$, so the missing pathwise term $\mathbb{E}[\Delta \mid \tau = \theta]\,p_\tau(\theta)$ equals $\dot x^\star\Delta f$ (up to orientation).[^1]

# Questions
> [!question]- For $F(\theta) = \int_0^1\mathbf{1}[x < \theta](1 + 2\theta - x)\,dx$, what does naive AD with a frozen uniform sample return, and what is missing?
> The exact derivative is $F' = 1 + 3\theta$ (since $F = \theta + \tfrac32\theta^2$). Pathwise, the indicator's derivative is $0$ and the ramp's is $2$, so the expectation is $\int_0^1 \mathbf{1}[x<\theta]\,2\,dx = 2\theta$: the interior term only. The missing piece is the jump term $\dot x^\star\,\Delta f = 1\cdot(1 + \theta)$, since the step at $x^\star = \theta$ moves at speed $1$ and jumps from $1 + \theta$ to $0$.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L06: Leibniz, Reynolds, and the Interior/Boundary Decomposition (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
