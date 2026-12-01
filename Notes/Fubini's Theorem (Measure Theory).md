---
tags:
  - mathematics
  - measure_theory
---

# Definition
> [!abstract] Theorem 2.37b (Fubini's Theorem)[^1]
> Let $(X, \mathcal{M}, \mu)$ and $(Y, \mathcal{N}, \nu)$ be [[Sigma-Finite Measure|$\sigma$-finite]] [[Measure Space|measure spaces]], and let $f \in L^1(\mu \times \nu)$, i.e. $f$ is $\mathcal{M} \otimes \mathcal{N}$-measurable (see [[Product Sigma-Algebra]]) and $\int_{X \times Y} |f| \, d(\mu \times \nu) < \infty$. Then $f(x, \cdot) \in L^1(\nu)$ for $\mu$-a.e. $x$, $f(\cdot, y) \in L^1(\mu)$ for $\nu$-a.e. $y$, the a.e.-defined functions $g(x) = \int f(x, \cdot)\, d\nu$ and $h(y) = \int f(\cdot, y)\, d\mu$ are in $L^1(\mu)$ and $L^1(\nu)$, and
> $$
> \begin{align}
> \int_{X \times Y} f \, d(\mu \times \nu) = \int_X \left[\int_Y f(x, y)\, d\nu(y)\right] d\mu(x) = \int_Y \left[\int_X f(x, y)\, d\mu(x)\right] d\nu(y).
> \end{align}
> $$

> [!abstract] Corollary (Fubini–Tonelli)
> Under the same $\sigma$-finiteness hypotheses, let $f$ be $\mathcal{M} \otimes \mathcal{N}$-measurable. If either iterated integral of $|f|$ is finite,
> $$
> \begin{align}
> \int_X \int_Y |f(x, y)|\, d\nu(y)\, d\mu(x) < \infty \quad \text{or} \quad \int_Y \int_X |f(x, y)|\, d\mu(x)\, d\nu(y) < \infty,
> \end{align}
> $$
> then $f \in L^1(\mu \times \nu)$ by [[Tonelli's Theorem]] applied to $|f|$, and Fubini's theorem applies to $f$.

> [!abstract] Corollary (Improper Riemann Integrals)
> Let $f$ be measurable on a (possibly unbounded) region $D \subseteq \mathbb{R}^2$, with [[Improper Riemann Integral|improper]] double integral taken in the Lebesgue sense. If $f$ is absolutely integrable,
> $$
> \begin{align}
> \iint_D |f(x, y)| \, dA < \infty,
> \end{align}
> $$
> then both iterated integrals exist and equal $\iint_D f \, dA$. For $f \ge 0$ no integrability check is needed: [[Tonelli's Theorem]] gives equality of all three, possibly as $+\infty$.

For Lebesgue measure on $\mathbb{R}^2$, which is the completion of the product of the 1D Lebesgue measures, the same conclusions hold for Lebesgue-measurable $f$, except that the slices $f(x, \cdot)$ are only measurable for a.e. $x$ (Folland Theorem 2.39).

Absolute integrability is sufficient, not necessary. When it fails (conditionally convergent or divergent improper integrals) the iterated integrals may still agree, but they can also differ or fail to exist, so the swap must be justified another way.

# Properties
- Proof: write $f = (\operatorname{Re} f)^+ - (\operatorname{Re} f)^- + i[(\operatorname{Im} f)^+ - (\operatorname{Im} f)^-]$ and apply [[Tonelli's Theorem]] to each nonnegative part; integrability makes every piece finite, so the differences are defined.
- Generalizes the elementary [[Fubini's Theorem]] for the [[Double Riemann Integral]] to arbitrary $\sigma$-finite product spaces, signed integrands, and unbounded regions.
- **Integrability is necessary**: for $f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$ on $(0, 1)^2$, both iterated integrals exist but equal $\frac{\pi}{4}$ and $-\frac{\pi}{4}$.
- With $\mu = \nu =$ counting measure on $\mathbb{N}$: an absolutely convergent double series can be summed in either order ([[Rearrangement (Series)]]).
- Typical use alongside the [[Dominated Convergence Theorem]]: both are the tools for interchanging limiting operations under an $L^1$ hypothesis.

# Questions
> [!question]- Why is $f \in L^1(\mu \times \nu)$ needed? Give a counterexample.
> Take $f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$ on $(0, 1)^2$ with Lebesgue measure. Since $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = \frac{x^2 - y^2}{(x^2 + y^2)^2}$,
> $$
> \begin{align}
> \int_0^1 \int_0^1 f \, dy\, dx = \int_0^1 \frac{dx}{1 + x^2} = \frac{\pi}{4}, \qquad \int_0^1 \int_0^1 f \, dx\, dy = -\int_0^1 \frac{dy}{1 + y^2} = -\frac{\pi}{4},
> \end{align}
> $$
> the second by the antisymmetry $f(x, y) = -f(y, x)$. Here $\iint |f| = \infty$: in polar coordinates $|f| = \frac{|\cos 2\theta|}{r^2}$, and $\int_0 \frac{1}{r^2}\, r\, dr$ diverges at the origin. The positive and negative parts each have infinite integral, so the proof's subtraction $\infty - \infty$ is undefined.

> [!question]- How do you check the hypothesis of Fubini in practice, and why does this not loop back on itself?
> Apply [[Tonelli's Theorem]] to $|f| \ge 0$: it needs only measurability, and it lets you compute $\int |f| \, d(\mu \times \nu)$ as an iterated integral in whichever order is easier. If that is finite, $f \in L^1$ and Fubini swaps the order for $f$. There is no circularity because Tonelli has no integrability hypothesis.

> [!question]- Application: When can you swap $\mathbb{E}$ and $\int_0^T dt$ in a diffusion-model loss $\mathbb{E}_{x_0, \varepsilon} \int_0^T \ell(t, x_0, \varepsilon)\, dt$?
> View it as an integral over the product of the data/noise probability space and $([0, T], dt)$, both $\sigma$-finite. If $\ell \ge 0$ (e.g. a weighted squared denoising error) the swap is always valid by Tonelli, even if the value is $\infty$. For a signed integrand, such as the gradient of the loss, you need $\mathbb{E} \int_0^T |\ell| \, dt < \infty$ (Fubini); this is what licenses sampling $t \sim \mathrm{Unif}[0, T]$ jointly with $(x_0, \varepsilon)$ to get an unbiased Monte Carlo estimate.

[^1]: [Real Analysis: Modern Techniques and Their Applications](zotero://open-pdf/library/items/D7QVECG5?page=80)
