#!/usr/bin/env python3
"""Figures for docs/curing_interference.md.

Computed values (2026-12-07):
- Filter shapes: Butterworth magnitude, |H|^2 = 1 / (1 + x^(2n)), n = 5, with
  x = f/fc (low-pass), fc/f (high-pass), Q(f/f0 - f0/f) (band-pass, Q = 3) and its
  reciprocal (band-reject, Q = 1; notch, Q = 30). Shapes only: no product's response.
- Open quarter-wave stub at 21.2 MHz: free-space wavelength 300 / 21.2 =
  14.15 m (the site's 300 / f convention); a quarter is 3.538 m; in solid-polyethylene
  coax (velocity factor 0.66, the Belden figure in docs/feedlines.md) x 0.66 = 2.33 m.
- Process steps and ISED's role: ISED "Interference" and "Cutting through
  interference" pages (modified 2025-08-22 and 2025-10-24, fetched 2026-12-07, cached
  in .cache/src/); EMCAB-2 Issue 1.

Usage:
    python3 illustrations/curing_interference.py
"""

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from kit import BLUE, PURPLE, TEAL, YELLOW, arrow, card, curve, halo  # noqa: E402
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, TEXT, common_defs, panel,  # noqa: E402
                     render_all, shade, svg, text)

OUT = HERE.parent / "docs" / "images" / "curing_interference"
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


def _db(kind, r):
    """Butterworth magnitude in dB at normalised frequency r (f/fc or f/f0)."""
    n = 5
    if kind == "lp":
        x = r
    elif kind == "hp":
        x = 1 / r
    elif kind == "bp":
        x = 3 * (r - 1 / r)
    elif kind == "br":
        x = 1 / (1 * (r - 1 / r)) if r != 1 else 1e9
    else:  # notch
        x = 1 / (30 * (r - 1 / r)) if r != 1 else 1e9
    return -10 * math.log10(1 + abs(x) ** (2 * n))


