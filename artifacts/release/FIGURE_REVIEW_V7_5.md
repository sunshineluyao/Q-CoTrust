# Figure review — V7.5

## Manuscript map

| Figure | Page | Evidence type | Legend/encoding check | Review |
|---|---:|---|---|---|
| 1 Literature landscape | 3 | selected author-coded synthesis | color **and** shape identify policy, network, and trust layers; caption says vertical position is categorical | Pass |
| 2 Role-separated mechanism | 4 | method specification | A/I/T are directly labelled; private/public flows and choices use distinct line/shape grammar | Pass |
| 3 Learning and hard cell | 6 | 30-seed synthetic data | method line/color and adapter marker keys are in-figure; oracle status stated | Pass |
| 4 Boundary and roles | 7 | paired contrasts | sign color, communication marker, and role shape are decoded in-figure | Pass |
| 5 Stress tests | 8 | paired stress grids | method lines, metric axes, and certification floor are labelled | Pass |
| 6 Robot pilot | 9 | exact controls + finite-stock simulation | panel B uses direct protocol labels and marker key; panel C directly labels utility and pair use; crossed radio is decoded in figure/caption | Pass |
| 7 Evidence horizon | 15 | evidence-scope infographic | solid/filled evaluated versus dashed/open unevaluated; domain colors decoded | Pass |

## Robot figure review

- Panel A uses original vector technical clip art as architecture: supervisor,
  pre-shared pair, labelled triangle, two robot agents, crossed radio, and audit.
- Panel B prevents the quantum point from being read without the stronger
  message baselines.
- Panel C gives metric names, units, threshold, cost, mission conditions, seed
  count, and redundant marker/line encodings.
- The scope strip explicitly says no robot or QPU was run.
- Standalone PDF geometry audit passes. The final page-9 render was inspected at
  publication scale; labels remain readable and the figure does not collide
  with caption or body text.

## Automated-audit interpretation

Figure 1 and Figure 6 pass the strict standalone geometry checker. In inherited
Figures 2–5 and 7, the checker reports intentional marker/label adjacency,
filled legend swatches, and labelled boundary strokes as collisions. These
known V7 structures were manually rechecked in the final PDF; no visible text
occlusion, clipping, or legend ambiguity was found. The line-numbered manuscript
is not treated as a standalone figure by the checker because line numbers and
body leading create systematic false positives.
