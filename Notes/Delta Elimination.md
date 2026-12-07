---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Delta Elimination[^1]
> A compiler rule that differentiates integrals of programs with **parametric discontinuities** (conditionals whose condition mentions both a variable of integration $x$ and a parameter $\theta$) exactly. It uses two rewrites. First, the chain rule applied to a conditional produces a [[Dirac Delta Function|Dirac delta]]:
> $$
> \begin{align}
> \frac{\partial}{\partial\theta}\mathrm{IfElse}\big(\psi(x,\theta) < 0,\ f^-,\ f^+\big) = \mathrm{IfElse}\big(\psi < 0,\ \partial_\theta f^-,\ \partial_\theta f^+\big) + (f^+ - f^-)\,\delta\big(\psi(x,\theta)\big)\,\partial_\theta\psi .
> \end{align}
> $$
> Second, under the integral sign the delta is removed by the sifting property with the condition's Jacobian:
> $$
> \begin{align}
> \int_a^b\delta\big(\psi(x,\theta)\big)\,\phi(x)\,dx = \sum_{x^\star\in(a,b):\,\psi(x^\star,\theta)=0}\frac{\phi(x^\star)}{|\partial_x\psi(x^\star,\theta)|}.
> \end{align}
> $$
> Together they emit the boundary term $\sum_{x^\star}\Delta f\,V$ of the [[Leibniz Integral Rule]], with $V$ given by the implicit function theorem.

The first term is what every AD tool computes (the trace's derivative); the second is what they drop. It requires the integral to be a construct of the language (as in Teg), since a delta is meaningful only under an integral sign. AD of the sampled estimator never saw an integral, only a sum over samples ([[Automatic Differentiation]]).

# Properties
- **Several variables.** For $\psi$ affine in the variables of integration: normalize $\delta(\psi) = \delta(\psi/|\nabla\psi|)/|\nabla\psi|$, rotate to (signed distance $u$, arc length $v$), and sift in $u$. What remains is $\int_\Gamma\Delta f\,\frac{\partial_\theta\psi}{|\nabla\psi|}\,d\Gamma$, still an integral, one dimension down ([[Reynolds Transport Theorem]]).[^1]
- **Requirements.** A condition that can be solved for its root (affine, or bilinear in two variables, or made so by a user-supplied bijection with its Jacobian; e.g. polar coordinates for a disc). The integral and integrand in one place (whole-program rewriting). Discontinuities that do not overlap or touch (*transversality*, since a delta on another's jump is undefined). Visibility has no closed-form $\psi$, so finding $\Gamma$ remains a sampling problem.[^1]
- **Potto** (2024) treats the delta as a run-time value sampled at the discontinuities, which allows separate compilation; Teg rewrites it away statically.[^1]
- **What no compiler is told.** Which coordinates to use, how to find and sample $\Gamma$ in $n$ dimensions, and the sampling density $p$ (which must stay [[Detached Derivative Estimator|detached]]). These are modeling choices, not derivative rules. Aether (2017) derives densities for samplers but not derivatives.[^1]

# Questions
> [!question]- Apply delta elimination to $\frac{d}{d\theta}\int_0^1\mathbf{1}[x^2 < \theta]\,e^x\,dx$ for $0 < \theta < 1$.
> With $\psi = x^2 - \theta$ the first rule gives an interior term $0$ (the branches $e^x$ and $0$ do not depend on $\theta$) plus $\int_0^1 (e^x - 0)\,\delta(x^2 - \theta)\cdot(+1)\,dx$, since $f^- = e^x$ (inside, $\psi < 0$), $f^+ = 0$ and $\partial_\theta\psi = -1$, so $(f^+ - f^-)\,\partial_\theta\psi = e^x$. The only root in $(0,1)$ is $x^\star = \sqrt\theta$ with $|\partial_x\psi| = 2\sqrt\theta$, so sifting gives $e^{\sqrt\theta}/(2\sqrt\theta)$, which matches $\frac{d}{d\theta}\int_0^{\sqrt\theta}e^x\,dx$. A rewrite system that only handles affine conditions needs the user to supply a bijection (e.g. $x = \sqrt{s}$) first.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L10: Systems and Compilers for Differentiable Simulation (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Bangaru, Michel, Mu, Bernstein, Li & Ragan-Kelley (2021), *Systematically Differentiating Parametric Discontinuities*, ACM TOG 40(4); Michel et al. (2024), *Distributions for Compositionally Differentiating Parametric Discontinuities*, OOPSLA.
