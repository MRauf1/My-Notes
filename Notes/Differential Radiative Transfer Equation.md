---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Differential Radiative Transfer Equation[^1]
> Differentiating the [[Integral Form of the Radiative Transfer Equation|integral form of the RTE]] with the [[Reynolds Transport Theorem|interior/boundary decomposition]] shows that the derivative $\dot L = \partial_\theta L$ obeys the same transport equation with new sources. Writing the RTE as $L = \mathcal{K}L + L^{(0)}$,
> $$
> \begin{align}
> \dot L = \mathcal{K}\dot L + \underbrace{\big[\dot\mu,\ \dot f_p,\ \dot f_s,\ \dot L_e,\ \dot{\mathcal{T}}\big]}_{\text{interior sources (from } L)} + \underbrace{\big[\dot D \text{ at every far end},\ \text{outlines at every vertex}\big]}_{\text{boundary sources (from } L)} .
> \end{align}
> $$
> Along a ray from $x$ to its far end $x_\partial = x - D\omega$ on a surface $\psi = 0$, the moving endpoint contributes the Leibniz term $\dot D\,[\mathcal{T}\mu_s L_{\text{ins}}](x_\partial)$, with
> $$
> \begin{align}
> \dot D = \frac{\partial_\theta\psi + \langle\nabla\psi,\ \dot x - D\dot\omega\rangle}{\langle\nabla\psi,\ \omega\rangle}.
> \end{align}
> $$

There are two kinds of integral and two kinds of discontinuity. On the sphere of directions the domain is fixed and the integrand jumps at outlines (as in [[Edge Sampling (Differentiable Monte Carlo)|edge sampling]]). Along a segment the integrand is smooth but the domain $[0, D(\theta)]$ moves. Since $\dot L$ is radiance-like, the walk that estimates $L$ estimates $\dot L$, carrying $(x, \dot x, \omega, \dot\omega)$ down the recursion.

# Properties
- **No set to find for the far end.** The free flight reaches the surface with probability $\mathcal{T}(D)$, the term's own weight, so a walk that reaches the surface pays $\dot D\,\mu_s L_{\text{ins}}(x_\partial)$.[^1]
- **Cost.** The other side of each outline needs a side path at every vertex: $O(K^2)$ per path of length $K$ (about $10\times$ a plain walk for one derivative, about $2\times$ for ten).[^1]
- **Limits.** Assumes continuous coefficients, no point lights, and no ideal mirrors (a mirror puts the image of every edge into $\Gamma$). Unidirectional only; the [[Differential Path Integral]] gives a path-space form.[^1]
- It is the transport analogue of a sensitivity equation plus Hadamard's boundary source ([[Hadamard's Shape Derivative Formula]]).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L07: Differential Light Transport (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Zhang, Wu, Zheng, Gkioulekas, Ramamoorthi & Zhao (2019), *A Differential Theory of Radiative Transfer*, ACM TOG 38(6).
