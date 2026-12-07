---
tags:
  - mathematics
  - linear_algebra
---

# Definition
> [!abstract] Theorem 1 (Exercise 5.4.9)[^1]
> Let $A \in M_n(\mathbb{C})$ be [[Self-Adjoint Linear Map|Hermitian]]. The following are equivalent:
> 1. Every [[Eigenvalue]] of $A$ is nonnegative.
> 2. For every $x \in \mathbb{C}^n$, $\langle Ax, x \rangle \geq 0$.

> [!info] Definition 2 (Positive Semidefinite)[^1]
> A matrix satisfying the equivalent properties of Theorem 1 is called positive semidefinite. Every [[Positive Definite Matrix|positive definite]] matrix is positive semidefinite, but not conversely — a positive semidefinite matrix may have a zero eigenvalue.

> [!abstract] Theorem 3 (Exercise 5.4.10a)[^2]
> For any $A \in M_{m,n}(\mathbb{C})$, $A^*A$ is positive semidefinite.

> [!abstract] Theorem 4 (Zero Quadratic Form Implies Kernel Vector)
> Let $A \in M_n(\mathbb{C})$ be Hermitian positive semidefinite. Then for $x \in \mathbb{C}^n$,
> $$
> \begin{align}
> \langle Ax, x \rangle = 0 \iff Ax = 0.
> \end{align}
> $$
> Hence, if $\langle Ax, x\rangle = 0$ for some $x \neq 0$, then $0$ is an [[Eigenvalue]] of $A$ and $A$ is singular ([[Nonsingular Matrix]]). Equivalently, a positive semidefinite matrix is [[Positive Definite Matrix|positive definite]] if and only if it is invertible.

Proof: Write $A = B^*B$ with $B = A^{1/2}$ ([[Matrix Square Root]]). Then $\langle Ax, x\rangle = \langle Bx, Bx\rangle = \lVert Bx\rVert^2$, so $\langle Ax, x\rangle = 0$ forces $Bx = 0$ and hence $Ax = B^*(Bx) = 0$. Alternatively, apply Cauchy–Schwarz to the semi-inner product $(u, v) \mapsto \langle Au, v\rangle$: $|\langle Ax, y\rangle|^2 \leq \langle Ax, x\rangle\langle Ay, y\rangle = 0$ for every $y$, so $Ax = 0$.

Both hypotheses are needed:
- Without semidefiniteness, the result fails. The symmetric indefinite matrix $\operatorname{diag}(1, -1)$ with $x = (1, 1)^T$ gives $x^T A x = 0$, yet $A$ is invertible. There $x^TAx = 0$ only says the positive and negative eigen-contributions cancel.
- Without symmetry, it also fails. The real quadratic form only sees the symmetric part $\frac{1}{2}(A + A^T)$, so a skew-symmetric matrix such as $\begin{bmatrix} 0 & 1 \\ -1 & 0\end{bmatrix}$ has $x^TAx = 0$ for every $x$, yet it is invertible.

# Properties
- [[Positive Definite Matrix]]
- [[Self-Adjoint Linear Map]]
- [[Rank]]
- [[Pivoted Cholesky Factorization]] (the Cholesky-like factorization $A = LL^T$ for semidefinite $A$)

[^1]: [Linear Algebra (Cambridge Mathematical Textbooks) -- Elizabeth S_ Meckes, Mark W_ Meckes](zotero://open-pdf/library/items/HG5B3R7J?page=350)
[^2]: [Linear Algebra (Cambridge Mathematical Textbooks) -- Elizabeth S_ Meckes, Mark W_ Meckes](zotero://open-pdf/library/items/HG5B3R7J?page=350)
