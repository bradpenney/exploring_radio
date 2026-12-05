#!/usr/bin/env python3
"""Figures for docs/logs_maps_and_time.md.

Computed: Maidenhead locator for Halifax (44.65 N, 63.57 W) = FN84fp
(field 20 x 10 degrees, square 2 x 1 degree, subsquare 5' x 2.5'). Great-circle
bearing Halifax to Auckland (36.85 S, 174.76 E): about 259 degrees short path,
79 degrees long path (180 degrees apart). Time example: 19:00 UTC at UTC-6 is
13:00 local. CHU facts from NRC (nrc.canada.ca, CHU page): 3330, 7850 and
14670 kHz, announced time UTC since 1990. Call signs are format examples.

Usage:
    python3 illustrations/logs_maps_and_time.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "logs_maps_and_time"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


# 1. Short path and long path -----------------------------------------------------------------------------------------
def paths():
    w, h = 900, 460
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Bearings from an azimuthal map centred on Halifax", 16, AMBER_LIGHT, weight="bold"))
    cx, cy, r = 330, 255, 140
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{shade(BLUE, -0.6)}" stroke="{BLUE}" stroke-width="2"/>')
    for ring in (0.33, 0.66):
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r * ring:.0f}" fill="none" stroke="{shade(BLUE, -0.3)}" stroke-width="1" stroke-dasharray="4 4"/>')
    for deg, lab in ((0, "N 0°"), (90, "E 90°"), (180, "S 180°"), (270, "W 270°")):
        a = math.radians(deg)
        parts.append(text(cx + (r + 26) * math.sin(a), cy - (r + 26) * math.cos(a) + 4, lab, 12, MUTED, weight="bold"))
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{AMBER}"/>')
    parts.append(text(cx + 10, cy - 10, "Halifax", 12, AMBER_LIGHT, "start", weight="bold"))
    for deg, col, lab in ((259, GREEN, "short path 259°"), (79, RED, "long path 79°")):
        a = math.radians(deg)
        x2, y2 = cx + r * 0.95 * math.sin(a), cy - r * 0.95 * math.cos(a)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="4"/>')
        parts.append(text(x2 + (10 if deg < 180 else -6), y2 + (-12 if deg < 180 else 28), lab, 12, col, "start" if deg < 180 else "middle", weight="bold"))
    parts.append(text(640, 160, "to Auckland, New Zealand:", 13, TEXT, "start", weight="bold"))
    for j, ln in enumerate(["short path: 259°, west-southwest", "long path: 79°, the other way", "round the Earth: 180° apart", "", "the map's straight lines from the", "centre are great circles: every", "bearing from home reads directly"]):
        parts.append(text(640, 190 + j * 22, ln, 12, TEXT if j < 3 else MUTED, "start"))
    return svg(w, h, "\n".join(parts), "An azimuthal map centred on Halifax, with north at the top. The short-path bearing to Auckland, New Zealand, is 259 degrees, west-southwest; the long path, the other way round the Earth, is 79 degrees, 180 degrees from the short path. Straight lines from the centre of an azimuthal map are great circles, so every bearing from home reads directly.")


# 2. Grid locators ---------------------------------------------------------------------------------------------------
def grid():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A grid locator, narrowing down: Halifax is FN84fp", 16, AMBER_LIGHT, weight="bold"))
    steps = [("FN", "field", "20° × 10°", PURPLE, 200), ("FN84", "square", "2° × 1°", BLUE, 130), ("FN84fp", "subsquare", "5′ × 2.5′", GREEN, 70)]
    for k, (code, name, size, col, sz) in enumerate(steps):
        x = 130 + k * 260
        parts.append(f'<rect x="{x - sz / 2}" y="{230 - sz / 2}" width="{sz}" height="{sz * 0.6:.0f}" fill="{shade(col, -0.45)}" stroke="{col}" stroke-width="3"/>')
        parts.append(text(x, 230 - sz / 2 - 16, code, 20, "#ffffff", weight="bold"))
        parts.append(text(x, 330, name, 13, col, weight="bold"))
        parts.append(text(x, 350, size, 12, TEXT))
        if k < 2:
            parts.append(f'<path d="M {x + 110} 240 L {x + 150} 240" stroke="{MUTED}" stroke-width="3"/>')
            parts.append(f'<path d="M {x + 158} 240 l -12 -7 l 0 14 z" fill="{MUTED}"/>')
    parts.append(text(w / 2, 380, "4 characters for a square, 6 for a subsquare: the code VHF contesters exchange.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A Maidenhead grid locator narrowing down Halifax. The field FN covers 20 by 10 degrees; the square FN84 covers 2 by 1 degree; the subsquare FN84fp covers 5 by 2.5 minutes. Four characters give a square and six a subsquare: the code VHF contesters exchange.")


# 3. UTC -------------------------------------------------------------------------------------------------------------------
def utc():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "One clock for the whole world: UTC", 16, AMBER_LIGHT, weight="bold"))

    def clock(cx, cy, hh, mm, col, lab, sub):
        out = [f'<circle cx="{cx}" cy="{cy}" r="80" fill="{shade(col, -0.6)}" stroke="{col}" stroke-width="4"/>']
        for i in range(12):
            a = math.radians(i * 30)
            out.append(f'<line x1="{cx + 70 * math.sin(a):.1f}" y1="{cy - 70 * math.cos(a):.1f}" x2="{cx + 78 * math.sin(a):.1f}" y2="{cy - 78 * math.cos(a):.1f}" stroke="{TEXT}" stroke-width="2"/>')
        ah = math.radians((hh % 12) * 30 + mm * 0.5)
        am = math.radians(mm * 6)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 42 * math.sin(ah):.1f}" y2="{cy - 42 * math.cos(ah):.1f}" stroke="#ffffff" stroke-width="6"/>')
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 62 * math.sin(am):.1f}" y2="{cy - 62 * math.cos(am):.1f}" stroke="#ffffff" stroke-width="3"/>')
        out.append(text(cx, cy + 112, lab, 15, col, weight="bold"))
        out.append(text(cx, cy + 132, sub, 11, MUTED, italic=True))
        return out
    parts += clock(220, 170, 19, 0, BLUE, "19:00 UTC", "the net's scheduled time")
    parts.append(text(450, 176, "− 6 hours →", 16, AMBER_LIGHT, weight="bold"))
    parts += clock(680, 170, 13, 0, AMBER, "13:00 local (1 PM)", "in a zone at UTC − 6")
    return svg(w, h, "\n".join(parts), "Two clocks. A net scheduled for 19:00 UTC is at 13:00, 1 PM, local time in a time zone six hours behind UTC.")


# 4. A QSL card ------------------------------------------------------------------------------------------------------
def qsl():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A QSL card: written proof of a contact (format-example call signs)", 16, AMBER_LIGHT, weight="bold"))
    parts.append(f'<rect x="200" y="85" width="500" height="270" rx="10" fill="#f5ecd5" stroke="#5a4a2a" stroke-width="3"/>')
    parts.append(f'<text x="230" y="140" font-family="IBM Plex Sans, sans-serif" font-size="40" font-weight="bold" fill="#1a3a6a">VA1XYZ</text>')
    parts.append(f'<text x="232" y="166" font-family="IBM Plex Sans, sans-serif" font-size="13" fill="#5a4a2a">Halifax, Nova Scotia, Canada · grid FN84</text>')
    rows = [("To radio", "VE9ABC"), ("Date", "2027-01-15"), ("UTC", "19:42"), ("Band", "20 m"), ("Mode", "SSB"), ("RST", "59")]
    for i, (k, v) in enumerate(rows):
        x = 230 + (i % 3) * 150
        y = 220 + (i // 3) * 60
        parts.append(f'<text x="{x}" y="{y}" font-family="IBM Plex Sans, sans-serif" font-size="11" fill="#7a6a4a">{k}</text>')
        parts.append(f'<text x="{x}" y="{y + 22}" font-family="IBM Plex Sans, sans-serif" font-size="17" font-weight="bold" fill="#2a2a2a">{v}</text>')
    parts.append(text(450, 385, "Today the same proof is often an entry confirmed in a web-based logging system.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A QSL card with format-example call signs: VA1XYZ in Halifax, Nova Scotia, grid FN84, confirming a contact with VE9ABC on 2027-01-15 at 19:42 UTC on 20 metres SSB, with a report of 59. Today the same proof is often an entry confirmed in a web-based logging system.")


FIGURES = {"paths.svg": paths, "grid.svg": grid, "utc.svg": utc, "qsl.svg": qsl}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
