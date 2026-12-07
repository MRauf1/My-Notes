---
tags:
  - computer_science
  - cryoEM
---

# Definition
> [!info] Weak Phase Approximation[^1]
> If the specimen's [[Phase Shift|phase shift]] $\varphi(x, y) = \sigma\int V\,dz$ is small ($|\varphi| \ll 1$), the exit wave is linearized by the first two terms of the Taylor series of the [[Complex Exponential Function|exponential]]:
> $$
> \begin{align}
> \Psi(x, y, 0^+) = e^{i\varphi(x,y)} \approx 1 + i\varphi(x, y).
> \end{align}
> $$
> The specimen leaves the incident wave ($1$) unchanged to first order and adds a weak scattered wave $i\varphi$. The factor $i = e^{i\pi/2}$ means this wave is advanced by $90°$ relative to the incident wave.

**Why exactly $90°$ (quadrature).** A pure phase shift rotates the arrow $1$ by a small angle $\varphi$ along the unit circle. A small rotation moves the tip along the *tangent*, and the tangent is perpendicular to the radius. So the change $i\varphi$ is perpendicular to the unscattered arrow. Any absorption would add a component *along* the arrow (shrinking it); that is the small amplitude-contrast part ([[Amplitude Contrast]]).
- **Two angles.** $\varphi$ is how far the *total* arrow turns. The *scattered* wave is the difference $e^{i\varphi} - 1 = 2\sin(\varphi/2)\,e^{i(\pi/2 + \varphi/2)}$. Its length is $\approx\varphi$, and its angle to the unscattered wave is $\pi/2 + \varphi/2 \to \pi/2$. So $\varphi$ sets the scattered wave's size, and the geometry of rotation sets its direction.
![[Weak Phase Quadrature.png]]

**The specimen as phase gratings.** By the 2D spatial Fourier transform, $\varphi(x, y)$ is a superposition of sinusoidal [[Phase Grating|phase gratings]]. So $1 + i\varphi$ is the unscattered wave plus a continuum of weak tilted plane waves, one per spatial frequency $\mathbf{q}$ (in every direction of the $(x, y)$ plane), all in quadrature with the unscattered wave. To first order they interfere only with the unscattered wave, since scattered–scattered terms are $O(\varphi^2)$, so each $\mathbf{q}$ is imaged independently.

**Is a real particle weak?**
- **Only the phase relative to ice matters.** Uniform ice multiplies the exit wave by a constant $e^{i\varphi_{\text{ice}}}$. A constant phase factor drops out of every intensity $|\psi|^2$, so the expansion is taken about the mean phase. This is why the model uses the potential *relative to ice*.
- **Size of the phase.** With $\sigma = 0.65$ mrad/(V·Å) at 300 keV and a protein–ice contrast of $7.5 - 5 = 2.5$ V ([[Cryo-EM Specimen]]), a central chord through the particle gives:

  | Chord | $\Delta\varphi$ |
  |---|---|
  | 200 Å | $0.33$ rad |
  | 500 Å | $0.81$ rad |

- **Validity test.** The first dropped term over the kept term is $\big|\tfrac{\varphi^2}{2}\big| / |\varphi| = |\varphi|/2$.
  - 200 Å chord: about 16%, which is marginal. The average chord of a sphere is $\tfrac23 D$, giving about 11%.
  - 500 Å chord: about 41%, which is invalid at the centre.
  - So a phase "below 1" is not enough. It is $|\varphi|/2$ that must be small. For one atom ($<1$ mrad) the approximation is excellent.
- **Where the error sits in frequency.** The large phase belongs to the particle's low-resolution blob. High-resolution detail is carried by far smaller phase modulations, because neighbouring atoms partly average out. So the quadratic error mostly corrupts low frequencies, and the high-resolution information sits nearer the linear regime.
- **Error vs. noise.** At SNR $\approx 0.01$ the signal amplitude is about $0.1\times$ the noise amplitude, so a 16% model error is about 1.6% of the noise in one image. But that error is a *bias*: it is the same in every image. Noise falls like $1/\sqrt N$, so after about $10^4$ particles the bias dominates (see [[Cryo-EM Forward Model]], "modelling error is bias").

