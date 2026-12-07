---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Pathwise Derivative Estimator[^1]
> Write $I(\theta) = \mathbb{E}[h(\theta, \xi)]$ in [[Primary Sample Space|primary sample space]] and differentiate the sample, holding the random numbers $\xi$ fixed:
> $$
> \begin{align}
> \langle I'(\theta)\rangle = \frac{\partial h}{\partial\theta}(\theta, \xi), \qquad \xi \sim \mathcal{U}[0,1)^k .
> \end{align}
> $$
> The sample $x(\theta, \xi)$ slides with $\theta$ (it is *attached*), so $\partial_\theta h$ must also differentiate the sampling procedure. This is what [[Automatic Differentiation]] of a Monte Carlo program returns without being asked.

> [!abstract] Theorem (Unbiasedness and the Missing Jump Term)[^1]
> If for almost every $\xi$ the map $\theta \mapsto h(\theta, \xi)$ is differentiable at $\theta_0$ and Lipschitz near $\theta_0$ with constant $M(\xi)$, $\mathbb{E}[M] < \infty$, then by the [[Dominated Convergence Theorem]]
> $$
> \begin{align}
> \frac{d}{d\theta}\mathbb{E}[h(\theta, \xi)] = \mathbb{E}\left[\frac{\partial h}{\partial\theta}(\theta, \xi)\right] \quad \text{at } \theta_0,
> \end{align}
> $$
> and the pathwise estimator is unbiased. A jump is not Lipschitz for any $M$. If paths jump by $\Delta$ at $\theta = \tau(\xi)$, with $\tau$ having density $p_\tau$, the difference quotients equal $\Delta/\varepsilon$ on a set of probability $\approx \varepsilon\, p_\tau(\theta_0)$, which is undominated, and the derivative keeps an extra term:
> $$
> \begin{align}
> \frac{d}{d\theta}\mathbb{E}[h] = \mathbb{E}\left[\frac{\partial h}{\partial\theta}\right] + \mathbb{E}\big[\Delta \mid \tau = \theta_0\big]\, p_\tau(\theta_0) .
> \end{align}
> $$

For $h = \mathbf{1}[\xi < \theta]$ with $\xi \sim \mathcal{U}[0,1]$, the pathwise derivative is $0$ almost surely, but $\frac{d}{d\theta}\mathbb{E}[h] = 0 + 1 \cdot 1 = 1$. For $x = -\log(1-\xi)/\theta$ (an [[Exponential Distribution|exponential]] draw by inversion), the path is smooth and the pathwise derivative is unbiased for $\frac{d}{d\theta}\frac{1}{\theta}$.

# Properties
- Other names: infinitesimal perturbation analysis (Ho & Cao 1983, discrete-event simulation); the [[Reparameterization Trick]] (Kingma & Welling 2014, variational inference). The alternative that differentiates the density instead of the path is the score-function estimator ([[REINFORCE]]).[^1]
- When the sampler does not depend on $\theta$, it coincides with the [[Detached Derivative Estimator]]. When it does, both can lose a term. The detached estimator loses it on the discontinuity set in $\Omega$, which can be named and sampled; the pathwise estimator loses it on that set's preimage in $[0,1)^k$, plus every discrete choice of the sampler. This is why differentiable Monte Carlo uses the detached order by default.[^1]
- **Finite differences with [[Common Random Numbers|common random numbers]]** are the pathwise derivative at a finite step $\varepsilon$. They do see the jumps, at variance $\propto 1/\varepsilon$; at $\varepsilon = 0$ they become AD, which does not. Independent samples cost variance $\propto 1/\varepsilon^2$.[^1]
- Attached estimators can be much noisier than detached ones, and the sampler is often not differentiable code (intersection or distance queries).[^1]

# Questions
> [!question]- A walk is terminated by [[Russian Roulette]] with survival probability $q(\theta)$, and the survivor is weighted by $1/q(\theta)$. What does the pathwise derivative miss, and does differentiating the $1/q$ weight make up for it?
> The roulette step $\mathbf{1}[\xi < q(\theta)]$ is a discrete choice with pathwise derivative $0$, so the pathwise estimator misses the jump term. Let $C$ be the (smooth) contribution beyond the roulette point. The estimator is $h = \mathbf{1}[\xi < q]\,C/q$ with $\mathbb{E}[h] = C$, so $\frac{d}{d\theta}\mathbb{E}[h] = C'$. Pathwise: $\mathbb{E}[\mathbf{1}[\xi<q](C'/q - C q'/q^2)] = C' - C q'/q$. The jump term is $\Delta \cdot p_\tau = (C/q)\cdot q' = C q'/q$, and adding it restores $C'$. So differentiating the weight does not make up for the missing term; it produces exactly its negative, and the bias is $-C\,q'/q$. The pathwise derivative is unbiased only if $q$ does not depend on $\theta$.

> [!question]- Application: Paper 1 replaces a hard truncation of a spectral expansion by a soft-cutoff roulette. In the language of this theorem, why does a hard, $\theta$-dependent cutoff break gradient estimates?
> A hard cutoff, i.e. keeping term $k$ iff $\lambda_k(\theta) < \Lambda$ or iff a uniform $\xi$ falls below a $\theta$-dependent threshold, is an indicator in $\theta$ for fixed randomness. Its pathwise derivative is zero almost surely, and the derivative of the expectation carries a jump term $\mathbb{E}[\Delta \mid \tau = \theta]\,p_\tau(\theta)$ concentrated where a term enters or leaves. That set has probability zero under any fixed sample, so AD never sees it. A soft cutoff makes the term weights smooth (Lipschitz) in $\theta$, so the domination hypothesis holds, the interchange is legal, and the pathwise gradient is unbiased.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
