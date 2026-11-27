# TRIZ. From a problem to a testable solution

Danila Kolesnikov · engineer and entrepreneur

## 01. Why I put this toolkit together

Work often presents problems where improving one property makes another worse. Faster customer replies leave less time for checking. A smaller device becomes harder to cool. Clearing a desk makes setting up for the next activity take longer.

I put this guide and skill together for my own use, then decided to share them. I find it useful to frame a problem more precisely, recognise available resources and test a solution. I do not claim a definitive interpretation of the method. I offer a working route that can be used independently or with an AI agent.

TRIZ stands for the Theory of Inventive Problem Solving, developed through the work of Genrikh Altshuller and his colleagues. Its tools help examine contradictions and find changes to a system's structure. This guide combines classical technical methods with practical adaptations for business, advertising and everyday problems. Sources and the boundaries of those adaptations are listed at the end.

All situations below are teaching examples. Any numerical conditions define an exercise, not project results. Neither a method's name nor a convincing AI answer replaces validation.

## 02. Start with the outcome

Write one sentence: “Improve ___ for ___ while preserving ___.” For example: “Reduce the wait for a commercial proposal while preserving configuration accuracy.” This is more precise than “automate sales”, which already assumes a particular answer.

Build a short problem record:

- What happens now? Include an observation, example or measurement.
- Who needs the result, and in what situation?
- What useful function does the system perform?
- What unwanted effect gets in the way?
- What genuinely cannot change, and why?
- Which resources are already available?
- How will you know that the situation has improved?

Separate facts from assumptions. “Five customers asked about delivery time” is an observation. “All buyers think we are slow” is an assumption. “Customers leave because of our response time” is a causal hypothesis to test.

Check the boundary of the problem. The cause may sit before the activity being examined: approval takes too long because essential inputs are missing. It may appear afterwards: a fast answer creates repeated follow-up requests. Evaluate the useful outcome across the relevant part of the system.

For a routine action with an adequate known solution, perform the action. For a fault, diagnose it first. TRIZ is especially useful when reasonable improvement attempts encounter a constraint or create a new problem.

## 03. Identify the contradiction

A technical contradiction can be expressed as: “If we do X, A improves, but B gets worse.” Name the intervention and the causal connection. “Cheap and good” is not yet a problem model.

Example: “If a senior engineer checks every proposal, there are fewer errors, but the queue grows.” The opposing intervention is: “If we remove the check, the queue shrinks, but incorrect configurations become more likely.” Keep both useful requirements visible.

A physical contradiction is more specific: one property of one element requires opposite states under different requirements. An opening, for instance, must be large for filling and small for transport. This suggests separation in time: open it for filling and close it for transport.

Not every disagreement between people is a physical contradiction. “Sales wants one thing and production another” requires examination of objectives, constraints and incentives. Assigning people the roles of mechanical parts is insufficient.

![Separating requirements](../assets/separation.en.svg)

Explore four directions:

1. **Time.** Are the opposite properties required simultaneously? Can a state be prepared, switched or restored?
2. **Space.** Are the properties required at the same location? Can an action be localised?
3. **Condition.** Can a state change with a relevant load, event or operating mode?
4. **System level.** Can the parts and the whole have different properties?

For each direction, check switching costs, new interfaces and failure conditions. A moving mechanism may resolve one contradiction while introducing wear. Compare the alternatives rather than accepting or rejecting the method automatically.

## 04. Define the ideal result and find resources

The ideal final result, or IFR, provides a direction: the useful function happens where and when needed, without additional burden or new harmful effects. It is a search target, not a promise of a free result.

For the proposal queue, an IFR might be: “A standard configuration is made correct while it is being composed, without waiting for a separate review.” This directs attention towards verified modules, selection constraints and earlier collection of inputs. Hiring another engineer remains possible, but is no longer the only option.

Look for resources inside and around the system:

- Materials and components: an existing enclosure, packaging or unused surface.
- Energy and physical effects: temperature differences, pressure or movement.
- Time: a pause, waiting interval or preparation before a peak period.
- Space: an unused area or a different storage level.
- Information: known parameters, error history or completion status.
- People's capabilities and surrounding systems: skills, existing services or neighbouring processes.

A resource must be available at the right moment and have suitable properties. Using the customer's time consumes their time. Moving work to another department creates a burden there. Consider the whole relevant system, not just the convenient part.

![System operator](../assets/system-operator.en.svg)

The system operator broadens the view: examine subsystem, system and supersystem in the past, present and future. For a desk, this could mean supplies, desk and room; before, during and after work. Define the time horizons for the problem. An empty cell is more useful than an invented forecast.

## 05. Choose a tool for the problem

**Function analysis** helps when the sources of benefit or harm are unclear. Write “actor — action — target”. A lid protects contents; a form collects data; a notification reminds someone to act. For technical systems, specify the physical interaction. Mark useful, harmful, insufficient and unverified relationships.

