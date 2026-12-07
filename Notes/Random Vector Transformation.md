---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!abstract] Theorem 1 (Discrete One-to-One Transformation)[^1]
> Let $(X_1, X_2)$ be a discrete [[Random Vector]] with joint pmf $p_{X_1, X_2}$ and [[Random Variable Support|support]] $\mathcal{S}$. Let $y_1 = u_1(x_1, x_2)$, $y_2 = u_2(x_1, x_2)$ define a one-to-one transformation of $\mathcal{S}$ onto $\mathcal{T}$, with single-valued inverse $x_1 = w_1(y_1, y_2)$, $x_2 = w_2(y_1, y_2)$. Then $(Y_1, Y_2) = (u_1(X_1, X_2), u_2(X_1, X_2))$ has joint pmf
> $$
> \begin{align}
> p_{Y_1, Y_2}(y_1, y_2) = \begin{cases} p_{X_1, X_2}[w_1(y_1, y_2), w_2(y_1, y_2)] & (y_1, y_2) \in \mathcal{T} \\ 0 & \text{elsewhere} \end{cases}
> \end{align}
> $$

> [!abstract] Theorem 2 (Continuous One-to-One Transformation)[^2]
> Let $(X_1, X_2)$ have a jointly continuous distribution with pdf $f_{X_1, X_2}$ and support $\mathcal{S}$, and let $(Y_1, Y_2) = T(X_1, X_2) = (u_1(X_1, X_2), u_2(X_1, X_2))$ with $T$ one-to-one, $\mathcal{T} = T(\mathcal{S})$, and inverse $x_1 = w_1(y_1, y_2)$, $x_2 = w_2(y_1, y_2)$. Assume the first-order partials of $w_1, w_2$ are continuous and the Jacobian
> $$
> \begin{align}
> J = \det \frac{\partial(x_1, x_2)}{\partial(y_1, y_2)} = \begin{vmatrix} \frac{\partial x_1}{\partial y_1} & \frac{\partial x_1}{\partial y_2} \\ \frac{\partial x_2}{\partial y_1} & \frac{\partial x_2}{\partial y_2} \end{vmatrix}
> \end{align}
> $$
> is not identically zero on $\mathcal{T}$. Then
> $$
> \begin{align}
> f_{Y_1, Y_2}(y_1, y_2) = \begin{cases} f_{X_1, X_2}[w_1(y_1, y_2), w_2(y_1, y_2)]\,|J| & (y_1, y_2) \in \mathcal{T} \\ 0 & \text{elsewhere} \end{cases}
> \end{align}
> $$

Proof of Theorem 2: for any region $B \subseteq \mathcal{T}$ with $A = T^{-1}(B)$, one-to-one-ness gives $P[(X_1, X_2) \in A] = P[(Y_1, Y_2) \in B]$, and the [[Change of Variables]] formula for double integrals gives
$$
\begin{align}
P[(X_1, X_2) \in A] = \iint_A f_{X_1, X_2}(x_1, x_2)\,dx_1\,dx_2 = \iint_B f_{X_1, X_2}[w_1(y_1, y_2), w_2(y_1, y_2)]\,|J|\,dy_1\,dy_2
\end{align}
$$
Since $B$ is arbitrary, the last integrand is the joint pdf of $(Y_1, Y_2)$. $J$ plays the role of $dx/dy$ in the univariate [[Cumulative Distribution Function Transformation Technique]] and, like it, is the Jacobian of the inverse map (Hogg et al. call it the Jacobian of the transformation).

**Why the discrete case needs no Jacobian.** A pmf is the probability of an event, $p_{\mathbf{Y}}(\mathbf{y}) = P(\mathbf{Y} = \mathbf{y})$. Because the map is a bijection $\mathcal{S} \to \mathcal{T}$, $\mathbf{Y} = \mathbf{y} \iff \mathbf{X} = w(\mathbf{y})$, so on the [[Sample Space]]
$$
\begin{align}
\{c \in \mathcal{C} : \mathbf{Y}(c) = \mathbf{y}\} = \{c \in \mathcal{C} : \mathbf{X}(c) = w(\mathbf{y})\}
\end{align}
$$
These are the same set of outcomes, so $P$ assigns them the same number: $P(\mathbf{Y} = \mathbf{y}) = p_{\mathbf{X}}(w(\mathbf{y}))$. The points are only relabeled; there is no volume to rescale.

