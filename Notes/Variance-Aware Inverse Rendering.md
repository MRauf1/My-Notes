---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Variance-Aware Inverse Rendering[^1]
> Optimize a scene (or a sampler) for a render of $K$ samples per pixel with the loss
> $$
> \begin{align}
> \mathcal{L} = \mathcal{L}_{\text{fit}}(I, I_0) + \frac{\lambda}{K}\,\mathrm{Var}[\langle I\rangle], \qquad \partial_\theta\mathcal{L} = \frac{\partial\mathcal{L}_{\text{fit}}}{\partial I}\,\partial_\theta I + \frac{\lambda}{K}\,\partial_\theta\mathrm{Var}[\langle I\rangle],
> \end{align}
> $$
> using an unbiased estimator of the **variance derivative**. The second moment is itself a path integral,
> $$
> \begin{align}
> \mathbb{E}[\langle I\rangle^2] = \int_\Omega \frac{f^2}{p}\,d\mu = \int_\Omega h\,d\mu, \qquad \partial_\theta\mathrm{Var}[\langle I\rangle] = -2I\,\partial_\theta I + \partial_\theta\mathbb{E}[\langle I\rangle^2],
> \end{align}
> $$
> and $h = f^2/p$ has $f$'s discontinuities and no others (if $p$ is continuous off visibility boundaries). So $\partial_\theta\mathbb{E}[\langle I\rangle^2]$ has the usual interior and boundary terms ([[Reynolds Transport Theorem]]), with $\hat h$ in place of $\hat f$.

The estimator uses four paths: $\bar x_1$ for $\langle I\rangle$, independent of $\bar p_2$ (interior) and $\bar p_3$ (boundary) for $\langle\partial_\theta I\rangle$, plus a boundary path $\bar p_4$ for $\Delta\hat h$. Independence is needed so that the expectation of the product is the product of expectations ([[Dual-Buffer Estimator]]).

# Properties
- **The density does not detach.** $\partial_\theta(f^2/p) = 2f\,\partial_\theta f/p - (f^2/p)\,\partial_\theta\log p$. The score term cancels for $\partial_\theta I$, which justifies the [[Detached Derivative Estimator|detached]] default, but not for the second moment. Detached AD of a moment integrator keeps only the first term and is biased.[^1]
- **Sampler parameters.** If $\theta$ appears only in $p$ (a light-selection probability, a mixture weight), then $\partial_\theta I = 0$ and $\partial_\theta\mathrm{Var} = -\mathbb{E}\big[\langle I\rangle^2\,\partial_\theta\log p\big]$: a [[Score Function|score-function]] estimator with $\langle I\rangle^2$ in place of $f$ (as in [[REINFORCE]]), with the same remedy, a baseline.[^1]
- **A little bias for less variance.** For a given scene $\theta_0$, changing it to $\theta$ gives $\mathbb{E}[(\langle I\rangle_K - I_0)^2] = (I(\theta) - I(\theta_0))^2 + \mathrm{Var}/K$. The bias² term is flat at $\theta_0$, so the first step is all variance: slightly roughening near-specular surfaces lowers noise at almost no visible cost. One single-sample estimator serves every $K$, since $\mathrm{Var}[\langle I\rangle_K] = \mathrm{Var}/K$.[^1]
- The variance term is the gap that same-sample losses already contain ([[Expected Squared-Error Loss of a Noisy Monte Carlo Estimator]]); here it is kept deliberately and differentiated correctly.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L13: Variance — Reducing It, Estimating It, Differentiating It (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Yan, Pegoraro, Droske, Vorba & Zhao (2024), *Differentiating Variance for Variance-Aware Inverse Rendering*, SIGGRAPH Asia.
