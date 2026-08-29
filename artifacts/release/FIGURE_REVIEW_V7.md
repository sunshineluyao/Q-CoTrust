# Independent figure and table review — V7.4 categorical-layer revision

## Decision

**PASS after the V7.4 categorical-layer revision and final-size inspection.** Figure 1A no longer uses a scalar-looking vertical axis. Its three horizontal lanes identify modeled literature layers and carry no high/low ranking; the only axis is an explicitly interpretive decision scope. Color is redundantly encoded by circle, diamond, triangle, and ring geometry. No visible clipping, illegible figure text, unsupported visual claim, misleading scale, or unresolved connector/label collision remains on the mapped manuscript pages.

| Visual | Purpose | Evidence state | Review |
|---|---|---|---|
| Fig. 1 | Three modeled literature layers → Q-CoTrust cross-layer synthesis | Interpretive selected synthesis | Categorical lanes replace the former y-axis; protected color-and-shape key and separate coverage-symbol key; technical micro-scenes anchor each layer |
| Fig. 2 | Private evidence → A/I/T roles → use/abstain/review | Method structure | Protected role-color key added; connectors remain fine and role-specific |
| Fig. 3 | Learning and hard-cell cross-adapter value | Observed/derived | Separate method color/line and adapter-marker keys; paired-seed uncertainty and off-scale oracle disclosure retained |
| Fig. 4 | Positive, null, and negative adoption regions plus role interactions | Derived paired contrasts | Panel-specific interval/channel and role keys added; printed values and zero rules preserve grayscale meaning |
| Fig. 5 | Reliability, visibility, net value, and pair use | Observed/derived | Method color/line key added; all tested points and intervals retained; no extrapolation implied |
| Fig. 6 | Evaluated core versus physical, strategic, human, and institutional validation | Evaluated versus open | Evidence-status and external-domain keys added; solid/dashed grammar and the scope boundary remain explicit |
| Tables 1–4 | Results, design boundary, role cube, and translation requirements | Method/observed/derived | Native LaTeX, booktabs, no vertical rules, restrained row tints, and increased row spacing |

## QA record

- All 257 live figure text objects carry an explicit containment classification; zero are unclassified.
- Concept SVGs pass the structural vector audit. Matplotlib masters contain expected axis clip paths and were inspected in standalone and final-page renders.
- The 11 text-free glyph masters intentionally contain no labels; their dedicated provenance/checksum manifest validates with files present.
- Data-figure qualifiers were raised so the final placed figure text meets the approximately 7 pt floor.
- The rendered geometry scanner reports conservative path/text candidates where curves, markers, legend samples, axes, semantic glyph strokes, or intended tinted rows approach text boxes. Each candidate class was reviewed at original resolution; none corresponds to a visible collision. The one new legend/axis proximity candidate in Figure 5 was checked in the standalone export and compiled page and has visible clearance.
