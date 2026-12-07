---
tags:
  - mathematics
  - linear_algebra
---

# Definition
> [!info] Rayleigh Quotient (Linear Algebra)[^1]
> For a Hermitian (real symmetric) matrix $A \in M_n(\mathbb{F})$ ([[Self-Adjoint Linear Map]]) and $\mathbf{x} \neq \mathbf{0}$,
> $$
> \begin{align}
> R_A(\mathbf{x}) = \frac{\mathbf{x}^* A \mathbf{x}}{\mathbf{x}^* \mathbf{x}}.
> \end{align}
> $$
> For a symmetric pencil $(K, M)$ with $M$ [[Positive Definite Matrix|positive definite]], the generalized Rayleigh quotient is $R(\mathbf{x}) = \mathbf{x}^\top K \mathbf{x} / \mathbf{x}^\top M \mathbf{x}$.

With eigenvalues in ascending order $\lambda_1 \le \dots \le \lambda_n$ and orthonormal eigenvectors $\phi_1, \dots, \phi_n$ ([[Spectral Theorem]]), write $\mathbf{x} = \sum_i c_i \phi_i$. Then
$$
\begin{align}
R_A(\mathbf{x}) = \frac{\sum_i \lambda_i |c_i|^2}{\sum_i |c_i|^2},
\end{align}
$$
a weighted average of the eigenvalues with weights $|c_i|^2$ ([[Inner Product and Vector Norm under Orthonormal Basis]]).

# Properties
- Rayleigh–Ritz: $\lambda_1 \le R_A(\mathbf{x}) \le \lambda_n$, with $\lambda_1 = \min R_A$ and $\lambda_n = \max R_A$ attained exactly at eigenvectors for $\lambda_1$ and $\lambda_n$.
- Restricting to $\mathbf{x} \perp \phi_1, \dots, \phi_{k-1}$ gives $\lambda_k = \min R_A$. This needs the earlier eigenvectors; [[Courant-Fischer Theorem]] removes that dependence.
- Stationary points: $\nabla R_A(\mathbf{x}) = \frac{2}{\mathbf{x}^*\mathbf{x}}(A\mathbf{x} - R_A(\mathbf{x})\mathbf{x})$, so the critical points of $R_A$ are exactly the eigenvectors, with critical values the eigenvalues.
- Quadratic accuracy: if $\mathbf{x}$ is a unit vector with $\lVert\mathbf{x} - \phi_k\rVert = \varepsilon$, then $|R_A(\mathbf{x}) - \lambda_k| = O(\varepsilon^2)$. A first-order error in the eigenvector gives a second-order error in the eigenvalue; this is the mechanism behind Rayleigh quotient iteration and Ritz values in Galerkin methods.
- Statistics: for a [[Covariance Matrix]] $\Sigma$ and unit $\mathbf{a}$, $R_\Sigma(\mathbf{a}) = \operatorname{Var}(\mathbf{a}^\top\mathbf{X})$, so [[Principal Component Analysis]] maximizes the Rayleigh quotient.
- Infinite-dimensional analogue: for $-\Delta$, $R[u] = \int|\nabla u|^2 / \int u^2$, the [[Dirichlet Energy]] over the squared $L^2$ norm.

[^1]: [Horn & Johnson, Matrix Analysis (2nd ed., 2013), §4.2; exposition: Higham, Eigenvalue Inequalities for Hermitian Matrices](https://nhigham.com/2021/03/09/eigenvalue-inequalities-for-hermitian-matrices/)
