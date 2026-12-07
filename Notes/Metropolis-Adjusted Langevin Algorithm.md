---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Metropolis-Adjusted Langevin Algorithm[^1]
> Propose by one Euler–Maruyama step of the Langevin diffusion $dX_t = \nabla \log \pi(X_t)\,dt + \sqrt{2}\,dW_t$, which drifts toward high-density regions:
> $$
> \begin{align}
> x' = x + \frac{\epsilon^2}{2}\,\nabla_x \log \pi(x) + \epsilon\,\xi, \qquad \xi \sim \mathcal{N}(0, I)
> \end{align}
> $$
> and accept or reject $x'$ with the [[Metropolis-Hastings Algorithm|Metropolis–Hastings]] ratio for the Gaussian proposal $q(x' \mid x) = \mathcal{N}\big(x + \tfrac{\epsilon^2}{2}\nabla\log\pi(x),\ \epsilon^2 I\big)$.

# Properties
- Needs only $\nabla \log \pi = \nabla \log \tilde{\pi}$, which is independent of the normalizing constant $Z$ (the [[Score Function|score]] of $\pi$).
- The Metropolis correction removes the discretization bias of the unadjusted Langevin step, making $\pi$ exactly stationary.
- Scales better with dimension than random walk proposals (step size $\epsilon \propto d^{-1/6}$ versus $d^{-1/2}$).
- A [[Markov Chain Monte Carlo]] method; [[Hamiltonian Monte Carlo]] with a single leapfrog step reduces to it.
- **Exact at any step, at a price.**[^2] Without the test the chain is the [[Unadjusted Langevin Algorithm]], biased by $O(\eta)$; the test makes a too-large step rejected rather than wrong, but needs $\log\pi$ itself (one extra simulation per step), not just its gradient. Evaluations per independent draw on a smooth $d$-dimensional target: random walk $\sim d$, MALA $\sim d^{1/3}$, HMC $\sim d^{1/4}$.
- **In rendering.**[^2] Used in [[Primary Sample Space|primary sample space]] with an Adam-style diagonal preconditioner ([[Metropolis Light Transport]]); adaptation from the chain's history breaks the Markov property unless it diminishes or is frozen.

[^1]: Monte Carlo Methods — Q&A Overview
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L19: Gradient-Based Sampling (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