**Cause-effect analysis** separates symptoms from the mechanism producing them. Associate each important causal link with an observation or a test. A chain of plausible explanations is not evidence by itself.

**Trimming** helps simplify a system. List an element's useful functions before removing it. Identify who takes over those functions or why they are no longer needed. Removing a check without preserving quality control loses a function.

**Inventive principles** suggest directions. Segmentation invites useful separation into parts; preliminary action moves preparation earlier; dynamics changes properties by operating mode; feedback adjusts an action using its result. Explain the concrete mechanism after naming the principle.

**The contradiction matrix** connects selected engineering parameters to candidate principles. Use a specified table version and a verified cell. Record what improves, what worsens and how the parameters were mapped. If the table is unavailable, principles can be chosen as heuristics, but cannot be presented as a retrieved matrix recommendation.

**Function-oriented search** looks for ways to deliver the required function in other fields. “How can we move liquid without a rotating unit?” may be more productive than searching only for another pump. Transferring a mechanism requires checking scale, materials, energy, environment and cost.

**Substance-field analysis and standard solutions** apply when an interaction can be represented through substances and a physical field. A numbered standard requires a verified source. **ARIZ, the Algorithm for Inventive Problem Solving**, provides a deeper route for difficult cases. A short discussion of contradictions is not a complete ARIZ analysis. A full run requires a specified version and its dependent steps.

## 06. Four worked examples

### Engineering: an enclosure that overheats

**Teaching conditions.** An electronic device operates in a dusty environment. Components must remain within the project's temperature limits while retaining dust protection. Heat dissipation and ambient temperature data are not yet available.

**Contradiction.** Open ventilation may improve cooling but creates a dust entry path. Sealing reduces that path but may restrict heat transfer. First measure dissipation and examine the existing heat path; a heat sink cannot be sized responsibly without those inputs.

**Solution directions.** Conduct heat to the enclosure wall through a suitable thermal interface; separate the hot component into another zone; reduce average power where operating requirements allow pauses. These are different mechanisms: conduction, spatial separation and an operating-mode change.

**Test.** Compare the critical component's temperature before and after the change at the same load and ambient temperature. Separately check dust protection, electrical insulation, service access and component temperature limits. Obtain thresholds from requirements and component documentation. Passing a thermal test does not automatically establish an enclosure's ingress rating.

**Decision.** Take the concept forward if both requirements hold; revise the heat path or operating mode if either fails. A concept is not yet manufacturing documentation.

### Business: tailored proposals without a queue

**Teaching conditions.** Every commercial proposal receives a manual specialist review. Accuracy matters, but response time is unpredictable. The proportion of genuinely non-standard requests is unknown.

**Model.** The specialist provides configuration accuracy. The queue is a harmful effect of concentrating all checks at one point. Preserve the control function rather than simply removing approval.

**Solution directions.** Create verified standard modules with clear applicability limits; separate standard and exceptional paths; collect mandatory parameters at the first contact. These use preliminary action, separation by condition and transfer of the checking function into composition rules.

**Test.** In a limited flow, compare time to a correct proposal, rework, errors and total labour across both manager and specialist. Agree which requests must always reach an engineer. Measure the speed of the useful outcome, not just the first reply.

**Potential failures.** A module becomes outdated, a request is misclassified or a customer cannot complete the questionnaire. Assign responsibility for updates, provide a clear route to a specialist and monitor exceptions. If the new controls cost more than the original queue, revise the concept.

### Advertising: a short message for a complex service

**Teaching conditions.** A company offers equipment diagnostics. Explaining its value in a short advertisement is difficult. The hypothesis is that the audience does not understand what it receives. Conversations and enquiries must still test that hypothesis.

**Contradiction.** Detail explains the outcome but overloads the advertisement. Brevity improves readability but may leave the promise empty. First establish whether the problem concerns understanding, audience selection, price or trust.

**Solution directions.** Show one anonymised, permission-cleared example of the deliverable; demonstrate the difference between a symptom and an identified cause; move supporting detail to the next step while retaining a specific promise in the advertisement. One piece of content both explains the service and helps the reader assess its usefulness.

**Audience perceptions.** TRIZ-RI's applied advertising materials discuss established audience perceptions. In this example, record those perceptions in actual respondents' words. Do not attribute them to everyone in an age, profession or other group without research.

**Test.** Compare understanding and enquiry quality under comparable placement conditions. Track whether expectations match the real service, alongside clicks. Do not use invented testimonials, unsupported figures or someone else's results. If the message promises more than the service provides, improve the offer or correct the promise.

### Everyday life: one desk, two activities

**Teaching conditions.** A desk serves both work and a hobby. Supplies must be close at hand but occupy the clear surface. A second desk is not an option.

