# Choosing and applying TRIZ methods

This is an original practical synthesis. For terminology and full versions of advanced methods, see [sources](sources.md), especially the Altshuller Foundation, the TRIZ Body of Knowledge and MATRIZ Knowledge Base.

## 1. Function and cause

Describe a function as an actor acting on a target: a seal blocks water; a form collects data; a checklist reminds an operator. State the useful result and the undesirable interaction separately. Mark missing, excessive and harmful functions. In technical work identify the actual physical action, not merely “supports” or “helps”.

Follow a cause only as far as the evidence allows. “Customers abandon the form because it is long” is a hypothesis until observations discriminate it from poor targeting, unclear value or a broken page. Identify a test that could disprove the proposed cause.

## 2. Contradictions

A technical contradiction links one intervention to a benefit and a penalty. “Improve quality and reduce cost” alone is an objective, not a causal model. A useful formulation is: “Adding a manual check reduces missed errors but increases waiting.” The reverse formulation exposes what is lost if the check is removed.

A physical contradiction concerns one property: the opening must be large during filling and small during transport. State the element, property, required opposite values, and when/where each value is needed. If no property can be identified, keep the technical model.

Explore separation:

- **Time:** different states during different phases; check transition cost and timing.
- **Space:** localise a property where it is needed; check interfaces and leakage.
- **Conditions:** change state under a meaningful condition; check sensing, thresholds and failures.
- **System level:** the parts and the whole may have different properties; check interactions and assembly.

These are prompts for reasoning, not proof that all conflicts are resolvable.

## 3. Ideal final result and resources

Write: “The useful function happens where and when needed, with no added burden or new harm.” Then name the concrete function, target and constraints. Use this as a search direction; it is not a promise of zero real cost.

Inventory existing materials, energy, space, time intervals, information, capabilities and surrounding systems. Distinguish available resources from ones that must be acquired. “The customer does the work” consumes customer effort; it is not free. Consider unused properties and useful by-products, but account for their conditions and limits.

## 4. Trimming

Select a component or step with high cost or harmful effects. List every useful function before removing it. Ask whether the target can provide the function itself, another existing component can provide it, or the need for it can be removed. Record the receiving component and any new burden. An approval removed without preserving its control function is lost protection, not successful trimming.

## 5. Inventive principles

Examples of productive directions, paraphrased for use:

| Principle | Question to explore | Typical failure to check |
|---|---|---|
| 1. Segmentation | Can independently useful parts be separated? | Coordination and interface cost |
| 2. Taking out | Can the harmful part be isolated? | A useful function disappears with it |
| 3. Local quality | Can different areas have different properties? | Boundary effects |
| 10. Preliminary action | Can preparation happen before the critical moment? | Stale preparation or extra inventory |
| 13. The other way round | Can the action or relationship be reversed? | The reversed action changes the goal |
| 15. Dynamics | Can the system adapt instead of remaining fixed? | Extra mechanisms, sensing or control |
| 23. Feedback | Can the system react to the measured result? | Delay, noise and unstable correction |
| 25. Self-service | Can an existing element provide its own auxiliary function? | Hidden workload moved to the user |
| 35. Parameter changes | Can a relevant property or state be changed? | Operating limits and side effects |

This quick selection is supplemented by the full local [40-principle catalogue](principles.md) and [classical matrix](matrix.csv). Follow the [offline lookup instructions](offline.md). A principle number is not evidence that a matrix recommended it.

## 6. System operator

Explore subsystem, system and supersystem in the past, present and future. Define time horizons for the actual problem. Use the nine cells to find missing resources, interactions or a better intervention point. Do not fill them with vague forecasts or assume all systems follow one predetermined trajectory.

## 7. Advanced routes

- **Function-oriented search:** generalise the required function, search other fields, then check materials, scale, energy, cost and operating environment. A biological analogy is not a verified engineering mechanism.
- **Substance-field analysis:** model the interacting substances and field, identify the interaction defect, and consult the local [76 standards](standards.md). In a business conversation, do not relabel people as substances to manufacture scientific precision.
- **ARIZ:** for difficult inventive problems use the local [adapted ARIZ-85-V route](advanced.md) (often called ARIZ-85-C in English), preserving its dependencies and explicit scope. It involves structured reformulation and resource analysis. Read the canonical edition before claiming a formal full run.
- **Evolution trends:** use as hypotheses about opportunities. Validate the market and operating constraints; a trend does not predict a launch date or commercial success.

## 8. Evidence and decision

Evaluate against both sides of the contradiction. Record costs, displaced work, new failure modes and reversibility. Keep qualitative judgments qualitative until measurements justify numbers. If an experiment fails, update the problem model; do not keep renaming the same idea with different principles.
