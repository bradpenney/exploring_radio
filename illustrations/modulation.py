#!/usr/bin/env python3
"""Figures for docs/modulation.md.

Sources and worked values (fetched/computed 2026-10-11):
- RBR-4 Issue 3 Schedule I maximum bandwidths: 6 kHz on the HF bands below
  28 MHz (1 kHz on 30 m, 2.8 kHz on 60 m), 20 kHz on 28-29.7 MHz, 30 kHz on
  6 m and 2 m.
- FM bandwidth by Carson's rule: 2 x (deviation + highest audio frequency);
  5 kHz deviation with 3 kHz audio gives about 16 kHz.
- AM bandwidth: twice the highest audio frequency (3 kHz audio, 6 kHz).
- LSB at 7,100 kHz with a 1,000 Hz tone transmits on 7,099 kHz.

Usage:
    python3 illustrations/modulation.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "modulation"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


# 1. Four waveforms -----------------------------------------------------------------------------------------------
def waveforms():
    w, h = 900, 560
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Three ways to put information on a carrier", 16, AMBER_LIGHT, weight="bold"))
    L, R = 230, 860
    rows = [("Carrier alone", "a steady RF wave: no information", TEXT),
            ("CW (Morse)", "carrier switched on and off", GREEN),
            ("AM", "amplitude follows the audio", AMBER),
            ("FM", "frequency follows the audio", BLUE)]
    for k, (name, sub, col) in enumerate(rows):
        yc = 125 + k * 112
        parts.append(text(40, yc - 4, name, 15, col, "start", weight="bold"))
        parts.append(text(40, yc + 16, sub, 11, MUTED, "start", italic=True))
        pts = []
        n = 900
        phase = 0.0
        for i in range(n + 1):
            t = i / n
            base_cyc = 36
            amp = 38
            if k == 1:
                keyed = (0.05 < t < 0.30) or (0.38 < t < 0.48) or (0.56 < t < 0.81) or (0.89 < t < 0.97)
                amp = 38 if keyed else 0
            if k == 2:
                amp = 38 * (0.55 + 0.45 * math.sin(2 * math.pi * 2.5 * t))
            if k == 3:
                inst = base_cyc * (1 + 0.45 * math.sin(2 * math.pi * 2.5 * t))
                phase += 2 * math.pi * inst / n
                y = yc - 38 * math.sin(phase)
            else:
                y = yc - amp * math.sin(2 * math.pi * base_cyc * t)
            pts.append(f"{L + (R - L) * t:.1f},{y:.1f}")
        parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1.6"/>')
        if k == 2:
            env = " ".join(f"{L + (R - L) * i / 200:.1f},{yc - 38 * (0.55 + 0.45 * math.sin(2 * math.pi * 2.5 * i / 200)):.1f}" for i in range(201))
            parts.append(f'<polyline points="{env}" fill="none" stroke="{AMBER_LIGHT}" stroke-width="2.5" stroke-dasharray="6 4"/>')
            parts.append(text(R, yc - 48, "envelope = the audio", 11, AMBER_LIGHT, "end", italic=True))
        if k == 1:
            parts.append(text(L + (R - L) * 0.175, yc + 56, "dah", 11, GREEN))
            parts.append(text(L + (R - L) * 0.43, yc + 56, "dit", 11, GREEN))
    parts.append(text(w / 2, 540, "SSB, a refinement of AM, keeps only one sideband: see the next figure.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Four waveforms. A carrier alone is a steady RF wave carrying no information. CW, Morse code, switches the carrier on and off into dahs and dits. AM varies the carrier's amplitude so that its envelope follows the audio. FM varies the carrier's frequency, the waves bunching together and spreading apart as the audio rises and falls. SSB is a refinement of AM that keeps only one sideband.")


# 2. The modes in the frequency domain ----------------------------------------------------------------------------
def spectra():
    w, h = 900, 520
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The same voice, four ways: what each mode occupies on the dial", 16, AMBER_LIGHT, weight="bold"))
    L, R = 210, 850
    span = 20.0  # kHz across the plot
    cx = (L + R) / 2

    def X(khz):
        return cx + khz / span * (R - L)

    rows = [("CW", "about 0.1–0.5 kHz", GREEN, [(-0.15, 0.15, 60)]),
            ("SSB (upper)", "about 2.4–3 kHz", PURPLE, [(0.3, 3.0, 52)]),
            ("AM", "6 kHz: carrier + two sidebands", AMBER, [(-3.0, -0.3, 40), (-0.08, 0.08, 64), (0.3, 3.0, 40)]),
            ("FM, 5 kHz deviation", "about 16 kHz", BLUE, [(-8.0, 8.0, 30)])]
    for k, (name, bw, col, blocks) in enumerate(rows):
        base = 130 + k * 95
        parts.append(f'<line x1="{L}" y1="{base}" x2="{R}" y2="{base}" stroke="#3a4250" stroke-width="1.5"/>')
        parts.append(text(40, base - 18, name, 14, col, "start", weight="bold"))
        parts.append(text(40, base + 2, bw, 11, MUTED, "start", italic=True))
        for a, b, hh in blocks:
            x0, x1 = X(a), X(b)
            parts += box3d(x0, base, max(x1 - x0, 4), 14, hh * 0.9, col, shadow=False)
        parts.append(f'<line x1="{cx:.1f}" y1="{base - 75}" x2="{cx:.1f}" y2="{base + 4}" stroke="{TEXT}" stroke-width="1" stroke-dasharray="3 4"/>')
    for khz in (-8, -4, 0, 4, 8):
        parts.append(text(X(khz), 470, f"{khz:+d} kHz" if khz else "carrier frequency", 11, MUTED))
    parts.append(text(w / 2, 496, "Narrowest to widest: CW, SSB, AM, FM. Below 28 MHz RBR-4 allows 6 kHz, so FM voice stays on 10 m and up.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "The same voice transmitted four ways, drawn to scale on a frequency axis 20 kilohertz wide centred on the carrier frequency. CW occupies about 0.1 to 0.5 kilohertz. Upper-sideband SSB occupies about 2.4 to 3 kilohertz, all above the carrier. AM occupies 6 kilohertz: a carrier with a sideband on each side. FM with 5 kilohertz deviation occupies about 16 kilohertz. Narrowest to widest: CW, SSB, AM, FM. Below 28 megahertz RBR-4 allows 6 kilohertz, so FM voice stays on 10 metres and up.")


# 3. SSB arithmetic ------------------------------------------------------------------------------------------------
def ssb_tone():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Where a 1,000 Hz tone lands, with the dial at 7,100 kHz", 16, AMBER_LIGHT, weight="bold"))
    L, R, base = 120, 780, 280

    def X(khz):
        return L + (khz - 7097.5) / 5.0 * (R - L)

    parts.append(f'<line x1="{L}" y1="{base}" x2="{R}" y2="{base}" stroke="{MUTED}" stroke-width="2"/>')
    for khz in (7098, 7099, 7100, 7101, 7102):
        parts.append(f'<line x1="{X(khz):.1f}" y1="{base}" x2="{X(khz):.1f}" y2="{base + 8}" stroke="{MUTED}" stroke-width="2"/>')
        parts.append(text(X(khz), base + 26, f"{khz:,} kHz", 12, MUTED))
    # suppressed carrier
    parts.append(f'<line x1="{X(7100):.1f}" y1="{base}" x2="{X(7100):.1f}" y2="{base - 150}" stroke="{TEXT}" stroke-width="2" stroke-dasharray="6 5"/>')
    parts.append(text(X(7100), base - 160, "suppressed carrier", 12, TEXT, italic=True))
    parts += box3d(X(7099) - 14, base, 28, 16, 120, PURPLE)
    parts.append(text(X(7099), base - 140, "LSB: 7,099", 14, PURPLE, weight="bold"))
    parts += box3d(X(7101) - 14, base, 28, 16, 120, shade(PURPLE, -0.55), shadow=False)
    parts.append(text(X(7101), base - 140, "USB would be 7,101", 13, MUTED, italic=True))
    parts.append(text(w / 2, 350, "Lower sideband subtracts the audio frequency from the carrier; upper sideband adds it.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A frequency axis from 7,098 to 7,102 kilohertz with the dial at 7,100 kilohertz, shown as a dashed suppressed carrier. A single 1,000 hertz tone on lower sideband transmits RF at 7,099 kilohertz; on upper sideband it would be at 7,101 kilohertz. Lower sideband subtracts the audio frequency from the carrier; upper sideband adds it.")


# 4. Clean vs overdriven -------------------------------------------------------------------------------------------
def splatter():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, 425, h - 30), panel(460, 15, 425, h - 30)]

    def hump(x0, base, width, height, skirt, col):
        pts = []
        for i in range(0, 241):
            u = (i - 120) / 120 * 1.6
            core = 1.0 if abs(u) <= 0.5 else math.exp(-((abs(u) - 0.5) / (0.06 + skirt)) ** 2)
            tail = skirt * 0.45 * math.exp(-abs(u) * 1.2)
            v = max(core, tail)
            pts.append(f"{x0 + (u / 1.6) * width:.1f},{base - v * height:.1f}")
        return f'<polygon points="{x0 - width:.1f},{base} {" ".join(pts)} {x0 + width:.1f},{base}" fill="{shade(col, -0.45)}" stroke="{col}" stroke-width="2.5"/>'

    for k, (title, skirt, col, verdict, vcol, alc) in enumerate([
        ("Gain set right", 0.0, PURPLE, "2.4–3 kHz, stays in its slot", GREEN, 0.55),
        ("Gain too high", 0.55, RED, "distorted and wider: splatter", RED, 1.0)]):
        x0 = 15 + k * 445
        cx = x0 + 212
        parts.append(text(cx, 50, title, 16, AMBER_LIGHT, weight="bold"))
        base = 260
        parts.append(hump(cx, base, 150 if k == 0 else 205, 120, skirt, col))
        for dx in (-150, 150):
            parts.append(f'<rect x="{cx + dx - 26}" y="{base - 70}" width="52" height="70" fill="#4a5568" opacity="0.75" stroke="#cbd5e0" stroke-width="1"/>')
            parts.append(text(cx + dx, base - 78, "neighbour", 10, TEXT, italic=True))
        parts.append(f'<line x1="{x0 + 30}" y1="{base}" x2="{x0 + 395}" y2="{base}" stroke="{MUTED}" stroke-width="1.5"/>')
        # ALC meter
        mx, my = cx - 90, 300
        parts.append(f'<rect x="{mx}" y="{my}" width="180" height="16" rx="3" fill="#2d3748" stroke="{MUTED}"/>')
        parts.append(f'<rect x="{mx + 126}" y="{my}" width="54" height="16" rx="3" fill="{shade(RED, -0.5)}"/>')
        parts.append(f'<rect x="{mx}" y="{my + 3}" width="{180 * alc:.0f}" height="10" rx="2" fill="{GREEN if alc < 0.7 else RED}"/>')
        parts.append(text(mx - 8, my + 13, "ALC", 11, MUTED, "end", weight="bold"))
        parts += pill(cx, 360, verdict, vcol, size=12, h=28, wpx=300)
    return svg(w, h, "\n".join(parts), "Two SSB signals between neighbouring stations. With the microphone gain set right, the ALC meter stays inside its range and the signal occupies 2.4 to 3 kilohertz, staying in its slot. With the gain too high, the ALC meter is pinned in the red and the signal becomes distorted and wider, splattering over the neighbours on either side.")


FIGURES = {"waveforms.svg": waveforms, "spectra.svg": spectra, "ssb_tone.svg": ssb_tone, "splatter.svg": splatter}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
