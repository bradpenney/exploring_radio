---
date: "2026-10-01 14:00"
title: "Start Here: The Electricity Behind Amateur Radio"
description: "Where to start with amateur radio in Canada: every topic in reading order, mapped to the Basic Qualification exam, and the electricity worth learning first."
---

# Start Here: The Electricity Behind Radio

!!! abstract "Beginner"
    The first page to read on this site. No prior knowledge required.

A radio signal is alternating current: the same current that flows in a flashlight, except that it reverses direction millions of times a second and leaves the antenna as a wave. Every idea in amateur radio, from antennas to propagation to the power limits in the regulations, is built on a handful of facts about electricity.

This page is the map of the whole site. The radio topics come first, in the order they're meant to be read; the electricity they rest on follows, as a path to take first if it's new to you.

---

## The Radio Topics, in Order

The Basic Qualification exam is divided into eight sections, numbered B-001 to B-008 in the Innovation, Science and Economic Development Canada (ISED) question bank. The topics on this site follow them:

1. **[Getting Licensed](getting_licensed.md):** the certificate, the exam, call signs, and the regulations (B-001). It needs no electricity, so it's the natural place to begin.
2. **[Radio Fundamentals](radio_fundamentals.md):** radio waves, decibels, reactance, resonance, modulation, and how transmitters and receivers work (the radio-specific parts of B-005, and the transmitter and receiver questions in B-003).
3. **[Antennas & Feedlines](antennas_and_feedlines.md):** coax, standing wave ratio (SWR), matching, dipoles, verticals, and beams (B-006).
4. **[Propagation](propagation.md):** ground wave, line of sight, the ionosphere, skip, and the sun (B-007).
5. **[On the Air](on_the_air.md):** conduct, repeaters, voice and Morse procedure, emergencies, and logging (B-002).
6. **[Station & Safety](station_and_safety.md):** setting up a station, working safely around its power, and interference (station topics from B-003, and all of B-008).

Radio Fundamentals is where the electricity matters. If Ohm's law, AC and capacitors are already familiar, go straight to it; if not, take the path below first.

!!! tip "Rusty on electricity? Take this path first"
    The foundations live on this site's sister site, **[Exploring Electronics](https://electronics.bradpenney.io/)**, so they're written once and shared rather than repeated here. The path keeps that site's own reading order, so nothing here has to be read twice in a different sequence. The map shows its two lines meeting at Radio Fundamentals, and the table under it lists every stop in order with the exam topics it covers.

<figure class="transit-map">
--8<-- "docs/images/start_here/transit_map.svg"
<figcaption>Two lines on Exploring Electronics meet at Radio Fundamentals, where this site's line begins. Every filled stop is a link, and the numbers match the table below.</figcaption>
</figure>

---

## The Foundations, in Order

Each article stands on its own, but they're written to be read in this order, the same one Exploring Electronics uses: its Circuit Foundations articles, then Components, then Power. The last column gives the Basic Qualification exam topics each one covers, by their question-bank number (the B-005-002 questions, for example, are about conductors, insulators, and current).

