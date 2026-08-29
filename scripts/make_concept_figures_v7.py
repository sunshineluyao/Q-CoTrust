#!/usr/bin/env python3
"""Build the V7 conceptual figures from the validated semantic SVG family.

The compositions deliberately avoid card grids and thick arrows.  All figure
text is classified as free-standing for containment audit, and every label is
assigned a semantic typography role rather than a global minimum size.
"""

from __future__ import annotations

from html import escape
import hashlib
import json
from pathlib import Path
import re
import subprocess

from PIL import Image


PAPER = "#F8FAFF"
MIST = "#EDF2FF"
HAZE = "#D9E2F2"
INK = "#0B1636"
SLATE = "#58677E"
PERIWINKLE = "#6F79F7"
SPECTRAL = "#315EFB"
CYAN = "#00B8D4"
TEAL = "#008FA8"
CORAL = "#FF3D8D"
OCHRE = "#9A72E8"
VIOLET = "#8250DF"
WHITE = "#FFFFFF"

ROOT = Path("figures_v7/concept")
CLIP = Path("artifacts/visual_v7/clip-art-set/assets")
FONT = "Nimbus Roman No9 L, Nimbus Roman, TeX Gyre Termes, Times New Roman, serif"

# SVG units are scaled from a 7.2-inch master to the 5.5-inch NeurIPS text
# block.  One unit therefore renders at roughly 0.55 pt in the paper.
TYPE = {
    "figure_title": (19.6, 500),   # 10.8 pt final
    "panel": (16.7, 600),          # 9.2 pt
    "section": (14.9, 600),        # 8.2 pt
    "core": (14.9, 600),           # 8.2 pt
    "label": (13.6, 500),          # 7.5 pt
    "annotation": (12.9, 400),     # 7.1 pt
    "qualifier": (12.7, 400),      # 7.0 pt
    # Figure 1 uses a 900-unit canvas at the same 7.2-inch master width.
    # These roles preserve the manuscript-scale hierarchy used by the other
    # figures after the wider viewBox is reduced to the NeurIPS text block.
    "literature_title": (24.5, 500),
    "literature_panel": (20.9, 600),
    "literature_section": (18.6, 600),
    "literature_core": (18.6, 600),
    "literature_label": (17.0, 500),
    "literature_note": (15.9, 400),
}

_STEM = "figure"
_TEXT_INDEX = 0


def begin(stem: str) -> None:
    global _STEM, _TEXT_INDEX
    _STEM = stem
    _TEXT_INDEX = 0


def _text_id() -> str:
    global _TEXT_INDEX
    _TEXT_INDEX += 1
    return f"txt-{_STEM}-{_TEXT_INDEX:03d}"


def text(x: float, y: float, value: str, role: str = "annotation", *,
         color: str = INK, anchor: str = "start", weight: int | None = None,
         italic: bool = False, letter: float = 0,
         container: str | None = None, padding: float = 0) -> str:
    size, default_weight = TYPE[role]
    actual_weight = default_weight if weight is None else weight
    style = "italic" if italic else "normal"
    containment = (
        f'data-container="{container}" data-padding="{padding}"'
        if container else 'data-containment="free"'
    )
    return (
        f'<text id="{_text_id()}" {containment} x="{x}" y="{y}" '
        f'font-family="{FONT}" font-size="{size}" font-weight="{actual_weight}" '
        f'font-style="{style}" fill="{color}" text-anchor="{anchor}" '
        f'letter-spacing="{letter}">{escape(value)}</text>'
    )


def multiline(x: float, y: float, lines: list[str], role: str = "annotation", *,
              color: str = INK, anchor: str = "start", weight: int | None = None,
              leading: float = 1.20) -> str:
    size, default_weight = TYPE[role]
    actual_weight = default_weight if weight is None else weight
    spans = []
    for index, value in enumerate(lines):
        dy = 0 if index == 0 else size * leading
        spans.append(f'<tspan x="{x}" dy="{dy}">{escape(value)}</tspan>')
    return (
        f'<text id="{_text_id()}" data-containment="free" x="{x}" y="{y}" '
        f'font-family="{FONT}" font-size="{size}" font-weight="{actual_weight}" '
        f'fill="{color}" text-anchor="{anchor}">{"".join(spans)}</text>'
    )


