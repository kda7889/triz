# Working through ARIZ-85C offline

[Русский](ariz.ru.md) · [All 40 steps](../skills/triz/references/ariz.md) · [Run record](../skills/triz/references/ariz-record.md)

ARIZ is Genrikh Altshuller's Algorithm of Inventive Problem Solving. The Russian
ARIZ-85V version is commonly called ARIZ-85C in English. I have included independent
working instructions for all 40 numbered steps, from problem modelling through
answer evaluation and review of the reasoning process.

This is not a reprint or authorised translation of Altshuller's publication. The
algorithm's author is credited separately from this toolkit's author. Republishing
the complete original work requires a [written agreement with its rightsholders](https://www.altshuller.ru/vested/citing.asp).

## Prepare

Copy the entire `skills/triz` folder, including references, assets and licenses.
No external library, API credentials or additional software packages are required.
For a completely offline AI session, the AI itself must also run locally.

Prepare the system description, required outcome, constraints, observations and
known parameters. A photograph or diagram helps locate the interaction. Explicitly
mark missing data; illustrative numbers are not measurements of the actual system.

Suggested starting request:

> Use SKILL.md and references/ariz.md. Guide me through ARIZ-85C using only local
> files. Use study/audit mode to consider every step. Problem: [description].
> Evidence: [facts]. Fixed constraints: [constraints]. Maintain the ledger in
> references/ariz-record.md, including branches, revisions, assumptions and blocked
> checks. Do not present a hypothesis as a tested result.

## Nine parts

| Part | Steps | Record produced |
|---|---|---|
| Model | 1.1–1.7 | Opposite states, interacting pair, diagram, required intervention |
| Boundaries | 2.1–2.3 | Conflict location and time; available resources |
| Physical task | 3.1–3.6 | Ideal result and opposing physical requirements |
| Resource transformation | 4.1–4.7 | Concrete mechanisms for using or changing resources |
| Knowledge fund | 5.1–5.4 | Justified standards, analogies and effects |
| Realise or revise | 6.1–6.4 | Technical arrangement or revised task |
| Challenge the answer | 7.1–7.4 | Constraints, controllability, cycles, patent evidence, subproblems |
| Extend | 8.1–8.3 | Supersystem consequences and testable applications |
| Review | 9.1–9.2 | Explained deviations and recorded learning |

Every numbered step is described in the [working route](../skills/triz/references/ariz.md).
The agent should answer in your language while retaining reference identifiers.
The same route and ledger can be used without AI.

## Two modes

In **solve mode**, a sufficiently concrete concept can take an explicitly permitted
early path to answer evaluation. Record the reason for every bypassed step. In
**study/audit mode**, consider every step, including whether a conditional operation
applies. Do not manufacture a failure just to fill a row.

When a check exposes a defect, revisit the model and create a new ledger revision.
Recheck conclusions that depend on the changed assumptions.

## Bundled references

- [Nine conflict patterns and eleven transformations](../skills/triz/references/ariz-tables.md).
- [All 76 standard solutions](../skills/triz/references/standards.md).
- [32 physical and engineering mechanisms](../skills/triz/references/effects.md).
- [Five teaching analogies](../skills/triz/references/ariz-analogies.md), with transfer conditions and tests.
- [Editable BPMN map](../skills/triz/assets/ariz.bpmn) and [SVG](../skills/triz/assets/ariz.svg).

This is a local working fund that can grow with verified examples, not an exhaustive
catalogue of every scientific effect or technology.

## Completion means evidence

Ledger statuses are `done`, `conditional-skip`, `blocked` and `not-started`.
Every completed row needs a concrete result; every skip needs a branch reason.

Step **7.3** requires patent evidence. Offline, use a local collection with its
date and coverage recorded. Without one, that step remains blocked. Even a limited
patent search does not establish worldwide novelty.

An honest handoff can say: “Route reviewed; concept proposed; experiments not run;
7.3 awaits patent evidence.” A completed written record does not replace experiments,
detailed engineering or a decision to implement.

Danila Kolesnikov · engineer and entrepreneur