**Why the continuous case does.** A continuous vector puts probability $0$ on every point, so a pdf is not a probability but probability per unit volume, $f_{\mathbf{X}}(\mathbf{x}) \approx P(\mathbf{X} \in \Delta V_{\mathbf{x}}) / \text{Vol}(\Delta V_{\mathbf{x}})$. A smooth map sends a small rectangle of area $dx_1\,dx_2$ to a small parallelogram of area $dy_1\,dy_2$, with $dx_1\,dx_2 = |J|\,dy_1\,dy_2$ ([[Determinant]] as the area scale factor of the [[Jacobian Matrix]]). The probability inside is conserved, $f_{\mathbf{X}}(\mathbf{x})\,dx_1\,dx_2 = f_{\mathbf{Y}}(\mathbf{y})\,dy_1\,dy_2$, hence $f_{\mathbf{Y}}(\mathbf{y}) = f_{\mathbf{X}}(w(\mathbf{y}))\,|J|$. The Jacobian compensates for the box stretching or shrinking while its mass stays fixed.

**Measure-theoretic unification.** Both pmf and pdf are [[Density with Respect to a Measure|densities]] (Radon-Nikodym derivatives) $dP/d\mu$, with different reference measures $\mu$:

| | Continuous | Discrete |
| --- | --- | --- |
| Reference measure $\mu$ | [[Lebesgue Measure]] $\lambda$ (area, volume) | Counting measure $\#$ |
| $P(A)$ | $\int_A f\,d\lambda$ | $\int_A p\,d\# = \sum_{\mathbf{x} \in A} p(\mathbf{x})$ |
| Meaning of density | probability per unit volume | probability per point |
| Under a bijection | volume scales by $\lvert J \rvert$ | a point maps to a point: $\#$ is invariant |
| Transformation rule | needs the factor $\lvert J \rvert$ | needs no factor |

Precisely, $|J|$ is itself a Radon-Nikodym derivative: the measure $B \mapsto \lambda(T^{-1}(B))$ on $\mathbf{y}$-space satisfies $\lambda(T^{-1}(B)) = \int_B |J|\,d\lambda$, so $|J| = \frac{d(\lambda \circ T^{-1})}{d\lambda}$. For counting measure, $\#(T^{-1}(B)) = \#(B)$ for $B \subseteq \mathcal{T}$, so the corresponding derivative is identically $1$.

> [!abstract] Theorem 3 ($n$-Dimensional One-to-One Transformation)[^3]
> Let $X_1, \dots, X_n$ be continuous with joint pdf $f(x_1, \dots, x_n)$, and let $y_i = u_i(x_1, \dots, x_n)$, $i = 1, \dots, n$, define a one-to-one transformation of $\mathcal{S}$ onto $\mathcal{T}$ with inverse $x_i = w_i(y_1, \dots, y_n)$. Assume the first partial derivatives of the inverse functions are continuous and the $n \times n$ Jacobian
> $$
> \begin{align}
> J = \det\left[\frac{\partial x_i}{\partial y_j}\right]_{i,j=1}^n = \begin{vmatrix} \frac{\partial x_1}{\partial y_1} & \cdots & \frac{\partial x_1}{\partial y_n} \\ \vdots & & \vdots \\ \frac{\partial x_n}{\partial y_1} & \cdots & \frac{\partial x_n}{\partial y_n} \end{vmatrix}
> \end{align}
> $$
> is not identically zero on $\mathcal{T}$. Then $Y_i = u_i(X_1, \dots, X_n)$ have joint pdf
> $$
> \begin{align}
> g(y_1, \dots, y_n) = f[w_1(y_1, \dots, y_n), \dots, w_n(y_1, \dots, y_n)]\,|J|, \quad (y_1, \dots, y_n) \in \mathcal{T}
> \end{align}
> $$
> and zero elsewhere.

This is a corollary of the $n$-fold [[Change of Variables]] theorem $\int \cdots \int_A f(\mathbf{x})\,d\mathbf{x} = \int \cdots \int_B f(w(\mathbf{y}))\,|J|\,d\mathbf{y}$ for $B = T(A)$, exactly as in two dimensions.

