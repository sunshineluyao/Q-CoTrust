#!/usr/bin/env python3
"""Build a deterministic, minimal, anonymous Overleaf ZIP for the manuscript."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys
import zipfile


FIXED_TIME = (2020, 1, 1, 0, 0, 0)
ROOT_FILES = [
    "main.tex",
    "neurips_2026.sty",
    "references.bib",
    "OVERLEAF_README.md",
    "checklist.tex",
]
SECTIONS = [
    "01_introduction.tex",
    "02_related_work.tex",
    "03_benchmark.tex",
    "04_experiments.tex",
    "05_results.tex",
    "06_discussion.tex",
    "07_conclusion.tex",
]
APPENDICES = [
    "a_quantum_details.tex",
    "b_full_results.tex",
    "c_reproducibility.tex",
    "d_application_translation.tex",
    "e_ethics.tex",
    "f_robot_pilot.tex",
]
TABLES = [
    "results_macros.tex",
    "hard_cell_results.tex",
    "boundary_results.tex",
    "role_cube.tex",
    "robot_pilot_macros.tex",
]
FIGURES = [
    "fig_literature_positioning_v7.pdf",
    "fig_literature_positioning_v7.svg",
    "fig_general_framework_v7.pdf",
    "fig_general_framework_v7.svg",
    "fig_learning_and_hard_cell_v7.pdf",
    "fig_learning_and_hard_cell_v7.svg",
    "fig_boundary_and_roles_v7.pdf",
    "fig_boundary_and_roles_v7.svg",
    "fig_stress_tests_v7.pdf",
    "fig_stress_tests_v7.svg",
    "fig_evidence_open_questions_v7.pdf",
    "fig_evidence_open_questions_v7.svg",
    "fig_robot_rendezvous_pilot_v75.pdf",
    "fig_robot_rendezvous_pilot_v75.svg",
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def collect(paper: Path) -> list[tuple[Path, str]]:
    items = [(paper / name, name) for name in ROOT_FILES]
    items += [(paper / "sections" / name, f"sections/{name}") for name in SECTIONS]
    items += [(paper / "appendices" / name, f"appendices/{name}") for name in APPENDICES]
    items += [(paper / "tabs" / name, f"tabs/{name}") for name in TABLES]
    items += [(paper / "figs" / name, f"figs/{name}") for name in FIGURES]
    missing = [path for path, _ in items if not path.is_file()]
    if missing:
        raise FileNotFoundError(missing[0])
    return sorted(items, key=lambda pair: pair[1])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    paper = args.paper.resolve()
    output = args.output.resolve()
    if not paper.is_dir():
        print(f"error: missing paper directory {paper}", file=sys.stderr)
        return 2
    try:
        files = collect(paper)
    except FileNotFoundError as error:
        print(f"error: missing required file {error}", file=sys.stderr)
        return 2
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, relative in files:
            info = zipfile.ZipInfo(relative, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o644 & 0xFFFF) << 16
            archive.writestr(
                info,
                path.read_bytes(),
                compress_type=zipfile.ZIP_DEFLATED,
                compresslevel=9,
            )
    print(f"created={output}")
    print(f"files={len(files)}")
    print(f"sha256={sha256(output)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
