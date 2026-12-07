---
tags:
  - computer_science
  - deep_learning
---

# Definition
> [!info] Gradient Checkpointing[^1]
> A method for reducing the memory needed by [[Backpropagation]] (Chen et al., 2016): during the forward pass the activations are stored only every $N$ layers, and during the backward pass the missing intermediate activations are recomputed from the nearest checkpoint.

# Properties
- Drastically reduces memory at the computational cost of performing the forward pass twice.
- Needed because training is memory-intensive: the parameters and the pre-activations of every hidden unit for every batch member must be kept for the backward pass.
- **Choosing the spacing.**[^2] For a loop of $K$ steps (states $u_k$) differentiated by [[Reverse-Mode Automatic Differentiation|reverse mode]], keep every $s$-th state and recompute each segment from its checkpoint during the reverse sweep. Then
$$
\begin{align}
\text{memory} = \underbrace{\frac{K}{s}}_{\text{checkpoints}} + \underbrace{s - 1}_{\text{one segment}}, \qquad \text{extra work} = K - \frac{K}{s} \ \text{forward steps},
\end{align}
$$
which is best at $s \approx \sqrt{K}$: memory $2\sqrt{K}$ for about one extra primal evaluation. Applied recursively, both memory and recomputation factor become $O(\log K)$. The gradient is unchanged; checkpointing only moves *when* a value exists.
- **Random walks.**[^2] A Monte Carlo walk can be replayed exactly from its random seed, so its checkpoint is one integer. This gives constant memory per walk, but reaching $u_k$ from the seed costs $k$ steps, so reversing a walk of length $K$ costs $O(K^2)$. Checkpoints trade between the two.
- Alternatives: [[Micro-Batching]], and reversible networks ([[Residual Flow]]), in which the previous layer's activations can be computed from the current layer's, so nothing needs to be cached.
- For light-transport walks, the structure of the estimator allows a forward replay instead of a backward sweep ([[Path Replay Backpropagation]]).

[^1]: [Prince, Ch. 7](zotero://select/library/items/T3V9WVXD)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
