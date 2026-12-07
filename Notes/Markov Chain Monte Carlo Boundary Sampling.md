---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Markov Chain Monte Carlo Boundary Sampling[^1]
> Estimate the boundary term $I_{\text{bnd}} = \int F(u)\,V(p_0^D)\,du$ of the [[Differential Path Integral]] (over [[Primary Sample Space|primary sample space]], with $F = \Delta\hat f\,J_u \ge 0$) by running a [[Markov Chain Monte Carlo|Markov chain]] whose stationary density is $F/c$, **leaving out the normal velocity $V$**. Then every sample contributes the same kind of term:
> $$
> \begin{align}
> \langle I_{\text{bnd}}\rangle = \frac1N\sum_{i=1}^N\frac{F_i V_i}{F_i/c} = \frac{c}{N}\sum_{i=1}^N V\big(p^D_{0,i}\big), \qquad c = \int F\,du,
> \end{align}
> $$
> with $c$ estimated by one ordinary Monte Carlo pass. The chain never evaluates what it estimates; it only finds where the boundary paths are.

$V$ is left out of the target because it changes sign, is expensive per sample in reverse mode, and is a vector when there are many parameters, while a target density must be a nonnegative scalar.

# Properties
- **Why plain chains get stuck.** $F$ lives in about three boxes per mesh edge, and the boundary ray changes drastically across a box's wall, so random-walk [[Metropolis-Hastings Algorithm|Metropolis]] steps that leave a box are almost always rejected.[^1]
- **Rolling.** A step that would leave the box is continued along the mesh: off the edge, switch to an admissible edge at the shared vertex while keeping the world-space direction; out of the wedge, roll the ray across the face to its other edge; around, wrap. The reverse move retraces each rule with the same probability, so the proposal stays symmetric and the chain stays exact.[^1]
- **Langevin steps** ($\frac{\sigma^2}{2}\nabla_u\log F$ drift, [[Metropolis-Adjusted Langevin Algorithm|MALA]]) with steps rescaled to be even in path space. Chains are seeded by [[Resampled Importance Sampling|resampling]] stage-1 paths $\propto F/p$.[^1]
- **Costs.** Correlation between samples (fewer, longer chains reconstruct worse), and a reliance on mesh topology, so level sets and volumes remain open. Chains can be trapped in a mode.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L11: Estimating Boundary Integrals (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Xu, Bangaru, Li & Zhao (2024), *Markov-Chain Monte Carlo Sampling of Visibility Boundaries for Differentiable Rendering*, SIGGRAPH Asia.
