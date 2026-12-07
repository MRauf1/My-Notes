---
tags:
  - computer_science
  - deep_learning
---

# Definition
> [!info] Diffusion Posterior Sampling[^1]
> Posterior sampling for an inverse problem $y = f(\theta_0) + \varepsilon$ with a pretrained [[Diffusion Model]] as the prior. The reverse diffusion needs the posterior score at every noise level,
> $$
> \begin{align}
> \nabla\log p_t(\theta_t \mid y) = \underbrace{\nabla\log p_t(\theta_t)}_{s_\phi} + \nabla\log p_t(y \mid \theta_t), \qquad p_t(y \mid \theta_t) = \int p(y \mid \theta_0)\,p(\theta_0 \mid \theta_t)\,d\theta_0 \approx p\big(y \mid \hat\theta_0(\theta_t)\big),
> \end{align}
> $$
> where $\hat\theta_0(\theta_t) = \mathbb{E}[\theta_0 \mid \theta_t]$ is the denoised guess from [[Tweedie's Formula]]. Each step is a reverse-diffusion step followed by a gradient step on $\|y - f(\hat\theta_0)\|^2$, with the gradient obtained by backpropagating through $f$ and the network.

The likelihood is known only at $t = 0$; at a noisy level it is an average over every clean $\theta_0$ the noisy one could have come from. The approximation moves the average inside the likelihood, an error bounded by a Jensen gap.

# Properties
- **An unadjusted chain.** The prior can be sampled but never evaluated, so no Metropolis test is possible; the sampler is close kin to annealed [[Unadjusted Langevin Algorithm|unadjusted Langevin]] dynamics (a blur schedule rather than a temperature).[^1]
- **Any differentiable forward model**: inpainting, super-resolution, deblurring, phase retrieval, Gaussian or Poisson noise; a differentiable simulator adds a learned prior's score to the physical gradient.[^1]
- **Never checked as a sampler.** The step size is tuned to $\zeta'/\|y - f(\hat\theta_0)\|$ because the derived $1/\sigma^2$ "yields poor results," and no test measures whether the samples' spread matches any posterior. With a Monte Carlo $f$, every likelihood gradient is itself an estimate.[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L19: Gradient-Based Sampling (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Chung, Kim, McCann, Klasky & Ye (2023), *Diffusion Posterior Sampling for General Noisy Inverse Problems*, ICLR.