> [!abstract] Theorem 4 (Piecewise One-to-One Transformation)[^4]
> Suppose the transformation is not one-to-one, but $\mathcal{S}$ is a union of $k$ mutually disjoint sets $A_1, \dots, A_k$ such that the map is one-to-one from each $A_i$ onto $\mathcal{T}$, with inverse $x_j = w_{ji}(y_1, \dots, y_n)$ and Jacobian $J_i = \det[\partial w_{ji} / \partial y_l]$ (continuous partials, $J_i$ not identically zero). Then
> $$
> \begin{align}
> g(y_1, \dots, y_n) = \sum_{i=1}^k f[w_{1i}(y_1, \dots, y_n), \dots, w_{ni}(y_1, \dots, y_n)]\,|J_i|, \quad (y_1, \dots, y_n) \in \mathcal{T}
> \end{align}
> $$
> and zero elsewhere. The pdf of any single $Y_i$, say $Y_1$, is the [[Marginal Distribution|marginal]] $g_1(y_1) = \int \cdots \int g(y_1, \dots, y_n)\,dy_2 \cdots dy_n$.

Each point of $\mathcal{T}$ has exactly one preimage in each $A_i$, so $\{\mathbf{Y} \in B\}$ is the disjoint union of the events $\{\mathbf{X} \in A_i \cap T^{-1}(B)\}$; applying Theorem 3 to each and adding gives the sum. It is the density version of the discrete preimage sum in [[Random Variable Transformation]]. Hogg's hypothesis that every $A_i$ maps onto all of $\mathcal{T}$ can be relaxed: if $A_i$ maps one-to-one onto $\mathcal{T}_i \subseteq \mathcal{T}$, the sum runs only over the pieces with $\mathbf{y} \in \mathcal{T}_i$, and a boundary set of zero volume between pieces may be ignored.

**Fewer outputs than inputs: auxiliary variables.** Theorems 2 and 3 need a square Jacobian, so they don't apply directly to a single output $Y = g(X_1, X_2)$. Complete it to a two-dimensional transformation instead:
1. *Auxiliary variable.* Choose $Z = h(X_1, X_2)$ so that $(X_1, X_2) \mapsto (Y, Z)$ is one-to-one (or piecewise one-to-one) and easy to invert. Typical choices: $Z = X_1$ or $Z = X_2$ for sums and products, and $Z = X_1 + X_2$ for ratios like $Y = X_1/(X_1 + X_2)$.
2. *Inverse.* Solve $y = g(x_1, x_2)$, $z = h(x_1, x_2)$ for $x_1 = w_1(y, z)$, $x_2 = w_2(y, z)$.
3. *Jacobian.* $J = \det\dfrac{\partial(x_1, x_2)}{\partial(y, z)} = \dfrac{\partial x_1}{\partial y}\dfrac{\partial x_2}{\partial z} - \dfrac{\partial x_1}{\partial z}\dfrac{\partial x_2}{\partial y}$.
4. *Joint pdf.* $f_{Y,Z}(y, z) = f_{X_1,X_2}\big(w_1(y, z), w_2(y, z)\big)\,|J|$ (Theorem 2). If the map is only piecewise one-to-one, sum over the pieces (Theorem 4).
5. *Support.* Rewrite the constraints defining $\mathcal{S}$ as constraints on $(y, z)$ through $w_1, w_2$. The limits of the next step come from here, and the $z$-range usually depends on $y$.
6. *Marginalize.* $f_Y(y) = \int_{-\infty}^{\infty} f_{Y,Z}(y, z)\,dz$ ([[Marginal Distribution]]).

In $n$ dimensions with $m < n$ outputs, add $n - m$ auxiliary variables and integrate all of them out. The result has a density whenever the completed map satisfies Theorem 3 or 4. That fails, for example, if $g$ is constant on a set of positive probability, which gives $Y$ an atom.

