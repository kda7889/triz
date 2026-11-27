# Advanced TRIZ: mechanisms and supporting tools

For the complete 40-step working route, including branch rules and the run record, use [ariz.md](ariz.md). This file supplies supplementary modelling advice, scientific mechanisms and development prompts.

## Small-people modelling: a bounded imagination tool

**SLP (smart/little people), also called ММЧ in Russian**, represents portions of matter as small actors to imagine local behaviour.

1. Draw the operating zone and groups carrying the useful and harmful interactions.
2. Show their present behaviour and the required behaviour. Which groups must hold, move, separate, join or change state?
3. Permit different groups to behave differently. Translate the picture into geometry, material properties, fields or timing.
4. Remove the imaginary actors. Name a real mechanism and its energy source.

If the solution still requires intention or impossible motion, it is unfinished. This is not a particle simulation, proof of feasibility, or a model of human incentives. It elaborates the resource mobilisation prompt in [canonical part 4](https://www.altshuller.ru/triz/ariz85v-4.asp).

## Scientific effects mini-catalog

These are original engineering prompts, not entries copied from a TRIZ effects database and not matrix recommendations. The links support the mechanisms; the proposed tests are practical suggestions. This compact selection is physical rather than a comprehensive physical, chemical and biological catalog.

Choose by the required function. Record input → physical interaction → useful output, then check scale, material compatibility, response time, environment, energy balance, reversibility and failure behaviour. Do not choose an effect solely because its name resembles a desired outcome.

| Required function / effect | When it may fit | Limits and first useful check |
|---|---|---|
| Conduct heat through a solid boundary / thermal conduction | A cooler surface is available outside a sealed enclosure; a conductive path can connect the source to it. | Interfaces and final heat rejection may dominate. Measure temperatures along the path at representative load. [NASA thermal control](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/) |
| Transfer heat to a remote sink / evaporation, condensation and capillary return in a heat pipe | A suitable working fluid, temperature range and condenser location are available. | Does not eliminate the sink. Check orientation and transport limits, including dry-out; test the worst mounting position. [NASA](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/) |
| Buffer a temporary heat peak / latent heat of phase change | Duty includes time to reject stored heat and restore the initial phase. | Finite capacity; continuous excess heat eventually saturates storage. Measure repeated cycles, not just the first cool start. [NASA](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/) |
| Pump heat with electrical control / Peltier effect | Local temperature control justifies electrical power and a hot-side heat exchanger. | Hot-side rejection equals pumped heat plus input power; check condensation and performance at actual temperature difference. [Laird thermoelectric handbook](https://lairdthermal.com/sites/default/files/fields/media.file.field_media_file/2025-01/Thermoelectric-Handbook-2025.pdf) |
| Sense temperature / Seebeck effect in a thermocouple | Small sensing junction and suitable materials can withstand the environment. | Measures a temperature-dependent voltage relative to reference conditions. Requires reference-junction compensation, correct wires and calibration. Compare against a known temperature while varying terminal temperature. [Analog Devices](https://www.analog.com/en/resources/design-notes/the-basics-of-thermocouples.html) |
| Detect changing force or pressure / direct piezoelectric effect | Vibration, impact or pressure fluctuations are the useful signal. | Charge leakage limits static measurements; mounting and bandwidth matter. Apply a sustained load as well as pulses to expose decay. [PCB Piezotronics](https://www.pcb.com/resources/technical-information/introduction-to-pressure-sensors) |
| Detect position without contact / Hall effect | A suitable magnet-field geometry exists and electrical sensing is acceptable. | Sensitive axis, distance and saturation matter. Sweep the full travel and orientation rather than testing a single position. [Texas Instruments](https://www.ti.com/document-viewer/lit/html/sszt164), [axis orientation](https://www.ti.com/document-viewer/lit/html/SLYA046) |
| Equalise gas pressure while resisting liquid entry / hydrophobic microporous membrane | Gas exchange is needed while specified liquids and particles should remain outside. | Airflow, entry pressure, fluid chemistry and contamination matter. Water vapour can pass; pressure equalisation is not proof of sufficient cooling. Test airflow and ingress after relevant exposure. [Gore technical FAQ](https://www.gore.com/resources/faq-gorer-protective-vents) |

Sizing is a separate step. For example, a first thermal screen can use `required total thermal resistance <= allowable temperature rise / dissipated power` for an approximately steady, linear heat path to a specified ambient. Use consistent units; include interfaces and the final sink. This approximation cannot establish transient peaks, temperature-dependent behaviour or enclosure compliance. Unknown power or ambient means the screen cannot yet yield a defensible numerical limit.

## Evolution routes: opportunity hypotheses

Classical TRIZ discusses increasing ideality, uneven development, transition into a supersystem, movement toward smaller-scale working interactions, and development of substance-field systems. These are search directions, not physical laws guaranteeing a product trajectory. [Altshuller, laws of system development](https://www.altshuller.ru/triz/zrts1.asp).

Use one route at a time:

| Route | Useful question | Disconfirming consideration |
|---|---|---|
| More benefit per burden | Can an existing element take over an auxiliary function? | Maintenance or user work merely increases elsewhere. |
| Uneven development | Which interface or subsystem now limits the whole? | Improving it does not change the end result. |
| Supersystem integration | Can an adjacent system supply the missing resource? | Coupling removes independence or shifts unacceptable cost. |
| Smaller-scale interaction | Can local structure or a field replace bulk mechanical action? | Manufacturing, contamination or energy costs dominate. |
| Greater controllability | Can action occur only where and when needed? | Sensing, delay or instability costs more than constant operation. |

For each candidate state its enabling resource and a cheap test. Do not infer a launch date, market demand, inevitable automation or sales uplift from a trend.

## Original teaching example: heat without dust ingress

This is a hypothetical demonstration, not a tested design or full canonical ARIZ run.

1. **Model:** an open vent aids air exchange but exposes electronics to dust; closing it preserves the barrier but may trap heat.
2. **Zone/resources:** examine the heat source, wall and external surroundings. Power, ambient range, wall material and allowable temperatures remain unknown.
3. **Ideal direction:** heat crosses the boundary while particles do not. The apparent requirement that one opening both exist and not exist may reflect an unnecessary assumption that heat must travel by exchanging air.
4. **Resource candidate:** use the wall as a heat path, with a thermal interface from the source. The mechanism is conduction; the wall can remain a particle barrier.
5. **Knowledge check:** compare conduction, remote heat transport and temporary storage using the catalog. A membrane vent can equalise pressure but cannot be assumed to remove the heat load.
6. **Technical concept:** identify source-to-wall contact, wall-to-ambient rejection and electrical isolation. Defer dimensions until measured loads and limits are known.
7. **Validation:** measure source, wall and ambient temperatures at representative duty and worst intended ambient; separately check enclosure ingress and accessible surface temperature requirements.
8. **Application:** account for mounting, service access and assembly tolerance. Other enclosure variants need their own boundary checks.
9. **Learning:** record whether a changed transport mechanism removed the original conflict or exposed inadequate external heat rejection.

An acceptable result at the concept stage is a credible mechanism and test plan. It is not “the enclosure is fixed.” No contradiction-matrix cell has been consulted or implied.

## Provenance and reuse limits

The explanations, experiment prompts and teaching example are original synthesis.
Manufacturer references support mechanisms, not endorsement or proof that an
unspecified design meets requirements. The complete step route and attribution
are maintained in [ariz.md](ariz.md); this file is not a separate ARIZ version.
