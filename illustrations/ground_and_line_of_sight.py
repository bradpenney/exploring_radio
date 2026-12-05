#!/usr/bin/env python3
"""Figures for docs/ground_and_line_of_sight.md.

Computed: radio horizon with the standard 4/3-earth refraction model,
d(km) = 4.12 (sqrt(h1) + sqrt(h2)) with heights in metres, against the
geometric 3.57 (sqrt(h1) + sqrt(h2)): a 1.5 m handheld to a 30 m repeater is
27.6 km by radio, 23.9 km by eye. Multipath nulls on 2 m (146 MHz) repeat about
every half wavelength, 1.03 m, for a direct and a reflected path of similar
strength. Region heights from UCAR Center for Science Education (scied.ucar.edu).

Usage:
    python3 illustrations/ground_and_line_of_sight.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "ground_and_line_of_sight"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


def earth(parts, cx, cy, r, a0, a1):
    pts = [f"{cx + r * math.cos(math.radians(a)):.1f},{cy - r * math.sin(math.radians(a)):.1f}" for a in range(a0, a1 + 1)]
    parts.append(f'<polygon points="{cx},{cy} {" ".join(pts)}" fill="{shade(GREEN, -0.6)}" stroke="{GREEN}" stroke-width="2"/>')


# 1. Three ways a signal travels -------------------------------------------------------------------------------
def three_paths():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Three ways a signal gets from here to there", 16, AMBER_LIGHT, weight="bold"))
    cx, cy, r = 450, 1380, 1000
    # ionosphere band
    pts_o = [f"{cx + (r + 190) * math.cos(math.radians(a)):.1f},{cy - (r + 190) * math.sin(math.radians(a)):.1f}" for a in range(70, 111)]
    pts_i = [f"{cx + (r + 155) * math.cos(math.radians(a)):.1f},{cy - (r + 155) * math.sin(math.radians(a)):.1f}" for a in range(110, 69, -1)]
    parts.append(f'<polygon points="{" ".join(pts_o + pts_i)}" fill="{shade(PURPLE, -0.45)}" opacity="0.8"/>')
    parts.append(text(cx, cy - r - 196, "ionosphere", 12, PURPLE, weight="bold"))
    earth(parts, cx, cy, r, 70, 110)
    tx_a, rx_a, far_a = 104, 96, 77
    def P(a, rr):
        return cx + rr * math.cos(math.radians(a)), cy - rr * math.sin(math.radians(a))
    tx = P(tx_a, r + 25)
    parts.append(f'<line x1="{P(tx_a, r)[0]:.1f}" y1="{P(tx_a, r)[1]:.1f}" x2="{tx[0]:.1f}" y2="{tx[1]:.1f}" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(text(tx[0], tx[1] - 10, "transmitter", 11, TEXT, weight="bold"))
    # ground wave: follows the curve
    gp = [f"{P(a, r + 6)[0]:.1f},{P(a, r + 6)[1]:.1f}" for a in [tx_a - i * 0.25 for i in range(0, 33)]]
    parts.append(f'<polyline points="{" ".join(gp)}" fill="none" stroke="{AMBER}" stroke-width="4"/>')
    gx, gy = P(tx_a - 4, r - 26)
    parts.append(text(gx, gy, "ground wave", 12, AMBER_LIGHT, weight="bold"))
    # line of sight to a tall receiver
    rx = P(rx_a, r + 40)
    parts.append(f'<line x1="{P(rx_a, r)[0]:.1f}" y1="{P(rx_a, r)[1]:.1f}" x2="{rx[0]:.1f}" y2="{rx[1]:.1f}" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(f'<line x1="{tx[0]:.1f}" y1="{tx[1]:.1f}" x2="{rx[0]:.1f}" y2="{rx[1]:.1f}" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 5"/>')
    parts.append(text((tx[0] + rx[0]) / 2 - 10, (tx[1] + rx[1]) / 2 - 30, "line of sight", 12, BLUE, weight="bold"))
    # sky wave
    top = P((tx_a + far_a) / 2, r + 160)
    far = P(far_a, r + 4)
    parts.append(f'<polyline points="{tx[0]:.1f},{tx[1]:.1f} {top[0]:.1f},{top[1]:.1f} {far[0]:.1f},{far[1]:.1f}" fill="none" stroke="{RED}" stroke-width="3"/>')
    parts.append(text(top[0] + 90, top[1] + 60, "sky wave", 12, RED, weight="bold"))
    parts.append(text(far[0], far[1] - 14, "far away", 11, TEXT, italic=True))
    parts.append(text(w / 2, 450, "Ground wave hugs the surface; line of sight goes straight; sky wave is returned by the ionosphere.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A curved section of the Earth with the ionosphere above it. From a transmitter, a ground wave follows the curve of the surface; a line-of-sight path runs straight to a nearby tall antenna; and a sky wave goes up to the ionosphere and comes back down far away.")


# 2. The radio horizon -------------------------------------------------------------------------------------------
def horizon():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The radio horizon is a little farther than the eye can see", 16, AMBER_LIGHT, weight="bold"))
    cx, cy, r = 450, 1760, 1400
    earth(parts, cx, cy, r, 68, 112)

    def P(a, rr):
        return cx + rr * math.cos(math.radians(a)), cy - rr * math.sin(math.radians(a))
    hh = P(104, r)
    parts.append(f'<line x1="{hh[0]:.1f}" y1="{hh[1]:.1f}" x2="{hh[0]:.1f}" y2="{hh[1] - 18:.1f}" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(text(hh[0], hh[1] - 26, "handheld, 1.5 m", 11, TEXT, weight="bold"))
    rp = P(80, r)
    parts.append(f'<line x1="{rp[0]:.1f}" y1="{rp[1]:.1f}" x2="{rp[0]:.1f}" y2="{rp[1] - 90:.1f}" stroke="{TEXT}" stroke-width="5"/>')
    parts.append(text(rp[0], rp[1] - 100, "repeater, 30 m", 11, TEXT, weight="bold"))
    a, b = (hh[0], hh[1] - 18), (rp[0], rp[1] - 90)
    parts.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5 5"/>')
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    parts.append(f'<path d="M {a[0]:.1f} {a[1]:.1f} Q {mx:.1f} {my - 40:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{BLUE}" stroke-width="3.5"/>')
    parts.append(text(mx, my - 36, "radio path, bent gently downward by the troposphere", 11, BLUE, weight="bold"))
    parts += pill(300, 100, "by eye: about 23.9 km", shade(MUTED, -0.35), size=12, h=28, wpx=230)
    parts += pill(600, 100, "by radio: about 27.6 km", BLUE, size=12, h=28, wpx=230)
    parts.append(text(w / 2, 136, "d ≈ 4.12 × (√h₁ + √h₂) km, heights in metres: the standard 4/3-Earth refraction model.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A handheld 1.5 metres high and a repeater antenna 30 metres high on the curved Earth. The visible horizon between them is about 23.9 kilometres; the radio path, bent gently downward by normal refraction in the troposphere, reaches about 27.6 kilometres. The formula is d approximately 4.12 times the sum of the square roots of the two heights in metres, the standard 4/3-Earth model.")


# 3. Ducting ---------------------------------------------------------------------------------------------------------
def ducting():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Tropospheric ducting: a temperature inversion traps VHF signals", 16, AMBER_LIGHT, weight="bold"))
    parts.append(f'<rect x="40" y="280" width="820" height="30" fill="{shade(GREEN, -0.6)}"/>')
    parts.append(f'<rect x="40" y="150" width="820" height="26" fill="{shade(AMBER, -0.5)}" opacity="0.7"/>')
    parts.append(text(450, 168, "warm air layer above cooler air: an inversion", 12, AMBER_LIGHT, weight="bold"))
    parts.append(f'<line x1="90" y1="280" x2="90" y2="236" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(f'<line x1="810" y1="280" x2="810" y2="236" stroke="{TEXT}" stroke-width="4"/>')
    pts = []
    for i in range(0, 721):
        x = 90 + i
        y = 234 - 52 * abs(math.sin(math.pi * i / 180))
        pts.append(f"{x},{y:.1f}")
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    parts.append(text(90, 332, "station A", 11, TEXT, weight="bold"))
    parts.append(text(810, 332, "station B, hundreds of km away", 11, TEXT, "end", weight="bold"))
    parts.append(text(0, 0, "", 11, TEXT, weight="bold"))
    parts.append(text(450, 365, "Signals bend back down at the inversion and travel far beyond the normal horizon.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A VHF signal leaving station A bends back down each time it reaches a layer of warm air lying over cooler air, a temperature inversion, and travels in a series of hops between the inversion and the ground to station B, hundreds of kilometres away, far beyond the normal horizon.")


# 4. Multipath -------------------------------------------------------------------------------------------------------
def multipath():
    w, h = 900, 440
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    parts.append(text(227, 50, "Two paths to one handheld", 15, AMBER_LIGHT, weight="bold"))
    parts += box3d(330, 330, 70, 30, 200, "#4a5568", shadow=False)
    parts.append(text(365, 120, "building", 11, TEXT, italic=True))
    parts.append(f'<line x1="70" y1="160" x2="70" y2="330" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(text(70, 150, "repeater", 11, TEXT, weight="bold"))
    parts.append(f'<line x1="200" y1="300" x2="200" y2="330" stroke="{TEXT}" stroke-width="3"/>')
    parts.append(text(200, 350, "you", 11, TEXT, weight="bold"))
    parts.append(f'<line x1="72" y1="165" x2="198" y2="298" stroke="{BLUE}" stroke-width="3"/>')
    parts.append(f'<polyline points="72,165 328,230 202,298" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>')
    parts.append(text(110, 260, "direct", 11, BLUE, weight="bold"))
    parts.append(text(270, 200, "reflected", 11, RED, weight="bold"))
    # strength vs position
    parts.append(text(672, 50, "Signal strength as you walk (2 m band)", 15, AMBER_LIGHT, weight="bold"))
    L, R, B = 500, 860, 320
    pts = []
    for i in range(361):
        x = i / 360 * 3.0
        s = abs(1 + 0.85 * complex(math.cos(2 * math.pi * x / 1.03), math.sin(2 * math.pi * x / 1.03)))
        pts.append(f"{L + (R - L) * i / 360:.1f},{B - s * 95:.1f}")
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{AMBER}" stroke-width="3"/>')
    parts.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{MUTED}" stroke-width="1.5"/>')
    for m in range(4):
        parts.append(text(L + (R - L) * m / 3, B + 20, f"{m} m", 11, MUTED))
    parts.append(text(672, 370, "deep nulls about every half wavelength, ~1 m", 12, TEXT, weight="bold"))
    parts.append(text(672, 392, "step a little way and the signal comes back", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Left: a repeater's signal reaches a handheld directly and also by reflection off a building. Right: as you walk, the two paths alternately add and cancel, so the signal strength on the 2 metre band swings through deep nulls about every half wavelength, roughly 1 metre; stepping a little way brings the signal back.")


FIGURES = {"three_paths.svg": three_paths, "horizon.svg": horizon, "ducting.svg": ducting, "multipath.svg": multipath}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