def rotated_text(x: float, y: float, value: str, angle: float, role: str = "annotation", *,
                 color: str = INK, anchor: str = "middle", weight: int | None = None) -> str:
    size, default_weight = TYPE[role]
    actual_weight = default_weight if weight is None else weight
    return (
        f'<text id="{_text_id()}" data-containment="free" x="{x}" y="{y}" '
        f'transform="rotate({angle} {x} {y})" font-family="{FONT}" '
        f'font-size="{size}" font-weight="{actual_weight}" fill="{color}" '
        f'text-anchor="{anchor}">{escape(value)}</text>'
    )


def line(x1: float, y1: float, x2: float, y2: float, *, color: str = HAZE,
         sw: float = 1, opacity: float = 1, dash: str | None = None,
         marker: str | None = None) -> str:
    dashed = f' stroke-dasharray="{dash}"' if dash else ""
    end = f' marker-end="url(#{marker})"' if marker else ""
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
        f'stroke-width="{sw}" opacity="{opacity}" stroke-linecap="round"{dashed}{end}/>'
    )


def circle(cx: float, cy: float, r: float, *, fill: str = WHITE,
           stroke: str = INK, sw: float = 1.2, opacity: float = 1) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" opacity="{opacity}"/>'
    )


def rect(x: float, y: float, width: float, height: float, *, fill: str = WHITE,
         stroke: str = "none", sw: float = 0, opacity: float = 1,
         rx: float = 0) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"/>'
    )


def polygon(points: str, *, fill: str, stroke: str, sw: float = 1,
            opacity: float = 1) -> str:
    return (
        f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" opacity="{opacity}" stroke-linejoin="round"/>'
    )


def literature_marker(kind: str, x: float, y: float) -> str:
    """Redundant color-and-shape coding for the Figure 1 literature layers."""
    if kind == "quantum":
        return circle(x, y, 5.0, fill=SPECTRAL, stroke=PAPER, sw=1.35)
    if kind == "physical":
        return polygon(
            f"{x},{y-5.8} {x+5.8},{y} {x},{y+5.8} {x-5.8},{y}",
            fill=TEAL, stroke=PAPER, sw=1.25,
        )
    if kind == "strategic":
        return polygon(
            f"{x},{y-6.2} {x+6.0},{y+4.9} {x-6.0},{y+4.9}",
            fill=VIOLET, stroke=PAPER, sw=1.25,
        )
    if kind == "focal":
        return (
            circle(x, y, 10.0, fill=CORAL, stroke=PAPER, sw=2.0)
            + circle(x, y, 3.5, fill=PAPER, stroke=PAPER, sw=0)
        )
    raise ValueError(f"unknown literature marker: {kind}")


def path(d: str, *, fill: str = "none", stroke: str = HAZE, sw: float = 1,
         opacity: float = 1, dash: str | None = None, marker: str | None = None) -> str:
    dashed = f' stroke-dasharray="{dash}"' if dash else ""
    end = f' marker-end="url(#{marker})"' if marker else ""
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
        f'opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round"{dashed}{end}/>'
    )


def role_badge(x: float, y: float, letter: str, color: str, label: str) -> str:
    return (
        circle(x, y, 10, fill=WHITE, stroke=color, sw=1.6)
        + text(x, y + 4.4, letter, "label", color=color, anchor="middle", weight=600)
        + text(x + 17, y + 4.4, label, "label", color=INK)
    )


def _asset_inner(asset_id: str) -> str:
    source = (CLIP / f"{asset_id}.svg").read_text(encoding="utf-8")
    match = re.search(r"<svg[^>]*>(.*)</svg>\s*$", source, flags=re.S)
    if not match:
        raise ValueError(f"cannot parse asset {asset_id}")
    return re.sub(r"<title>.*?</title>", "", match.group(1), flags=re.S)


