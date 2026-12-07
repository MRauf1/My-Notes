---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Differentiable SDF Rendering[^1]
> A [[Warped-Area Reparameterization|warp field]] built from a [[Signed Distance Function]] instead of auxiliary rays. Define on all of $\mathbb{R}^3$
> $$
> \begin{align}
> W(x, \theta) = -n(x, \theta_0)\,\phi(x, \theta), \qquad \partial_\theta W\big|_{\phi = 0} = -n\,\partial_\theta\phi = V\,n,
> \end{align}
> $$
> the arrow from $x$ to its nearest surface point (with $n = \nabla\phi$ held at the current $\theta_0$). On the surface its derivative is the surface's normal motion; off it, the nearest point's motion carried along the normal. It is projected onto directions by reading it at one distance $\bar t(\omega)$ along each ray:
> $$
> \begin{align}
> \partial_\theta T(\omega) = \frac{1}{\bar t}\big(I - \omega\omega^\top\big)\,\partial_\theta W(x_{\bar t}).
> \end{align}
> $$
> $\bar t = \sum_i k_i t_i/\sum_i k_i$ is a weighted average over the [[Sphere Tracing|sphere tracer's]] own steps, with harmonic weights $k_i = 1/(D + B)$ that blow up at grazing steps (small $|\phi_i|$, $n_i \perp \omega$). The boundary test $B$ is read off the distance field.

On an outline the trail piles up at the tangent point, so the warp equals the outline's speed there: it is consistent and continuous, hence exact, with no auxiliary rays (about $1.9\times$ the cost of shading gradients alone).

# Properties
- **Representation decides the estimator.** A mesh has listable edges (edge sampling or a warp); an SDF has a condition and a distance everywhere (this warp); an emissive volume (NeRF) has no discontinuity at all, so AD returns the exact derivative of a biased $O(1/N)$ ray-marching quadrature, but with no shadows or interreflection in the model; [[3D Gaussian Splatting]] hides the discontinuity in the sort order.[^1]
- **Limits.** Shadow rays need a *nested* reparameterization (their origin moves with the primary hit and its warp); the weights have untuned constants; variance where nothing moves; non-convex shapes (holes filled between legs).[^1]
- Reconstructs shapes from RGB losses alone, with no masks; ignoring the discontinuities diverges.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L16: Representations and the Estimators Hiding Inside Them (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Vicini, Speierer & Jakob (2022), *Differentiable Signed Distance Function Rendering*, ACM TOG 41(4).
