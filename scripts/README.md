# Rebuilding the reading editions

The editable sources are `docs/guide.*.md`, `scripts/build_visuals.py` and the generated BPMN models. Build tools are not required to use the skill.

1. Use Python 3.11+ with `reportlab` and `Pillow`, Node.js, and Chrome or Chromium.
2. Install `bpmn-js` and `@resvg/resvg-js` in a separate dependency directory.
3. From the repository root, run:

```text
python scripts/build_visuals.py
python scripts/build_ariz_model.py
node scripts/render_visuals.cjs <dependency-directory> <chrome-executable>
python scripts/build_pdf.py
```

For a custom font location, pass `--font-dir <directory>` containing `DejaVuSans.ttf` and `DejaVuSans-Bold.ttf`. Windows defaults to Segoe UI; Linux defaults to DejaVu Sans.

Review all changed exports before committing. The diagram generator is the source of the two translated models: edit it to preserve synchronisation. BPMN IDs are stable across translations. Models are descriptive (`isExecutable="false"`), with manual decisions rather than deployment expressions.

`build_ariz_model.py` maintains the detailed ARIZ map inside the portable skill.
Run `python scripts/check.py` and `python scripts/check_ariz.py` to verify links,
coverage, model reachability and required revision paths. These checks do not
substitute for testing the instructions on actual problems or reviewing diagrams.

The renderer checks that bpmn-js imports each model without warnings. Recheck flow logic as well: the successful test reaches the adopted decision; an unsuccessful test reaches revision or a stop; revision returns to the problem model. Browser profiles use a dedicated system temporary directory and are removed after rendering. Keep private review artifacts outside the public repository.