def asset(asset_id: str, x: float, y: float, width: float, *, opacity: float = 1) -> str:
    scale = width / 240
    namespace = f"{_STEM}-{asset_id}-{int(x)}-{int(y)}"
    inner = _asset_inner(asset_id)
    ids = set(re.findall(r'id="([^"]+)"', inner))
    for old in sorted(ids, key=len, reverse=True):
        new = f"{namespace}-{old}"
        inner = inner.replace(f'id="{old}"', f'id="{new}"')
        inner = inner.replace(f'url(#{old})', f'url(#{new})')
    return f'<g id="asset-{namespace}" transform="translate({x} {y}) scale({scale})" opacity="{opacity}">{inner}</g>'


def svg_doc(width: int, height: int, body: str, title_value: str, *,
            pixel_master: bool = False) -> str:
    physical_height = 7.2 * height / width
    width_attr = str(width) if pixel_master else "7.2in"
    height_attr = str(height) if pixel_master else f"{physical_height:.3f}in"
    lane_defs = f'''
    <linearGradient id="lane-violet" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{VIOLET}" stop-opacity=".085"/>
      <stop offset="1" stop-color="{VIOLET}" stop-opacity=".016"/>
    </linearGradient>
    <linearGradient id="lane-teal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{TEAL}" stop-opacity=".075"/>
      <stop offset="1" stop-color="{TEAL}" stop-opacity=".014"/>
    </linearGradient>
    <linearGradient id="lane-blue" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{SPECTRAL}" stop-opacity=".070"/>
      <stop offset="1" stop-color="{SPECTRAL}" stop-opacity=".012"/>
    </linearGradient>''' if pixel_master else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width_attr}" height="{height_attr}" viewBox="0 0 {width} {height}" role="img">
  <title>{escape(title_value)}</title>
  <defs>
    <marker id="open-arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M1 1L7 4L1 7" fill="none" stroke="context-stroke" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <linearGradient id="progression-band" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0" stop-color="{PERIWINKLE}" stop-opacity=".03"/>
      <stop offset=".68" stop-color="{SPECTRAL}" stop-opacity=".11"/>
      <stop offset="1" stop-color="{TEAL}" stop-opacity=".08"/>
    </linearGradient>
    <radialGradient id="focal-halo">
      <stop offset="0" stop-color="{CORAL}" stop-opacity=".24"/>
      <stop offset="1" stop-color="{CORAL}" stop-opacity="0"/>
    </radialGradient>{lane_defs}
  </defs>
  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  {body}
