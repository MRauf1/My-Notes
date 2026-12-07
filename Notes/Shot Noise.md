---
tags:
  - physics
  - signal_processing
---

# Definition
> [!info] Shot Noise[^1]
> The randomness in a measured flux that comes from the flux being made of discrete, independent particles (electrons, photons). If particles arrive as a [[Poisson Process]] with mean rate $\mu$ per unit area, the count in a detector region of area $A$ is
> $$
> \begin{align}
> N \sim \mathrm{Poisson}(\mu A), \qquad \mathbb{E}N = \mathrm{Var}\,N = \mu A, \qquad \frac{\mathrm{sd}\,N}{\mathbb{E}N} = \frac{1}{\sqrt{\mu A}}.
> \end{align}
> $$
> It is present even with a perfect detector and a perfectly uniform beam.

**Why counts are random in an empty, uniform beam.** There are two independent sources of randomness. Neither is a defect of the instrument.
1. **When electrons are emitted.** The gun emits electrons at independent random times, so the total number $n$ sent during an exposure is Poisson.
2. **Where each one lands.** Each electron lands at a random point whose density is $|\psi|^2$ ([[Wave Function]], [[Quantum Indeterminism]]). A uniform beam makes every point equally likely, but each electron still lands at one point.

So, given $n$, a pixel that is a fraction $q$ of the field gets $\mathrm{Binomial}(n, q)$ electrons ([[Binomial Distribution]]). With $q$ small this is approximately Poisson ([[Binomial Distribution Poisson Approximation]]). With $n$ itself Poisson, it is exactly $\mathrm{Poisson}(\mathbb{E}n \cdot q)$ (Poisson thinning). "40 $e^-/\text{Å}^2$" is a *mean* rate, not a guaranteed count.

![[Electron Beam to Detector.gif]]
*Single electrons land at random pixels; at $40\ e^-/\text{Å}^2$ the counts follow Poisson(40), with relative fluctuation $\approx 0.16$.*

# Properties
- **The relative noise falls like $1/\sqrt{\text{dose}}$.** In cryo-EM, a dose of $40\ e^-/\text{Å}^2$ on $1\ \text{Å}^2$ pixels gives about $40 \pm 6.3$ counts, which is 16% relative noise. Seeing a contrast $c$ requires $c \gtrsim 1/\sqrt{DA}$.
- **Dose is the hard limit.** In cryo-EM, [[Radiation Damage]] caps the dose, so shot noise sets the per-image SNR ([[Cryo-EM Noise Model]]). Most electrons pass the specimen unscattered and contribute only shot noise.[^2]
- **Gaussian limit.** For large means, $\mathrm{Poisson}(\mu) \approx \mathcal{N}(\mu, \mu)$ ([[Central Limit Theorem]]). This is why summed movie frames are modelled with Gaussian noise.

[^1]: [Bendory et al., 2020, p. 5](zotero://open-pdf/library/items/N4ZIHINK?page=5&annotation=CER5BGEN)
[^2]: [Singer and Sigworth, 2020, p. 5](zotero://open-pdf/library/items/FKVQSKD6?page=5)
