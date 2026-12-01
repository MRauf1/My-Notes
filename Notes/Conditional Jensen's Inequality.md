---
tags:
  - statistics
  - mathematical_statistics
---

# Definition

> [!abstract] Theorem 1 (Conditional [[Jensen's Inequality]], density form)
> Let $(X_1, X_2)$ have [[Conditional Distribution|conditional pdf]] (pmf) $f_{2|1}(x_2 | x_1)$, let $\phi$ be a [[Convex Function]] on an open interval $I$ containing the support of $X_2$, and let $E|X_2| < \infty$ and $E|\phi(X_2)| < \infty$. Then for every $x_1$ with $f_1(x_1) > 0$ at which both [[Conditional Expectation|conditional expectations]] exist,
> $$
> \begin{align}
> \phi\big(E(X_2 | x_1)\big) \leq E[\phi(X_2) | x_1]
> \end{align}
> $$
> so, as random variables, $\phi\big(E(X_2 | X_1)\big) \leq E[\phi(X_2) | X_1]$ with probability one.

> [!abstract] Theorem 2 (Conditional Jensen's Inequality, $\sigma$-field form)[^1]
> Let $X$ be an integrable random variable on $(\Omega, \mathcal{F}, P)$, $\mathcal{G} \subseteq \mathcal{F}$ a sub-[[Sigma-Field]], and $\phi$ convex with $E|\phi(X)| < \infty$. Then
> $$
> \begin{align}
> \phi\big(E[X | \mathcal{G}]\big) \leq E[\phi(X) | \mathcal{G}] \quad \text{a.s.}
> \end{align}
> $$
> Theorem 1 is the case $\mathcal{G} = \sigma(X_1)$.

Proof of Theorem 1: for fixed $x_1$, $f_{2|1}(\cdot | x_1)$ is a genuine pdf, so this is the unconditional [[Jensen's Inequality]] applied to the conditional distribution. For Theorem 2 the tangent point $E[X | \mathcal{G}]$ is random, so write $\phi = \sup_n (a_n x + b_n)$ over countably many affine minorants. Each satisfies $a_n E[X | \mathcal{G}] + b_n = E[a_n X + b_n | \mathcal{G}] \leq E[\phi(X) | \mathcal{G}]$ outside a null set $N_n$. Off the null set $\bigcup_n N_n$, take the supremum over $n$.

# Properties
- **Interpolates unconditional Jensen**: taking expectations and using the [[Law of Total Expectation]] twice,
$$
\begin{align}
\phi(E X) \leq E\big[\phi(E[X | \mathcal{G}])\big] \leq E[\phi(X)]
\end{align}
$$
  Replacing $X$ by $E[X | \mathcal{G}]$ moves $E\phi$ toward its minimum $\phi(EX)$: conditioning reduces every convex risk.
- **$\phi(x) = x^2$**: $[E(X_2 | X_1)]^2 \leq E(X_2^2 | X_1)$, which is $\text{Var}(X_2 | X_1) \geq 0$ ([[Conditional Variance]]). Taking expectations gives $\text{Var}[E(X_2 | X_1)] \leq \text{Var}(X_2)$, the inequality in the [[Law of Total Variance]] (Hogg Thm 2.3.1(b)). This case needs no convexity argument, only nonnegativity of a variance.
- **$\phi(x) = |x|^p$, $p \geq 1$**: $|E[X | \mathcal{G}]|^p \leq E[|X|^p | \mathcal{G}]$, so $E|E[X | \mathcal{G}]|^p \leq E|X|^p$: conditional expectation is a contraction on $L^p$.
- **Convex loss**: for a loss $L(\theta, \cdot)$ convex in its second argument, $E\,L(\theta, E[\delta | T]) \leq E\,L(\theta, \delta)$. With $T$ sufficient, $E[\delta | T]$ is a statistic, and this is the convex-loss form of the [[Rao-Blackwell Theorem]].
- If $\phi$ is strictly convex (density form), equality holds at $x_1$ iff the conditional distribution of $X_2$ given $X_1 = x_1$ is degenerate.

# Questions
> [!question]- In the $\sigma$-field form, why can't the proof just take the tangent line at $E[X | \mathcal{G}]$, as the unconditional proof takes it at $EX$?
> The tangent point $E[X | \mathcal{G}](\omega)$ is random, so the slope $b(\omega)$ would be random too, and $E[b(\cdot)\,X | \mathcal{G}]$ needs extra integrability before $b$ can be pulled out. Instead use countably many fixed lines: $\phi = \sup_n (a_n x + b_n)$ (a convex function on an open interval is the supremum of its supporting lines at rational points). Each fixed line commutes with $E[\cdot | \mathcal{G}]$ by linearity and is $\leq E[\phi(X) | \mathcal{G}]$ outside a null set. Countability keeps the union of the exceptional sets null.

> [!question]- Using conditional Jensen and the tower property, why is $\text{Var}[E(X_2 | X_1)] \leq \text{Var}(X_2)$ a special case, and what is the gap?
> With $\phi(x) = x^2$: $E\{[E(X_2 | X_1)]^2\} \leq E[E(X_2^2 | X_1)] = E(X_2^2)$. Both variables have mean $\mu_2$ ([[Law of Total Expectation]]), so subtracting $\mu_2^2$ gives the inequality. The gap is $E(X_2^2) - E\{[E(X_2 | X_1)]^2\} = E[\text{Var}(X_2 | X_1)]$, the [[Law of Total Variance]].

[^1]: [Durrett, Probability: Theory and Examples, 5th ed., §4.1](https://services.math.duke.edu/~rtd/PTE/PTE5_011119.pdf)
