# ARIZ-85C / АРИЗ-85В: complete step-by-step working route

Algorithm: Genrikh Altshuller, ARIZ-85V (1985), commonly designated ARIZ-85C in English.
Implementation, records and explanatory wording: Danila Kolesnikov.

This file covers **all 40 numbered steps across nine parts**, including conditional
branches and returns. It replaces the earlier nine-part overview as the full-route
entrypoint. It is an independently written operational guide, **not a reproduction
or authorised translation of Altshuller's publication**. Original examples, notes
and artwork are not republished. The Foundation requires a written agreement for
publication of the complete work: [reuse policy](https://www.altshuller.ru/vested/citing.asp).

## Run contract

Work in the user's language. Read one part at a time, together with the local
reference it calls. Preserve the problem owner's requirements. No external library,
account, service or executable is required to follow this route. A locally running
AI is required if the entire AI session must be offline.

Start a copy of [ariz-record.md](ariz-record.md). Each step gets a result and one
status: `done`, `conditional-skip`, `blocked`, or `not-started`. A skip names the
branch and its reason; it is never silently converted to `done`. A blocked step
names the missing evidence and the next action. Record revisions instead of
overwriting previous hypotheses. Return visits invalidate dependent conclusions
until rechecked. In conversation, show the current part and the smallest useful
next question; do not dump 40 questions at once.

Two modes use the same route:

- **Solve:** take a justified early route to part 7 when a sufficiently concrete
  concept is available at the specified checkpoints; log the bypassed steps.
  Before part 7, record a technical arrangement as well as a physical idea; an
  attractive phrase alone is not an answer to evaluate.
- **Study/audit:** inspect every step; conditional operations can still be
  inapplicable. Never manufacture a second problem merely to fill a row.

Distinguish four outcomes: concept developed; methodological record reviewed;
empirically tested; adopted. None implies patent novelty. In particular **7.3 needs
patent evidence**. Offline, use a supplied dated local corpus; if absent, record
`blocked: patent evidence unavailable`. Continue other work, but do not claim an
unqualified completed run. No finite effects catalogue guarantees a solution.

## Local equipment

| Need | File |
|---|---|
| Technical/physical contradiction, ideality, resources | [methods.md](methods.md) |
| Nine conflict patterns; eleven physical transformations | [ariz-tables.md](ariz-tables.md) |
| Substance-field transformations | [standards.md](standards.md), all 76 numbered entries |
| Function → physical mechanism | [effects.md](effects.md) |
| Worked analogies and transfer limits | [ariz-analogies.md](ariz-analogies.md) |
| Full trace and handoff | [ariz-record.md](ariz-record.md) |
| Process map | [ARIZ BPMN](../assets/ariz.bpmn), [SVG](../assets/ariz.svg) |

The 40 principles and classical matrix remain optional search aids. They do not
replace ARIZ's three distinct standard-solution checks or the physical model.

## 1. Construct the problem model

Step semantics: [Altshuller, part 1](https://www.altshuller.ru/triz/ariz85v-1.asp).

### 1.1 — Minimal-change task
Record purpose, technical and natural participants, opposite operating alternatives
and their benefits/penalties. Seek the required result with minimal system change.
Replace solution-loaded jargon with physical descriptions.

### 1.2 — Interacting pair
Identify the affected object and its immediate actor. Preserve both actor states;
reduce repeated homogeneous pairs to one representative pair. A participant may
have two targets or actors.

### 1.3 — Two conflict diagrams
Draw both alternatives using the local conflict patterns. Reduce unnecessary
intermediates; include timing. Reconcile the diagrams, pair and 1.1 before proceeding.

### 1.4 — Priority operation
Choose the alternative best preserving the main useful operation. Keep that state;
do not quietly replace it with a compromise. Measurement may serve a larger operation.

### 1.5 — Extreme conflict
Mentally exaggerate the selected state; reduce “few” toward absence when applicable.
This is modelling, not permission for a hazardous experiment.

### 1.6 — Unknown intervention
Record pair, intensified conflict and required intervention. The unknown may be a
property change rather than a new component. Check consistency with 1.1 again.

### 1.7 — First standards check
Consult local standards against this model. No concept: part 2. Credible concept:
part 7 is permitted; further resource analysis remains useful.

## 2. Bound the conflict

Step semantics: [Altshuller, part 2](https://www.altshuller.ru/triz/ariz85v-2.asp).

### 2.1 — Operating zone
Locate the actual conflicting interaction, including interfaces. Annotate it on
the diagram; the whole machine is rarely a sufficiently precise zone.

### 2.2 — Operating time
Separate the conflict interval from available preparation time. Include repeated
cycles. An unused earlier interval may enable prevention rather than correction.

### 2.3 — Resource inventory
List substances and fields within the system, environment and accessible
supersystem. Prefer existing internal resources before external additions.
The target is normally protected; temporary, partial, structural or supersystem
changes require explicit compatibility with the task. Mark amount, location,
availability and restrictions; a hypothetical resource is not an available one.

## 3. Derive the physical requirement

Step semantics: [Altshuller, part 3](https://www.altshuller.ru/triz/ariz85v-3.asp).

### 3.1 — Ideal final result 1
Specify removal of harm in the operating zone/time while retaining useful action,
without added complexity or harm. Treat this as a search target.

### 3.2 — Resource-specific ideal result
Replace the unknown with candidate resources: actor, environment, by-products,
then permissible target resources. Initially avoid new substances/fields. Keep
separate analysis lines; broader development may explore all lines.

### 3.3 — Macroscopic contradiction
Give the zone's opposing physical states, and the useful reason for each. If
necessary begin with “present/absent”; retain the chosen operating conditions.

### 3.4 — Microscopic contradiction
Describe the particle behaviour needed for each macroscopic state. Do not invent
particle physics. If only a macroscopic mechanism is meaningful, record that limitation.

### 3.5 — Ideal final result 2
Specify how the zone itself should provide the opposing states at the required
times/conditions. This physical task becomes the target of subsequent search.

### 3.6 — Second standards check
Recheck standards against this physical task, not merely 1.1. Without a concept:
part 4. With one: part 7 is permitted; continuing part 4 can strengthen it.

## 4. Transform available resources

Step semantics: [Altshuller, part 4](https://www.altshuller.ru/triz/ariz85v-4.asp).

Throughout this part: assign incompatible functions to distinct particle groups
or states; use subgroup interactions; restore compatibility after action.
For derived substances, consider decomposition and assembly at adjacent structural
levels; compare whole units for breakup with incomplete units for assembly.

### 4.1 — Particle actors
Sketch the conflict, then conflict-free group behaviour, then a physical mechanism.
Model only changeable elements. Continue resource mobilisation even if a sketch inspires an answer.

### 4.2 — Reverse construction
If the finished state is known, introduce a minimal defect mentally and find how
to repair it; reverse that reasoning into a construction route.

### 4.3 — Resource mixtures
Explore combinations and heterogeneous arrangements of available materials.

### 4.4 — Voids
Explore replacing material with voids or combining material and voids. Voids need
not be vacuum: pores, gas gaps and cavities can serve.

### 4.5 — Derived materials
Explore phase changes, component separation, decomposition and synthesis, including
void mixtures. Account for conversion energy and unwanted products.

### 4.6 — Electrical action
Consider electrical fields, their interaction, or mobile charges instead of added material.

### 4.7 — Responsive addition
Consider a field coupled to a responsive material. Justify added burden after
existing/derived resources prove insufficient. Concept: part 7; otherwise part 5.

## 5. Search the local knowledge fund

Step semantics: [Altshuller, part 5](https://www.altshuller.ru/triz/ariz85v-5.asp).

### 5.1 — Third standards check
Use the physical task from 3.5 and the expanded inventory from part 4. Record
selected standard IDs, their physical preconditions, and rejected mismatches.

### 5.2 — Analogous contradictions
Search [local analogies](ariz-analogies.md) and the user's prior records for the
same physical conflict. Transfer the mechanism, not the product's appearance.
Distinguish teaching examples from independently tested cases.

### 5.3 — Physical transformations
Use all relevant routes in [the eleven-row table](ariz-tables.md). Prefer
concepts meeting or closely approaching the ideal result; explain remaining burdens.

### 5.4 — Effects lookup
Search [effects.md](effects.md) by required function, inputs, outputs and conditions.
Record mechanism and operating limits. A missing match means the local fund is
insufficient, not that nature offers no solution. Proceed to part 6.

## 6. Realise or reformulate

Step semantics: [Altshuller, part 6](https://www.altshuller.ru/triz/ariz85v-6.asp).

### 6.1 — Technical concept
If a physical answer exists, describe its working arrangement and draw a schematic.
Identify interfaces and required calculations. Continue to part 7.

### 6.2 — Separate tasks
If no answer exists, inspect 1.1 for several entangled tasks. Split them, select the
decisive one and restart its model at 1.1. Preserve the original objective.

### 6.3 — Alternative conflict
If the decomposition does not help, select the other contradiction at 1.4 and
rebuild its dependent analysis. Do not silently reuse incompatible results.

### 6.4 — Supersystem task
If still unsuccessful, formulate a new minimal-change task at a wider system
boundary and return to 1.1. Repeat only with a materially different model.

Repository run discipline: after an unproductive revision, identify the missing
evidence or changed assumption. If none is available, stop with an unresolved
record rather than looping or claiming success.

## 7. Challenge the answer

Step semantics: [Altshuller, part 7](https://www.altshuller.ru/triz/ariz85v-7.asp).

### 7.1 — Remove unnecessary additions
Replace new substances/fields with existing or derived resources where possible.
Consider self-regulating properties. Record the resulting technical concept.

### 7.2 — Four quality checks
Check ideal-result alignment, actual physical-contradiction removal, a controllable
element, and repeated-cycle behaviour. A failed check returns to 1.1. Unknown
performance remains unknown; a plausible explanation is not an experiment.
If evidence is missing rather than adverse, keep 7.2 blocked and continue later
steps only for planning and audit. Do not treat this as passing the quality gate.

### 7.3 — Patent evidence
Check formal novelty against patent material. Record corpus/date, queries,
closest documents and distinguishing features. No available corpus: blocked.
A limited local search cannot certify worldwide novelty or freedom to operate.

### 7.4 — Implementation tasks
List remaining inventive, design, calculation and organisational tasks. Give each
an owner or next action and evidence needed. Preserve unresolved constraints.

## 8. Extend the result

Step semantics: [Altshuller, part 8](https://www.altshuller.ru/triz/ariz85v-8.asp).

### 8.1 — Supersystem consequences
Identify changes needed in surrounding equipment, workflows and interfaces.

### 8.2 — Additional applications
Consider new uses of the changed system and supersystem; label them hypotheses.

### 8.3 — Transfer and variation
Generalise the solution mechanism; examine direct and inverse applications.
Make a morphological table of independently variable features, then explore
scale extremes. Separate physical impossibility from merely inconvenient design.

Repository handoff: give each proposed application its own operating envelope,
new failure mode and smallest informative test. Do not transfer a performance
claim from one context to another without evidence.

## 9. Review the reasoning

Step semantics: [Altshuller, part 9](https://www.altshuller.ru/triz/ariz85v-9.asp).

### 9.1 — Audit the actual route
Compare the recorded sequence with this route; explain returns, skips and
deviations. Distinguish a useful deviation from a generally improved algorithm.

### 9.2 — Update the knowledge fund
Compare the result with standards, principles and effects. Store an unmatched
mechanism as provisional, with its evidence. Test proposed methodological changes
across varied difficult problems before adopting them generally.

## Completion review

Use the record's 40 rows to find omissions, not to award a score. Verify that each
`done` row contains a concrete result; each conditional skip names its branch;
each blocked row remains visible in the handoff. Include the active problem
revision, concept, tests, reference entries actually read and remaining questions.

For example: “ARIZ-85C working route reviewed; concept conditional on thermal
testing; step 7.3 blocked by unavailable patent corpus.” Do not shorten that to
“full ARIZ completed” or “invention proved”.