| # | Read | Why it matters for radio | Exam topics |
|---|---|---|---|
| 1 | [Conductors, Insulators, and Semiconductors](https://electronics.bradpenney.io/conductors_and_insulators/) | why antennas are copper and their insulators are ceramic | B-005-002 |
| 2 | [Metric Prefixes and Units](https://electronics.bradpenney.io/metric_prefixes/) | every frequency is in kilo-, mega-, or gigahertz; every capacitor in micro- to picofarads | B-005-001 |
| 3 | [Voltage](https://electronics.bradpenney.io/voltage/) | the push behind every signal, and what electromotive force (EMF) means | B-005-002, B-005-013 |
| 4 | [Current](https://electronics.bradpenney.io/current/) | what flows in an antenna, and why current is what hurts | B-005-002, B-005-013 |
| 5 | [Resistance and Conductance](https://electronics.bradpenney.io/resistance/) | feedline loss starts here, and the exam asks about conductance | B-005-002 |
| 6 | [Ohm's Law and Power](https://electronics.bradpenney.io/ohms_law/) | transmitter power, dummy loads, and the power-law questions | B-005-003, B-005-004, B-005-006 |
| 7 | [Open Circuits, Short Circuits, and Fuses](https://electronics.bradpenney.io/open_short_fuses/) | why a radio's power cord is fused, and what a blown fuse is telling you | B-005-003, B-003-019 |
| 8 | [AC vs DC](https://electronics.bradpenney.io/ac_dc/) | frequency, hertz, sine waves, and RMS: the language of every radio signal | B-005-007 |
| 9 | [Magnetism and Electromagnetism](https://electronics.bradpenney.io/magnetism/) | coils, transformers, and the fields that become radio waves | B-005-011 |
| 10 | [Series and Parallel Circuits](https://electronics.bradpenney.io/series_and_parallel/) | combining resistors, and how a supply shares out its voltage | B-005-005 |
| 11 | [Capacitors](https://electronics.bradpenney.io/capacitors/) | stored charge, the RC time constant, and why a capacitor passes AC but blocks DC: half of every tuned circuit | B-005-009 |
| 12 | [Inductors](https://electronics.bradpenney.io/inductors/) | coils, what sets their inductance, chokes, and the other half of every tuned circuit | B-005-009 |
| 13 | [Resistor Types](https://electronics.bradpenney.io/resistor_types/) | colour codes, tolerance, temperature coefficient, and non-inductive loads | B-004-006 |
| 14 | [Diodes and LEDs](https://electronics.bradpenney.io/diodes_and_leds/) | reverse-polarity protection on a radio's power lead, rectification, Zeners, and detection | B-004-002 |
| 15 | [Transistors](https://electronics.bradpenney.io/transistors/) | bipolar and field-effect transistors as switches and amplifiers: gain, distortion, and oscillation | B-004-001, B-004-003, B-004-004 |
| 16 | [Vacuum Tubes](https://electronics.bradpenney.io/vacuum_tubes/) | cathode, grid, and plate; why a triode resembles a FET, and why high-power amplifiers still use tubes | B-004-005 |
| 17 | [Cells and Batteries](https://electronics.bradpenney.io/batteries/) | powering a handheld or a portable station, and battery safety | B-003-016 |
| 18 | [Voltage Regulators](https://electronics.bradpenney.io/voltage_regulators/) | the four stages of a linear power supply, why the regulator needs a heat sink, and linear versus switching supplies (and their noise) | B-003-008, B-003-017 |

Two more are useful whenever you're ready: [How to Read a Schematic](https://electronics.bradpenney.io/reading_schematics/), since radio circuits are drawn the same way, and [Resistor Color Codes](https://electronics.bradpenney.io/resistor_color_codes/), for the exam's colour-band questions (also B-004-006); on Exploring Electronics it comes just before Resistor Types.

If you'd rather see the whole picture on one page before diving in, [What Is Electricity?](https://electronics.bradpenney.io/what_is_electricity/) is a short overview of the first six.

---

## What Comes Next, and What's Still Being Written

After the last stop on the map, the radio line takes over at **[Radio Fundamentals](radio_fundamentals.md)**. Its first article, **[What Is a Radio Wave?](what_is_a_radio_wave.md)**, picks up where AC vs DC leaves off, with wavelength, the radio spectrum, phase, and harmonics (B-005-007). From there the six topics above run in order.

Two more pages are worth knowing about from the start:

- **[The Amateur's Code](amateurs_code.md):** the two short codes of conduct every operator is expected to follow.
- **[The ISED Basic Qualification Anki deck](tools/ised_basic_anki_deck.md):** all 984 exam questions as flashcards, organized by syllabus section. Drill each section's cards after reading its articles, not before.

One topic is still to come: **Digital Modes & SDR**, on FT8, APRS, and software-defined radio receivers, which goes beyond the exam and will follow once its articles are written.

---

## Further Reading

- [RIC-3: Information on the Amateur Radio Service — ISED](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/radiocom-information-circulars-ric/ric-3-information-amateur-radio-service) — the Basic Qualification syllabus and how the exam is built
- [Exploring Electronics](https://electronics.bradpenney.io/) — the full sister site, including microcontroller projects beyond what radio needs
