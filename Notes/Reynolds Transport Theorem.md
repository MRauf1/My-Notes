---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Reynolds Transport Theorem (Leibniz Rule for a Moving Domain)[^1]
> The derivative of a parameter-dependent integral over a domain $\Omega(\theta)$ that itself moves with $\theta$ splits into an interior and a boundary term:
> $$
> \begin{align}
> \frac{d}{d\theta}\int_{\Omega(\theta)} f = \underbrace{\int_{\Omega(\theta)} \frac{\partial f}{\partial \theta}}_{\text{interior}} + \underbrace{\int_{\partial\Omega(\theta)} f\,(v\cdot n)}_{\text{boundary}}
> \end{align}
> $$
> where $v$ is the velocity of a point on the boundary $\partial\Omega(\theta)$ with respect to $\theta$, and $n$ is the outward unit normal to $\partial\Omega(\theta)$.

The interior term is what naive automatic differentiation computes: it differentiates the integrand while treating the domain as fixed. The boundary term is what naive automatic differentiation misses entirely, since it arises purely from the domain's motion rather than from any pointwise change in $f$.

Interpretation: the interior term captures the continuous variation of $f$ inside $\Omega(\theta)$, while the boundary term captures the effect of $\Omega(\theta)$'s motion sweeping across a discontinuity of $f$ at its edge — so, informally, the interior/boundary split mirrors a continuous/discontinuous split of the integrand's dependence on $\theta$.

There are two ways to recover the boundary term:
- Sample the boundary explicitly: locate the discontinuity and integrate over it directly ([[Edge Sampling (Differentiable Monte Carlo)|edge sampling]], then path-space boundary integrals).
- [[Reparameterization (Differentiable Monte Carlo)|Reparameterize]]: change variables so that the discontinuity no longer moves with $\theta$, absorbing the boundary term back into an interior term of the reparameterized integrand.

> [!abstract] General Case (Interior/Boundary Decomposition)[^2]
> If, in addition, $f$ jumps across a moving hypersurface inside the domain, let $\Gamma(\theta)$ be *everything that jumps*: every interface and $\partial\Omega$ itself (with $f \equiv 0$ outside). With $n$ on $\Gamma$ pointing from the $-$ to the $+$ side, $\Delta f = f^- - f^+$, and $V = v\cdot n$,
> $$
> \begin{align}
> \frac{d}{d\theta}\int_{\Omega(\theta)} f\,d\Omega = \underbrace{\int_{\Omega(\theta)}\frac{\partial f}{\partial\theta}\,d\Omega}_{\text{interior}} + \underbrace{\int_{\Gamma(\theta)}\Delta f\,V\,d\Gamma}_{\text{boundary}} .
> \end{align}
> $$
> Proof: apply the theorem to each side of $\Gamma$ and add. A domain boundary is the case $f^+ = 0$.

**Proof in three steps.**[^2] (1) *Pull back* by a motion $x = X(p, \theta)$ from a fixed reference domain $\mathcal{B}$, so $I = \int_{\mathcal{B}} f(X, \theta)\,J\,d\mathcal{B}$ with $J = \det\nabla_p X$; the interchange is now legal. (2) *Two rates*: $\partial_\theta[f(X,\theta)J] = \dot f J + f\dot J$ with the material derivative $\dot f = \partial_\theta f + v\cdot\nabla f$ and $\dot J = J\operatorname{div} v$ ([[Euler's Expansion Formula]]). (3) *Push forward and apply the divergence theorem*: $\int_\Omega[\partial_\theta f + \operatorname{div}(fv)] = \int_\Omega\partial_\theta f + \int_{\partial\Omega} f\,v\cdot n$.

**Only the normal velocity survives.**[^2] Two motions of the same family of domains differ on the boundary only tangentially, so $V = v\cdot n$ belongs to the shapes, not to the motion; it can be computed from a local parameterization or from an implicit description ([[Normal Velocity of an Implicit Set]]). This boundary integral is the *shape derivative* of Hadamard (1908) and Zolésio's speed method.

**Three forms, one derivative.**[^2] Each line of the proof is an estimation strategy:

| Form | Formula | What must be constructed |
|---|---|---|
| Material | $\int_{\mathcal{B}}\partial_\theta[f(X,\theta)\,J]\,d\mathcal{B}$ | a motion $X$ of every point ([[Reparameterization (Differentiable Monte Carlo)\|reparameterization]]) |
| Divergence | $\int_\Omega[\partial_\theta f + \operatorname{div}(fv)]\,d\Omega$ | a velocity field $v$ on all of $\Omega$ ([[Warped-Area Reparameterization]]) |
| Boundary | $\int_\Omega\partial_\theta f + \int_{\Gamma}\Delta f\,V$ | $V$ on $\Gamma$ and a sampler for $\Gamma$ ([[Edge Sampling (Differentiable Monte Carlo)\|edge sampling]]) |

The split into interior and boundary terms depends on the form; only the sum is invariant. For example, for $\int_0^1\mathbf{1}[x<\theta](1+2\theta-x)\,dx$, the jump form gives $2\theta + (1+\theta)$, while the reference form $x = \theta p$ gives $\tfrac32\theta + (1 + \tfrac32\theta)$. On surfaces the same derivation adds a curvature term ([[Surface Transport Theorem]]). The one-dimensional case is the [[Leibniz Integral Rule]].

# Properties
- When $\Omega(\theta)$ does not depend on $\theta$, $v\cdot n = 0$ and the boundary term vanishes, recovering ordinary [[Interchange of Differentiation and Expectation|differentiation under the integral sign]].
- Repairs the [[Interchange of Differentiation and Expectation|interchange of differentiation and expectation]] for integrands whose discontinuity moves with $\theta$.

[^1]: Differentiable Monte Carlo — Course Lecture Notes, University of Illinois (Fall 2026)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L06: Leibniz, Reynolds, and the Interior/Boundary Decomposition (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
