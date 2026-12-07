---
tags:
  - computer_science
  - cryoEM
---

# Definition
> [!info] Phase Contrast Imaging[^1]
> The main imaging mode for biological specimens in cryo-EM. The specimen changes only the [[Phase (Waves)|phase]] of the electron wave, which is invisible to an intensity detector exactly in focus ([[Weak Phase Approximation]]). Contrast is created by making the scattered waves [[Interference (Waves)|interfere]] with the unscattered wave after an extra phase difference has been introduced. In the electron microscope this is done by **defocusing** the objective lens ([[Defocus (Cryo-EM)]]); in light microscopy, by phase-contrast or interference-contrast optics.

# Properties
- **An in-line hologram.** The unscattered beam acts as the reference wave and the diffracted beams as the object waves. The microscope records their interference pattern, not a direct image of the specimen.
- **Pure phase object.** An object that changes only the phase: $\psi_{\text{exit}} = e^{i\varphi(x, y)}\psi_{\text{in}}$ with $|e^{i\varphi}| = 1$. Its opposite is an amplitude object, which absorbs (e.g. a stained slide or a shadow). Unstained specimens in ice are nearly pure phase objects.
- **What "in focus" means.** The objective lens images one plane of the specimen region onto the detector, magnified. In focus, that plane is the exit plane, so the detector sees a magnified copy of $|\psi_{\text{exit}}|^2 = 1$: no contrast. Defocus (changing the lens current, a property of the microscope and not of the detector) images a plane $\Delta f \approx 1$–$3$ µm away. Over that distance the tilted scattered waves fall behind the straight one (phase lag $\approx \pi\lambda\Delta f/d^2$), which shifts the relative phase off $\pi/2$ and produces contrast.
- **Why not measure the phase directly?** No detector can. Detection registers an electron at one point, with probability $|\psi|^2$, and the wave's phase turns about $10^{20}$ times per second. More fundamentally, phase is only defined *relative* to another wave, so every phase measurement (interferometry, holography) is an interference measurement. Cryo-EM's unscattered beam is a built-in reference, so the image keeps phase information. X-ray diffraction records only $|\hat\psi|^2$ and suffers the *phase problem* ([[X-Ray Crystallography]]).
- **Phase contrast is how an intensity signal is obtained, not an alternative to one.** The detector measures only intensity changes. A phase object's scattered wave is in quadrature with the unscattered wave, so the first-order intensity change is zero. Defocus or a phase plate adds a relative phase, which makes the cross term non-zero. Direct intensity loss (amplitude contrast) is only about 5–10% for unstained biological specimens.
- **The reference is known; only the specimen's phase is not.** The incoming wave is fully known: $\lambda$ from the voltage, direction from alignment, uniform amplitude normalized to 1, and an irrelevant global phase. So the envelope above the specimen is $u = 1$. Defocus is needed not because the incoming wave is unknown, but because the detector records only $|\psi|^2$, and $|e^{i\varphi}|^2 = 1$. Interference with the known unscattered wave turns the unknown $\varphi(x, y)$ into intensity through the cross term ([[Interference (Waves)]]). What must be estimated from data is the optics (defocus, envelope, aberrations; [[CTF Estimation]]), not the incoming wave.
- **Contrast oscillates with distance.** For a sinusoidal phase grating of period $d$, contrast $\propto \sin(\pi z\lambda/d^2)$ at distance $z$ from the specimen: zero at $z = 0$ and wherever $z\lambda/d^2$ is an integer, with alternating positive and negative maxima in between ([[Contrast Transfer Function]]).
- **The distances are large.** For $d = 10$ Å and $200$ keV electrons ($\lambda = 0.025$ Å), $\theta = \lambda/d = 2.5$ mrad, and the first maximum $\pi z\lambda/d^2 = \pi/2$ falls at $z = d^2/(2\lambda) = 2000$ Å, about $80{,}000$ wavelengths. The diffraction angle is tiny, so the path difference builds up slowly.
- An alternative derivation propagates the exit wave with the Fresnel propagator, whose Fourier transform gives the CTF directly.

# Questions
> [!question]- What determines the optimal defocus for a feature of size $d$, and why does it grow like $d^2$?
> The diffracted wave at angle $\theta \approx \lambda/d$ lags the unscattered wave by $kz(1 - \cos\theta) \approx \pi z\lambda/d^2$. Contrast is greatest when this lag adds $\pi/2$ to the weak-phase $\pi/2$, i.e. $\pi z\lambda/d^2 = \pi/2$, so $z = d^2/(2\lambda)$. It grows like $d^2$ because the lag depends on $\theta^2 \propto 1/d^2$: coarser features scatter at smaller angles and need more propagation to dephase.

[^1]: [Sigworth, p. 2](zotero://open-pdf/library/items/PZX9RV5T?page=2&annotation=8A477UGX)
