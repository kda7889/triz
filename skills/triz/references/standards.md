# 76 standard solutions: offline working reference

This is a concise, independently worded working synthesis, not a reproduction of a textbook or a claim to be a canonical translation. It covers all 76 numbered standards in the source's five classes: 13 + 23 + 6 + 17 + 17. Read the relevant entry before citing a standard number.

## Provenance and scope

Numbering and mechanisms were checked against [truinorva/triz-skills, English reference](https://github.com/truinorva/triz-skills/blob/11cdf716206bcf65b67802742afa9443c2e04bae/technical-triz/skills/76-standard-solutions/references/76_Standard_Solutions_EN.md), revision `11cdf716206bcf65b67802742afa9443c2e04bae`, source blob `4f7a8cae6d57e91e22936e09996abdafbda6cc4a`. The accompanying skill credits **Ece Oezbey** (Copyright (c) 2025); the repository distributes its software and documentation under MIT.

The upstream reference cites R. Adunka's 2016 book and an internal class-table visualization as its methodological basis. Those works have not been independently licensed here: their text, diagrams, and worked examples are not bundled. The entries below restate technical mechanisms in new wording and retain upstream provenance; they do not imply that an upstream repository license grants rights in an external book. No images are required by this reference.

Local editorial notes distinguish magnetic-fluid types, avoid unsupported performance guarantees, and require verification of physical effects. These notes are practical checks, not extra numbered standards. Variants of 1.1.8 and 5.1.1 remain within their parent standards and are not counted as additional standards.

## How to use

Identify a physical target **S1**, an acting material or tool **S2**, and the energy interaction **F**. State what is missing, weak, harmful or difficult to measure. Do not substitute people for substances and call communication a verified physical field.

- Missing participant or interaction: begin with 1.1.1.
- Harmful interaction: examine 1.2; preserve the useful function.
- Weak useful interaction: examine 1.1.2–1.1.8 or class 2.
- Need to change system scale or combine functions: examine class 3.
- Detection or measurement: begin with class 4.
- Constraints on added materials, fields or transformations: use class 5 alongside the chosen route.

The standard suggests a mechanism, not proof of feasibility. For each selected number identify the physical participants before and after, the actual effect and its operating range, new harm, available resources and a smallest informative test. Measure both desired performance and displaced cost or risk. For a specialist or disputed application, check the exact requested edition rather than claiming this synopsis is its full text.


## Class 1: Construct or dismantle interactions

### 1.1.1 — Complete the interaction

When a required function lacks a physical participant or an energy interaction, supply that missing part: a target S1, an acting material or tool S2, and field F.

### 1.1.2 — Modify a participant internally

For an inadequate useful interaction, place a suitable additive inside S1 or S2 so that its altered properties improve the existing action.

### 1.1.3 — Modify a participant externally

If an internal additive is unsuitable, attach a layer or surrounding material that changes the interaction at the boundary without requiring another field.

### 1.1.4 — Recruit surrounding material

If additives to the participants are restricted, make material already in the environment participate in the useful interaction.

### 1.1.5 — Change the surrounding medium

If the environment cannot presently serve the function, replace it, separate useful constituents from it, or modify it with an additive.

### 1.1.6 — Overprovide, then remove the excess

When exact dosing is difficult, supply excess material or action and remove or compensate for the unwanted remainder. Account for waste and damage during the excess phase.

### 1.1.7 — Interpose a receiver for strong action

When a strong field is useful but the original target cannot tolerate it, apply it to an added participant that transfers only the required action to the target.

### 1.1.8 — Make intensity selective

For different required intensities in different regions, either shield sensitive regions from a strong field or use a weak field with local enhancing material at the intended region.

### 1.2.1 — Add an isolating third material

When harmful contact accompanies a useful interaction and direct contact is unnecessary, interpose another material that suppresses the harm while retaining the function.

### 1.2.2 — Make the separator from existing material

If foreign material is prohibited, derive an intermediate layer or region from a modified form of S1 or S2.

### 1.2.3 — Divert damage to a sacrificial participant

Redirect the harmful field into an inexpensive, replaceable material; include its replacement and disposal in the design.

### 1.2.4 — Counteract harm with another field

If contact must remain and material additions are unacceptable, add a second field that cancels or converts the harmful action while preserving the useful one.

### 1.2.5 — Suppress unwanted magnetic coupling

For harm caused by ferromagnetic interaction, alter the material's magnetic state or compensate the field. Verify temperature, reversibility and remaining useful magnetism.

## Class 2: Improve existing interactions

### 2.1.1 — Build a chain of interactions

Replace a participant with a functioning substance-field subsystem, or interpose another participant, so that a sequence of interactions delivers the required action.

### 2.1.2 — Add a second controllable interaction

When the participants must remain, introduce another field acting on them to improve control or performance.

### 2.2.1 — Choose a field easier to control

Replace the existing energy interaction with one whose intensity, position or timing can be regulated better; change the interacting material if necessary.

### 2.2.2 — Use a finer or more dispersed form

Explore replacing a monolithic tool with segments, particles, fluid or gas, or transferring its function to a field. Treat these as alternatives, not a compulsory progression.

### 2.2.3 — Introduce pores or capillaries

Give a participant a porous or capillary structure when internal surface, transport or retention can improve its function.

### 2.2.4 — Allow configuration to change

Replace a fixed interaction geometry with joints, compliant connections or adaptable material so it can change with operating conditions.

### 2.2.5 — Shape the field pattern

Replace a uniform or uncontrolled field distribution with a deliberate spatial or temporal pattern.

### 2.2.6 — Shape the material pattern

Arrange heterogeneous regions or an ordered internal structure to make the material's properties match local needs.

### 2.3.1 — Coordinate field and participant frequencies

Match an applied oscillation to a participant's natural response for amplification, or deliberately separate frequencies to avoid unwanted resonance.

### 2.3.2 — Coordinate multiple fields

In a system containing several fields, adjust their frequencies and timing to reinforce useful coupling or prevent interference.

### 2.3.3 — Use the other action's pauses

Schedule incompatible operations in alternating intervals so one acts while the other is inactive.

### 2.4.1 — Use magnetic control

Introduce a magnetically responsive material and a magnetic field where controllable force or motion would improve the action.

### 2.4.2 — Disperse the magnetic material

Replace all or part of a solid magnetic participant with particles controlled by a magnetic or electromagnetic field.

### 2.4.3 — Use a magnetic liquid

Explore a suspension of magnetic particles in a carrier liquid for a movable, field-responsive participant. Distinguish ferrofluids from magnetorheological fluids when selecting actual properties.

### 2.4.4 — Combine magnetic response with porosity

Combine a porous or capillary structure with magnetic material or liquid so capillary behavior and magnetic control both contribute.

### 2.4.5 — Add magnetic material without replacing a participant

When replacement is forbidden, use an internal or external magnetic additive and act on it with a magnetic field.

### 2.4.6 — Put magnetic particles in the surroundings

If neither replacement nor additives on the participants are acceptable, introduce magnetic particles into the surrounding medium.

### 2.4.7 — Control magnetic properties with another field

Add a separate control interaction that changes the magnetic participant's properties through a specified physical effect.

### 2.4.8 — Make magnetic arrangements adaptable

Increase the mobility, flexibility or reconfigurability of the participants in the magnetic interaction.

### 2.4.9 — Structure the magnetic field

Use a deliberate nonuniform or changing magnetic field pattern instead of a uniform or uncontrolled one.

### 2.4.10 — Coordinate magnetic-system rhythms

Tune the timing and natural response of magnetic participants, fields and relevant surroundings to improve their combined action.

### 2.4.11 — Explore electric control instead

When magnetic materials and associated additives are unsuitable, examine electric charges or currents coupled to an electric or electromagnetic field.

### 2.4.12 — Use an electrically responsive fluid

Where magnetic fluids are unsuitable, consider an electrorheological fluid whose flow properties respond to an applied electric field.

## Class 3: Change system level

### 3.1.1 — Combine functioning systems

Join two or more systems so their combined operation supplies a benefit unavailable from one alone.

### 3.1.2 — Improve connections between systems

Strengthen useful coupling or coordination among the constituent systems rather than merely adding more independent units.

### 3.1.3 — Differentiate the constituents

Give combined units different or complementary properties or roles instead of making every unit identical.

### 3.1.4 — Remove duplicated support parts

After combining systems, share auxiliary functions and remove redundant components while preserving every required function.

### 3.1.5 — Allocate conflicting properties across levels

Assign incompatible requirements to different constituent parts or to the whole assembly, checking whether their combination achieves both.

### 3.2.1 — Transfer the function to a smaller scale

Explore a subsystem, material microstructure or field-material effect that performs the macroscopic function; miniaturization alone must still satisfy the operating conditions.

## Class 4: Detect and measure

### 4.1.1 — Remove the need to measure

Reformulate the system or task so the required outcome occurs without acquiring the disputed measurement.

### 4.1.2 — Measure a representative copy

If measurement remains necessary but the original is difficult to access, use a replica or representation with a validated relation to the original property.

### 4.1.3 — Replace one measurement with successive detections

Resolve the task through a sequence of localizations or detected changes when a single direct quantitative reading is impractical.

### 4.2.1 — Create a measurable output interaction

Apply an input field whose interaction with the object produces a detectable output change carrying information about the property.

### 4.2.2 — Add an indicator participant

Introduce an internal or external indicator material that turns the object's state into a detectable response.

### 4.2.3 — Place the indicator in the environment

If the object cannot receive the indicator, put it in the surrounding medium and establish how its signal relates to the object.

### 4.2.4 — Derive the indicator from the environment

If added indicators are prohibited, modify or transform existing surrounding material into a detectable participant.

### 4.3.1 — Select an effect linking input and output

Specify the available excitation and desired signal, then find a verified physical or chemical effect connecting them.

### 4.3.2 — Use the object's resonant response

When additives are unsuitable, excite and observe the object's natural response as an indicator of its condition.

### 4.3.3 — Use resonance in the surroundings

If exciting the object is unacceptable, excite a coupled surrounding medium and infer the object's condition from the measured response.

### 4.4.1 — Measure through magnetic response

Use a magnetic participant and field to convert the property of interest into a measurable magnetic interaction.

### 4.4.2 — Use magnetic particles for detection

Replace a magnetic sensing participant wholly or partly with particles to improve the measurement interaction.

### 4.4.3 — Add a magnetic indicator internally or externally

When replacement is prohibited, incorporate or attach magnetic particles and read their response to a magnetic field.

### 4.4.4 — Place magnetic indicators in surrounding material

If the object cannot be modified or receive particles, introduce the magnetic indicator into its environment.

### 4.4.5 — Exploit or control a magnetic measurement effect

Use a specified electromagnetic effect, or another field that changes the sensing material's magnetic properties, to obtain a more informative output.

### 4.5.1 — Combine measurement systems

Join complementary measurement arrangements so their combined information or interaction improves detection.

### 4.5.2 — Measure change rates

Instead of only measuring a quantity, examine its first or higher time derivative when that exposes the relevant condition. Assess noise amplification.

## Class 5: Implement under constraints

### 5.1.1 — Introduce material indirectly

If direct addition is constrained, examine a void, a field replacing material, an external layer instead of internal addition, a tiny active dose, local concentration, temporary addition, an indicator in a copy, a precursor that produces the material, or modification of existing parts or surroundings.

### 5.1.2 — Derive material by splitting an existing participant

Produce the needed added participant from material already present, rather than importing or replacing an entire component.

### 5.1.3 — Make a temporary participant remove itself

After it performs its task, have the introduced material disappear or transform into an acceptable existing material. Verify residues and disposal.

### 5.1.4 — Use hollow volume instead of bulk material

When a large material quantity is unacceptable, investigate an inflated, hollow or foamed structure that provides the required volume or geometry.

### 5.2.1 — Reuse an internal field

Before adding an energy source, examine whether a field already present can directly or indirectly perform the additional function.

### 5.2.2 — Reuse an environmental field

If internal field resources are inadequate, investigate fields or field-producing participants already available in the surroundings.

### 5.2.3 — Generate a field from available material

If no usable field is available, transform or activate an existing participant or surrounding material so it generates the required interaction.

### 5.3.1 — Change physical state

Use a different physical state of an existing material to obtain a useful property without introducing another material.

### 5.3.2 — Cycle a reversible state change

Switch a material reversibly between states so its different properties serve different operating conditions.

### 5.3.3 — Use a phase transition's accompanying effect

Exploit a change in volume, energy, conductivity or another verified property accompanying a transition, rather than only the final state.

### 5.3.4 — Use coexisting phases

Replace a single-phase participant with a two-phase arrangement when their combined behavior serves the function better.

### 5.3.5 — Strengthen interaction between phases

Introduce or intensify a useful physical or chemical exchange between phases in a multiphase participant.

### 5.4.1 — Make state switching self-regulating

Choose a reversible physical transition triggered by operating conditions so the material changes its own working state.

### 5.4.2 — Trigger stored energy near a transition

Keep a participant near a suitable critical condition so a small input releases a larger useful response. Check stability and unintended triggering.

### 5.5.1 — Obtain smaller particles by decomposition

Produce required ions, atoms or other particles by breaking down available, more complex material.

### 5.5.2 — Build particles or material by combination

Obtain the required participant by joining simpler available constituents through a suitable synthesis mechanism.

### 5.5.3 — Prefer the nearest structural level

When decomposing or synthesizing, start with constituents at the adjacent practical level of organization to avoid unnecessary conversion stages.

## Attribution and license

Adapted methodological reference: truinorva/triz-skills; author credit in the accompanying skill: Copyright (c) 2025 Ece Oezbey. Original synopsis wording and editorial additions: Copyright (c) 2026 Danila Kolesnikov. Distributed under MIT.

Upstream license, preserved verbatim:

```text
MIT License

Copyright (c) 2025-2026 truinorva and the individual authors named in the
header comment of each SKILL.md.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
