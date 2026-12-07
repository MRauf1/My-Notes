---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Group Velocity[^1]
> For a [[Wave Packet|wave packet]] made of sinusoids with wavenumbers near $k_0$, governed by a dispersion relation $\omega(k)$, the envelope moves at the **group velocity**
> $$
> \begin{align}
> v_g = \frac{d\omega}{dk}\Big|_{k_0},
> \end{align}
> $$
> while the crests move at the [[Phase Velocity|phase velocity]] $v_p = \omega(k_0)/k_0$.

**Why.** Expand $\omega(k) \approx \omega_0 + v_g(k - k_0)$ in $\psi = \int a(k)e^{i(kx - \omega(k)t)}\,dk$:
$$
\begin{align}
\psi(x, t) \approx e^{i(k_0 x - \omega_0 t)}\int a(k)\,e^{i(k - k_0)(x - v_g t)}\,dk = e^{i(k_0x - \omega_0t)}\,\mathcal{A}(x - v_g t).
\end{align}
$$
To first order, the envelope $\mathcal{A}$ is a rigid shape moving at $v_g$. The second-order term $\tfrac12\omega''(k_0)(k - k_0)^2$ makes it spread (dispersion).

# Properties
- $v_g = v_p$ exactly when $\omega/k$ is constant (non-dispersive), as for the [[Wave Equation]].
- For a free non-relativistic quantum particle, $\omega = \hbar k^2/2m$, so $v_g = \hbar k/m = p/m$, the classical velocity, while $v_p = \hbar k/2m = v_g/2$. Energy and information travel at $v_g$.

[^1]: [Group velocity (Wikipedia)](https://en.wikipedia.org/wiki/Group_velocity)
