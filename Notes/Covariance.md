---
tags:
  - statistics
  - bayesian_statistics
  - mathematical_statistics
---

# Definition

> [!info] Definition 1 (Covariance)[^1][^2]
> Let $(X_1, X_2)$ have a joint distribution with means $\mu_1 = E[X_1]$, $\mu_2 = E[X_2]$. The covariance of two [[Random Variable]] $X_1, X_2$ is
> $$
> \begin{align}
> Cov[X_1, X_2] &= E[(X_1 - \mu_1)(X_2 - \mu_2)] \\
> &= \sum_{x_1} \sum_{x_2} (x_1 - \mu_1)(x_2 - \mu_2) f(x_1, x_2)\ \text{(Discrete)} \\
> &= \int\!\!\int (x_1 - \mu_1)(x_2 - \mu_2) f(x_1, x_2)\,dx_1\,dx_2\ \text{(Continuous)}
> \end{align}
> $$

**Intuition.** Covariance measures how two random variables move together about their means. The product $(X_1 - \mu_1)(X_2 - \mu_2)$ is positive when both are above their means or both below, and negative when one is above and the other below. Covariance is the probability-weighted average of this product:
- positive covariance: large values of $X_1$ tend to occur with large values of $X_2$;
- negative covariance: large values of one tend to occur with small values of the other;
- zero covariance: no linear tendency either way.

**Picture: signed rectangles.** Put the origin at the mean point $(\mu_1, \mu_2)$. Each outcome $(x_1, x_2)$ spans a rectangle with signed area $(x_1 - \mu_1)(x_2 - \mu_2)$: positive in the quadrants where both lie on the same side of their means, negative in the other two. Covariance is the probability-weighted average signed area. It is positive when the mass lies along a rising diagonal, negative along a falling one, and zero when the quadrants balance. Balance is possible without independence. [[Variance]] is the case $X_2 = X_1$, where every rectangle is a square.

It measures only linear co-movement: a perfect nonlinear dependence (e.g. $X_2 = X_1^2$ with $X_1$ symmetric about $0$) can have zero covariance. Its size depends on the units of both variables, so its magnitude alone says little about how strong the relationship is; the standardized version is the [[Correlation]] coefficient.

**Why only linear.** Write $X_2 = a + bX_1 + \varepsilon$ with $a + bX_1$ the best linear predictor of $X_2$ from $X_1$, so that $E[\varepsilon] = 0$ and $Cov[X_1, \varepsilon] = 0$. Bilinearity then gives
$$
\begin{align}
Cov[X_1, X_2] = b\,Var[X_1]
\end{align}
$$
Covariance sees $X_2$ only through the slope $b$ of its best-fitting line. Any nonlinear structure sits in the residual $\varepsilon$, which is uncorrelated with $X_1$ by construction, so it contributes nothing. Hence $Cov = 0$ means the best line is flat, not that there is no relationship. At the other extreme, $|\rho| = 1$ exactly when $\varepsilon = 0$ with probability one, i.e. $X_2$ is an exact linear function of $X_1$ ([[Correlation]], Theorem 1).

**Structure: an inner product.** On centered random variables with finite second moments, $\langle U, V \rangle = E[UV]$ is an [[Inner Product]] (identifying variables equal with probability one). Under it, covariance is the inner product, [[Variance]] the squared length, the standard deviation the length, $\rho$ the cosine of the angle, uncorrelated means orthogonal, and $|\rho| \le 1$ is the [[Cauchy-Schwarz Inequality]]. So $Cov[X_1, X_2] = \sigma_1\sigma_2\rho$ mixes alignment ($\rho$) with scale ($\sigma_1\sigma_2$). Covariance is the useful one for computation because it is bilinear and correlation is not. Covariance is what you do algebra with; correlation is what you report afterwards. Since the norm determines the inner product ([[Polarization Identity]]),
$$
\begin{align}
Cov[X_1, X_2] = \tfrac{1}{2}\big(Var[X_1 + X_2] - Var[X_1] - Var[X_2]\big)
\end{align}
$$
Covariance carries no information beyond the variances of sums: *variance is the squared norm, covariance is its polarization*.

