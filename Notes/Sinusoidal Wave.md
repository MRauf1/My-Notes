---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Sinusoidal Wave (Harmonic Wave)[^1]
> A [[Wave]] whose profile is a sinusoid:
> $$
> \begin{align}
> u(x, t) = A\cos(kx - \omega t + \varphi_0), \qquad \text{or in complex form } u = \operatorname{Re}\big(A e^{i(kx - \omega t + \varphi_0)}\big),
> \end{align}
> $$
> with [[Amplitude (Wave)|amplitude]] $A$, [[Wavenumber|wavenumber]] $k = 2\pi/\lambda$ ([[Wavelength]] $\lambda$), angular [[Frequency (Waves)|frequency]] $\omega = 2\pi f$, and [[Phase (Waves)|phase]] $kx - \omega t + \varphi_0$ with initial phase $\varphi_0$.

At a fixed time it is a sinusoid in space with period $\lambda$; at a fixed point it is a sinusoid in time with period $T = 1/f$. The whole pattern moves at the [[Phase Velocity|phase velocity]] $v_p = \omega/k = \lambda f$.

![[Sinusoidal Wave Anatomy.png]]
*Snapshot in space ($\lambda$), oscillation in time ($T$), motion at $v_p = \omega/k$; and an amplitude that depends on $x$, which gives a wave packet of finite width ([[Amplitude (Wave)]]).*

![[Travelling Wave and Packet.gif]]

![[Travelling Wave 3D Surface.png]]
*$u(x, t)$ as a surface over the $(x, t)$ plane, and seen from above. The crest lines $x = v_p t + \text{const}$ slant with slope $v_p = \omega/k$.*

**Constants vs. functions.** Here $A$, $k$ and $\omega$ are constants. In a general wave $A(x, t)e^{i\theta(x, t)}$ they become functions: the envelope $A(x, t)$ ([[Wave Packet]]), and the local wavenumber $k = \partial_x\theta$ and local frequency $\omega = -\partial_t\theta$ ([[Local Wavenumber]]).

**An idealization that never starts.** An infinitely long sinusoid exists at all times over all of space, so no real source produces it.
- **Physically,** it is the steady state behind the front of a source switched on long ago. A source switched on at $t = 0$ fills only $0 \le x \le ct$ ([[Principle of Causality (Wave Equation)]]), and behind the front it equals the sinusoid exactly.
- **Mathematically,** it is a Fourier building block. Real, finite waves are [[Wave Packet|wave packets]], which are superpositions of sinusoids that cancel outside the packet.
![[Switched-On Wave.gif]]

# Properties
- Its maxima and minima are the [[Crest and Trough|crests and troughs]].
- It is a [[Periodic Function]] in both $x$ (period $\lambda$) and $t$ (period $T$).
- The complex form is preferred in physics and Fourier analysis, because shifts and derivatives act by multiplication: $\partial_x \mapsto ik$, $\partial_t \mapsto -i\omega$, and a [[Phase Shift|phase shift]] multiplies by $e^{i\Delta\varphi}$ ([[Complex Exponential Function]]).
- In time-only form it is the [[Sinusoid (Signal Processing)|sinusoid]] of signal processing.
- **Intensity: complex vs. real form.** $|Ae^{i(kx-\omega t)}|^2 = A^2$ is constant: the arrow keeps its length and only turns. $\big(A\cos(kx-\omega t)\big)^2$ oscillates between $0$ and $A^2$. So steady beams and the Born rule use the complex form, and the [[Schrödinger Equation]] has no real wave solutions at all. In 3D $(x, \mathrm{Re}, \mathrm{Im})$ the complex wave is a helix whose shadow on the real plane is the cosine ([[Complex Exponential Function]]).

[^1]: [Sinusoidal wave (Wikipedia)](https://en.wikipedia.org/wiki/Sine_wave)
