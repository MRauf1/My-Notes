---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Unadjusted Langevin Algorithm[^1]
> To sample $\pi(\theta) \propto e^{-U(\theta)}$, iterate gradient descent with Gaussian noise of variance tied to the step:
> $$
> \begin{align}
> \theta_{k+1} = \theta_k - \eta\,\nabla U(\theta_k) + \sqrt{2\eta}\,\xi_k, \qquad \xi_k \sim \mathcal{N}(0, I).
> \end{align}
> $$
> It is the Euler–Maruyama discretization of the Langevin diffusion $d\theta = -\nabla U\,dt + \sqrt2\,dW$, which has $e^{-U}$ as its stationary density. Every step is taken (no accept/reject test), and the stationary distribution of the chain is off from $e^{-U}$ by $O(\eta)$.

Without the noise this is gradient descent, which stops at a minimizer. Noise of variance $2\eta$ spreads the states exactly as much as the gradient gathers them, so in the limit $\eta \to 0$ the chain visits the whole posterior. It needs only $\nabla U$: the normalizing constant never enters.

# Properties
- **Temperature.** Replacing $\sqrt{2\eta}$ by $\sqrt{2\eta T}$ samples $e^{-U/T}$: $T \to 0$ is descent, $T = 1$ the posterior, $T > 1$ a flattened one.[^1]
- **Gaussian case.** For $U = \theta^2/(2s^2)$ the chain is an AR(1) process $\theta_{k+1} = (1 - \eta/s^2)\theta_k + \sqrt{2\eta}\,\xi_k$ with stationary variance $\frac{2\eta}{1 - (1-\eta/s^2)^2} = \frac{s^2}{1 - \eta/(2s^2)}$. This is too wide by a factor $1 + O(\eta)$ and diverges at $\eta = 2s^2$, the same step at which gradient descent on $U$ diverges.[^2]
- **Against MALA.** The [[Metropolis-Adjusted Langevin Algorithm]] uses the step as a proposal and is exact at any $\eta$, but needs $U$ itself at every proposal. ULA is the right choice when $U$ cannot be evaluated and only its gradient can be estimated, e.g. a learned score in [[Diffusion Posterior Sampling]], or a Monte Carlo gradient. With a noisy gradient, which distribution the chain settles in is an open question.[^1]
- **Preconditioning.** $\theta_{k+1} = \theta_k - \eta M\nabla U + \sqrt{2\eta}\,M^{1/2}\xi$ still targets $e^{-U}$ for any fixed positive-definite $M$. With $M$ near the posterior covariance, ridges become round (common choices: the inverse Fisher / Gauss–Newton matrix, or Adam's diagonal). A position-dependent $M(\theta)$ needs an extra drift term, and an $M$ learned from the chain's history makes the chain non-Markov.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L19: Gradient-Based Sampling (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Derived from the slide's self-check; standard AR(1) stationary variance.
