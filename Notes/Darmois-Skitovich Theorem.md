---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!info] Darmois-Skitovich Theorem[^1]
> Let $X_1, \dots, X_n$ be [[Mutually Independent Random Variables|mutually independent]] random variables and $a_1, \dots, a_n, b_1, \dots, b_n$ real constants. If the linear forms
> $$
> \begin{align}
> L_1 = \sum_{i=1}^n a_i X_i, \qquad L_2 = \sum_{i=1}^n b_i X_i
> \end{align}
> $$
> are [[Independent Random Variable|independent]], then every $X_i$ with $a_i b_i \neq 0$ is [[Normal Distribution|normal]] (possibly degenerate).

No moment assumptions are needed; the proof works with characteristic functions.

**Bernstein's theorem** ($n = 2$, $a = (1, 1)$, $b = (1, -1)$): if $X, Y$ are independent and $X + Y$, $X - Y$ are independent, then $X$ and $Y$ are normal (with equal variances).

# Properties
- Converse: if the $X_i$ are independent normals, $(L_1, L_2)$ is jointly normal ([[Multivariate Normal Distribution Affine Transformation]]), so $L_1, L_2$ are independent iff $\text{Cov}(L_1, L_2) = \sum_i a_i b_i \sigma_i^2 = 0$ ([[Multivariate Normal Distribution Independence]]). The theorem says the normal is the *only* distribution for which zero correlation of linear forms of independent sources yields independence.
- For non-normal sources, $\sum_i a_i b_i \sigma_i^2 = 0$ still makes $L_1, L_2$ uncorrelated, but they are dependent whenever some non-normal $X_i$ has $a_i b_i \neq 0$. This is why independent component analysis requires non-Gaussian sources: a Gaussian vector is identifiable only up to a rotation.
- Mechanism: the cumulant generating function of $(L_1, L_2)$ is $\sum_i K_{X_i}(a_i s + b_i t)$ ([[Cumulant Generating Function]]); independence requires it to split as $f(s) + g(t)$, which kills every mixed cumulant. For a normal $X_i$, $K_{X_i}$ is quadratic, so the only mixed term is the covariance; any higher cumulant of a non-normal $X_i$ produces a mixed cumulant that cannot be cancelled.
- Related characterization (Maxwell–Herschel): if $\mathbf{X} \in \mathbb{R}^n$, $n \geq 2$, has independent components and a rotation-invariant distribution, then $X_i \overset{\text{iid}}{\sim} N(0, \sigma^2)$. Hence among spherical (elliptical) distributions, the normal is the only one with uncorrelated $\Rightarrow$ independent; e.g. the uncorrelated components of a multivariate $t$ are dependent.

[^1]: [Darmois–Skitovich Theorem, Encyclopedia of Statistical Sciences (Wiley); standard reference: Kagan, Linnik & Rao (1973), Characterization Problems in Mathematical Statistics](https://onlinelibrary.wiley.com/doi/10.1002/0471667196.ess0461.pub2)
