---
tags:
  - physics
  - quantum_mechanics
---

# Definition
> [!info] Wave Function[^1]
> The state of a quantum particle is a complex-valued function $\psi(\mathbf{r}, t)$, its **wave function** (probability amplitude). Writing $\psi = |\psi|\,e^{i\theta}$:
> - its **modulus squared** $|\psi(\mathbf{r},t)|^2$ is the [[Probability Density Function|probability density]] of finding the particle at $\mathbf{r}$ (the **Born rule**), so $\int|\psi|^2\,d\mathbf{r} = 1$ for one particle;
> - its **phase** $\theta$ is not observable by itself: $\psi$ and $e^{i\alpha}\psi$ give the same probabilities for every constant $\alpha$. Only phase *differences* between parts of the wave are observable, through interference: $|\psi_1 + \psi_2|^2 = |\psi_1|^2 + |\psi_2|^2 + 2\,\mathrm{Re}(\psi_1\overline{\psi_2})$.
>
> It evolves by the [[Schrödinger Equation]].

**In electron microscopy.**[^2]
- **Inputs.** $\mathbf{r} = (x, y, z)$ is a point in 3D space, with $z$ along the beam and $(x, y)$ across it, and $t$ is time.
- **The beam.** For a steady beam of electrons that all have the same energy $E$, separate variables: $\psi(\mathbf{r},t) = \phi(\mathbf{r})e^{-iEt/\hbar}$. The time factor has modulus 1, so $|\psi(\mathbf{r},t)|^2 = |\phi(\mathbf{r})|^2$ for every $t$. The intensity is time-independent, and from here on only the spatial part $\phi(\mathbf{r})$ matters.
- **Empty space.** In empty space the spatial part is the [[Plane Wave|plane wave]] $\phi(\mathbf{r}) = e^{ikz}$ travelling along the optical axis $z$, with wavenumber $k = 2\pi/\lambda = p/\hbar$.
- **Normalization and intensity.**
  - The normalization is chosen *relative to the specimen-free beam* (the same beam with no specimen in its path), so $|\psi|^2 = 1$ means "as many electrons per unit area as with no specimen".
  - The intensity $I = |\psi|^2$ at the detector is then the expected count per pixel divided by the dose times the pixel area.
  - So $I$ is *proportional to* the landing pdf, not equal to it. Over an illuminated field of area $F$, the specimen-free landing pdf is $p_0 = 1/F$, and with a specimen $p(x, y) = I(x, y)/F$. Normalization $\int p = 1$ means $I$ *averages* to 1 over the field: elastic scattering only redistributes electrons, so contrast averages to zero. The expected count $DF \cdot I A/F = DA\,I$ does not depend on $F$. In point-process terms, the landing points are a Poisson point process with intensity function $D\,I(x, y)$.
  - One electron's $|\psi|^2$ is the density of where *it* lands. Many independent electrons in the same state give counts whose mean is proportional to $|\psi|^2$ ([[Shot Noise]]).
- **"$u = 1$".** Writing $\phi(\mathbf{r}) = e^{ikz}u(\mathbf{r})$ factors out the fast carrier wave, which has modulus 1. The envelope $u$ is the wave *relative to the specimen-free beam* (the same beam with no specimen in its path), so $u(\mathbf{r}) \equiv 1$ in empty space. A specimen changes $u$ mainly in its phase ([[Weak Phase Approximation]]).
- **Time is still there.** $e^{ikz}e^{-iEt/\hbar} = e^{i(kz - \omega t)}$, with $\omega = E/\hbar$, is a travelling wave whose crests move down the column. Time drops out of the probability only because $|e^{-i\omega t}| = 1$. The time-independent equation describes the *steady pattern* of a beam through a static column ($V$ has no $t$), like the steady shape of a river with moving water. That pattern is what an image measures: where electrons land, not when.
- **A single electron is a wave packet**, $\psi(\mathbf{r}, t) = \int a(E)\,\phi_E(\mathbf{r})\,e^{-iEt/\hbar}\,dE$, with $a(E)$ concentrated near the beam energy. The packet travels in time. Because the energy spread is tiny (about $1$ eV in $300$ keV for a FEG), one energy describes it well. The residual spread gives the temporal-coherence envelope of the [[CTF Envelope Function]].
- **Density in space vs. on the detector.** $|\phi(x, y, z)|^2 = 1$ everywhere says the steady beam fills the column uniformly and does not fade with height. Every electron reaches the detector plane $z_{\text{det}}$; *where* it lands is distributed as $|\phi(x, y, z_{\text{det}})|^2$ over $(x, y)$. Strictly, this is the probability flux through the plane, which is proportional to $|\phi|^2$ for a beam travelling along $z$. The image is $I(x, y) = |\phi(x, y, z_{\text{det}})|^2$.
- **Amplitude is not width.** $\psi$ is a value attached to each point, like a temperature field; nothing is displaced sideways, unlike a string. The amplitude $|\psi|$ (set by the beam current; $|\psi|^2 \propto$ dose rate) and the beam width (set by the condenser lenses and aperture, about $1$ µm) are independent.
![[Electron Beam Amplitude vs Width.png]]
- **Why $W = \infty$ is safe.**
  - A particle's image depends only on the wave within a few hundred Å of it. The particle is about $200$ Å, and defocus spreads detail $d$ over about $\lambda\Delta f/d \approx 200$ Å.
  - Over that region a µm-wide beam is exactly flat.
  - In Fourier terms, a finite width spreads the beam over transverse frequencies $\lesssim 1/W \approx 10^{-4}$ Å$^{-1}$, far below the $1/d \approx 0.5$ Å$^{-1}$ of interest.
