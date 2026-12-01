---
tags:
  - computer_science
  - computer_vision
---

# Definition

Giving [[Computer|computers]] the ability to [[Vision|see]].[^1]

> [!info] Computer Vision as an Inverse Problem[^2][^3]
> Computer vision describes the world seen in one or more images and reconstructs its properties (3D shape, illumination, color and reflectance distributions, motion) from them. It is the [[Inverse Problem]] of image formation: the forward models (how light reflects off surfaces, scatters in the atmosphere, refracts through lenses, and projects onto the image plane) come from physics (radiometry, optics, sensor design) and computer graphics, and vision inverts them. The images carry insufficient information to fully specify the solution, so it is disambiguated with physics-based models, probabilistic models, or machine learning from large sets of examples.

This is an interdisciplinary field involving [[Physics|physics]], [[Psychology|psychology]], [[Biology|biology]], [[Neuroscience|neuroscience]], [[Art|art]], and [[Computer Science|computer science]].

**Creator's interpretation: graphics and vision are inverse fields.** Computer graphics ([[Rendering]]) is the forward model of visual systems: scene parameters (geometry, materials, lights, camera) $\mapsto$ image. Computer vision is the backward model: image $\mapsto$ scene parameters. Writing the forward map as  = F(\theta)$, graphics evaluates $ and vision solves for $\theta$ given $. The inverse is not a function: $ is many-to-one (depth, scale, and lighting–albedo ambiguities), so the inversion is [[Well-Posed Problem|ill-posed]] and needs a prior or regularizer, as in [[Inverse Problem (Analysis by Synthesis)|analysis by synthesis]], which inverts a (differentiable) renderer by repeated forward simulation.

# Properties
- **Why vision is hard**: it is an ill-posed inverse problem, and the visual world is far harder to model than, e.g., the vocal tract that produces speech. Humans perceive 3D structure with apparent ease, while algorithms remain error-prone ([[Moravec's Paradox]]).[^3]
- Approaches to formulating and solving vision problems: [[Computer Vision Problem-Solving Approaches]] (scientific, statistical, engineering, data-driven), validated by [[Three-Part Algorithm Validation]]. Marr's framework for framing them: [[Marr's Levels of Analysis]].
- Applications constrain the open-ended problems of vision: work back from the problem to suitable techniques rather than starting from a known technique.[^4]
- The field is modular: e.g. geometric image formation and 3D structure recovery can be studied without modeling reflectance and shading.[^5]
- **History** (Szeliski, Ch. 1):[^6]
  ![[Computer Vision Research Timeline.png]]
  - 1970s: vision thought to be an easy step toward reasoning (Minsky's 1966 summer project); generalized cylinders and pictorial structures; [[Intrinsic Image Decomposition|intrinsic images]] and Marr's \tfrac12569JNRXghklD sketch.
  - 1980s: image pyramids and wavelets; shape-from-X; edge detection; stereo, flow, shape-from-X, and edges unified as variational problems made well-posed by [[Regularization]], or equivalently as Markov random fields ([[Inverse Problem]]).
  - 1990s: structure from motion (recognized as photogrammetric bundle adjustment); physics-based vision; graph-cut stereo; eigenfaces ([[Principal Component Analysis]]); image-based modeling and rendering joins vision and graphics.
  - 2000s: computational photography (stitching, light fields, HDR); feature-based recognition; efficient global optimization.
  - 2010s on: deep learning on large labeled datasets (ImageNet, COCO) and GPUs replaces Bayesian and global-optimization methods in recognition, denoising, and optical flow.

[^1]: https://visionbook.mit.edu/taxonomy.html
[^2]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=29&annotation=URHZDF8W)
[^3]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=29&annotation=MZQ6I7GQ); [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=31&annotation=CI86S79E)
[^4]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=34&annotation=FVWD2IDZ)
[^5]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=48&annotation=ACYVBC5Y)
[^6]: [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=37&annotation=29UVH573); [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=41&annotation=MDZKUNM5); [Computer Vision: Algorithms and Applications](zotero://open-pdf/library/items/4FZBQ7IZ?page=46&annotation=99Q2NYA5)
