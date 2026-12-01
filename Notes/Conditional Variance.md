---
tags:
  - statistics
  - bayesian_statistics
  - mathematical_statistics
---

# Definition

> [!info] Definition 1 ([[Conditional Probability|Conditional]] [[Variance]])[^1]
> For [[Random Variable]] $X, Y$, the conditional variance of $X$ given $Y = y$ is
> $$
> \begin{align}
> Var[X | Y = y] = E[(X - \mu_{X | y})^2 | Y = y]
> \end{align}
> $$
> where $\mu_{X | y} = E[X | Y = y]$ is the [[Conditional Expectation|conditional mean]].

It is the variance of the [[Conditional Distribution]] of $X$ given $Y = y$. In Hogg et al.'s notation, $\text{Var}(X_2 | x_1) = E\{[X_2 - E(X_2 | x_1)]^2 | x_1\}$.

> [!info] Definition 2 (Conditional Variance Given a Set)[^2]
> For a set $A$ with $P(Y \in A) > 0$, the conditional variance of $X$ given the event $\{Y \in A\}$ is the variance of the [[Conditional Distribution|conditional distribution given the set]]:
> $$
> \begin{align}
> \text{Var}(X | Y \in A) = E\big[(X - E(X | Y \in A))^2 \,\big|\, Y \in A\big] = E(X^2 | Y \in A) - [E(X | Y \in A)]^2
> \end{align}
> $$

Unlike the [[Conditional Expectation|conditional mean]], it is **not** the $f_Y$-weighted average of the point conditional variances over $A$. Applying the [[Law of Total Variance]] to the distribution conditioned on $\{Y \in A\}$,
$$
\begin{align}
\text{Var}(X | Y \in A) = E\big[\text{Var}(X | Y) \,\big|\, Y \in A\big] + \text{Var}\big[E(X | Y) \,\big|\, Y \in A\big]
\end{align}
$$
so the average of the point variances falls short by the spread of the point conditional means across $A$.

# Properties
- Computational formula: $\text{Var}(X_2 | x_1) = E(X_2^2 | x_1) - [E(X_2 | x_1)]^2$, the [[Variance Basic Properties|usual shortcut]] applied to the conditional distribution.
- Like the conditional mean, $\text{Var}(X_2 | x_1)$ is a function of $x_1$, so $\text{Var}(X_2 | X_1)$ is a random variable.
- [[Law of Total Variance]]: $\text{Var}(X_2) = E[\text{Var}(X_2 | X_1)] + \text{Var}[E(X_2 | X_1)]$.

# Questions
> [!question]- $E(X | Y \in A)$ is the $f_Y$-weighted average of $E(X | y)$ over $A$. Why is $\text{Var}(X | Y \in A)$ not the same average of $\text{Var}(X | y)$? Give a counterexample.
> The mean is linear in the distribution, and the set conditional is a mixture of the point conditionals, so means average. Variance is not linear in the distribution, because it subtracts the square of the mean. A mixture's variance is the average within-component variance plus the variance of the component means. Counterexample: $X = Y$. Then $\text{Var}(X | y) = 0$ for every $y$, but $\text{Var}(X | Y \in A) = \text{Var}(Y | Y \in A) > 0$ whenever $Y$ is non-degenerate on $A$.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=127)
[^2]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=39)
