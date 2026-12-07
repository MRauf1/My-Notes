---
tags:
  - statistics
  - bayesian_statistics
---

# Definition
> [!info] Bayesian Experimental Design[^1]
> Choose the next measurement condition $c$ to maximize the expected information it gives about $\theta$, the [[Mutual Information|mutual information]] between $\theta$ and the not-yet-taken observation $Y(c) = f(\theta; c) + \varepsilon$:
> $$
> \begin{align}
> c^\star = \arg\max_c\ \mathcal{I}\big(\theta; Y(c)\big), \qquad \mathcal{I}\big(\theta; Y(c)\big) = h\big(Y(c)\big) - h(\varepsilon)
> \end{align}
> $$
> when the noise $\varepsilon$ is independent of $\theta$ and does not depend on $c$. So it suffices to maximize the [[Differential Entropy|entropy]] of the predicted observation under the current posterior.

**Derivation.** $\mathcal{I}(\theta; Y) = h(Y) - h(Y \mid \theta)$, and given $\theta$, $Y$ is $\varepsilon$ shifted by the constant $f(\theta; c)$, so $h(Y \mid \theta) = h(\varepsilon)$.

# Properties
- **Entropy, not spread.** The predictive standard deviation $\sigma_f$ is only a Gaussian stand-in, $h \le \frac12\log(2\pi e\,\sigma_f^2)$, with equality only for a Gaussian. Two far-apart camps or one outlier inflate $\sigma_f$ but not $h$.[^1]
- **In practice** (appearance acquisition): draw posterior samples $\theta_i$, render each under candidate $c$, estimate each pixel's predictive density by [[Kernel Density Estimation]] of the $n$ values, treat pixels as independent, and sum their entropies. Pick greedily, observe, resample the posterior, repeat. This beats evenly spaced views at every budget.[^1]
- Selecting the observation that cuts the ridge of an ill-posed posterior ([[Bayesian Inverse Problem]]).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L18: Bayesian Inverse Problems (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Zhou, Zhang, Dong, Marshall & Zhao (2024), *Estimating Uncertainty in Appearance Acquisition*, EGSR.
