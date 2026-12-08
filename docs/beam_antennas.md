---
date: "2026-10-11 21:00"
title: "Beam Antennas: Yagis, Quads, and Antenna Gain"
description: "How parasitic elements turn a dipole into a directional Yagi, what sets gain and front-to-back ratio, the lengths of reflectors and directors, and quad and delta loop antennas."
---

# Beam Antennas: Yagis, Quads, and Antenna Gain

!!! abstract "Beginner"
    The fourth article in the **[Antennas & Feedlines](antennas_and_feedlines.md)** topic, after [Dipoles and Verticals](dipoles_and_verticals.md). Covers Basic exam section B-006 (Feedlines and Antenna Systems), topics B-006-009, B-006-011, and B-006-013. Before this: [Dipoles and Verticals](dipoles_and_verticals.md) and [Decibels](decibels.md).

The rooftop TV antenna of a generation ago, a row of rods along a boom, is a Yagi, and amateurs use the same design on almost every band from 20 m up. Nothing in it is magic: one element is fed like a dipole and the rest are plain metal rods, not connected to anything. Their lengths and spacing are what turn a dipole's two equal lobes into one strong beam.

Two ideas explain beam antennas:

1. **Parasitic elements redirect a dipole's energy.** A rod placed beside a driven dipole picks up its field and re-radiates it. A slightly longer rod reflects; a slightly shorter one directs.
2. **Gain is borrowed, not created.** A beam radiates more in one direction because it radiates less in others. Gain, front-to-back ratio, and bandwidth all describe how that trade is made.

!!! danger "Towers and Rotators Are Climbing Work"
    Beams usually go on masts and towers, often with a rotator. Never climb alone, use fall protection on every climb, and keep the whole installation, as it would fall in any direction, clear of power lines. The [power-line rule](dipoles_and_verticals.md) applies to every antenna.

---

## Idea One: Parasitic Elements

A **parasitic element** isn't connected to the feedline. It's energized by induction or radiation from the **driven element** beside it: the passing field induces a current in it, and that current radiates in turn. Its re-radiated wave combines with the driven element's, reinforcing in one direction and cancelling in another. Adding one or more parasitic elements is how a half-wave dipole's directivity is increased.

<figure markdown>
  ![Two panels. Adding a slightly shorter parasitic element, a director, beside a dipole makes radiation stronger in the direction from the dipole toward the new element. Adding a slightly longer element, a reflector, makes it stronger in the direction from the new element toward the dipole.](images/beam_antennas/parasitic.svg){ width="760" }
  <figcaption>Shorter elements lead the beam forward; longer ones push it away.</figcaption>
</figure>

- **A slightly shorter element is a director.** Radiation strengthens in the direction from the dipole toward it.
- **A slightly longer element is a reflector.** Radiation strengthens in the direction from it toward the dipole.

Put a reflector behind a driven element and a director in front, all on one boom, and you have the classic three-element **Yagi**.

<figure markdown>
  ![A three-element Yagi for 21.1 megahertz, seen from above, on a boom. The reflector, about 150 divided by f, is the longest at 7.11 metres; the driven element, about 143 divided by f, is fed and is 6.78 metres; the director, about 136 divided by f, is the shortest at 6.45 metres. The elements are spaced about 0.2 wavelength, 2.84 metres, apart. Radiation is strongest in the direction from the reflector through the director.](images/beam_antennas/yagi.svg){ width="760" }
  <figcaption>Reflector longest, director shortest, the driven element in between.</figcaption>
</figure>

The usual starting lengths, in metres with *f* in MHz, are the dipole's 143 ÷ f, about 5% more for the reflector and 5% less for the director:

| Element | Formula | At 14.0 MHz | At 21.1 MHz | At 28.1 MHz |
|---|---|---|---|---|
| Reflector | ≈ 150 ÷ f | 10.71 m | 7.11 m | 5.34 m |
| Driven element | ≈ 143 ÷ f | 10.21 m | 6.78 m | 5.09 m |
| Director | ≈ 136 ÷ f | 9.71 m | 6.45 m | 4.84 m |

