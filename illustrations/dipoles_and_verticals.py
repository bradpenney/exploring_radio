#!/usr/bin/env python3
"""Figures for docs/dipoles_and_verticals.md.

Computed: half-wave dipole length ~ 143 / f(MHz) metres (150 / f, the free-space
half wavelength, shortened about 5% for end effect): 3.75 MHz 38.1 m, 7.15 MHz
20.0 m, 14.2 MHz 10.1 m, 28.15 MHz 5.08 m, 146 MHz 0.98 m. Quarter-wave
~ 71.3 / f. Ideal half-wave dipole feed impedance in free space ~73 ohms; a
quarter-wave ground plane with horizontal radials is about half that, ~36 ohms;
drooping the radials raises it toward 50 ohms.

Height and takeoff angle (added 2026-12-08): a horizontal dipole over perfectly
conducting ground, broadside, has the elevation pattern |sin(2 pi (h / lambda) sin theta)|
(direct wave plus the inverted ground reflection); the lowest lobe peaks at
sin theta = lambda / (4 h). One wire 10.56 m up (lambda / 4 on 7.1 MHz, 300 / 7.1 = 42.25 m)
is lambda / 2 on 14.2 MHz (21.13 m) and one wavelength on 28.4 MHz (10.56 m): lowest-lobe
peaks 90, 30 and 14.5 degrees; at one wavelength a second lobe peaks at asin(3/4) = 48.6
degrees with a null at 30. Real ground shifts these a little.

Usage:
    python3 illustrations/dipoles_and_verticals.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "dipoles_and_verticals"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"
COPPER = "#d08a4a"


# 1. Dipole lengths ----------------------------------------------------------------------------------------------
def lengths():
    w, h = 900, 450
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Half-wave dipole length ≈ 143 ÷ frequency in MHz (metres)", 16, AMBER_LIGHT, weight="bold"))
    base, top = 330, 110
    rows = [(3.75, "80 m"), (7.15, "40 m"), (14.2, "20 m"), (28.15, "10 m"), (146.0, "2 m")]
    for k, (f, band) in enumerate(rows):
        ln = 143 / f
        hh = (math.log10(ln) + 0.3) / (math.log10(38.13) + 0.3) * (base - top)
        x = 100 + k * 150
        col = AMBER if f < 30 else GREEN
        parts += box3d(x, base, 80, 35, hh, col)
        lab = f"{ln:.2f} m" if ln < 10 else f"{ln:.1f} m"
        parts.append(text(x + 52, base - hh - 22, lab, 15, TEXT, weight="bold"))
        parts.append(text(x + 40, base + 24, f"{f:g} MHz", 12, TEXT))
        parts.append(text(x + 40, base + 42, f"{band} band", 11, MUTED, italic=True))
    parts.append(text(w / 2, 405, "143 is 150 (a free-space half wavelength) shortened about 5% for end effect. Bars on a log scale.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Bars on a logarithmic scale of half-wave dipole length, 143 divided by frequency in megahertz: 3.75 megahertz in the 80 metre band, 38.1 metres; 7.15 megahertz in the 40 metre band, 20.0 metres; 14.2 megahertz in the 20 metre band, 10.1 metres; 28.15 megahertz in the 10 metre band, 5.08 metres; 146 megahertz in the 2 metre band, 0.98 metres. 143 is 150, a free-space half wavelength, shortened about 5 percent for end effect.")


# 2. Radiation patterns --------------------------------------------------------------------------------------------
def patterns():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, 280, h - 30), panel(310, 15, 280, h - 30), panel(605, 15, 280, h - 30)]
    # isotropic sphere
    cx, cy = 155, 200
    parts.append(text(cx, 50, "Isotropic: a sphere", 14, AMBER_LIGHT, weight="bold"))
    parts.append(f'<defs><radialGradient id="sph" cx="0.35" cy="0.35" r="0.7"><stop offset="0" stop-color="{shade(TEAL, 0.5)}"/><stop offset="1" stop-color="{shade(TEAL, -0.5)}"/></radialGradient>'
                 f'<radialGradient id="tor" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="{shade(AMBER, 0.4)}"/><stop offset="1" stop-color="{shade(AMBER, -0.55)}"/></radialGradient></defs>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="90" fill="url(#sph)" opacity="0.9"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#ffffff"/>')
    parts.append(text(cx, 330, "a hypothetical point source,", 11, MUTED, italic=True))
    parts.append(text(cx, 346, "equal in every direction", 11, MUTED, italic=True))
    # dipole torus (side view, dipole vertical)
    cx = 450
    parts.append(text(cx, 50, "Half-wave dipole: a donut", 14, AMBER_LIGHT, weight="bold"))
    parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="118" ry="48" fill="url(#tor)"/>')
    parts.append(f'<ellipse cx="{cx}" cy="{cy - 4}" rx="34" ry="13" fill="#1e2430"/>')
    parts.append(f'<line x1="{cx}" y1="{cy - 85}" x2="{cx}" y2="{cy + 85}" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(text(cx, 330, "a torus around the wire:", 11, MUTED, italic=True))
    parts.append(text(cx, 346, "nothing off the ends", 11, MUTED, italic=True))
    # top view N/S dipole
    cx = 745
    parts.append(text(cx, 50, "Ends north–south, from above", 14, AMBER_LIGHT, weight="bold"))
    pts = []
    for i in range(361):
        t = math.radians(i)
        r = 100 * abs(math.cos(t)) ** 1.3
        pts.append(f"{cx + r * math.cos(t):.1f},{cy - r * math.sin(t):.1f}")
    parts.append(f'<polygon points="{" ".join(pts)}" fill="{shade(AMBER, -0.45)}" stroke="{AMBER}" stroke-width="2.5"/>')
    parts.append(f'<line x1="{cx}" y1="{cy - 70}" x2="{cx}" y2="{cy + 70}" stroke="{TEXT}" stroke-width="4"/>')
    for lab, dx, dy in (("N", 0, -100), ("S", 0, 112), ("E", 125, 5), ("W", -125, 5)):
        parts.append(text(cx + dx, cy + dy, lab, 13, MUTED, weight="bold"))
    parts.append(text(cx, 330, "radiates mostly east and west,", 11, MUTED, italic=True))
    parts.append(text(cx, 346, "broadside to the wire", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Three panels. An isotropic radiator, a hypothetical point source, radiates equally in every direction: a sphere. A half-wave dipole radiates in a torus, a donut, around the wire, with nothing off its ends. Seen from above, a horizontal dipole with its ends pointing north and south radiates mostly east and west, broadside to the wire.")


# 3. Polarization -------------------------------------------------------------------------------------------------
def polarization():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    for k, (title, vertical, note) in enumerate((("Horizontal polarization", False, "elements parallel to the ground"),
                                                ("Vertical polarization", True, "element perpendicular to the ground"))):
        x0 = 15 + k * 445
        cx = x0 + 212
        parts.append(text(cx, 50, title, 15, AMBER_LIGHT, weight="bold"))
        parts.append(f'<rect x="{x0 + 20}" y="300" width="385" height="14" fill="{shade(GREEN, -0.6)}"/>')
        parts.append(text(x0 + 40, 330, "ground", 10, MUTED, "start", italic=True))
        if vertical:
            parts.append(f'<line x1="{x0 + 90}" y1="150" x2="{x0 + 90}" y2="298" stroke="{COPPER}" stroke-width="6"/>')
        else:
            parts.append(f'<line x1="{x0 + 40}" y1="200" x2="{x0 + 140}" y2="200" stroke="{COPPER}" stroke-width="6"/>')
        parts.append(text(x0 + 90, 125 if vertical else 180, "antenna", 11, MUTED, italic=True))
        # E-field arrows travelling right
        for j in range(5):
            x = x0 + 190 + j * 45
            amp = 40 * math.cos(j * math.pi / 3)
            if vertical:
                parts.append(f'<line x1="{x}" y1="{200 - amp}" x2="{x}" y2="{200 + amp}" stroke="{RED}" stroke-width="3"/>')
            else:
                parts.append(f'<line x1="{x - abs(amp) * 0.55:.1f}" y1="200" x2="{x + abs(amp) * 0.55:.1f}" y2="200" stroke="{RED}" stroke-width="3"/>')
        parts.append(text(cx + 70, 255, "electric field →", 12, RED, weight="bold"))
        parts.append(text(cx, 290, note, 11, TEXT))
    return svg(w, h, "\n".join(parts), "Two panels. Horizontal polarization: an antenna with its elements parallel to the ground sends out a wave whose electric field lies parallel to the Earth's surface. Vertical polarization: an antenna perpendicular to the ground sends out a wave whose electric field is perpendicular to the Earth's surface.")


# 4. Verticals: radials and loading -------------------------------------------------------------------------------
def verticals():
    w, h = 900, 460
    parts = [common_defs(), panel(15, 15, 280, h - 30), panel(310, 15, 280, h - 30), panel(605, 15, 280, h - 30)]
    # elevated ground plane, horizontal radials
    for k, (title, droop, z, note) in enumerate((("Horizontal radials", 0, "about 36 Ω", "half a dipole's 73 Ω"),
                                                 ("Drooping radials", 55, "close to 50 Ω", "a good match to 50 Ω coax"))):
        x0 = 15 + k * 295
        cx = x0 + 140
        parts.append(text(cx, 50, title, 14, AMBER_LIGHT, weight="bold"))
        parts.append(f'<line x1="{cx}" y1="90" x2="{cx}" y2="230" stroke="{COPPER}" stroke-width="5"/>')
        for dx in (-100, 100):
            parts.append(f'<line x1="{cx}" y1="232" x2="{cx + dx}" y2="{232 + droop}" stroke="{COPPER}" stroke-width="4"/>')
        parts.append(f'<line x1="{cx}" y1="232" x2="{cx - 55}" y2="{240 + droop * 0.5}" stroke="{shade(COPPER, -0.3)}" stroke-width="3"/>')
        parts.append(f'<line x1="{cx}" y1="232" x2="{cx + 55}" y2="{240 + droop * 0.5}" stroke="{shade(COPPER, -0.3)}" stroke-width="3"/>')
        parts.append(f'<line x1="{cx}" y1="236" x2="{cx}" y2="380" stroke="#1a1a1a" stroke-width="7"/>')
        parts.append(text(cx + 12, 360, "50 Ω coax", 10, MUTED, "start", italic=True))
        parts += pill(cx, 405, z, AMBER if droop == 0 else GREEN, size=12, h=26, wpx=150)
        parts.append(text(cx, 438, note, 11, MUTED, italic=True))
    # mobile whip with loading coil
    cx = 745
    parts.append(text(cx, 50, "Short whip + loading coil", 14, AMBER_LIGHT, weight="bold"))
    parts.append(f'<rect x="{cx - 110}" y="330" width="220" height="40" rx="14" fill="#4a5568"/>')
    parts.append(text(cx, 356, "vehicle roof", 11, TEXT, italic=True))
    parts.append(f'<line x1="{cx}" y1="100" x2="{cx}" y2="200" stroke="{TEXT}" stroke-width="4"/>')
    parts += box3d(cx - 16, 250, 32, 14, 50, PURPLE, shadow=False)
    parts.append(f'<line x1="{cx}" y1="250" x2="{cx}" y2="330" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(text(cx + 30, 228, "loading coil", 12, PURPLE, "start", weight="bold"))
    parts.append(text(cx, 400, "too short: capacitive reactance;", 11, TEXT))
    parts.append(text(cx, 418, "the coil's inductance cancels it", 11, TEXT))
    parts.append(text(cx, 436, "and lowers the resonant frequency", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Three panels. An elevated quarter-wave ground plane with horizontal radials has a feed impedance of about 36 ohms, half a dipole's 73 ohms. Drooping the radials downward brings it close to 50 ohms, a good match to 50 ohm coax. A short whip on a vehicle roof is too short for its band, so it shows capacitive reactance; a loading coil in series adds inductance that cancels it and lowers the resonant frequency.")


def takeoff():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "One wire, 10.6 m up: the band decides how high it is", 16, AMBER_LIGHT, weight="bold"))
    for k, (band, hl, frac, col, note) in enumerate((
            ("40 m (7.1 MHz)", 0.25, "a quarter wavelength high", GREEN, "peak straight up, 90°: NVIS"),
            ("20 m (14.2 MHz)", 0.5, "half a wavelength high", BLUE, "peak at 30°"),
            ("10 m (28.4 MHz)", 1.0, "one wavelength high", PURPLE, "main lobe 14.5°, second 48.6°"))):
        cx, gy, R = 160 + k * 290, 300, 120
        parts.append(text(cx, 82, band, 14, col, weight="bold"))
        parts.append(text(cx, 100, frac, 11, MUTED, italic=True))
        for a in (15, 30, 45, 60, 90):
            t = math.radians(a)
            parts.append(f'<line x1="{cx}" y1="{gy}" x2="{cx + R * math.cos(t):.1f}" y2="{gy - R * math.sin(t):.1f}" '
                         f'stroke="{MUTED}" stroke-opacity="0.25" stroke-dasharray="3 4"/>')
        parts.append(f'<path d="M{cx - R},{gy} A{R},{R} 0 0,1 {cx + R},{gy}" fill="none" stroke="{MUTED}" stroke-opacity="0.3"/>')
        pts = []
        vals = [abs(math.sin(2 * math.pi * hl * math.sin(math.radians(i / 2)))) for i in range(361)]
        m = max(vals)
        for i, v in enumerate(vals):
            t = math.radians(i / 2)
            pts.append(f"{cx + R * v / m * math.cos(t):.1f},{gy - R * v / m * math.sin(t):.1f}")
        parts.append(f'<polygon points="{' '.join(pts)}" fill="{col}" fill-opacity="0.35" stroke="{col}" stroke-width="2.5" '
                     f'stroke-linejoin="round"/>')
        parts.append(f'<rect x="{cx - 125}" y="{gy}" width="250" height="10" fill="{shade(COPPER, -0.45)}"/>')
        parts.append(f'<circle cx="{cx}" cy="{gy - 6}" r="4" fill="{AMBER}"/>')
        parts.append(text(cx + 127, gy + 4, "0°", 9, MUTED, "start"))
        parts.append(text(cx, gy - R - 6, "90°", 9, MUTED))
        parts.append(text(cx, gy + 34, note, 12, TEXT, weight="bold"))
    parts.append(text(w / 2, 362, "Elevation patterns broadside to the wire, over perfectly conducting ground (computed). "
                      "Lower angles reach farther per hop.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "One wire, 10.6 metres up: the band decides how high it is. On 40 metres, 7.1 megahertz, it is a quarter "
               "wavelength high and radiates mostly straight up, at 90 degrees: near vertical incidence sky wave. On 20 "
               "metres, 14.2 megahertz, it is half a wavelength high and its pattern peaks at 30 degrees. On 10 metres, "
               "28.4 megahertz, it is one wavelength high: the main lobe peaks at 14.5 degrees and a second lobe at 48.6 "
               "degrees. Elevation patterns broadside to the wire, computed over perfectly conducting ground. Lower angles "
               "reach farther per hop.")


FIGURES = {"lengths.svg": lengths, "patterns.svg": patterns, "polarization.svg": polarization, "verticals.svg": verticals, "takeoff.svg": takeoff}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
