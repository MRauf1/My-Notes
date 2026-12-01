---
tags:
  - statistics
  - mathematical_statistics
---

# Definition

> [!info] Definition 1 (Skew-Normal Distribution)[^1][^2]
> For a shape parameter $\alpha \in \mathbb{R}$, the standard skew-normal distribution $SN(\alpha)$ has pdf
> $$
> \begin{align}
> f(x; \alpha) = 2\,\phi(x)\,\Phi(\alpha x), \qquad -\infty < x < \infty,
> \end{align}
> $$
> where $\phi, \Phi$ are the standard [[Normal Distribution|normal]] pdf and cdf. With location $\xi$ and scale $\omega > 0$, $Y = \xi + \omega X$ has pdf $\frac{2}{\omega}\phi\!\left(\frac{y - \xi}{\omega}\right)\Phi\!\left(\alpha\frac{y - \xi}{\omega}\right)$.

$\Phi(\alpha x)$ tilts the symmetric $\phi$: it up-weights one side and down-weights the other. For every $x$, the two weights $\Phi(\alpha x)$ and $\Phi(-\alpha x)$ sum to $1$, which is why the total mass stays $1$.

# Properties
- **Special cases**: $\alpha = 0$ gives $N(0, 1)$. $\alpha \to \pm\infty$ gives the half-normal $\pm|Z|$. The pdf is right-skewed for $\alpha > 0$ and left-skewed for $\alpha < 0$, and $SN(-\alpha)$ is the mirror image of $SN(\alpha)$.[^1]
- **General construction**:[^2] if $f_0$ is a pdf symmetric about $0$ and $G$ is the cdf of a distribution symmetric about $0$, then $2 f_0(x) G(\alpha x)$ is a pdf for every $\alpha$.
- **Selection representation**: if $(U, V)$ is standard bivariate normal with correlation $\delta$, then $V | \{U > 0\} \sim SN(\alpha)$ with $\alpha = \delta/\sqrt{1 - \delta^2}$. The point conditionals are normal, and averaging them over the [[Truncated Normal Distribution|truncated normal]] $U | U > 0$ ([[Conditional Distribution|conditional distribution given a set]]) produces the skew.
- **Additive representation**: with $U, V$ i.i.d. $N(0, 1)$ and $\delta = \alpha/\sqrt{1 + \alpha^2}$, $X = \delta|U| + \sqrt{1 - \delta^2}\,V \sim SN(\alpha)$.
- **[[Moment Generating Function|mgf]], mean, variance**:[^2] $M(t) = 2e^{t^2/2}\Phi(\delta t)$, $E(X) = \delta\sqrt{2/\pi}$, $\text{Var}(X) = 1 - 2\delta^2/\pi$.
- **Even moments are normal**: $f(x; \alpha) + f(-x; \alpha) = 2\phi(x)$, so $|X|$ is half-normal for every $\alpha$ and $X^2 \sim \chi^2_1$ ([[Chi-Squared Distribution]]).
- Skewness is bounded: $|\gamma_1| < \sqrt{2}(4 - \pi)/(\pi - 2)^{3/2} \approx 0.995$, the half-normal's value ([[Probability Distribution Skewness]]). The family cannot model heavy skew.
- Sums of independent skew-normals are not skew-normal in general, unlike the normal case ([[Normal Distribution Linear Combination]]).

# Questions
> [!question]- Why is $X^2 \sim \chi^2_1$ for every $\alpha$, even though $X$ is not normal? What does this say about using $X^2$ to test normality?
> Folding the density onto $[0, \infty)$ gives $f(x) + f(-x) = 2\phi(x)[\Phi(\alpha x) + \Phi(-\alpha x)] = 2\phi(x)$, the half-normal density of $|Z|$. Any function of $|X|$, including $X^2$, therefore has the same distribution as for $Z \sim N(0, 1)$. The skew lives entirely in the sign of $X$, so any statistic of $|X|$ alone, such as $X^2$ or $\sum X_i^2$, has no power against skew-normal alternatives.

[^1]: [Introduction to Mathematical Statistics, Ex. 3.4.27](zotero://open-pdf/library/items/P3TUBR4A?page=212)
[^2]: Azzalini (1985). *A Class of Distributions Which Includes the Normal Ones*. Scandinavian Journal of Statistics 12(2), 171–178.
