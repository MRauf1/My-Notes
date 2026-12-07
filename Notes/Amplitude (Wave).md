---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Amplitude (Wave)[^1]
> For a [[Sinusoidal Wave]] $u = A\cos(kx - \omega t + \varphi_0)$, the amplitude is $A \ge 0$: the maximum displacement from equilibrium, i.e. half the crest-to-trough height. For a complex wave $\psi = |\psi| e^{i\varphi}$, the amplitude is the modulus $|\psi|$.

**Amplitude as a function; width.** In the sinusoid, $A$ is one number, so the wave has the same strength everywhere and is infinitely wide. In general $\psi(\mathbf{x}, t) = A(\mathbf{x}, t)\,e^{i\theta(\mathbf{x}, t)}$: amplitude and phase are both *functions* of position.
- A wave's **width** is the extent of the region where $A(\mathbf{x})$ is appreciable. It is not a third parameter. There are several precise definitions (support, threshold/FWHM, RMS), given in [[Wave Packet Width]]. A wave with such an envelope is a [[Wave Packet]].
- The **height** of $A$ is a value, not a length. For a string it is a physical displacement. For a quantum [[Wave Function]] it is a value attached to each point, so it has nothing to do with how much space the wave occupies.

# Properties
- The intensity, i.e. the energy carried per unit time and area, is proportional to $A^2$; in quantum mechanics, the detection probability is $|\psi|^2$.
- Amplitude and [[Phase (Waves)|phase]] together specify a complex number $A e^{i\varphi}$, which is the polar form used for Fourier coefficients ([[Fourier Amplitude and Phase]]).
- Detectors that record intensity lose the phase; recovering it is the *phase problem* ([[X-Ray Crystallography]]).

[^1]: [Amplitude (Wikipedia)](https://en.wikipedia.org/wiki/Amplitude)
