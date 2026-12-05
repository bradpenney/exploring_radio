#!/usr/bin/env python3
"""Figures for docs/making_a_voice_contact.md.

Sources (fetched 2026-10-12):
- ITU phonetic alphabet: ITU Radio Regulations Appendix 14 (spellings Alfa,
  Juliett).
- RST scale: ARRL Quick Reference Operating Aids, as reproduced at
  acsu.buffalo.edu/~maxwell/RSTInfo.html (R 1-5, S 1-9, T 1-9, T for CW only).
- Separation: about 3 kHz between SSB signals, 150-500 Hz for CW, and 3-5 kHz
  off a net to tune up (the question bank's answers).
Call signs shown are format examples, not real stations.

Usage:
    python3 illustrations/making_a_voice_contact.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, box3d,  # noqa: E402
                     common_defs, panel, pill, render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "making_a_voice_contact"
BLUE = "#4299e1"
PURPLE = "#9f7aea"
TEAL = "#38b2ac"
WORDS = ["Alfa", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel", "India", "Juliett", "Kilo", "Lima", "Mike",
         "November", "Oscar", "Papa", "Quebec", "Romeo", "Sierra", "Tango", "Uniform", "Victor", "Whiskey", "X-ray", "Yankee", "Zulu"]


# 1. The phonetic alphabet --------------------------------------------------------------------------------------------
def phonetic():
    w, h = 900, 470
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "The ITU phonetic alphabet", 16, AMBER_LIGHT, weight="bold"))
    for i, word in enumerate(WORDS):
        col, row = i % 7, i // 7
        x = 50 + col * 118
        y = 120 + row * 78
        c = AMBER if word in ("Victor", "Alfa", "X-ray", "Yankee", "Zulu") else "#4a5568"
        parts += box3d(x, y, 92, 18, 40, c, shadow=False)
        parts.append(text(x + 46, y - 20, f"{word[0]}  {word}", 13, "#ffffff", weight="bold"))
    parts.append(text(w / 2, 445, "VA1XYZ (a format example): Victor Alfa One X-ray Yankee Zulu", 13, AMBER_LIGHT, weight="bold"))
    return svg(w, h, "\n".join(parts), "The ITU phonetic alphabet as 26 tiles: Alfa, Bravo, Charlie, Delta, Echo, Foxtrot, Golf, Hotel, India, Juliett, Kilo, Lima, Mike, November, Oscar, Papa, Quebec, Romeo, Sierra, Tango, Uniform, Victor, Whiskey, X-ray, Yankee, Zulu. The format example VA1XYZ is spoken Victor Alfa One X-ray Yankee Zulu.")


# 2. A contact, in words ------------------------------------------------------------------------------------------
def contact():
    w, h = 900, 520
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "A voice contact on HF, in order (call signs are format examples)", 16, AMBER_LIGHT, weight="bold"))
    lines = [("listen", "Listen first. Then: \"Is this frequency in use? This is VA1XYZ.\"", MUTED, 60),
             ("you", "\"CQ CQ CQ, this is VA1XYZ VA1XYZ VA1XYZ, Victor Alfa One X-ray Yankee Zulu, calling CQ.\"", AMBER, 60),
             ("them", "\"VA1XYZ, this is VE9ABC.\"", BLUE, 480),
             ("you", "\"VE9ABC, this is VA1XYZ. You're 5 7 here. Name is ..., in Halifax.\"", AMBER, 60),
             ("them", "\"VA1XYZ, this is VE9ABC. You're 5 9 plus 10. Thanks for the contact.\"", BLUE, 260),
             ("you", "\"73, VE9ABC, this is VA1XYZ, clear.\"", AMBER, 60)]
    y = 100
    for who, words, col, x in lines:
        wpx = min(len(words) * 6.6 + 30, 760)
        x = min(x, 860 - wpx)
        parts.append(f'<rect x="{x}" y="{y}" width="{wpx:.0f}" height="46" rx="14" fill="{shade(col, -0.55)}" stroke="{col}" stroke-width="2"/>')
        parts.append(text(x + 14, y + 29, words, 12, "#ffffff", "start"))
        y += 64
    parts.append(text(w / 2, 495, "Their call, \"this is\", your call. Calling CQ: three by three. Answering: their call once, then yours.", 12, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A voice contact on HF in six steps, with format-example call signs. Listen first, then ask whether the frequency is in use. Call CQ three times, then 'this is', then your call sign three times, once phonetically. The other station answers with your call sign once, 'this is', and theirs. You reply with their call, yours, a signal report of 5 7, your name and location. They reply with a report of 5 9 plus 10. You close with 73 and 'clear'.")


# 3. RST ------------------------------------------------------------------------------------------------------------------
def rst():
    w, h = 900, 440
    parts = [common_defs()]
    cols = [("R: readability", "1 to 5", AMBER, ["1 unreadable", "2 barely readable", "3 considerable difficulty", "4 practically no difficulty", "5 perfectly readable"]),
            ("S: strength", "1 to 9", BLUE, ["1 barely perceptible", "3 weak", "5 fairly good", "7 moderately strong", "9 extremely strong"]),
            ("T: tone (CW only)", "1 to 9", GREEN, ["1 very rough, broad", "5 strong ripple", "", "", "9 perfect tone"])]
    for k, (title, rng, col, items) in enumerate(cols):
        x0 = 15 + k * 295
        cx = x0 + 140
        parts.append(panel(x0, 15, 280, 330))
        parts.append(text(cx, 50, title, 15, AMBER_LIGHT, weight="bold"))
        parts.append(text(cx, 70, rng, 12, MUTED, italic=True))
        for j, it in enumerate(items):
            if not it:
                continue
            yy = 290 - j * 46
            bw = 16 + j * 16
            parts.append(f'<rect x="{x0 + 22}" y="{yy - 24}" width="{bw}" height="30" rx="4" fill="{shade(col, -0.5 + j * 0.12)}"/>')
            parts.append(text(x0 + 30 + bw, yy - 4, it, 11, TEXT, "start"))
    parts += pill(225, 385, "voice: \"5 7\" = perfectly readable, moderately strong", AMBER, size=12, h=30, wpx=420)
    parts += pill(675, 385, "CW: \"599\" = perfect, extremely strong, perfect tone", GREEN, size=12, h=30, wpx=420)
    return svg(w, h, "\n".join(parts), "The RST signal report. R, readability, from 1 to 5: 1 unreadable, 2 barely readable, 3 readable with considerable difficulty, 4 with practically no difficulty, 5 perfectly readable. S, strength, from 1 to 9: 1 barely perceptible, 3 weak, 5 fairly good, 7 moderately strong, 9 extremely strong. T, tone, for CW only, from 1 to 9: 1 very rough and broad, 5 strong ripple, 9 perfect tone. On voice, 5 7 means perfectly readable and moderately strong; on CW, 599 means perfectly readable, extremely strong, and a perfect tone.")


# 4. Spacing on a busy band ---------------------------------------------------------------------------------------------
def spacing():
    w, h = 900, 400
    parts = [common_defs(), panel(15, 15, w - 30, h - 30)]
    parts.append(text(w / 2, 48, "Leaving room: how far to stay from a contact in progress", 16, AMBER_LIGHT, weight="bold"))
    L, R, base = 80, 830, 270

    def X(khz):
        return L + khz / 12.0 * (R - L)

    parts.append(f'<line x1="{L}" y1="{base}" x2="{R}" y2="{base}" stroke="{MUTED}" stroke-width="2"/>')
    parts += box3d(X(0.3), base, X(2.7) - X(0.3), 16, 70, PURPLE, shadow=False)
    parts.append(text((X(0.3) + X(2.7)) / 2 + 8, base - 80, "net in progress", 12, PURPLE, weight="bold"))
    parts.append(f'<path d="M {X(0)} {base + 20} L {X(3)} {base + 20}" stroke="{AMBER}" stroke-width="2"/>')
    parts.append(text(X(1.5), base + 40, "next SSB signal: at least ≈ 3 kHz away", 12, AMBER, weight="bold"))
    parts.append(f'<rect x="{X(4.0):.1f}" y="{base - 60}" width="{X(4.4) - X(4.0):.1f}" height="60" fill="{TEAL}"/>')
    parts.append(text(X(4.2), base - 70, "tune-up", 12, TEAL, weight="bold"))
    parts.append(f'<path d="M {X(0)} {base + 66} L {X(4.2)} {base + 66}" stroke="{TEAL}" stroke-width="2" stroke-dasharray="5 4"/>')
    parts.append(text(X(2.6), base + 86, "3–5 kHz off the net, or into a dummy load", 11, TEAL))
    for k, xx in enumerate((10.0, 10.5)):
        parts.append(f'<rect x="{X(xx):.1f}" y="{base - 40}" width="6" height="40" fill="{GREEN}"/>')
    parts.append(f'<path d="M {X(10.0) + 3:.1f} {base + 20} L {X(10.5) + 3:.1f} {base + 20}" stroke="{GREEN}" stroke-width="2"/>')
    parts.append(text(X(10.25), base + 40, "CW: 150–500 Hz", 12, GREEN, weight="bold"))
    parts.append(text(w / 2, 375, "Spacing as the question bank gives it. Before any of it: listen, and ask if the frequency is in use.", 11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts), "A stretch of band about 12 kilohertz wide. The next SSB signal should be at least about 3 kilohertz from a net in progress, and tuning up should be done 3 to 5 kilohertz away from it, or into a dummy load. Two CW signals need only 150 to 500 hertz between them. Before any of it, listen, and ask if the frequency is in use.")


FIGURES = {"phonetic.svg": phonetic, "contact.svg": contact, "rst.svg": rst, "spacing.svg": spacing}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