**More outputs than inputs: singular distributions.** If $\mathbf{Y} = (g_1(X), g_2(X))$ comes from a single continuous $X$, then $\mathbf{Y}$ lies on the curve $\{(g_1(x), g_2(x))\}$. If the $g_i$ are $C^1$, that curve has zero area, so $P(\mathbf{Y} \in \text{curve}) = 1$ while every Lebesgue-density integral over it is $0$. Hence $\mathbf{Y}$ has **no joint pdf**: its law is not [[Absolutely Continuous Measure|absolutely continuous]] with respect to [[Lebesgue Measure]] on $\mathbb{R}^2$. In general, $n$ continuous inputs mapped smoothly into $m > n$ outputs land on an $n$-dimensional surface of $m$-dimensional volume $0$. The distribution is still fully described in other ways:
- *Preimage integrals:* $P(\mathbf{Y} \in A) = \displaystyle\int_{\{x : (g_1(x), g_2(x)) \in A\}} f_X(x)\,dx$.
- *Joint cdf* ([[Joint Cumulative Distribution Function]]), which always exists: $F_{\mathbf{Y}}(y_1, y_2) = P\big(g_1(X) \leq y_1,\ g_2(X) \leq y_2\big)$. Its mixed partial $\partial^2 F/\partial y_1 \partial y_2$ is $0$ off the curve and does not exist on it, so it doesn't produce a density.
- *Marginals:* each $Y_i = g_i(X)$ is a univariate transformation with its own pdf ([[Random Variable Transformation]]), $f_{Y_i}(y) = \sum_{x : g_i(x) = y} f_X(x)/|g_i'(x)|$ (a single term when $g_i$ is monotone).
- *Formal density:* if $Y_2 = h(Y_1)$, physicists write $f_{\mathbf{Y}}(y_1, y_2) = f_{Y_1}(y_1)\,\delta(y_2 - h(y_1))$ ([[Dirac Delta Function]]). This is notation for the measure $B \mapsto P\big((Y_1, h(Y_1)) \in B\big)$, not a Lebesgue density.

| Dimensions | Joint pdf of $\mathbf{Y}$ | Method |
| --- | --- | --- |
| $n \to n$ | yes, if (piecewise) one-to-one with $J \not\equiv 0$ | Theorems 2–4 directly |
| $n \to m$, $m < n$ | yes, under the same conditions for the completed map | add $n - m$ auxiliary variables, apply Theorem 3 or 4, integrate them out |
| $n \to m$, $m > n$ | no (singular law on an $n$-dimensional surface) | preimage integrals, joint cdf, or marginals |

# Example
> [!example]- Sum of two variables via an auxiliary variable
> Let $(X_1, X_2)$ have pdf $f_{X_1,X_2}$ supported on $x_1, x_2 > 0$ and $Y = X_1 + X_2$. Take $Z = X_2$, so $x_1 = y - z$, $x_2 = z$ and
> $$
> \begin{align}
> J = \det\begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix} = 1.
> \end{align}
> $$
> The support $x_1 > 0,\ x_2 > 0$ becomes $0 < z < y$, so
> $$
> \begin{align}
> f_Y(y) = \int_0^y f_{X_1,X_2}(y - z, z)\,dz, \quad y > 0,
> \end{align}
> $$
> which is the [[Convolution Formula]] when $X_1, X_2$ are independent.

> [!example]- More outputs than inputs: $(X, X^2)$
> Let $X$ be uniform on $(0, 1)$, $Y_1 = X$, $Y_2 = X^2$. Then $(Y_1, Y_2)$ lies on the parabola $y_2 = y_1^2$ and has no joint pdf. For $0 < y_1, y_2 < 1$,
> $$
> \begin{align}
> F_{Y_1,Y_2}(y_1, y_2) = P\big(X \leq y_1,\ X \leq \sqrt{y_2}\big) = \min\big(y_1, \sqrt{y_2}\big),
> \end{align}
> $$
> whose mixed partial is $0$ off the parabola and undefined on it.

# Techniques
- One-to-one change of variables: Theorems 1 and 2. For a single function $Y_1 = u_1(X_1, X_2)$, introduce an auxiliary $Y_2$ (often $Y_2 = X_2$) to make the map one-to-one, then take the [[Marginal Distribution]] of $Y_1$ by summing or integrating out $y_2$ (procedure above).
- [[Cumulative Distribution Function Method]]: works for arbitrary, non-injective, dimension-reducing transformations.
- [[Moment Generating Function Technique]]: best for linear combinations, especially of independent variables.
- [[Convolution Formula]]: the pdf of $X_1 + X_2$, obtained from Theorem 2 with $Y_1 = X_1 + X_2$, $Y_2 = X_2$.

# Properties
- Multivariate generalization of the univariate [[Random Variable Transformation]]; the $n$-dimensional version replaces $J$ by the $n \times n$ Jacobian determinant of the inverse map.
- If $T$ is only piecewise one-to-one, sum over the pieces (Theorem 4), as in the univariate case.
- [[Normalizing Flow|Normalizing flows]] use the $n$-dimensional formula with a deep invertible network as the transformation, giving an exact likelihood for a learned density.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=116)
[^2]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=118)
[^3]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=160)
[^4]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=164)
