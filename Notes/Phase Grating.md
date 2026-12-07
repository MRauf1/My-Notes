---
tags:
  - computer_science
  - cryoEM
---

# Definition
> [!info] Phase Grating[^1]
> A **phase grating** is a thin object that multiplies a wave by a periodic, pure phase factor without changing its amplitude. The sinusoidal grating of spacing $d$, depth $\varepsilon$ and orientation $\hat{\mathbf{n}}$ (in the transverse plane) has
> $$
> \begin{align}
> \varphi(\mathbf{r}_\perp) = \varepsilon\cos(\mathbf{q}\cdot\mathbf{r}_\perp), \qquad \mathbf{q} = \frac{2\pi}{d}\hat{\mathbf{n}}, \qquad \psi_{\text{exit}} = e^{i\varphi(\mathbf{r}_\perp)}\,\psi_{\text{in}},
> \end{align}
> $$
> where $\mathbf{r}_\perp = (x, y)$. Exactly (Jacobi–Anger expansion), it splits an incident plane wave $e^{ikz}$ into diffraction orders:
> $$
> \begin{align}
> e^{ikz}e^{i\varepsilon\cos(\mathbf{q}\cdot\mathbf{r}_\perp)} = \sum_{n=-\infty}^{\infty} i^n J_n(\varepsilon)\,e^{i(kz + n\,\mathbf{q}\cdot\mathbf{r}_\perp)},
> \end{align}
> $$
> with Bessel functions $J_n$. Order $n$ leaves at angle $\sin\alpha_n = n\lambda/d$.

**Weak grating ($\varepsilon \ll 1$).** Here $J_0 \approx 1$, $J_{\pm1} \approx \pm\varepsilon/2$, and higher orders are $O(\varepsilon^2)$, so
$$
\begin{align}
e^{ikz}\big(1 + i\varepsilon\cos(\mathbf{q}\cdot\mathbf{r}_\perp)\big) = e^{ikz} + \frac{i\varepsilon}{2}\Big(e^{i(kz + \mathbf{q}\cdot\mathbf{r}_\perp)} + e^{i(kz - \mathbf{q}\cdot\mathbf{r}_\perp)}\Big).
\end{align}
$$
This is the unscattered wave plus two weak plane waves tilted by $\pm\alpha$ toward $\pm\hat{\mathbf{n}}$, with $\sin\alpha = \lambda/d$ and transverse wavenumber $|\mathbf{q}| = 2\pi/d$ ([[Plane Wave]], [[Wave Vector]]).
- These are **three components of one wave**, not three separate waves or electrons. They overlap everywhere below the grating.
- The scattered amplitude is $i\varepsilon/2$: it is in **quadrature** with the unscattered wave, because of the factor $i$ ([[Weak Phase Approximation]]).
- $\varepsilon$ is the depth of the phase modulation, which sets the *scattered* amplitude. The total amplitude $|\psi_{\text{exit}}| = 1$ is unchanged.

**The specimen as a sum of phase gratings.** A cryo-EM specimen's projected phase $\varphi(x, y) = \sigma\int V\,dz$ is, by the 2D spatial [[Fourier Transform]], a superposition of sinusoidal phase gratings, one per spatial frequency $\mathbf{q}$ in every direction of the $(x, y)$ plane:
$$
\begin{align}
\varphi(\mathbf{r}_\perp) = \int \hat\varphi(\mathbf{q})\,e^{i\mathbf{q}\cdot\mathbf{r}_\perp}\,\frac{d\mathbf{q}}{(2\pi)^2}, \qquad \psi_{\text{exit}} \approx e^{ikz}\Big(1 + i\int\hat\varphi(\mathbf{q})\,e^{i\mathbf{q}\cdot\mathbf{r}_\perp}\,\frac{d\mathbf{q}}{(2\pi)^2}\Big).
\end{align}
$$
To first order the exit wave is the unscattered wave plus a **continuum** of weak tilted plane waves, one per $\mathbf{q}$. Fine detail (small $d$, large $|\mathbf{q}|$) scatters at large angles.

# Properties
- **No intensity change at the exit plane, to all orders.** $|e^{i\varphi}|^2 = 1$. The first-order cross term vanishes by quadrature. At second order, the scattered intensities $2\,(\varepsilon/2)^2$ are offset exactly by the weakened unscattered order, $J_0(\varepsilon)^2 \approx 1 - \varepsilon^2/2$. Contrast appears only after propagation (defocus), when the tilted orders fall behind the straight one.
- **Propagation below the exit plane.** Each order is a plane wave with the same $|\mathbf{k}|$, so a tilted order has $k_z = \sqrt{k^2 - (2\pi/d)^2} \approx k - \pi\lambda/d^2$. Hence $\psi(x, z) \approx e^{ikz}\big[1 + i\varepsilon\cos(2\pi x/d)\,e^{-i\pi\lambda z/d^2}\big]$, and $|\psi|^2 \approx 1 + 2\varepsilon\cos(2\pi x/d)\sin(\pi\lambda z/d^2)$. The orders $\pm\mathbf{q}$ do not cancel: they are different directions, and $e^{iqx} + e^{-iqx} = 2\cos qx$. For a general real $\varphi$ they are conjugates, $\hat\varphi(-\mathbf{q}) = \overline{\hat\varphi(\mathbf{q})}$. For a general specimen, component $\mathbf{q}$ (in cycles/Å) gets the Fresnel factor $e^{-i\pi\lambda z|\mathbf{q}|^2}$.
- **Fringes reproduce the grating.** Each scattered order interferes with the unscattered wave into fringes of spacing $\lambda/\sin\alpha = d$ ([[Interference (Waves)]]). Because of the quadrature, their first-order contrast is zero at the exit plane, and defocus is needed to make them visible ([[Phase Contrast Imaging]]).
- **Linearity per spatial frequency.** To first order, each scattered wave interferes only with the unscattered wave. Scattered–scattered cross terms are $O(\varepsilon^2)$. So each $\mathbf{q}$ is transferred to the image independently, which is why the [[Contrast Transfer Function]] is a function of $\mathbf{q}$ alone.
- Measuring the scattered intensity at large distance (or in the back focal plane) gives spots at $\pm\mathbf{q}$ with probability about $(\varepsilon/2)^2$ each. Each electron is found going straight with probability about $1 - \varepsilon^2/2$.

[^1]: [Sigworth, Phase contrast, p. 4](zotero://open-pdf/library/items/PZX9RV5T?page=4)
