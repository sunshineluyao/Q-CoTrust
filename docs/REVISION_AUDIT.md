# Camera-ready revision audit

Prepared October 3, 2026 (Asia/Shanghai) for Luyao Zhang, Duke Kunshan University. This report records validation and its scope; it does not establish acceptance or deployment readiness.

The interdisciplinary argument connects Nobel-recognized experimental nonlocality with dispersed knowledge, transaction costs and institutional monitoring. Original works and official prize records identify those foundations. The benchmark operationalizes narrower information, price and control comparisons; it does not validate Hayek, Coase or Ostrom, measure welfare or predict a future Nobel Prize.

| Check | Result | Evidence and scope |
|---|---|---|
| Original evidence | PASS | Reference and robot-pilot checksums verified; every original figure and positive/null/negative region retained |
| Code tests | PASS | 23 tests including six additional technical checks; `audit/unit_tests.txt` |
| Fresh reproduction | PASS | Eight roles × three adapters for seed 0: 24 rows, zero mismatches at 10⁻⁹ tolerance; maximum absolute difference 4.927136476595706×10⁻¹¹; 4.105 seconds |
| Independent numerical checks | PASS | All 3,312 original summary rows recomputed, maximum mean discrepancy 6×10⁻¹¹; paired contrasts and weighted classical/quantum ceilings checked independently |
| Additional sensitivity | PASS | 18 price conditions plus five review-success conditions, sharing the default; 30 paired seeds, three adapters, matched 001/101/111 methods; 3,240 distinct evaluations, 2,970 new fits and 270 reused originals |
| Bibliography | PASS | All 30 references verified against publisher metadata, primary proceedings/preprints, AEA or Nobel records; Tan DOI and canonical title corrected |
| Definitions and research agenda | PASS | Appendix H terminology/foundations; Appendix I proposed questions, units, designs, practical value, governance requirements and dependencies |
| Author and venue | PASS | Supplied Luyao Zhang affiliation, address and email; official NeurIPS 2026 style active; nine main pages, references begin on page 10 |
| Figure inventory | PASS | All eight figures resolve to label, number, page, source wrapper and editable SVG/PDF masters |
| SVG containment | PASS | 322 classified text elements: four container-bound, 318 intentionally free, zero failures; positive and deliberately negative renderer fixtures behave correctly |
| Vector structure | PASS after review | No embedded raster or clipped text. Intentional Matplotlib axes clipping flagged by the structural auditor is reviewed explicitly in `svg_structure_review.json` |
| Figure geometry | PASS | Zero findings on every figure page at default 7 pt font, 1 pt text gap, .75 pt vector padding and 4 pt caption-gap thresholds |
| Full-page inspection | PASS | All 28 pages rendered and inspected; role cube, terminology, foundations, roadmap and checklist remain legible |
| Stable LaTeX log | PASS with disclosed warnings | No fatal errors, missing glyphs, undefined references/citations, duplicate labels, rerun requests or overfull boxes; underfull warnings inspected individually |
| Fonts | PASS with renderer caveat | Every listed font embedded. Poppler warns about some embedded Matplotlib/CFF font types; successful full-page rendering and the independent rebuild comparison verify appearance |
| Independent rebuild | PASS | Extracted source compiles independently; all 28 rasterized pages match exactly at 120 dpi; zero geometry findings in the independent PDF |
| Package integrity | See `audit/package_validation.json` | Safe paths; no symlinks, build caches or private review attachments; deterministic ZIP checksums |

The original `111−000 = +.076 [.070,.083]` full-system gain includes classical controls. The matched `111−001 = −.003 [−.009,+.003]` result is unresolved at original prices. Adding finite infrastructure to ideal analytical correlation and controls gives `111−101 = −.024 [−.032,−.016]`; negative intervals persist at zero pair price in the tested grid. Configurations 100/101 are unrealizable nonlocal counterfactuals, not deployable alternatives. Some cheaper-pair settings have positive matched intervals; these are exploratory pointwise findings, not universal or continuously identified thresholds.

The sensitivity grids are not a full pair-price × review-price × review-quality factorial. Adapter means are averaged within seed before bootstrapping; three adapters do not turn 30 seed units into 90 replications. The sensitivity CSV was recovered from the complete saved unique-run cache and verified to regenerate the existing summary byte-for-byte; recovery was not counted as new training. Undefined mean visibility is retained when no pair was used.

The K3 pilot retains exact classical no-message success 5/9, ideal Bell success 7/12, one-way one-bit success 2/3 and two-way one-bit-each success 7/9. Prices, review quality and normalized utility are specified simulation parameters. No people, deployed AI, robots, QPU, physical network, legitimacy or stakeholder welfare are observed. Review is eligibility-limited and has no shared queue or quota.

The fresh reproduction used Python 3.12.14 on x86-64 Linux CPU. Original receipts record 1,277 seconds for the reference run and approximately 171.4 seconds for the additional sensitivity run; these are not new timing estimates. Peak memory was not instrumented in the archived run, and the checklist discloses this limitation.

Both GitHub repositories are author-controlled and currently private. Direct updates were authorized. Public repository visibility and formal conference submission remain separate author decisions. AI-assisted drafting, code and layout work are disclosed; the author retains responsibility for the interpretation and submission.
