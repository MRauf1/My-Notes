---
tags:
  - mathematics
  - discrete_mathematics
---

# Definition
> [!abstract] Theorem 1 (Removing a Countable Set)
> Let $A$ be a set and $B \subseteq A$ a [[Countable Set|countable]] subset such that $A \setminus B$ is infinite. Then $\operatorname{card}(A \setminus B) = \operatorname{card}(A)$.

Proof (Hilbert hotel): Since $A \setminus B$ is infinite, it contains a countably infinite subset $D$ (by countable choice). Both $B \cup D$ and $D$ are countably infinite, so there is a bijection $\varphi : B \cup D \to D$. Define $h : A \to A \setminus B$ by $h = \varphi$ on $B \cup D$ and $h = \text{id}$ on $A \setminus (B \cup D)$. This is a bijection ([[Set Cardinality Equivalence Theorem]]). $\blacksquare$

> [!abstract] Theorem 2 (General Case)
> Assume the [[Axiom of Choice]]. If $A$ is infinite, $B \subseteq A$, and $\operatorname{card}(B) < \operatorname{card}(A)$, then $\operatorname{card}(A \setminus B) = \operatorname{card}(A)$.

Proof idea: For infinite cardinals, $\kappa + \lambda = \max(\kappa, \lambda)$ (a consequence of $\kappa \cdot \kappa = \kappa$, which needs choice; Jech, *Set Theory*, Thm 3.5 (unverified)). Since $A = (A \setminus B) \sqcup B$, we have $\operatorname{card}(A) = \operatorname{card}(A \setminus B) + \operatorname{card}(B)$. If $\operatorname{card}(A \setminus B) \leq \operatorname{card}(B)$, the right side would be at most $\operatorname{card}(B)$ (or finite), contradicting $\operatorname{card}(B) < \operatorname{card}(A)$. So $\operatorname{card}(A \setminus B) > \operatorname{card}(B)$, and the sum equals $\operatorname{card}(A \setminus B)$.

# Properties
- $\operatorname{card}(\mathbb{R} \setminus \mathbb{Q}) = \mathfrak{c}$: the irrationals, and likewise the transcendental numbers (removing the countable algebraic numbers), have the [[Cardinality of the Continuum]].
- The hypothesis is about *cardinality*, not measure. Removing a Lebesgue [[Null Set (Measure Theory)|null set]] can change cardinality: the [[Cantor Set]] is null, with cardinality $\mathfrak{c}$, and removing it from itself leaves $\varnothing$.
- Characterization of infinite sets: $A$ is infinite iff removing one point preserves its cardinality (Dedekind-infinite; the equivalence uses countable choice).
- Combined with [[Schröder-Bernstein Theorem|Schröder–Bernstein]], this gives quick cardinality computations: squeeze $A \setminus B$ between a set of the same cardinality as $A$ and $A$ itself.

# Questions
> [!question]- Why does Theorem 1 need $A \setminus B$ to be infinite, and where does the proof use it?
> Without it, the result fails: $A = B = \mathbb{N}$ gives $A \setminus B = \varnothing$. The proof uses it to find a countably infinite $D \subseteq A \setminus B$ that absorbs $B$ ("move guest $n$ to room $2n$").

> [!question]- Removing a countable set from $[0,1]$ preserves both its cardinality and its Lebesgue measure. Removing the Cantor set preserves its measure. Does it preserve its cardinality, and what does this show?
> Yes: $[0,1] \setminus C$ is a nonempty open set, so it contains an interval and has cardinality $\mathfrak{c}$. But the reason is that what remains has positive measure ([[Cantor-Bendixson Theorem]]), not that $C$ is small. In $C$ itself, removing the null set $C$ destroys all cardinality. Measure zero and smaller cardinality are independent notions of "small".
