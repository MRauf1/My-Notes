---
tags:
  - computer_science
  - cryoEM
---

# Definition
> [!info] Energy Filter (Electron Microscopy)[^1]
> An **energy filter** is an electron-optical device in the microscope, between the projector lenses and the detector, that removes electrons which have lost energy in the specimen. A **magnetic prism** bends each electron by an amount that depends on its energy, spreading the beam into an energy spectrum. An **energy-selecting slit** passes only the zero-loss electrons (a window of a few to about 20 eV), and lenses then re-form the image. **Zero-loss filtering** thus removes inelastically scattered electrons *before* they reach the detector.

# Properties
- **It must be hardware, not image processing.** A detected electron carries no record of its energy, so inelastic electrons cannot be separated from the image afterwards.
- **Why remove them.** Inelastic electrons ([[Inelastic Scattering]]) have a different frequency from the unscattered wave, so they cannot interfere with it. They add a smooth background and shot noise but no phase contrast ([[Interference (Waves)]], [[Shot Noise]]). Removing them raises the contrast and SNR, and matters more for thicker ice.
- **Placement.** It can be *post-column*, behind the projector lenses (e.g. Gatan GIF, Thermo Fisher Selectris), or in-column.

[^1]: [Thermo Fisher, Selectris Applications Note](https://cryoem.jhmi.edu/wp-content/uploads/2022/07/Selectris_apps_note_v2_1.pdf); [Singer and Sigworth, 2020, p. 5](zotero://open-pdf/library/items/FKVQSKD6?page=5)
