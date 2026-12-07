---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Interference (Waves)[^1]
> When waves of the same frequency overlap, the total wave is their sum ([[Superposition Principle (Partial Differential Equations)|superposition principle]]). Its intensity depends on their [[Phase (Waves)|phase]] difference $\Delta\varphi$:
> $$
> \begin{align}
> \big|A_1 e^{i\varphi_1} + A_2 e^{i\varphi_2}\big|^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\Delta\varphi, \qquad \Delta\varphi = \varphi_1 - \varphi_2.
> \end{align}
> $$
> - **Constructive interference**, $\Delta\varphi = 0 \pmod{2\pi}$ (crest on crest): intensity $(A_1 + A_2)^2$.
> - **Destructive interference**, $\Delta\varphi = \pi \pmod{2\pi}$ (crest on trough): intensity $(A_1 - A_2)^2$.

# Properties
- The cross-term $2A_1A_2\cos\Delta\varphi$ is the only place where phase becomes visible in intensity. Holography, phase-contrast microscopy and the [[Contrast Transfer Function]] all rely on it.
- [[Diffraction]] is interference of the waves scattered from many points. Its directions satisfy path difference $= n\lambda$, e.g. $d\sin\theta = n\lambda$ for a period-$d$ object.
- Interfering [[Plane Wave|plane waves]] produce straight fringes. Two plane waves crossing at angle $\alpha$ give fringes of spacing $\lambda/\sin\alpha$. In cryo-EM, detail of size $d$ scatters at $\alpha \approx \lambda/d$, and its image is the fringe pattern between the scattered and unscattered waves.
- Interference requires *coherence*, a stable phase relation between the waves. Incoherent waves add intensities instead, since the cross-term averages to zero.
  - **Different frequencies.** The formula holds at every instant, but $\Delta\theta$ then contains $-(\omega_1 - \omega_2)t$. The cross term oscillates at the difference frequency (beats) and averages to zero over any detector exposure $\gg 1/|\omega_1 - \omega_2|$. So visible interference needs equal frequencies.
  - **In cryo-EM**, elastic scattering by a static specimen keeps $\omega$ (energy conservation) and changes only direction and phase, so it interferes with the unscattered wave. Inelastic scattering (about $20$ eV lost) shifts $\omega$, cannot interfere, and adds only background.
- **Weak wave on a strong reference.** $|1 + \varepsilon e^{i\beta}|^2 = 1 + 2\varepsilon\cos\beta + \varepsilon^2$. The visible first-order change, $2\varepsilon\cos\beta$, vanishes in quadrature ($\beta = \pi/2 + n\pi$; a phase object in focus) and is largest at $\beta = n\pi$. A common phase factor leaves the intensity unchanged; a relative phase $\gamma$ shifts the argument to $\cos(\Delta\theta - \gamma)$ ([[Phase Contrast Imaging]]).
![[Plane Wave Interference Fringes.png]]

# Questions
> [!question]- Why do incoherent waves add intensities instead of amplitudes?
> If the phase difference $\Delta\varphi$ fluctuates randomly and uniformly over $[0, 2\pi)$ during the measurement, the time-averaged cross-term is $2A_1A_2\,\mathbb{E}[\cos\Delta\varphi] = 0$. The observed intensity is then $A_1^2 + A_2^2$. This is why the spatial coherence of the electron source matters in cryo-EM ([[CTF Envelope Function]]).

[^1]: [Wave interference (Wikipedia)](https://en.wikipedia.org/wiki/Wave_interference)