# 1. Four filter shapes ------------------------------------------------------------------------------------------
def filter_shapes():
    w, h = 900, 520
    parts = frame(w, h, "Four filter shapes, named for what they let through")
    kinds = (("lp", "Low-pass", "passes below the cutoff", "at the transmitter: HF through, VHF harmonics stopped", GREEN),
             ("hp", "High-pass", "passes above the cutoff", "at the TV: TV channels through, HF stopped", BLUE),
             ("bp", "Band-pass", "passes one range only", "one band per receiver: field day, crowded sites", PURPLE),
             ("nt", "Band-reject and notch", "stops one range or one frequency", "one strong signal close to yours", RED))
    for k, (kind, name, what, use, col) in enumerate(kinds):
        px, py = 40 + (k % 2) * 420, 76 + (k // 2) * 214
        pw, ph = 400, 196
        parts.append(card(px, py, pw, ph, col, 0.06))
        parts.append(text(px + 16, py + 24, name, 14, col, "start", weight="bold"))
        parts.append(text(px + 16, py + 42, what, 11, MUTED, "start", italic=True))
        gx0, gx1, gy0, gy1 = px + 30, px + pw - 20, py + 58, py + 150
        parts.append(f'<line x1="{gx0}" y1="{gy1}" x2="{gx1}" y2="{gy1}" stroke="{GREY}"/>')
        parts.append(f'<line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="{gy1}" stroke="{GREY}"/>')
        parts.append(text(gx1, gy1 + 14, "frequency →", 10, MUTED, "end", italic=True))
        parts.append(text(gx0 - 6, gy0 + 8, "0 dB", 9, MUTED, "end"))
        parts.append(text(gx0 - 6, gy1, "−40", 9, MUTED, "end"))
        curves = [(kind, col, 3.0, "")] if kind != "nt" else [("br", RED, 3.0, ""), ("notch", AMBER, 2.5, "6 4")]
        for kd, c, wd, dash in curves:
            pts = []
            for i in range(301):
                r = 10 ** (-1 + 2 * i / 300)  # 0.1 to 10 times the corner or centre
                dbv = max(_db(kd, r), -40)
                pts.append((gx0 + i / 300 * (gx1 - gx0), gy0 + (-dbv) / 40 * (gy1 - gy0)))
            parts.append(polyline(pts, c, wd, dash))
        if kind == "nt":
            parts.append(label((gx0 + gx1) / 2 + 12, gy1 - 6, "notch", AMBER, 10, "start", weight="bold"))
            parts.append(label((gx0 + gx1) / 2 - 70, gy0 + 40, "band-reject", RED, 10, "end", weight="bold"))
        parts.append(text(px + pw / 2, py + 182, use, 11, TEXT))
    return svg(w, h, "\n".join(parts),
               "Four filter shapes, named for what they let through. A low-pass filter passes below its cutoff: at the "
               "transmitter, HF goes through and VHF harmonics are stopped. A high-pass filter passes above its cutoff: "
               "at the TV, the TV channels go through and HF is stopped. A band-pass filter passes one range only: one "
               "band per receiver, at a field day or a crowded site. A band-reject filter stops one range and a notch "
               "filter one frequency: one strong signal close to yours.")


# 2. Where each fix goes -------------------------------------------------------------------------------------------
def where_fixes_go():
    w, h = 900, 500
    parts = frame(w, h, "Where each fix goes: your side, and the neighbour's")
    parts.append(f'<rect x="40" y="76" width="400" height="390" rx="14" fill="{AMBER}" fill-opacity="0.05" '
                 f'stroke="{AMBER}" stroke-width="2"/>')
    parts.append(text(240, 102, "Your station: stop what shouldn't leave", 13, AMBER_LIGHT, weight="bold"))
    parts.append(f'<rect x="460" y="76" width="400" height="390" rx="14" fill="{GREEN}" fill-opacity="0.05" '
                 f'stroke="{GREEN}" stroke-width="2"/>')
    parts.append(text(660, 102, "The neighbour's: stop what shouldn't enter", 13, GREEN, weight="bold"))

    def chain(x, y, items, col):
        bx = x
        for k, (t, s, c) in enumerate(items):
            bw = 108
            parts.append(card(bx, y, bw, 50, c, 0.18))
            parts.append(text(bx + bw / 2, y + 22, t, 11, TEXT, weight="bold"))
            parts.append(text(bx + bw / 2, y + 38, s, 9, MUTED, italic=True))
            if k < len(items) - 1:
                parts.append(arrow(bx + bw + 2, y + 25, bx + bw + 16, y + 25, col, wdt=2))
            bx += bw + 18

    rows_left = ((130, (("Transceiver", "covers on", GREY), ("Low-pass", "harmonics out", GREEN),
                        ("Tuner, antenna", "balun, away from house", AMBER)), "the antenna path"),
                 (230, (("AC line filter", "low-pass for RF", GREEN), ("Station power", "", GREY),
                        ("Ferrite", "on every cable", PURPLE)), "power and accessory leads"),
                 (330, (("Power", "turned down", YELLOW), ("Antenna", "higher, farther", AMBER),
                        ("Log", "band, time, mode", GREY)), "and the operating habits"))
    for y, items, cap in rows_left:
        parts.append(text(56, y - 8, cap, 10, MUTED, "start", italic=True))
        chain(56, y, items, AMBER)
    rows_right = ((130, (("TV antenna", "or cable", GREY), ("High-pass", "HF out", BLUE),
                         ("Television", "", GREY)), "television: overload"),
                  (230, (("Amplifier", "", GREY), ("Ferrite", "speaker leads", PURPLE),
                         ("Speakers", "shorter leads", GREY)), "stereo: audio rectification"),
                  (330, (("Phone line", "", GREY), ("RFI filter", "modular plug-in", TEAL),
                         ("Telephone", "", GREY)), "telephone: at the phone itself"))
    for y, items, cap in rows_right:
        parts.append(text(476, y - 8, cap, 10, MUTED, "start", italic=True))
        chain(476, y, items, GREEN)
    parts.append(text(240, 432, "Proves your station clean before you ask anything of anyone.", 11, AMBER_LIGHT,
                      italic=True))
    parts.append(text(660, 424, "The owner installs it, or a technician they choose.", 11, GREEN, italic=True))
    parts.append(text(660, 442, "Never open someone else's equipment.", 11, RED, weight="bold"))
    return svg(w, h, "\n".join(parts),
               "Where each fix goes. Your station, stopping what shouldn't leave: the transceiver with covers on, a "
               "low-pass filter to take out harmonics, then the tuner and antenna with a balun, away from the house; an "
               "AC line filter, a low-pass for RF, on the station power and ferrites on every cable; and operating "
               "habits: power turned down, the antenna higher and farther, and a log of band, time and mode. This "
               "proves your station clean before you ask anything of anyone. The neighbour's side, stopping what "
               "shouldn't enter: a high-pass filter between the TV antenna or cable and the television for overload; "
               "ferrites on the speaker leads, and shorter leads, for a stereo's audio rectification; a modular plug-in "
               "RFI filter at the telephone itself. The owner installs it, or a technician they choose. Never open "
               "someone else's equipment.")


# 3. Ferrite: common mode vs differential mode ----------------------------------------------------------------------
def ferrite():
    w, h = 900, 430
    parts = frame(w, h, "Why a ferrite stops RF on a cable but not the signal in it")
    for k, (name, sub, same, verdict, col) in enumerate((
            ("Differential mode", "the wanted signal: equal and opposite currents", False,
             "fields cancel in the core: no choke, the signal passes", GREEN),
            ("Common mode", "picked-up RF: the same direction on both wires", True,
             "fields add in the core: high impedance, RF blocked", RED))):
        x0 = 40 + k * 420
        parts.append(card(x0, 76, 400, 320, col, 0.05))
        parts.append(text(x0 + 200, 102, name, 14, col, weight="bold"))
        parts.append(text(x0 + 200, 120, sub, 11, MUTED, italic=True))
        cx, cy = x0 + 200, 240
        parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="88" fill="none" stroke="{shade(GREY, -0.3)}" '
                     f'stroke-width="34"/>')
        parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="88" fill="none" stroke="{GREY}" stroke-width="30" '
                     f'stroke-opacity="0.85"/>')
        parts.append(f'<ellipse cx="{cx - 8}" cy="{cy - 10}" rx="60" ry="76" fill="none" stroke="#ffffff" '
                     f'stroke-opacity="0.12" stroke-width="6"/>')
        for j, dy in enumerate((-10, 10)):
            y = cy + dy
            parts.append(f'<line x1="{x0 + 30}" y1="{y}" x2="{x0 + 370}" y2="{y}" stroke="{AMBER_LIGHT}" '
                         f'stroke-width="4"/>')
            right = same or j == 0
            ax = x0 + 80
            if right:
                parts.append(arrow(ax - 30, y - 12 if j == 0 else y + 12, ax + 10, y - 12 if j == 0 else y + 12,
                                   col, wdt=2))
            else:
                parts.append(arrow(ax + 10, y + 12, ax - 30, y + 12, col, wdt=2))
        # flux in the core
        fl = "flux cancels" if not same else "flux adds"
        if same:
            parts.append(curve(f"M{cx + 40},{cy - 96} A70,88 0 0,1 {cx + 76},{cy + 10}", RED, wdt=3))
            parts.append(curve(f"M{cx - 40},{cy + 96} A70,88 0 0,1 {cx - 76},{cy - 10}", RED, wdt=3))
        parts.append(label(cx, cy - 104, fl, col, 11, weight="bold"))
        parts.append(text(x0 + 200, 372, verdict, 11, TEXT))
    parts.append(text(w / 2, 414, "Wind the cable through the core several times and the choking impedance rises.",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "Why a ferrite stops RF on a cable but not the signal in it. Differential mode, the wanted signal, has "
               "equal and opposite currents on the two wires: their fields cancel in the ferrite core, so there is no "
               "choking and the signal passes. Common mode, picked-up RF, flows the same direction on both wires: the "
               "fields add in the core, giving a high impedance that blocks the RF. Winding the cable through the core "
               "several times raises the choking impedance.")


# 4. Open quarter-wave stub --------------------------------------------------------------------------------------
def stub():
    w, h = 900, 430
    parts = frame(w, h, "A quarter-wave stub: an open end that looks like a short")
    lam = 300 / 21.2
    q = lam / 4
    phys = q * 0.66
    parts.append(f'<line x1="60" y1="130" x2="840" y2="130" stroke="{AMBER_LIGHT}" stroke-width="6"/>')
    parts.append(text(60, 112, "TV antenna", 11, MUTED, "start", italic=True))
    parts.append(text(840, 112, "TV", 11, MUTED, "end", italic=True))
    parts.append(f'<circle cx="300" cy="130" r="7" fill="{AMBER}"/>')
    parts.append(label(300, 112, "tee", AMBER_LIGHT, 11, weight="bold"))
    sx, sy0, sy1 = 300, 130, 330
    parts.append(f'<line x1="{sx}" y1="{sy0}" x2="{sx}" y2="{sy1}" stroke="{PURPLE}" stroke-width="6"/>')
    parts.append(f'<circle cx="{sx}" cy="{sy1 + 6}" r="7" fill="none" stroke="{PURPLE}" stroke-width="3"/>')
    parts.append(label(sx + 16, sy1 + 10, "open end", PURPLE, 11, "start", weight="bold"))
    # voltage standing wave along the stub at 21.2 MHz: zero at the tee, maximum at the open end
    pts = [(sx - 8 - 70 * abs(math.sin(math.pi / 2 * i / 100)), sy0 + i / 100 * (sy1 - sy0)) for i in range(101)]
    parts.append(polyline(pts, GREEN, 3))
    parts.append(label(sx - 90, sy1 - 6, "voltage maximum", GREEN, 10, "end", italic=True))
    parts.append(label(sx - 18, sy0 + 26, "zero: a short", GREEN, 10, "end", italic=True))
    parts.append(f'<line x1="{sx + 34}" y1="{sy0 + 6}" x2="{sx + 34}" y2="{sy1}" stroke="{GREY}" stroke-dasharray="4 4"/>')
    parts.append(label(sx + 44, (sy0 + sy1) / 2 - 8, "a quarter wavelength", TEXT, 12, "start", weight="bold"))
    parts.append(label(sx + 44, (sy0 + sy1) / 2 + 10, "in the cable", TEXT, 12, "start", weight="bold"))
    cx = 540
    parts.append(card(cx, 170, 300, 170, BLUE, 0.1))
    parts.append(text(cx + 150, 194, "Worked length for 21.2 MHz", 13, BLUE, weight="bold"))
    rows = (f"wavelength  300 ÷ 21.2 = {lam:.2f} m", f"a quarter of it  = {q:.3f} m",
            f"× 0.66 (solid PE coax)  = {phys:.2f} m", "trim with an analyzer: it's sharp")
    for k, r in enumerate(rows):
        parts.append(text(cx + 20, 224 + k * 26, r, 12, TEXT if k < 3 else MUTED, "start",
                          weight="bold" if k == 2 else "normal", italic=k == 3))
    parts.append(text(w / 2, 392, "At 21.2 MHz the stub shorts the line at the tee; at TV frequencies it is just a stub.",
                      12, TEXT))
    return svg(w, h, "\n".join(parts),
               "A quarter-wave stub: a length of coax teed onto the TV feedline with its far end open. At 21.2 "
               "megahertz the voltage along the stub is a maximum at the open end and zero at the tee, so the stub "
               "looks like a short there and the 21.2 megahertz signal is shorted out, while TV frequencies pass. The "
               "worked length: the wavelength is 300 divided by 21.2, 14.15 metres; a quarter of it is 3.538 metres; "
               "times 0.66 for solid polyethylene coax gives 2.33 metres. Trim with an analyzer, because the notch is "
               "sharp.")


# 5. The process --------------------------------------------------------------------------------------------------
def process():
    w, h = 900, 490
    parts = frame(w, h, "Working through a complaint: the order matters")
    lanes = (("Your home", AMBER, (("1", "Check your own equipment first", "a cure at home costs no neighbour anything"),
                                    ("2", "Make your station clean", "low-pass filter, covers, ferrites, a log"))),
             ("With the neighbour", GREEN, (("3", "Listen, then test together", "when, which bands, which device"),
                                             ("4", "Filters at their end", "they choose and install, or approve"))),
             ("ISED", PURPLE, (("5", "Harmful interference only", "a district office can measure on site"),
                               ("6", "EMCAB-2 decides", "above 1.83 V/m: the transmitter; below: the device"))))
    for k, (lane, col, steps) in enumerate(lanes):
        y = 84 + k * 124
        parts.append(f'<rect x="40" y="{y}" width="820" height="108" rx="12" fill="{col}" fill-opacity="0.06" '
                     f'stroke="{col}" stroke-opacity="0.5"/>')
        parts.append(text(60, y + 24, lane, 13, col, "start", weight="bold"))
        for j, (n, t, s) in enumerate(steps):
            x = 220 + j * 320
            parts.append(card(x, y + 22, 300, 64, col, 0.16))
            parts.append(f'<circle cx="{x + 24}" cy="{y + 54}" r="13" fill="{col}"/>')
            parts.append(text(x + 24, y + 59, n, 12, "#1a202c", weight="bold"))
            parts.append(text(x + 46, y + 48, t, 12, TEXT, "start", weight="bold"))
            parts.append(text(x + 46, y + 66, s, 10, MUTED, "start", italic=True))
            if j == 0:
                parts.append(arrow(x + 302, y + 54, x + 318, y + 54, col, wdt=2))
        if k < 2:
            parts.append(curve(f"M840,{y + 86} C860,{y + 110} 240,{y + 104} 240,{y + 144}", col, wdt=2))
    parts.append(text(w / 2, 466, "Most complaints end in the second lane, with a filter and a neighbour on good terms.",
                      11, MUTED, italic=True))
    return svg(w, h, "\n".join(parts),
               "Working through a complaint, in order. In your home: first check your own equipment, since a cure at "
               "home costs no neighbour anything; then make your station clean with a low-pass filter, covers on, "
               "ferrites and a log. With the neighbour: listen, then test together, noting when, which bands and which "
               "device; then filters at their end, which they choose and install, or approve. ISED: a district office "
               "deals with harmful interference only and can measure on site; EMCAB-2 decides responsibility, above "
               "1.83 volts per metre the transmitter, below it the device. Most complaints end in the second lane, with "
               "a filter and a neighbour on good terms.")


FIGURES = {
    "filter_shapes.svg": filter_shapes,
    "where_fixes_go.svg": where_fixes_go,
    "ferrite.svg": ferrite,
    "stub.svg": stub,
    "process.svg": process,
}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
