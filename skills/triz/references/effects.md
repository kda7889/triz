# Offline function-to-effect index

Use at ARIZ steps 4.3–4.7 and 5.4. This original engineering index contains 32
mechanism cards. It supports a local search, not exhaustive coverage of science.
Each entry is a candidate mechanism, not a material specification or a validated
design. No network access is required to read or use the entries.

Start with a verb and target: move liquid, detect position, limit temperature.
Filter by available inputs, required output, scale, response time and environment.
For the shortlisted card, record an operating envelope, what must be measured,
an alternative explanation and a test that distinguishes them. Do not invent
numerical constants for an unspecified material.

## Mechanical action and transport

| ID | Function and mechanism | Necessary conditions / failure to check |
|---|---|---|
| E01 | Store force: elastic deformation | Stay within the material's applicable elastic range; fatigue, creep and hysteresis may matter. Measure force versus travel over cycles. |
| E02 | Resist relative motion: friction | Contact load and surfaces provide tangential resistance; wear and lubrication change it. Compare dry, contaminated and worn states. |
| E03 | Delay acceleration: inertia | Mass resists acceleration but also raises loads. Compare transient motion and stopping energy. |
| E04 | Return toward a reference: gravity | Orientation must be known; acceleration can change apparent loading. Test all permitted orientations. |
| E05 | Support or sort by density: buoyancy | Displaced-fluid weight opposes effective weight. Wetting, bubbles and temperature affect behaviour. |
| E06 | Move fluid: pressure gradient | A connected flow path and pressure source are required. Account for resistance, leakage and cavitation. |
| E07 | Draw liquid into narrow spaces: capillarity | Surface tension, contact angle and geometry matter. Contamination can reverse wetting; measure rise and flow rate. |
| E08 | Separate particles: settling or centrifugal acceleration | Density contrast and sufficient residence time are needed. Small particles, viscosity or turbulence may prevent separation. |

## Heat, state and material change

| ID | Function and mechanism | Necessary conditions / failure to check |
|---|---|---|
| E09 | Move heat through solids: conduction | Requires a temperature gradient and an ultimate sink. Contact resistance may dominate; measure source, interface and sink. |
| E10 | Carry heat with fluid: convection | Fluid must move and exchange heat elsewhere. Natural convection depends on orientation; blocked passages reduce it. |
| E11 | Exchange heat without contact: thermal radiation | Emissivity, temperature and view factor matter. A shiny finish may reduce emission; nearby hot surfaces reverse the benefit. |
| E12 | Buffer temperature: latent heat | Finite phase-change storage needs later regeneration. Test the second and subsequent cycles, not only a fresh sample. |
| E13 | Transport heat: evaporation and condensation | Vapor must reach a colder region and condensate must return. Dry-out, freezing and pressure limits matter. |
| E14 | Produce displacement: thermal expansion | Temperature-dependent dimensions can actuate or create stress. Check differential expansion and reversibility. |
| E15 | Pump heat: thermoelectric/Peltier action | Electrical input adds to heat rejected on the hot side. Check condensation and actual temperature difference. |
| E16 | Create a local material change: dissolution/precipitation | Solubility depends on composition and temperature. Check reversibility, residues and contamination before proposing a cycle. |

## Electrical and magnetic action

| ID | Function and mechanism | Necessary conditions / failure to check |
|---|---|---|
| E17 | Attract or deflect charged material: electrostatic force | Charge and field geometry must persist; humidity, leakage and discharge can defeat control. |
| E18 | Produce force: magnetic interaction | Field gradients or a defined conductor/field arrangement are required. Check saturation, distance and unwanted attraction. |
| E19 | Convert changing magnetic flux to voltage: induction | Relative change is necessary. Constant flux alone does not generate the intended induced voltage. |
| E20 | Brake conductive motion: eddy currents | Motion or changing field induces currents and dissipates heat. Braking weakens near zero speed. |
| E21 | Heat locally: electrical resistance | A current path is required. Current concentration, insulation and heat rejection determine limits. |
| E22 | Detect temperature: thermoelectric/Seebeck voltage | Dissimilar materials and reference-junction conditions matter. Compare with an independent temperature reference. |
| E23 | Detect magnetic position: Hall effect | A suitable field component and supply are required. Calibrate travel, offset, axis and saturation. |
| E24 | Convert mechanical change and electrical signal: piezoelectricity | Direct and converse effects depend on material and orientation. Leakage limits static sensing; check bandwidth and mounting. |

## Observation, selectivity and control

| ID | Function and mechanism | Necessary conditions / failure to check |
|---|---|---|
| E25 | Detect proximity: capacitance change | Electrode geometry and dielectric environment change the signal. Water, hands and cable parasitics may be confounders. |
| E26 | Detect composition or position: optical absorption/reflection | Wavelength, surface, optical path and background must suit the target. Test dirty and misaligned states. |
| E27 | Reveal a target: fluorescence | Excitation and emission bands must be separable. Background fluorescence and bleaching can mask the signal. |
| E28 | Measure distance: wave time of flight | Propagation speed and a detectable return are needed. Multipath, temperature and blind zones affect interpretation. |
| E29 | Select by size: porous filtering | Pore distribution and pressure drop matter. Fouling, bypass paths and deformation can defeat selectivity. |
| E30 | Pass gas while resisting liquid: hydrophobic pores | Entry pressure, wetting chemistry and contamination matter. Vapour transmission remains possible; this is not proof of cooling. |
| E31 | Balance concentration: diffusion | A gradient drives net transport; time grows with distance scale squared in simple diffusion. A passive process may be too slow. |
| E32 | Regulate output: negative feedback | A measurable output, actuator authority and stable loop are required. Delay, saturation and wrong sign can destabilise it. This is a control architecture, not a new physical effect. |

## Quantitative screening

Use only models whose assumptions match the task. Examples of initial screens:

- Steady heat path: `R_total <= allowed temperature rise / heat load`.
- Stored thermal energy: `Q = m c ΔT`; a phase transition may additionally store `m L`.
- Pressure force: `F = Δp A` for the stated effective area.
- Elastic spring: `F = k x` only within the model's applicable range.
- Electrical heating: `P = I²R` for the stated resistance and current conditions.

Unknown inputs mean an unevaluated screen. These relations do not replace
transient analysis, material data, calibration or compliance testing.

## Sources for further verification

The entries are original concise engineering descriptions. Fundamental mechanisms
are covered in OpenStax's openly licensed university physics textbooks:
[volume 1](https://openstax.org/details/books/university-physics-volume-1),
[volume 2](https://openstax.org/details/books/university-physics-volume-2),
[volume 3](https://openstax.org/details/books/university-physics-volume-3).
No textbook pages or figures are reproduced here. For the more application-sensitive
thermal, sensor and membrane mechanisms, the [advanced reference](advanced.md)
contains specific NASA and manufacturer sources and additional operating checks.