- **Plane-wave idealizations.**
  - A real beam illuminates a disc a few µm wide, which is effectively infinite compared with Å-scale detail.
  - $\int|e^{ikz}|^2\,d\mathbf{r} = \infty$, so a plane wave cannot be normalized to total probability 1. That is why intensities are normalized relative to the specimen-free beam. The plane wave is the limit of a long, wide wave packet.
- **Why a potential shifts the phase.**
  - In a region of positive electrostatic potential $V$, the electron's potential energy is $-eV < 0$, so its kinetic energy and local wavenumber increase: $k(\mathbf{r}) = \sqrt{2m(E + eV)}/\hbar \approx k + \dfrac{meV}{\hbar^2 k}$.
  - The wave fits in extra cycles while crossing the region, which is a phase advance:
    $$
    \begin{align}
    \Delta\theta = \int (k(\mathbf{r}) - k)\,dz = \sigma\int V\,dz, \qquad \sigma = \frac{me}{\hbar^2 k} = \frac{2\pi m e \lambda}{h^2},
    \end{align}
    $$
    with relativistic $m$ and $\lambda$.
  - Check at 300 keV: $m = 1.587\,m_0$ and $\lambda = 0.0197$ Å give $\sigma \approx 0.65$ mrad/(V·Å). This matches the tabulated value.[^3]

![[Electron Plane Wave Beam.png]]
*The beam as a column of flat wavefronts; $\mathrm{Re}\,\psi$ oscillates while $|\psi|^2 = 1$.*

# Properties
- **Linearity (superposition).** The Schrödinger equation is linear, so sums of wave functions are wave functions. Probabilities are not additive: the cross term $2\,\mathrm{Re}(\psi_1\overline{\psi_2})$ is interference, and it is how phase becomes visible.
- **The helix is a graph, not a place.** Along one line, $x \mapsto \psi(x)$ drawn in $(x, \mathrm{Re}\,\psi, \mathrm{Im}\,\psi)$ is a helix. Its radius is $|\psi(x)|$. The particle is found on the $x$-axis (physical space) with density $\propto$ radius², never "on the helix". The beam is the region of physical space where $|\psi| \neq 0$; the helix shows $\psi$'s values along one line in it.
![[Complex Wave Packet Helix.png]]
- **Indeterminism.** $\psi$ gives only the probabilities of where the particle is found, not the outcome of an individual detection ([[Quantum Indeterminism]]).
- It is the wave side of [[Wave-Particle Duality]]: the particle is detected at one point, but the probability of where it is detected follows the wave.

# Questions
> [!question]- Why can't a detector measure the phase of $\psi$ directly, and how does an electron microscope see phase anyway?
> A detector records $|\psi|^2$, which is unchanged by $\psi \mapsto e^{i\alpha}\psi$; a pure phase object $e^{i\varphi(x)}$ has $|e^{i\varphi}|^2 = 1$ everywhere. Phase *differences* become visible through interference: after propagation (defocus) the scattered and unscattered parts add with a relative phase, and the cross term $2\,\mathrm{Re}(\psi_1\overline{\psi_2})$ depends on it. This is the basis of [[Phase Contrast Imaging]].

[^1]: [The Feynman Lectures on Physics, Vol. III, Ch. 3: Probability Amplitudes](https://www.feynmanlectures.caltech.edu/III_03.html)
[^2]: [Sigworth, Phase contrast, p. 4](zotero://open-pdf/library/items/PZX9RV5T?page=4)
[^3]: [Sigworth, Phase contrast, p. 2](zotero://open-pdf/library/items/PZX9RV5T?page=2)
