#!/usr/bin/env python3
"""Write the release manifest for the manuscript-matched V7 visual system."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "release" / "figure_manifest_v7.json"

ASSETS = [
    {
        "id": "fig1",
        "title": "Categorical selected-literature landscape and evidence-coverage boundary",
        "kind": "categorical selected-literature landscape",
        "evidence_status": "author-coded selected synthesis; not a systematic review",
        "source_script": "scripts/make_concept_figures_v7.py",
        "stem": "figures_v7/concept/fig_literature_positioning_v7",
    },
    {
        "id": "fig2",
        "title": "Role-separated distributed-trust mechanism",
        "kind": "semantic framework diagram",
        "evidence_status": "method specification; not an empirical result",
        "source_script": "scripts/make_concept_figures_v7.py",
        "stem": "figures_v7/concept/fig_general_framework_v7",
    },
    {
        "id": "fig3",
        "title": "Learning and cross-adapter hard-cell results",
        "kind": "statistical data figure",
        "evidence_status": "30 paired synthetic seeds; adapters aggregated within seed before bootstrap",
        "source_script": "src/qcotrust/figures_v7.py",
        "stem": "figures_v7/fig_learning_and_hard_cell_v7",
    },
    {
        "id": "fig4",
        "title": "Adoption boundary and separated role effects",
        "kind": "statistical data figure",
        "evidence_status": "paired contrasts and complete 2^3 role cube",
        "source_script": "src/qcotrust/figures_v7.py",
        "stem": "figures_v7/fig_boundary_and_roles_v7",
    },
    {
        "id": "fig5",
        "title": "Reliability and pair-visibility stress tests",
        "kind": "statistical data figure",
        "evidence_status": "prespecified synthetic stress grids; 30 paired seed-level means",
        "source_script": "src/qcotrust/figures_v7.py",
        "stem": "figures_v7/fig_stress_tests_v7",
    },
    {
        "id": "fig6",
        "title": "Human-supervised one-step K3 robot-rendezvous pilot",
        "kind": "hybrid protocol and statistical data figure",
        "evidence_status": "exact protocol controls plus 30-seed synthetic finite-stock simulation; no robot or QPU",
        "source_script": "scripts/make_robot_pilot_assets_v1.py",
        "stem": "figures_v7/fig_robot_rendezvous_pilot_v75",
    },
    {
        "id": "fig7",
        "title": "Evidence horizon and external validation directions",
        "kind": "evidence-boundary infographic",
        "evidence_status": "solid evaluated core; dashed candidate tests requiring new evidence",
        "source_script": "scripts/make_concept_figures_v7.py",
        "stem": "figures_v7/concept/fig_evidence_open_questions_v7",
    },
]


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def main() -> int:
    entries = []
    for spec in ASSETS:
        item = dict(spec)
        stem = item.pop("stem")
        item["artifacts"] = []
        for suffix in ("svg", "pdf", "png"):
            relative = f"{stem}.{suffix}"
            path = ROOT / relative
            if not path.is_file():
                raise FileNotFoundError(path)
            item["artifacts"].append(
                {"path": relative, "bytes": path.stat().st_size, "sha256": digest(path)}
            )
        entries.append(item)

    mapping = ROOT / "figures_v7" / "source_data_mapping_v7.json"
    clip_manifest = ROOT / "artifacts" / "visual_v7" / "clip-art-set" / "clip-art-manifest.json"
    design_system = ROOT / "artifacts" / "visual_v7" / "FIGURE_DESIGN_SYSTEM_V7.md"
    layer_coding = ROOT / "artifacts" / "visual_v7" / "FIGURE1_LAYER_CODING_V7_4.csv"
    clip_data = json.loads(clip_manifest.read_text(encoding="utf-8"))
    panel_by_asset = {
        "selective-adoption": "figure1",
        "objective-circuit": "figure1",
        "entangled-agents": "figure1",
        "strategic-trust-ledger": "figure1",
        "quantum-network-stock": "figure1-and-figure2",
        "abstention-gate": "figure2",
        "institutional-review": "figure2",
        "evidence-horizon": "figure7",
        "adapter-global-team": "figure2",
        "adapter-claim-verify": "figure2",
        "adapter-public-response": "figure2",
    }
    shape_ids = {
        "selective-adoption": ["private-sites", "selective-aperture"],
        "objective-circuit": ["objective-landscape", "variational-circuit"],
        "entangled-agents": ["agents", "paired-correlation"],
        "quantum-network-stock": ["network-topology", "pair-memory"],
        "strategic-trust-ledger": ["evidence-ledger", "strategic-branches"],
        "abstention-gate": ["confidence-aperture", "decision-branches"],
        "institutional-review": ["review-checkpoint", "auditable-outcome"],
        "evidence-horizon": ["established-region", "scope-boundary"],
        "adapter-global-team": ["distributed-sites", "shared-task"],
        "adapter-claim-verify": ["evidence-sheet", "comparison-lens"],
        "adapter-public-response": ["shared-event", "distributed-response"],
    }
    semantic_graphics = []
    clip_assets = []
    for asset in clip_data["assets"]:
        asset_id = asset["id"]
        semantic_graphics.append(
            {
                "concept": asset["concept"],
                "visual_encoding": asset["description"],
                "shape_ids": shape_ids[asset_id],
                "origin": "programmatic original vector",
                "evidence_implication": asset["evidence_boundary"] if "evidence_boundary" in asset else "Conceptual mechanism only; does not encode measured performance or deployment evidence.",
            }
        )
        clip_assets.append(
            {
                "id": asset_id,
                "concept": asset["concept"],
                "panel_id": panel_by_asset[asset_id],
                "source_type": "original-vector",
                "file": f"artifacts/visual_v7/clip-art-set/{asset['file']}",
                "alt_text": asset["alt_text"],
                "checksum_sha256": asset["checksum_sha256"],
            }
        )
    semantic_graphics.append(
        {
            "concept": "Human-supervised distributed-robot rendezvous",
            "visual_encoding": "A supervisor presets a value/risk gate, a pair is distributed before separation, two robot glyphs make one local K3 move without a message, and the outcome is audited afterward.",
            "shape_ids": ["human-supervisor", "pre-shared-pair", "labelled-k3", "distributed-robots", "crossed-radio", "post-mission-audit"],
            "origin": "programmatic original vector",
            "evidence_implication": "Exact game controls and simulated finite-stock evidence only; no motion, sensor, radio, robot, QPU, or participant evidence.",
        }
    )
    robot_svg = ROOT / "figures_v7" / "fig_robot_rendezvous_pilot_v75.svg"
    for asset_id, concept, alt_text in (
        (
            "robot-protocol-scene",
            "Human-supervised no-message rendezvous protocol",
            "A human supervisor presets a gate before a pair is shared and two robots separate on a labelled triangle without a decision-time message.",
        ),
        (
            "robot-pilot-data",
            "Exact communication controls and finite-stock adoption evidence",
            "Exact no-message, Bell, message, and full-information controls appear beside net-utility and pair-use results across visibility centers.",
        ),
    ):
        clip_assets.append(
            {
                "id": asset_id,
                "concept": concept,
                "panel_id": "figure6",
                "source_type": "original-vector",
                "file": robot_svg.relative_to(ROOT).as_posix(),
                "alt_text": alt_text,
                "checksum_sha256": digest(robot_svg),
            }
        )
    robot_mapping = ROOT / "artifacts" / "robot_pilot_v1" / "source_data_mapping_robot_pilot_v1.json"
    payload = {
        "manifest_version": "7.5",
        "interdisciplinary_revision_contract": {
            "paper_framing": "cooperative AI and responsible technology adoption",
            "quantitative_evidence_changed": True,
            "figure_geometry_changed": True,
            "interpretation_boundary": "normalized synthetic scenario utility is not stakeholder welfare, field benefit, or social trust",
        },
        "literature_axis_revision": {
            "vertical_encoding": "three categorical modeled layers with no ordinal high/low meaning",
            "horizontal_encoding": "interpretive decision scope from policy representation to selective adoption",
            "focal_encoding": "Q-CoTrust is a cross-layer convergence, not a higher-ranked literature point",
            "evidence_boundary": "author-coded selected synthesis; not a bibliometric embedding, systematic review, maturity scale, or priority claim",
        },
        "visual_system": "Low-chroma scientific palette, categorical semantic lanes, shape-redundant glyph grammar, thin trajectories, restrained typography, and explicit evidence boundaries",
        "iconography_mode": "hybrid-technical",
        "semantic_graphics": semantic_graphics,
        "hero_graphic": {
            "concept": "Selective adoption under private evidence",
            "shape_ids": ["private-sites", "correlation-field", "selective-aperture"],
        },
        "panel_graphics": {
            "figure1": ["objective-circuit", "quantum-network-stock", "strategic-trust-ledger", "selective-adoption"],
            "figure2": ["quantum-network-stock", "abstention-gate", "institutional-review"],
            "figure6": ["robot-protocol-scene", "robot-pilot-data"],
            "figure7": ["evidence-horizon", "institutional-review"],
        },
        "palette": {
            "ink": "#0B1636",
            "surface": "#EDF2FF",
            "primary": "#315EFB",
            "secondary": "#008FA8",
            "status_accent": "#FF3D8D",
            "divider": "#D9E2F2",
        },
        "technical_detail_plan": {
            "reading_order": "categorical literature layers to Q-CoTrust cross-layer synthesis, then role-separated mechanism, then evaluated-to-external evidence horizon",
            "panel_density": "semantic micro-scenes in concept panels; data and intervals only in quantitative panels",
            "clip_art_role": "original vector micro-scenes determine composition anchors and whitespace",
        },
        "clip_art_assets": clip_assets,
        "raster_disclosure": {
            "role": "supplementary technical illustration",
            "evidence_authority": "editable vector layer",
            "note": "The V7 release uses original vector micro-scenes only; no raster layer is embedded.",
        },
        "composition_mechanism": "Whitespace, three categorical literature lanes, thin convergence trajectories, and semantic micro-scenes establish hierarchy; repeated paper cards and scalar-looking vertical ranking are excluded.",
        "grayscale_encoding": "Line style, marker shape, interval position, labels, and solid-versus-dashed scope states redundantly encode every conclusion.",
        "legend_contract": {
            "rule": "Every non-obvious color, marker, fill, and line-style channel is directly labeled or decoded in a protected in-figure key; caption-only decoding is insufficient.",
            "figure1": "blue circle quantum-policy/QMARL; teal diamond physical network; violet triangle strategic trust; pink ring Q-CoTrust cross-layer focus; separate coverage-symbol key; vertical lanes are categorical",
            "figure2": "A analytical/pair-free; I infrastructure/pair stock; T trust/gating",
            "figure3": "method color/line plus adapter marker",
            "figure4": "panel-a interval conclusion plus channel marker; panel-b role color/shape",
            "figure5": "panel-a method color/line; panels b-c directly labeled metrics and certification floor",
            "figure6": "panel-b protocol marker/line key; panel-c direct utility and pair-use symbol labels; crossed radio means no decision-time message",
            "figure7": "evidence status plus external-domain color",
        },
        "quantitative_source_mapping": {
            "path": mapping.relative_to(ROOT).as_posix(),
            "sha256": digest(mapping),
        },
        "robot_pilot_source_mapping": {
            "path": robot_mapping.relative_to(ROOT).as_posix(),
            "sha256": digest(robot_mapping),
        },
        "clip_art_manifest": {
            "path": clip_manifest.relative_to(ROOT).as_posix(),
            "sha256": digest(clip_manifest),
        },
        "design_system": {
            "path": design_system.relative_to(ROOT).as_posix(),
            "sha256": digest(design_system),
        },
        "figure1_layer_coding": {
            "path": layer_coding.relative_to(ROOT).as_posix(),
            "sha256": digest(layer_coding),
        },
        "figures": entries,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
