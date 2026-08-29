# Q-CoTrust figure design system — V7 Spectral Quantum

## Visual thesis

V7 uses a cold, contemporary scientific field with recognizable editorial-
technical micro-scenes.  Scientific hierarchy remains authoritative: clip art
helps readers recognize objects and operations, while live vector labels,
connectors, data marks, and evidence-state grammar carry every claim.

## Named-role palette

| Token | Hex | Role |
|---|---:|---|
| background | `#F8FAFF` | cold near-white paper field |
| surface | `#EDF2FF` | quiet local field and low-emphasis fill |
| divider | `#D9E2F2` | guides, table bands, and separators |
| ink | `#0B1636` | text, axes, and technical outlines |
| slate | `#58677E` | qualifiers and historical context |
| quantum-primary | `#315EFB` | analytical quantum path and focal estimand |
| quantum-history | `#6F79F7` | earlier literature and secondary methods |
| network | `#00B8D4` | physical network and resource flow |
| network-dark | `#008FA8` | infrastructure structure and strong classical comparator |
| trust | `#8250DF` | strategic trust, certification, and governance |
| review | `#9A72E8` | review and capacity-limited escalation |
| dopamine-focal | `#FF3D8D` | Q-CoTrust, negative boundary, or one open evidence gap |

Area budget: 75–80% background/surface, 15–20% semantic color, and at
most about 5% dopamine focal color.  Large warm fills, ochre, beige, muted
brown, and archival paper tones are prohibited.

## Legend and self-decoding contract (V7.1 repair)

A caption may repeat an encoding, but it may not be the only place that
decodes it. Every non-obvious color, marker, fill, or line-style channel must
be either directly labeled at the mark or decoded in a protected in-figure
legend strip. A legend that explains only one channel (for example, adapter
shape) does not satisfy the contract when another channel (for example,
method color) remains implicit.

| Figure | In-figure semantic key |
|---|---|
| 1 | blue circle = quantum-policy/QMARL layer; teal diamond = physical-network layer; violet triangle = strategic-trust layer; pink ring = Q-CoTrust cross-layer focus; matrix symbols have a separate coverage key; vertical lanes are categorical rather than ordinal |
| 2 | blue A = analytical/pair-free; teal I = infrastructure/pair stock; violet T = trust/gating; outcome symbols remain directly labeled |
| 3 | color + line style = method; circle/square/triangle = adapter |
| 4a | blue/pink/slate = CI entirely above zero / entirely below zero / includes zero; circle/diamond = one-bit/restricted channel |
| 4b | periwinkle circle / teal square / violet triangle / spectral diamond = A / I / T / full-system contrast |
| 5 | color + line style = method in panel a; panels b–c use direct axis and certification-floor labels |
| 6 | solid + filled = evaluated here; dashed + open = external evidence required; teal/pink/violet = physical/strategic/human-institutional external domains |

Legend strips are borderless, separated from plot and caption bands, use the
same manuscript-compatible type family, and retain redundant geometry so the
figure remains interpretable in grayscale.

## Typography at final 5.5-inch insertion width

Figure text uses the manuscript-compatible Nimbus Roman / TeX Gyre Termes
family; mathematical text uses the manuscript math family.

| Role | Effective size | Weight |
|---|---:|---:|
| Panel label | 8.0–8.3 pt | bold |
| Figure/panel heading | 7.8–8.2 pt | semibold |
| Axis and core contribution | 7.2–7.6 pt | regular/semibold |
| Literature and row label | 6.6–7.2 pt | regular |
| Annotation and qualifier | 6.0–6.6 pt | regular |

Only panel labels, panel headings, and the core contribution may be bold.
Colored body text is avoided; colored keys, paths, nodes, or cell surfaces carry
semantic color.

## Geometry and connector grammar

- Primary final stroke: 0.65–0.80 pt.
- Secondary stroke: 0.45–0.60 pt.
- Historical/guide trajectory: 0.30–0.45 pt at reduced opacity.
- One focal trajectory or focal node per conceptual figure.
- Small open/tapered arrowheads terminate at named ports.
- No connector crosses a title, label, clip-art no-go zone, or plot viewport.
- Containers are used only for genuine boundaries; repeated rounded cards are
  prohibited.

## Technical clip-art lock

- Mode: original vector-first editorial technical micro-scenes.
- Viewpoint: orthographic with a consistent slight three-quarter character.
- Detail: medium, recognizable at 18–35 mm print width.
- Outline: dark navy, round caps/joins, 1.2–2.0 px at asset master scale.
- Surface: cool neutral fills with limited cobalt/cyan/violet structure.
- Focal accent: hot pink only on the Q-CoTrust hero or one evidence exception.
- No baked text, numbers, logos, dashboards, decorative robots, shields,
  certification badges, fake charts, or unsupported performance cues.
- Hiding the art layer must leave all labels, relationships, evidence states,
  and quantitative meaning intact.

## Quantitative figures and tables

Clip art is excluded from axes, data marks, confidence intervals, numeric cells,
and plot legends.  Positive, null, and negative conclusions are redundantly
encoded through position, marker fill, line style, printed values, and subtle
surface tint.  Tables remain native LaTeX with booktabs, no vertical rules,
increased row spacing, and no colored prose.

## Release gates

1. Three-second hierarchy test at 25% zoom.
2. Clip-art recognition test at 25 mm width.
3. Final-size typography, containment, and caption-clearance checks.
4. Grayscale and common color-vision checks with redundant encodings.
5. Standalone SVG/PDF plus compiled-page inspection.
6. Reproducible regeneration of every quantitative figure from governed CSVs.
7. Editable SVG masters, vector PDFs, PNG previews, manifest, provenance, and
   checksums for the complete visual package.
8. Encoding-completeness audit: inventory every color, marker, fill, and line
   style and verify that each is directly labeled or appears in an in-figure
   key at final manuscript size.
