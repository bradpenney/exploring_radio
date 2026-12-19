---
date: "2026-10-09 02:45"
title: "Radio Fundamentals: The Theory Behind Every Signal"
description: "The Radio Fundamentals articles in reading order: frequency and wavelength, the radio spectrum, decibels, reactance, resonance, modulation, and how transmitters and receivers work, building on the electricity from Exploring Electronics."
---

# Radio Fundamentals

Everything an antenna, a feedline, or a receiver does comes down to a few ideas about signals: how fast they alternate, how long each wave is, and how strong they are compared with something else. This topic covers that theory, the radio-specific part of the Basic exam's sections B-004 and B-005.

It starts where [Start Here](start_here.md) leaves off. The electricity underneath, from voltage to capacitors and inductors, lives on [Exploring Electronics](https://electronics.bradpenney.io/); these articles link to it rather than repeat it. Two short forms appear throughout: **AC**, alternating current, which reverses direction many times a second, and **RF**, radio frequency, AC fast enough to radiate as a radio wave. An **S-unit** is a step on a receiver's signal-strength meter.

<figure class="transit-map">
--8<-- "docs/images/landing/radio_fundamentals.svg"
<figcaption>The reading order as one line. Every stop is a link.</figcaption>
</figure>

---

## 1. Describing a Signal

- **[What Is a Radio Wave? Frequency, Wavelength, and the Spectrum](what_is_a_radio_wave.md)** — AC set loose from the wire, wavelength as 300 divided by megahertz, the ITU bands from MF to UHF, phase, and harmonics
- **[Decibels: Ratios You Can Add](decibels.md)** — why 3 dB doubles power, how chains of gains and losses add, S-units, and antenna gain in dBi and dBd

## 2. Coils and Capacitors

- **[Reactance and Impedance: How Coils and Capacitors Treat Each Frequency](reactance_and_impedance.md)** — reactance in ohms, why a choke and a bypass capacitor stop RF but not audio, and impedance as the total opposition to AC
- **[Resonance and Tuned Circuits: Picking One Frequency Out of Thousands](resonance.md)** — where the reactances cancel, series versus parallel, bandwidth, and antenna traps

## 3. Carrying Information

- **[Modulation: How CW, AM, SSB, and FM Carry a Signal](modulation.md)** — the four modes, sidebands and bandwidth, and what splatter, chirp, and overdeviation are
- **[Transmitters and Receivers: Inside a Radio, Stage by Stage](transmitters_and_receivers.md)** — CW, SSB, and FM transmitters block by block, the superheterodyne receiver, and how receivers are measured
