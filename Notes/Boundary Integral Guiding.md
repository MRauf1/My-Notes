---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Boundary Integral Guiding[^1]
> Importance sampling of the boundary term of the [[Differential Path Integral]] in [[Primary Sample Space|primary sample space]]. The grazing segment is drawn by three random numbers (edge and point on it, then direction), so the boundary integral is
> $$
> \begin{align}
> \int_{[0,1)^3} F(u)\,du, \qquad F(u_1, u_2) = \underbrace{\mathbf{1}_{\text{adm}}\,\hat f^B J_B}_{\text{segment}}\cdot\underbrace{h^S}_{\text{source subpath}}\cdot\underbrace{h^D}_{\text{detector subpath}},
> \end{align}
> $$
> estimated as $F/p(u)$. Since the ideal $p \propto |F|$ is unavailable (two factors are themselves integrals), a proxy $\tilde F$ (photon and importon maps in place of $h^S, h^D$) is fitted with an adaptive **tree** over the cube: split $u_1$ by edge, and split each box along its worst axis until a linear fit of $\tilde F$ from 32 samples is within tolerance. Sample by picking a leaf $\propto$ its fitted mass and inverting the fit.

$F$ is nonzero only on a sliver of the cube, in pieces: *gaps* from second-order visibility, *jumps* from the edges' arbitrary index order, *spikes* from $J_B$ at grazing angles. The estimator is unbiased wherever the density stays positive where $F \ne 0$, but a fit cannot find a piece that none of its samples hit.

# Properties
- **Two guided strategies, combined.** Light sampling (the segment's source end on the emitter) fails under distant light with one bright direction, while direction sampling fails at shadows. Both are guided and combined with the balance heuristic of [[Multiple Importance Sampling]]. The densities are compared in $(x_B, \omega_B)$, each divided by its own Jacobian, using $p_\bullet \approx \tilde F_\bullet/c_\bullet$ for $O(1)$ weights. Weights summing to one keep MIS unbiased, so the approximation costs only variance.[^1]
- **Edge sorting.** Reordering edges greedily into chains of similar direction makes $x_B(u_1)$ continuous along a chain, so the target has fewer jumps and the trees stay shallow. With sorting, equal-time RMSE fell from 4.72 to 2.80 in the paper's test.[^1]
- **Five ways to find the pieces.** *Detect* (per-vertex silhouette search, [[Edge Sampling (Differentiable Monte Carlo)|edge sampling]]); *guide* (this); *project* (move ordinary samples onto nearby outlines); *walk* ([[Markov Chain Monte Carlo Boundary Sampling|an MCMC chain]]); *relax* (a kernel of radius $r$ around $\Gamma$, consistent as $r \to 0$). The first four are unbiased and pay in structure, variance or correlation; the last pays in bias.[^1]
- Degrades for finely tessellated geometry, where the boxes multiply; media make the cube five-dimensional.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L11: Estimating Boundary Integrals (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Yan, Lassner, Budge, Dong & Zhao (2022), *Efficient Estimation of Boundary Integrals for Path-Space Differentiable Rendering*, ACM TOG 41(4).
