---
tags:
  - computer_science
  - cryoEM
---

# Definition
> [!info] Transmission Electron Microscope (TEM)[^1]
> An instrument that images a thin specimen by sending a beam of fast electrons *through* it and forming a magnified image with magnetic lenses. From top to bottom, inside a vacuum column about 1 m tall:
> 1. **Electron gun.** A field-emission tip emits electrons from a tiny source, which makes the beam coherent.
> 2. **Accelerator.** 100–300 kV accelerates the electrons; at 300 kV, $\lambda = 0.0197$ Å ([[Wavelength]]).
> 3. **Condenser lenses and aperture.** They make the beam parallel over about a micrometre and set the dose rate. The result is the incoming plane wave ([[Plane Wave]]).
> 4. **Specimen.** A grid holding thin vitreous ice, kept at about $-180\,°$C on a cryo-stage that can tilt ([[Cryo-EM Specimen]], [[Vitrification]]).
> 5. **Objective lens.** The key lens: it re-creates one plane near the specimen as the first image. Its strength sets the focus and [[Defocus (Cryo-EM)|defocus]], and its aberrations set $C_s$ ([[Spherical Aberration]]).
> 6. **Back focal plane.** Here waves are sorted by direction (a Fourier plane). It holds the objective aperture, which blocks high-angle scattering, and optionally a phase plate.
> 7. **Intermediate and projector lenses.** They magnify further, to about $10^5\times$ in total.
> 8. **Energy filter** (optional). Removes inelastically scattered electrons ([[Energy Filter (Electron Microscopy)]]).
> 9. **Direct electron detector.** Counts single electrons per pixel and records a movie of frames ([[Shot Noise]]).

![[Cryo-EM Microscope Column.png]]

**Why each part matters for the forward model.**
- **Gun and condenser** fix the incoming wave: known energy, direction and uniform amplitude. The source's finite size and energy spread give the CTF envelope ([[CTF Envelope Function]]).
- **The specimen** imposes the phase shift ([[Weak Phase Approximation]]).
- **The objective lens and aperture** turn phase into intensity through defocus, and filter by scattering angle ([[Phase Contrast Imaging]], [[Contrast Transfer Function]]).
- **The detector** turns intensity into Poisson counts ([[Cryo-EM Noise Model]]).

# Properties
- **Lenses are magnetic coils, not glass.** The Lorentz force bends the electrons, and the focal length is set by the coil current, so focus is changed electrically. Rotationally symmetric magnetic lenses are always converging and always have positive spherical and chromatic aberration (Scherzer's theorem), so aberrations, not $\lambda$, limit resolution.
- **Vacuum is required** because electrons scatter strongly off gas molecules. This is one reason the hydrated specimen must be frozen.
- **About one electron at a time.** At about $40\ e^-/\text{Å}^2$ over a $(4000\ \text{Å})^2$ field in about 2 s, roughly $3 \times 10^8$ electrons per second cross a column they traverse in about 4 ns. So on average about one electron is in the column at any moment (my estimate), and the electrons do not interact.
- **Low-dose mode** focuses on a neighbouring area and exposes the target area only during the recording, to limit [[Radiation Damage]].

[^1]: [Singer and Sigworth, 2020, pp. 5–8](zotero://open-pdf/library/items/FKVQSKD6?page=5); [Sigworth, Phase contrast, pp. 7–9](zotero://open-pdf/library/items/PZX9RV5T?page=7)
