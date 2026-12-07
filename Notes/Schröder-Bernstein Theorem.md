---
tags:
  - mathematics
  - discrete_mathematics
---

# Definition
> [!abstract] Schröder-Bernstein Theorem[^1]
> For sets $X, Y$: if $\operatorname{card}(X) \leq \operatorname{card}(Y)$ and $\operatorname{card}(Y) \leq \operatorname{card}(X)$, then $\operatorname{card}(X) = \operatorname{card}(Y)$. Equivalently, if there are [[Injective Function|injections]] $f : X \to Y$ and $g : Y \to X$, then there is a [[Bijective Function|bijection]] $h : X \to Y$ ([[Set Cardinality Equivalence Theorem]]).

Proof (Folland's ancestry argument): For $x \in X$, trace its "ancestors" backwards: if $x \in g(Y)$, form $g^{-1}(x)$; if that lies in $f(X)$, form $f^{-1}(g^{-1}(x))$; and so on. Injectivity makes each step well defined. Either the chain continues forever, or it stops at an element of $X \setminus g(Y)$, or it stops at an element of $Y \setminus f(X)$. This splits $X = X_\infty \sqcup X_X \sqcup X_Y$, and $Y = Y_\infty \sqcup Y_X \sqcup Y_Y$ in the same way. Then $f$ maps $X_\infty$ onto $Y_\infty$ and $X_X$ onto $Y_X$, while $g$ maps $Y_Y$ onto $X_Y$. So
$$
\begin{align}
h(x) = \begin{cases} f(x) & x \in X_\infty \cup X_X \\ g^{-1}(x) & x \in X_Y \end{cases}
\end{align}
$$
is a bijection. $\blacksquare$

# Properties
- It needs no [[Axiom of Choice|choice]]: $h$ is built explicitly from $f$ and $g$. Choice is needed only for *comparability*, i.e. that any two cardinalities satisfy $\leq$ one way or the other.
- It is the standard tool for showing two infinite sets have the same cardinality: find an injection each way, which is usually far easier than writing down a bijection. Examples: $\operatorname{card}([0,1]) = \operatorname{card}((0,1))$, and $\operatorname{card}(\mathcal{P}(\mathbb{N})) = \mathfrak{c}$ ([[Cardinality of the Continuum]]).
- Together with comparability, it makes $\leq$ on cardinalities a total order.
- Used in [[Removing a Smaller Set Preserves Cardinality]].

# Questions
> [!question]- Why can't you take $h = f$, and which hypothesis does the ancestry proof use at each step?
> $f$ is injective but in general not surjective, and $g^{-1}$ is defined only on $g(Y)$. The proof patches the two together: it uses $g^{-1}$ exactly on the points whose chain ends in $Y \setminus f(X)$ (where $f$ would miss things) and $f$ elsewhere. Injectivity of $f$ and $g$ is what makes the backward chain unique, so the three-way partition is well defined.

> [!question]- Connection: In which structured settings does "embeds both ways" imply "isomorphic", and where does it fail?
> Dictionary: sets with injections $\leftrightarrow$ structures with structure-preserving embeddings; bijection $\leftrightarrow$ isomorphism.
> - It holds for *sets*, which is this theorem, and for vector spaces, since injective linear maps both ways give $\dim V \leq \dim W \leq \dim V$, so $V \cong W$.
> - It fails for topological spaces: $(0,1)$ and $[0,1]$ each embed in the other ($[0,1] \hookrightarrow (0,1)$ via $x \mapsto \frac{1}{4} + \frac{x}{2}$), yet they are not homeomorphic, since one is compact and the other isn't.
>
> The set proof works because the pieces $X_\infty, X_X, X_Y$ can be glued with no compatibility condition. With extra structure, the glued map $h$ need not preserve it, e.g. it need not be continuous.

[^1]: [Real Analysis: Modern Techniques and Their Applications](zotero://open-pdf/library/items/D7QVECG5?page=20)
