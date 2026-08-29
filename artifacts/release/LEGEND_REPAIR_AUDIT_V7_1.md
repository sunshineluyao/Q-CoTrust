# Legend and semantic-encoding repair audit — V7.1, updated for V7.4 Figure 1

## Root cause

The original V7 review checked whether a legend or direct label existed, but
did not verify that **every independent visual channel** was decoded. This
allowed partial keys to pass: Figure 3 explained adapter marker shape but not
method color/line, and Figure 4 explained communication marker shape while
leaving interval-conclusion and role colors implicit. Figure 1 likewise used
three literature-stream colors without an in-figure stream key. Caption-only
explanations were incorrectly treated as sufficient.

## Corrected semantic map

| Figure | Channel | Meaning now shown inside the figure |
|---|---|---|
| 1 | blue circle | quantum-policy and QMARL categorical layer |
| 1 | teal diamond | physical quantum-network and resource-stack categorical layer |
| 1 | violet triangle | strategic-trust and trust-aware MARL categorical layer |
| 1 | hot pink ring | Q-CoTrust cross-layer focal contribution |
| 2 | blue / teal / violet | A analytical / I infrastructure / T trust control |
| 3 | method color + line style | Full A+I+T, strong classical, eQMARL ideal, Trust-JMARL, MAPPO, and rule-based |
| 3 | marker shape/fill | Global, Claim, and Public adapters |
| 4a | blue / pink / slate | interval entirely above zero / entirely below zero / includes zero |
| 4a | circle / diamond | one-bit / restricted communication |
| 4b | color + shape | analytical / infrastructure / trust-control / full-system effect |
| 5 | method color + line style | MAPPO, eQMARL ideal, strong classical, and Full A+I+T |
| 6 | solid+filled / dashed+open | evaluated here / requires external evidence |
| 6 | teal / pink / violet | physical-network / strategic-agent / human-institutional external domain |

## Repairs

- Added a dedicated literature-layer color-and-shape key to Figure 1, separate
  from the evidence-coverage matrix key; V7.4 also removes ordinal meaning from
  vertical placement.
- Converted Figure 2's bottom sentence into a visible role-color legend.
- Added separate method and adapter legend bands to Figure 3.
- Added panel-specific, multi-channel keys to Figure 4.
- Added a method color/line key to Figure 5.
- Added evidence-status and external-domain keys to Figure 6.
- Updated captions to repeat, rather than substitute for, the in-figure keys.
- Hardened figure export code to fail closed on an interrupted or empty PDF/PNG
  write.

## Verification

- Six editable SVG masters and six vector PDFs regenerated from the existing
  governed evidence; no result value or estimand changed.
- All 13 unit tests pass and reference-evidence verification passes.
- All 257 live SVG text objects are explicitly classified; zero are
  unclassified.
- Compiled figure mapping resolves Figures 1–6 to pages 3, 4, 7, 8, 9, and 9.
- Final-size full-page inspection confirms that every legend is readable,
  separate from its plot/title/caption bands, and visually paired with its
  sample marks.
- Main content remains nine pages; references begin on page 10.

## Decision

**PASS after V7.1 legend repair.** The original missing-legend defect is
closed. The numerical evidence, uncertainty calculations, and claim boundary
are unchanged.
