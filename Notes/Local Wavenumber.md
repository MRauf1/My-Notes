---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Local Wavenumber and Local Frequency[^1]
> For a wave written as $u = A(x, t)\cos\theta(x, t)$ or $\psi = A(x, t)\,e^{i\theta(x, t)}$, with a slowly varying envelope $A$ and a general phase function $\theta$, the **local wavenumber** and **local angular frequency** are
> $$
> \begin{align}
> k(x, t) = \frac{\partial\theta}{\partial x}, \qquad \omega(x, t) = -\frac{\partial\theta}{\partial t}.
> \end{align}
> $$
> For a [[Sinusoidal Wave]], $\theta = kx - \omega t + \theta_0$, both are constants. In general they vary in space and time. In $n$ dimensions the local wave vector is $\mathbf{k} = \nabla\theta$ ([[Wave Vector]]).

**Physical meaning.**
- **The phase as an integral.** $\theta(x) = \theta(x_0) + \int_{x_0}^x k(x')\,dx'$. A region of larger $k$ packs in more cycles, which is a phase advance.
- **Chirp example.** $\cos(\alpha x^2)$ has local wavenumber $k(x) = 2\alpha x$: the oscillations get tighter with $x$.
- **In a static medium the frequency stays fixed while $k$ varies.**
  - If the medium does not change in time, energy is conserved. For a quantum particle $E = \hbar\omega$, so $\omega$ is the same everywhere.
  - For an electron in an electrostatic potential $V(\mathbf{r})$, $k(\mathbf{r}) = \sqrt{2m(E + eV(\mathbf{r}))}/\hbar$ varies with position.
  - Integrating the excess $k(\mathbf{r}) - k$ along the beam gives the specimen's phase shift $\sigma\int V\,dz$ ([[Wave Function]], [[Weak Phase Approximation]]).

# Properties
- The definitions are meaningful (a well-defined "local" frequency) when $\theta$ varies much faster than $A$, i.e. many oscillations fit within the scale on which $A$ and $k$ change.
- In optics, $k(\mathbf{r}) = n(\mathbf{r})\,k_0$ for a refractive index $n$: the potential plays the role of a refractive index for electrons.

[^1]: [Instantaneous phase and frequency (Wikipedia)](https://en.wikipedia.org/wiki/Instantaneous_phase_and_frequency)
