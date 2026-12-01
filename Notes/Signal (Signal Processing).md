---
tags:
  - mathematics
  - signal_processing
  - computer_vision
---

# Definition
> [!info] Signal (Signal Processing)[^1][^2]
> A measurement of some physical quantity (light, sound, height, temperature, etc.) as a function of another independent quantity (time, space, wavelength, etc.). By convention, parentheses denote continuous variables and brackets denote discrete ones:
> - **Continuous signal**: $\ell(t)$ with $t \in \mathbb{R}$.
> - **Discrete signal**: a sequence $\ell[n]$ with $n \in \mathbb{Z}$, obtained from a continuous signal by [[Sampling (Signal Processing)|sampling]].
>
> A signal indexed by time is a **time-domain** signal. A signal indexed by several coordinates, such as a grayscale image (horizontal and vertical position $\mapsto$ brightness), is a signal over multiple input coordinates.

At a high level, a signal is a way of conveying information; there is no concise technical definition beyond "a function of an independent variable".[^2]

Most signals in nature are infinite continuous signals; once introduced into a computer they are sampled into a finite sequence of numbers (a discrete signal).

# Types
- **Infinite length**: extends over the entire support, $\ell[n]$ for $n \in (-\infty, \infty)$.
- **Finite length**: non-zero only on a finite interval $S$, i.e. $\ell[n] = 0$ for $n \notin S$.
- **Periodic**: there exists $N$ such that $\ell[n] = \ell[n + kN]$ for all $n$ and $k$ (discrete analogue of a [[Periodic Function]]); a periodic signal is an infinite length signal.
- **Finite energy** vs. **infinite energy**, according to its [[Signal Energy]].

# Properties
- A grayscale image is a 2D discrete signal $\ell[n, m]$, $n \in [0, N-1]$, $m \in [0, M-1]$ indexing the horizontal and vertical dimensions ([[Image Coordinate System]]), with each value the intensity at that location; a color image has three such channels.
- When analytical derivations are easier in the continuous domain (e.g. image gradients), images are written $\ell(x, y)$ and video sequences $\ell(x, y, t)$, and the result is then approximated in the discrete domain.
- The mean value of a signal is its [[DC Value]].
- Two signals of length $N$ can be compared with the (normalized) squared [[Euclidean Distance]]
$$
\begin{align}
D^2 = \frac{1}{N} \sum_{n=0}^{N-1} \left| \ell_1[n] - \ell_2[n] \right|^2
\end{align}
$$
  This is a poor metric for comparing the *content* of two images; better metrics (often L2 in a learned representation space rather than pixel space) are an active research area.
- Signals are transformed by a [[System (Signal Processing)|system]].
- Not to be confused with [[Signal (Computing)]].
- **Conventions (McFee)**:[^2]
  - Time $t$ is real-valued, in seconds, starting from $0$; discrete indices $n, m, k$ are integers starting from $0$, so a length-$N$ sequence has indices $0, \dots, N-1$.
  - Signals are $0$ before recording starts (causal convention):
$$
\begin{align}
t < 0 \implies x(t) = 0, \qquad n < 0 \implies x[n] = 0.
\end{align}
$$
  - $x$ (and $x(t)$) denotes the input and $y$ the output; the name $x$ alone refers to the entire signal, not one value.
  - Multiplication is written $\cdot$, reserving $*$ for [[Convolution]].
  - Angles $\theta, \phi$ are in radians ([[Angle Degree Radian Conversion]]); the [[Imaginary Unit]] is written $\mathrm{j}$, and complex numbers $z$ (or $w$).

[^1]: [MIT Vision Book - Linear Image Filtering](https://visionbook.mit.edu/linear_image_filtering.html)
[^2]: [Digital Signals Theory - Preliminaries](https://brianmcfee.net/dstbook-site/content/ch01-signals/Preliminaries.html)