# Properties
- **One diffracted pair per spatial frequency.** For a sinusoidal phase grating $\varphi(x) = \varepsilon\cos(2\pi x/d)$, the term $i\varphi$ is two plane waves of amplitude $i\varepsilon/2$ travelling at angles $\pm\theta$ with $\sin\theta = \lambda/d$ ([[Plane Wave]], [[Diffraction]]). By Fourier decomposition this covers any specimen, one spatial frequency at a time ([[Spatial Frequency]]).
- **No contrast at the specimen**: $|1 + i\varphi|^2 = 1 + \varphi^2$, with no first-order term. Contrast appears only after propagation or defocus ([[Phase Contrast Imaging]]).
  - *Arrow picture.* In the complex plane the scattered arrow $i\varphi$ is perpendicular to the unscattered arrow $1$, so it changes the length only at second order. Defocus rotates the scattered arrow relative to the unscattered one. A further $90°$ turn makes it parallel, giving $1 - \varphi$ and $|1 - \varphi|^2 \approx 1 - 2\varphi$. In general the contrast $I - 1$ lies between $0$ and $\pm 2\varphi$, and the [[Contrast Transfer Function]] is the fraction that survives at each spatial frequency.
- **It makes image formation linear in the potential**, which is what makes the [[Contrast Transfer Function]] a filter and reconstruction a linear inverse problem given the poses ([[Tomographic Reconstruction]]).
- It fails for thick or heavy specimens, where $\varphi$ is not small or electrons scatter more than once ([[Projection Approximation]]).
- It is approximations A3–A4 of the [[Cryo-EM Forward Model]], which also discusses why the approximation is made and when its bias matters.

# Questions
> [!question]- Derive the CTF of a sinusoidal phase grating at distance $z$ below the specimen.
> Take $\varphi(x) = \varepsilon\cos(2\pi x/d)$ and incident wave $e^{ikz}$. The diffracted waves travel at $\pm\theta$, so their phase along $z$ grows as $kz\cos\theta$:
> $$
> \begin{align}
> \Psi(x, z) = e^{ikz}\big(1 + i\varphi(x)\,e^{ikz(\cos\theta - 1)}\big).
> \end{align}
> $$
> Drop the unit-modulus factor $e^{ikz}$. The imaginary part is $O(\varepsilon)$, so its square is negligible, and the real part is $1 - \varphi\sin[kz(\cos\theta - 1)]$. So
> $$
> \begin{align}
> |\Psi|^2 \approx 1 - 2\varphi(x)\sin[kz(\cos\theta - 1)].
> \end{align}
> $$
> With $\cos\theta - 1 \approx -\theta^2/2 \approx -\lambda^2/(2d^2)$ and $k = 2\pi/\lambda$, the argument is $-\pi z\lambda/d^2$, giving $|\Psi|^2 \approx 1 + 2\varphi(x)\sin(\pi z\lambda/d^2)$. The CTF is $\sin(\pi z\lambda/d^2)$.

> [!question]- Why may the $\varphi^2$ terms be dropped, and what does the approximation assume physically?
> They are $O(\varepsilon^2)$ while the signal is $O(\varepsilon)$, and $\varepsilon$ is of order milliradians per atom, so they are smaller by roughly a factor $10^{3}$. Physically, each electron scatters at most once and weakly (single, kinematic scattering), so the scattered wave is small next to the unscattered one. This fails for thick ice or dense, heavy-atom regions.

[^1]: [Sigworth, p. 4](zotero://open-pdf/library/items/PZX9RV5T?page=4&annotation=JLHI7RV6)
