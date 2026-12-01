---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!info] Conditional PMF[^1]
> Let $X_1, X_2$ be discrete with joint pmf $p_{X_1, X_2}$ and [[Marginal Distribution|marginal pmfs]] $p_{X_1}, p_{X_2}$. For $x_1$ in the [[Random Variable Support|support]] of $X_1$ (so $p_{X_1}(x_1) > 0$), the conditional pmf of $X_2$ given $X_1 = x_1$ is
> $$
> \begin{align}
> p_{X_2 | X_1}(x_2 | x_1) = P(X_2 = x_2 | X_1 = x_1) = \frac{p_{X_1, X_2}(x_1, x_2)}{p_{X_1}(x_1)}, \quad x_2 \in \mathcal{S}_{X_2}
> \end{align}
> $$

> [!info] Conditional PDF[^1]
> Let $X_1, X_2$ be continuous with joint pdf $f_{X_1, X_2}$ and marginal pdfs $f_{X_1}, f_{X_2}$. For any fixed $x_1$ with $f_{X_1}(x_1) > 0$, the conditional pdf of $X_2$ given $X_1 = x_1$ is
> $$
> \begin{align}
> f_{X_2 | X_1}(x_2 | x_1) = \frac{f_{X_1, X_2}(x_1, x_2)}{f_{X_1}(x_1)}
> \end{align}
> $$

> [!info] Joint Conditional PDF ($n$ Variables)[^2]
> For $X_1, \dots, X_n$ with joint pdf $f$ and $f_1(x_1) > 0$, the joint conditional pdf of $X_2, \dots, X_n$ given $X_1 = x_1$ is
> $$
> \begin{align}
> f_{2, \dots, n | 1}(x_2, \dots, x_n | x_1) = \frac{f(x_1, x_2, \dots, x_n)}{f_1(x_1)}
> \end{align}
> $$
> More generally, the joint conditional pdf of any $n - k$ of the variables given values of the remaining $k$ is the joint pdf of all $n$ divided by the [[Marginal Distribution|marginal]] pdf of the $k$ given variables, provided the latter is positive. Pmfs and sums replace pdfs and integrals in the discrete case.

> [!info] Conditional Distribution Given a Set[^3]
> Let $A$ be a set with $P(X_1 \in A) > 0$. The conditional distribution of $X_2$ given the event $\{X_1 \in A\}$ is the [[Conditional Probability]] $P(X_2 \in B | X_1 \in A) = P(X_1 \in A, X_2 \in B)/P(X_1 \in A)$, with pmf or pdf
> $$
> \begin{align}
> p_{2|A}(x_2) = \frac{\sum_{x_1 \in A} p_{X_1, X_2}(x_1, x_2)}{P(X_1 \in A)}, \qquad f_{2|A}(x_2) = \frac{\int_A f_{X_1, X_2}(x_1, x_2)\,dx_1}{P(X_1 \in A)}
> \end{align}
> $$
> Equivalently, it is a mixture of the point conditionals over $A$:
> $$
> \begin{align}
> f_{2|A}(x_2) = \int_A f_{2|1}(x_2 | x_1)\, f_{1|A}(x_1)\,dx_1, \qquad f_{1|A}(x_1) = \frac{f_1(x_1)\,\mathbb{1}_A(x_1)}{P(X_1 \in A)}
> \end{align}
> $$
> where $f_{1|A}$ is the distribution of $X_1$ truncated to $A$.

The most general event is a set $C$ in the joint space with $P((X_1, X_2) \in C) > 0$. The conditional joint pdf is the joint pdf truncated to $C$, $f_{1,2|C}(x_1, x_2) = f(x_1, x_2)\,\mathbb{1}_C(x_1, x_2)/P((X_1, X_2) \in C)$, and the conditional distribution of $X_2$ given $C$ is its [[Marginal Distribution|marginal]]. The boxed formula is the case $C = A \times \mathbb{R}$. Conditioning a variable on an event about itself gives the [[Truncated Distribution]] (e.g. the [[Truncated Normal Distribution]]): $f(x | X > x_0) = f(x)/[1 - F(x_0)]$ for $x > x_0$.[^4] The same holds with vectors: given $(X_1, \dots, X_k) \in A \subseteq \mathbb{R}^k$, integrate the joint pdf of all $n$ over $A$ in the first $k$ coordinates and divide by $P((X_1, \dots, X_k) \in A)$.

