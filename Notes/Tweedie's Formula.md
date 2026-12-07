---
tags:
  - statistics
  - mathematical_statistics
---

# Definition
> [!abstract] Theorem (Tweedie's Formula)[^1][^2]
> If $x_t = a_t x_0 + s_t\varepsilon$ with $\varepsilon \sim \mathcal{N}(0, I)$ independent of $x_0$, and $p_t$ is the marginal density of $x_t$, then
> $$
> \begin{align}
> \mathbb{E}[x_0 \mid x_t] = \frac{x_t + s_t^2\,\nabla\log p_t(x_t)}{a_t}.
> \end{align}
> $$
> In the variance-preserving diffusion convention $a_t = \sqrt{\bar\alpha_t}$, $s_t^2 = 1 - \bar\alpha_t$: $\hat x_0 = \big(x_t + (1 - \bar\alpha_t)\nabla\log p_t(x_t)\big)/\sqrt{\bar\alpha_t}$.

The score of the noised density *is* a denoiser: the posterior mean of the clean signal is the noisy observation moved along the score. This is why a [[Diffusion Model]] trained to predict the added noise has learned the score.

**Proof.** Let $\mu = a_t x_0$, so $x_t \mid \mu \sim \mathcal{N}(\mu, s_t^2 I)$ and $p_t(x) = \int\varphi_{s_t}(x - \mu)\,dP(\mu)$ with $\varphi_s$ the Gaussian density. Since $\nabla_x\varphi_s(x - \mu) = -\frac{x - \mu}{s^2}\varphi_s(x - \mu)$,
$$
\begin{align}
\nabla p_t(x) = -\frac{1}{s_t^2}\int(x - \mu)\,\varphi_{s_t}(x - \mu)\,dP(\mu) = -\frac{p_t(x)}{s_t^2}\big(x - \mathbb{E}[\mu \mid x_t = x]\big),
\end{align}
$$
so $\mathbb{E}[\mu \mid x_t] = x_t + s_t^2\nabla\log p_t(x_t)$; divide by $a_t$.

# Properties
- Needs only the *marginal* $p_t$, not the prior on $x_0$: the basis of empirical Bayes (Robbins, Efron).[^2]
- **Denoising score matching.** Minimizing $\mathbb{E}\|D(x_t) - x_0\|^2$ over denoisers gives $D^\star = \mathbb{E}[x_0 \mid x_t]$, and by the formula this determines $\nabla\log p_t$; equivalently, predicting $\varepsilon$ gives $\nabla\log p_t = -\mathbb{E}[\varepsilon \mid x_t]/s_t$.[^2]
- Used in [[Diffusion Posterior Sampling]] to evaluate the likelihood at the denoised guess $\hat x_0(x_t)$.[^1]

# Questions
> [!question]- Why does $\mathbb{E}[x_0 \mid x_t]$ depend on the unknown prior of $x_0$ only through the marginal score $\nabla\log p_t$?
> Because the noise is Gaussian, its density's gradient is linear in $x - \mu$: $\nabla_x\varphi(x - \mu) = -\frac{x - \mu}{s^2}\varphi(x - \mu)$. Integrating against the prior turns $\nabla p_t$ into $-\frac{1}{s^2}(x - \mathbb{E}[\mu \mid x])\,p_t(x)$, so the posterior mean is an affine function of the score. Any information about the prior that matters for the posterior mean is already encoded in how $p_t$ varies. The argument uses the Gaussian (more generally, exponential-family) form of the noise; for other noise models the posterior mean is not a function of the marginal score alone.

> [!question]- Application: Track B trains a diffusion model in a fixed Laplacian eigenbasis. If the coefficients $x_0 \in \mathbb{R}^K$ have a Gaussian prior $\mathcal{N}(0, \Lambda)$ with $\Lambda$ diagonal in that basis, what is the optimal denoiser at noise level $(a_t, s_t)$?
> The marginal is $x_t \sim \mathcal{N}(0, a_t^2\Lambda + s_t^2 I)$, so $\nabla\log p_t(x) = -(a_t^2\Lambda + s_t^2 I)^{-1}x$. Tweedie gives $\mathbb{E}[x_0 \mid x_t] = \frac1{a_t}\big(I - s_t^2(a_t^2\Lambda + s_t^2 I)^{-1}\big)x_t = a_t\Lambda(a_t^2\Lambda + s_t^2 I)^{-1}x_t$, i.e. each mode is shrunk by the Wiener factor $\frac{a_t\lambda_k}{a_t^2\lambda_k + s_t^2}$. The denoiser is diagonal in the basis, so it commutes with the basis operator and needs no off-diagonal couplings; non-Gaussian priors (e.g. phase fields) are what force a learned, non-diagonal denoiser.

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L19: Gradient-Based Sampling (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: Efron (2011), *Tweedie's Formula and Selection Bias*, JASA 106(496). Added from general knowledge.
