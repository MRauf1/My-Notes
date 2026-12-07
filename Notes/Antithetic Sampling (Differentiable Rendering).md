---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Antithetic Sampling (Differentiable Rendering)[^1]
> To estimate $\int F$ for a derivative integrand $F = \partial_\theta f$, pair each sample $x \sim p$ with its mirror $x' = \beta(x)$, where $\beta$ is an **involution** ($\beta\circ\beta = \mathrm{id}$). Treat draw and mirror as two strategies combined by the balance heuristic of [[Multiple Importance Sampling]]; the mirror strategy has density $\tilde p(y) = p(\beta(y))\,|\det\nabla\beta(y)|$. Then
> $$
> \begin{align}
> \langle I\rangle_{\text{anti}} = \frac{F(x)}{p(x) + \tilde p(x)} + \frac{F(x')}{p(x') + \tilde p(x')} \ \overset{|\det\nabla\beta| = 1}{=} \ \frac{F(x) + F(x')}{p(x) + p(x')},
> \end{align}
> $$
> which is unbiased however correlated the pair is. It has lower variance than one sample if $|F(x) + F(x')| \le |F(x)|$ for all $x$, and zero variance for an $F$ that is **odd** under $\beta$.

**Why the forward sampler fails for derivatives.** The interior term $\int\partial_\theta f$ is usually sampled with the forward $p \propto f$, but $p^\star \propto |\partial_\theta f| \ne f$. The derivative integrand differs in three ways. *Support*: it lives where $f$ changes, not where $f$ is large. *Sign*: no positive density follows a sign, and even $p \propto |\partial_\theta f|$ leaves variance $(\int|\partial_\theta f|)^2 - (\int\partial_\theta f)^2$. *Size*: a lobe of width $\sigma$ has height $\sim 1/\sigma$ but a derivative at its center $\sim 1/\sigma^2$, so the forward sampler's variance grows like $1/\sigma^2$. A better single density cannot fix the sign; a pair or a split can.

# Properties
- **Where the symmetry comes from.** Common microfacet normal distributions are point-symmetric, $D(x_h, y_h, z_h) = D(-x_h, -y_h, z_h)$, so $\partial D/\partial\omega_h$ is odd, while a geometric $\theta$ enters through the slowly varying $\partial\omega_h/\partial\theta$. Mirror the sampled half vector, $\omega_h^{(2)} = (-x_h, -y_h, z_h)$, and reflect both. The mirrored direction has the same density, so the estimate is $\tfrac12(F_1/p_1 + F_2/p_2)$.[^1]
- **Limits.** It needs odd symmetry about a center the sampler knows. A roughness derivative is even about the center (signed in the radius), so the mirror pair cancels none of it; it needs radius pairing or positivization. It also handles only the interior term.[^1]
- The same pairing appears in [[Normal Derivative Estimation (Walk on Spheres)|tangent-ball flux estimation]] and in [[Ellipsoidal Connection (Time-Gated Rendering)|time-gated rendering]]; a classical form is [[Antithetic Variates]].

# Questions
> [!question]- Prove that $\frac{F(x) + F(\beta(x))}{p(x) + p(\beta(x))}$ with $x \sim p$ is unbiased when $\beta$ is an involution with unit Jacobian.
> Let $w(x) = \frac{p(x)}{p(x) + p(\beta(x))}$. Then $\mathbb{E}\Big[\frac{F(x)}{p(x)+p(\beta x)}\Big] = \int F(x)\,\frac{p(x)}{p(x) + p(\beta x)}\,dx = \int F\,w$, and substituting $x = \beta(y)$ (unit Jacobian, $\beta(\beta y) = y$) gives $\mathbb{E}\Big[\frac{F(\beta x)}{p(x) + p(\beta x)}\Big] = \int F(y)\,\frac{p(\beta y)}{p(\beta y) + p(y)}\,dy = \int F\,(1 - w)$. The sum is $\int F$. The involution property maps the pair $\{x, \beta x\}$ to itself; the unit Jacobian makes the mirror strategy's density equal to $p\circ\beta$.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L13: Variance — Reducing It, Estimating It, Differentiating It (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Zhang, Dong, Doggett & Zhao (2021), *Antithetic Sampling for Monte Carlo Differentiable Rendering*, ACM TOG 40(4).
