#!/usr/bin/env python3
"""Figures for docs/repeaters_and_simplex.md.

Source (fetched 2026-10-12): Radio Amateurs of Canada, Canadian Amateur Two
Metre (2m) Band Plan, approved by the RAC Board October 2020 (rac.ca/?p=4072).
Segments drawn: 144.390 APRS; 145.100-145.500 repeater outputs; 145.800-146.000
satellite; 146.010-146.370 repeater inputs; 146.400-146.595 FM simplex with
146.520 the national calling frequency; 146.610-147.390 repeater outputs;
147.600-147.990 repeater inputs. Inputs 146.010-146.370 sit 600 kHz below
outputs 146.610-146.970; outputs 147.000-147.390 sit 600 kHz below inputs
147.600-147.990. The band plan is a voluntary convention, not law; the band
edges (144-148 MHz) are RBR-4 Schedule I.
The repeater example frequencies are illustrative.

Usage:
    python3 illustrations/repeaters_and_simplex.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "repeaters_and_simplex"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


# 1. How a repeater works ---------------------------------------------------------------------------------------------
def repeater():
    w, h = 900, 440
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A repeater listens on one frequency and transmits on another", 16, AMBER_LIGHT, weight="bold"))
    parts.append(f'<path d="M 40 380 L 300 380 L 450 150 L 600 380 L 860 380 Z" fill="{shade(GREEN, -0.6)}" stroke="{GREEN}" stroke-width="2"/>')
    parts.append(f'<line x1="450" y1="150" x2="450" y2="80" stroke="{TEXT}" stroke-width="5"/>')
    parts += box3d(425, 170, 50, 20, 26, PURPLE, shadow=False)
    parts.append(text(450, 70, "repeater on a hill", 12, TEXT, weight="bold"))
    for x, lab in ((110, "handheld A"), (790, "handheld B")):
        parts.append(f'<line x1="{x}" y1="380" x2="{x}" y2="345" stroke="{TEXT}" stroke-width="4"/>')
        parts.append(text(x, 402, lab, 11, TEXT, weight="bold"))
    parts.append(f'<line x1="115" y1="345" x2="440" y2="95" stroke="{AMBER}" stroke-width="3"/>')
    parts.append(text(240, 205, "transmits on the input:", 11, AMBER, "end", weight="bold"))
    parts.append(text(240, 221, "146.040 MHz", 11, AMBER, "end", weight="bold"))
    parts.append(f'<line x1="460" y1="95" x2="785" y2="345" stroke="{BLUE}" stroke-width="3"/>')
    parts.append(text(660, 205, "repeats on the output:", 11, BLUE, "start", weight="bold"))
    parts.append(text(660, 221, "146.640 MHz", 11, BLUE, "start", weight="bold"))
    parts.append(f'<line x1="200" y1="365" x2="700" y2="365" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>')
    parts.append(text(450, 358, "hill blocks the direct path", 11, RED, italic=True))
    parts.append(text(w / 2, 426, "Example frequencies: an input 600 kHz below the output, the usual 2 m pairing.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Two handhelds on opposite sides of a hill that blocks the direct path between them. A repeater on the hilltop receives handheld A on its input frequency, 146.040 megahertz in this example, and retransmits on its output, 146.640 megahertz, which handheld B hears. The input is 600 kilohertz below the output, the usual 2 metre pairing.")


# 2. The 2 m band plan -----------------------------------------------------------------------------------------------
def band_plan():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The Canadian 2 m band plan (RAC, 2020): where repeaters and simplex live", 16, AMBER_LIGHT, weight="bold"))
    L, R, y = 60, 840, 230

    def X(mhz):
        return L + (mhz - 144.0) / 4.0 * (R - L)

    parts.append(f'<rect x="{L}" y="{y - 30}" width="{R - L}" height="60" rx="6" fill="#2a2f3a"/>')
    segs = [(145.1, 145.5, BLUE, "outputs"), (145.8, 146.0, MUTED, "sat"), (146.01, 146.37, AMBER, "inputs"),
            (146.4, 146.595, GREEN, "simplex"), (146.61, 147.39, BLUE, "outputs"), (147.6, 147.99, AMBER, "inputs")]
    for a, b, col, lab in segs:
        parts.append(f'<rect x="{X(a):.1f}" y="{y - 30}" width="{X(b) - X(a):.1f}" height="60" fill="{col}" opacity="0.85"/>')
        parts.append(text((X(a) + X(b)) / 2, y + 5, lab, 11 if b - a > 0.15 else 9, "#ffffff", weight="bold"))
    for mhz in (144, 145, 146, 147, 148):
        parts.append(text(X(mhz), y + 52, f"{mhz} MHz", 11, MUTED))
    parts.append(f'<line x1="{X(146.52):.1f}" y1="{y - 30}" x2="{X(146.52):.1f}" y2="{y - 70}" stroke="{GREEN}" stroke-width="2"/>')
    parts.append(text(X(146.52), y - 78, "146.520 calling", 12, GREEN, weight="bold"))
    parts.append(f'<line x1="{X(144.39):.1f}" y1="{y - 30}" x2="{X(144.39):.1f}" y2="{y - 70}" stroke="{TEAL}" stroke-width="2"/>')
    parts.append(text(X(144.39), y - 78, "144.390 APRS", 12, TEAL, weight="bold"))
    # pairing arcs

    def arc(a, b, lab, up):
        xa, xb = X(a), X(b)
        yy = y + (70 if up else 70)
        return [f'<path d="M {xa:.1f} {y + 32} Q {(xa + xb) / 2:.1f} {yy + 60} {xb:.1f} {y + 32}" fill="none" stroke="{TEXT}" stroke-width="1.8" stroke-dasharray="5 4"/>',
                text((xa + xb) / 2, yy + 42, lab, 11, TEXT, weight="bold")]
    parts += arc(146.19, 146.79, "600 kHz", True)
    parts += arc(147.195, 147.795, "600 kHz", True)
    parts.append(text(w / 2, 440, "Band edges 144–148 MHz are law (RBR-4); the segments are a voluntary band plan. Unlabelled areas: weak-signal and digital modes.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "The 2 metre band from 144 to 148 megahertz, laid out according to the Radio Amateurs of Canada band plan approved in 2020. APRS is at 144.390 megahertz. Repeater outputs are at 145.100 to 145.500 and 146.610 to 147.390 megahertz; repeater inputs at 146.010 to 146.370 and 147.600 to 147.990 megahertz; satellites at 145.800 to 146.000; FM simplex at 146.400 to 146.595, with 146.520 the national calling frequency. Inputs and outputs are paired 600 kilohertz apart. The band edges are law under RBR-4; the segments are a voluntary band plan.")


# 3. CTCSS ------------------------------------------------------------------------------------------------------------
def ctcss():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "CTCSS: a tone below the voice that opens the receiver", 16, AMBER_LIGHT, weight="bold"))
    L, R, B = 80, 520, 250
    pts = []
    for i in range(441):
        t = i / 440
        v = 26 * math.sin(2 * math.pi * 3 * t) + 34 * math.sin(2 * math.pi * 31 * t) * (0.6 + 0.4 * math.sin(2 * math.pi * 5 * t))
        pts.append(f"{L + (R - L) * t:.1f},{B - 70 - v * 0.7:.1f}")
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{AMBER}" stroke-width="2"/>')
    tone = " ".join(f"{L + (R - L) * i / 440:.1f},{B - 70 - 26 * 0.7 * math.sin(2 * math.pi * 3 * i / 440):.1f}" for i in range(441))
    parts.append(f'<polyline points="{tone}" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="6 4"/>')
    parts.append(text(300, 105, "voice (300–3,000 Hz)", 12, AMBER, weight="bold"))
    parts.append(text(300, 265, "plus a steady low tone, below the voice band", 12, TEAL, weight="bold"))
    parts += box3d(620, 220, 160, 40, 70, PURPLE)
    parts.append(text(700, 175, "repeater receiver", 12, "#ffffff", weight="bold"))
    parts += pill(700, 270, "right tone: audio passes", GREEN, size=12, h=26, wpx=220)
    parts += pill(700, 306, "no tone: stays silent", RED, size=12, h=26, wpx=220)
    parts.append(text(w / 2, 352, "Continuous Tone-Coded Squelch System. The tone keeps out interference and distant repeaters on the same channel.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A voice signal between 300 and 3,000 hertz is transmitted with a steady low tone added below the voice band. A repeater receiver set for continuous tone-coded squelch passes the audio only when the right tone is present, and stays silent without it, which keeps out interference and distant repeaters on the same channel.")


# 4. Can we go simplex? -----------------------------------------------------------------------------------------------
def simplex():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Checking whether you can go simplex: listen on the repeater's input", 16, AMBER_LIGHT, weight="bold"))
    parts.append(f'<line x1="450" y1="210" x2="450" y2="110" stroke="{TEXT}" stroke-width="5"/>')
    parts += box3d(425, 228, 50, 20, 26, PURPLE, shadow=False)
    parts.append(text(450, 100, "repeater", 12, TEXT, weight="bold"))
    for x, lab in ((150, "your friend, on the repeater"), (750, "you")):
        parts.append(f'<line x1="{x}" y1="300" x2="{x}" y2="260" stroke="{TEXT}" stroke-width="4"/>')
        parts.append(text(x, 322, lab, 11, TEXT, weight="bold"))
    parts.append(f'<line x1="155" y1="262" x2="440" y2="130" stroke="{AMBER}" stroke-width="3"/>')
    parts.append(text(260, 175, "input", 11, AMBER, "end", weight="bold"))
    parts.append(f'<line x1="160" y1="270" x2="740" y2="270" stroke="{GREEN}" stroke-width="3" stroke-dasharray="8 5"/>')
    parts.append(text(450, 290, "you hear their input signal directly?", 12, GREEN, weight="bold"))
    parts += pill(450, 345, "yes: move to a simplex channel and free the repeater", GREEN, size=12, h=28, wpx=430)
    return svg(w, h, "\n".join(parts), "Your friend is talking through a repeater. If you tune to the repeater's input frequency and can hear your friend's signal directly, without the repeater, you're close enough to move to a simplex channel and free the repeater for others.")


FIGURES = {"repeater.svg": repeater, "band_plan.svg": band_plan, "ctcss.svg": ctcss, "simplex.svg": simplex}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
