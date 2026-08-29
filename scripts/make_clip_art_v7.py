#!/usr/bin/env python3
"""Generate the V7 semantic vector-glyph family.

The editable SVG files are the authoritative assets.  Transparent PNG previews
exist only for review and contact-sheet assembly; the figures embed the SVG
geometry directly.  Assets contain no text and encode no empirical value.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess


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

ROOT = Path("artifacts/visual_v7/clip-art-set")
ASSET_DIR = ROOT / "assets"
PREVIEW_DIR = ROOT / "previews"
FONT = "Nimbus Roman No9 L, Nimbus Roman, TeX Gyre Termes, Times New Roman, serif"


def svg_doc(body: str, *, title: str, width: int = 240, height: int = 180,
            transparent: bool = True) -> str:
    background = "" if transparent else f'<rect width="{width}" height="{height}" fill="{PAPER}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
  <title>{title}</title>
  <defs>
    <linearGradient id="spectral-fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{PERIWINKLE}" stop-opacity=".10"/>
      <stop offset=".62" stop-color="{SPECTRAL}" stop-opacity=".24"/>
      <stop offset="1" stop-color="{CYAN}" stop-opacity=".14"/>
    </linearGradient>
    <radialGradient id="soft-halo">
      <stop offset="0" stop-color="{CORAL}" stop-opacity=".22"/>
      <stop offset="1" stop-color="{CORAL}" stop-opacity="0"/>
    </radialGradient>
    <style>
      .ink{{fill:none;stroke:{INK};stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
      .fine{{fill:none;stroke:{INK};stroke-width:1.15;stroke-linecap:round;stroke-linejoin:round}}
      .guide{{fill:none;stroke:{SLATE};stroke-width:.85;stroke-linecap:round;stroke-linejoin:round;opacity:.55}}
      .analytical{{fill:none;stroke:{SPECTRAL};stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}}
      .network{{fill:none;stroke:{TEAL};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
      .trust{{fill:none;stroke:{VIOLET};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
      .caution{{fill:none;stroke:{CORAL};stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
      .review{{fill:none;stroke:{OCHRE};stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
    </style>
  </defs>
  {background}
  {body}
</svg>
'''


def selective_adoption() -> str:
    return svg_doc(f'''
  <ellipse cx="120" cy="89" rx="70" ry="62" fill="url(#soft-halo)"/>
  <g id="private-sites">
    <circle cx="42" cy="73" r="23" fill="{MIST}" stroke="{INK}" stroke-width="1.35"/>
    <circle cx="198" cy="73" r="23" fill="{MIST}" stroke="{INK}" stroke-width="1.35"/>
    <circle cx="34" cy="69" r="4" fill="{PERIWINKLE}"/>
    <circle cx="48" cy="61" r="3.2" fill="{SLATE}"/>
    <circle cx="50" cy="80" r="5" fill="{SPECTRAL}" fill-opacity=".65"/>
    <path d="M27 87c8-5 22-5 30 0" class="guide"/>
    <circle cx="190" cy="61" r="4" fill="{CYAN}"/>
    <circle cx="205" cy="69" r="3.2" fill="{SLATE}"/>
    <circle cx="193" cy="82" r="5" fill="{TEAL}" fill-opacity=".65"/>
    <path d="M183 87c8-5 22-5 30 0" class="guide"/>
  </g>
  <g id="correlation-field">
    <path d="M62 72C86 42 105 49 120 66C135 49 154 42 178 72
             C154 102 135 95 120 78C105 95 86 102 62 72Z"
          fill="url(#spectral-fade)"/>
    <path d="M62 72C84 51 101 52 120 72C139 52 156 51 178 72" class="analytical" opacity=".74"/>
    <path d="M62 77C84 98 101 97 120 77C139 97 156 98 178 77" class="network" opacity=".64"/>
  </g>
  <g id="selective-aperture">
    <path d="M120 55L141 89L120 128L99 89Z" fill="{MIST}" stroke="{INK}" stroke-width="1.65"/>
    <path d="M107 86C115 76 125 76 133 86" class="trust"/>
    <path d="M108 94h24" class="network"/>
    <circle cx="120" cy="90" r="5.2" fill="{CORAL}" stroke="{WHITE}" stroke-width="1.5"/>
  </g>
  <g id="decision-branches">
    <path d="M120 128v15M120 143c-20 0-32 6-41 17M120 143c20 0 32 6 41 17" class="fine"/>
    <circle cx="79" cy="160" r="5" fill="{TEAL}"/>
    <path d="M114 160h12" class="guide"/>
    <circle cx="161" cy="160" r="5" fill="{OCHRE}"/>
  </g>''', title="Selective adoption gate with private evidence and role-separated decisions")


def objective_circuit() -> str:
    return svg_doc(f'''
  <g id="objective-landscape">
    <path d="M18 128C35 112 45 119 58 96S83 67 103 76" class="guide"/>
    <path d="M18 143C42 134 53 139 70 118S87 96 105 101" class="guide" opacity=".65"/>
    <path d="M25 112C43 99 55 103 66 85S86 53 105 62" class="analytical"/>
    <circle cx="67" cy="84" r="4.2" fill="{SPECTRAL}"/>
    <circle cx="93" cy="62" r="3.2" fill="{PERIWINKLE}"/>
  </g>
  <path d="M112 91C124 91 129 91 139 91" class="guide"/>
  <g id="variational-circuit">
    <path d="M140 55h82M140 91h82M140 127h82" class="fine"/>
    <circle cx="158" cy="55" r="6" fill="{MIST}" stroke="{SPECTRAL}" stroke-width="1.5"/>
    <circle cx="179" cy="91" r="6" fill="{MIST}" stroke="{PERIWINKLE}" stroke-width="1.5"/>
    <circle cx="202" cy="127" r="6" fill="{MIST}" stroke="{SPECTRAL}" stroke-width="1.5"/>
    <path d="M158 61v70M152 91h12M196 91h12M202 61v70" class="analytical" opacity=".78"/>
    <circle cx="158" cy="91" r="3.3" fill="{SPECTRAL}"/>
    <circle cx="202" cy="91" r="3.3" fill="{SPECTRAL}"/>
    <path d="M216 48v14M212 55h8M216 84v14M212 91h8M216 120v14M212 127h8" class="guide"/>
  </g>''', title="Objective landscape coupled to a compact variational circuit")


def entangled_agents() -> str:
    return svg_doc(f'''
  <ellipse cx="120" cy="91" rx="88" ry="42" fill="url(#spectral-fade)" opacity=".75"/>
  <g id="agents">
    <circle cx="61" cy="91" r="24" fill="{MIST}" stroke="{INK}" stroke-width="1.45"/>
    <circle cx="179" cy="91" r="24" fill="{MIST}" stroke="{INK}" stroke-width="1.45"/>
    <circle cx="61" cy="82" r="5" fill="{PERIWINKLE}"/>
    <path d="M47 101c7-8 21-8 28 0" class="ink"/>
    <circle cx="179" cy="82" r="5" fill="{CYAN}"/>
    <path d="M165 101c7-8 21-8 28 0" class="ink"/>
  </g>
  <g id="paired-correlation">
    <path d="M84 82C105 61 135 61 156 82" class="analytical"/>
    <path d="M84 100C105 121 135 121 156 100" class="network"/>
    <circle cx="120" cy="70" r="4" fill="{SPECTRAL}"/>
    <circle cx="120" cy="112" r="4" fill="{TEAL}"/>
    <path d="M120 74v34" class="guide" stroke-dasharray="2.5 4"/>
  </g>
  <g id="private-observations">
    <circle cx="31" cy="50" r="3.6" fill="{SLATE}"/>
    <circle cx="47" cy="43" r="5" fill="{PERIWINKLE}" fill-opacity=".72"/>
    <path d="M45 53l9 17" class="guide"/>
    <circle cx="209" cy="50" r="3.6" fill="{SLATE}"/>
    <circle cx="193" cy="43" r="5" fill="{CYAN}" fill-opacity=".72"/>
    <path d="M195 53l-9 17" class="guide"/>
  </g>''', title="Two distributed agents linked by an entangled correlation field")


def quantum_network_stock() -> str:
    return svg_doc(f'''
  <g id="network-topology">
    <path d="M120 45C85 45 64 65 51 90M120 45c35 0 56 20 69 45" class="network"/>
    <path d="M116 49C82 51 63 69 56 93M124 49c34 2 53 20 60 44" class="network" opacity=".48"/>
    <path d="M52 103C83 138 157 138 188 103" class="guide"/>
    <circle cx="120" cy="45" r="10" fill="{WHITE}" stroke="{TEAL}" stroke-width="1.7"/>
    <path d="M113 45c4-7 10 7 14 0" class="network"/>
    <circle cx="48" cy="96" r="13" fill="{MIST}" stroke="{INK}" stroke-width="1.45"/>
    <circle cx="192" cy="96" r="13" fill="{MIST}" stroke="{INK}" stroke-width="1.45"/>
  </g>
  <g id="pair-memory">
    <path d="M78 118h84" class="guide"/>
    <rect x="84" y="110" width="20" height="16" rx="3" fill="{CYAN}" fill-opacity=".18" stroke="{TEAL}" stroke-width="1.15"/>
    <rect x="110" y="110" width="20" height="16" rx="3" fill="{CYAN}" fill-opacity=".10" stroke="{TEAL}" stroke-width="1.15"/>
    <rect x="136" y="110" width="20" height="16" rx="3" fill="none" stroke="{SLATE}" stroke-width="1" stroke-dasharray="2 3"/>
    <path d="M94 110C90 91 98 71 113 54M146 110c4-19-4-39-19-56" class="guide"/>
  </g>
  <g id="decay">
    <circle cx="120" cy="148" r="12" fill="{WHITE}" stroke="{OCHRE}" stroke-width="1.45"/>
    <path d="M120 141v8l6 4" class="review"/>
  </g>''', title="Quantum-network pair source, links, memory stock, and decay")


def strategic_trust_ledger() -> str:
    return svg_doc(f'''
  <g id="evidence-stream">
    <circle cx="30" cy="54" r="4" fill="{PERIWINKLE}"/>
    <circle cx="30" cy="88" r="4" fill="{TEAL}"/>
    <circle cx="30" cy="122" r="4" fill="{CORAL}"/>
    <path d="M36 54C58 54 63 66 78 72M36 88h42M36 122c22 0 27-12 42-18" class="guide"/>
  </g>
  <g id="evidence-ledger">
    <path d="M79 39h74l10 10v92H79Z" fill="{MIST}" stroke="{INK}" stroke-width="1.45"/>
    <path d="M153 39v10h10" class="fine"/>
    <path d="M94 65h48M94 86h36M94 107h45M94 128h29" class="guide"/>
    <circle cx="88" cy="65" r="2.8" fill="{PERIWINKLE}"/>
    <circle cx="88" cy="86" r="2.8" fill="{TEAL}"/>
    <circle cx="88" cy="107" r="2.8" fill="{CORAL}"/>
    <circle cx="88" cy="128" r="2.8" fill="{OCHRE}"/>
  </g>
  <g id="strategic-branches">
    <path d="M163 88h22M185 88c8-15 15-22 27-25M185 88c8 15 15 22 27 25" class="trust"/>
    <circle cx="214" cy="62" r="8" fill="{WHITE}" stroke="{TEAL}" stroke-width="1.55"/>
    <circle cx="214" cy="114" r="8" fill="{WHITE}" stroke="{CORAL}" stroke-width="1.55"/>
    <path d="M210 62h8M210 114l8 0M214 110v8" class="fine"/>
  </g>
  <path d="M170 139c12 4 26 2 36-5" class="caution" stroke-dasharray="2.5 3.5"/>''', title="Evidence ledger with strategic-agent branches and counterevidence")


def abstention_gate() -> str:
    return svg_doc(f'''
  <g id="incoming-evidence">
    <path d="M22 90h63" class="guide"/>
    <circle cx="33" cy="90" r="5" fill="{PERIWINKLE}"/>
    <circle cx="53" cy="90" r="4" fill="{CYAN}"/>
    <circle cx="71" cy="90" r="3" fill="{SLATE}"/>
  </g>
  <g id="confidence-aperture">
    <path d="M85 58L126 90L85 122" class="trust"/>
    <path d="M91 68C111 76 111 104 91 112" fill="{VIOLET}" fill-opacity=".09" stroke="none"/>
    <circle cx="104" cy="90" r="5" fill="{WHITE}" stroke="{VIOLET}" stroke-width="1.55"/>
  </g>
  <g id="decision-branches">
    <path d="M126 90h20M146 90c12-22 25-33 45-38M146 90h45M146 90c12 22 25 33 45 38" class="fine"/>
    <circle cx="198" cy="50" r="9" fill="{CYAN}" fill-opacity=".18" stroke="{TEAL}" stroke-width="1.5"/>
    <path d="M192 50h11M199 45l5 5-5 5" class="network"/>
    <circle cx="198" cy="90" r="9" fill="{MIST}" stroke="{SLATE}" stroke-width="1.4"/>
    <path d="M193 90h10" class="guide"/>
    <circle cx="198" cy="130" r="9" fill="{OCHRE}" fill-opacity=".14" stroke="{OCHRE}" stroke-width="1.5"/>
    <circle cx="198" cy="127" r="2.8" fill="{OCHRE}"/>
    <path d="M192 136c3-5 9-5 12 0" class="review"/>
  </g>''', title="Selective decision aperture branching to use, abstain, or escalate")


def institutional_review() -> str:
    return svg_doc(f'''
  <g id="distributed-claims">
    <circle cx="38" cy="58" r="7" fill="{PERIWINKLE}" fill-opacity=".18" stroke="{PERIWINKLE}" stroke-width="1.4"/>
    <circle cx="38" cy="122" r="7" fill="{CYAN}" fill-opacity=".18" stroke="{TEAL}" stroke-width="1.4"/>
    <path d="M46 58C75 58 79 76 101 83M46 122c29 0 33-18 55-25" class="guide"/>
  </g>
  <g id="review-checkpoint">
    <circle cx="120" cy="90" r="36" fill="{OCHRE}" fill-opacity=".08" stroke="{OCHRE}" stroke-width="1.25"/>
    <circle cx="120" cy="79" r="7" fill="{OCHRE}"/>
    <path d="M104 105c8-12 24-12 32 0" class="review"/>
    <path d="M94 90h-9M146 90h9" class="guide"/>
    <path d="M108 117c8 5 16 5 24 0" class="guide"/>
  </g>
  <g id="auditable-outcome">
    <path d="M156 90h28" class="guide"/>
    <circle cx="199" cy="90" r="18" fill="{MIST}" stroke="{INK}" stroke-width="1.4"/>
    <path d="M189 84h20M189 91h15M189 98h18" class="network"/>
    <path d="M185 120h28M190 127h18" class="guide"/>
  </g>''', title="Institutional review checkpoint connecting distributed claims to an auditable outcome")


def evidence_horizon() -> str:
    return svg_doc(f'''
  <g id="established-region">
    <path d="M18 118C55 102 88 103 119 116" fill="none" stroke="{SPECTRAL}" stroke-width="2.05"/>
    <path d="M18 126C55 110 88 111 119 124L119 145H18Z" fill="{SPECTRAL}" fill-opacity=".07"/>
    <circle cx="36" cy="112" r="4" fill="{SPECTRAL}"/>
    <circle cx="69" cy="105" r="4" fill="{PERIWINKLE}"/>
    <circle cx="101" cy="112" r="4" fill="{TEAL}"/>
  </g>
  <g id="scope-boundary">
    <path d="M120 35v112" stroke="{INK}" stroke-width="1.2" stroke-dasharray="2.5 4" opacity=".65"/>
    <circle cx="120" cy="116" r="5" fill="{WHITE}" stroke="{INK}" stroke-width="1.4"/>
  </g>
  <g id="open-horizon">
    <path d="M121 116C148 88 176 68 222 64" class="guide" stroke-dasharray="4 5"/>
    <path d="M121 124C153 113 182 109 222 111" class="guide" stroke-dasharray="4 5"/>
    <path d="M121 132C151 139 182 147 222 144" class="guide" stroke-dasharray="4 5"/>
    <circle cx="156" cy="88" r="5" fill="{WHITE}" stroke="{CYAN}" stroke-width="1.3"/>
    <circle cx="187" cy="70" r="5" fill="{WHITE}" stroke="{CORAL}" stroke-width="1.3"/>
    <circle cx="164" cy="116" r="5" fill="{WHITE}" stroke="{OCHRE}" stroke-width="1.3"/>
    <circle cx="197" cy="112" r="5" fill="{WHITE}" stroke="{VIOLET}" stroke-width="1.3"/>
    <circle cx="164" cy="142" r="5" fill="{WHITE}" stroke="{SLATE}" stroke-width="1.3"/>
    <circle cx="207" cy="144" r="5" fill="{WHITE}" stroke="{TEAL}" stroke-width="1.3"/>
  </g>''', title="Evidence boundary separating established simulation results from open validation horizons")


def adapter_global_team() -> str:
    return svg_doc(f'''
  <g id="institutions">
    <path d="M25 126V62L62 42L99 62v64" fill="{MIST}" stroke="{INK}" stroke-width="1.55"/>
    <path d="M141 126V62l37-20 37 20v64" fill="{MIST}" stroke="{INK}" stroke-width="1.55"/>
    <path d="M39 75h9m8 0h9m8 0h9M39 91h9m8 0h9m8 0h9M155 75h9m8 0h9m8 0h9M155 91h9m8 0h9m8 0h9" class="analytical"/>
  </g>
  <g id="shared-record">
    <rect x="94" y="96" width="52" height="38" rx="6" fill="{WHITE}" stroke="{INK}" stroke-width="1.55"/>
    <path d="M105 108h30M105 116h22M105 124h26" class="guide"/>
    <path d="M78 101C94 82 109 77 120 77c11 0 26 5 42 24" class="network"/>
    <circle cx="78" cy="101" r="5" fill="{SPECTRAL}"/>
    <circle cx="162" cy="101" r="5" fill="{CYAN}"/>
  </g>
  <path d="M62 42C92 24 148 24 178 42" class="guide" stroke-dasharray="4 5"/>
  <circle cx="120" cy="28" r="7" fill="{CORAL}" fill-opacity=".16" stroke="{CORAL}" stroke-width="1.5"/>
  <path d="M116 28h8M120 24v8" class="caution"/>
  ''', title="Cross-institution work with private local records and a shared auditable task")


def adapter_claim_verify() -> str:
    return svg_doc(f'''
  <g id="records">
    <path d="M28 42h78l12 12v86H28Z" fill="{MIST}" stroke="{INK}" stroke-width="1.55"/>
    <path d="M106 42v12h12M44 67h52M44 83h43M44 99h50M44 115h34" class="guide"/>
    <circle cx="38" cy="67" r="3" fill="{SPECTRAL}"/><circle cx="38" cy="83" r="3" fill="{CYAN}"/><circle cx="38" cy="99" r="3" fill="{CORAL}"/>
  </g>
  <g id="comparison-lens">
    <circle cx="144" cy="92" r="30" fill="{WHITE}" stroke="{VIOLET}" stroke-width="2"/>
    <path d="M166 114l29 29" class="trust"/>
    <path d="M127 83h35M127 94h22M127 105h31" class="guide"/>
    <circle cx="155" cy="94" r="5" fill="{CORAL}" fill-opacity=".18" stroke="{CORAL}" stroke-width="1.4"/>
  </g>
  <g id="evidence-branches">
    <path d="M186 67c15-12 22-17 35-18M186 117c15 12 22 17 35 18" class="network"/>
    <circle cx="222" cy="48" r="7" fill="{CYAN}" fill-opacity=".18" stroke="{TEAL}" stroke-width="1.4"/>
    <circle cx="222" cy="136" r="7" fill="{CORAL}" fill-opacity=".16" stroke="{CORAL}" stroke-width="1.4"/>
  </g>
  ''', title="Distributed claim verification by comparing evidence records and highlighting a mismatch")


def adapter_public_response() -> str:
    return svg_doc(f'''
  <g id="event-field">
    <circle cx="120" cy="86" r="25" fill="{MIST}" stroke="{INK}" stroke-width="1.55"/>
    <circle cx="120" cy="86" r="7" fill="{CORAL}"/>
    <path d="M120 52V35M120 120v17M86 86H69M154 86h17M96 62L84 50M144 62l12-12" class="caution"/>
  </g>
  <g id="distributed-response">
    <path d="M99 69C78 48 60 42 38 44M96 104C73 120 57 129 36 136M141 69c21-21 39-27 61-25M144 104c23 16 39 25 60 32" class="network"/>
    <circle cx="34" cy="43" r="11" fill="{WHITE}" stroke="{SPECTRAL}" stroke-width="1.55"/>
    <circle cx="32" cy="139" r="11" fill="{WHITE}" stroke="{VIOLET}" stroke-width="1.55"/>
    <circle cx="206" cy="43" r="11" fill="{WHITE}" stroke="{CYAN}" stroke-width="1.55"/>
    <circle cx="208" cy="139" r="11" fill="{WHITE}" stroke="{TEAL}" stroke-width="1.55"/>
    <circle cx="34" cy="43" r="3" fill="{SPECTRAL}"/><circle cx="32" cy="139" r="3" fill="{VIOLET}"/><circle cx="206" cy="43" r="3" fill="{CYAN}"/><circle cx="208" cy="139" r="3" fill="{TEAL}"/>
  </g>
  <path d="M92 148C108 157 132 157 148 148" class="guide" stroke-dasharray="4 5"/>
  ''', title="Public-interest response coordinated across distributed local actors")


ASSETS = {
    "selective-adoption": {
        "render": selective_adoption,
        "concept": "Selective adoption under private evidence",
        "role": "hero",
        "status": "conceptual-mechanism",
        "description": "A role-separated aperture combines private evidence, analytical correlation, and physical availability before use, abstention, or review.",
        "alt": "Two private sites feed a correlation field and central aperture that branches to use, abstention, and review outcomes.",
        "panel": "Figures 1 and 2",
        "palette": ["ink", "surface", "primary", "secondary", "status_accent", "divider"],
    },
    "objective-circuit": {
        "render": objective_circuit,
        "concept": "Objective landscape and variational circuit",
        "role": "process",
        "status": "conceptual-mechanism",
        "description": "A compact optimization landscape leads into a three-rail variational circuit without implying a specific hardware implementation.",
        "alt": "Contour-like objective curves connect to a small three-rail variational quantum circuit.",
        "panel": "Figure 1 literature landscape",
        "palette": ["ink", "surface", "primary", "divider"],
    },
    "entangled-agents": {
        "render": entangled_agents,
        "concept": "Entangled coordination between distributed agents",
        "role": "actor",
        "status": "conceptual-mechanism",
        "description": "Two agents with private observations are joined by paired analytical and physical correlation curves.",
        "alt": "Two agents with private observation points are connected by a muted entangled correlation field.",
        "panel": "Figure 1 literature landscape",
        "palette": ["ink", "surface", "primary", "secondary", "divider"],
    },
    "quantum-network-stock": {
        "render": quantum_network_stock,
        "concept": "Physical pair-stock network",
        "role": "environment",
        "status": "conceptual-mechanism",
        "description": "A pair source, parallel physical links, finite memory slots, and a decay clock encode the simulated infrastructure role.",
        "alt": "A central pair source connects two network nodes above finite memory slots and a decay clock.",
        "panel": "Figures 1 and 2",
        "palette": ["ink", "surface", "secondary", "divider"],
    },
    "strategic-trust-ledger": {
        "render": strategic_trust_ledger,
        "concept": "Strategic trust evidence ledger",
        "role": "risk",
        "status": "hypothesis",
        "description": "An evidence ledger branches toward aligned and adversarial responses, marking strategic trust as an open validation dimension.",
        "alt": "Colored evidence enters a ledger that branches toward aligned and adversarial agent outcomes.",
        "panel": "Figures 1 and 6",
        "palette": ["ink", "surface", "primary", "secondary", "status_accent", "divider"],
    },
    "abstention-gate": {
        "render": abstention_gate,
        "concept": "Use, abstain, or escalate decision gate",
        "role": "process",
        "status": "conceptual-mechanism",
        "description": "Evidence passes through a confidence aperture and branches to accepted use, explicit abstention, or costly review.",
        "alt": "Incoming evidence enters a confidence gate with branches to a check, a neutral bar, and a review symbol.",
        "panel": "Figure 2 mechanism",
        "palette": ["ink", "surface", "primary", "secondary", "divider"],
    },
    "institutional-review": {
        "render": institutional_review,
        "concept": "Capacity-limited institutional review",
        "role": "instrument",
        "status": "conceptual-mechanism",
        "description": "Distributed claims converge on a human or institutional checkpoint before an auditable outcome is emitted.",
        "alt": "Two distributed claim streams meet a central review checkpoint and continue to a verified outcome.",
        "panel": "Figures 2 and 6",
        "palette": ["ink", "surface", "secondary", "divider"],
    },
    "evidence-horizon": {
        "render": evidence_horizon,
        "concept": "Current evidence and open validation horizon",
        "role": "output",
        "status": "conceptual-mechanism",
        "description": "A firm simulated-evidence region stops at an explicit boundary; dashed trajectories beyond it denote unevaluated tests.",
        "alt": "Solid evidence points end at a vertical boundary while dashed paths continue toward unfilled future-validation nodes.",
        "panel": "Figure 6 evidence horizon",
        "palette": ["ink", "surface", "primary", "secondary", "status_accent", "divider"],
    },
    "adapter-global-team": {
        "render": adapter_global_team,
        "concept": "Cross-institution work adapter",
        "role": "environment",
        "status": "conceptual-mechanism",
        "description": "Two institutions retain local records while coordinating around one auditable shared task.",
        "alt": "Two institutional buildings connect to a shared record while retaining distinct local evidence.",
        "panel": "Benchmark adapter explanation and application translation",
        "palette": ["ink", "surface", "primary", "secondary", "status_accent", "divider"],
    },
    "adapter-claim-verify": {
        "render": adapter_claim_verify,
        "concept": "Decentralized claim-verification adapter",
        "role": "instrument",
        "status": "conceptual-mechanism",
        "description": "A comparison lens inspects structured evidence and exposes a mismatch without implying a verified outcome.",
        "alt": "A structured evidence sheet is inspected through a comparison lens with one mismatch highlighted.",
        "panel": "Benchmark adapter explanation and application translation",
        "palette": ["ink", "surface", "primary", "secondary", "status_accent", "divider"],
    },
    "adapter-public-response": {
        "render": adapter_public_response,
        "concept": "Public-interest response adapter",
        "role": "actor",
        "status": "conceptual-mechanism",
        "description": "A shared event is observed by distributed actors whose coordinated response remains evidence-dependent.",
        "alt": "A central event connects to four distributed local actors through restrained response paths.",
        "panel": "Benchmark adapter explanation and application translation",
        "palette": ["ink", "surface", "primary", "secondary", "status_accent", "divider"],
    },
}


def _inner(svg: str) -> str:
    match = re.search(r"<svg[^>]*>(.*)</svg>\s*$", svg, flags=re.S)
    if not match:
        raise ValueError("cannot parse generated SVG")
    body = match.group(1)
    body = re.sub(r"<title>.*?</title>", "", body, flags=re.S)
    return body


def export_svg(svg_path: Path, png_path: Path, *, width: int) -> None:
    subprocess.run(
        ["inkscape", str(svg_path), "--export-type=png", f"--export-filename={png_path}", f"--export-width={width}"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def write_asset(asset_id: str) -> tuple[Path, Path]:
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = ASSET_DIR / f"{asset_id}.svg"
    preview_path = PREVIEW_DIR / f"{asset_id}.png"
    svg_path.write_text(ASSETS[asset_id]["render"](), encoding="utf-8")
    export_svg(svg_path, preview_path, width=720)
    return svg_path, preview_path


def palette_proof() -> Path:
    ROOT.mkdir(parents=True, exist_ok=True)
    colors = [
        ("paper", PAPER), ("mist", MIST), ("haze", HAZE), ("ink", INK),
        ("slate", SLATE), ("periwinkle", PERIWINKLE), ("spectral", SPECTRAL),
        ("cyan", CYAN), ("teal", TEAL), ("coral", CORAL),
        ("ochre", OCHRE), ("violet", VIOLET),
    ]
    cells = []
    for index, (name, color) in enumerate(colors):
        col, row = index % 6, index // 6
        x, y = 28 + col * 116, 35 + row * 83
        cells.append(f'<rect x="{x}" y="{y}" width="88" height="42" rx="4" fill="{color}" stroke="{HAZE}" stroke-width="1"/>')
        text_color = WHITE if name in {"ink", "spectral", "teal", "coral", "violet"} else INK
        cells.append(f'<text x="{x+44}" y="{y+61}" font-family="{FONT}" font-size="12" fill="{INK}" text-anchor="middle">{name}</text>')
        cells.append(f'<text x="{x+44}" y="{y+27}" font-family="{FONT}" font-size="10.5" fill="{text_color}" text-anchor="middle">{color}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="220" viewBox="0 0 720 220">
  <rect width="720" height="220" fill="{PAPER}"/>
  <text x="28" y="23" font-family="{FONT}" font-size="15" font-weight="600" fill="{INK}">V7 Spectral Quantum named-role palette</text>
  {''.join(cells)}
</svg>'''
    svg_path = ROOT / "palette-proof.svg"
    png_path = ROOT / "palette-proof.png"
    svg_path.write_text(svg, encoding="utf-8")
    export_svg(svg_path, png_path, width=1440)
    return png_path


def contact_sheet() -> Path:
    width, height = 1000, 870
    content = [f'<rect width="{width}" height="{height}" fill="{PAPER}"/>']
    content.append(f'<text x="42" y="40" font-family="{FONT}" font-size="21" font-weight="600" fill="{INK}">Q-CoTrust semantic vector family</text>')
    content.append(f'<text x="42" y="64" font-family="{FONT}" font-size="12.5" fill="{SLATE}">Editorial-technical vector micro-scenes • live labels remain outside the art • no empirical values encoded</text>')
    for index, (asset_id, spec) in enumerate(ASSETS.items()):
        col, row = index % 4, index // 4
        x, y = 35 + col * 240, 90 + row * 245
        inner = _inner(spec["render"]())
        namespace = f"sheet-{asset_id}"
        inner = re.sub(r'id="([^"]+)"', lambda m: f'id="{namespace}-{m.group(1)}"', inner)
        inner = re.sub(r'url\(#([^\)]+)\)', lambda m: f'url(#{namespace}-{m.group(1)})', inner)
        content.append(f'<g transform="translate({x+8} {y}) scale(.82)">{inner}</g>')
        content.append(f'<text x="{x+106}" y="{y+166}" font-family="{FONT}" font-size="13" font-weight="600" fill="{INK}" text-anchor="middle">{asset_id.replace("-", " ")}</text>')
        content.append(f'<text x="{x+106}" y="{y+184}" font-family="{FONT}" font-size="10.5" fill="{SLATE}" text-anchor="middle">{spec["status"].replace("-", " ")}</text>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{"".join(content)}</svg>'
    svg_path = ROOT / "contact-sheet.svg"
    png_path = ROOT / "contact-sheet.png"
    svg_path.write_text(svg, encoding="utf-8")
    # A 1600 px export is large enough for review and avoids a sporadic
    # Inkscape truncation observed for this compound SVG at 2000 px.
    export_svg(svg_path, png_path, width=1600)
    return png_path


def checksum(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest() -> Path:
    records = []
    for asset_id, spec in ASSETS.items():
        svg_path = ASSET_DIR / f"{asset_id}.svg"
        records.append({
            "id": asset_id,
            "concept": spec["concept"],
            "semantic_role": spec["role"],
            "source_locator": "V7 refactoring prompt: Semantic graphics before layout",
            "evidence_status": spec["status"],
            "file": f"assets/{asset_id}.svg",
            "format": "svg",
            "source_type": "original-vector",
            "description": spec["description"],
            "alt_text": spec["alt"],
            "visual_recipe": [
                "fine deep-navy outline",
                "low-chroma semantic fills",
                "one central scientific operation",
            ],
            "unsupported_implications": [
                "measured hardware behavior",
                "social trust or institutional legitimacy",
                "certified deployment performance",
            ],
            "palette_roles": spec["palette"],
            "viewpoint": "orthographic editorial micro-scene",
            "placement": {
                "preferred_panel": spec["panel"],
                "anchor": "center",
                "min_width_px": 120,
                "clear_space_percent": 12,
                "background_compatibility": "light",
            },
            "provenance": {
                "authoring_method": "Programmatic original SVG using manuscript-specific semantic primitives",
                "created_on": "2026-08-27",
                "editable_master": f"assets/{asset_id}.svg",
            },
            "checksum_sha256": checksum(svg_path),
        })
    data = {
        "schema_version": "1.0",
        "set_id": "qcotrust-spectral-technical-set-v7",
        "title": "Q-CoTrust Spectral Quantum technical clip-art family",
        "purpose": "Provide coherent, recognizable technical micro-scenes that shape the architecture of the V7 scientific figures.",
        "source": {
            "kind": "paper",
            "title": "From Quantum Coordination to Quantum Adoption",
            "locator": "Anonymous NeurIPS 2026 manuscript and V7 refactoring prompt",
        },
        "target_figure": {
            "type": "conceptual scientific figure suite",
            "background": "light",
            "placement": "Integrated into literature, mechanism, and evidence-boundary compositions",
        },
        "evidence_boundary": "These original vector assets explain conceptual mechanisms and scope boundaries; they do not encode measured values, physical implementation, social trust, causal certification, or deployment status.",
        "art_direction": {
            "mode": "Spectral Quantum editorial-technical vector",
            "viewpoint": "orthographic with subtle spatial depth",
            "outline": "1.2–2.0 px equivalent dark-navy structure with round caps and joins",
            "lighting": "flat cool scientific field with one rare dopamine focal halo",
            "detail_level": "medium technical micro-scene legible at 18–35 mm",
            "palette": {
                "ink": INK,
                "surface": MIST,
                "primary": SPECTRAL,
                "secondary": TEAL,
                "status_accent": CORAL,
                "divider": HAZE,
            },
        },
        "hero_asset_id": "selective-adoption",
        "contact_sheet": "contact-sheet.png",
        "assets": records,
    }
    path = ROOT / "clip-art-manifest.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proof-only", action="store_true", help="Generate only palette and hero proof for art-direction review")
    args = parser.parse_args()
    palette = palette_proof()
    hero_svg, hero_png = write_asset("selective-adoption")
    if args.proof_only:
        print(json.dumps({"palette": str(palette), "hero_svg": str(hero_svg), "hero_preview": str(hero_png)}, indent=2))
        return
    for asset_id in ASSETS:
        if asset_id != "selective-adoption":
            write_asset(asset_id)
    sheet = contact_sheet()
    manifest_path = manifest()
    print(json.dumps({
        "assets": len(ASSETS),
        "contact_sheet": str(sheet),
        "manifest": str(manifest_path),
        "palette": str(palette),
    }, indent=2))


if __name__ == "__main__":
    main()
