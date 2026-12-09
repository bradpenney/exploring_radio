#!/usr/bin/env python3
"""Figures for docs/setting_up_a_station.md.

Computed values (2026-12-08):
- Speech processor: an illustrative voice envelope (a sum of syllable bumps, not a
  measured voice). Both traces are scaled to the same peak; the processed one is
  compressed with e -> e^0.45 before rescaling. Average power is the mean of the
  envelope squared, relative to the peak squared; the script prints both ratios and
  the figure shows them, rounded.
- Keyer timing: ITU-R M.1677-1 proportions (dash = 3 dots, 1 dot within a letter, 3
  between letters). The hand-sent row is an illustrative uneven version of the same
  letters, not a recording.

Usage:
    python3 illustrations/setting_up_a_station.py
"""

import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kit import BLUE, PURPLE, TEAL, YELLOW, arrow, card, halo  # noqa: E402
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d, common_defs, panel,  # noqa: E402
                     render_all, svg, text)

OUT = HERE.parent / "docs" / "images" / "setting_up_a_station"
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


# 1. The HF chain ----------------------------------------------------------------------------------------------
def hf_chain():
    w, h = 1000, 470
    parts = frame(w, h, "The HF station chain: one job per box, in this order")
    boxes = (("Transceiver", "makes the signal", GREY),
             ("Low-pass filter", "harmonics out", GREEN),
             ("SWR meter", "checks the match", BLUE),
             ("Antenna tuner", "makes the match", AMBER),
             ("Antenna switch", "picks the load", PURPLE))
    bw, gap, base = 108, 40, 250
    x = 40
    centres = []
    for k, (name, job, col) in enumerate(boxes):
        parts += box3d(x, base, bw, 34, 70, col)
        parts.append(label(x + bw / 2, base - 40, name, TEXT, 12, weight="bold"))
        parts.append(label(x + bw / 2, base + 26, job, MUTED, 11, italic=True))
        centres.append(x + bw / 2)
        if k < len(boxes) - 1:
            parts.append(arrow(x + bw + 28, base - 35, x + bw + gap - 4, base - 35, AMBER, wdt=2.5))
        x += bw + gap
    # three loads off the switch
    sx = x - gap + 26
    loads = (("Antenna A", "e.g. a 40 m dipole", 110, TEAL),
             ("Antenna B", "e.g. a 2 m vertical", 200, TEAL),
             ("Dummy load", "heat, not radiation", 290, RED))
    for name, sub, y, col in loads:
        parts.append(arrow(sx, base - 35, sx + 46, y - 6, PURPLE, wdt=2))
        parts.append(card(sx + 50, y - 30, 150, 46, col, 0.15))
        parts.append(text(sx + 125, y - 10, name, 12, TEXT, weight="bold"))
        parts.append(text(sx + 125, y + 7, sub, 10, MUTED, italic=True))
    # amplifier note
    parts.append(card(40, 330, 600, 104, YELLOW, 0.06, dash="6 4"))
    parts.append(text(56, 356, "With an external amplifier", 13, YELLOW, "start", weight="bold"))
    parts.append(text(56, 380, "Transceiver → amplifier → low-pass filter → SWR meter → tuner → switch.", 12, TEXT, "start"))
    parts.append(text(56, 402, "The filter moves to the amplifier's output: the last stage that can make", 12, TEXT, "start"))
    parts.append(text(56, 420, "harmonics is the one it has to follow.", 12, TEXT, "start"))
    parts.append(card(680, 330, 280, 104, GREEN, 0.06))
    parts.append(text(696, 356, "Why this order", 13, GREEN, "start", weight="bold"))
    parts.append(text(696, 380, "Filter first: a clean 50 Ω signal.", 11, TEXT, "start"))
    parts.append(text(696, 400, "Meter next: it reads the match", 11, TEXT, "start"))
    parts.append(text(696, 418, "the tuner is making.", 11, TEXT, "start"))
    return svg(w, h, "\n".join(parts),
               "The HF station chain, one job per box, in order. The transceiver makes the signal. The low-pass filter, "
               "connected as close as possible to the transceiver output, removes harmonics. The SWR meter, right after "
               "the filter, checks the match. The antenna tuner makes the match. The antenna switch selects antenna A, "
               "antenna B, or a dummy load, which turns the power into heat instead of radiating it. With an external "
               "amplifier the chain is transceiver, amplifier, low-pass filter, SWR meter, tuner, switch: the filter "
               "moves to the amplifier's output, because the last stage that can make harmonics is the one it has to "
               "follow.")


