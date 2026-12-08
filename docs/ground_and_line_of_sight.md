---
date: "2026-10-11 23:00"
title: "Ground Wave and Line of Sight: How Signals Travel Near Earth"
description: "How radio signals travel without the ionosphere: ground wave on the low HF bands, line of sight on VHF and UHF, the radio horizon, tropospheric ducting and scatter, and multipath fading."
---

# Ground Wave and Line of Sight: How Signals Travel Near Earth

!!! abstract "Beginner"
    The first article in the **[Propagation](propagation.md)** topic. Covers Basic exam section B-007 (Radio Wave Propagation), topic B-007-001 and the VHF and UHF questions of B-007-004, B-007-007, and B-007-008. Before this: [What Is a Radio Wave?](what_is_a_radio_wave.md) and [Dipoles and Verticals](dipoles_and_verticals.md).

A 2 m handheld on a hilltop can talk to a repeater 50 km away and fail to reach one 5 km away behind a ridge. On the 160 m band, a station can cover a couple of hundred kilometres in daylight with no hills in the picture at all. How far a signal goes depends mostly on its frequency, and on which of three paths it takes.

<figure markdown>
  ![A curved section of the Earth with the ionosphere above it. From a transmitter, a ground wave follows the curve of the surface; a line-of-sight path runs straight to a nearby tall antenna; and a sky wave goes up to the ionosphere and comes back down far away.](images/ground_and_line_of_sight/three_paths.svg){ width="760" }
  <figcaption>Ground wave, line of sight, and sky wave.</figcaption>
</figure>

A signal returned to Earth by the ionosphere is a **sky wave**, also called an ionospheric wave, and it's what carries HF signals thousands of kilometres. This article covers the other two paths, the ones that stay close to the ground:

1. **Ground wave follows the Earth's surface,** and the lower the frequency, the farther it goes. It's the portion of a signal directly affected by the surface.
2. **Above about 30 MHz, signals mostly travel in straight lines.** Their range is set by the horizon, stretched a little by the lower atmosphere, and occasionally a lot.

Listening to any of these needs no certificate; transmitting needs an Amateur Radio Operator Certificate with the right qualification for the band.

---

## Idea One: Ground Wave

A **ground wave** travels along the surface of the Earth, following its curve. The ground isn't a perfect conductor, so it absorbs some of the wave's energy as it goes, and the loss grows steeply with frequency. Ground wave works best at low frequencies, with vertical antennas whose vertically polarized wave the ground carries well.

- **The lower the band, the farther it goes.** Among the amateur bands from 160 m to 6 m, the 160 m band (1.8–2.0 MHz) offers the greatest ground-wave distance.
- **Daytime coverage on the low HF bands.** Ground wave is what makes contacts out to about 200 km possible on the lower HF frequencies during the day, when the ionosphere absorbs those bands rather than returning them.
- **Higher up, it fades fast.** By the upper HF and VHF bands, ground wave reaches only a short way, and other paths take over.

---

## Idea Two: Line of Sight

Between two nearby VHF transceivers, the usual path is simply **line of sight**: a straight line from one antenna to the other. VHF and UHF signals aren't returned by the ionosphere except under unusual conditions, and their ground wave is short, so the horizon is the limit. That's why height matters so much: a handheld on a hilltop, or a repeater on a tower, sees farther.

### The Radio Horizon

The radio horizon extends a little beyond the visible horizon, because of **normal refraction in the troposphere**, the lowest layer of the atmosphere. Air thins with height, and the decreasing density bends radio waves gently back toward the ground, so they follow the Earth's curve slightly further than a straight line would.

<figure markdown>
  ![A handheld 1.5 metres high and a repeater antenna 30 metres high on the curved Earth. The visible horizon between them is about 23.9 kilometres; the radio path, bent gently downward by normal refraction in the troposphere, reaches about 27.6 kilometres.](images/ground_and_line_of_sight/horizon.svg){ width="760" }
  <figcaption>A little extra range from the troposphere, and a lot from height.</figcaption>
</figure>

A standard engineering approximation treats that bending as if the Earth were four-thirds its real size. With antenna heights *h*₁ and *h*₂ in metres:

$$
d\ (\text{km}) \approx 4.12 \left(\sqrt{h_1} + \sqrt{h_2}\right)
$$

From a handheld at 1.5 m to a repeater antenna at 30 m, that's 4.12 × (1.22 + 5.48) ≈ 27.6 km, against 23.9 km for the eye. Raise the handheld to a 400 m hilltop and the same repeater is in range at about 105 km: height wins more than power.

### Bending and Ducting

Sometimes the troposphere does far more than stretch the horizon a little.

<figure markdown>
  ![A VHF signal leaving station A bends back down each time it reaches a layer of warm air lying over cooler air, a temperature inversion, and travels in a series of hops between the inversion and the ground to station B, hundreds of kilometres away, far beyond the normal horizon.](images/ground_and_line_of_sight/ducting.svg){ width="760" }
  <figcaption>A temperature inversion can carry VHF signals far beyond the horizon.</figcaption>
</figure>

