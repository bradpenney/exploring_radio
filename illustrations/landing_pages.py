#!/usr/bin/env python3
"""Clickable transit maps for the radio topic landing pages. Stops mirror each
landing page's list: keep them in sync when an article is added. Hrefs are
built URLs relative to the landing page, because inlined HTML isn't rewritten
by MkDocs; htmlproofer checks them.

Usage:
    python3 illustrations/landing_pages.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from transit import transit_map  # noqa: E402
from style3d import render_all  # noqa: E402

OUT = HERE.parent / "docs" / "images" / "landing"
AMBER, BLUE, GREEN, RED = "#f59e0b", "#4299e1", "#48bb78", "#fc8181"

LICENSED = [
    ("The certificate", AMBER, [
        (["Getting Your", "Certificate"], "../getting_your_certificate/")]),
    ("Using it", BLUE, [
        (["What You May", "Transmit"], "../what_you_may_transmit/"),
        (["What You May", "Say"], "../what_you_may_say/"),
        (["Across", "Borders"], "../across_borders/"),
        (["Who Enforces", "the Rules"], "../who_enforces_the_rules/"),
        (["Antennas and", "Neighbours"], "../antennas_and_neighbours/")]),
]


FUNDAMENTALS = [
    ("Describing a signal", BLUE, [
        (["What Is a", "Radio Wave?"], "../what_is_a_radio_wave/"),
        (["Decibels"], "../decibels/")]),
    ("Coils and capacitors", AMBER, [
        (["Reactance and", "Impedance"], "../reactance_and_impedance/"),
        (["Resonance"], "../resonance/")]),
    ("Carrying information", GREEN, [
        (["Modulation"], "../modulation/"),
        (["Transmitters and", "Receivers"], "../transmitters_and_receivers/")]),
]


ANTENNAS = [
    ("Feedlines", AMBER, [
        (["Feedlines"], "../feedlines/"),
        (["SWR and", "Matching"], "../swr_and_matching/")]),
    ("Antennas", GREEN, [
        (["Dipoles and", "Verticals"], "../dipoles_and_verticals/"),
        (["Beam", "Antennas"], "../beam_antennas/")]),
]


PROPAGATION = [
    ("Near the ground", GREEN, [
        (["Ground Wave and", "Line of Sight"], "../ground_and_line_of_sight/")]),
    ("Off the sky", BLUE, [
        (["The Ionosphere", "and Skip"], "../ionosphere_and_skip/"),
        (["The Sun and", "Propagation"], "../sun_and_propagation/")]),
]


def propagation():
    stops = "; ".join(f"{name}: " + ", ".join(" ".join(l) for l, _ in s) for name, _, s in PROPAGATION)
    return transit_map("pr", "Propagation reading order, as a transit map",
                       f"One line through three stops. {stops}. Every stop is a link to its article.", PROPAGATION, [3])


ON_THE_AIR = [
    ("Conduct", AMBER, [
        (["The Amateur's", "Code"], "../amateurs_code/")]),
    ("Local operating", BLUE, [
        (["Repeaters and", "Simplex"], "../repeaters_and_simplex/"),
        (["Making a Voice", "Contact"], "../making_a_voice_contact/"),
        (["Morse Code and", "Q-Codes"], "../morse_and_q_codes/")]),
    ("When it matters", RED, [
        (["Emergencies", "on the Air"], "../emergencies_on_the_air/")]),
    ("Records", GREEN, [
        (["Logs, Maps,", "and Time"], "../logs_maps_and_time/")]),
]


def on_the_air():
    stops = "; ".join(f"{name}: " + ", ".join(" ".join(l) for l, _ in s) for name, _, s in ON_THE_AIR)
    return transit_map("oa", "On the Air reading order, as a transit map",
                       f"One line through six stops. {stops}. Every stop is a link to its article.", ON_THE_AIR, [6])


def getting_licensed():
    stops = "; ".join(f"{name}: " + ", ".join(" ".join(l) for l, _ in s) for name, _, s in LICENSED)
    return transit_map("gl", "Getting Licensed reading order, as a transit map",
                       f"One line through six stops. {stops}. Every stop is a link to its article.", LICENSED, [6])


def radio_fundamentals():
    stops = "; ".join(f"{name}: " + ", ".join(" ".join(l) for l, _ in s) for name, _, s in FUNDAMENTALS)
    return transit_map("rf", "Radio Fundamentals reading order, as a transit map",
                       f"One line through six stops. {stops}. Every stop is a link to its article.", FUNDAMENTALS, [6])


def antennas_and_feedlines():
    stops = "; ".join(f"{name}: " + ", ".join(" ".join(l) for l, _ in s) for name, _, s in ANTENNAS)
    return transit_map("af", "Antennas and Feedlines reading order, as a transit map",
                       f"One line through four stops. {stops}. Every stop is a link to its article.", ANTENNAS, [4])


STATION = [
    ("The station", AMBER, [
        (["Setting Up", "a Station"], "../setting_up_a_station/"),
        (["Shack", "Safety"], "../shack_safety/")]),
    ("Interference", RED, [
        (["Why Interference", "Happens"], "../why_interference_happens/"),
        (["Curing", "Interference"], "../curing_interference/")]),
]


def station_and_safety():
    stops = "; ".join(f"{name}: " + ", ".join(" ".join(l) for l, _ in s) for name, _, s in STATION)
    return transit_map("ss", "Station and Safety reading order, as a transit map",
                       f"One line through four stops. {stops}. Every stop is a link to its article.", STATION, [4])


FIGURES = {"on_the_air.svg": on_the_air, "propagation.svg": propagation, "antennas_and_feedlines.svg": antennas_and_feedlines, "getting_licensed.svg": getting_licensed, "radio_fundamentals.svg": radio_fundamentals, "station_and_safety.svg": station_and_safety}

if __name__ == "__main__":
    render_all(FIGURES, OUT)