</svg>
'''


def literature_figure() -> str:
    begin("literature-positioning-v7")
    out: list[str] = []
    out += [
        text(28, 34, "From quantum coordination to evidence-bounded adoption", "literature_title"),
        text(28, 59, "Selected literature is organized by modeled layer and decision scope—not by maturity or claimed priority.", "literature_note", color=SLATE),
        text(28, 92, "A", "literature_panel", color=SPECTRAL),
        text(56, 92, "Scientific landscape · categorical layers", "literature_panel"),
        text(638, 92, "B", "literature_panel", color=SPECTRAL),
        text(666, 92, "Evidence coverage", "literature_panel"),
        line(630, 78, 630, 500, color=HAZE, sw=1.15),
    ]

    # Three categorical literature layers replace the former scalar-looking
    # vertical axis.  Vertical position now carries no ordinal meaning.
    out += [
        '<rect x="36" y="112" width="510" height="78" rx="8" fill="url(#lane-violet)"/>',
        '<rect x="36" y="207" width="510" height="78" rx="8" fill="url(#lane-teal)"/>',
        '<rect x="36" y="302" width="510" height="86" rx="8" fill="url(#lane-blue)"/>',
        rotated_text(18, 246, "modeled layer · categorical", -90, "literature_section", color=SLATE),
    ]

    # Technical clip art is architectural: one semantic object anchors each
    # modeled layer, while the adoption glyph defines the convergence gateway.
    out += [
        asset("strategic-trust-ledger", 43, 119, 67, opacity=.70),
        asset("quantum-network-stock", 43, 214, 67, opacity=.70),
        asset("objective-circuit", 43, 309, 67, opacity=.68),
        asset("selective-adoption", 553, 119, 52, opacity=.58),
        multiline(118, 143, ["Strategic trust", "adoption control"], "literature_section", color=INK, leading=1.08),
        multiline(118, 238, ["Physical network", "resource constraints"], "literature_section", color=INK, leading=1.08),
        multiline(118, 333, ["Quantum policy", "coordination"], "literature_section", color=INK, leading=1.08),
    ]

    # Thin within-layer trajectories converge on the cross-layer contribution.
    out += [
        path("M278 344C350 344 440 344 508 344", stroke=PERIWINKLE, sw=1.55, opacity=.76),
        path("M405 249C462 249 508 249 565 249", stroke=TEAL, sw=1.35, opacity=.72, marker="open-arrow"),
        path("M440 154C496 154 535 192 568 238", stroke=VIOLET, sw=1.35, opacity=.72, marker="open-arrow"),
        path("M505 344C546 328 566 287 573 260", stroke=PERIWINKLE, sw=1.50, opacity=.76, marker="open-arrow"),
    ]

    quantum_points = [
        (278, "Jerbi", "2021", 310),
        (324, "Yun", "2022", 364),
        (370, "Park", "2023", 310),
        (416, "eQMARL", "2025", 364),
        (462, "Gardiner", "2026", 310),
        (508, "Dahia", "2026", 364),
    ]
    for x, name_value, year_value, label_y in quantum_points:
        out.append(literature_marker("quantum", x, 344))
        out.append(multiline(x, label_y, [name_value, year_value], "literature_note", color=INK, anchor="middle", leading=1.02))

    out += [
        literature_marker("physical", 405, 249),
        text(405, 230, "Wehner / Khatri", "literature_label", color=INK, anchor="middle"),
        text(405, 272, "network stack · 2018–21", "literature_note", color=SLATE, anchor="middle"),
        literature_marker("strategic", 440, 154),
        text(425, 135, "Rabby / Barroso", "literature_label", color=INK, anchor="end"),
        text(425, 177, "trust-aware · 2024–25", "literature_note", color=SLATE, anchor="end"),
    ]

    # Current benchmark: a single focal halo marks cross-layer synthesis.
    out += [
        '<ellipse cx="575" cy="249" rx="43" ry="39" fill="url(#focal-halo)"/>',
        literature_marker("focal", 575, 249),
        text(622, 196, "Q-CoTrust", "literature_label", color=INK, anchor="end", weight=600),
        path("M205 410H600", stroke=SLATE, sw=1.05, opacity=.68, marker="open-arrow"),
        text(205, 435, "policy representation", "literature_note", color=SLATE),
        text(598, 435, "selective adoption", "literature_note", color=SLATE, anchor="end"),
        text(402, 460, "decision scope · interpretive", "literature_section", color=SLATE, anchor="middle"),
    ]

    # Sparse comparison matrix.
    out += [
        text(640, 119, "Coverage within this selected set", "literature_note", color=SLATE),
        text(640, 149, "Study line", "literature_section", color=INK),
    ]
    columns = [(780, "A"), (807, "E"), (834, "I"), (861, "T"), (888, "B")]
    for x, letter_value in columns:
        out.append(text(x, 149, letter_value, "literature_section", color=SLATE, anchor="middle"))
        out.append(line(x, 158, x, 392, color=HAZE, sw=.75, opacity=.72))
    rows = [
        (177, "Quantum policies", ["full", "none", "none", "none", "none"]),
        (211, "QMARL / QMACN", ["full", "partial", "none", "none", "none"]),
        (245, "eQMARL", ["full", "full", "partial", "none", "none"]),
        (279, "Entangled MARL", ["full", "full", "none", "none", "partial"]),
        (313, "Quantum networks", ["none", "partial", "full", "none", "partial"]),
        (347, "Trust-aware MARL", ["partial", "none", "none", "full", "partial"]),
        (381, "Q-CoTrust", ["full", "full", "partial", "full", "full"]),
    ]
    out.append('<rect id="figure1-row-focus" x="636" y="362" width="261" height="35" fill="#315EFB" fill-opacity=".055"/>')
    for y, label_value, values in rows:
        row_role = "literature_label" if label_value == "Q-CoTrust" else "literature_note"
        row_container = "figure1-row-focus" if label_value == "Q-CoTrust" else None
        out.append(text(640, y + 5, label_value, row_role, color=INK, weight=600 if label_value == "Q-CoTrust" else 500, container=row_container))
        out.append(line(640, y + 15, 896, y + 15, color=HAZE, sw=.65, opacity=.68))
        for (x, _), value in zip(columns, values):
            if value == "full":
                out.append(circle(x, y, 4.2, fill=SPECTRAL, stroke=SPECTRAL, sw=.8))
            elif value == "partial":
                out.append(circle(x, y, 4.3, fill=WHITE, stroke=TEAL, sw=1.2))
                out.append(path(f"M{x} {y-4.3}A4.3 4.3 0 0 0 {x} {y+4.3}Z", fill=TEAL, stroke="none", sw=0, opacity=.48))
            else:
                out.append(line(x - 3.7, y, x + 3.7, y, color=HAZE, sw=1.1))
    out += [
        circle(644, 421, 4.0, fill=SPECTRAL, stroke=SPECTRAL, sw=.8),
        text(654, 426, "explicit", "literature_note", color=SLATE),
        circle(718, 421, 4.1, fill=WHITE, stroke=TEAL, sw=1.15),
        path("M718 416.9A4.1 4.1 0 0 0 718 425.1Z", fill=TEAL, stroke="none", sw=0, opacity=.48),
        text(728, 426, "partial", "literature_note", color=SLATE),
        line(792, 421, 800, 421, color=HAZE, sw=1.2),
        text(809, 426, "not evaluated", "literature_note", color=SLATE),
        text(640, 455, "A policy · E entanglement · I pair stock", "literature_note", color=SLATE),
        text(640, 476, "T trust gate · B boundary audit", "literature_note", color=SLATE),
    ]

    # Protected legend strip: color and shape redundantly encode the three
    # categories; the pink ring denotes the focal cross-layer contribution.
    out += [
        line(36, 480, 600, 480, color=HAZE, sw=.8, opacity=.82),
        literature_marker("quantum", 50, 503),
        text(63, 508, "quantum policy / QMARL", "literature_note", color=SLATE),
        literature_marker("physical", 248, 503),
        text(261, 508, "physical network", "literature_note", color=SLATE),
        literature_marker("strategic", 399, 503),
        text(412, 508, "strategic trust", "literature_note", color=SLATE),
        literature_marker("focal", 529, 503),
        text(547, 508, "Q-CoTrust", "literature_note", color=SLATE),
        text(600, 539, "Layers are categorical; horizontal distances are interpretive.", "literature_note", color=SLATE, anchor="end", italic=True),
    ]
    return svg_doc(900, 560, "".join(out), "Categorical selected-literature landscape and evidence-coverage matrix", pixel_master=True)


def framework_figure() -> str:
    begin("general-framework-v7")
    out: list[str] = [
        text(24, 28, "Role-separated coordination with selective adoption", "figure_title"),
        text(24, 48, "Private evidence flows through distinct analytical, infrastructure, and trust-control mechanisms.", "qualifier", color=SLATE),
        text(38, 78, "1  Private evidence", "panel"),
        text(210, 78, "2  Role-separated mechanisms", "panel"),
        text(538, 78, "3  Selective action", "panel"),
        line(188, 66, 188, 342, color=HAZE, sw=.9),
        line(520, 66, 520, 342, color=HAZE, sw=.9),
    ]

    # Shared event and local observations.
    out += [
        circle(98, 103, 8, fill=OCHRE, stroke=OCHRE, sw=1),
        path("M98 111C98 123 84 127 76 137M98 111c0 12 14 16 22 26", stroke=SLATE, sw=.9, opacity=.55, dash="2.5 3"),
        text(98, 126, "shared event", "qualifier", color=SLATE, anchor="middle"),
    ]
    for cy, label_value, color in [(173, "site 1", PERIWINKLE), (278, "site 2", CYAN)]:
        out += [
            circle(98, cy, 31, fill=MIST, stroke=INK, sw=1.35),
            circle(87, cy - 7, 4.4, fill=color, stroke=color, sw=0),
            circle(104, cy - 13, 3.5, fill=SLATE, stroke=SLATE, sw=0),
            circle(110, cy + 7, 5.5, fill=color, stroke=color, sw=0, opacity=.65),
            path(f"M79 {cy+17}c10-7 28-7 38 0", stroke=SLATE, sw=1.0, opacity=.55),
            text(98, cy + 49, label_value, "label", color=INK, anchor="middle"),
            text(98, cy + 64, "private state", "qualifier", color=SLATE, anchor="middle"),
        ]

    # Three semantic assets determine the middle-stage geometry.
    out += [
        asset("objective-circuit", 225, 90, 132, opacity=.92),
        asset("quantum-network-stock", 248, 222, 108, opacity=.92),
        asset("abstention-gate", 365, 126, 166, opacity=.96),
        role_badge(212, 106, "A", SPECTRAL, "analytical policy"),
        role_badge(212, 218, "I", TEAL, "physical pair stock"),
        role_badge(372, 112, "T", VIOLET, "use · abstain · review"),
        text(230, 194, "learned correlation · pair-free", "qualifier", color=SLATE),
        text(230, 332, "finite stock · decay · pair cost", "qualifier", color=SLATE),
    ]

    # Information and resource flows are thin, distinct, and direct.
    out += [
        path("M130 165C166 142 190 125 225 122", stroke=SPECTRAL, sw=1.2, opacity=.68, marker="open-arrow"),
        path("M130 268C168 242 205 244 248 251", stroke=TEAL, sw=1.2, opacity=.68, marker="open-arrow"),
        path("M130 183C186 189 250 186 365 182", stroke=SLATE, sw=.95, opacity=.52, marker="open-arrow"),
        path("M130 281C191 291 274 273 365 201", stroke=SLATE, sw=.95, opacity=.52, marker="open-arrow"),
        path("M357 143C373 145 383 151 394 162", stroke=SPECTRAL, sw=1.15, opacity=.72, marker="open-arrow"),
        path("M356 262C379 245 389 226 399 207", stroke=TEAL, sw=1.15, opacity=.72, marker="open-arrow"),
    ]

    # Outcomes: symbols sit in space; no card containers.
    outcomes = [
        (558, 129, TEAL, "coordinated action", "certified resource used"),
        (558, 207, SLATE, "abstain", "insufficient evidence"),
        (558, 285, OCHRE, "institutional review", "eligible + capacity-limited"),
    ]
    for index, (x, y, color, label_value, qualifier) in enumerate(outcomes):
        out.append(circle(x, y, 12, fill=WHITE, stroke=color, sw=1.6))
        if index == 0:
            out.append(path(f"M{x-6} {y}h11M{x+1} {y-5}l5 5-5 5", stroke=TEAL, sw=1.7))
        elif index == 1:
            out.append(line(x - 6, y, x + 6, y, color=SLATE, sw=1.5))
        else:
            out.append(circle(x, y - 3, 3, fill=OCHRE, stroke=OCHRE, sw=0))
            out.append(path(f"M{x-7} {y+7}c4-7 10-7 14 0", stroke=OCHRE, sw=1.4))
        out.append(text(x + 20, y - 2, label_value, "label", color=INK))
        out.append(text(x + 20, y + 14, qualifier, "qualifier", color=SLATE))
    out += [
        path("M503 170C525 154 537 142 546 132", stroke=TEAL, sw=1.1, opacity=.7, marker="open-arrow"),
        path("M503 182C524 190 537 200 546 205", stroke=SLATE, sw=1.0, opacity=.58, marker="open-arrow"),
        path("M503 195C525 224 538 256 546 279", stroke=OCHRE, sw=1.1, opacity=.68, marker="open-arrow"),
        line(24, 348, 696, 348, color=HAZE, sw=.7, opacity=.72),
        text(24, 370, "Role color", "qualifier", color=SLATE),
        circle(99, 365, 7.2, fill=WHITE, stroke=SPECTRAL, sw=1.35),
        text(99, 369, "A", "qualifier", color=SPECTRAL, anchor="middle", weight=600),
        text(112, 369, "analytical / pair-free", "qualifier", color=SLATE),
        circle(298, 365, 7.2, fill=WHITE, stroke=TEAL, sw=1.35),
        text(298, 369, "I", "qualifier", color=TEAL, anchor="middle", weight=600),
        text(311, 369, "infrastructure / pair stock", "qualifier", color=SLATE),
        circle(515, 365, 7.2, fill=WHITE, stroke=VIOLET, sw=1.35),
        text(515, 369, "T", "qualifier", color=VIOLET, anchor="middle", weight=600),
        text(528, 369, "trust / gating", "qualifier", color=SLATE),
    ]
    return svg_doc(720, 382, "".join(out), "Role-separated benchmark mechanism with selective action")


def evidence_horizon_figure() -> str:
    begin("evidence-open-questions-v7")
    out: list[str] = [
        text(24, 28, "Evidence horizon: what is established, and what remains external", "figure_title"),
        text(24, 48, "Simulation evidence does not become hardware, social, or deployment evidence by analogy.", "qualifier", color=SLATE),
        text(32, 81, "Established in this benchmark", "panel", color=SPECTRAL),
        text(423, 81, "Requires new evidence", "panel", color=CORAL),
        line(398, 68, 398, 280, color=INK, sw=1.05, opacity=.58, dash="3 4"),
        rotated_text(389, 177, "simulation evidence stops here", -90, "qualifier", color=SLATE),
    ]

    # Left: one continuous evidence trajectory, not a card sequence.
    out += [
        path("M70 218C126 190 166 188 215 166S307 111 376 126", stroke=SPECTRAL, sw=16, opacity=.055),
        path("M70 218C126 190 166 188 215 166S307 111 376 126", stroke=SPECTRAL, sw=1.55, opacity=.78, marker="open-arrow"),
    ]
    checkpoints = [
        (80, 213, 44, 238, "start", "paired design", "30 seeds × 3 adapters"),
        (172, 184, 128, 203, "start", "causal boundary", "8 information/payoff/channel cells"),
        (266, 145, 220, 169, "start", "role separation", "2³ settings for A / I / T"),
        (346, 120, 376, 132, "end", "stress tests", "visibility, capacity, reliability"),
    ]
    for x, y, tx, ty, anchor, label_value, qualifier in checkpoints:
        out += [
            circle(x, y, 4.6, fill=SPECTRAL, stroke=PAPER, sw=1),
            text(tx, ty, label_value, "label", color=INK, anchor=anchor),
            text(tx, ty + 16, qualifier, "qualifier", color=SLATE, anchor=anchor),
        ]
    out += [
        text(44, 105, "Hard cell: +0.076 [0.070, 0.083]", "core", color=SPECTRAL),
        text(44, 123, "vs strong classical; negative and null cells retained", "qualifier", color=SLATE),
        circle(375, 126, 6, fill=PAPER, stroke=INK, sw=1.5),
        circle(375, 126, 2.4, fill=INK, stroke=INK, sw=0),
    ]

    # Right: three open validation trajectories. Dashed lines and unfilled nodes
    # explicitly denote unevaluated work.
    trajectories = [
        (112, CYAN, TEAL, "physical network", ["measured fidelity + routing", "latency · energy · price"]),
        (179, VIOLET, CORAL, "strategic behavior", ["adaptive / adversarial agents", "counterfactual attack coverage"]),
        (246, OCHRE, OCHRE, "human + institutional", ["review behavior + legitimacy", "field safety + who bears cost"]),
    ]
    for y, c1, c2, label_value, lines_value in trajectories:
        out += [
            path(f"M399 126C430 {y} 466 {y} 500 {y}", stroke=c1, sw=1.15, opacity=.68, dash="4 5", marker="open-arrow"),
            circle(500, y, 5.2, fill=PAPER, stroke=c2, sw=1.4),
            text(510, y - 5, label_value, "label", color=INK),
            text(510, y + 12, lines_value[0], "qualifier", color=SLATE),
            text(510, y + 27, lines_value[1], "qualifier", color=SLATE),
        ]
    out += [
        asset("quantum-network-stock", 420, 88, 42, opacity=.78),
        asset("strategic-trust-ledger", 420, 155, 42, opacity=.78),
        asset("institutional-review", 420, 222, 42, opacity=.78),
        line(24, 287, 696, 287, color=HAZE, sw=.7, opacity=.72),
        text(24, 306, "Evidence status", "qualifier", color=SLATE),
        line(119, 302, 143, 302, color=SPECTRAL, sw=1.4),
        circle(131, 302, 3.5, fill=SPECTRAL, stroke=PAPER, sw=.8),
        text(151, 306, "evaluated here", "qualifier", color=SLATE),
        line(251, 302, 275, 302, color=VIOLET, sw=1.2, dash="4 4"),
        circle(263, 302, 3.7, fill=PAPER, stroke=VIOLET, sw=1.15),
        text(283, 306, "requires external evidence", "qualifier", color=SLATE),
        text(24, 326, "External domain color", "qualifier", color=SLATE),
        circle(152, 322, 3.2, fill=TEAL, stroke=TEAL, sw=.7),
        text(160, 326, "physical network", "qualifier", color=SLATE),
        circle(290, 322, 3.2, fill=CORAL, stroke=CORAL, sw=.7),
        text(298, 326, "strategic behavior", "qualifier", color=SLATE),
        circle(443, 322, 3.2, fill=OCHRE, stroke=OCHRE, sw=.7),
        text(451, 326, "human / institutional", "qualifier", color=SLATE),
        text(24, 348, "Application mappings remain hypotheses until external tests are observed and audited.", "section", color=INK),
    ]
    return svg_doc(720, 360, "".join(out), "Evidence horizon separating current simulation results from external validation")


FIGURES = {
    "fig_literature_positioning_v7": literature_figure,
    "fig_general_framework_v7": framework_figure,
    "fig_evidence_open_questions_v7": evidence_horizon_figure,
}


def sha256(path_value: Path) -> str:
    return hashlib.sha256(path_value.read_bytes()).hexdigest()


def save(stem: str, svg: str) -> dict[str, str]:
    ROOT.mkdir(parents=True, exist_ok=True)
    svg_path = ROOT / f"{stem}.svg"
    pdf_path = ROOT / f"{stem}.pdf"
    png_path = ROOT / f"{stem}.png"
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(
        ["inkscape", str(svg_path), "--export-type=pdf", f"--export-filename={pdf_path}"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for attempt in range(2):
        subprocess.run(
            ["inkscape", str(svg_path), "--export-type=png", f"--export-filename={png_path}", "--export-width=1800"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            with Image.open(png_path) as preview:
                preview.verify()
            break
        except (OSError, ValueError):
            if attempt == 1:
                raise
    return {
        "svg": str(svg_path), "pdf": str(pdf_path), "png": str(png_path),
        "svg_sha256": sha256(svg_path), "pdf_sha256": sha256(pdf_path),
    }


def main() -> None:
    records = []
    for stem, builder in FIGURES.items():
        files = save(stem, builder())
        records.append({
            "id": stem,
            "purpose": {
                "fig_literature_positioning_v7": "Categorical selected-literature landscape and evidence-coverage boundary",
                "fig_general_framework_v7": "Role-separated mechanism and selective outcomes",
                "fig_evidence_open_questions_v7": "Current evidence versus external validation horizon",
            }[stem],
            "source": "Anonymous manuscript, verified primary citations, and V7 claim ledger",
            "evidence_boundary": "Conceptual composition; no unreported empirical value is encoded",
            "files": files,
        })
    manifest_path = ROOT / "concept_figure_manifest_v7.json"
    manifest_path.write_text(json.dumps({
        "schema_version": "1.0",
        "design_system": "artifacts/visual_v7/FIGURE_DESIGN_SYSTEM_V7.md",
        "clip_art_manifest": "artifacts/visual_v7/clip-art-set/clip-art-manifest.json",
        "figures": records,
    }, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"figures": len(records), "manifest": str(manifest_path)}, indent=2))


if __name__ == "__main__":
    main()
