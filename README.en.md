<p align="center"><img src="assets/logo.png" width="144" alt="TRIZ"></p>

# TRIZ. From a problem to a testable solution

**Danila Kolesnikov · engineer and entrepreneur**

[Русский](README.md) · [Guide](docs/guide.en.md) · [PDF](docs/guide.en.pdf) · [Skill](skills/triz/SKILL.md) · [Full ARIZ route](docs/ariz.en.md)

I put this toolkit together for my own work and decided to share it. It provides a way to examine difficult problems, identify contradictions and turn ideas into testable solutions in engineering, business, advertising and everyday life.

I do not offer a universal recipe or claim a definitive interpretation of TRIZ. This is a practical selection of methods, supported by sources, worked examples and explicit checks on assumptions.

## Start with one problem

Describe what must improve, what gets worse as a result and what cannot change. Then open the [guide](docs/guide.en.md) or give your agent the [skills/triz](skills/triz) folder.

> Follow the attached SKILL.md. Help me examine this problem: [situation]. Improve [outcome] while preserving [constraint]. Separate facts from assumptions first, then propose alternatives and a way to test them.

The instructions are plain Markdown and independent of any AI provider. For agents supporting Skills, supply the `triz` folder. For other agents, supply `SKILL.md` and the relevant `references` files. The installation mechanism depends on the agent. The guide also works without AI.

## Offline use

Copy the entire `skills/triz` folder: instructions, references, optional script and licenses. It includes all 40 inventive principles, the classical 39 × 39 matrix, 76 standard solutions, problem framing, resources, separation and a complete 40-step ARIZ-85C working route. The [offline reference map](skills/triz/references/offline.md) explains which file to use. The skill needs no library, API credentials or external service. For a fully offline session, the AI itself must also run locally.

This is a practical toolkit, not an encyclopedia of every TRIZ school. All 40 ARIZ steps have independently written working instructions, branches and returns; Altshuller's original publication is not reproduced. The novelty check requires local patent evidence and remains blocked without it. Fresh external facts and real outcomes still need verification.

## Contents

| Material | Purpose |
|---|---|
| [English guide](docs/guide.en.md) / [Русское руководство](docs/guide.ru.md) | Problem framing, method selection, worked examples and worksheet |
| [PDF EN](docs/guide.en.pdf) / [PDF RU](docs/guide.ru.pdf) | Reading and print editions |
| [Skill](skills/triz/SKILL.md) | Agent instructions with references loaded as needed |
| [Method map](assets/method.en.svg) | A short path from a situation to an experiment |
| [Working process](models/problem-solving.en.svg) | Descriptive BPMN with roles and a feedback path |
| [Sources](skills/triz/references/sources.md) | Classical TRIZ, current resources and open tools |

![From a situation to a test](assets/method.en.svg)

## Four application areas

- **Engineering:** reconcile competing requirements, use available resources and simplify a design.
- **Business:** preserve a valuable function while reducing cost, waiting or complexity.
- **Advertising:** connect a message to a real decision barrier and a supportable promise.
- **Everyday life:** organise space, time and routine activities around actual constraints.

All examples in the guide are teaching examples, not claims about client results. TRIZ supports the search for solutions; feasibility, economics and suitability need separate validation.

## Use and contribute

Start with a short analysis. Bring in advanced tools when clear framing and simple transformations do not resolve the problem. Use an approved environment for confidential information: the skill itself needs no external services, credentials or uploads.

To suggest a correction or a case, open an Issue or Pull Request with an anonymised example. Include the initial conditions, test method and a source for methodological claims. Edit the descriptive models in a BPMN-compatible editor; they are not designed for automatic execution.

Project text, instructions and original illustrations are available under the [MIT License](LICENSE). Third-party books and materials are outside this licence. Links support further reading and verification. This project is not affiliated with the Altshuller Foundation, MATRIZ or TRIZ-RI.

Bundled third-party reference data retains its [licenses and attribution](skills/triz/THIRD_PARTY_NOTICES.md).

© 2026 Danila Kolesnikov
