---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Interchange of Differentiation and Expectation[^1]
> Differentiating a Monte Carlo estimator is not, in general, the same as estimating the derivative:
> $$
> \begin{align}
> \frac{d}{d\theta}\mathbb{E}[X_\theta] \neq \mathbb{E}\left[\frac{d}{d\theta}X_\theta\right]
> \end{align}
> $$
> Exchanging the derivative and the expectation requires regularity that a general parametrized random variable $X_\theta$ does not have.

Equality holds when the pointwise derivative $\frac{d}{d\theta}X_\theta$ exists and is dominated by an integrable random variable uniformly in a neighborhood of $\theta$ — the hypothesis of the [[Dominated Convergence Theorem]] applied to the difference quotients $\frac{X_{\theta+h}-X_\theta}{h}$. Continuity of $X_\theta$ in $\theta$ alone is not sufficient to license the exchange.

What breaks the domination hypothesis in Monte Carlo simulation is a term supported on the set where the integrand jumps discontinuously in $\theta$ (e.g. a visibility boundary in [[Forward Problem (Simulation)|rendering or particle transport]]). This set has [[Measure (Measure Theory)|measure]] zero, which is exactly why i.i.d. sampling from the forward distribution never lands on it, and exactly why its contribution to the true derivative is nevertheless not small. Recovering this missing term is the [[Reynolds Transport Theorem|boundary term]] of the Leibniz rule for a moving domain.

In [[Primary Sample Space|primary sample space]], where $X_\theta = h(\theta, \xi)$, a sufficient condition is that $\theta \mapsto h(\theta, \xi)$ is differentiable at $\theta_0$ and Lipschitz near it with an integrable constant $M(\xi)$. A jump of size $\Delta$ at $\theta = \tau(\xi)$ violates this and adds the term $\mathbb{E}[\Delta \mid \tau = \theta_0]\,p_\tau(\theta_0)$ to the derivative ([[Pathwise Derivative Estimator]]).[^2]

# Properties
- Differentiating first and then sampling gives the [[Detached Derivative Estimator]]; changing variables to the random numbers first gives the [[Pathwise Derivative Estimator]]. Both need this interchange.[^2]
- One of the [[Five Obstacles to Differentiating Monte Carlo Estimators|five obstacles]] to differentiating a Monte Carlo simulator.

[^1]: Differentiable Monte Carlo — Course Lecture Notes, University of Illinois (Fall 2026)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