**My interpretation: covariance is to variance as inner product is to norm.** The exact correspondence is $Cov \leftrightarrow \langle \cdot, \cdot \rangle$ and $Var \leftrightarrow \lVert \cdot \rVert^2$, so the standard deviation is the norm itself. On all random variables with finite second moments, $Cov$ is only a *semi*-inner product: it is symmetric, bilinear, and $Var[X] \ge 0$, but $Var[X] = 0$ for every constant $X$, so it can't tell $X$ from $X + c$. It becomes a genuine inner product after quotienting out constants (and equality with probability one), which is the same as restricting to centered variables. The constants are the null space of the form, so covariance sees only the fluctuation $X - \mu$, never the location $\mu$.

**Why it matters.** It has three roles, each a consequence of bilinearity:
- **Interaction term in the variance of a sum:** $Var\big[\sum_i a_i X_i\big] = \sum_{i,j} a_i a_j\,Cov[X_i, X_j]$. The variance of a sample mean falls like $\sigma^2/n$ only because the cross covariances vanish. Monte Carlo variance reduction deliberately engineers covariance: negative covariance in [[Antithetic Variates]], and the optimal coefficient $c^* = Cov[f, g]/Var[g]$ in [[Control Variates]].
- **Projection coefficient:** the best linear predictor of $X_2$ from $X_1$ has slope $Cov[X_1, X_2]/Var[X_1] = \langle X_2, X_1\rangle/\langle X_1, X_1\rangle$, i.e. how much of $X_2$ points along $X_1$ ([[Linear Conditional Expectation Theorem]], [[Simple Linear Regression]]).
- **Many variables:** the [[Covariance Matrix]] $\Sigma$ gives the variance in every direction, $Var[a^T X] = a^T \Sigma a$. Its eigendecomposition is [[Principal Component Analysis]], and it fully specifies the dependence in a [[Multivariate Normal Distribution]]. Its infinite-dimensional version, the covariance function or operator, specifies a Gaussian random field.

**My interpretation: beyond linear dependence.** Covariance is the joint version of spread: variance asks how one variable's deviations spread, covariance asks whether two variables' deviations line up. Its sign gives the direction of the linear trend and its size mixes trend strength with scale. Nonlinear dependence is reached by taking covariance *after transforming* the variables:
- **Transforms detect dependence.** $X$ and $Y$ are [[Independent Random Variable|independent]] if and only if $Cov[g(X), h(Y)] = 0$ for all bounded measurable $g, h$. (With indicators, $Cov[\mathbb{1}_A(X), \mathbb{1}_B(Y)] = P(X \in A, Y \in B) - P(X \in A)P(Y \in B)$.) A single well-chosen pair linearizes a known shape, e.g. $Cov[X, \log Y]$ for $Y \approx e^{X}$. A wrong choice can still give $0$ for dependent variables.
- **Maximal correlation** (Hirschfeld–Gebelein–Rényi): $\rho_{\max} = \sup_{g,h} Corr[g(X), h(Y)] \in [0, 1]$, over $g, h$ with finite positive variance. It is $0$ if and only if $X, Y$ are independent. For a jointly Gaussian pair, $\rho_{\max} = |\rho|$, so linear correlation already says everything.
- **Spearman's rank correlation** fixes one transformation: for continuous marginals, $\rho_S = Corr[F_X(X), F_Y(Y)]$, the correlation of the probability-integral transforms. It depends only on the [[Copula]], and it detects monotone (not just linear) relationships.
- **Measures that vanish exactly at independence:**
  - [[Mutual Information]] $I(X;Y) = KL(f_{X,Y} \,\|\, f_X f_Y)$;
  - distance correlation (for finite first moments);
  - HSIC, the squared Hilbert–Schmidt norm of the cross-covariance operator $C_{XY}$, defined by $\langle g, C_{XY} h \rangle = Cov[g(X), h(Y)]$ for $g, h$ in reproducing-kernel Hilbert spaces. HSIC takes covariances over a whole space of transformations at once, which is the precise form of "covariance of all transformations". It is zero if and only if $X$ and $Y$ are independent when the kernels are characteristic (e.g. Gaussian).

