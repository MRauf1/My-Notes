---
tags:
  - mathematics
  - real_analysis
---

# Definition
> [!abstract] Cantor-Bendixson Theorem[^1]
> Every [[Closed Set|closed set]] $F$ in a [[Separable Metric Space|separable metric space]] is the union
> $$
> \begin{align}
> F = P \cup C
> \end{align}
> $$
> of a (possibly empty) [[Perfect Subset|perfect set]] $P$ and an at most [[Countable Set|countable]] set $C$.

Proof idea (Rudin Ex. 2.27–2.28): Let $P$ be the set of *condensation points* of $F$, the points every neighbourhood of which contains uncountably many points of $F$. Take a countable base $\{V_n\}$ and let $W$ be the union of the $V_n$ with $V_n \cap F$ countable. Then $F \cap W$ is countable, as a countable union of countable sets, and $P = F \setminus W$ is closed. Every point of $P$ is a limit point of $P$, since removing the countably many points of $F \cap W$ near it still leaves uncountably many, so $P$ is perfect. Take $C = F \cap W$.

# Properties
- **Uncountable closed sets contain perfect sets.** If $F$ is closed and uncountable, then $P \neq \varnothing$. Since nonempty perfect subsets of $\mathbb{R}^k$ have cardinality $\mathfrak{c}$ (they contain a copy of the Cantor set: Kechris, *Classical Descriptive Set Theory*, Thm 6.2 (unverified); [[Perfect Subset]] proves uncountability), every uncountable closed subset of $\mathbb{R}^k$ has the [[Cardinality of the Continuum]]. So closed sets satisfy the continuum hypothesis.
- **A countable closed set in $\mathbb{R}^k$ has [[Isolated Point|isolated points]]**, since a nonempty perfect set would be uncountable.
- **Positive measure implies cardinality $\mathfrak{c}$.** If $A \subseteq \mathbb{R}$ is Lebesgue measurable with $m(A) > 0$, inner regularity ([[Lebesgue-Stieltjes Measure Regularity]]) gives a compact $K \subseteq A$ with $m(K) > 0$. $K$ is uncountable, since countable sets are null, so $\operatorname{card}(A) = \mathfrak{c}$. Hence removing any [[Null Set (Measure Theory)|null set]] from a set of positive measure preserves its cardinality.
- Closedness is essential. With the [[Axiom of Choice]] there are *Bernstein sets*: uncountable subsets of $\mathbb{R}$ that contain no nonempty perfect set.

# Questions
> [!question]- Why does the theorem need $F$ closed, and which step of the proof uses it?
> It uses closedness to make $P = F \setminus W$ closed, and to keep limit points of $P$ inside $F$. Without it the conclusion can fail badly: a Bernstein set (constructed with choice) is uncountable but contains no nonempty perfect set.

> [!question]- How does the theorem show that every Lebesgue-measurable set of positive measure has cardinality $\mathfrak{c}$?
> By inner regularity, a set of positive measure contains a compact $K$ with $m(K) > 0$. Countable sets are null, so $K$ is uncountable. By Cantor–Bendixson, $K$ contains a nonempty perfect set, which has cardinality $\mathfrak{c}$. So $\mathfrak{c} \leq \operatorname{card}(K) \leq \operatorname{card}(A) \leq \mathfrak{c}$, and [[Schröder-Bernstein Theorem|Schröder–Bernstein]] gives equality.

[^1]: [Principles of Mathematical Analysis](zotero://open-pdf/library/items/77RSE64H?page=54)