**Model.** The same space needs to contain tools during the hobby and be clear during other work. The requirements occur at different times, making separation in time a candidate.

**Solution directions.** A removable tray holding a ready-to-use set; storage on a side surface; division into frequently and rarely used supplies. The first transfers preparation as a unit, the second changes location, and the third reduces occupied space.

**Test.** Try an ordinary box during a typical working week. Record setup and clearing time, missing items and perceived convenience. If carrying the box is awkward or there is nowhere to put it, the added burden matters. A successful concept fits the person's habits, not just the diagram.

## 07. Turn an idea into an experiment

Select concepts that meet the original requirements. Compare mechanism, effort, new risks and reversibility. Avoid precise scores based only on impressions. Sometimes the best next step is measuring an unknown parameter rather than building a prototype.

An experiment record includes:

- **Hypothesis:** which change should produce which result, and why.
- **Comparison:** the current mode, a control group or a comparable situation.
- **Measurement:** what will be observed, and how.
- **Success threshold:** a requirement or a criterion agreed in advance.
- **Guardrail:** what must not deteriorate, and when to stop.
- **Scope:** duration or sample sufficient for the intended conclusion.
- **Decision:** accept, revise, reject or collect missing evidence.

In advertising, do not declare a winner from random variation in a handful of clicks. In engineering, do not generalise one tested operating point to all conditions. For an everyday problem, personal comfort can be a valid outcome; identify it honestly as a subjective assessment.

![Problem-solving process](../models/problem-solving.en.svg)

The diagram separates the problem owner, analyst and test participant. One person may perform several roles. Unsuccessful tests can lead to model revision or a stop decision. This is a descriptive BPMN diagram: Business Process Model and Notation. It does not execute an automated workflow.

## 08. Working with an AI agent

Give the agent `SKILL.md` and the files in `references`. If the tool supports Skills installation, add the `triz` folder using its supported mechanism. In an ordinary chat, attach the files or paste the instructions. Copy the complete skill folder, including references and licenses. All 40 principles, the classical 39 × 39 matrix, 76 standards and a complete 40-step ARIZ-85C working route are available locally; no library or internet is needed to use them. The [offline reference map](../skills/triz/references/offline.md) explains file selection and scope. For a fully offline session, the AI itself must run locally.

Starting prompt:

> Use the attached TRIZ skill. Problem: [situation]. Desired result: [outcome]. Constraints: [list]. Known evidence: [facts]. First clarify the problem model. Propose different solution mechanisms and a minimal test. Do not invent measurements or matrix lookups.

If the agent immediately produces many ideas, ask which requirement each one preserves. If it names a principle, ask for the concrete change. If it proposes an experiment, ask what observation would disprove the hypothesis.

A useful result can be handed to another person: the inputs, unknowns, mechanism, constraints and next action are clear. Use an approved environment for confidential material. The skill itself does not require an external service.

For a step-by-step ARIZ-85C analysis, use the [offline walkthrough instructions](ariz.en.md). They explain the modes, all 40 ledger entries and local references. Step 7.3 requires local patent evidence; without it, that check remains blocked.

## 09. Worksheet

Copy and fill in:

1. Outcome and beneficiary:
2. Current state and supporting evidence:
3. Useful function and unwanted effect:
4. Constraints that cannot change:
5. Contradiction: if ___, then ___, but ___:
6. Ideal final result:
7. Resources already available:
8. Selected method and reason:
9. Concepts: change, mechanism, added burden:
10. Test: comparison, measurement, threshold, guardrail:
11. Observed result and decision:

Leave unknown fields blank or label them explicitly. “Proposed”, “tested” and “adopted” describe different states.

## 10. Sources and further reading

For foundations, start with Genrikh Altshuller's Find an Idea and the TRIZ textbook by A. I. Gasanov and colleagues. Consult the [Altshuller Foundation](https://www.altshuller.ru/triz/) for original texts; the [MATRIZ Knowledge Base](https://wiki.matriz.org/) and [TRIZ Body of Knowledge](https://aitriz.org/pages/triz) for the structure of the tools.

For advertising, [TRIZ-RI](https://www.triz-ri.ru/) provides applied material on framing communication tasks and working with established audience perceptions. This is a particular application tradition, not an interchangeable physical model.

For technical mechanisms, consult the [Oxford Creativity Effects Database](https://www.triz.co.uk/triz-effects-database). For further research, explore [ETRIA proceedings](https://etria.eu/portal/index.php/conference-papers-and-proceedings). The project's [source list](../skills/triz/references/sources.md) includes specific links, TRIZBench and existing open skill collections.

I welcome substantive corrections and examples that show both an idea and its validation. Share suggestions in the [project repository](https://github.com/kda7889/triz).

© 2026 Danila Kolesnikov. Original project materials: MIT License. External sources retain their own terms.
