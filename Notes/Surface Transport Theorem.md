---
tags:
  - mathematics
  - differential_geometry
---

# Definition
> [!abstract] Theorem (Surface Transport Theorem)[^1]
> Let $\mathcal{M}(\theta) \subset \mathbb{R}^3$ be a moving surface with unit normal $n$, velocity $v = v_{\tan} + V n$, total curvature $\kappa := -\operatorname{div}_{\mathcal{M}} n$, rim $\partial\mathcal{M}$, and conormal $m$ (tangent to $\mathcal{M}$, outward normal to the rim). For a field $\varphi$ smooth up to $\partial\mathcal{M}(\theta)$,
> $$
> \begin{align}
> \frac{d}{d\theta}\int_{\mathcal{M}(\theta)}\varphi\,dA = \int_{\mathcal{M}}\big(\varphi^\square - \varphi\,\kappa V\big)\,dA + \int_{\partial\mathcal{M}}\varphi\,V_{\partial\mathcal{M}}\,d\ell,
> \end{align}
> $$
> where $\varphi^\square := \dot\varphi - v_{\tan}\cdot\operatorname{grad}_{\mathcal{M}}\varphi$ is the normal time derivative and $V_{\partial\mathcal{M}} := v\cdot m$ is the rim's speed within the surface.

**Proof sketch.** Pull back to a reference surface; the area element changes at rate $\operatorname{div}_{\mathcal{M}}v$ ([[Euler's Expansion Formula]] on a surface), and
$$
\begin{align}
\operatorname{div}_{\mathcal{M}}v = \operatorname{div}_{\mathcal{M}}v_{\tan} + V\operatorname{div}_{\mathcal{M}}n + n\cdot\operatorname{grad}_{\mathcal{M}}V = \operatorname{div}_{\mathcal{M}}v_{\tan} - \kappa V,
\end{align}
$$
the last term vanishing because $\operatorname{grad}_{\mathcal{M}}V$ is tangential. The surface divergence theorem $\int_{\mathcal{M}}\operatorname{div}_{\mathcal{M}}w\,dA = \int_{\partial\mathcal{M}}w\cdot m\,d\ell$ (for tangent $w$), applied to $\varphi v_{\tan}$, sends the tangential part to the rim.

Normal motion cannot spread a surface within itself, only bend it, which is why the curvature appears. This is the surface version of the [[Reynolds Transport Theorem]], used per vertex in differentiable light transport, where path space is a product of moving surfaces.

# Properties
- For a sphere of radius $\theta$ with $\varphi = 1$: $V = 1$, $\kappa = -2/\theta$ (with outward $n$, $\operatorname{div}_{\mathcal{M}}n = 2/\theta$), giving $\frac{d}{d\theta}4\pi\theta^2 = \int 2/\theta\,dA = 8\pi\theta$.[^1]
- $\kappa$ here is minus the sum of principal curvatures, i.e. $-2H$ with $H$ the [[Mean Curvature|mean curvature]] (sign conventions vary).[^2]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L06: Leibniz, Reynolds, and the Interior/Boundary Decomposition (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Cermelli, Fried & Gurtin (2005), *Transport Relations for Surface Integrals Arising in the Formulation of Balance Laws for Evolving Fluid Interfaces*, J. Fluid Mech. 544.
[^2]: Added from general knowledge.