- **Tropospheric bending** lets you contact stations farther away than line of sight on 2 m. The portion of a wave kept close to the Earth by this bending is the **tropospheric wave**.
- **Tropospheric ducting** happens when a **temperature inversion** forms, warm air lying over cooler air, the reverse of normal. The sharp change bends signals back down strongly enough to trap them between the inversion and the ground, like light in an optical fibre. It's what carries VHF signals beyond about 800 km, the figure the exam gives as the approximate range of normal VHF tropospheric propagation.
- **Tropospheric scatter** relies on small variations in the density and water-vapour content of the lower atmosphere. They scatter a tiny fraction of a signal forward, beyond the radio horizon. The received signal is weak, but it's there most of the time.

---

## When Two Paths Arrive

A signal can reach a receiver by more than one path at once: directly, and reflected off a building, a hill, or a vehicle. The two copies arrive at slightly different times, so they're out of phase by different amounts at different places.

<figure markdown>
  ![Left: a repeater's signal reaches a handheld directly and also by reflection off a building. Right: as you walk, the two paths alternately add and cancel, so the signal strength on the 2 metre band swings through deep nulls about every half wavelength, roughly 1 metre; stepping a little way brings the signal back.](images/ground_and_line_of_sight/multipath.svg){ width="760" }
  <figcaption>Where the paths cancel, the signal drops out; a step away, it's back.</figcaption>
</figure>

- **Fading.** Where the paths arrive in step they add; where they're out of step they cancel, and the signal fades.
- **The one-metre dropout.** On a 2 m handheld in a city, moving less than a metre can severely weaken the signal, because the signals arriving on different paths cancel one another. The nulls repeat about every half wavelength, roughly a metre at 146 MHz. Mobile operators hear it as a rapid flutter called picket-fencing.
- **Distortion.** Besides fading, the phase differences between paths can distort the received signal: phase-shift distortion.

On VHF and UHF, a signal's [polarization](dipoles_and_verticals.md#polarization) usually arrives as it left, so matching the receiving antenna's polarization to the transmitter's matters: vertical antennas for vertical signals, as on FM repeaters.

---

## Common Misconceptions

- **"More power doubles VHF range."** Range is limited by the horizon; height raises it far more than power does.
- **"Ground wave works on every band."** It's useful mostly at the low end of HF and below.
- **"VHF can never go beyond the horizon."** Tropospheric bending, ducting, and scatter regularly carry it farther.
- **"A weak spot means the repeater is down."** In a city, a step to one side may be enough to bring it back.

---

## Practice

??? question "1. Two Handhelds"

    What propagation usually connects two nearby VHF handhelds?

    ??? tip "Solution"
        **Line of sight.**

??? question "2. The Best Ground Wave"

    Which amateur band from 160 m to 6 m offers the greatest ground-wave distance?

    ??? tip "Solution"
        **160 m.** Ground-wave loss rises with frequency.

??? question "3. Beyond the Visible Horizon"

    Why does the VHF radio horizon extend beyond the visible horizon?

    ??? tip "Solution"
        **Normal refraction in the troposphere** bends the waves slightly downward.

??? question "4. Radio Horizon"

    Estimate the radio horizon between antennas at 4 m and 25 m.

    ??? tip "Solution"
        4.12 × (√4 + √25) = 4.12 × (2 + 5) ≈ **28.8 km**.

??? question "5. Ducting"

    What causes tropospheric ducting?

    ??? tip "Solution"
        **A temperature inversion**: warm air over cooler air.

??? question "6. The City Handheld"

    Moving your 2 m handheld less than a metre makes the signal vanish. Why?

    ??? tip "Solution"
        **Signals arriving on different paths cancel** one another at that spot.

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **Three paths**

    ---

    Ground wave along the surface; line of sight in a straight line; sky wave returned by the ionosphere.

-   **Ground wave**

    ---

    Lower frequency, farther: 160 m is best. About 200 km in daytime on the lower HF bands.

-   **Line of sight**

    ---

    VHF and UHF. Radio horizon ≈ 4.12 (√h₁ + √h₂) km; height beats power.

-   **The troposphere**

    ---

    Normal refraction stretches the horizon; inversions cause ducting; small irregularities cause tropospheric scatter.

-   **Multipath**

    ---

    Paths add and cancel: fading, nulls about every half wavelength, phase-shift distortion.

-   **On the exam**

    ---

    Nearby VHF: line of sight. Returned by the ionosphere: sky wave, also ionospheric wave; beyond 4,000 km on HF: ionospheric. Directly affected by the surface: ground wave; 200 km daytime on lower HF: ground wave; greatest ground wave: 160 m. Radio horizon beyond visible: normal tropospheric refraction. Tropospheric bending: farther contacts; kept near the surface: tropospheric wave; ducting: temperature inversion, beyond 800 km; tropospheric scatter: small variations in density and water vapour. Urban 2 m dropout: paths cancel. Multipath: fading, phase-shift distortion.

</div>

---

--8<-- "snippets/anki/ground_and_line_of_sight.md"

---

## What's Next

The third path, the sky wave, is what carries HF signals across oceans. [The Ionosphere and Skip](ionosphere_and_skip.md) covers how the sun builds the layer that returns them, and how far each hop goes.

---

## Further Reading

**Related Articles**

- [What Is a Radio Wave?](what_is_a_radio_wave.md) — wavelength, which sets the spacing of multipath nulls
- [Dipoles and Verticals](dipoles_and_verticals.md) — polarization, and the vertical antennas ground wave favours
- [Antennas and Neighbours](antennas_and_neighbours.md) — consultation rules before you raise an antenna for height