# Properties
- Computational formula, by linearity of [[Expectation]]:[^3]
$$
\begin{align}
Cov[X_1, X_2] = E[X_1 X_2 - \mu_2 X_1 - \mu_1 X_2 + \mu_1 \mu_2] = E[X_1 X_2] - E[X_1] E[X_2]
\end{align}
$$
  equivalently $E[X_1 X_2] = E[X_1] E[X_2] + Cov[X_1, X_2] = E[X_1] E[X_2] + \rho \sigma_1 \sigma_2$: the expectation of a product is the product of expectations plus the covariance.
- $Cov[X, X] = Var[X]$ and $Cov[X_1, X_2] = Cov[X_2, X_1]$.
- Bilinear: $Cov[aX_1 + b, cX_2 + d] = ac\,Cov[X_1, X_2]$ and $Cov[X_1 + X_3, X_2] = Cov[X_1, X_2] + Cov[X_3, X_2]$.
- $Var[X_1 + X_2] = Var[X_1] + Var[X_2] + 2\,Cov[X_1, X_2]$; more generally, see [[Linear Combination of Random Variables]].
- [[Independent Random Variable|Independent]] $\implies Cov[X_1, X_2] = 0$ ([[Expectation of Product of Independent Random Variables]]); the converse fails.
- $|Cov[X_1, X_2]| \leq \sigma_1 \sigma_2$ ([[Cauchy-Schwarz Inequality]]), so $-1 \leq \rho \leq 1$.
- Arranged for all pairs of components of a [[Random Vector]], covariances form the [[Covariance Matrix]].
- Polarization: $Cov[X_1, X_2] = \tfrac{1}{4}\big(Var[X_1 + X_2] - Var[X_1 - X_2]\big)$ ([[Polarization Identity]]).
- Computable from the joint mgf: $Cov[X_1, X_2] = \frac{\partial^2 M(0, 0)}{\partial t_1 \partial t_2} - E[X_1] E[X_2]$ ([[Moment Generating Function of Random Vector]]).

# Questions
> [!question]- Why is covariance, not correlation, the quantity used in computations, even though correlation is the interpretable one?
> Covariance is bilinear, so $Var\big[\sum a_i X_i\big] = \sum_{i,j} a_i a_j Cov[X_i, X_j]$ and $Cov[\sum a_i X_i, \sum b_j Y_j] = \sum a_i b_j Cov[X_i, Y_j]$ expand term by term. Correlation $\rho = Cov/(\sigma_1\sigma_2)$ divides by norms that are not additive, so $Corr[X_1 + X_3, X_2] \ne Corr[X_1, X_2] + Corr[X_3, X_2]$ in general.

> [!question]- Connection: Which linear-algebra identity says that covariance is determined by variances alone, and what is the dictionary?
> The [[Polarization Identity]] $\langle u, v\rangle = \tfrac12(\lVert u+v\rVert^2 - \lVert u\rVert^2 - \lVert v\rVert^2)$. Dictionary: vectors $\mapsto$ centered random variables, $\langle u, v\rangle \mapsto E[UV] = Cov$, $\lVert u\rVert^2 \mapsto Var$, $\cos\theta \mapsto \rho$. Hence $Cov[X, Y] = \tfrac12(Var[X+Y] - Var[X] - Var[Y])$, and $\Sigma$ is determined by the variances $a^T\Sigma a$ of all linear combinations. The analogy breaks in that $E[UV]$ is an inner product only on equivalence classes of variables equal almost surely, and only for finite second moments.

[^1]: [Bayesian Statistical Methods](zotero://open-pdf/library/items/ELV3M9SP?page=24)
[^2]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=141)
[^3]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=142)
