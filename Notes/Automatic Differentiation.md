---
tags:
  - computer_science
  - numerical_analysis
---

# Definition
> [!info] Automatic Differentiation[^1]
> Computing derivatives of a program by applying the [[Multivariable Chain Rule|chain rule]] to its *trace*: the sequence of elementary operations $v_i = \varphi_i(v_{j \prec i})$ that the program actually executed, each of which knows its own local partial derivatives $\partial\varphi_i / \partial v_j$. The trace forms a computational graph (a DAG from inputs $\theta$ to outputs $y$), and the chain rule over this graph can be run in two orders:
> - [[Forward-Mode Automatic Differentiation|forward mode]]: from the inputs, pushing tangents $\dot v_i = \partial v_i / \partial\theta$ (Jacobian–vector products);
> - [[Reverse-Mode Automatic Differentiation|reverse mode]]: from the output, pulling back adjoints $\bar v_j = \partial y / \partial v_j$ (vector–Jacobian products).
>
> The result is exact to rounding, at a cost proportional to the program that ran.

AD is neither symbolic differentiation (exact but the expression swells, and a program with loops and branches is not an expression) nor numerical differentiation (finite differences: two evaluations per parameter, truncation versus round-off error, and with noisy Monte Carlo simulations a difference of two noisy numbers divided by a small one).

**AD differentiates the program that ran.** At $\theta_0$ the program executes one trace (these branches, this many loop iterations), and AD returns that trace's derivative. This is the derivative of the program's function at $\theta_0$ when
1. every elementary operation is differentiable where it was evaluated (fails at kinks such as $|x|$ or $\max$, where AD silently returns a one-sided derivative, and at $\sqrt{x}$ for $x = 0$); and
2. the trace is locally constant: nearby $\theta$ take the same branches the same number of times (fails exactly on a branch boundary).

Both failure sets have measure zero in $\theta$, so for a deterministic function a generic $\theta_0$ is safe. The exception that is *not* measure zero is a loop run until convergence: AD differentiates the $K$-step map, not the fixed point. The repair is to differentiate the equation the loop solved ([[Adjoint State Method]]).

# Types
- [[Forward-Mode Automatic Differentiation]]
- [[Reverse-Mode Automatic Differentiation]]

# Properties
- **Tracing vs. source transformation.** A tracing tool runs the program, records what it did, and differentiates the record; control flow becomes data (masked, unrolled, or kept symbolic). PyTorch replays the record, while JAX and Dr.Jit compile it. A source-transformation tool reads the program and emits a second program computing its derivative, with the original's loops and branches (a loop becomes a reversed loop); examples are Enzyme (on LLVM IR) and SLANG.D (on a shading language).[^1]
- **Monte Carlo programs.** A Monte Carlo simulator is millions of small programs with per-sample branches and loop lengths. Tensor frameworks mask divergence or unroll the loop to the longest walk, and bounding a random walk to make its loop static introduces [[Zero-Density Bias (Importance Sampling)|zero-density bias]]. Compilers such as Dr.Jit keep loops symbolic and run each lane to its own trip count. A compiler changes the derivative's cost, not what is computed.[^1]
- **What a derivative program must be told.**[^2] Where the integral is (a variable of integration as a type, not a loop), where the jump is (the condition $\psi(x,\theta) = 0$, not a branch already taken), and which coordinates to use. General AD frameworks are told none of the three. Languages with integrals as constructs emit the boundary term as a rewrite ([[Delta Elimination]]); Slang.D instead makes the derivative a typed, composable construct with user-written custom derivatives. No system knows the sampling density $p$.
- **Exact for the program, not for its expectation.** For a Monte Carlo estimator, AD gives the [[Pathwise Derivative Estimator|pathwise derivative]]. This can be silently wrong about the derivative of the expected value, because that expectation also depends on traces the program did not run ([[Interchange of Differentiation and Expectation]]).[^1]

[^1]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L05: Differentiation Machinery (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
[^2]: [CS 598 Differentiable and Inverse Monte Carlo Methods, L10: Systems and Compilers for Differentiable Simulation (Shuang Zhao, UIUC, Fall 2026)](https://courses.shuangz.com/cs598_2026fa/)
