# Release audit — V7.4 categorical-layer revision

## Required gates

- [x] V6 preserved; V7 built in a separate workspace
- [x] Spectral Quantum named-role palette and typography contract applied manuscript-wide
- [x] Six V7 figures and four native-LaTeX tables integrated
- [x] Figure 1A uses categorical modeled layers with no ordinal y-axis meaning
- [x] Every color, marker, fill, and line-style channel inventoried and locally decoded
- [x] Eleven original editable SVG technical clip-art masters with provenance and checksums
- [x] Frozen evidence and all 30 paired seeds preserved
- [x] Unit tests passed (13/13)
- [x] Governed result checksum verification passed
- [x] Fresh smoke run passed across primary, roles, trust-stress, and fidelity-stress suites
- [x] Independent seed-0 rerun matched exactly (252 metric rows; 480 learning rows)
- [x] Official NeurIPS 2026 style active; SHA-256 `c3fc2894e83d2517ca18b66741d6c595986d97957dc08ec08bb2125a7ec4555a`
- [x] All rendered figure numbers, labels, wrappers, assets, and pages resolved
- [x] Final log has no fatal error, overfull box, undefined citation/reference, duplicate label, or rerun request
- [x] Blank title/author PDF metadata; all fonts embedded; no Type 3 font
- [x] Nine-page main text retained; references begin on page 10
- [x] All 20 PDF pages rasterized and inspected
- [x] Clean-room Overleaf compilation and render comparison completed
- [x] Anonymous deterministic packages rebuilt and checksummed

## Reviewed non-blocking observations

- One underfull horizontal-box warning and two underfull vertical-box warnings correspond to natural paragraph justification and intentional float/page breaks; rendered inspection shows no visible defect.
- Matplotlib SVGs use standard axis clip paths; all marks and labels remain inside their viewports.
- A conservative rendered-geometry scanner reports path/text proximity around intentional markers, axes, semantic glyphs, and tinted table backgrounds. Original-resolution page review found no visible collision; the genuinely tight label placements detected during iteration were repaired and recompiled.
- The complete PDF has 20 pages because the mandatory checklist continues through page 20; the submission-counted main text remains nine pages.

**Release decision: PASS.**
