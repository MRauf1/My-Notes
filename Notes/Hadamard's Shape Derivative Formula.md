---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!abstract] Theorem (Hadamard's Shape Derivative Formula)[^1][^2]
> Let $\Omega(\theta)$ move with $\theta$, with boundary velocity $v = \partial_\theta z$ and **normal velocity** $V = v\cdot n$ ($n$ outward), and let $u$ solve
> $$
> \begin{align}
> \Delta u = -f \ \text{in } \Omega(\theta), \qquad u = g \ \text{on } \partial\Omega(\theta),
> \end{align}
> $$
> with $f, g$ functions of space and $\theta$ ($g$ defined on both sides of the wall). The **shape derivative** $u' = \partial_\theta u$, taken at a fixed point of space, solves a boundary value problem of the same kind on the same domain:
> $$
> \begin{align}
> \Delta u' = -\partial_\theta f \ \text{in } \Omega, \qquad u' = \partial_\theta g + V\,\frac{\partial(g - u)}{\partial n} \ \text{on } \partial\Omega .
> \end{align}
> $$
> For a moving **Neumann** wall ($\partial u/\partial n = h$ there, the Dirichlet wall fixed), the normal also turns, at rate $\dot n = -\nabla_{\partial\Omega}V$, and
> $$
> \begin{align}
> u' = 0 \ \text{on } \partial\Omega_D, \qquad \frac{\partial u'}{\partial n} = \partial_\theta h + V\Big(\frac{\partial h}{\partial n} - \frac{\partial^2 u}{\partial n^2}\Big) + \nabla_{\partial\Omega}V\cdot\nabla_{\partial\Omega}u \ \text{on } \partial\Omega_N .
> \end{align}
> $$

**Derivation (Dirichlet).** Inside, a fixed $x$ stays inside for nearby $\theta$, so differentiate the equation. On the wall, $u = g$ holds at the moving point $z(\theta)$ for every $\theta$; differentiating along it gives $u' + v\cdot\nabla u = \partial_\theta g + v\cdot\nabla g$. Since $g - u$ vanishes along the wall, its gradient there is normal, so $v\cdot\nabla(g - u) = V\,\partial(g-u)/\partial n$. Tangential motion changes no shape, so only $V$ survives. The derivative problem's data is the first problem's **flux** $\partial u/\partial n$, so the two problems are nested: $u$ first, then $u'$.

With the domain's Green's function and $P_\Omega = -\partial G_\Omega/\partial n$, this is a boundary integral:
$$
\begin{align}
u'(x) = \int_\Omega G_\Omega(x, y)\,\partial_\theta f(y)\,dy + \int_{\partial\Omega} P_\Omega(x, z)\Big[\partial_\theta g + V\,\frac{\partial(g - u)}{\partial n}\Big](z)\,dz,
\end{align}
$$
and $P_\Omega(x, \cdot)$ is the density of where a walk from $x$ ends ([[Kakutani's Theorem]]), which gives [[Differential Walk on Spheres]].

# Properties
- It is the PDE counterpart of the boundary term of the [[Reynolds Transport Theorem]]: $V$ times a jump (here, of the normal slope) transported by a kernel.[^1]
- The Neumann case needs $\partial^2u/\partial n^2$ and $\nabla_{\partial\Omega}u$ *on* the wall, one derivative more than the Dirichlet case ([[Gradient Walk on Stars]]).[^3]

# Questions
> [!question]- Connection: how does Hadamard's formula correspond to the boundary term of a differentiated path integral (Reynolds / edge sampling)?
> Dictionary: the moving discontinuity set $\Gamma$ (outlines of objects in path space) corresponds to the wall $\partial\Omega$; the jump $\Delta f$ of the integrand across $\Gamma$ corresponds to the jump in normal slope $\partial(g - u)/\partial n$; transport of the jump to the sensor corresponds to the Poisson kernel $P_\Omega(x, \cdot)$; and $V$ is the normal velocity in both. Where it breaks: in rendering $\Gamma$ is implicit and must be found by a dedicated sampler, while the integrand on it is known; here the moving set is given and a walk lands on it with the right density, but the integrand (the flux $\partial u/\partial n$) is unknown and must itself be estimated ([[Normal Derivative Estimation (Walk on Spheres)]]).

> [!question]- Application: Paper 1 differentiates spectral quantities. How does a normal boundary perturbation $V$ move a simple Dirichlet eigenvalue $\lambda$ of $-\Delta$ with $L^2$-normalized eigenfunction $\phi$?
> Hadamard's variational formula: $\lambda' = -\int_{\partial\Omega} V\,\big(\partial\phi/\partial n\big)^2\, dS$. Derivation: $\phi'$ satisfies $-\Delta\phi' = \lambda\phi' + \lambda'\phi$ in $\Omega$ and, by the same argument as above with $g = 0$, $\phi' = -V\,\partial\phi/\partial n$ on $\partial\Omega$. Multiply by $\phi$ and integrate: $\lambda' = \int_\Omega(-\Delta\phi' - \lambda\phi')\,\phi$. By [[Green's Second Identity]], with $\phi = 0$ on the wall and $-\Delta\phi = \lambda\phi$, this equals $\int_{\partial\Omega}\phi'\,\partial_n\phi\, dS = -\int_{\partial\Omega}V(\partial_n\phi)^2\, dS$. Pushing the wall outward ($V > 0$) lowers $\lambda$, consistent with domain monotonicity. The formula needs $\lambda$ simple; at a multiple eigenvalue the perturbation acts on the eigenspace and the derivative is given by the eigenvalues of a boundary-integral matrix.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L23: Differentiating Grid-Free Solvers (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Hadamard (1908), *Mémoire sur le problème d'analyse relatif à l'équilibre des plaques élastiques encastrées*.
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L06: Leibniz, Reynolds, and the Interior/Boundary Decomposition (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^3]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L24: Robustness, Mixed Conditions, and the Return Trip (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
