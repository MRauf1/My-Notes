---
tags:
  - computer_science
  - monte_carlo_methods
---

# Definition
> [!info] Metropolis Light Transport[^1]
> Rendering by a [[Markov Chain Monte Carlo|Markov chain]] whose stationary density is proportional to a path's contribution. Veach & Guibas (1997) mutate whole light paths in [[Path Space|path space]]; **primary sample space** MLT (Kelemen et al. 2002) runs [[Metropolis-Hastings Algorithm|Metropolis–Hastings]] on the vector of random numbers $u \in [0,1)^n$ that a path tracer turns into a path with contribution $F(u)$, targeting $u \propto F$. It uses small Gaussian perturbations plus occasional fresh uniform draws (global moves) to reach disconnected islands of $F$. A pixel is $\int F\,du$; the normalization is estimated separately.

A forward-rendering use of MCMC: the target is an integrand, not a posterior. See [[Primary Sample Space]].

# Properties
- **Langevin Monte Carlo rendering** (Luan, Zhao, Bala & Gkioulekas 2020) replaces the small perturbation by [[Metropolis-Adjusted Langevin Algorithm|MALA]] with $\nabla\log F$ from differentiating the path tracer. It is preconditioned with Adam-style statistics: a diagonal $M$ from a running average of squared gradients and a running average of gradients as the drift. Adaptation from the chain's history breaks the Markov property, so it must diminish over time or be frozen once a gradient cache is full. In equal-time comparisons it beat full and Hessian preconditioning, which give better samples at higher cost.[^1]
- **Limits.** Where $F$ has no gradient (an edge, a gap) the chain is a random walk again; gradients near sharp features are large (clipped); the global move stays uniform.[^1]
- The same machinery samples boundary paths in differentiable rendering ([[Markov Chain Monte Carlo Boundary Sampling]]).

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L19: Gradient-Based Sampling (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/); Veach & Guibas (1997), *Metropolis Light Transport*, SIGGRAPH; Kelemen, Szirmay-Kalos, Antal & Csonka (2002), *A Simple and Robust Mutation Strategy for the Metropolis Light Transport Algorithm*, Computer Graphics Forum 21(3); Luan, Zhao, Bala & Gkioulekas (2020), *Langevin Monte Carlo Rendering with Gradient-Based Adaptation*, ACM TOG 39(4).
