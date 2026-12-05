#!/usr/bin/env python3
"""Figures for docs/beam_antennas.md.

Computed (the approximations the question bank uses): Yagi driven element
143 / f m (half wave), director about 5% shorter, 136 / f, reflector about 5%
longer, 150 / f; full-wave loops (quad, delta, horizontal loop) 306 / f m,
about 2% longer than a free-space wavelength. At 21.1 MHz: reflector 7.11 m,
driven 6.78 m, director 6.45 m, 0.2 wavelength spacing 2.84 m.
Patterns are illustrative shapes, not modelled data.

Usage:
    python3 illustrations/beam_antennas.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "beam_antennas"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"
COPPER = "#d08a4a"


# 1. A three-element Yagi -------------------------------------------------------------------------------------------
def yagi():
    w, h = 900, 460
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A three-element Yagi for 21.1 MHz, seen from above", 16, AMBER_LIGHT, weight="bold"))
    f = 21.1
    els = [("reflector", 150 / f, RED, "≈ 150 ÷ f, longer"), ("driven element", 143 / f, AMBER, "≈ 143 ÷ f, fed"),
           ("director", 136 / f, GREEN, "≈ 136 ÷ f, shorter")]
    cy, scale = 230, 22
    xs = [250, 410, 570]
    parts.append(f'<line x1="200" y1="{cy}" x2="640" y2="{cy}" stroke="{shade(TEXT, -0.45)}" stroke-width="8"/>')
    parts.append(text(620, cy + 22, "boom", 11, MUTED, italic=True))
    for (name, ln, col, note), x in zip(els, xs):
        half = ln * scale / 2
        parts.append(f'<line x1="{x}" y1="{cy - half:.1f}" x2="{x}" y2="{cy + half:.1f}" stroke="{col}" stroke-width="6"/>')
        parts.append(text(x, cy - half - 26, name, 12, col, weight="bold"))
        parts.append(text(x, cy - half - 10, f"{ln:.2f} m", 12, TEXT, weight="bold"))
        parts.append(text(x, cy + half + 20, note, 10, MUTED, italic=True))
    for a, b in ((250, 410), (410, 570)):
        parts.append(f'<line x1="{a}" y1="{cy + 140}" x2="{b}" y2="{cy + 140}" stroke="{BLUE}" stroke-width="2"/>')
        parts.append(text((a + b) / 2, cy + 158, "0.2 λ ≈ 2.84 m", 11, BLUE, weight="bold"))
    parts.append(f'<path d="M 660 {cy} L 820 {cy}" stroke="{GREEN}" stroke-width="6"/>')
    parts.append(f'<path d="M 840 {cy} l -24 -14 l 0 28 z" fill="{GREEN}"/>')
    parts.append(text(760, cy - 16, "strongest", 12, GREEN, weight="bold"))
    parts.append(text(760, cy + 26, "this way", 12, GREEN, weight="bold"))
    return svg(w, h, "\n".join(parts), "A three-element Yagi for 21.1 megahertz, seen from above, on a boom. The reflector, about 150 divided by f, is the longest at 7.11 metres; the driven element, about 143 divided by f, is fed and is 6.78 metres; the director, about 136 divided by f, is the shortest at 6.45 metres. The elements are spaced about 0.2 wavelength, 2.84 metres, apart. Radiation is strongest in the direction from the reflector through the director.")


# 2. Parasitic elements ------------------------------------------------------------------------------------------
def parasitic():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    for k, (title, offset, longer) in enumerate((("Add a slightly shorter element", 90, False), ("Add a slightly longer element", 90, True))):
        x0 = 15 + k * 445
        cx = x0 + 160
        cy = 200
        parts.append(text(x0 + 212, 50, title, 15, AMBER_LIGHT, weight="bold"))
        parts.append(f'<line x1="{cx}" y1="{cy - 90}" x2="{cx}" y2="{cy + 90}" stroke="{AMBER}" stroke-width="6"/>')
        parts.append(text(cx, cy + 112, "dipole (driven)", 11, AMBER, weight="bold"))
        px = cx + offset
        ln = 104 if longer else 76
        col = RED if longer else GREEN
        parts.append(f'<line x1="{px}" y1="{cy - ln}" x2="{px}" y2="{cy + ln}" stroke="{col}" stroke-width="6"/>')
        parts.append(text(px, cy + ln + 22, "longer: reflector" if longer else "shorter: director", 11, col, weight="bold"))
        if longer:
            parts.append(f'<path d="M {cx - 20} {cy} L {cx - 130} {cy}" stroke="{TEXT}" stroke-width="5"/>')
            parts.append(f'<path d="M {cx - 145} {cy} l 22 -13 l 0 26 z" fill="{TEXT}"/>')
            parts.append(text(cx - 80, cy - 16, "stronger", 11, TEXT, weight="bold"))
        else:
            parts.append(f'<path d="M {px + 20} {cy} L {px + 140} {cy}" stroke="{TEXT}" stroke-width="5"/>')
            parts.append(f'<path d="M {px + 155} {cy} l -22 -13 l 0 26 z" fill="{TEXT}"/>')
            parts.append(text(px + 80, cy - 16, "stronger", 11, TEXT, weight="bold"))
        parts.append(text(x0 + 212, 340, "from the dipole toward the new element" if not longer else "from the new element toward the dipole", 12, TEXT))
    return svg(w, h, "\n".join(parts), "Two panels. Adding a slightly shorter parasitic element, a director, beside a dipole makes radiation stronger in the direction from the dipole toward the new element. Adding a slightly longer element, a reflector, makes it stronger in the direction from the new element toward the dipole.")


# 3. Patterns from above ------------------------------------------------------------------------------------------
def patterns():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]

    def polar(cx, cy, fn, col):
        pts = []
        for i in range(361):
            t = math.radians(i)
            r = 120 * fn(t)
            pts.append(f"{cx + r * math.cos(t):.1f},{cy - r * math.sin(t):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{shade(col, -0.45)}" stroke="{col}" stroke-width="2.5"/>'

    cy = 215
    parts.append(text(227, 50, "Dipole: two equal lobes", 15, AMBER_LIGHT, weight="bold"))
    parts.append(polar(227, cy, lambda t: abs(math.cos(t)) ** 1.3, AMBER))
    parts.append(f'<line x1="227" y1="{cy - 60}" x2="227" y2="{cy + 60}" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(text(227, 375, "as much signal behind as in front", 12, MUTED, italic=True))
    parts.append(text(672, 50, "Three-element Yagi: one main lobe", 15, AMBER_LIGHT, weight="bold"))
    parts.append(polar(600, cy, lambda t: (max(math.cos(t), 0) ** 3) * 1.15 + 0.16 * max(-math.cos(t), 0) ** 3, GREEN))
    for dx in (-18, 0, 18):
        parts.append(f'<line x1="{600 + dx}" y1="{cy - 50}" x2="{600 + dx}" y2="{cy + 50}" stroke="{TEXT}" stroke-width="3"/>')
    parts.append(text(770, cy - 70, "forward", 12, GREEN, weight="bold"))
    parts.append(text(560, cy - 30, "back", 11, MUTED, "end", italic=True))
    parts.append(text(672, 375, "front-to-back ratio: forward power ÷ backward power", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two radiation patterns seen from above, illustrative shapes rather than modelled data. A dipole has two equal lobes, as much signal behind as in front. A three-element Yagi has one main forward lobe and a small back lobe; the front-to-back ratio is the forward power divided by the backward power.")


# 4. Quads and delta loops ---------------------------------------------------------------------------------------------
def loops():
    w, h = 900, 430
    parts = [common_defs(), panel(15, 15, 280, h - 30), panel(310, 15, 280, h - 30), panel(605, 15, 280, h - 30)]
    # quad, fed at bottom: horizontal
    for k, (title, shape, feed, pol, col) in enumerate((("Quad, fed at the bottom", "square", "bottom", "horizontal", AMBER),
                                                       ("Quad, fed on a side", "square", "side", "vertical", BLUE),
                                                       ("Delta loop, fed mid-bottom", "delta", "bottom", "horizontal", GREEN))):
        x0 = 15 + k * 295
        cx, cy = x0 + 140, 200
        parts.append(text(cx, 50, title, 14, AMBER_LIGHT, weight="bold"))
        if shape == "square":
            parts.append(f'<rect x="{cx - 80}" y="{cy - 80}" width="160" height="160" fill="none" stroke="{COPPER}" stroke-width="5"/>')
        else:
            parts.append(f'<polygon points="{cx},{cy - 95} {cx - 95},{cy + 70} {cx + 95},{cy + 70}" fill="none" stroke="{COPPER}" stroke-width="5"/>')
        fy = cy + (80 if shape == "square" else 70)
        fx, fyy = (cx, fy) if feed == "bottom" else (cx + 80, cy)
        parts.append(f'<circle cx="{fx}" cy="{fyy}" r="9" fill="{RED}"/>')
        parts.append(text(fx + (0 if feed == "bottom" else 14), fyy + (26 if feed == "bottom" else 4), "feed point", 11, RED, "middle" if feed == "bottom" else "start", weight="bold"))
        parts += pill(cx, 345, f"{pol} polarization", col, size=12, h=26, wpx=200)
        parts.append(text(cx, 382, "loop ≈ one wavelength: 306 ÷ f m", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Three loop antennas, each about one wavelength around, 306 divided by f metres. A quad loop fed at the centre of its bottom side is horizontally polarized. The same loop fed on a vertical side is vertically polarized. A delta loop, a triangle with its bottom side parallel to the ground, fed in the centre of the bottom side, is horizontally polarized.")


FIGURES = {"yagi.svg": yagi, "parasitic.svg": parasitic, "patterns.svg": patterns, "loops.svg": loops}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
