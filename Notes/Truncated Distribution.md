---
tags:
  - statistics
  - mathematical_statistics
---

# Definition

> [!info] Definition 1 (Truncated Distribution)[^1][^2]
> Let $X$ have pdf $f$ (pmf $p$) and cdf $F$, and let $A$ be a set with $P(X \in A) > 0$. The distribution of $X$ truncated to $A$ is the [[Conditional Distribution|conditional distribution]] of $X$ given the event $\{X \in A\}$, with pdf
> $$
> \begin{align}
> g(y) = \frac{f(y)\,\mathbb{1}_A(y)}{P(X \in A)}
> \end{align}
> $$
> (pmf $p(y)\mathbb{1}_A(y)/P(X \in A)$ in the discrete case). For an interval $A = (a, b)$, $g(y) = f(y)/[F(b) - F(a)]$ on $(a, b)$. Common one-sided cases are $f(y)/F(b)$ on $(-\infty, b)$ and $f(y)/[1 - F(x_0)]$ on $(x_0, \infty)$.

It keeps the shape of $f$ on $A$, discards the rest, and renormalizes by the retained mass. It is the one-variable case of the [[Conditional Distribution|conditional distribution given a set]]: the event concerns the variable itself.

# Types
- [[Truncated Normal Distribution]]

# Properties
- **cdf** on $(a, b)$: $G(y) = [F(y) - F(a)]/[F(b) - F(a)]$.
- **Moments**: $E[u(Y)] = E[u(X)\,\mathbb{1}_A(X)]/P(X \in A)$, the [[Conditional Expectation|conditional expectation given a set]].
- **Survival reading**:[^1] for lifetimes, $f(x | X > x_0) = f(x)/[1 - F(x_0)]$ is the distribution of the remaining life given survival to $x_0$, and $P(X > x_0 + t | X > x_0) = [1 - F(x_0 + t)]/[1 - F(x_0)]$. Its value at the left endpoint, $f(x_0)/[1 - F(x_0)]$, is the hazard rate at $x_0$. Truncation at $x_0$ leaves the shape of the distribution unchanged for every $x_0$ (memorylessness) exactly when $X$ is an [[Exponential Distribution|exponential]] random variable ([[Survival Analysis]]).
- **Truncation is not censoring**: a truncated sample never sees values outside $A$, so its likelihood uses $g$. A censored sample records each such value as lying outside $A$ (e.g. "$> c$"), contributing a factor $P(X \notin A)$ to the likelihood. The two need different estimators.
- **Sampling**: [[Inverse Transform Sampling]] with $Y = F^{-1}\big(F(a) + U[F(b) - F(a)]\big)$, or [[Rejection Sampling]] from $f$ (keep the draw if it lands in $A$), which accepts with probability $P(X \in A)$ and so is slow when $A$ has small mass.
- Truncating an [[Exponential Family]] to a fixed set $A$ that does not depend on the parameter gives an exponential family with the same sufficient statistic; only the normalizing constant changes.
- The truncated mean determines the parent distribution in some cases:[^2] if the truncation to $(-\infty, b)$ has mean $-f(b)/F(b)$ for every $b$, then $f$ is the standard normal pdf ([[Truncated Normal Distribution]]).

[^1]: [Introduction to Mathematical Statistics, Ex. 2.3.12](zotero://open-pdf/library/items/P3TUBR4A?page=133)
[^2]: [Introduction to Mathematical Statistics, Ex. 3.4.21](zotero://open-pdf/library/items/P3TUBR4A?page=212)
