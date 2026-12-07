---
tags:
  - computer_science
  - cryoEM
---

# Definition
> [!info] Cryo-EM Noise Model[^1]
> At the level of individual movie frames, the dominant noise is **shot noise**, which is [[Poisson Distribution|Poisson]]. After frames are averaged into micrographs, the noise is modelled as **Gaussian**, with a non-white but **radially symmetric** power spectrum. Its spectral shape comes from inelastic scattering, ice-thickness variation and the PSF. The spectrum is estimated during reconstruction, or from micrograph regions without particles.

**How electron counts connect to the phase.**
1. **Intensity is proportional to a probability density** ([[Wave Function]]). The image-plane intensity $I(\mathbf{x}) = |\psi_{\text{img}}(\mathbf{x})|^2$ is normalized so that $I = 1$ with no specimen. It is the ratio of the landing pdf to the specimen-free (uniform) landing pdf: over an illuminated field of area $F$, $p(\mathbf{x}) = I(\mathbf{x})/F$. So $I$ averages to 1 over the field rather than integrating to 1. Equivalently, the landing points form a Poisson point process with intensity function $\lambda(\mathbf{x}) = D\,I(\mathbf{x})$ electrons per Å² ([[Poisson Process]]). This is the one quantum-mechanical fact the image model needs.[^2]
2. **Counts are Poisson** ([[Shot Noise]]). At cryo-EM beam currents the electrons pass through the column essentially one at a time, so their landings are independent *(outside the Zotero sources; standard, e.g. Reimer & Kohl)*. The number emitted in an exposure is Poisson, and assigning each electron to a pixel with probability $\propto I$ is a Poisson thinning. So the counts in pixel $p$ (area $A$, dose $D$ in $e^-/\text{Å}^2$) are
   $$
   \begin{align}
   N_p \sim \mathrm{Poisson}\big(D A\, I(p)\big), \qquad \mathbb{E}N_p = DA\,I(p), \qquad \frac{\mathrm{sd}(N_p)}{\mathbb{E}N_p} = \frac{1}{\sqrt{DA\,I(p)}}.
   \end{align}
   $$
   Here $N_p/(DA)$ is an unbiased estimator of the intensity, with relative noise $1/\sqrt{DA}$, which is about 16% at $40\ e^-/\text{Å}^2$ and $1\ \text{Å}^2$ pixels.
3. **The phase reaches the intensity only through interference.** In focus, $|1 + i\varphi|^2 = 1 + O(\varphi^2)$, so the phase is invisible ([[Weak Phase Approximation]]). After defocus, the scattered and unscattered waves interfere and $I \approx 1 + 2\,(h * \varphi)$, where $h$ is the PSF whose Fourier transform is the [[Contrast Transfer Function]]. The *contrast* $I - 1$ is therefore linear in the phase, and the counts measure it with Poisson noise.

# Properties
- **SNR** is usually well below $0$ dB and can be as low as $-20$ dB, i.e. noise power $100\times$ the signal power. Two causes: low dose, to limit [[Radiation Damage]], and low contrast, since there is no heavy-metal stain.
- All current algorithms rely, explicitly or implicitly, on the Gaussian assumption ([[Cryo-EM Maximum Likelihood Reconstruction]]).
- At this SNR, alignment, detection and clustering all become hard ([[Multi-Reference Alignment]], [[Particle Picking]]).

[^1]: [Bendory et al., 2020, p. 5](zotero://open-pdf/library/items/N4ZIHINK?page=5&annotation=CER5BGEN)
[^2]: [Sigworth, Phase contrast, p. 4](zotero://open-pdf/library/items/PZX9RV5T?page=4)
