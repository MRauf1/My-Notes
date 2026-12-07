---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!info] Cauchy Distribution[^1]
> A [[Continuous Random Variable]] $X$ has the standard Cauchy distribution if its pdf is
> $$
> \begin{align}
> f(x) = \frac{1}{\pi(1 + x^2)}, \quad -\infty < x < \infty
> \end{align}
> $$
> More generally, with location $x_0$ and scale $\gamma > 0$, $f(x) = \dfrac{1}{\pi\gamma\left[1 + \left(\frac{x - x_0}{\gamma}\right)^2\right]}$.

# Properties
- [[Cumulative Distribution Function|cdf]] $F(x) = \frac{1}{2} + \frac{1}{\pi}\arctan x$, so $F^{-1}(u) = \tan(\pi(u - \tfrac{1}{2}))$: if $U$ is uniform on $(0, 1)$ then $\tan(\pi(U - \tfrac12))$ is standard Cauchy ([[Inverse Transform Sampling]]).
- Heavy tails: $\int |x| f(x)\,dx = \infty$, so the [[Expectation|mean]] does not exist, nor does any moment of order $\geq 1$ ([[Moment (Statistics)]]); hence it has no [[Moment Generating Function|mgf]].
- Its [[Median]] and [[Mode]] are $x_0$, and its [[Interquartile Range]] is $2\gamma$; quantile-based summaries replace the missing mean and variance.
- [[Characteristic Function (Probability)|Characteristic function]] $\varphi(t) = e^{i x_0 t - \gamma|t|}$.
- Stable: if $X_1, \dots, X_n$ are [[Independent and Identically Distributed|iid]] standard Cauchy, the sample mean $\bar{X}$ is again standard Cauchy, so averaging does not concentrate it; the law of large numbers fails because the mean does not exist.
- The ratio $Z_1/Z_2$ of two independent standard [[Normal Distribution|normals]] is standard Cauchy; it is the [[t-Distribution]] with $1$ degree of freedom.
- If $X$ is standard Cauchy, so is $1/X$.
- Ratio of a rotationally invariant pair: if $(X_1, X_2)$ has a rotationally invariant distribution on $\mathbb{R}^2$ with $P(X_1 = X_2 = 0) = 0$ (e.g. uniform on the unit disk, or iid normals), then $X_1/X_2$ is standard Cauchy. In [[Polar Coordinate System|polar coordinates]], $X_1/X_2 = \cot\Theta$ depends only on the angle, which is uniform ([[Random Vector Transformation]]).
- Geometric origin: if a ray is emitted from $(0, 1)$ at a uniformly random angle $\Theta \in (-\pi/2, \pi/2)$ towards the $x$-axis, its intersection point $\tan \Theta$ is standard Cauchy.
- Used in simulation to stress test algorithms meant to handle mostly Gaussian inputs while being robust to occasional extremely large values.[^2]


# Questions
> [!question]- Connection: Why is $X_1/X_2$ standard Cauchy for every rotationally invariant $(X_1, X_2)$ without an atom at $0$, and why does $1/X$ stay Cauchy? Which structure explains both?
> Symmetry/invariance lens. Dictionary:
> - a rotationally invariant law on $\mathbb{R}^2 \setminus \{0\}$ $\leftrightarrow$ a uniform angle $\Theta$ on the circle (the radius plays no role);
> - the ratio $x_1/x_2$ $\leftrightarrow$ the affine chart $[x_1 : x_2] \mapsto x_1/x_2$ of the projective line, i.e. the map $\theta \mapsto \cot\theta$;
> - the standard Cauchy law $\leftrightarrow$ the pushforward of the uniform angle under that chart;
> - $X \mapsto 1/X$ $\leftrightarrow$ the swap $(x_1, x_2) \mapsto (x_2, x_1)$, a reflection, which preserves rotational invariance, so $1/X$ is again Cauchy.
>
> Where it breaks: only invariance under *rotations* is used, not independence. A pair that is not rotationally invariant gives a different ratio law even with independent coordinates (e.g. iid uniform on a square). An atom at the origin also breaks it, because the ratio is then undefined with positive probability.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=162)
[^2]: [Owen, Monte Carlo Theory, Methods and Examples](zotero://open-pdf/library/items/7EZQYHPW?page=7&annotation=X3FZ2MTG)
