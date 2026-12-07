#!/usr/bin/env python3
"""Figures for docs/why_interference_happens.md.

Every plotted number is computed here (2026-12-07):
- Harmonics of 21.2 MHz: n x 21.2 = 42.4, 63.6, 84.8, 106.0 MHz. North American
  VHF TV channels 2-6 = 54-60, 60-66, 66-72, 76-82, 82-88 MHz; FM broadcast
  88-108 MHz (the bank's own channel 3 and 5 ranges match).
- Key clicks: magnitude spectrum of one 60 ms dit (20 wpm: 1.2 / 20 s), computed by
  direct Fourier sum of the keying envelope at 50 kHz, with 0.1 ms ("hard") and 5 ms
  raised-cosine edges. Plotted as a 50 Hz peak-hold envelope in dB below the peak.
- Field strength: far-field estimate E = sqrt(30 P G) / d, P = 100 W, G = 1.64 (a
  half-wave dipole, 2.15 dBi): 70.1 V at 1 m, so 1.83 V/m (EMCAB-2's criterion for
  broadcast receivers) is reached at 38.3 m. Halving or doubling the distance moves
  the field by 6 dB.
- Definitions: ITU Radio Regulations Article 1 via 47 CFR 2.1 (eCFR, fetched 2026-12-07):
  spurious = outside the necessary bandwidth, reducible without affecting the information
  (harmonics, parasitics, intermodulation and conversion products); out-of-band =
  immediately outside it, from the modulation process; together, unwanted emissions.
- Intermodulation: 2 x 152.48 - 158.70 = 146.26 MHz (in the 2 m band, 144-148 MHz,
  RBR-4 Schedule I); 2 x 158.70 - 152.48 = 164.92 MHz.

Usage:
    python3 illustrations/why_interference_happens.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kit import BLUE, PURPLE, YELLOW, arrow, card, curve, halo  # noqa: E402
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, common_defs, panel,  # noqa: E402
                     render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "why_interference_happens"
GREY = "#718096"


def frame(w, h, title):
    return [common_defs(), panel(15, 15, w - 30, h - 30), text(w / 2, 48, title, 16, AMBER_LIGHT, weight="bold")]


def label(x, y, s, col, size=11, anchor="middle", **kw):
    return halo(text(x, y, s, size, col, anchor, **kw))


def polyline(pts, col, wdt=2.5, dash="", op=1.0):
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-opacity="{op}" '
            f'stroke-linejoin="round"{extra}/>')


# 1. Source, path, victim -----------------------------------------------------------------------------------------
def three_parts():
    w, h = 900, 470
    parts = frame(w, h, "Every interference problem has a source, a path, and a victim")
    cols = ((40, "Source", "the transmitter", AMBER), (345, "Path", "the air, or the wires", BLUE),
            (650, "Victim", "whatever misbehaves", PURPLE))
    for x, t, s, col in cols:
        parts.append(card(x, 86, 210, 58, col, 0.18))
        parts.append(text(x + 105, 111, t, 15, col, weight="bold"))
        parts.append(text(x + 105, 130, s, 11, MUTED, italic=True))
    parts.append(arrow(252, 115, 341, 115, AMBER, wdt=3))
    parts.append(arrow(557, 115, 646, 115, BLUE, wdt=3))
    parts.append(f'<rect x="40" y="176" width="390" height="256" rx="14" fill="{RED}" fill-opacity="0.05" '
                 f'stroke="{RED}" stroke-width="2"/>')
    parts.append(text(235, 202, "The signal is wrong", 14, RED, weight="bold"))
    parts.append(text(235, 220, "energy on frequencies you are not using", 11, MUTED, italic=True))
    src = (("Harmonics", "spurious: multiples of your frequency"), ("Parasitics", "spurious: an amplifier oscillating"),
           ("Splatter", "out-of-band: overmodulation"), ("Key clicks", "out-of-band: edges too sharp"),
           ("Unwanted emissions", "spurious and out-of-band together"))
    for k, (t, s) in enumerate(src):
        y = 246 + k * 36
        parts.append(text(64, y, t, 12, TEXT, "start", weight="bold"))
        parts.append(text(214, y, s, 11, MUTED, "start", italic=True))
    parts.append(f'<rect x="470" y="176" width="390" height="256" rx="14" fill="{GREEN}" fill-opacity="0.05" '
                 f'stroke="{GREEN}" stroke-width="2"/>')
    parts.append(text(665, 202, "The signal is right, but too strong", 14, GREEN, weight="bold"))
    parts.append(text(665, 220, "the victim reacts to a clean signal it should ignore", 11, MUTED, italic=True))
    vic = (("Overload", "the front end is swamped"), ("Desensitization", "weak signals vanish"),
           ("Intermodulation", "strong signals mix inside"), ("Audio rectification", "audio gear detects RF"),
           ("", ""))
    for k, (t, s) in enumerate(vic):
        if not t:
            continue
        y = 246 + k * 36
        parts.append(text(494, y, t, 12, TEXT, "start", weight="bold"))
        parts.append(text(650, y, s, 11, MUTED, "start", italic=True))
    parts.append(text(665, 406, "fixed at the victim", 12, GREEN, weight="bold"))
    parts.append(text(235, 420, "fixed at the source", 12, RED, weight="bold"))
    parts.append(curve("M145,146 C145,160 200,162 200,174", RED, wdt=2))
    parts.append(curve("M755,146 C755,160 700,162 700,174", GREEN, wdt=2))
    return svg(w, h, "\n".join(parts),
               "Every interference problem has a source, the transmitter; a path, the air or the wires; and a victim, "
               "whatever misbehaves. Either the signal is wrong, energy on frequencies you are not using: spurious "
               "emissions such as harmonics and parasitic oscillations, and out-of-band emissions such as splatter and "
               "key clicks, together called unwanted emissions and fixed at the source. Or "
               "the signal is right but too strong, and the victim reacts to a clean signal it should ignore: "
               "overload, desensitization, intermodulation and audio rectification, fixed at the victim.")


# 2. Harmonics ----------------------------------------------------------------------------------------------------
def harmonics():
    w, h = 900, 360
    parts = frame(w, h, "Harmonics of 21.2 MHz land in broadcast channels")
    x0, x1, f0, f1 = 60, 860, 0, 110
    X = lambda f: x0 + (f - f0) / (f1 - f0) * (x1 - x0)  # noqa: E731
    base = 260
    bands = ((54, 60, "2"), (60, 66, "3"), (66, 72, "4"), (76, 82, "5"), (82, 88, "6"))
    for a, b, n in bands:
        parts.append(f'<rect x="{X(a):.1f}" y="100" width="{X(b) - X(a):.1f}" height="{base - 100}" fill="{BLUE}" '
                     f'fill-opacity="0.16" stroke="{BLUE}" stroke-opacity="0.5"/>')
        parts.append(text((X(a) + X(b)) / 2, 116, n, 11, BLUE, weight="bold"))
    parts.append(text((X(54) + X(88)) / 2, 92, "TV channels 2 to 6", 11, BLUE, weight="bold"))
    parts.append(f'<rect x="{X(88):.1f}" y="100" width="{X(108) - X(88):.1f}" height="{base - 100}" fill="{PURPLE}" '
                 f'fill-opacity="0.14" stroke="{PURPLE}" stroke-opacity="0.5"/>')
    parts.append(text((X(88) + X(108)) / 2, 92, "FM broadcast", 11, PURPLE, weight="bold"))
    parts.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="{GREY}" stroke-width="2"/>')
    for f in range(0, 111, 10):
        parts.append(f'<line x1="{X(f):.1f}" y1="{base}" x2="{X(f):.1f}" y2="{base + 6}" stroke="{GREY}"/>')
        parts.append(text(X(f), base + 22, str(f), 11, MUTED))
    parts.append(text(x1, base + 42, "MHz", 11, MUTED, "end"))
    fund = 21.2
    for n in range(1, 6):
        f = n * fund
        hh = 130 if n == 1 else 130 / (n * 2.2)
        col = AMBER if n == 1 else RED
        x = X(f)
        parts.append(f'<rect x="{x - 4:.1f}" y="{base - hh:.1f}" width="8" height="{hh:.1f}" rx="2" fill="{col}"/>')
        lab = "21.2 MHz, your signal" if n == 1 else f"{f:.1f} MHz (×{n})"
        y = base - hh - 10 if n == 1 else base - hh - 10 - (14 if n % 2 else 0)
        parts.append(label(x, y, lab, col, 11, weight="bold"))
    parts.append(text(w / 2, 322, "Bar heights are schematic: in a good transmitter each harmonic is tens of dB down.",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "A transmitter on 21.2 megahertz, in the 15 metre band, also produces weaker harmonics at whole-number "
               "multiples: 42.4, 63.6, 84.8 and 106.0 megahertz. The third harmonic falls in TV channel 3, 60 to 66 "
               "megahertz, the fourth in channel 6, 82 to 88 megahertz, and the fifth in the FM broadcast band, 88 to "
               "108 megahertz. Bar heights are schematic: in a good transmitter each harmonic is tens of decibels down.")


# 3. Key clicks ---------------------------------------------------------------------------------------------------
def _envelope(t, T, rise):
    if t < 0 or t > T + rise:
        return 0.0
    if t < rise:
        return 0.5 - 0.5 * math.cos(math.pi * t / rise)
    if t > T:
        return 0.5 + 0.5 * math.cos(math.pi * (t - T) / rise)
    return 1.0


def _spectrum(rise, T=0.060, fs=50000, fmax=1500, step=10):
    n = int((T + rise) * fs) + 1
    xs = [_envelope(i / fs, T, rise) for i in range(n)]
    out = []
    for f in range(0, fmax + 1, step):
        w = 2 * math.pi * f / fs
        re = sum(x * math.cos(w * i) for i, x in enumerate(xs))
        im = sum(x * math.sin(w * i) for i, x in enumerate(xs))
        out.append((f, math.hypot(re, im)))
    p = out[0][1]
    db = [(f, 20 * math.log10(max(m, 1e-12) / p)) for f, m in out]
    hold = []
    for f, _ in db:  # 50 Hz peak-hold so the sidelobe ripple reads as an envelope
        hold.append((f, max(d for g, d in db if f - 50 <= g <= f)))
    return hold


def key_clicks():
    w, h = 900, 520
    parts = frame(w, h, "Key clicks: a sharp edge spreads a CW signal across the band")
    # top: two keying envelopes
    for k, (rise, col, name) in enumerate(((0.0001, RED, "Hard keying: 0.1 ms edges"),
                                           (0.005, GREEN, "Shaped keying: 5 ms edges"))):
        x0 = 70 + k * 420
        parts.append(text(x0, 92, name, 12, col, "start", weight="bold"))
        pts = []
        for i in range(301):
            t = -0.01 + i * 0.08 / 300
            pts.append((x0 + i * 330 / 300, 160 - 50 * _envelope(t, 0.060, rise)))
        parts.append(polyline(pts, col, 3))
        parts.append(text(x0 + 165, 180, "one 60 ms dit, the carrier's envelope", 10, MUTED, italic=True))
    # bottom: spectra
    gx0, gx1, gy0, gy1 = 110, 860, 220, 440
    fmax, dbmin = 1500, -100
    X = lambda f: (gx0 + gx1) / 2 + f / fmax * (gx1 - gx0) / 2  # noqa: E731
    Y = lambda d: gy0 + (-d) / (-dbmin) * (gy1 - gy0)  # noqa: E731
    for d in range(0, dbmin - 1, -20):
        parts.append(f'<line x1="{gx0}" y1="{Y(d):.1f}" x2="{gx1}" y2="{Y(d):.1f}" stroke="{GREY}" stroke-opacity="0.25"/>')
        parts.append(text(gx0 - 8, Y(d) + 4, f"{d} dB", 10, MUTED, "end"))
    for f in (-1500, -1000, -500, 0, 500, 1000, 1500):
        parts.append(text(X(f), gy1 + 18, f"{f:+d}" if f else "0", 10, MUTED))
    parts.append(text((gx0 + gx1) / 2, gy1 + 36, "offset from the carrier (Hz)", 11, MUTED, italic=True))
    for rise, col in ((0.0001, RED), (0.005, GREEN)):
        sp = _spectrum(rise)
        pts = [(X(-f), Y(max(d, dbmin))) for f, d in reversed(sp)] + [(X(f), Y(max(d, dbmin))) for f, d in sp]
        parts.append(polyline(pts, col, 2.5))
    parts.append(label(X(900), Y(-43) - 10, "hard: −39 dB at ±500 Hz", RED, 11, weight="bold"))
    parts.append(label(X(900), Y(-80) + 26, "shaped: −70 dB at ±500 Hz", GREEN, 11, weight="bold"))
    parts.append(text(w / 2, 490, "Same Morse, same power: the hard edges put energy hundreds of hertz either side.",
                      11, TEXT))
    return svg(w, h, "\n".join(parts),
               "Key clicks. One 60 millisecond Morse dit keyed two ways: with hard 0.1 millisecond edges and with "
               "shaped 5 millisecond edges. The computed spectra show the shaped signal 70 decibels down at 500 hertz "
               "either side of the carrier, while the hard-keyed one is only 39 decibels down there and stays high out "
               "past 1.5 kilohertz. Same Morse, same power: the hard edges put energy hundreds of hertz either side.")


# 4. Field strength vs distance ---------------------------------------------------------------------------------
def field_strength():
    w, h = 900, 440
    parts = frame(w, h, "Overload is a matter of distance: 100 W into a dipole")
    k = math.sqrt(30 * 100 * 1.64)
    gx0, gx1, gy0, gy1 = 110, 840, 90, 360
    dmin, dmax = 5, 100
    emax = 15
    X = lambda d: gx0 + (d - dmin) / (dmax - dmin) * (gx1 - gx0)  # noqa: E731
    Y = lambda e: gy1 - e / emax * (gy1 - gy0)  # noqa: E731
    for e in range(0, 16, 3):
        parts.append(f'<line x1="{gx0}" y1="{Y(e):.1f}" x2="{gx1}" y2="{Y(e):.1f}" stroke="{GREY}" stroke-opacity="0.25"/>')
        parts.append(text(gx0 - 8, Y(e) + 4, f"{e} V/m", 10, MUTED, "end"))
    for d in (5, 20, 40, 60, 80, 100):
        parts.append(text(X(d), gy1 + 18, f"{d} m", 10, MUTED))
    parts.append(text((gx0 + gx1) / 2, gy1 + 38, "distance from the antenna", 11, MUTED, italic=True))
    pts = [(X(d / 10), Y(k / (d / 10))) for d in range(dmin * 10, dmax * 10 + 1)]
    parts.append(polyline(pts, AMBER, 3.5))
    parts.append(f'<line x1="{gx0}" y1="{Y(1.83):.1f}" x2="{gx1}" y2="{Y(1.83):.1f}" stroke="{PURPLE}" '
                 f'stroke-width="2" stroke-dasharray="7 5"/>')
    parts.append(label(gx1 - 4, Y(1.83) - 8, "1.83 V/m: EMCAB-2's line for broadcast receivers", PURPLE, 11, "end",
                       weight="bold"))
    dc = k / 1.83
    parts.append(f'<circle cx="{X(dc):.1f}" cy="{Y(1.83):.1f}" r="6" fill="{PURPLE}"/>')
    parts.append(label(X(dc) + 10, Y(1.83) + 22, f"{dc:.0f} m", PURPLE, 12, "start", weight="bold"))
    for d, lab in ((10, "10 m: 7.0 V/m"), (20, "20 m: 3.5 V/m")):
        parts.append(f'<circle cx="{X(d):.1f}" cy="{Y(k / d):.1f}" r="5" fill="{AMBER}"/>')
        parts.append(label(X(d) + 12, Y(k / d) - 4, lab, AMBER_LIGHT, 11, "start", weight="bold"))
    parts.append(label(X(55), Y(9), "double the distance: half the field, 6 dB less", AMBER_LIGHT, 12, weight="bold"))
    parts.append(text(w / 2, 418, "A far-field estimate, E = √(30 P G) ÷ d: rough within a wavelength or so (21 m on 20 m).",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "Field strength from 100 watts into a half-wave dipole, falling with distance: about 7.0 volts per metre "
               "at 10 metres and 3.5 at 20 metres; doubling the distance halves the field, 6 decibels less. It drops "
               "below 1.83 volts per metre, EMCAB-2's criterion for broadcast receivers, at about 38 metres. The curve "
               "is a far-field estimate, rough within a wavelength or so, 21 metres on the 20 metre band.")


# 5. Intermodulation ---------------------------------------------------------------------------------------------
def intermod():
    w, h = 900, 380
    parts = frame(w, h, "Intermodulation: two strong signals make a third that neither sent")
    x0, x1, f0, f1 = 70, 850, 140, 170
    X = lambda f: x0 + (f - f0) / (f1 - f0) * (x1 - x0)  # noqa: E731
    base = 270
    parts.append(f'<rect x="{X(144):.1f}" y="96" width="{X(148) - X(144):.1f}" height="{base - 96}" fill="{GREEN}" '
                 f'fill-opacity="0.12" stroke="{GREEN}" stroke-opacity="0.5"/>')
    parts.append(text(X(146), 90, "2 m band, 144–148 MHz", 11, GREEN, weight="bold"))
    parts.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="{GREY}" stroke-width="2"/>')
    for f in range(140, 171, 5):
        parts.append(f'<line x1="{X(f):.1f}" y1="{base}" x2="{X(f):.1f}" y2="{base + 6}" stroke="{GREY}"/>')
        parts.append(text(X(f), base + 22, str(f), 11, MUTED))
    parts.append(text(x1, base + 42, "MHz", 11, MUTED, "end"))
    a, b = 152.48, 158.70
    for f, col, hh, lab in ((a, BLUE, 140, f"f1 = {a:.2f}"), (b, BLUE, 140, f"f2 = {b:.2f}"),
                            (2 * a - b, RED, 50, f"2f1 − f2 = {2 * a - b:.2f}"),
                            (2 * b - a, RED, 50, f"2f2 − f1 = {2 * b - a:.2f}")):
        parts.append(f'<rect x="{X(f) - 4:.1f}" y="{base - hh}" width="8" height="{hh}" rx="2" fill="{col}"/>')
        parts.append(label(X(f), base - hh - 10, lab, col, 11, weight="bold"))
    parts.append(text((X(a) + X(b)) / 2, base - 182, "two land-mobile transmitters nearby", 11, BLUE, italic=True))
    parts.append(curve(f"M{X(a):.1f},{base - 60} C{X(a) - 40:.1f},{base - 40} {X(2 * a - b) + 40:.1f},{base - 40} "
                       f"{X(2 * a - b) + 8:.1f},{base - 30}", RED, dash="5 4", wdt=2))
    parts.append(text(w / 2, 336, "Made inside your receiver when its front end is pushed out of its linear range.",
                      12, TEXT))
    return svg(w, h, "\n".join(parts),
               "Intermodulation. Two strong land-mobile transmitters nearby, at 152.48 and 158.70 megahertz, mix in a "
               "receiver pushed out of its linear range. The third-order products land at twice f1 minus f2, 146.26 "
               "megahertz, inside the 2 metre band, 144 to 148 megahertz, and at twice f2 minus f1, 164.92 megahertz. "
               "Neither station sent the 146.26 megahertz signal.")


# 6. Audio rectification -------------------------------------------------------------------------------------------
def rectification():
    w, h = 900, 450
    parts = frame(w, h, "Audio rectification: any junction can be a detector")
    rows = (("SSB voice", "envelope follows the speech", "distorted, muffled speech", AMBER, "ssb"),
            ("CW", "carrier on and off", "clicks, or a hum in time with the keying", GREEN, "cw"),
            ("FM", "constant envelope", "a thump at key-up and key-down, little else", BLUE, "fm"))
    parts.append(text(205, 88, "RF picked up by a speaker or mic lead", 12, MUTED, weight="bold"))
    parts.append(text(500, 88, "the junction", 12, MUTED, weight="bold"))
    parts.append(text(735, 88, "what comes out of the speaker", 12, MUTED, weight="bold"))
    for k, (name, sub, hear, col, kind) in enumerate(rows):
        yc = 150 + k * 100
        parts.append(text(40, yc - 6, name, 13, col, "start", weight="bold"))
        parts.append(text(40, yc + 12, sub, 10, MUTED, "start", italic=True))
        pts, env = [], []
        for i in range(401):
            t = i / 400
            if kind == "ssb":
                e = 0.15 + 0.85 * abs(math.sin(2 * math.pi * 1.5 * t) * math.sin(2 * math.pi * 4.3 * t + 0.6))
            elif kind == "cw":
                e = 1.0 if (0.08 < t < 0.28 or 0.36 < t < 0.44 or 0.52 < t < 0.72 or 0.8 < t < 0.92) else 0.0
            else:
                e = 1.0 if 0.04 < t < 0.96 else 0.0
            pts.append((190 + t * 220, yc - 30 * e * math.sin(2 * math.pi * 40 * t)))
            env.append((640 + t * 200, yc + 22 - 44 * e))
        parts.append(polyline(pts, col, 1.2, op=0.8))
        parts.append(arrow(418, yc, 470, yc, GREY, wdt=2))
        parts.append(f'<path d="M482,{yc - 14} L482,{yc + 14} L506,{yc} Z" fill="{shade(col, -0.3)}" stroke="{col}"/>')
        parts.append(f'<line x1="508" y1="{yc - 14}" x2="508" y2="{yc + 14}" stroke="{col}" stroke-width="3"/>')
        parts.append(arrow(520, yc, 628, yc, GREY, wdt=2))
        parts.append(polyline(env, col, 3))
        parts.append(text(740, yc + 42, hear, 10, MUTED, italic=True))
    parts.append(text(w / 2, 432, "The volume control can't help when the RF gets in after it, at the power amplifier.",
                      11, TEXT))
    return svg(w, h, "\n".join(parts),
               "Audio rectification. RF picked up by a speaker or microphone lead reaches a semiconductor junction, "
               "which detects its envelope. SSB voice, whose envelope follows the speech, comes out as distorted, "
               "muffled speech. CW, a carrier switched on and off, comes out as clicks or a hum in time with the keying. "
               "FM has a constant envelope, so it gives a thump at key-up and key-down and little else. The volume "
               "control can't help when the RF gets in after it, at the power amplifier.")


# 7. The first question ------------------------------------------------------------------------------------------
def first_question():
    w, h = 900, 420
    parts = frame(w, h, "The first question: when does it happen?")
    branches = (("on every band", "Overload or rectification", "the victim is too sensitive: fix it there", GREEN),
                ("on one band, one channel", "A harmonic or spurious emission", "the transmitter is at fault: fix it there", RED),
                ("near another station, same band", "Desensitization", "distance and filtering, at both ends", YELLOW),
                ("as a blend of other signals", "Intermodulation", "a filter ahead of the receiver", BLUE))
    qx, qw, tx, tw = 40, 210, 520, 340
    ys = [116 + k * 78 for k in range(4)]
    mid = (ys[0] + ys[-1]) / 2
    parts.append(card(qx, mid - 34, qw, 68, AMBER, 0.15))
    parts.append(text(qx + qw / 2, mid - 4, "It happens only", 13, AMBER_LIGHT, weight="bold"))
    parts.append(text(qx + qw / 2, mid + 14, "when I transmit...", 13, AMBER_LIGHT, weight="bold"))
    for y, (cond, t, note, col) in zip(ys, branches):
        parts.append(curve(f"M{qx + qw},{mid} C{qx + qw + 80},{mid} {300},{y} {340},{y} L{tx - 8},{y}", col, wdt=2.5))
        parts.append(label(tx - 16, y - 9, cond, col, 11, "end", italic=True))
        parts.append(card(tx, y - 25, tw, 50, col, 0.18))
        parts.append(text(tx + 14, y - 3, t, 13, TEXT, "start", weight="bold"))
        parts.append(text(tx + 14, y + 15, note, 11, MUTED, "start", italic=True))
    return svg(w, h, "\n".join(parts),
               "The first diagnostic question: when does it happen? If it happens whenever you transmit on every band, "
               "it is overload or audio rectification: the victim is too sensitive, so fix it there. On one band and one "
               "channel only: a harmonic or spurious emission, so the transmitter is at fault. Near another station on "
               "the same band: desensitization, cured by distance and filtering at both ends. As a blend of other "
               "signals: intermodulation, cured by a filter ahead of the receiver.")


FIGURES = {
    "three_parts.svg": three_parts,
    "harmonics.svg": harmonics,
    "key_clicks.svg": key_clicks,
    "field_strength.svg": field_strength,
    "intermod.svg": intermod,
    "rectification.svg": rectification,
    "first_question.svg": first_question,
}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
