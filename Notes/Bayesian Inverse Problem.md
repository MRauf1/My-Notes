---
tags:
  - statistics
  - bayesian_statistics
---

# Definition
> [!info] Bayesian Inverse Problem[^1]
> An [[Inverse Problem]] written as a [[Posterior Distribution|posterior]]. With observations $y_i = f(\theta; c_i) + \varepsilon_i$, $\varepsilon_i \sim \mathcal{N}(0, \sigma^2 I)$, and a prior $p(\theta) \propto e^{-\lambda R(\theta)/2\sigma^2}$,
> $$
> \begin{align}
> p(\theta \mid y) \propto p(y \mid \theta)\,p(\theta), \qquad -\log p(\theta \mid y) = \sum_i\frac{\|y_i - f(\theta; c_i)\|^2}{2\sigma^2} + \frac{\lambda R(\theta)}{2\sigma^2} + \text{const} = \frac{\mathcal{L}(\theta)}{2\sigma^2} + \text{const}.
> \end{align}
> $$
> The regularized least-squares loss is a negative log-posterior: a squared loss is a Gaussian negative log-likelihood, an $L^1$ loss is Laplace noise, and a regularizer is a negative log-prior. Its minimizer is the MAP estimate; the noise scale $\sigma$ gives the objective a **width**.

**An ill-posed problem is a posterior with a ridge.** When the data cannot separate some combination of unknowns (reflectance × light; absorption and reduced scattering in a medium), the posterior concentrates on a curve or surface. The MAP is *a* point on the ridge, chosen by the start and the optimizer. The posterior mean can lie off the ridge, fitting nothing. The distribution itself is the answer: a width per unknown, the combination the data left free, and what a new measurement would teach ([[Bayesian Experimental Design]]). A regularizer picks a point on the ridge; the posterior reports the ridge.

# Properties
- **Sampling it.** The posterior is known up to a constant, which is one simulator call per evaluation, so it is sampled by [[Markov Chain Monte Carlo]] ([[Metropolis-Hastings Algorithm]], [[Metropolis-Adjusted Langevin Algorithm|MALA]]) or by interacting particles ([[Stochastic Particle-Optimization Sampling]]). Means, standard deviations and probabilities are then averages over draws.[^1]
- **Variance is not uncertainty.** The variance of a Monte Carlo estimator comes from which random walks were drawn and vanishes as $1/N$. Posterior uncertainty comes from which scenes could have produced the data and is unchanged as $N \to \infty$; it shrinks only with observations that cut the ridge, or with a stronger prior (which is cheating unless the prior is true). A sampler fed Monte Carlo gradients carries both.[^1]
- **Summary likelihoods.** When pixel losses are meaningless (procedural textures with a random seed), the likelihood can be Gaussian in a summary statistic $S$ of the image; what $S$ forgets, no posterior recovers.[^1]
- Model error is not uncertainty: a material outside the model gets a confident, wrong posterior; and a hand-set $\sigma$ makes the widths only relative.[^1]

# Questions
> [!question]- With a flat prior and $\sigma \to 0$, a single measurement $y = f(\theta)$ of two unknowns concentrates the posterior on the ridge $\{f = y\}$. How is the mass distributed along the ridge, and is the posterior mean on it?
> By the coarea formula, $\int g(\theta)\,\frac{1}{\sqrt{2\pi}\sigma}e^{-(y - f(\theta))^2/2\sigma^2}\,d\theta = \int\Big[\int_{\{f = s\}}\frac{g}{|\nabla f|}\,d\ell\Big]\frac{e^{-(y-s)^2/2\sigma^2}}{\sqrt{2\pi}\sigma}\,ds \to \int_{\{f = y\}}\frac{g}{|\nabla f|}\,d\ell$. So the limiting density along the ridge is proportional to $1/|\nabla f|$: mass piles up where the measurement is least sensitive. The mean is a weighted centroid of a curve, and for a curved ridge the centroid generally lies off the curve, so it fits none of the data.

> [!question]- Application: for Paper 1b's linear-Gaussian setting, $y = A\theta + \varepsilon$ with $\varepsilon \sim \mathcal{N}(0, \sigma^2 I)$ and prior $\theta \sim \mathcal{N}(0, C)$, what is the posterior, and what plays the role of the ridge?
> The posterior is Gaussian with covariance $\Sigma = (A^\top A/\sigma^2 + C^{-1})^{-1}$ and mean $\Sigma A^\top y/\sigma^2$. Directions in the null space of $A$ receive no information: their posterior variance equals the prior's, and in the limit of a flat prior ($C^{-1} \to 0$) they become exactly flat directions of the negative log-posterior (the ridge). Directions with large singular values of $A$ are pinned down with variance $\approx \sigma^2/s_k^2$. If $A^\top A$ and $C$ commute, they share an eigenbasis and the posterior is diagonal there, with per-mode variance $(s_k^2/\sigma^2 + 1/c_k)^{-1}$.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L18: Bayesian Inverse Problems (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Guo, Hašan, Yan & Zhao (2020), *A Bayesian Inference Framework for Procedural Material Parameter Estimation*, Computer Graphics Forum (Pacific Graphics).
