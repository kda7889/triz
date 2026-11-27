# ARIZ modelling tables

Independently written notation and prompts for steps 1.3 and 5.3. These are
functional working tables, not reproductions of the Foundation's artwork or
patent examples. Author of the underlying classification: Genrikh Altshuller.

## Nine conflict patterns

Semantics checked against [ARIZ-85V table 1](https://www.altshuller.ru/triz/ariz85v-t1.asp).
Notation: `+>` useful action, `~>` harm, `?>` missing information, `..>` required
but absent action. Letters are physical participants. Annotate state and time.

| ID | Model | Search target |
|---|---|---|
| C1 | `A +> B; B ~> A` | Retain forward benefit; remove harmful return |
| C2 | `A +> B; A ~> B` | Separate beneficial and harmful aspects |
| C3 | `A +> B1; A ~> B2` | Protect the second region of the target |
| C4 | `A +> B; A ~> C` | Protect another system participant |
| C5 | `A +> B; A ~> A` | Prevent self-damage or self-complication |
| C6 | `A +> B` conflicts with `C +> B` | Preserve both useful operations |
| C7 | `A ..> B` or incomplete useful action | Supply the missing action with minimal actor |
| C8 | `A ?> observer`, or unknown `A ↔ B` | Make required information observable |
| C9 | `A +> B` without adequate control | Regulate strength, location or timing |

Select by interaction, not by a preferred solution. A custom diagram is appropriate
when these patterns obscure the task. Distinguish physical participants from labels
for functions. For two time-dependent states, draw separate frames with the same
participant identifiers. Do not mark an inferred cause as measured.

## Eleven physical transformation routes

Underlying categories: [ARIZ-85V table 2](https://www.altshuller.ru/triz/ariz85v-t2.asp).
Numbers T1–T11 identify this local table; standard numbers refer to [standards.md](standards.md).

| ID | Transformation | Related standards |
|---|---|---|
| T1 | Separate properties by location | — |
| T2 | Separate properties by time | 2.3.3 |
| T3 | Combine systems into a supersystem | 3.1.1 |
| T4 | Pair a system with its functional opposite | 3.1.3 |
| T5 | Give parts and whole opposing properties | 3.1.5 |
| T6 | Move the working interaction to microstructure | 3.2.1 |
| T7 | Change a participant's or environment's phase | 5.3.1 |
| T8 | Switch a participant between phases as conditions change | 5.3.2 |
| T9 | Use a phenomenon accompanying a phase change | 5.3.3 |
| T10 | Replace a single-phase medium with multiple phases | 5.3.4, 5.3.5 |
| T11 | Create/remove material through physical or chemical transformation | 5.5.1, 5.5.2 |

Cross-references select matching mechanisms in the bundled 76-standard catalogue.
For time separation this is 2.3.3 (using another action's pauses). The Foundation's
historical table cites 2.2.3, which denotes pores/capillaries in the bundled
catalogue; those numbers must not be treated as interchangeable.

For each selected route record: which property, which participant, each requirement's
domain, enabling physical mechanism, extra resources and failure condition. Merely
giving the two requirements different names is not separation. If their domains
overlap, explain how both hold in the overlap. Switching requires a trigger,
transition time, energy and recovery; it is never automatically instantaneous.

## Resource engineering worksheet

The following is a project tool for making the resource search concrete:

| Resource | Available form/location | Required transformation | Cost or energy | Useful interval | Constraint | Evidence |
|---|---|---|---|---|---|---|
| Named material/field | Measured or assumed | Direct use / mixture / void / phase / separation / reaction / field coupling | Known or unknown | Before/during/after conflict | What must remain unchanged | Observation or source |

For a mixture, state proportions only if known, and distinguish layers, dispersed
particles, emulsions and homogeneous mixtures. A void requires containment and may
change strength. For decomposition or synthesis, identify feedstock, by-products,
energy, reversibility and containment. “Free resource” means already accessible,
not absence of physical or maintenance cost.

Particle actors are a thinking aid: draw groups that hold, move, separate or change
state, then replace each imagined action with a real mechanism. A hand-drawn sketch
or labelled ASCII diagram works offline. Personification does not establish physics.
