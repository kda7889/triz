# Offline use and reference map

Copy the entire `triz` folder, including references, scripts and licenses. The
skill does not call a remote service, require a library account, install packages
or download content during use. Your AI must itself run locally if the whole
session must be offline; a cloud chat still needs its own connection.

## Choose only the reference needed

| Task | Local material | Expected result |
|---|---|---|
| Frame a problem; functions, causes, resources, ideality, trimming, nine windows | [methods.md](methods.md) | A model and testable intervention |
| Transfer the method to business, advertising or daily life | [domains.md](domains.md) | Explicit assumptions about people and incentives |
| Explore all 40 inventive principles | [principles.md](principles.md) | Concrete mechanisms, not just principle names |
| Select classical technical parameters | [parameters.csv](parameters.csv) | Improving row and worsening column, with rationale |
| Look up a matrix cell | [matrix.csv](matrix.csv) | The actual cell in the bundled classical transcription |
| Model substances and fields; select from all 76 standards | [standards.md](standards.md) | Applicable transformation and its physical preconditions |
| Complete ARIZ step route | [ariz.md](ariz.md), [record](ariz-record.md) | All 40 numbered steps, justified branches and visible blockers |
| Conflict and separation tables | [ariz-tables.md](ariz-tables.md) | Nine conflict models and eleven physical transformations |
| Function-to-effect search and analogies | [effects.md](effects.md), [analogies](ariz-analogies.md) | 32 mechanism cards and five original teaching cases |
| Additional effects, imagination and evolution | [advanced.md](advanced.md) | Operating limits and search prompts |
| Record the result | [worksheet.md](worksheet.md) | Reusable analysis and experiment record |

Read sections on demand. Do not load the full matrix or all examples into every
conversation. External links in [sources.md](sources.md) are further reading,
not prerequisites. If your agent cannot read files, attach or paste the relevant
reference alongside SKILL.md. Do not imply that an unread attachment was used.

## Matrix lookup

The CSV has one row per ordered pair: **improving parameter first, worsening
parameter second**. It contains 1,521 pairs, including diagonal and empty cells.
Do not swap directions, invent principles for an empty cell or interpret an
empty cell as proof that no solution exists. Diagonal cells suggest examining
a physical contradiction; the diagonal alone does not establish one.

Optional deterministic lookup, with Python 3 and no third-party packages:

```sh
python scripts/matrix_lookup.py 1 3
```

Run from the copied skill folder. This returns principles 15, 8, 29, 34 for
improving 1 (weight of moving object), worsening 3 (length of moving object).
Without Python, read the matching CSV row directly. Explain why the real
requirements map to those parameters before using a cell. Report the edition
as the **classical 39-parameter matrix, bundled truinorva transcription** and
state both parameter numbers and names. Matrix 2003 is not bundled.

## Scope and limits

This is a self-contained practical toolkit, not an exhaustive encyclopedia of
every TRIZ school, scientific effect or industrial technology. The ARIZ working
route covers all 40 numbered steps in original instructional wording, with local
supporting references; it does not reproduce the canonical publication. Exact
source wording requires a lawfully supplied edition. The Foundation's full-work
republication terms are linked in [ariz.md](ariz.md).

Step 7.3 is a separate evidence requirement: supply a dated local patent corpus
or mark it blocked. Do not interpret the local methods package as a patent database.
All other evidence-dependent conclusions likewise retain their actual status. Online
access is not required by the procedure, but missing evidence cannot be fabricated.

Offline work cannot verify fresh prices, patents, regulations, material data or
new research. Use supplied evidence, identify what must be checked, and keep
ideas separate from validated results. Never invent a lookup or a measurement
to fill a gap. The methods and local references remain usable without those
external checks; implementation decisions may still depend on them.

Imported data and attribution: [third-party notices](../THIRD_PARTY_NOTICES.md).
