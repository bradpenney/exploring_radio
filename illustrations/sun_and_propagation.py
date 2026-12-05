#!/usr/bin/env python3
"""Figures for docs/sun_and_propagation.md.

Sources (fetched 2026-10-11):
- NOAA SWPC, F10.7 cm radio emissions: measured at 10.7 cm (2800 MHz) in
  Canada since 1947 (Ottawa, now the Penticton Radio Observatory), in solar
  flux units; values from below 50 to above 300 over a solar cycle.
- NOAA SWPC, ionosphere: EUV/X-ray flux varies by nearly ten times over the
  11-year solar cycle.
- NOAA SWPC, solar flares (radio blackouts): flare X-rays and EUV ionize the
  D layer on the sunlit side, degrading or absorbing 3-30 MHz signals.
The solar-cycle curve is an illustrative shape, not measured data.

Usage:
    python3 illustrations/sun_and_propagation.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "sun_and_propagation"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


# 1. The solar cycle -----------------------------------------------------------------------------------------------
def cycle():
    w, h = 900, 430
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The solar cycle: about 11 years from one minimum to the next", 16, AMBER_LIGHT, weight="bold"))
    L, R, B, T = 110, 840, 330, 100
    yrs = 22.0

    def X(y):
        return L + y / yrs * (R - L)

    def flux(y):
        ph = (y % 11) / 11
        return 60 + 240 * (math.sin(math.pi * ph) ** 2) * (1 - 0.25 * ph)

    def Y(f):
        return B - (f - 40) / 290 * (B - T)

    for f in (50, 150, 300):
        parts.append(f'<line x1="{L}" y1="{Y(f):.1f}" x2="{R}" y2="{Y(f):.1f}" stroke="#3a4250" stroke-width="1"/>')
        parts.append(text(L - 8, Y(f) + 4, f"{f}", 11, MUTED, "end"))
    parts.append(text(60, (B + T) / 2, "solar flux", 11, MUTED, italic=True))
    pts = " ".join(f"{X(y):.1f},{Y(flux(y)):.1f}" for y in [i * 0.05 for i in range(int(yrs / 0.05) + 1)])
    parts.append(f'<polyline points="{L},{B} {pts} {R},{B}" fill="{shade(AMBER, -0.6)}" stroke="{AMBER}" stroke-width="3"/>')
    for yy, lab in ((0, "minimum"), (4.5, "maximum"), (11, "minimum"), (15.5, "maximum"), (22, "minimum")):
        parts.append(text(X(yy), B + 22, lab, 11, MUTED))
    parts.append(f'<line x1="{X(0)}" y1="{B + 40}" x2="{X(11)}" y2="{B + 40}" stroke="{BLUE}" stroke-width="2"/>')
    parts.append(text(X(5.5), B + 58, "about 11 years", 12, BLUE, weight="bold"))
    parts.append(text(X(4.5), Y(flux(4.5)) - 14, "more sunspots: more ionization; 10 m and above open", 11, AMBER_LIGHT, weight="bold"))
    parts.append(text(w / 2, 412, "Illustrative shape. NOAA reports the 10.7 cm solar flux ranging from below 50 to above 300 units over a cycle.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "An illustrative curve of solar flux over 22 years: two solar cycles, each about 11 years from minimum to minimum, rising to a maximum where more sunspots mean more ionization and the 10 metre band and above open for long-distance contacts. NOAA reports the 10.7 centimetre solar flux ranging from below 50 to above 300 units over a cycle.")


# 2. A solar flare and the D region ----------------------------------------------------------------------------------
def flare():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Sudden ionospheric disturbance: a flare blacks out HF on the sunlit side", 16, AMBER_LIGHT, weight="bold"))
    parts.append(f'<defs><radialGradient id="sun" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff3c4"/><stop offset="0.6" stop-color="{AMBER}"/><stop offset="1" stop-color="{shade(AMBER, -0.4)}" stop-opacity="0"/></radialGradient></defs>')
    parts.append('<circle cx="120" cy="220" r="80" fill="url(#sun)"/>')
    parts.append(text(120, 330, "solar flare", 12, AMBER_LIGHT, weight="bold"))
    for dy in (-40, 0, 40):
        parts.append(f'<line x1="210" y1="{220 + dy}" x2="500" y2="{220 + dy * 0.6}" stroke="{AMBER}" stroke-width="2" stroke-dasharray="8 6"/>')
    parts.append(text(355, 180, "X-rays, at the speed of light", 11, AMBER, weight="bold"))
    ex, ey, er = 650, 220, 110
    parts.append(f'<circle cx="{ex}" cy="{ey}" r="{er}" fill="{shade(BLUE, -0.5)}"/>')
    parts.append(f'<path d="M {ex} {ey - er} A {er} {er} 0 0 1 {ex} {ey + er} Z" fill="#141a24"/>')
    parts.append(f'<path d="M {ex} {ey - er - 14} A {er + 14} {er + 14} 0 0 0 {ex} {ey + er + 14}" fill="none" stroke="{RED}" stroke-width="10" opacity="0.8"/>')
    parts.append(text(ex - 150, ey - 120, "D region charged up:", 11, RED, "middle", weight="bold"))
    parts.append(text(ex - 150, ey - 104, "HF absorbed", 11, RED, "middle", weight="bold"))
    parts.append(text(ex + 70, ey + 4, "night side:", 11, MUTED, "middle", italic=True))
    parts.append(text(ex + 70, ey + 20, "unaffected", 11, MUTED, "middle", italic=True))
    parts += pill(w / 2, 365, "flares last minutes to hours; try a higher frequency band", GREEN, size=12, h=28, wpx=420)
    return svg(w, h, "\n".join(parts), "A solar flare sends X-rays to Earth at the speed of light. On the sunlit side they charge up the D region, which absorbs HF signals; the night side is unaffected. Flares last minutes to hours; trying a higher frequency band can help.")


# 3. Unusual modes ----------------------------------------------------------------------------------------------------
def modes():
    w, h = 900, 520
    parts = [common_defs()]
    cards = [("Sporadic E", PURPLE, ["dense patches of ionization", "at E-region height", "most often on 6 m"]),
             ("Aurora", GREEN, ["at E-region height, toward", "the pole: point the beam north;", "CW survives the distortion"]),
             ("Meteor scatter", AMBER, ["brief ionized meteor trails", "30–100 MHz, best on 6 m", "short bursts of signal"]),
             ("HF scatter", BLUE, ["energy scattered into the", "skip zone: weak, distorted,", "often near the MUF"])]
    for k, (title, col, lines) in enumerate(cards):
        x0 = 15 + (k % 2) * 445
        y0 = 15 + (k // 2) * 250
        cx = x0 + 212
        parts.append(panel(x0, y0, 425, 240))
        parts.append(text(cx, y0 + 34, title, 15, AMBER_LIGHT, weight="bold"))
        gy = y0 + 170
        parts.append(f'<rect x="{x0 + 25}" y="{gy}" width="375" height="10" fill="{shade(GREEN, -0.55)}"/>')
        if k == 0:
            parts.append(f'<ellipse cx="{cx}" cy="{y0 + 75}" rx="60" ry="14" fill="{col}" opacity="0.85"/>')
            parts.append(f'<polyline points="{x0 + 60},{gy} {cx},{y0 + 82} {x0 + 365},{gy}" fill="none" stroke="{TEXT}" stroke-width="2.5"/>')
        elif k == 1:
            for i in range(5):
                parts.append(f'<path d="M {x0 + 250 + i * 25} {y0 + 60} q 10 30 0 60" fill="none" stroke="{col}" stroke-width="5" opacity="{0.4 + i * 0.12}"/>')
            parts.append(f'<polyline points="{x0 + 70},{gy} {x0 + 290},{y0 + 92} {x0 + 140},{gy}" fill="none" stroke="{TEXT}" stroke-width="2.5"/>')
            parts.append(text(x0 + 360, y0 + 150, "north →", 11, TEXT, weight="bold"))
        elif k == 2:
            parts.append(f'<line x1="{cx - 70}" y1="{y0 + 55}" x2="{cx + 50}" y2="{y0 + 100}" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
            parts.append(f'<polyline points="{x0 + 60},{gy} {cx - 10},{y0 + 78} {x0 + 365},{gy}" fill="none" stroke="{TEXT}" stroke-width="2.5"/>')
        else:
            parts.append(f'<rect x="{x0 + 25}" y="{y0 + 62}" width="375" height="18" fill="{shade(PURPLE, -0.45)}"/>')
            for xx in (x0 + 140, x0 + 180, x0 + 220):
                parts.append(f'<line x1="{xx}" y1="{y0 + 80}" x2="{xx - 20}" y2="{gy}" stroke="{col}" stroke-width="1.5" stroke-dasharray="4 3"/>')
            parts.append(f'<polyline points="{x0 + 50},{gy} {x0 + 210},{y0 + 80} {x0 + 375},{gy}" fill="none" stroke="{TEXT}" stroke-width="2.5"/>')
        for j, line in enumerate(lines):
            parts.append(text(cx, gy + 28 + j * 16, line, 11, TEXT if j == 0 else MUTED))
    return svg(w, h, "\n".join(parts), "Four unusual propagation modes. Sporadic E: dense patches of ionization at E-region height, most often used on 6 metres. Aurora: ionization at E-region height toward the pole, so point the beam north; CW survives the distortion. Meteor scatter: brief ionized meteor trails, effective from 30 to 100 megahertz and best on 6 metres, giving short bursts of signal. HF scatter: energy scattered into the skip zone, weak and distorted, often near the MUF.")


FIGURES = {"cycle.svg": cycle, "flare.svg": flare, "modes.svg": modes}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
