---
tags:
  - mathematics
  - linear_algebra
---

# Definition
> [!abstract] Courant-Fischer Theorem (Min-Max Principle)[^1]
> Let $A \in M_n(\mathbb{F})$ be Hermitian (real symmetric) with eigenvalues $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$, and let $R_A$ be its [[Rayleigh Quotient (Linear Algebra)|Rayleigh Quotient]]. Then for $k = 1, \dots, n$,
> $$
> \begin{align}
> \lambda_k = \min_{\substack{S \subseteq \mathbb{F}^n \\ \dim S = k}} \ \max_{\mathbf{x} \in S \setminus \{\mathbf{0}\}} R_A(\mathbf{x}) = \max_{\substack{S \subseteq \mathbb{F}^n \\ \dim S = n - k + 1}} \ \min_{\mathbf{x} \in S \setminus \{\mathbf{0}\}} R_A(\mathbf{x}).
> \end{align}
> $$

Proof idea: take the orthonormal eigenbasis $\phi_1, \dots, \phi_n$ ([[Spectral Theorem]]). The choice $S = \operatorname{span}(\phi_1, \dots, \phi_k)$ gives $\max_S R_A = \lambda_k$. Conversely, any $k$-dimensional $S$ meets the $(n-k+1)$-dimensional $\operatorname{span}(\phi_k, \dots, \phi_n)$ nontrivially by a dimension count, and on that intersection $R_A \ge \lambda_k$. So $\max_S R_A \ge \lambda_k$.

Unlike the constrained form $\lambda_k = \min\{R_A(\mathbf{x}) : \mathbf{x} \perp \phi_1, \dots, \phi_{k-1}\}$, the min-max form does not refer to any eigenvector. This is what makes it usable for comparing the spectra of two different matrices.

# Properties
- Constrained (sequential) form in descending order: $\lambda_{n-j+1} = \max\{\mathbf{a}^* A\mathbf{a} : \lVert\mathbf{a}\rVert = 1,\ \mathbf{a} \perp \text{top } j-1 \text{ eigenvectors}\}$. For a covariance matrix this is Hogg's Thm 3.5.5 on [[Principal Component Analysis|principal components]].
- Weyl's inequality: for Hermitian $A, E$, $|\lambda_k(A + E) - \lambda_k(A)| \le \lVert E\rVert_2$. Eigenvalues of Hermitian matrices are 1-Lipschitz in the operator norm, which follows since $R_{A+E} = R_A + R_E$ and $|R_E| \le \lVert E\rVert_2$.
- Cauchy interlacing: the eigenvalues $\mu_1 \le \dots \le \mu_{n-1}$ of a principal $(n-1) \times (n-1)$ submatrix satisfy $\lambda_k \le \mu_k \le \lambda_{k+1}$ (restrict $S$ to a hyperplane).
- Generalized pencil $K\phi = \lambda M\phi$ ($K$ symmetric, $M$ positive definite): the same formulas hold with $R(\mathbf{x}) = \mathbf{x}^\top K\mathbf{x} / \mathbf{x}^\top M\mathbf{x}$. Restricting to a subspace $V_h$ shows Galerkin (Ritz) eigenvalues are upper bounds: $\lambda_k \le \lambda_k^h$.
- Infinite-dimensional: it holds for self-adjoint operators bounded below with compact resolvent, e.g. $-\Delta$ on a bounded domain, with $R[u] = \int |\nabla u|^2 / \int u^2$ ([[Dirichlet Energy]]) over $H^1$ (Neumann) or $H^1_0$ (Dirichlet). Since $H^1_0 \subset H^1$, it yields $\lambda_k^{\text{Neumann}} \le \lambda_k^{\text{Dirichlet}}$.

# Questions
> [!question]- What is the key step in proving $\lambda_k = \min_{\dim S = k}\max_S R_A$, and where is Hermitian-ness used?
> The key step is a dimension count. Any $k$-dimensional $S$ and $\operatorname{span}(\phi_k, \dots, \phi_n)$ have dimensions summing to $n + 1 > n$, so they share a nonzero $\mathbf{x}$, and there $R_A(\mathbf{x}) \ge \lambda_k$. Hermitian-ness supplies the orthonormal eigenbasis that turns $R_A$ into a weighted average of eigenvalues. For a non-symmetric $A$, $R_A$ only sees the symmetric part $\frac{1}{2}(A + A^\top)$. For example, $A = \begin{bmatrix} 1 & 10 \\ 0 & 2 \end{bmatrix}$ has eigenvalues $1, 2$, but $R_A$ ranges over $\big[\tfrac32 - \sqrt{25.25},\ \tfrac32 + \sqrt{25.25}\big]$.

> [!question]- Why does the min-max form, rather than the constrained form $\min_{\mathbf{x} \perp \phi_1, \dots, \phi_{k-1}} R_A$, give Weyl's inequality?
> Weyl compares the spectra of $A$ and $A + E$, which have different eigenvectors. The constrained form uses $A$'s eigenvectors, which are wrong for $A + E$. The min-max form quantifies over all $k$-dimensional subspaces, the same family for both matrices, so $R_{A+E} \le R_A + \lVert E\rVert_2$ pointwise passes through the min and the max.

> [!question]- Application: in a truncated spectral (Galerkin) basis of size $K$ for the pencil $(K, M)$ of $-\Delta$, why are the computed eigenvalues upper bounds, and what does adding basis functions do to them?
> The Ritz values are min-max over $k$-dimensional subspaces of the trial space $V_K$, and $V_K \subset H^1$. A min over a smaller family is larger, so $\lambda_k \le \lambda_k^{(K)}$. Since $V_K \subset V_{K+1}$, the bounds decrease monotonically as $K$ grows (they interlace).

[^1]: [Horn & Johnson, Matrix Analysis (2nd ed., 2013), Thm 4.2.6; exposition: Higham, Eigenvalue Inequalities for Hermitian Matrices](https://nhigham.com/2021/03/09/eigenvalue-inequalities-for-hermitian-matrices/)
