---
tags:
  - computer_science
  - computer_vision
---

# Definition
> [!info] Marr's Levels of Analysis[^1]
> An information-processing system (such as a visual system) can be described at three levels:
> 1. **Computational theory**: what is the goal of the computation (the task), and what constraints are known or can be brought to bear on the problem?
> 2. **Representations and algorithms**: how are the input, output, and intermediate information represented, and which algorithms compute the result?
> 3. **Hardware implementation**: how are the representations and algorithms realized physically (biological neurons, specialized silicon, GPUs)? Conversely, how do hardware constraints guide the choice of representation and algorithm?

The levels are loosely coupled: one computational theory admits many algorithms, and one algorithm many implementations. Understanding a system requires all three.

# Properties
- Introduced in Marr's *Vision* (1982), which summarized the 1970s philosophy of how vision works, including the \tfrac12569JNRXghklD sketch.[^1]
- Still a guide for framing vision problems today: state the task and constraints first, then choose representations and algorithms, then fit them to the hardware.[^1] The hardware level is again relevant with GPUs and many-core architectures.
- Marr's definition of [[Vision]]: knowing what is where by looking.
- In [[Computer Vision]] as an [[Inverse Problem]], the computational-theory level is the forward model plus the constraints (priors) that make the inversion well-posed.

[^1]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=39&annotation=CLGW8SCX); [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=39&annotation=V9D5QI6L)