# 2. Speech processor --------------------------------------------------------------------------------------------
def _envelope():
    rng = random.Random(7)
    sylls = [(rng.uniform(0.04, 0.96), rng.uniform(0.012, 0.03), rng.uniform(0.15, 1.0)) for _ in range(16)]
    sylls.append((0.43, 0.02, 1.0))  # one loud syllable sets the peak
    n = 600
    env = []
    for i in range(n):
        t = i / (n - 1)
        e = sum(a * math.exp(-((t - c) / s) ** 2) for c, s, a in sylls)
        env.append(e)
    peak = max(env)
    raw = [e / peak for e in env]
    comp = [e ** 0.45 for e in raw]
    cpk = max(comp)
    comp = [e / cpk for e in comp]
    return raw, comp


def _avg_power(env):
    return sum(e * e for e in env) / len(env)


RAW, COMP = _envelope()
RAW_AVG, COMP_AVG = _avg_power(RAW), _avg_power(COMP)


def speech_processor():
    w, h = 900, 470
    parts = frame(w, h, "A speech processor raises the average, not the peak")
    rows = ((RAW, RAW_AVG, "Without processing", GREY, 84), (COMP, COMP_AVG, "With processing", AMBER, 264))
    gx0, gx1 = 70, 700
    for env, avg, name, col, top in rows:
        gh = 130
        base = top + gh
        parts.append(text(gx0, top - 6, name, 13, col, "start", weight="bold"))
        parts.append(f'<line x1="{gx0}" y1="{base}" x2="{gx1}" y2="{base}" stroke="{GREY}"/>')
        pts = [(gx0, base)] + [(gx0 + i / (len(env) - 1) * (gx1 - gx0), base - e * gh) for i, e in enumerate(env)] + [(gx1, base)]
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        parts.append(f'<polygon points="{d}" fill="{col}" fill-opacity="0.35" stroke="{col}" stroke-width="1.5"/>')
        parts.append(f'<line x1="{gx0}" y1="{top}" x2="{gx1}" y2="{top}" stroke="{RED}" stroke-dasharray="6 4" stroke-width="2"/>')
        parts.append(label(gx1 + 8, top + 4, "peak (PEP): same", RED, 11, "start", weight="bold"))
        ay = base - math.sqrt(avg) * gh
        parts.append(f'<line x1="{gx0}" y1="{ay:.1f}" x2="{gx1}" y2="{ay:.1f}" stroke="{GREEN}" stroke-width="2.5"/>')
        parts.append(label(gx1 + 8, ay + 4, f"average power ≈ {round(avg * 100)}% of peak", GREEN, 11, "start", weight="bold"))
    parts.append(text(w / 2, 440, "Illustrative envelope, not a measured voice. Quiet syllables are lifted toward the peak; the peak can't rise.",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               f"A speech processor raises the average power, not the peak. Two versions of the same illustrative voice "
               f"envelope with the same peak envelope power. Without processing, the average power is about "
               f"{round(RAW_AVG * 100)} percent of the peak. With processing, the quiet syllables are lifted toward the "
               f"peak and the average is about {round(COMP_AVG * 100)} percent. The peak can't rise.")


# 3. Keyer timing ------------------------------------------------------------------------------------------------
def _elements(letters):
    """ITU-R M.1677-1 timing in dot units: list of (start, length) for key-down."""
    code = {"C": "-.-.", "Q": "--.-"}
    t, out = 0, []
    for li, ch in enumerate(letters):
        for ei, sym in enumerate(code[ch]):
            ln = 1 if sym == "." else 3
            out.append((t, ln))
            t += ln
            if ei < len(code[ch]) - 1:
                t += 1
        if li < len(letters) - 1:
            t += 3
    return out, t


def keyer():
    w, h = 900, 400
    parts = frame(w, h, "An electronic keyer times the dits and dahs for you")
    els, total = _elements("CQ")
    gx0, gx1 = 70, 830
    unit = (gx1 - gx0) / total
    rng = random.Random(3)
    rows = (("Hand-sent on a straight key (illustrative)", GREY, 110, True),
            ("Keyer: dah = 3 dits, 1-dit gaps, 3 dits between letters", AMBER, 250, False))
    for name, col, y, uneven in rows:
        parts.append(text(gx0, y - 34, name, 13, col, "start", weight="bold"))
        parts.append(f'<line x1="{gx0}" y1="{y + 26}" x2="{gx1}" y2="{y + 26}" stroke="{GREY}"/>')
        drift = 0.0
        for s, ln in els:
            if uneven:
                a = s + drift + rng.uniform(-0.25, 0.35)
                l2 = ln * rng.uniform(0.7, 1.35)
                drift += rng.uniform(-0.15, 0.25)
            else:
                a, l2 = s, ln
            parts.append(f'<rect x="{gx0 + a * unit:.1f}" y="{y - 12}" width="{l2 * unit:.1f}" height="36" rx="3" '
                         f'fill="{col}" fill-opacity="0.85"/>')
    # tick marks for dot units under the keyer row
    for i in range(total + 1):
        x = gx0 + i * unit
        parts.append(f'<line x1="{x:.1f}" y1="280" x2="{x:.1f}" y2="{286 if i % 5 else 292}" stroke="{GREY}"/>')
    parts.append(text(gx0, 310, "one tick = one dit", 10, MUTED, "start", italic=True))
    c_end = els[3][0] + els[3][1]
    q_start = els[4][0]
    parts.append(text(gx0 + c_end / 2 * unit, 340, "C  (–·–·)", 12, TEXT))
    parts.append(text(gx0 + (q_start + total) / 2 * unit, 340, "Q  (––·–)", 12, TEXT))
    parts.append(text(w / 2, 372, "You squeeze the paddle; the keyer sends perfectly proportioned characters at the speed you set.",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "An electronic keyer times the dits and dahs for you. The letters C Q sent twice. Hand-sent on a straight "
               "key, an illustrative version, the elements vary in length and spacing. Sent by a keyer, every dah is "
               "three dits long, the gaps inside a letter are one dit, and the gap between letters is three dits, the "
               "proportions of ITU-R M.1677-1. You squeeze the paddle; the keyer sends perfectly proportioned "
               "characters at the speed you set.")


# 4. Noise blanker vs noise reduction --------------------------------------------------------------------------------
def noise_tools():
    w, h = 900, 470
    parts = frame(w, h, "Two receiver noise tools, for two kinds of noise")
    rng = random.Random(11)
    n = 420

    def trace(x0, y0, wd, vals, col):
        pts = [(x0 + i / (len(vals) - 1) * wd, y0 - v) for i, v in enumerate(vals)]
        parts.append(polyline(pts, col, 1.6))

    sig = [18 * math.sin(i / 9) * (0.6 + 0.4 * math.sin(i / 61)) for i in range(n)]
    pulses = {60, 61, 175, 176, 290, 291, 370}
    hiss = [rng.gauss(0, 9) for _ in range(n)]
    cols = ((40, "Noise blanker", "short, strong pulses: ignition, electric fences", BLUE),
            (470, "DSP noise reduction", "steady hiss and static", PURPLE))
    for x0, name, what, col in cols:
        parts.append(card(x0, 72, 390, 360, col, 0.05))
        parts.append(text(x0 + 16, 98, name, 14, col, "start", weight="bold"))
        parts.append(text(x0 + 16, 118, what, 11, MUTED, "start", italic=True))
    # blanker: before/after
    before = [s + (70 * (1 if i % 2 else -1) if i in pulses else 0) + rng.gauss(0, 2) for i, s in enumerate(sig)]
    after = [0 if i in pulses else v for i, v in enumerate(before)]
    parts.append(text(56, 229, "in", 11, MUTED, "start"))
    trace(80, 225, 340, before, GREY)
    parts.append(text(56, 369, "out", 11, MUTED, "start"))
    trace(80, 365, 340, after, BLUE)
    parts.append(text(235, 420, "Each pulse is recognised and the receiver is muted for it.", 11, TEXT))
    # NR: before/after
    nb = [s + hz for s, hz in zip(sig, hiss)]
    na = [s + hz * 0.25 for s, hz in zip(sig, hiss)]
    parts.append(text(486, 229, "in", 11, MUTED, "start"))
    trace(510, 225, 340, nb, GREY)
    parts.append(text(486, 369, "out", 11, MUTED, "start"))
    trace(510, 365, 340, na, PURPLE)
    parts.append(text(665, 420, "Noise is analysed and partly removed; some always remains.", 11, TEXT))
    parts.append(text(w / 2, 452, "Illustrative waveforms.", 10, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "Two receiver noise tools, for two kinds of noise. A noise blanker handles short, strong pulses such as "
               "ignition noise and electric fences: each pulse is recognised and the receiver is muted for it, so the "
               "output is the signal with gaps where the pulses were. DSP noise reduction handles steady hiss and static: "
               "it analyses the noise and signal and partly removes the noise; some always remains. Illustrative "
               "waveforms.")


FIGURES = {"hf_chain.svg": hf_chain, "speech_processor.svg": speech_processor, "keyer.svg": keyer,
           "noise_tools.svg": noise_tools}

if __name__ == "__main__":
    print(f"speech processor: raw avg {RAW_AVG:.3f}, processed avg {COMP_AVG:.3f} of peak power")
    render_all(FIGURES, OUT)
