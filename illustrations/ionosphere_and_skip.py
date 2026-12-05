#!/usr/bin/env python3
"""Figures for docs/ionosphere_and_skip.md.

Sources (fetched 2026-10-11):
- Region heights and day/night behaviour: UCAR Center for Science Education,
  "The Ionosphere" (scied.ucar.edu/ionosphere): D about 60-90 km, disappears on
  most nights; E about 90-150 km, weakens at night; F from about 150 km up to
  as high as 500 km, splitting into F1 and F2 by day.
- Formation by solar EUV and X-rays, 80 to about 600 km: NOAA SWPC.
Computed: the longest single hop at grazing incidence, 2 R acos(R / (R + h)),
R = 6,371 km: about 2,350 km from 110 km (E) and 3,840 km from 300 km (F2),
consistent with the 2,000 and 4,000 km figures operators use.

Usage:
    python3 illustrations/ionosphere_and_skip.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "ionosphere_and_skip"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


# 1. Regions, day and night ----------------------------------------------------------------------------------------
def regions():
    w, h = 900, 500
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The ionosphere's regions, by day and by night (heights approximate)", 16, AMBER_LIGHT, weight="bold"))
    B, T = 440, 90

    def Y(km):
        return B - km / 520 * (B - T)

    for km in (0, 100, 200, 300, 400, 500):
        parts.append(f'<line x1="110" y1="{Y(km):.1f}" x2="800" y2="{Y(km):.1f}" stroke="#3a4250" stroke-width="1"/>')
        parts.append(text(100, Y(km) + 4, f"{km} km", 11, MUTED, "end"))

    def slab(x, lo, hi, col, lab, opacity=1.0, wpx=250):
        y1, y2 = Y(hi), Y(lo)
        out = [f'<rect x="{x}" y="{y1:.1f}" width="{wpx}" height="{y2 - y1:.1f}" rx="6" fill="{col}" opacity="{opacity}"/>']
        out.append(text(x + wpx / 2, (y1 + y2) / 2 + 5, lab, 13, "#ffffff", weight="bold"))
        return out

    parts.append(text(275, 80, "Day", 15, AMBER_LIGHT, weight="bold"))
    parts += slab(150, 60, 90, RED, "D: absorbs low HF")
    parts += slab(150, 90, 150, AMBER, "E")
    parts += slab(150, 150, 220, TEAL, "F1")
    parts += slab(150, 220, 450, PURPLE, "F2: longest skip")
    parts.append(text(655, 80, "Night", 15, AMBER_LIGHT, weight="bold"))
    parts.append(text(655, Y(75) + 5, "D gone", 12, MUTED, italic=True))
    parts += slab(530, 90, 150, AMBER, "E (weak)", 0.45)
    parts += slab(530, 160, 450, PURPLE, "F (F1 and F2 merge)")
    parts.append(text(w / 2, 480, "Solar extreme UV and X-rays create the ions by day; at night they recombine, from the bottom up.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "The ionosphere's regions by day and night, heights approximate. By day: the D region at about 60 to 90 kilometres, which absorbs low HF; the E region at about 90 to 150 kilometres; and the F region split into F1, about 150 to 220 kilometres, and F2, about 220 to 450 kilometres, which gives the longest skip. By night: the D region is gone, the E region is weak, and F1 and F2 merge into a single F region. Solar extreme ultraviolet and X-rays create the ions by day; at night they recombine.")


# 2. Skip --------------------------------------------------------------------------------------------------------------
def skip():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Ground wave, skip zone, and sky wave", 16, AMBER_LIGHT, weight="bold"))
    cx, cy, r = 450, 1420, 1040

    def P(a, rr):
        return cx + rr * math.cos(math.radians(a)), cy - rr * math.sin(math.radians(a))
    pts_o = [f"{P(a, r + 190)[0]:.1f},{P(a, r + 190)[1]:.1f}" for a in range(68, 113)]
    pts_i = [f"{P(a, r + 160)[0]:.1f},{P(a, r + 160)[1]:.1f}" for a in range(112, 67, -1)]
    parts.append(f'<polygon points="{" ".join(pts_o + pts_i)}" fill="{shade(PURPLE, -0.45)}" opacity="0.85"/>')
    parts.append(text(cx, P(90, r + 196)[1], "F region", 12, PURPLE, weight="bold"))
    ep = [f"{P(a, r)[0]:.1f},{P(a, r)[1]:.1f}" for a in range(66, 115)]
    parts.append(f'<polygon points="{cx},{cy} {" ".join(ep)}" fill="{shade(GREEN, -0.6)}" stroke="{GREEN}" stroke-width="2"/>')
    tx_a = 108
    tx = P(tx_a, r + 14)
    parts.append(text(tx[0], tx[1] - 10, "transmitter", 11, TEXT, weight="bold"))
    gw = [f"{P(a, r + 5)[0]:.1f},{P(a, r + 5)[1]:.1f}" for a in [tx_a - i * 0.25 for i in range(0, 25)]]
    parts.append(f'<polyline points="{" ".join(gw)}" fill="none" stroke="{AMBER}" stroke-width="5"/>')
    g = P(tx_a - 3, r - 22)
    parts.append(text(g[0], g[1], "ground wave", 11, AMBER_LIGHT, weight="bold"))
    for land, col in ((92, RED), (84, shade(RED, -0.25))):
        top = P((tx_a + land) / 2, r + 160)
        ld = P(land, r)
        parts.append(f'<polyline points="{tx[0]:.1f},{tx[1]:.1f} {top[0]:.1f},{top[1]:.1f} {ld[0]:.1f},{ld[1]:.1f}" fill="none" stroke="{col}" stroke-width="3"/>')
    # skip zone marker
    z0, z1 = P(tx_a - 6, r + 2), P(92, r + 2)
    zz = [f"{P(a, r + 2)[0]:.1f},{P(a, r + 2)[1]:.1f}" for a in [tx_a - 6 - i * 0.5 for i in range(0, 21)]]
    parts.append(f'<polyline points="{" ".join(zz)}" fill="none" stroke="{TEXT}" stroke-width="3" stroke-dasharray="6 5"/>')
    zm = P(99, r + 30)
    parts.append(text(zm[0], zm[1], "skip zone: nothing heard", 12, TEXT, weight="bold"))
    d1 = P(92, r - 24)
    parts.append(text(d1[0], d1[1], "first sky wave lands", 11, RED, weight="bold"))
    parts.append(text(w / 2, 455, "Skip distance: from the transmitter to where the first sky wave returns. A higher angle lands closer.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A transmitter on the curved Earth with the F region above. A ground wave covers a short distance along the surface. Beyond it lies the skip zone, where nothing is heard: too far for the ground wave, too close for the sky wave. Sky waves going up at different angles are refracted back by the F region and land farther away; the first one lands at the end of the skip zone. Skip distance is from the transmitter to where the first sky wave returns; a higher angle lands closer.")


# 3. Angle and height ---------------------------------------------------------------------------------------------
def geometry():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    for k, (title, cases, note) in enumerate((("Lower angle, longer hop", [(120, 60, RED), (120, 35, AMBER)], "same layer height, different take-off angles"),
                                              ("Higher layer, longer hop", [(80, 40, AMBER), (140, 40, PURPLE)], "same angle, different layer heights"))):
        x0 = 15 + k * 445
        parts.append(text(x0 + 212, 50, title, 15, AMBER_LIGHT, weight="bold"))
        base = 320
        parts.append(f'<rect x="{x0 + 20}" y="{base}" width="385" height="12" fill="{shade(GREEN, -0.55)}"/>')
        tx = x0 + 50
        for hgt, ang, col in cases:
            ly = base - hgt
            if k == 1:
                parts.append(f'<line x1="{x0 + 20}" y1="{ly}" x2="{x0 + 405}" y2="{ly}" stroke="{col}" stroke-width="2" stroke-dasharray="5 4"/>')
            dx = hgt / math.tan(math.radians(ang))
            top = (tx + dx, ly)
            land = (tx + 2 * dx, base)
            parts.append(f'<polyline points="{tx},{base} {top[0]:.1f},{top[1]:.1f} {land[0]:.1f},{land[1]:.1f}" fill="none" stroke="{col}" stroke-width="3"/>')
            parts.append(text(land[0], base + 30, f"{ang}°" if k == 0 else ("lower layer" if hgt < 100 else "higher layer"), 11, col, "end" if land[0] > x0 + 360 else "middle", weight="bold"))
        if k == 0:
            parts.append(f'<line x1="{x0 + 20}" y1="{base - 120}" x2="{x0 + 405}" y2="{base - 120}" stroke="{PURPLE}" stroke-width="2" stroke-dasharray="5 4"/>')
        parts.append(text(x0 + 212, 380, note, 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two panels of flat-Earth hop geometry. Lower angle, longer hop: from the same layer height, a wave leaving at 25 degrees lands much farther away than one leaving at 65 degrees. Higher layer, longer hop: at the same take-off angle, a wave refracted from a higher layer lands farther away than one from a lower layer.")


# 4. Critical frequency and MUF -----------------------------------------------------------------------------------
def muf():
    w, h = 900, 430
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]
    base, layer = 330, 130
    # vertical incidence
    x0 = 15
    parts.append(text(x0 + 212, 50, "Straight up: the critical frequency", 15, AMBER_LIGHT, weight="bold"))
    parts.append(f'<rect x="{x0 + 20}" y="{layer - 18}" width="385" height="36" fill="{shade(PURPLE, -0.45)}"/>')
    parts.append(f'<rect x="{x0 + 20}" y="{base}" width="385" height="12" fill="{shade(GREEN, -0.55)}"/>')
    parts.append(f'<line x1="{x0 + 150}" y1="{base}" x2="{x0 + 150}" y2="{layer}" stroke="{GREEN}" stroke-width="3"/>')
    parts.append(f'<line x1="{x0 + 160}" y1="{layer}" x2="{x0 + 160}" y2="{base}" stroke="{GREEN}" stroke-width="3" stroke-dasharray="5 4"/>')
    parts.append(text(x0 + 140, 250, "below: returned", 11, GREEN, "end", weight="bold"))
    parts.append(f'<line x1="{x0 + 280}" y1="{base}" x2="{x0 + 280}" y2="70" stroke="{RED}" stroke-width="3"/>')
    parts.append(text(x0 + 290, 250, "above: passes through", 11, RED, "start", weight="bold"))
    parts.append(text(x0 + 212, 380, "the highest frequency a region returns vertically", 11, MUTED, italic=True))
    # oblique
    x0 = 460
    parts.append(text(x0 + 212, 50, "At a slant: the MUF is higher", 15, AMBER_LIGHT, weight="bold"))
    parts.append(f'<rect x="{x0 + 20}" y="{layer - 18}" width="385" height="36" fill="{shade(PURPLE, -0.45)}"/>')
    parts.append(f'<rect x="{x0 + 20}" y="{base}" width="385" height="12" fill="{shade(GREEN, -0.55)}"/>')
    parts.append(f'<polyline points="{x0 + 40},{base} {x0 + 212},{layer} {x0 + 384},{base}" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    parts.append(f'<line x1="{x0 + 40}" y1="{base - 6}" x2="{x0 + 290}" y2="{70}" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>')
    parts.append(text(x0 + 212, 300, "below the MUF: bent back to Earth", 11, GREEN, weight="bold"))
    parts.append(text(x0 + 300, 90, "above it: lost", 11, RED, "start", weight="bold"))
    parts.append(text(x0 + 212, 380, "an oblique path returns frequencies well above the critical frequency", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two panels. Straight up: frequencies below the critical frequency are returned to Earth, and those above it pass through; the critical frequency is the highest a region returns at vertical incidence. At a slant: frequencies below the maximum usable frequency are bent back to Earth and those above it are lost; an oblique path returns frequencies well above the critical frequency.")


FIGURES = {"regions.svg": regions, "skip.svg": skip, "geometry.svg": geometry, "muf.svg": muf}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
