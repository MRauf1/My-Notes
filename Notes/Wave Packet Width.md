---
tags:
  - mathematics
  - partial_differential_equations
---

# Definition
> [!info] Wave Packet Width[^1]
> The **width** of a [[Wave Packet|wave packet]] measures the size of the region where its envelope $A(\mathbf{x}) \ge 0$ is appreciable. "Appreciable" is a choice, and there is no single definition. For a 1D envelope:
> - **Support width**: the length (Lebesgue measure) of $\{x : A(x) > 0\}$. It is natural for a box envelope, but infinite for any envelope that is never exactly zero, such as a Gaussian.
> - **Threshold width**: the length of $\{x : A(x) \ge c\,\max A\}$ for a fixed fraction $c$. Examples are the **full width at half maximum** (FWHM, $c = \tfrac12$, usually applied to the intensity $A^2$) and the $1/e$ or $e^{-1/2}$ widths.
> - **RMS width**: treat the normalized intensity $p(x) = A(x)^2 / \int A^2$ as a [[Probability Density Function|pdf]] and take its [[Standard Deviation|standard deviation]]:
> $$
> \begin{align}
> \bar x = \int x\,p(x)\,dx, \qquad \sigma_x = \Big(\int (x - \bar x)^2\,p(x)\,dx\Big)^{1/2}.
> \end{align}
> $$

The width is a *length*. It does not depend on the height of $A$: scaling $A \mapsto cA$ changes none of the three widths.

- **The area under the envelope, $\int A$, is not a width**, because it scales with the height.
- **Example.** The Gaussian envelope $A(x) = e^{-x^2/2s^2}$ has:

  | Definition | Width |
  |---|---|
  | support | $\infty$ |
  | $e^{-1/2}$ threshold | $2s$ |
  | FWHM of $A^2$ | $2s\sqrt{\ln 2} \approx 1.67s$ |
  | RMS | $\sigma_x = s/\sqrt2$, since $A^2 \propto e^{-x^2/s^2}$ is $\mathcal{N}(0, s^2/2)$ |

# Types
- **Higher dimensions.** For an envelope $A(\mathbf{x})$ on $\mathbb{R}^n$:
  - support and threshold widths become the *volume* (Lebesgue measure, [[Lebesgue Measure]]) of the corresponding set;
  - the RMS width becomes the [[Covariance Matrix|covariance matrix]] $\Sigma$ of $p(\mathbf{x}) \propto A(\mathbf{x})^2$. The square roots of its eigenvalues are the widths along its principal axes: an ellipsoid of widths.
  - A microscope beam is narrow across ($x, y$; about $1$ µm) and long along the axis $z$.

# Properties
- The RMS width is the one used in the uncertainty principle: $\sigma_x\,\sigma_k \ge \tfrac12$ ([[Wave Packet]], [[Heisenberg Uncertainty Principle]]).
- All three definitions agree up to a constant factor for a fixed envelope shape, so scaling arguments ("the beam is $10^4$ Å wide") do not depend on the choice.

[^1]: [Full width at half maximum (Wikipedia)](https://en.wikipedia.org/wiki/Full_width_at_half_maximum)
