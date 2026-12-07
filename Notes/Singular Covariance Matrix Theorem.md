---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!abstract] Singular Covariance Matrix Theorem[^1]
> Let $\mathbf{X} = (X_1, \dots, X_n)^T$ be a [[Random Vector]] with finite variances, mean $\boldsymbol{\mu}$, and [[Covariance Matrix]] $\Sigma = \text{Cov}(\mathbf{X})$. Then
> $$
> \begin{align}
> \Sigma \text{ is singular} \iff \exists\, \mathbf{a} \neq \mathbf{0},\ c \in \mathbb{R} : P(\mathbf{a}^T\mathbf{X} = c) = 1,
> \end{align}
> $$
> i.e. $\mathbf{X}$ lies almost surely in an affine hyperplane. In that case $c = \mathbf{a}^T\boldsymbol{\mu}$, and the admissible $\mathbf{a}$ are exactly the nonzero vectors of $\ker \Sigma$. Equivalently, $\Sigma$ is [[Positive Definite Matrix|positive definite]] if and only if no nontrivial linear combination of the components is a.s. constant.

Proof: Both directions rest on $\text{Var}(\mathbf{a}^T\mathbf{X}) = \mathbf{a}^T\Sigma\mathbf{a}$ ([[Covariance Matrix]], Theorem 2).
- $(\Rightarrow)$ Take $\mathbf{a} \neq \mathbf{0}$ with $\Sigma\mathbf{a} = \mathbf{0}$. Then $\text{Var}(\mathbf{a}^T\mathbf{X}) = \mathbf{a}^T\Sigma\mathbf{a} = 0$, so $\mathbf{a}^T\mathbf{X}$ is [[Degenerate Distribution|degenerate]] at its mean $\mathbf{a}^T\boldsymbol{\mu}$.
- $(\Leftarrow)$ If $\mathbf{a}^T\mathbf{X} = c$ a.s., then $0 = \text{Var}(\mathbf{a}^T\mathbf{X}) = \mathbf{a}^T\Sigma\mathbf{a}$. Since $\Sigma$ is [[Positive Semidefinite Matrix|positive semidefinite]], a vanishing quadratic form forces $\Sigma\mathbf{a} = \mathbf{0}$ ([[Positive Semidefinite Matrix]], Theorem 4), so $\Sigma$ is singular. $\blacksquare$

The theorem generalizes the bivariate fact that $|\rho| = 1$ exactly when $X_2$ is a.s. an affine function of $X_1$ ([[Correlation]]): for $n = 2$, $\det\Sigma = \sigma_1^2\sigma_2^2(1 - \rho^2)$.

# Properties
- Dimension count: $\mathbf{X} - \boldsymbol{\mu}$ lies a.s. in $(\ker\Sigma)^\perp = \text{range}(\Sigma)$, a subspace of dimension $\text{rank}\,\Sigma$ ([[Rank]]). So the distribution of $\mathbf{X}$ is supported on an affine subspace of dimension $\text{rank}\,\Sigma$ and has no density on $\mathbb{R}^n$ when $\Sigma$ is singular. For the [[Multivariate Normal Distribution]], this is the degenerate case.
- Gram-matrix reading: $\Sigma_{ij} = E[(X_i - \mu_i)(X_j - \mu_j)]$ is the Gram matrix of the centered components in the $L^2$ inner product. The theorem is the statement that a Gram matrix is singular if and only if the vectors are linearly dependent (here: dependent up to a null set).
- The PSD hypothesis carries the $(\Leftarrow)$ direction. For an indefinite symmetric matrix, $\mathbf{a}^T A\mathbf{a} = 0$ with $\mathbf{a} \neq \mathbf{0}$ does not imply singularity.

# Questions
> [!question]- Where exactly does the proof of $(\Leftarrow)$ use that $\Sigma$ is a covariance matrix, beyond the identity $\text{Var}(\mathbf{a}^T\mathbf{X}) = \mathbf{a}^T\Sigma\mathbf{a}$?
> It uses positive semidefiniteness, (2.6.17), to pass from $\mathbf{a}^T\Sigma\mathbf{a} = 0$ to $\Sigma\mathbf{a} = \mathbf{0}$, e.g. via $\Sigma = B^TB$ so that $\mathbf{a}^T\Sigma\mathbf{a} = \lVert B\mathbf{a}\rVert^2$. Without semidefiniteness this fails: $A = \operatorname{diag}(1, -1)$ and $\mathbf{a} = (1, 1)^T$ give $\mathbf{a}^TA\mathbf{a} = 0$ with $A$ invertible.

> [!question]- How does the theorem reduce to the $|\rho| = 1$ characterization when $n = 2$?
> $\det\Sigma = \sigma_1^2\sigma_2^2 - \sigma_{12}^2 = \sigma_1^2\sigma_2^2(1 - \rho^2)$, so (for $\sigma_1, \sigma_2 > 0$) $\Sigma$ is singular iff $\rho^2 = 1$. The theorem then says $a_1X_1 + a_2X_2 = c$ a.s. with $(a_1, a_2) \neq 0$. Since neither variable is constant, both $a_i \neq 0$, so $X_2$ is a.s. an affine function of $X_1$.

> [!question]- Application: For a Galerkin pencil $K\phi = \lambda M\phi$ with mass matrix $M_{ij} = \langle \psi_i, \psi_j \rangle_{L^2}$, when is $M$ positive definite, and what is the probabilistic counterpart?
> $M$ is the Gram matrix of the basis functions, so $\mathbf{a}^TM\mathbf{a} = \lVert \sum_i a_i\psi_i \rVert^2$. It is positive definite iff the $\psi_i$ are linearly independent in $L^2$, which is what makes the generalized eigenproblem well posed. The probabilistic counterpart is this theorem: $\Sigma$ is the Gram matrix of the centered components $X_i - \mu_i$ in $L^2(P)$, and it is positive definite iff no nontrivial combination $\sum_i a_i(X_i - \mu_i)$ vanishes a.s.

> [!question]- Connection: Which linear-algebra fact about Gram matrices is this theorem an instance of, and where does the analogy need care?
> Dictionary: vectors $v_i \leftrightarrow$ centered components $X_i - \mu_i$; inner product $\langle u, v\rangle \leftrightarrow E[UV]$; Gram matrix $G \leftrightarrow \Sigma$. The fact: $G$ is singular iff the $v_i$ are linearly dependent, since $\mathbf{a}^TG\mathbf{a} = \lVert\sum_i a_iv_i\rVert^2$. Where care is needed: $E[U^2] = 0$ only gives $U = 0$ almost surely, so "linearly dependent" means dependent as elements of $L^2(P)$ (equivalence classes up to null sets), not pointwise on the sample space.

[^1]: [Introduction to Mathematical Statistics](zotero://open-pdf/library/items/P3TUBR4A?page=158)
