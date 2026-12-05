#!/usr/bin/env python3
"""Figures for docs/feedlines.md.

Sources (fetched 2026-10-11, saved under .cache/src/belden/):
- Belden 8240 (RG-58): PE insulation 2.95 mm over a 20 AWG (0.812 mm) solid
  conductor, 52 ohm nominal (51.5 +/- 1.5), 66% velocity of propagation;
  attenuation 1.1 / 3.8 / 8.4 dB per 100 ft at 10 / 100 / 400 MHz.
- Belden 8267 (RG-213): 50 ohm, 66%; 0.55 / 1.9 / 4.1 dB per 100 ft.
Computed: coax Z0 = (138 / sqrt(er)) log10(D/d) with er = 2.25 for PE gives
51.5 ohm for RG-58; velocity factor 1/sqrt(2.25) = 0.67. Open-wire
Z0 = 276 log10(2S/d): 2 mm wire at 150 mm spacing gives about 600 ohm.
Power left after 100 ft (30.5 m) from 100 W = 100 x 10^(-dB/10).

Usage:
    python3 illustrations/feedlines.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "feedlines"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"
COPPER = "#d08a4a"
LOSS = {"RG-58": {10: 1.1, 100: 3.8, 400: 8.4}, "RG-213": {10: 0.55, 100: 1.9, 400: 4.1}}


def rod(x1, x2, y, r, col):
    """A horizontal cylinder from x1 to x2, seen slightly from the side."""
    return [f'<rect x="{x1}" y="{y - r}" width="{x2 - x1}" height="{2 * r}" fill="{col}"/>',
            f'<rect x="{x1}" y="{y - r}" width="{x2 - x1}" height="{r * 0.6:.1f}" fill="#ffffff" opacity="0.18"/>',
            f'<rect x="{x1}" y="{y + r * 0.45:.1f}" width="{x2 - x1}" height="{r * 0.55:.1f}" fill="#000000" opacity="0.22"/>',
            f'<ellipse cx="{x2}" cy="{y}" rx="{r * 0.45:.1f}" ry="{r}" fill="{shade(col, 0.15)}"/>']


# 1. Three kinds of line ----------------------------------------------------------------------------------------
def line_types():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Three kinds of transmission line", 16, AMBER_LIGHT, weight="bold"))
    # coax: stepped layers
    y = 140
    parts.append(text(40, y - 40, "Coaxial cable", 15, AMBER_LIGHT, "start", weight="bold"))
    parts.append(text(40, y + 52, "unbalanced: the shield is grounded", 11, MUTED, "start", italic=True))
    parts += rod(250, 520, y, 30, "#1a1a1a")
    parts += rod(520, 610, y, 26, shade("#c0c0c0", -0.3))
    parts += rod(610, 700, y, 22, "#e8e8e8")
    parts += rod(700, 790, y, 6, COPPER)
    for x, lab in [(385, "jacket"), (565, "braid shield"), (655, "dielectric"), (760, "centre conductor")]:
        parts.append(text(x, y - 42, lab, 11, TEXT))
    # window line
    y = 270
    parts.append(text(40, y - 40, "Window line / twin-lead", 15, AMBER_LIGHT, "start", weight="bold"))
    parts.append(text(40, y + 52, "balanced: two wires embedded in insulation", 11, MUTED, "start", italic=True))
    parts.append(f'<rect x="250" y="{y - 26}" width="540" height="52" rx="6" fill="#2a2a2a"/>')
    for x in range(300, 780, 80):
        parts.append(f'<rect x="{x}" y="{y - 14}" width="44" height="28" rx="4" fill="{shade(TEXT, -0.75)}"/>')
    parts += rod(250, 790, y - 18, 5, COPPER)
    parts += rod(250, 790, y + 18, 5, COPPER)
    # open wire
    y = 395
    parts.append(text(40, y - 40, "Open-wire (ladder) line", 15, AMBER_LIGHT, "start", weight="bold"))
    parts.append(text(40, y + 52, "balanced: bare wires and insulated spreaders", 11, MUTED, "start", italic=True))
    parts += rod(250, 790, y - 26, 4, COPPER)
    parts += rod(250, 790, y + 26, 4, COPPER)
    for x in range(290, 790, 110):
        parts.append(f'<rect x="{x}" y="{y - 32}" width="12" height="64" rx="3" fill="{shade(AMBER, -0.35)}"/>')
    return svg(w, h, "\n".join(parts), "Three kinds of transmission line. Coaxial cable, cut back in layers: a jacket, a braid shield, a dielectric, and a centre conductor; it is unbalanced, with the shield grounded. Window line or twin-lead: two wires embedded side by side in insulation with windows cut out; it is balanced. Open-wire or ladder line: two bare wires held apart by insulated spreaders; also balanced.")


# 2. Characteristic impedance from geometry ---------------------------------------------------------------------------
def geometry():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    # coax cross-section
    cx, cy = 227, 205
    parts.append(text(cx, 50, "Coax: ratio of diameters", 15, AMBER_LIGHT, weight="bold"))
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="112" fill="#1a1a1a"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="100" fill="{shade("#c0c0c0", -0.3)}"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="92" fill="#e8e8e8"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="25" fill="{COPPER}"/>')
    parts.append(f'<line x1="{cx - 92}" y1="{cy + 2}" x2="{cx + 92}" y2="{cy + 2}" stroke="{BLUE}" stroke-width="2.5"/>')
    parts.append(text(cx, cy - 44, "D = 2.95 mm", 12, BLUE, weight="bold"))
    parts.append(f'<line x1="{cx - 25}" y1="{cy + 34}" x2="{cx + 25}" y2="{cy + 34}" stroke="{RED}" stroke-width="2.5"/>')
    parts.append(text(cx, cy + 52, "d = 0.81 mm", 12, RED, weight="bold"))
    parts.append(text(cx, 345, "RG-58: (138 ÷ √2.25) × log(2.95 ÷ 0.81) ≈ 51.5 Ω", 12, TEXT, weight="bold"))
    parts.append(text(cx, 366, "Belden specifies 51.5 ± 1.5 Ω", 11, MUTED, italic=True))
    # open wire
    cx2 = 672
    parts.append(text(cx2, 50, "Open wire: spacing and diameter", 15, AMBER_LIGHT, weight="bold"))
    for dx in (-90, 90):
        parts.append(f'<circle cx="{cx2 + dx}" cy="{cy}" r="9" fill="{COPPER}"/>')
    parts.append(f'<line x1="{cx2 - 90}" y1="{cy - 40}" x2="{cx2 + 90}" y2="{cy - 40}" stroke="{BLUE}" stroke-width="2.5"/>')
    parts.append(text(cx2, cy - 50, "S = 150 mm (centre to centre)", 12, BLUE, weight="bold"))
    parts.append(text(cx2 + 90, cy + 32, "d = 2 mm", 12, RED, weight="bold"))
    parts.append(text(cx2, 345, "276 × log(2 × 150 ÷ 2) ≈ 600 Ω", 12, TEXT, weight="bold"))
    parts.append(text(cx2, 366, "wider spacing or thinner wire: higher impedance", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two cross-sections. Coax: characteristic impedance is set by the ratio of the dielectric's diameter, 2.95 millimetres, to the centre conductor's, 0.81 millimetres, and by the dielectric; for RG-58, 138 divided by the square root of 2.25, times the log of 2.95 over 0.81, is about 51.5 ohms, which is Belden's specification. Open wire: two 2 millimetre wires spaced 150 millimetres centre to centre give 276 times the log of 150, about 600 ohms; wider spacing or thinner wire gives higher impedance.")


# 3. Loss: RG-58 vs RG-213 -------------------------------------------------------------------------------------------
def loss():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "100 W into 30 m (100 ft) of coax: what reaches the antenna", 16, AMBER_LIGHT, weight="bold"))
    base, scale = 340, 2.3
    for k, f in enumerate((10, 100, 400)):
        gx = 110 + k * 260
        parts.append(text(gx + 85, 380, f"{f} MHz", 14, TEXT, weight="bold"))
        for j, (name, col) in enumerate((("RG-58", RED), ("RG-213", GREEN))):
            db = LOSS[name][f]
            pw = 100 * 10 ** (-db / 10)
            x = gx + j * 95
            parts += box3d(x, base, 70, 30, pw * scale, col)
            parts.append(text(x + 45, base - pw * scale - 26, f"{pw:.1f} W", 13, TEXT, weight="bold"))
            parts.append(text(x + 35, base + 18, name, 11, col, weight="bold"))
            parts.append(text(x + 45, base - pw * scale - 44, f"−{db} dB", 10, MUTED))
    parts.append(text(w / 2, 420, "Belden 8240 (RG-58) and 8267 (RG-213) nominal attenuation. Loss grows with frequency and with length.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Bars showing what is left of 100 watts after 30 metres, 100 feet, of coax, from Belden's datasheets. At 10 megahertz: RG-58 loses 1.1 dB, leaving 77.6 watts; RG-213 loses 0.55 dB, leaving 88.1 watts. At 100 megahertz: RG-58 3.8 dB, 41.7 watts; RG-213 1.9 dB, 64.6 watts. At 400 megahertz: RG-58 8.4 dB, 14.5 watts; RG-213 4.1 dB, 38.9 watts. Loss grows with frequency and with length.")


# 4. The balun -------------------------------------------------------------------------------------------------------
def balun():
    w, h = 900, 430
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    for k, (title, ok) in enumerate((("Coax straight to a dipole", False), ("With a balun at the feed point", True))):
        x0 = 15 + k * 445
        cx = x0 + 212
        parts.append(text(cx, 50, title, 15, AMBER_LIGHT, weight="bold"))
        parts.append(f'<line x1="{x0 + 30}" y1="110" x2="{cx - 10}" y2="110" stroke="{COPPER}" stroke-width="5"/>')
        parts.append(f'<line x1="{cx + 10}" y1="110" x2="{x0 + 395}" y2="110" stroke="{COPPER}" stroke-width="5"/>')
        parts.append(text(x0 + 80, 96, "dipole: balanced", 11, MUTED, italic=True))
        if ok:
            parts += box3d(cx - 22, 140, 44, 18, 28, PURPLE, shadow=False)
            parts.append(text(cx + 44, 130, "balun", 12, PURPLE, "start", weight="bold"))
            parts.append(f'<line x1="{cx - 6}" y1="110" x2="{cx - 6}" y2="112" stroke="{COPPER}" stroke-width="3"/>')
        parts.append(f'<rect x="{cx - 7}" y="{142 if ok else 112}" width="14" height="{300 - (142 if ok else 112)}" fill="#1a1a1a" stroke="{shade(TEXT, -0.5)}"/>')
        parts.append(text(cx + 20, 280, "coax: unbalanced", 11, MUTED, "start", italic=True))
        if not ok:
            for yy in range(150, 290, 34):
                parts.append(f'<path d="M {cx + 10} {yy} q 12 -10 24 0 q 12 10 24 0" fill="none" stroke="{RED}" stroke-width="2.5"/>')
            parts.append(text(cx - 18, 200, "current on the", 11, RED, "end", weight="bold"))
            parts.append(text(cx - 18, 216, "outside of the shield", 11, RED, "end", weight="bold"))
            parts += pill(cx, 360, "the feedline radiates; RF in the shack", RED, size=12, h=28, wpx=320)
        else:
            parts += pill(cx, 360, "current stays inside; only the antenna radiates", GREEN, size=12, h=28, wpx=360)
    return svg(w, h, "\n".join(parts), "Two panels. Coax straight to a dipole: the dipole is balanced and the coax unbalanced, so current flows on the outside of the shield, the feedline radiates, and RF can come back into the shack. With a balun at the feed point, between the coax and the antenna: the current stays inside the coax and only the antenna radiates.")


FIGURES = {"line_types.svg": line_types, "geometry.svg": geometry, "loss.svg": loss, "balun.svg": balun}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
