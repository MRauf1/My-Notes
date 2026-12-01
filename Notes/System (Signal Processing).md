---
tags:
  - mathematics
  - signal_processing
  - computer_vision
---

# Definition
> [!info] System (Signal Processing)[^1][^2]
> A process/function $f$ that transforms an input [[Signal (Signal Processing)|signal]] $\ell_{\text{in}}$ into an output signal:
> $$
> \begin{align}
> \ell_{\text{out}} = f(\ell_{\text{in}})
> \end{align}
> $$
> Equivalently, with input signal $x$ and output signal $y$, $y = g(x)$. The system acts on the *entire* signal, not on one value at a time.

![[Hierarchy of Systems.png]]

# Types
- [[Linear System (Signal Processing)|Linear system]]
- [[Shift-Invariant System|Linear translation invariant (LTI) system]]

# Properties
- Nested hierarchy: all functions $\supset$ differentiable $\supset$ linear $\supset$ LTI.
- Not to be confused with the C library function [[System (Function)]].

[^1]: [MIT Vision Book - Linear Image Filtering](https://visionbook.mit.edu/linear_image_filtering.html)
[^2]: [Digital Signals Theory - Preliminaries](https://brianmcfee.net/dstbook-site/content/ch01-signals/Preliminaries.html)
