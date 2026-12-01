---
tags:
  - mathematics
  - measure_theory
---

# Definition
> [!abstract] Theorem 2.37a (Tonelli's Theorem)[^1]
> Let $(X, \mathcal{M}, \mu)$ and $(Y, \mathcal{N}, \nu)$ be [[Sigma-Finite Measure|$\sigma$-finite]] [[Measure Space|measure spaces]], and let $f : X \times Y \to [0, \infty]$ be $\mathcal{M} \otimes \mathcal{N}$-measurable (see [[Product Sigma-Algebra]]). Then $g(x) = \int f(x, \cdot)\, d\nu$ and $h(y) = \int f(\cdot, y)\, d\mu$ are nonnegative measurable functions on $X$ and $Y$, and
> $$
> \begin{align}
> \int_{X \times Y} f \, d(\mu \times \nu) = \int_X \left[\int_Y f(x, y)\, d\nu(y)\right] d\mu(x) = \int_Y \left[\int_X f(x, y)\, d\mu(x)\right] d\nu(y),
> \end{align}
> $$
> where all three may equal $+\infty$ and $\mu \times \nu$ is the product measure.

For a nonnegative integrand, the order of integration can always be swapped, and no integrability check is needed. [[Fubini's Theorem (Measure Theory)|Fubini's theorem]] (Folland 2.37b) is the companion result for $f \in L^1(\mu \times \nu)$ of arbitrary sign. In practice the two are used together: Tonelli evaluates $\int |f|\, d(\mu\times\nu)$ as an iterated integral to verify $f \in L^1$, and then Fubini swaps the order for $f$ itself.[^2]

In probability: a joint pdf $f_{X_1,X_2} \ge 0$ on $\mathbb{R}^2$ with Lebesgue measure satisfies the hypotheses. This is what lets $P[(X_1,X_2) \in A]$ be computed as an iterated integral in either order, and lets the [[Marginal Distribution]] be obtained by integrating out one variable. A joint pmf is the same statement for counting measure. For nonnegative functions that are Riemann integrable on bounded rectangles, the improper Riemann integrals agree with the Lebesgue ones (Riemann and Lebesgue integrals agree on bounded rectangles, and the improper limits follow by monotone convergence). So this also covers the elementary [[Fubini's Theorem]] on unbounded regions as used in Hogg.

# Properties
- **$\sigma$-finiteness is necessary**: the theorem fails for Lebesgue $\times$ counting measure on $[0,1]^2$.[^2]
- **Nonnegativity (or integrability) is necessary**: for a signed $f$ with $\int |f| = \infty$, both iterated integrals can exist and differ. That case needs Fubini's hypothesis $f \in L^1(\mu \times \nu)$ ([[Fubini's Theorem (Measure Theory)]]).[^2]
- With $\mu = \nu =$ counting measure on $\mathbb{N}$, it says that a double series of nonnegative terms can be summed in either order ([[Regrouping (Series)]], [[Rearrangement (Series)]]).
- Generalizes the elementary [[Fubini's Theorem]] for the [[Double Riemann Integral]] when the integrand is nonnegative.
- Built on [[Lebesgue Integral (Measure Theory)]] and the product measure (no note yet).

# Questions
> [!question]- What is the proof idea of Tonelli's theorem?
> For $f = \chi_E$ with $E \in \mathcal{M}\otimes\mathcal{N}$, the statement is $(\mu\times\nu)(E) = \int \nu(E_x)\,d\mu(x) = \int \mu(E^y)\,d\nu(y)$. This is the theorem that constructs the product measure, and it is proved with the monotone class lemma, using $\sigma$-finiteness. Linearity extends it to nonnegative simple functions. For general $f \ge 0$, take simple $0 \le f_n \uparrow f$. The [[Monotone Convergence Theorem]] (measure-theoretic version) gives $g_n \uparrow g$ and $h_n \uparrow h$, so $g$ and $h$ are measurable, and it passes all three integrals to the limit.

> [!question]- Why is $\sigma$-finiteness needed? Give a counterexample.
> Take $X = Y = [0,1]$ with $\mathcal{M} = \mathcal{N} = \mathcal{B}_{[0,1]}$, $\mu$ Lebesgue measure, $\nu$ counting measure (not $\sigma$-finite), and $f = \chi_D$ with $D = \{(x,x)\}$ the diagonal ($D \in \mathcal{B}\otimes\mathcal{B}$). Then
> $$
> \begin{align}
> \int\!\!\int \chi_D \, d\mu(x)\, d\nu(y) = \sum_{y} \mu(\{y\}) = 0, \qquad \int\!\!\int \chi_D\, d\nu(y)\, d\mu(x) = \int_0^1 \nu(\{x\})\, d\mu(x) = 1.
> \end{align}
> $$
> The proof breaks at the step for indicator functions: the product measure is no longer uniquely determined.

> [!question]- Why is nonnegativity needed? Give a counterexample.
> Take counting measure on $\mathbb{N} \times \mathbb{N}$ and $a_{mn} = 1$ if $m = n$, $a_{mn} = -1$ if $m = n + 1$, and $0$ otherwise. For each $m \ge 2$, row $m$ sums to $0$, and row $1$ sums to $1$, so $\sum_m \sum_n a_{mn} = 1$. Every column sums to $0$, so $\sum_n \sum_m a_{mn} = 0$. The two iterated sums differ. Here $\sum |a_{mn}| = \infty$, so Fubini does not apply either. The proof breaks because monotone convergence needs $f_n \uparrow f \ge 0$; splitting $f = f^+ - f^-$ produces $\infty - \infty$.

> [!question]- Connection: What does Tonelli's theorem say for counting measure on $\mathbb{N} \times \mathbb{N}$, and where does the analogy with series break?
> Dictionary: $X \times Y \leftrightarrow \mathbb{N}\times\mathbb{N}$, $\mu \times \nu \leftrightarrow$ counting measure, $\int f \leftrightarrow \sum_{(m,n)} a_{mn}$, and the iterated integrals $\leftrightarrow$ row-by-row and column-by-column sums. Tonelli becomes: for $a_{mn} \ge 0$, $\sum_m \sum_n a_{mn} = \sum_n \sum_m a_{mn} = \sum_{(m,n)} a_{mn}$ (possibly $\infty$). This is the double-series form of [[Regrouping (Series)]] and [[Rearrangement (Series)]] for nonnegative terms. Fubini corresponds to absolute convergence. The analogy breaks at measurability and $\sigma$-finiteness: counting measure on $\mathbb{N}$ is $\sigma$-finite, and every subset is measurable, so those hypotheses are invisible for series. On an uncountable set they are real (see the diagonal counterexample).

[^1]: [Real Analysis: Modern Techniques and Their Applications](zotero://open-pdf/library/items/D7QVECG5?page=80)
[^2]: [Real Analysis: Modern Techniques and Their Applications](zotero://open-pdf/library/items/D7QVECG5?page=81)
