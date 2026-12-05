#!/usr/bin/env python3
"""Figures for docs/emergencies_on_the_air.md.

Procedures follow the question bank's answers (B-002-008): MAYDAY spoken three
times for distress on voice, SOS on CW; distress comes before an emergency
message; a non-life-threatening call for help is "urgent"; on hearing distress,
acknowledge and find the location and help needed, or contact authorities and
keep listening. Regulatory basis: Radiocommunication Regulations s. 48 and ITU
RR No. 4.9 (see what_you_may_say.md).

Usage:
    python3 illustrations/emergencies_on_the_air.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "emergencies_on_the_air"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"


# 1. Priorities ----------------------------------------------------------------------------------------------------
def priorities():
    w, h = 900, 420
    parts = [common_defs()]
    cards = [("Distress", RED, "first, always", ["life in immediate danger", "voice: MAYDAY, three times", "CW: SOS", "any frequency, any means"]),
             ("Urgent / emergency", AMBER, "after distress", ["help needed, but no", "immediate risk to life:", "stranded, injured, lost", "relief and agency traffic"]),
             ("Routine", BLUE, "everything else", ["ordinary contacts", "and nets: give way", "to the two above", ""])]
    for k, (title, col, rank, lines) in enumerate(cards):
        x0 = 15 + k * 295
        cx = x0 + 140
        parts.append(panel(x0, 15, 280, h - 30))
        parts.append(text(cx, 50, title, 16, AMBER_LIGHT, weight="bold"))
        parts += box3d(cx - 45, 150, 90, 30, 70 - k * 20, col)
        parts += pill(cx, 182, rank, shade(col, -0.3), size=12, h=26, wpx=170)
        for j, ln in enumerate(lines):
            parts.append(text(cx, 236 + j * 24, ln, 12, TEXT if j else MUTED))
    return svg(w, h, "\n".join(parts), "Three levels of priority. Distress comes first, always: a life in immediate danger, signalled MAYDAY three times on voice or SOS on CW, on any frequency by any means. Urgent or emergency traffic comes after distress: help is needed but there's no immediate risk to life, such as being stranded, injured or lost, and relief and agency traffic. Routine traffic, ordinary contacts and nets, gives way to both.")


# 2. Hearing a distress call ------------------------------------------------------------------------------------------
def hearing():
    w, h = 900, 440
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "If you hear a distress call", 16, AMBER_LIGHT, weight="bold"))
    parts += box3d(330, 140, 240, 30, 44, RED)
    parts.append(text(450, 114, "MAYDAY or SOS heard", 14, "#ffffff", weight="bold"))
    parts.append(f'<path d="M 400 160 L 230 230" stroke="{MUTED}" stroke-width="2.5"/>')
    parts.append(f'<path d="M 500 160 L 670 230" stroke="{MUTED}" stroke-width="2.5"/>')
    parts.append(text(290, 190, "you can help", 12, GREEN, "end", weight="bold"))
    parts.append(text(610, 190, "you can't help directly", 12, AMBER, "start", weight="bold"))
    parts += box3d(90, 290, 280, 30, 44, GREEN)
    parts.append(text(230, 264, "stop your own contact", 13, "#ffffff", weight="bold"))
    for j, ln in enumerate(["acknowledge the station in distress", "get its location", "find out what help it needs", "relay to authorities as needed"]):
        parts.append(text(230, 330 + j * 22, ln, 12, TEXT))
    parts += box3d(530, 290, 280, 30, 44, AMBER)
    parts.append(text(670, 264, "contact the authorities", 13, "#ffffff", weight="bold"))
    for j, ln in enumerate(["keep listening: maintain watch", "in case you're needed", "stay off the frequency", "unless you can add something"]):
        parts.append(text(670, 330 + j * 22, ln, 12, TEXT))
    return svg(w, h, "\n".join(parts), "A decision tree for hearing a distress call, MAYDAY or SOS. If you can help: stop your own contact, acknowledge the station in distress, get its location, find out what help it needs, and relay to authorities as needed. If you can't help directly: contact the authorities and keep listening, maintaining watch in case you're needed, staying off the frequency unless you can add something.")


# 3. Ready without the grid --------------------------------------------------------------------------------------------
def ready():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A station ready to work when the power is out", 16, AMBER_LIGHT, weight="bold"))
    items = [("handheld", BLUE, 70, "VHF/UHF, local"), ("spare batteries", GREEN, 50, "charged, rotated"),
             ("12 V battery", AMBER, 60, "runs a mobile rig"), ("dipole or vertical", PURPLE, 90, "portable HF antenna"),
             ("charging", TEAL, 45, "solar or generator")]
    for k, (lab, col, hh, sub) in enumerate(items):
        x = 70 + k * 160
        parts += box3d(x, 280, 100, 34, hh, col)
        parts.append(text(x + 50, 280 - hh - 18, lab, 13, AMBER_LIGHT, weight="bold"))
        parts.append(text(x + 50, 306, sub, 11, MUTED, italic=True))
    parts.append(text(w / 2, 360, "Plan for no commercial AC power: the batteries matter as much as the radio.", 12, TEXT))
    return svg(w, h, "\n".join(parts), "Five items for a station that works when the power is out: a VHF/UHF handheld for local work; spare batteries, charged and rotated; a 12 volt battery to run a mobile rig; a portable HF dipole or vertical; and a way to charge, by solar panel or generator. Plan for no commercial AC power: the batteries matter as much as the radio.")


FIGURES = {"priorities.svg": priorities, "hearing.svg": hearing, "ready.svg": ready}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
