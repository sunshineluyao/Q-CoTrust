#!/usr/bin/env python3
"""Build the deterministic anonymous GitHub release ZIP."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys
import zipfile


FIXED_TIME = (2020, 1, 1, 0, 0, 0)
PREFIX = "Q-CoTrust-Adoption-Benchmark-anonymous"
TOP_LEVEL = {
    ".gitignore",
    "CITATION.cff",
    "LICENSE",
    "LICENSE-DATA.md",
    "Makefile",
    "README.md",
    "pyproject.toml",
    "requirements.txt",
}
DIRECTORIES = {
    ".github",
    "artifacts/visual_v7",
    "artifacts/release",
    "artifacts/robot_pilot_v1",
    "configs",
    "docs",
    "figures_v7",
    "results/reference_v2",
    "results/robot_pilot_v1",
    "scripts",
    "src",
    "tests",
}
EXCLUDED_PARTS = {
    ".git",
    ".pytest_cache",
    "__pycache__",
    "pilot",
    "pilot2",
}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}
EXCLUDED_FILES = {
    "scripts/make_clip_art_v4.py",
    "scripts/make_concept_figures_v4.py",
    "scripts/make_release_manifest_v4.py",
    "scripts/make_concept_figures_v2.py",
    "scripts/make_clip_art_v3.py",
    "scripts/make_concept_figures_v3.py",
    "scripts/make_release_manifest_v3.py",
    "scripts/make_clip_art_v5.py",
    "scripts/make_concept_figures_v5.py",
    "scripts/make_release_manifest_v5.py",
    "scripts/make_paper_assets_v2.py",
    "src/qcotrust/figures.py",
    "src/qcotrust/figures_v3.py",
    "src/qcotrust/figures_v4.py",
    "src/qcotrust/figures_v5.py",
    "scripts/make_clip_art_v6.py",
    "scripts/make_concept_figures_v6.py",
    "scripts/make_release_manifest_v6.py",
    "scripts/make_paper_assets_v6.py",
    "src/qcotrust/figures_v6.py",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def selected(relative: Path) -> bool:
    if relative.as_posix() in EXCLUDED_FILES:
        return False
    if relative.as_posix() in TOP_LEVEL:
        return True
    if any(part in EXCLUDED_PARTS for part in relative.parts):
        return False
    if relative.suffix in EXCLUDED_SUFFIXES:
        return False
    text = relative.as_posix()
    if text.startswith("artifacts/release/"):
        return relative.name in {
            "EVIDENCE_LEDGER_V7.md",
            "FIGURE_REVIEW_V7.md",
            "RELEASE_AUDIT_V7.md",
            "VISUAL_CONSISTENCY_QA_V7.md",
            "VISUAL_RELEASE_REPORT_V7.md",
            "LEGEND_REPAIR_AUDIT_V7_1.md",
            "INTERDISCIPLINARY_REVISION_AUDIT_V7_2.md",
            "FIGURE1_CATEGORICAL_LAYER_AUDIT_V7_4.md",
            "figure_manifest_v7.json",
            "seed0_reproduction_comparison_v7.json",
            "ROBOT_PILOT_AUDIT_V7_5.md",
            "CLAIM_LEDGER_V7_5.md",
            "FIGURE_REVIEW_V7_5.md",
            "VISUAL_CONSISTENCY_QA_V7_5.md",
            "RELEASE_AUDIT_V7_5.md",
            "NINE_PAGE_AND_INTERDISCIPLINARY_AUDIT_V7_5.md",
        }
    return any(text == root or text.startswith(root + "/") for root in DIRECTORIES)


def collect(root: Path) -> list[Path]:
    entries = list(root.rglob("*"))
    symlinks = [path for path in entries if path.is_symlink()]
    if symlinks:
        raise ValueError(f"source tree contains symlink: {symlinks[0]}")
    return sorted(
        (path for path in entries if path.is_file() and selected(path.relative_to(root))),
        key=lambda path: path.relative_to(root).as_posix(),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output.resolve()
    if not root.is_dir():
        print(f"error: missing root {root}", file=sys.stderr)
        return 2
    try:
        files = collect(root)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(root).as_posix()
            info = zipfile.ZipInfo(f"{PREFIX}/{relative}", FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            mode = 0o755 if relative.startswith("scripts/") and path.suffix == ".py" else 0o644
            info.external_attr = (mode & 0xFFFF) << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    print(f"created={output}")
    print(f"files={len(files)}")
    print(f"sha256={sha256(output)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
