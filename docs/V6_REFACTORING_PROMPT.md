# V6 refactoring prompt

## Role and objective

Act as a senior scientific author, evidence auditor, information designer, and
vector-figure engineer. Rebuild the anonymous NeurIPS 2026 manuscript
*From Quantum Coordination to Quantum Adoption: A Role-Separated Benchmark for
Distributed Human--AI Trust* as V6. Preserve the verified computational evidence
and official NeurIPS format while replacing the visual grammar of V5.

The result must read as an independent, submission-ready research article. It
must not refer to earlier papers, internal roadmaps, release generations, or a
sequence such as “paper 1/2/3”. Version labels may appear only in filenames and
reproducibility metadata, never in the scientific narrative.

## Evidence contract

1. Treat executable code, machine-readable result files, and primary literature
   as the evidence hierarchy. Never infer an advantage that is not directly
   supported by a reported contrast and interval.
2. Preserve all 30 paired seeds and 7,560 seed-level outcomes. Do not remove
   adapters, cells, roles, seeds, negative regions, null effects, or stress tests.
3. Keep the central quantitative boundary explicit: the full system improves
   over the strong classical baseline in the prespecified hard cell by
   +0.076 [0.070, 0.083], while the pooled/high-order/restricted cell is negative
   at -0.028 [-0.039, -0.018].
4. Preserve the role-separation evidence: analytical policy A, physical
   infrastructure I, and trust control T are distinct interventions; I is not
   intrinsically beneficial, and conditional I|A,T is negative.
5. State the scope boundary without euphemism: the benchmark is a synthetic,
   CPU simulation. It does not execute on a QPU, implement a quantum network,
   measure hardware noise, establish social trust, or validate a deployment.
6. Verify every figure, table, number, and citation against its source. Use
   “candidate”, “hypothesis”, or “open test” for unvalidated translations.

## Scientific narrative

The three-second reading order is:

**literature evolution → Q-CoTrust boundary audit → missing strategic-trust and
network-realism dimension → evidence-bounded validation agenda**.

Within 10–20 seconds, readers should be able to recover the individual papers,
the three role definitions, the causal cube, the hard-cell comparison, and the
negative or null regions.

Use compact, human academic prose in the style of a strong Nature/Science or
NeurIPS conceptual article. Prefer concrete verbs and qualified claims. Avoid
machine-like signposting, inflated novelty language, and workflow terms such as
“frozen”, “locked”, “snapshot”, “blueprint”, or “pipeline” in the manuscript.

## Figure design system

Replace the V5 PowerPoint/Visio grammar rather than recoloring it.

- Allocate roughly 75% of the visual field to warm white and pale blue-gray,
  15–20% to muted semantic colors, and no more than 5–10% to high-attention
  accents.
- Use deep navy instead of black. Historical literature is desaturated slate;
  quantum-method progression is muted periwinkle to spectral blue; physical
  infrastructure is muted cyan/teal; coral is reserved for an evidence gap,
  caution, or one future validation direction.
- Prefer whitespace, spatial proximity, translucent fields, and fine rules.
  Do not draw a rounded rectangle around every object. Do not nest panels inside
  cards.
- Replace thick cartoon arrows with thin trajectories, subtle curves, or
  translucent progression bands. Historical paths must recede. A stronger line
  is permitted only for the contribution path.
- Use role-based typography: figure title 10.5–11 pt at final size; panel heading
  9–9.5 pt; axis/section title 8–8.5 pt; core contribution 8–8.5 pt semibold;
  literature label 7.2–7.8 pt; paper/year and explanatory annotation 7–7.4 pt;
  legend/qualifier no smaller than 7 pt. Never impose one global minimum that
  collapses these levels.
- Use a single semantic-glyph family with fine navy outlines, low-chroma fills,
  minimal depth, no text baked into icons, and no decorative icon placement.

## Semantic graphics before layout

Design and validate the following editable vector assets before composing the
figures: selective-adoption hero, objective/circuit landscape, entangled agents,
physical pair-stock network, strategic trust ledger, abstention gate,
institutional review, and evidence horizon. Each glyph must encode a named
scientific concept, remain legible at thumbnail size, and have a transparent
background. Deliver SVG masters, PNG previews, a contact sheet, a palette proof,
and a provenance manifest.

## Required figure architecture

### Figure 1 — scientific landscape and evidence boundary

Build a real two-dimensional literature landscape, not a set of cards. Plot
small paper points or micro-glyphs with short labels and years. Use restrained
trajectories to show the evolution from quantum policies and entangled
coordination toward network realism and selective adoption. Give only Q-CoTrust
an explicit focal treatment. The missing strategic-trust/network dimension
should appear as a quiet evidence gap, not a bright dashed box.

Place a sparse comparison matrix to the right or below the landscape. Use light
rules, generous row spacing, small typography, and compact encoded marks. Avoid
an enclosing rounded box and avoid saturated column fills. Distinguish “modeled”,
“partial”, and “not evaluated” without implying a priority claim.

### Figure 2 — benchmark mechanism

Use one scene-first system view. Show two sites receiving private evidence, an
analytical coordination layer, a physical pair-stock layer, and a selective
trust-control gate that can use, abstain, or escalate. Role A/I/T must be readable
without three giant cards. Connectors should reflect information flow and
resource consumption rather than decoration.

### Figures 3–5 — quantitative evidence

Regenerate all plots directly from CSV evidence. Use a restrained statistical
grammar: thin rules, direct labels, aligned zero lines, one accent for the
prespecified contrast, equal visual status for negative and null effects, and no
default boxed legends. Show intervals and denominators. Never encode unmeasured
quantities.

### Figure 6 — evidence horizon

Replace the card grid with an evidence-horizon view separating what the current
simulation establishes from what requires hardware, network, strategic-agent,
human-subject, or institutional validation. Make the boundary more visually
salient than the speculative application domains.

## Tables, captions, and manuscript integration

- Use native LaTeX tables with booktabs, aligned decimals where practical,
  restrained semantic shading, and captions that state the estimator,
  denominator, uncertainty, and direction of improvement.
- Captions must explain how to read the figure and identify the source data; they
  must not repeat the paragraph or make unsupported novelty claims.
- Keep the main paper at or below nine pages before references in the official
  NeurIPS 2026 template.
- Apply one typography, palette, line-weight, panel-spacing, and highlight system
  across every figure and table.

## Verification and release

Run unit tests, reference-result verification, deterministic reproduction checks,
full figure regeneration, clean-room LaTeX compilation, font embedding checks,
SVG geometry/containment audits, PDF page inspection, and manuscript-wide visual
consistency review. Inspect all figures both standalone and at final printed
size. Deliver the compiled PDF, an upload-ready Overleaf ZIP, an anonymous code
and evidence ZIP, editable SVG/PDF/PNG figure sources, manifests, and a concise
release audit. A passing result requires evidence fidelity, not just clean
geometry.

