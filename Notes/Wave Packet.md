---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Wave Packet[^1]
> A **wave packet** is a localized [[Wave|wave]]: an oscillation whose [[Amplitude (Wave)|amplitude]] is appreciable only in a bounded region (finite [[Wave Packet Width|width]]) that travels. In one dimension,
> $$
> \begin{align}
> u(x, t) = A(x, t)\cos\theta(x, t) \qquad \text{or} \qquad \psi(x, t) = A(x, t)\,e^{i\theta(x, t)},
> \end{align}
> $$
> with the **envelope** $A(x, t) \ge 0$ localized in $x$ and the phase $\theta(x, t) \approx k_0 x - \omega_0 t$ near a central wavenumber $k_0$. Equivalently, it is a superposition of [[Sinusoidal Wave|sinusoidal waves]] with wavenumbers concentrated near $k_0$:
> $$
> \begin{align}
> \psi(x, t) = \int a(k)\,e^{i(kx - \omega(k)t)}\,dk,
> \end{align}
> $$
> where $\omega(k)$ is the dispersion relation of the governing PDE ([[Fourier Transform]]).

**Not every function of $(x, t)$ is a wave packet.** Amplitude and phase cannot be chosen freely. Together, $A(x, t)e^{i\theta(x, t)}$ must solve the governing PDE. What the envelope does is decided by the dispersion relation $\omega(k)$:
- **Non-dispersive** ($\omega = ck$, as for the [[Wave Equation]]): every envelope moves rigidly, $A(x - ct)$. This is d'Alembert's $f(x - ct)$.
- **Dispersive** (e.g. the free [[Schrödinger Equation]], with $\omega = \hbar k^2/2m$): the envelope's centre moves at the [[Group Velocity|group velocity]] $v_g = d\omega/dk$. Its shape *spreads* over time.
  - A Gaussian packet of initial RMS width $\sigma_0$ widens as $\sigma(t) = \sigma_0\sqrt{1 + \big(\hbar t/2m\sigma_0^2\big)^2}$.
  - So $A(x - v_g t)$, a rigid shape, is a good approximation only while $t \ll 2m\sigma_0^2/\hbar$.
- The crests inside the envelope move at the [[Phase Velocity|phase velocity]] $\omega/k$. For a dispersive equation this differs from the envelope's speed.

![[Travelling Wave 3D Surface.png]]
*(b, d): a packet over the $(x, t)$ plane. The envelope travels along $x = vt$ while the crests inside it move at a different speed.*

**Complex packets have smooth intensity.** For $\psi = A(x,t)e^{i\theta(x,t)}$, $|\psi|^2 = A^2$ follows only the envelope. For the real packet, $(A\cos\theta)^2 = \tfrac{A^2}{2}(1 + \cos 2\theta)$ flickers at twice the carrier and vanishes at moving nodes, which is meaningless as a probability density.

# Properties
- **Width–bandwidth tradeoff.** A narrower envelope needs a wider spread of wavenumbers $a(k)$, and vice versa: $\Delta x\,\Delta k \ge \tfrac12$ for RMS widths. Multiplied by $\hbar$, this is the [[Heisenberg Uncertainty Principle]].
- **Limits.** A packet whose envelope is constant is a single [[Sinusoidal Wave]], which is infinitely wide. A [[Plane Wave]] is the limit of a packet much wider and longer than everything it interacts with.
- In quantum mechanics a single particle is a normalizable packet ([[Wave Function]]). An electron in a microscope beam is a packet much larger than the specimen ([[Cryo-EM Forward Model]]).

[^1]: [Wave packet (Wikipedia)](https://en.wikipedia.org/wiki/Wave_packet)
