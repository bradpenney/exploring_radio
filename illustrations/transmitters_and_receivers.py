#!/usr/bin/env python3
"""Figures for docs/transmitters_and_receivers.md.

Worked values (computed): a superheterodyne with a 455 kHz IF and the local
oscillator above the signal receives 3.540 MHz with the oscillator at
3.995 MHz; the mixer's sum product, 7.535 MHz, is filtered out. A final stage
taking 200 W of DC and delivering 125 W of RF is 62.5% efficient; 75 W is heat.
The FM example multiplies a 12.2 MHz oscillator by 12 to 146.4 MHz (an
illustrative chain, not a specific radio).

Image frequency (added 2026-12-07): with the 455 kHz IF and the oscillator at
3.995 MHz, 4.450 MHz also mixes to 0.455 MHz (4.450 - 3.995); the image is 2 x IF
= 910 kHz above the signal. One tuned circuit at 3.54 MHz with a loaded Q of 20
(illustrative) rejects 4.450 MHz by only 19.4 dB: |H|^2 = 1/(1 + Q^2 (f/f0 - f0/f)^2).
With an illustrative 45 MHz first IF the oscillator is at 48.54 MHz and the image at
93.54 MHz, in the FM broadcast band; a 5th-order Butterworth low-pass at 30 MHz
rejects it by 49.4 dB and passes 3.54 MHz untouched.

Usage:
    python3 illustrations/transmitters_and_receivers.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "transmitters_and_receivers"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"
ARR = f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{MUTED}"/></marker></defs>'


def block(x, y, w, label, col, sub=None, lines=None):
    """A 3D block whose front face spans x..x+w and whose base sits at y."""
    parts = box3d(x, y, w, 22, 46, shade(col, -0.2), shadow=False)
    if lines:
        parts.append(text(x + w / 2, y - 27, lines[0], 12, "#ffffff", weight="bold"))
        parts.append(text(x + w / 2, y - 12, lines[1], 12, "#ffffff", weight="bold"))
    else:
        parts.append(text(x + w / 2, y - 18, label, 12, "#ffffff", weight="bold"))
    if sub:
        parts.append(text(x + w / 2, y + 20, sub, 10, MUTED, italic=True))
    return parts


def arrow(x1, y1, x2, y2, lab=None, col=MUTED):
    parts = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.5" marker-end="url(#ah)"/>']
    if lab:
        parts.append(text((x1 + x2) / 2, min(y1, y2) - 8, lab, 10, AMBER_LIGHT, weight="bold"))
    return parts


# 1. The superheterodyne receiver ----------------------------------------------------------------------------
def superhet():
    w, h = 900, 520
    parts = [common_defs(), ARR, panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A superheterodyne receiver, tuned to 3.540 MHz", 16, AMBER_LIGHT, weight="bold"))
    y1 = 165
    parts.append(text(60, y1 - 60, "antenna", 11, MUTED, italic=True))
    parts.append(f'<path d="M 60 {y1 - 50} L 60 {y1 - 18} M 48 {y1 - 50} L 60 {y1 - 36} L 72 {y1 - 50}" stroke="{TEXT}" stroke-width="2.5" fill="none"/>')
    parts += arrow(64, y1 - 20, 98, y1 - 20)
    parts += block(100, y1, 130, "RF amplifier", BLUE, "front end: low noise")
    parts += arrow(256, y1 - 20, 300, y1 - 20, "3.540 MHz")
    parts += block(302, y1, 110, "mixer", PURPLE)
    parts += arrow(438, y1 - 20, 482, y1 - 20, "455 kHz")
    parts += block(484, y1, 120, "IF filter", TEAL, "selectivity")
    parts += arrow(630, y1 - 20, 674, y1 - 20)
    parts += block(676, y1, 130, "IF amplifier", TEAL, "most of the gain")
    # local oscillator under the mixer
    parts += block(302, y1 + 110, 110, "", AMBER, "sets the frequency", lines=["local", "oscillator"])
    parts += arrow(357, y1 + 62, 357, y1 + 6, None, AMBER)
    parts.append(text(372, y1 + 46, "3.995 MHz", 10, AMBER_LIGHT, "start", weight="bold"))
    # second row
    y2 = 400
    parts.append(f'<path d="M 741 {y1 + 28} L 741 {y2 - 90} L 700 {y2 - 90}" stroke="{MUTED}" stroke-width="2.5" fill="none" marker-end="url(#ah)"/>')
    parts += block(560, y2 - 64, 140, "", GREEN, None, lines=["detector", "(product or FM)"])
    parts += block(560, y2 + 40, 140, "", AMBER, "SSB/CW only", lines=["beat frequency", "oscillator (BFO)"])
    parts += arrow(630, y2 - 8, 630, y2 - 56, None, AMBER)
    parts += arrow(556, y2 - 86, 446, y2 - 86)
    parts += block(310, y2 - 64, 130, "AF amplifier", RED, "volume, squelch, audio filter")
    parts += arrow(306, y2 - 86, 236, y2 - 86)
    parts.append(f'<path d="M 200 {y2 - 106} L 218 {y2 - 106} L 232 {y2 - 120} L 232 {y2 - 52} L 218 {y2 - 66} L 200 {y2 - 66} Z" fill="{shade(TEXT, -0.3)}"/>')
    parts.append(text(214, y2 - 30, "speaker", 11, MUTED, italic=True))
    parts.append(text(w / 2, 495, "Mixer: 3.995 − 3.540 = 0.455 MHz. Every station is moved to the same IF, so one fixed filter and amplifier serve them all.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A superheterodyne receiver tuned to 3.540 megahertz. The antenna feeds the RF amplifier, the front end, which must be low-noise. The mixer combines the 3.540 megahertz signal with a 3.995 megahertz local oscillator, which sets the received frequency, and converts it to the 455 kilohertz intermediate frequency. The IF filter provides the selectivity and the IF amplifier most of the gain. The detector, a product detector fed by the beat frequency oscillator for SSB and CW, or an FM detector, recovers the audio, and the AF amplifier, which carries the volume control, squelch and any audio filter, drives the speaker. 3.995 minus 3.540 is 0.455 megahertz: every station is moved to the same IF, so one fixed filter and amplifier serve them all.")


# 2. Mixer arithmetic --------------------------------------------------------------------------------------------
def mixer():
    w, h = 900, 360
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A mixer produces the sum and the difference of its two inputs", 16, AMBER_LIGHT, weight="bold"))
    L, R, base = 80, 840, 250

    def X(mhz):
        return L + mhz / 8.0 * (R - L)

    parts.append(f'<line x1="{L}" y1="{base}" x2="{R}" y2="{base}" stroke="{MUTED}" stroke-width="2"/>')
    for mhz in range(0, 9):
        parts.append(text(X(mhz), base + 22, f"{mhz} MHz", 11, MUTED))
    for f, lab, col, hh, note in [(0.455, "IF: 0.455", GREEN, 110, "kept: the difference"), (3.540, "signal: 3.540", BLUE, 90, "in"),
                                  (3.995, "oscillator: 3.995", AMBER, 90, "in"), (7.535, "sum: 7.535", shade(MUTED, -0.2), 60, "filtered out")]:
        parts += box3d(X(f) - 10, base, 20, 12, hh, col, shadow=False)
        anchor = "end" if f == 3.540 else ("start" if f == 3.995 else "middle")
        dx = -14 if f == 3.540 else (14 if f == 3.995 else 0)
        parts.append(text(X(f) + dx, base - hh - 22, lab, 12, col if col != shade(MUTED, -0.2) else MUTED, anchor, weight="bold"))
        parts.append(text(X(f) + dx, base - hh - 8, note, 10, MUTED, anchor, italic=True))
    parts.append(text(w / 2, 320, "Tune the oscillator to 4.455 MHz instead and 4.000 MHz lands on the same 455 kHz IF: the oscillator chooses the station.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A frequency axis from 0 to 8 megahertz. A 3.540 megahertz signal and a 3.995 megahertz oscillator go into the mixer. Out come their difference, 0.455 megahertz, kept as the intermediate frequency, and their sum, 7.535 megahertz, which is filtered out. Tuning the oscillator to 4.455 megahertz would bring 4.000 megahertz to the same 455 kilohertz IF: the oscillator chooses the station.")


# 3. Transmitters ---------------------------------------------------------------------------------------------------
def transmitters():
    w, h = 900, 600
    parts = [common_defs(), ARR, panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Three transmitters, stage by stage", 16, AMBER_LIGHT, weight="bold"))
    # CW
    y = 140
    parts.append(text(40, y - 70, "CW", 15, GREEN, "start", weight="bold"))
    parts += block(60, y, 150, "oscillator", AMBER, "VFO or crystal; sets frequency")
    parts += arrow(236, y - 20, 290, y - 20)
    parts += block(292, y, 150, "", BLUE, "isolates the oscillator", lines=["buffer /", "driver"])
    parts += arrow(468, y - 20, 522, y - 20)
    parts += block(524, y, 150, "", RED, "raises the power", lines=["power", "amplifier"])
    parts += arrow(700, y - 20, 760, y - 20)
    parts.append(text(800, y - 16, "antenna", 11, MUTED, italic=True))
    parts += pill(400, y + 50, "the key switches the carrier on and off", shade(GREEN, -0.3), size=11, h=24, wpx=300)
    # SSB
    y = 330
    parts.append(text(40, y - 70, "SSB", 15, PURPLE, "start", weight="bold"))
    parts += block(40, y, 108, "", BLUE, "mic is weak", lines=["speech", "amplifier"])
    parts += arrow(170, y - 20, 196, y - 20)
    parts += block(198, y, 108, "", PURPLE, None, lines=["balanced", "modulator"])
    parts += arrow(328, y - 20, 354, y - 20)
    parts += block(356, y, 108, "", TEAL, "removes one sideband", lines=["sideband", "filter"])
    parts += arrow(486, y - 20, 512, y - 20)
    parts += block(514, y, 90, "mixer", PURPLE)
    parts += arrow(626, y - 20, 652, y - 20)
    parts += block(654, y, 108, "", RED, "SWR protection", lines=["final", "amplifier"])
    parts += block(198, y + 100, 108, "", AMBER, "the carrier", lines=["fixed RF", "oscillator"])
    parts += arrow(252, y + 52, 252, y + 6, None, AMBER)
    parts += block(514, y + 100, 90, "VFO", AMBER, "sets the frequency")
    parts += arrow(559, y + 52, 559, y + 6, None, AMBER)
    # FM
    y = 545
    parts.append(text(40, y - 70, "FM", 15, BLUE, "start", weight="bold"))
    parts += block(40, y, 120, "", BLUE, "", lines=["speech", "amplifier"])
    parts += arrow(184, y - 20, 210, y - 20)
    parts += block(212, y, 108, "modulator", PURPLE, "shifts the oscillator")
    parts += arrow(342, y - 20, 368, y - 20)
    parts += block(370, y, 108, "oscillator", AMBER, "e.g. 12.2 MHz")
    parts += arrow(500, y - 20, 526, y - 20)
    parts += block(528, y, 120, "", TEAL, "×12 → 146.4 MHz", lines=["frequency", "multiplier"])
    parts += arrow(670, y - 20, 696, y - 20)
    parts += block(698, y, 120, "", RED, "draws the most power", lines=["power", "amplifier"])
    return svg(w, h, "\n".join(parts), "Three transmitter block diagrams. CW: an oscillator, a VFO or crystal, sets the frequency; a buffer or driver isolates it; a power amplifier raises the power to the antenna; the key switches the carrier on and off. SSB: a speech amplifier boosts the weak microphone signal; a balanced modulator, fed by a fixed RF oscillator, moves the audio to RF with no carrier; a sideband filter removes one sideband; a mixer, fed by a VFO that sets the frequency, moves the signal to the operating frequency; a final amplifier with SWR protection drives the antenna. FM: a speech amplifier feeds a modulator that shifts an oscillator, for example at 12.2 megahertz; a frequency multiplier times 12 brings it to 146.4 megahertz; the power amplifier draws the most power.")


# 4. Efficiency ----------------------------------------------------------------------------------------------------
def efficiency():
    w, h = 900, 360
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Where the power goes in a final amplifier", 16, AMBER_LIGHT, weight="bold"))
    base, scale = 270, 0.78
    parts += box3d(150, base, 120, 40, 200 * scale, BLUE)
    parts.append(text(215, base - 200 * scale - 20, "200 W DC in", 15, TEXT, weight="bold"))
    parts += box3d(520, base, 120, 40, 125 * scale, GREEN)
    parts += box3d(520, base - 125 * scale, 120, 40, 75 * scale, RED, shadow=False)
    parts.append(text(660, base - 125 * scale / 2, "125 W RF out", 14, GREEN, "start", weight="bold"))
    parts.append(text(660, base - 125 * scale - 75 * scale / 2, "75 W heat", 14, RED, "start", weight="bold"))
    parts.append(text(w / 2, 310, "Efficiency = RF out ÷ DC in = 125 ÷ 200 = 62.5%. The rest warms the heat sink.", 13, TEXT))
    return svg(w, h, "\n".join(parts), "A final amplifier takes 200 watts of DC in and delivers 125 watts of RF out; the remaining 75 watts become heat. Efficiency is RF out divided by DC in: 125 divided by 200, 62.5 percent. The rest warms the heat sink.")


def image():
    import math
    w, h = 900, 560
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The image: a second frequency that lands on the same IF", 16, AMBER_LIGHT, weight="bold"))

    def axis_panel(y0, title, f_lo, f_hi, ticks, unit_fmt, marks, resp, resp_label, verdict, vcol, db_at=(12, -10, "start")):
        L, R, base, top = 90, 840, y0 + 180, y0 + 50
        parts.append(text(L - 40, y0 + 18, title, 13, TEXT, "start", weight="bold"))

        def X(f):
            return L + (f - f_lo) / (f_hi - f_lo) * (R - L)

        parts.append(f'<line x1="{L}" y1="{base}" x2="{R}" y2="{base}" stroke="{MUTED}" stroke-width="2"/>')
        for t in ticks:
            parts.append(text(X(t), base + 18, unit_fmt(t), 10, MUTED))
        pts = []
        for i in range(401):
            f = f_lo + (f_hi - f_lo) * i / 400
            db = max(resp(f), -60)
            pts.append(f"{X(f):.1f},{top + (-db) / 60 * (base - top):.1f}")
        parts.append(f'<polyline points="{' '.join(pts)}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="7 4"/>')
        parts.append(text(resp_label[0], resp_label[1], resp_label[2], 10, TEAL, "end", italic=True))
        parts.append(text(R + 6, top + 4, "0 dB", 9, TEAL, "start"))
        parts.append(text(R + 6, base, "−60", 9, TEAL, "start"))
        for f, lab, col, hh, anchor, dx in marks:
            parts.extend(box3d(X(f) - 8, base, 16, 10, hh, col, shadow=False))
            parts.append(text(X(f) + dx, base - hh - 10, lab, 11, col, anchor, weight="bold"))
        fi = marks[-1][0]
        yi = top + (-max(resp(fi), -60)) / 60 * (base - top)
        parts.append(f'<circle cx="{X(fi):.1f}" cy="{yi:.1f}" r="5" fill="{TEAL}"/>')
        parts.append(text(X(fi) + db_at[0], yi + db_at[1], f"−{-resp(fi):.0f} dB", 11, TEAL, db_at[2], weight="bold"))
        parts.append(text(w / 2, base + 44, verdict, 12, vcol, weight="bold"))
        return X, base

    def front(f):
        r = f / 3.54
        return -10 * math.log10(1 + (20 * (r - 1 / r)) ** 2)

    X, base = axis_panel(70, "455 kHz IF: the image is only 910 kHz away", 3.0, 5.0, [3.0, 3.5, 4.0, 4.5, 5.0],
                         lambda t: f"{t:.1f} MHz",
                         [(3.540, "signal 3.540", BLUE, 100, "end", -10), (3.995, "oscillator 3.995", AMBER, 100, "middle", 0),
                          (4.450, "image 4.450", RED, 70, "end", -12)],
                         front, (835, 112, "front-end tuned circuit (Q 20), response in dB"),
                         "Both are 455 kHz from the oscillator. The front end knocks the image down only 19 dB.", RED)
    for f in (3.540, 4.450):
        y = base - 140
        parts.append(f'<line x1="{X(3.995):.1f}" y1="{y}" x2="{X(f):.1f}" y2="{y}" stroke="{MUTED}" stroke-width="1.5"/>')
    parts.append(text((X(3.540) + X(3.995)) / 2, base - 146, "455 kHz", 10, MUTED))
    parts.append(text((X(4.450) + X(3.995)) / 2, base - 146, "455 kHz", 10, MUTED))

    def lpf(f):
        return -10 * math.log10(1 + (f / 30) ** 10)

    axis_panel(320, "45 MHz first IF: the image moves to 93.54 MHz", 0, 100, [0, 20, 40, 60, 80, 100],
               lambda t: f"{t:.0f} MHz",
               [(3.54, "signal 3.54", BLUE, 100, "start", 10), (48.54, "oscillator 48.54", AMBER, 100, "middle", 0),
                (93.54, "image 93.54 (FM broadcast)", RED, 40, "end", -14)],
               lpf, (835, 362, "front-end low-pass filter, 30 MHz, response in dB"),
               "Now a low-pass filter ahead of the mixer stops the image 49 dB down, and the signal passes.", GREEN,
               db_at=(-16, 22, "end"))
    return svg(w, h, "\n".join(parts),
               "The image: a second frequency that lands on the same IF. Top: with a 455 kilohertz IF and the oscillator "
               "at 3.995 megahertz, both the 3.540 megahertz signal and an image at 4.450 megahertz are 455 kilohertz from "
               "the oscillator, so both mix to the IF. A front-end tuned circuit centred on 3.54 megahertz with a Q of 20 "
               "reduces the image by only 19 decibels. Bottom: with a 45 megahertz first IF the oscillator moves to 48.54 "
               "megahertz and the image to 93.54 megahertz, in the FM broadcast band. A 30 megahertz low-pass filter ahead "
               "of the mixer stops it 49 decibels down while the signal passes.")


FIGURES = {"superhet.svg": superhet, "mixer.svg": mixer, "transmitters.svg": transmitters, "efficiency.svg": efficiency, "image.svg": image}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
