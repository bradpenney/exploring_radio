#!/usr/bin/env python3
"""Figures for docs/swr_and_matching.md.

Computed (standard transmission-line relations):
- Reflection coefficient G = (SWR - 1) / (SWR + 1); reflected power = G^2.
  SWR 1.5: 4%; 2: 11%; 3: 25%; 5: 44%.
- Voltage along a lossless line: |1 + G e^(-j 2 beta x)|, maximum 1 + G and
  minimum 1 - G; SWR = Vmax / Vmin.
- Line loss masking: an antenna at SWR 3 (G = 0.5) seen through 3 dB of line
  loss; the reflection travels the line twice, so G at the station is
  0.5 x 10^(-6/20) = 0.25, an SWR of about 1.67.

Usage:
    python3 illustrations/swr_and_matching.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "swr_and_matching"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


def gamma(swr):
    return (swr - 1) / (swr + 1)


# 1. Standing waves -------------------------------------------------------------------------------------------------
def standing_waves():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "RF voltage along a feedline: matched versus mismatched", 16, AMBER_LIGHT, weight="bold"))
    L, R = 150, 820
    for k, (swr, col, title) in enumerate(((1.0, GREEN, "matched: SWR 1:1, the voltage is the same everywhere"),
                                           (3.0, RED, "mismatched: SWR 3:1, peaks and dips stand still on the line"))):
        base = 210 + k * 180
        top = base - 130
        g = gamma(swr)
        parts.append(text(L, top - 10, title, 13, col, "start", weight="bold"))
        parts.append(f'<line x1="{L}" y1="{base}" x2="{R}" y2="{base}" stroke="{MUTED}" stroke-width="1.5"/>')
        pts = []
        for i in range(301):
            x = i / 300
            beta2 = 2 * 2 * math.pi * 1.5 * x
            v = math.hypot(1 + g * math.cos(beta2), g * math.sin(beta2))
            pts.append(f"{L + (R - L) * x:.1f},{base - v * 60:.1f}")
        parts.append(f'<polyline points="{L},{base} {" ".join(pts)} {R},{base}" fill="{shade(col, -0.6)}" stroke="{col}" stroke-width="3"/>')
        parts.append(text(L - 15, base - 4, "radio", 11, MUTED, "end", italic=True))
        parts.append(text(R + 15, base - 4, "antenna", 11, MUTED, "start", italic=True))
        if swr > 1:
            parts.append(f'<line x1="{L}" y1="{base - (1 + g) * 60:.1f}" x2="{R}" y2="{base - (1 + g) * 60:.1f}" stroke="{TEXT}" stroke-width="1" stroke-dasharray="4 4"/>')
            parts.append(f'<line x1="{L}" y1="{base - (1 - g) * 60:.1f}" x2="{R}" y2="{base - (1 - g) * 60:.1f}" stroke="{TEXT}" stroke-width="1" stroke-dasharray="4 4"/>')
            parts.append(text(R - 4, base - (1 + g) * 60 - 6, "Vmax", 11, TEXT, "end"))
            parts.append(text(R - 4, base - (1 - g) * 60 + 14, "Vmin", 11, TEXT, "end"))
    parts.append(text(w / 2, 445, "SWR = Vmax ÷ Vmin. Forward and reflected waves add in some places and cancel in others.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two graphs of RF voltage along a feedline from the radio to the antenna. Matched, SWR 1 to 1: the voltage is the same everywhere along the line. Mismatched, SWR 3 to 1: the voltage rises and falls in peaks and dips that stand still along the line, between a maximum and a minimum. SWR is the maximum voltage divided by the minimum; forward and reflected waves add in some places and cancel in others.")


# 2. SWR vs reflected power ----------------------------------------------------------------------------------------
def reflected():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "How much power comes back at each SWR", 16, AMBER_LIGHT, weight="bold"))
    base, scale = 320, 4.6
    for k, swr in enumerate((1.0, 1.5, 2.0, 3.0, 5.0)):
        pct = 100 * gamma(swr) ** 2
        x = 110 + k * 150
        col = GREEN if swr <= 1.5 else (AMBER if swr <= 2 else RED)
        parts += box3d(x, base, 80, 30, max(pct * scale, 4), col)
        parts.append(text(x + 50, base - max(pct * scale, 4) - 22, f"{pct:.0f}%", 16, TEXT, weight="bold"))
        parts.append(text(x + 40, base + 24, f"SWR {swr:g}:1", 13, col, weight="bold"))
    parts.append(text(w / 2, 385, "Reflected power = ((SWR − 1) ÷ (SWR + 1))². Below 1.5:1, a fairly good match: 4% or less comes back.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Bars of reflected power at each SWR: SWR 1 to 1, 0 percent; 1.5 to 1, 4 percent; 2 to 1, 11 percent; 3 to 1, 25 percent; 5 to 1, 44 percent. Reflected power equals the square of SWR minus 1 over SWR plus 1. Below 1.5 to 1 is a fairly good match, with 4 percent or less coming back.")


# 3. Line loss flatters the SWR -------------------------------------------------------------------------------------
def masking():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Line loss hides a bad antenna from the meter in the shack", 16, AMBER_LIGHT, weight="bold"))
    parts += box3d(80, 230, 140, 40, 70, "#4a5568")
    parts.append(text(150, 196, "SWR meter", 13, "#ffffff", weight="bold"))
    parts += pill(150, 280, "reads 1.67:1", GREEN, size=14, h=32, wpx=160)
    parts.append(f'<rect x="275" y="186" width="385" height="16" rx="8" fill="#1a1a1a"/>')
    parts.append(text(467, 176, "feedline with 3 dB of loss", 12, TEXT, weight="bold"))
    parts.append(f'<line x1="285" y1="224" x2="640" y2="224" stroke="{AMBER}" stroke-width="3" marker-end="url(#a1)"/>')
    parts.append(f'<line x1="640" y1="244" x2="285" y2="244" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>')
    parts.append('<defs><marker id="a1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#f59e0b"/></marker></defs>')
    parts.append(text(467, 266, "the reflection is attenuated twice: down and back", 11, RED, italic=True))
    parts.append(f'<line x1="700" y1="120" x2="700" y2="230" stroke="{TEXT}" stroke-width="4"/>')
    parts.append(f'<line x1="660" y1="130" x2="740" y2="130" stroke="{TEXT}" stroke-width="4"/>')
    parts += pill(700, 280, "antenna: really 3:1", RED, size=14, h=32, wpx=190)
    parts.append(text(w / 2, 340, "The meter sees less reflected power and reports a lower SWR, but the antenna is no better matched.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "An SWR meter in the shack, a feedline with 3 dB of loss, and an antenna whose real SWR is 3 to 1. Power travels up the line and the reflection comes back down; the reflection is attenuated twice, going and returning, so the meter reads only 1.67 to 1. The meter sees less reflected power and reports a lower SWR, but the antenna is no better matched.")


# 4. Where the tuner goes --------------------------------------------------------------------------------------------
def tuner_location():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A tuner fixes the match on its radio side only", 16, AMBER_LIGHT, weight="bold"))
    for k, (title, tx) in enumerate((("Tuner at the radio", 230), ("Tuner at the antenna's feed point", 640))):
        y = 150 + k * 140
        parts.append(text(60, y - 50, title, 14, AMBER_LIGHT, "start", weight="bold"))
        parts += box3d(60, y + 18, 90, 30, 40, "#4a5568", shadow=False)
        parts.append(text(105, y - 4, "radio", 12, "#ffffff", weight="bold"))
        parts += box3d(tx, y + 18, 70, 30, 40, PURPLE, shadow=False)
        parts.append(text(tx + 35, y - 4, "tuner", 12, "#ffffff", weight="bold"))
        parts.append(f'<line x1="170" y1="{y}" x2="{tx - 6}" y2="{y}" stroke="{GREEN}" stroke-width="7"/>')
        parts.append(f'<line x1="{tx + 90}" y1="{y}" x2="740" y2="{y}" stroke="{RED}" stroke-width="7"/>')
        parts.append(f'<line x1="790" y1="{y - 70}" x2="790" y2="{y + 6}" stroke="{TEXT}" stroke-width="4"/>')
        parts.append(f'<line x1="745" y1="{y}" x2="790" y2="{y}" stroke="{TEXT}" stroke-width="3"/>')
        mid_g = (170 + tx) / 2
        mid_r = (tx + 90 + 740) / 2
        if tx - 170 > 80:
            parts.append(text(mid_g, y + 26, "matched, low loss", 11, GREEN, italic=True))
        if 740 - tx > 200:
            parts.append(text(mid_r, y + 26, "still mismatched: high SWR and extra loss", 11, RED, italic=True))
    parts.append(text(w / 2, 375, "The radio is happy either way; the feedline only benefits when the match is made at the antenna.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two stations feeding the same mismatched antenna. With the tuner at the radio, only the short link from radio to tuner is matched; the whole feedline from tuner to antenna still runs at high SWR, with extra loss. With the tuner at the antenna's feed point, the whole feedline is matched and low-loss. The radio is happy either way; the feedline only benefits when the match is made at the antenna.")


FIGURES = {"standing_waves.svg": standing_waves, "reflected.svg": reflected, "masking.svg": masking,
           "tuner_location.svg": tuner_location}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
