---
tags:
  - statistics
  - mathematical_statistics
---

# Definition

> [!info] Definition 1 (Truncated [[Normal Distribution]])[^1][^2]
> Let $X \sim N(\mu, \sigma^2)$ and $-\infty \leq a < b \leq \infty$. The normal distribution truncated to $(a, b)$ is the [[Conditional Distribution|conditional distribution]] of $X$ given the event $\{a < X < b\}$. With $\alpha = (a - \mu)/\sigma$, $\beta = (b - \mu)/\sigma$ and $Z = \Phi(\beta) - \Phi(\alpha) > 0$, its pdf is
> $$
> \begin{align}
> g(y) = \frac{\frac{1}{\sigma}\,\phi\!\left(\frac{y - \mu}{\sigma}\right)}{\Phi(\beta) - \Phi(\alpha)}, \qquad a < y < b,
> \end{align}
> $$
> zero elsewhere, where $\phi, \Phi$ are the standard normal pdf and cdf. In the standard case $\mu = 0$, $\sigma = 1$ this is $g(y) = \phi(y)/[\Phi(b) - \Phi(a)]$ on $(a, b)$.

It is the [[Truncated Distribution]] of a normal parent, i.e. the [[Conditional Distribution|conditional distribution given a set]] for a single variable: renormalize the density on the retained set. One-sided truncations ($a = -\infty$ or $b = \infty$) are the common case. $\mu$ and $\sigma^2$ are the parameters of the parent normal, not the mean and variance of $Y$.

# Properties
- **Standardization**: $Y = \mu + \sigma Y_0$, where $Y_0$ is the standard normal truncated to $(\alpha, \beta)$.
- **Mean**:[^1] $E(Y) = \mu + \sigma\,\dfrac{\phi(\alpha) - \phi(\beta)}{\Phi(\beta) - \Phi(\alpha)}$. For $b = \infty$ this is $\mu + \sigma\lambda(\alpha)$ with the inverse Mills ratio $\lambda(\alpha) = \phi(\alpha)/[1 - \Phi(\alpha)]$.
- **Variance**:[^3]
$$
\begin{align}
\text{Var}(Y) = \sigma^2 \left[1 + \frac{\alpha\phi(\alpha) - \beta\phi(\beta)}{\Phi(\beta) - \Phi(\alpha)} - \left(\frac{\phi(\alpha) - \phi(\beta)}{\Phi(\beta) - \Phi(\alpha)}\right)^2\right] < \sigma^2
\end{align}
$$
  (terms with $\alpha = -\infty$ or $\beta = \infty$ are $0$). Truncation always reduces the variance.
- **[[Moment Generating Function|mgf]]**: $M(t) = e^{\mu t + \sigma^2 t^2/2}\,\dfrac{\Phi(\beta - \sigma t) - \Phi(\alpha - \sigma t)}{\Phi(\beta) - \Phi(\alpha)}$ for all $t$, by completing the square as for the normal mgf.
- **Characterization**:[^2] if a continuous pdf $f$ with cdf $F$ has the property that its truncation to $(-\infty, b)$ has mean $-f(b)/F(b)$ for every real $b$, then $f$ is the standard normal pdf. The standard normal is the only distribution with the truncated-mean formula above.
- Letting $a \to -\infty$, $b \to \infty$ recovers $N(\mu, \sigma^2)$.
- **Sampling**: by [[Inverse Transform Sampling]], $Y = \mu + \sigma\,\Phi^{-1}\big(\Phi(\alpha) + U[\Phi(\beta) - \Phi(\alpha)]\big)$ with $U \sim U(0, 1)$. Unlike rejection from $N(\mu, \sigma^2)$, this costs nothing extra when $\Phi(\beta) - \Phi(\alpha)$ is tiny.
- Conditioning a normal on a set gives a truncated normal, not a normal, which is why [[Multivariate Normal Distribution Conditional Distribution]] has only a point version.

# Questions
> [!question]- Connection: Let $(X_1, X_2)$ be standard bivariate normal with correlation $\rho$, $|\rho| < 1$. What is the distribution of $X_2$ given the *set* $\{X_1 > 0\}$, and how is the truncated normal involved?
> By the mixture form of the [[Conditional Distribution|conditional distribution given a set]], $X_2 | \{X_1 > 0\}$ mixes the point conditionals $N(\rho x_1, 1 - \rho^2)$ over $x_1$ drawn from the standard normal truncated to $(0, \infty)$. Computing $f_{2|A}(x_2) = \int_0^\infty f(x_1, x_2)\,dx_1 / \tfrac12$ gives $2\phi(x_2)\,\Phi\!\big(\rho x_2/\sqrt{1 - \rho^2}\big)$: the [[Skew-Normal Distribution|skew-normal]] pdf $2\phi(x)\Phi(\lambda x)$ of Hogg Ex. 3.4.27 (Azzalini) with $\lambda = \rho/\sqrt{1 - \rho^2}$. Dictionary: truncating $X_1$ (selection on $X_1$) maps to skewing $X_2$, and $\rho$ maps to the skewness parameter. Where it breaks: only the half-line through the mean gives exactly this family. A general threshold $X_1 > c$ gives the extended skew-normal $\phi(x)\Phi(\lambda x + \tau)/\Phi(\tau')$, and a bounded interval gives a difference of two such terms.

[^1]: [Introduction to Mathematical Statistics, Ex. 3.4.20](zotero://open-pdf/library/items/P3TUBR4A?page=211)
[^2]: [Introduction to Mathematical Statistics, Ex. 3.4.21](zotero://open-pdf/library/items/P3TUBR4A?page=212)
[^3]: Johnson, Kotz & Balakrishnan (1994), *Continuous Univariate Distributions*, Vol. 1 (2nd ed.), Ch. 13. Wiley.
