#!/usr/bin/env python3
"""Figures for docs/morse_and_q_codes.md.

Source: Recommendation ITU-R M.1677-1, International Morse code (2004-2009),
saved at .cache/src/itu/m1677.txt: section 2, "A dash is equal to three dots",
one dot between signals of a letter, three between letters, seven between
words; letter codes C -.-., Q --.-, D -.., E .; K (-.-) the invitation to
transmit. Q-code meanings follow the question bank. Call signs are format
examples.

Usage:
    python3 illustrations/morse_and_q_codes.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "morse_and_q_codes"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"
CODE = {"C": "-.-.", "Q": "--.-", "D": "-..", "E": "."}


# 1. Timing ------------------------------------------------------------------------------------------------------------
def timing():
    w, h = 900, 380
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "\"CQ DE\" in Morse, drawn to time: everything is measured in dots", 16, AMBER_LIGHT, weight="bold"))
    unit = 12.5
    x = 60
    y = 170
    words = ["CQ", "DE"]
    for wi, word in enumerate(words):
        for li, letter in enumerate(word):
            x0 = x
            for si, sym in enumerate(CODE[letter]):
                n = 3 if sym == "-" else 1
                parts += box3d(x, y, n * unit, 10, 26, AMBER if sym == "-" else BLUE, shadow=False)
                x += n * unit
                if si < len(CODE[letter]) - 1:
                    x += unit
            parts.append(text((x0 + x) / 2, y + 30, letter, 14, TEXT, weight="bold"))
            if li < len(word) - 1:
                parts.append(f'<path d="M {x} {y + 48} L {x + 3 * unit} {y + 48}" stroke="{GREEN}" stroke-width="2"/>')
                parts.append(text(x + 1.5 * unit, y + 66, "3", 11, GREEN, weight="bold"))
                x += 3 * unit
        if wi < len(words) - 1:
            parts.append(f'<path d="M {x} {y + 48} L {x + 7 * unit} {y + 48}" stroke="{RED}" stroke-width="2"/>')
            parts.append(text(x + 3.5 * unit, y + 66, "7", 11, RED, weight="bold"))
            x += 7 * unit
    parts += pill(175, 300, "dot = 1 unit", BLUE, size=12, h=26, wpx=130)
    parts += pill(330, 300, "dash = 3", AMBER, size=12, h=26, wpx=110)
    parts += pill(490, 300, "between letters = 3", GREEN, size=12, h=26, wpx=170)
    parts += pill(680, 300, "between words = 7", RED, size=12, h=26, wpx=170)
    parts.append(text(w / 2, 345, "Spaces between the dots and dashes of one letter: 1 unit. Recommendation ITU-R M.1677-1, section 2.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "The letters CQ and DE in Morse code, drawn to time. C is dash dot dash dot, Q dash dash dot dash, D dash dot dot, E dot. A dot is one unit, a dash three; the space between the parts of one letter is one unit, between letters three, and between words seven, as Recommendation ITU-R M.1677-1 section 2 sets out.")


# 2. A CW contact -------------------------------------------------------------------------------------------------
def cw_contact():
    w, h = 900, 420
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Calling and answering CQ in Morse (call signs are format examples)", 16, AMBER_LIGHT, weight="bold"))
    rows = [("you", "CQ CQ CQ DE VA1XYZ VA1XYZ VA1XYZ K", AMBER, "\"CQ\" three times, DE, your call three times, K: go ahead"),
            ("them", "VA1XYZ VA1XYZ DE VE9ABC VE9ABC K", BLUE, "your call twice, DE, theirs twice, K"),
            ("you", "VE9ABC DE VA1XYZ R TNX UR RST 579 ... K", AMBER, "R: all received; then the report"),
            ("them", "... 73 VA1XYZ DE VE9ABC", BLUE, "73: best regards")]
    y = 100
    for who, words, col, note in rows:
        parts.append(f'<rect x="60" y="{y}" width="{len(words) * 11 + 40}" height="44" rx="10" fill="{shade(col, -0.55)}" stroke="{col}" stroke-width="2"/>')
        parts.append(f'<text x="80" y="{y + 28}" font-family="monospace" font-size="15" font-weight="bold" fill="#ffffff">{words}</text>')
        parts.append(text(len(words) * 11 + 120, y + 27, note, 11, MUTED, "start", italic=True))
        y += 72
    parts.append(text(w / 2, 398, "Send CQ at a speed you can reliably receive: the reply will come back at the same speed.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A CW contact with format-example call signs. You send CQ three times, DE, your call sign three times, and K, meaning go ahead. The other station answers with your call twice, DE, their call twice, and K. You reply with their call, DE, yours, R for all received, thanks and an RST report of 579, then K. They close with 73, best regards. Send CQ at a speed you can reliably receive, since the reply will come back at the same speed.")


# 3. Q-codes and abbreviations --------------------------------------------------------------------------------------
def qcodes():
    w, h = 900, 500
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Q-codes and abbreviations on the Basic exam", 16, AMBER_LIGHT, weight="bold"))
    items = [("QRL?", "Is the frequency in use?", TEAL), ("QRM", "I'm being interfered with", RED), ("QRN", "I'm troubled by static", RED),
             ("QRS", "Send more slowly", BLUE), ("QRX", "I will call you again", BLUE), ("QRZ?", "Who is calling me?", TEAL),
             ("QSB", "Your signal is fading", PURPLE), ("QSY", "Change frequency", PURPLE), ("QTH", "My location is ...", PURPLE),
             ("CQ", "Calling any station", AMBER), ("DE", "From", AMBER), ("K", "Any station, please reply", AMBER),
             ("R", "All received", GREEN), ("DX", "Distant station", GREEN), ("73", "Best regards", GREEN)]
    for i, (code, meaning, col) in enumerate(items):
        cx = 60 + (i % 3) * 275
        cy = 100 + (i // 3) * 74
        parts += box3d(cx, cy + 40, 80, 14, 34, col, shadow=False)
        parts.append(text(cx + 40, cy + 22, code, 16, "#ffffff", weight="bold"))
        parts.append(text(cx + 100, cy + 22, meaning, 12, TEXT, "start"))
    parts.append(text(w / 2, 480, "A Q-code with a question mark asks; without one, it states. QRS? = \"Shall I send more slowly?\"", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "Fifteen codes from the Basic exam. Q-codes: QRL?, is the frequency in use; QRM, I'm being interfered with; QRN, I'm troubled by static; QRS, send more slowly; QRX, I will call you again; QRZ?, who is calling me; QSB, your signal is fading; QSY, change frequency; QTH, my location is. Abbreviations: CQ, calling any station; DE, from; K, any station please reply; R, all received; DX, distant station; 73, best regards. A Q-code with a question mark asks; without one, it states.")


# 4. Full break-in -------------------------------------------------------------------------------------------------------
def qsk():
    w, h = 900, 340
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Full break-in (QSK): listening between your own dots and dashes", 16, AMBER_LIGHT, weight="bold"))
    unit = 22
    x, y = 80, 170
    for sym in "-.-." + " " + "--.-":
        if sym == " ":
            x += 3 * unit
            continue
        n = 3 if sym == "-" else 1
        parts.append(f'<rect x="{x}" y="{y - 40}" width="{n * unit}" height="40" fill="{AMBER}"/>')
        x += n * unit
        parts.append(f'<rect x="{x}" y="{y + 10}" width="{unit}" height="30" fill="{GREEN}" opacity="0.8"/>')
        x += unit
    parts.append(text(70, y - 14, "transmit", 12, AMBER, "end", weight="bold"))
    parts.append(text(70, y + 30, "receive", 12, GREEN, "end", weight="bold"))
    parts.append(text(w / 2, 280, "The radio switches to receive in every gap, so another station can break in mid-sentence.", 12, TEXT))
    return svg(w, h, "\n".join(parts), "Full break-in CW, also called QSK. While sending, the transmitter keys each dot and dash, and the radio switches back to receive in every gap between them, so incoming signals are heard between your own dots and dashes and another station can break in mid-sentence.")


FIGURES = {"timing.svg": timing, "cw_contact.svg": cw_contact, "qcodes.svg": qcodes, "qsk.svg": qsk}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
