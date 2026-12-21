#!/usr/bin/env python3
"""Figures for docs/shack_safety.md.

Computed values (2026-12-08):
- Current through the body, I = V / R, at NIOSH's skin resistances as quoted on
  exploring_electronics (what_is_electricity.md): dry about 100,000 ohms, wet as low
  as 1,000 ohms. Thresholds from the NIOSH table on exploring_electronics
  (current.md): 16 mA let-go, 20 mA breathing muscles paralyzed
  (fatal if the current isn't stopped), 100 mA ventricular fibrillation. NIOSH's
  figures are for 60 Hz AC.
  12 V wet: 12 mA. 30 V wet: 30 mA. 120 V wet: 120 mA. 240 V wet: 240 mA.
- Rescue order: CCOHS OSH Answers, Welding - Electrical Safety, "What should I do in
  case of electric shock?" (cached .cache/src/ccohs_welding_elec.html, 2026-12-08).

Usage:
    python3 illustrations/shack_safety.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kit import BLUE, PURPLE, TEAL, YELLOW, arrow, card, halo  # noqa: E402
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d, common_defs, panel,  # noqa: E402
                     render_all, svg, text)

OUT = HERE.parent / "docs" / "images" / "shack_safety"
GREY = "#718096"

DRY, WET = 100_000, 1_000           # ohms (NIOSH, via exploring_electronics)
LET_GO, FATAL, FIB = 16, 20, 100    # mA (NIOSH, via exploring_electronics)
VOLTS = (12, 30, 120, 240)


def ma(v, r):
    return v / r * 1000


def frame(w, h, title):
    return [common_defs(), panel(15, 15, w - 30, h - 30), text(w / 2, 48, title, 16, AMBER_LIGHT, weight="bold")]


def label(x, y, s, col, size=11, anchor="middle", **kw):
    return halo(text(x, y, s, size, col, anchor, **kw))


# 1. Body current ------------------------------------------------------------------------------------------------
def body_current():
    w, h = 900, 500
    parts = frame(w, h, "Why about 30 V is where danger starts: current through wet skin")
    gx0, gx1, gy0, gy1 = 110, 700, 90, 410
    lo, hi = 0.1, 1000.0  # mA, log axis

    def yv(m):
        m = min(max(m, lo), hi)
        return gy1 - (math.log10(m) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (gy1 - gy0)

    parts.append(f'<line x1="{gx0}" y1="{gy1}" x2="{gx1}" y2="{gy1}" stroke="{GREY}"/>')
    parts.append(f'<line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="{gy1}" stroke="{GREY}"/>')
    for m in (0.1, 1, 10, 100, 1000):
        parts.append(text(gx0 - 8, yv(m) + 4, f"{m:g} mA", 10, MUTED, "end"))
        parts.append(f'<line x1="{gx0}" y1="{yv(m):.1f}" x2="{gx1}" y2="{yv(m):.1f}" stroke="{GREY}" stroke-opacity="0.25"/>')
    for m, name, col in ((LET_GO, "16 mA: can't let go", YELLOW), (FATAL, "20 mA: breathing stops", RED),
                         (FIB, "100 mA: heart fibrillates", RED)):
        dy = 12 if m == LET_GO else (-4 if m == FATAL else -4)
        parts.append(f'<line x1="{gx0}" y1="{yv(m):.1f}" x2="{gx1}" y2="{yv(m):.1f}" stroke="{col}" stroke-dasharray="6 4" stroke-width="2"/>')
        parts.append(label(gx1 + 8, yv(m) + dy, name, col, 11, "start", weight="bold"))
    slot = (gx1 - gx0) / len(VOLTS)
    for k, v in enumerate(VOLTS):
        cx = gx0 + slot * (k + 0.5)
        for j, (r, col, nm) in enumerate(((DRY, BLUE, "dry"), (WET, PURPLE, "wet"))):
            m = ma(v, r)
            bx = cx - 34 + j * 38
            parts.append(f'<rect x="{bx:.1f}" y="{yv(m):.1f}" width="30" height="{gy1 - yv(m):.1f}" rx="3" '
                         f'fill="{col}" fill-opacity="0.8"/>')
            parts.append(label(bx + 15, yv(m) - 6, f"{m:g}", TEXT, 10, weight="bold"))
        parts.append(text(cx, gy1 + 20, f"{v} V", 13, AMBER_LIGHT if v == 30 else TEXT, weight="bold"))
    parts.append(card(gx0, 440, 18, 14, BLUE, 0.8, rx=3))
    parts.append(text(gx0 + 26, 452, "dry skin, about 100,000 Ω", 11, TEXT, "start"))
    parts.append(card(gx0 + 230, 440, 18, 14, PURPLE, 0.8, rx=3))
    parts.append(text(gx0 + 256, 452, "wet skin, as low as 1,000 Ω", 11, TEXT, "start"))
    parts.append(text(w / 2, 480, "I = V ÷ R. Resistances and thresholds: NIOSH, as quoted on Exploring Electronics.", 10, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "Why about 30 volts is where danger starts: current through the body, I equals V divided by R, on a "
               "log scale. Through dry skin of about 100,000 ohms, 12 volts drives 0.12 milliamps, 30 volts 0.3, 120 "
               "volts 1.2 and 240 volts 2.4. Through wet skin of about 1,000 ohms, 12 volts drives 12 milliamps, below "
               "the 16 milliamp let-go limit; 30 volts drives 30 milliamps, above the 20 milliamps that can paralyze breathing; "
               "120 volts drives 120 and 240 volts 240 milliamps, above the 100 milliamp fibrillation threshold. "
               "Resistances and thresholds from NIOSH, as quoted on Exploring Electronics.")


# 2. Securing the station ----------------------------------------------------------------------------------------
def security():
    w, h = 900, 420
    parts = frame(w, h, "Keeping the station yours: take away the way to transmit")
    for x0, name, col in ((40, "At home: a key-operated switch", AMBER), (470, "In the car: take the microphone", BLUE)):
        parts.append(card(x0, 72, 390, 290, col, 0.05))
        parts.append(text(x0 + 195, 98, name, 14, col, weight="bold"))
    # home: outlet -> key switch -> power bar -> radio + supply
    parts += box3d(70, 250, 70, 20, 60, GREY)
    parts.append(label(105, 270, "wall outlet", MUTED, 10, italic=True))
    parts.append(arrow(150, 220, 188, 220, AMBER, wdt=2.5))
    parts += box3d(194, 250, 74, 20, 70, AMBER)
    parts.append(f'<circle cx="231" cy="208" r="11" fill="#1a202c" stroke="{AMBER_LIGHT}" stroke-width="2"/>')
    parts.append(f'<rect x="229" y="200" width="4" height="12" rx="1" fill="{AMBER_LIGHT}"/>')
    parts.append(label(231, 270, "key switch", AMBER_LIGHT, 11, weight="bold"))
    parts.append(arrow(278, 220, 316, 220, AMBER, wdt=2.5))
    parts += box3d(322, 250, 84, 24, 56, "#4a5568")
    parts.append(label(364, 270, "supply + radio", MUTED, 10, italic=True))
    parts.append(text(235, 310, "Key out: the whole station is dead,", 12, TEXT))
    parts.append(text(235, 328, "supply, transceiver, amplifier and all.", 12, TEXT))
    # car: radio head + mic hanging, mic in pocket
    parts += box3d(520, 230, 150, 30, 46, "#4a5568")
    parts.append(label(595, 250, "mobile transceiver", MUTED, 10, italic=True))
    parts.append(f'<path d="M680,205 C720,205 730,170 760,160" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="5 5"/>')
    parts.append(f'<rect x="752" y="130" width="34" height="56" rx="12" fill="{BLUE}" fill-opacity="0.85"/>')
    parts.append(label(769, 204, "microphone,", BLUE, 11, weight="bold"))
    parts.append(label(769, 220, "in your pocket", BLUE, 11, weight="bold"))
    parts.append(text(665, 310, "No microphone: nobody can talk", 12, TEXT))
    parts.append(text(665, 328, "on it while the car is parked.", 12, TEXT))
    parts.append(text(w / 2, 390, "Someone without a certificate may operate only with a qualified person present and supervising.",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "Keeping the station yours: take away the way to transmit. At home, a key-operated switch in the main "
               "power line: with the key out, the whole station is dead, supply, transceiver, amplifier and all. In the "
               "car, take the microphone with you: with no microphone, nobody can talk on the radio while the car is "
               "parked. Someone without a certificate may operate only with a qualified person present and "
               "supervising.")


# 3. Interlock and stored charge ---------------------------------------------------------------------------------
def interlock():
    w, h = 900, 430
    parts = frame(w, h, "Inside a high-voltage supply: the interlock and the charge it can't remove")
    # cabinet
    parts.append(card(60, 80, 470, 300, GREY, 0.08))
    parts.append(text(295, 104, "High-voltage power supply cabinet", 13, TEXT, weight="bold"))
    # door + switch
    parts.append(f'<rect x="60" y="120" width="14" height="230" fill="{AMBER}" fill-opacity="0.7"/>')
    parts.append(label(110, 372, "cover", AMBER_LIGHT, 11, weight="bold"))
    parts += box3d(96, 200, 64, 18, 40, RED)
    parts.append(label(128, 224, "interlock", RED, 11, weight="bold"))
    parts.append(label(128, 240, "switch", RED, 11, weight="bold"))
    parts.append(arrow(168, 180, 214, 180, RED, wdt=2.5))
    parts += box3d(220, 210, 90, 22, 60, "#4a5568")
    parts.append(label(265, 232, "transformer,", MUTED, 10, italic=True))
    parts.append(label(265, 246, "rectifier", MUTED, 10, italic=True))
    parts.append(arrow(318, 180, 362, 180, AMBER, wdt=2.5))
    # capacitor bank
    for k in range(3):
        cx = 380 + k * 44
        parts.append(f'<rect x="{cx}" y="140" width="34" height="70" rx="6" fill="{PURPLE}" fill-opacity="0.8"/>')
    parts.append(label(446, 232, "filter capacitors", PURPLE, 11, weight="bold"))
    parts.append(label(446, 248, "store the high voltage", PURPLE, 10, italic=True))
    parts.append(f'<rect x="392" y="280" width="100" height="22" rx="4" fill="{TEAL}" fill-opacity="0.8"/>')
    parts.append(label(442, 318, "bleeder resistor", TEAL, 11, weight="bold"))
    parts.append(label(442, 334, "drains them, slowly", TEAL, 10, italic=True))
    parts.append(f'<line x1="442" y1="210" x2="442" y2="280" stroke="{TEAL}" stroke-width="2" stroke-dasharray="4 3"/>')
    # right side explanation
    rows = (("Cover opened", "the interlock cuts the mains to the supply", RED),
            ("But the capacitors", "still hold their charge for minutes to days", PURPLE),
            ("So, before you touch", "unplug, wait, discharge, then measure 0 V", GREEN))
    for k, (t1, t2, col) in enumerate(rows):
        y = 110 + k * 92
        parts.append(card(560, y, 300, 74, col, 0.1))
        parts.append(text(576, y + 28, t1, 13, col, "start", weight="bold"))
        parts.append(text(576, y + 52, t2, 11, TEXT, "start"))
    return svg(w, h, "\n".join(parts),
               "Inside a high-voltage power supply cabinet: the interlock and the charge it can't remove. An interlock "
               "switch on the cover cuts the mains to the transformer and rectifier when the cover is opened. But the "
               "filter capacitors that store the high voltage still hold their charge for minutes to days; a bleeder "
               "resistor drains them, slowly, if it's working. So before you touch anything: unplug, wait, discharge, "
               "then measure 0 volts.")


# 4. Rescue order ------------------------------------------------------------------------------------------------
def rescue():
    w, h = 900, 440
    parts = frame(w, h, "Someone is in contact with a live circuit: the order matters")
    steps = (("1", "Call for help", "911: medical help immediately", BLUE),
             ("2", "Don't touch them", "with bare hands while they're still in contact", RED),
             ("3", "Cut the power", "at the breaker panel, or unplug: switching off isn't enough", AMBER),
             ("4", "First aid", "CPR only if you're trained", GREEN))
    x = 40
    for k, (n, t1, t2, col) in enumerate(steps):
        parts.append(card(x, 90, 186, 170, col, 0.12))
        parts.append(f'<circle cx="{x + 93}" cy="128" r="22" fill="{col}" fill-opacity="0.9"/>')
        parts.append(text(x + 93, 136, n, 20, "#1a202c", weight="bold"))
        parts.append(text(x + 93, 184, t1, 14, TEXT, weight="bold"))
        words, line, lines = t2.split(), "", []
        for wd in words:
            if len(line) + len(wd) > 26:
                lines.append(line)
                line = wd
            else:
                line = (line + " " + wd).strip()
        lines.append(line)
        for j, ln in enumerate(lines):
            parts.append(text(x + 93, 208 + j * 16, ln, 11, MUTED))
        if k < 3:
            parts.append(arrow(x + 188, 175, x + 208, 175, AMBER, wdt=2.5))
        x += 212
    parts.append(card(40, 290, 820, 110, YELLOW, 0.06, dash="6 4"))
    parts.append(text(60, 318, "If the power can't be turned off", 13, YELLOW, "start", weight="bold"))
    parts.append(text(60, 344, "Insulate yourself first: dry gloves or cloth on your hands, dry wood or cardboard underfoot.", 12, TEXT, "start"))
    parts.append(text(60, 366, "Push the person or the wire away with something dry and non-conducting, such as a wooden broom.", 12, TEXT, "start"))
    parts.append(text(60, 388, "Steps 1 and 3 can happen together if someone else is there: one calls, one cuts the power.", 11, MUTED, "start", italic=True))
    return svg(w, h, "\n".join(parts),
               "Someone is in contact with a live circuit: the order matters. One: call 911 for medical help immediately. "
               "Two: don't touch them with bare hands while they're still in contact. Three: cut the power at the "
               "breaker panel, or unplug the equipment; switching it off isn't enough. Four: first aid, and "
               "CPR only if you're trained. If the power can't be turned off, insulate yourself first, with dry gloves or cloth on "
               "your hands and dry wood or cardboard underfoot, and push the person or the wire away with something dry "
               "and non-conducting, such as a wooden broom. Steps one and three can happen together if someone else "
               "is there.")


FIGURES = {"body_current.svg": body_current, "security.svg": security, "interlock.svg": interlock,
           "rescue.svg": rescue}

if __name__ == "__main__":
    for v in VOLTS:
        print(f"{v} V: dry {ma(v, DRY):g} mA, wet {ma(v, WET):g} mA")
    render_all(FIGURES, OUT)