The roles are symmetric: $p_{X_1 | X_2}(x_1 | x_2) = p_{X_1, X_2}(x_1, x_2) / p_{X_2}(x_2)$ and $f_{X_1 | X_2}(x_1 | x_2) = f_{X_1, X_2}(x_1, x_2) / f_{X_2}(x_2)$. Common abbreviations are $p_{2|1}(x_2 | x_1)$, $f_{1|2}(x_1 | x_2)$, with $p_1, p_2, f_1, f_2$ for the marginals.

The discrete definition is exactly [[Conditional Probability]] of the events $\{X_2 = x_2\}$ and $\{X_1 = x_1\}$. In the continuous case $P(X_1 = x_1) = 0$, so that formula cannot be applied; the conditional pdf is defined by analogy, as the joint density restricted to the slice $X_1 = x_1$ and renormalized by the slice's total mass $f_{X_1}(x_1)$.

# Properties
- For each fixed conditioning value, the conditional pmf or pdf is a genuine pmf or pdf in the other variable: it is nonnegative and
$$
\begin{align}
\sum_{x_2} p_{2|1}(x_2 | x_1) = \frac{1}{p_1(x_1)} \sum_{x_2} p_{1,2}(x_1, x_2) = \frac{p_1(x_1)}{p_1(x_1)} = 1, \qquad \int_{-\infty}^\infty f_{2|1}(x_2 | x_1)\,dx_2 = \frac{f_1(x_1)}{f_1(x_1)} = 1
\end{align}
$$
  so all univariate probability results apply to it.
- Conditional probabilities: $P(a < X_2 < b | X_1 = x_1) = \int_a^b f_{2|1}(x_2 | x_1)\,dx_2$, written $P(a < X_2 < b | x_1)$ when unambiguous; sums replace integrals in the discrete case.
- Its mean and variance are the [[Conditional Expectation]] and [[Conditional Variance]].
- Rearranged, it is the [[Conditional Probability Multiplication Rule]] for densities: $f_{1,2}(x_1, x_2) = f_1(x_1) f_{2|1}(x_2 | x_1)$; combined with the marginal this gives [[Bayes' Theorem]] for densities.
- $f_{2|1}(x_2 | x_1) = f_2(x_2)$ for all $x_1$ in the support if and only if $X_1, X_2$ are [[Independent Random Variable|independent]]. Set version: $f_{2|A} = f_2$ for every $A$ with $P(X_1 \in A) > 0$, under the same condition.
- The marginal is the conditional distribution given the sure event: with $P(X_1 \in A) = 1$, $f_{2|A} = f_2$, and the mixture formula is the continuous [[Law of Total Probability]] $f_2(x_2) = \int f_{2|1}(x_2 | x_1) f_1(x_1)\,dx_1$.
- The point version is a limit of set versions: if $f$ is continuous, $f_{2|1}(x_2 | x_1) = \lim_{h \to 0} f_{2|[x_1, x_1 + h]}(x_2)$, the ratio of the two averages $\frac1h \int_{x_1}^{x_1 + h}$ ([[Fundamental Theorem of Calculus]]). The two versions have different status: conditioning on a set of positive probability is elementary [[Conditional Probability]], while conditioning on a point of probability zero is not (next bullet).
- Conditioning on a probability-zero event is not intrinsically defined: the value of $f_{2|1}(\cdot | x_1)$ at a single $x_1$ depends on which version of the densities is used, and different ways of approaching the event $\{X_1 = x_1\}$ can give different answers (Borel-Kolmogorov paradox). Measure-theoretically, conditional distributions are defined only for almost every $x_1$. The measure-theoretic definition reverses the roles: the point version is *defined* as a function of $x_1$ whose $f_1$-weighted averages over every set $A$ reproduce the set versions (the mixture formula, required for all $A$), which pins it down only up to a set of probability zero.

# Questions
> [!question]- Conditioning on $\{X_1 \in A\}$ with $P(X_1 \in A) > 0$ needs only §1.4 conditional probability. Why does conditioning on $\{X_1 = x_1\}$ need more, and how does measure theory connect the two?
> $P(X_1 = x_1) = 0$, so $P(B | X_1 = x_1) = P(B \cap \{X_1 = x_1\})/P(X_1 = x_1)$ is $0/0$. Approximating the point by shrinking sets works for continuous densities, but the limit can depend on the shape of the sets (Borel-Kolmogorov paradox). Measure theory takes the set versions as primary: the point version is any function $h(x_1)$ with $\int_A h(x_1) f_1(x_1)\,dx_1 = P(X_1 \in A)\cdot(\text{set version})$ for every $A$, which exists (Radon-Nikodym) and is unique only up to probability-zero sets.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=125)
[^2]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=152)
[^3]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=39)
[^4]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=133)
