---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!abstract] Taking Out What Is Known[^1]
> Let $(X, Y)$ be a [[Random Vector]] and $g$ a function with $E|Y| < \infty$ and $E|g(X)\,Y| < \infty$. Then a function of the conditioning variable acts as a constant inside the [[Conditional Expectation]]:
> $$
> \begin{align}
> E[g(X)\,Y \mid X] = g(X)\,E[Y \mid X]
> \end{align}
> $$
> More generally, $E[g(X)\,h(X, Y) \mid X] = g(X)\,E[h(X, Y) \mid X]$, and the case $Y \equiv 1$ gives $E[g(X) \mid X] = g(X)$.

Proof (continuous case): given $X = x$, the factor $g(x)$ is a constant, so $E[g(X)h(X,Y) \mid x] = \int g(x)\,h(x, y)\,f_{2|1}(y \mid x)\,dy = g(x)\int h(x,y)\,f_{2|1}(y \mid x)\,dy = g(x)\,E[h(X,Y) \mid x]$.

**General form.**[^2] On a probability space with sub-$\sigma$-algebra $\mathcal{G}$, if $Z$ is $\mathcal{G}$-measurable and $E|W| < \infty$, $E|ZW| < \infty$, then $E[ZW \mid \mathcal{G}] = Z\,E[W \mid \mathcal{G}]$ almost surely. The statement above is the case $\mathcal{G} = \sigma(X)$, whose measurable functions are exactly the functions $g(X)$.

**Combined with the tower property.** Taking expectations and applying the [[Law of Total Expectation]] gives
$$
\begin{align}
E[g(X)\,Y] = E\big[E[g(X)\,Y \mid X]\big] = E\big[g(X)\,E(Y \mid X)\big]
\end{align}
$$
In particular $E[X\,E(Y \mid X)] = E(XY)$, the key step in the proof of the [[Linear Conditional Expectation Theorem]].

# Properties
- **Orthogonality of the residual**: subtracting the two sides of the combined identity gives $E\big[g(X)\,(Y - E(Y \mid X))\big] = 0$ for every $g$ with $g(X)Y$ integrable. The error $Y - E(Y \mid X)$ is orthogonal to every function of $X$, which is the projection characterization of [[Conditional Expectation]]. With $g(x) = 1$ and $g(x) = x$ these are the two normal equations of the [[Linear Conditional Expectation Theorem]].
- Integrability is needed: $E[g(X)Y \mid X]$ is defined only when $g(X)Y$ is integrable, and the expectation identity $E[g(X)Y] = E[g(X)E(Y \mid X)]$ can fail without it (both sides may be undefined).
- If $X, Y$ are [[Independent Random Variable|independent]], $E(Y \mid X) = E(Y)$, so $E[g(X)Y] = E[g(X)]\,E(Y)$ ([[Expectation of Product of Independent Random Variables]]).
- Applies with $g(X) = (X - \mu_1)$ to give $\text{Cov}(X, Y) = \text{Cov}(X, E(Y \mid X))$: [[Covariance]] with $X$ sees $Y$ only through its conditional mean.

# Questions
> [!question]- Why is $E[X\,E(Y \mid X)] = E(XY)$, and which two properties does it combine?
> Taking out what is known gives $X\,E(Y \mid X) = E(XY \mid X)$; the [[Law of Total Expectation]] gives $E[E(XY \mid X)] = E(XY)$. Integrability of $XY$ is needed for $E(XY \mid X)$ to exist.

> [!question]- Show that $Y - E(Y \mid X)$ is uncorrelated with every (suitably integrable) function $g(X)$.
> $E[g(X)(Y - E(Y\mid X))] = E[g(X)Y] - E[g(X)E(Y\mid X)] = 0$ by taking out what is known and the tower property; since $E[Y - E(Y \mid X)] = 0$, this zero mixed moment is a zero covariance.

> [!question]- Connection: Which least-squares fact is the orthogonality $E[g(X)(Y - E(Y\mid X))] = 0$ the analogue of?
> The normal equations $A^T(b - A\hat{x}) = 0$: the residual of an orthogonal projection is orthogonal to the subspace. Dictionary: $b \mapsto Y$, column space of $A \mapsto$ the $L^2$ functions of $X$, $A\hat{x} \mapsto E(Y \mid X)$, Euclidean inner product $\mapsto E[UV]$. The analogy breaks in that the subspace is infinite-dimensional and the identity holds for integrable (not only square-integrable) $Y$, where there is no inner product.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=132)
[^2]: Durrett, *Probability: Theory and Examples*, §4.1 (properties of conditional expectation)