For a three-element Yagi, spacing the elements about **0.2 wavelength** apart gives the best compromise between gain and front-to-back ratio: 2.84 m at 21.1 MHz.

Yagis are common on the HF bands from 20 m to 10 m because the elements there are short enough, 10 m and less, for a high-gain antenna that can be rotated to point anywhere. A single Yagi can cover 20, 15, and 10 m by adding **traps** to its elements, the same [parallel tuned circuits](resonance.md#where-tuned-circuits-work) used in trap dipoles.

---

## Idea Two: What Gain Means

**Antenna gain** is the ratio of an antenna's radiated signal strength, in its best direction, to that of a reference antenna. The reference is part of the unit, as [Decibels](decibels.md#antenna-gain-dbi-and-dbd) explains: dBi against an isotropic radiator, dBd against a half-wave dipole, which itself has about 2.1 dB of gain over isotropic.

<figure markdown>
  ![Two radiation patterns seen from above, illustrative shapes rather than modelled data. A dipole has two equal lobes, as much signal behind as in front. A three-element Yagi has one main forward lobe and a small back lobe; the front-to-back ratio is the forward power divided by the backward power.](images/beam_antennas/patterns.svg){ width="760" }
  <figcaption>Gain in front is paid for with less signal everywhere else.</figcaption>
</figure>

- **Front-to-back ratio** is the ratio of the power radiated forward to the power radiated in the opposite direction. A dipole's is 1:1; a good Yagi's is large, which also helps it reject signals and noise from behind.
- **More gain:** a longer boom with more directors increases gain, and so does wider spacing between elements, up to a point.
- **Stacking:** two identical beams correctly phased together double the forward power, about 3 dB. Two 10 dBi Yagis stacked give about 13 dBi.
- **Bandwidth** is the range of frequencies over which an antenna performs well. Thicker elements broaden a Yagi's bandwidth.

---

## Quads and Delta Loops

A **quad** antenna uses two or more parallel four-sided wire loops instead of straight rods, each loop about **one wavelength** around. A **delta loop** does the same with triangular loops, and a horizontal loop is a single full-wave loop laid flat. All are about 2% longer than a free-space wavelength:

$$
\text{full-wave loop (m)} \approx \frac{306}{f\ (\text{MHz})}
$$

| Loop | Frequency | Calculation | Length around |
|---|---|---|---|
| Quad driven element | 21.4 MHz | 306 ÷ 21.4 | 14.30 m |
| Quad driven element | 14.3 MHz | 306 ÷ 14.3 | 21.40 m |
| Delta loop | 28.7 MHz | 306 ÷ 28.7 | 10.66 m |
| Horizontal loop | 7.15 MHz | 306 ÷ 7.15 | 42.80 m |

<figure markdown>
  ![Three loop antennas, each about one wavelength around, 306 divided by f metres. A quad loop fed at the centre of its bottom side is horizontally polarized. The same loop fed on a vertical side is vertically polarized. A delta loop, a triangle with its bottom side parallel to the ground, fed in the centre of the bottom side, is horizontally polarized.](images/beam_antennas/loops.svg){ width="760" }
  <figcaption>Where the loop is fed decides its polarization.</figcaption>
</figure>

The **feed point sets the polarization**. A quad fed in the middle of a side parallel to the ground is horizontally polarized; move the feed to a vertical side and it becomes vertically polarized. A delta loop with its bottom side parallel to the ground, fed in the centre of that side, is horizontally polarized. Compared with a Yagi of the same number of elements and boom length, a quad's major disadvantage is that its wire loops and spreaders are more susceptible to weather damage, especially ice and wind.

---

## Common Misconceptions

- **"Parasitic elements are wired to the feedline."** They're energized only by the driven element's field.
- **"The longer element points the beam toward itself."** A longer element reflects: the beam goes away from it.
- **"A beam amplifies the signal."** It concentrates it; there's less everywhere else.
- **"A quad loop is half a wavelength, like a dipole."** Each loop is about a full wavelength around.

---

## Practice

??? question "1. Which Way?"

    You add a slightly shorter parasitic element beside a dipole. Which way does radiation increase?

    ??? tip "Solution"
        **From the dipole toward the new element**: it's a director.

??? question "2. Driven Element"

    About how long is a Yagi's driven element for 14.0 MHz?

    ??? tip "Solution"
        143 ÷ 14.0 ≈ **10.21 m**.

??? question "3. The Reflector"

    About how long is a Yagi's reflector for 28.1 MHz?

    ??? tip "Solution"
        150 ÷ 28.1 ≈ **5.34 m**.

??? question "4. Front to Back"

    What does a Yagi's front-to-back ratio describe?

    ??? tip "Solution"
        The ratio of the **power radiated forward to the power radiated in the opposite direction**.

??? question "5. The Quad"

    About how long is the driven loop of a quad for 21.4 MHz?

    ??? tip "Solution"
        306 ÷ 21.4 ≈ **14.30 m**, about one wavelength around.

??? question "6. Changing Polarization"

    You move a quad's feed point from a horizontal side to a vertical side. What changes?

    ??? tip "Solution"
        Its polarization changes **from horizontal to vertical**.

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **Parasitic elements**

    ---

    Energized by the driven element's field. Shorter: director, beam toward it. Longer: reflector, beam away from it.

-   **Yagi lengths**

    ---

    Reflector ≈ 150 ÷ f, driven ≈ 143 ÷ f, director ≈ 136 ÷ f. Spacing ≈ 0.2 λ for a three-element beam.

-   **Gain**

    ---

    Radiated strength versus a reference. More directors, longer boom, wider spacing: more gain. Stacking two: +3 dB.

-   **Front-to-back and bandwidth**

    ---

    Forward power ÷ backward power. Bandwidth: the range it works well over; thicker elements widen it.

-   **Loops**

    ---

    Quads and delta loops: each loop about one wavelength, 306 ÷ f. Feed point sets polarization. Quads suffer more weather damage.

-   **On the exam**

    ---

    Parasitic elements: energized by induction or radiation; they increase a dipole's directivity. Shorter element: radiation toward it; longer: from it toward the dipole. Bandwidth: range of frequencies it responds to. Dipole gain ≈ 2.1 dBi; dBi: isotropic; 4.1 dBi ≈ 2.0 dBd. Element traps make a tribander. Driven 14.0 MHz: 10.21 m; director 21.1 MHz: about 6.44 m; reflector 28.1 MHz: 5.34 m. More directors, longer boom, wider spacing: more gain. Thicker elements: more bandwidth. 0.2 λ spacing. Two stacked 10 dBi: 13 dBi. Quad: loops about one wavelength (21.4 MHz: 14.30 m; 14.3 MHz: 21.40 m); delta 28.7 MHz: 10.66 m; horizontal loop 7.15 MHz: 42.80 m. Delta fed mid-bottom: horizontal. Feed moved to a vertical side: vertical. Quads: more weather damage.

</div>

---

--8<-- "snippets/anki/beam_antennas.md"

---

## What's Next

That completes Antennas & Feedlines: [the landing page](antennas_and_feedlines.md) lists all four articles. How a signal travels once it leaves the antenna, by ground wave, line of sight, or off the ionosphere, is the subject of the exam's B-007 section.

---

## Further Reading

**Related Articles**

- [Dipoles and Verticals: Length, Pattern, and Polarization](dipoles_and_verticals.md) — the driven element a Yagi starts from
- [Decibels: Ratios You Can Add](decibels.md) — dBi, dBd, and why stacking adds 3 dB
- [Resonance and Tuned Circuits](resonance.md) — the traps in a multiband Yagi
- [Antennas and Neighbours](antennas_and_neighbours.md) — consultation rules for towers over 15 m
