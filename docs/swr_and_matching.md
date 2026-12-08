---
date: "2026-10-11 17:00"
title: "SWR and Matching: Standing Waves, Tuners, Transformers"
description: "What standing wave ratio means, how much power a mismatch reflects, why line loss flatters an SWR meter, and how antenna tuners and transformers match a radio to its antenna."
---

# SWR and Matching: Standing Waves, Tuners, and Transformers

!!! abstract "Beginner"
    The second article in the **[Antennas & Feedlines](antennas_and_feedlines.md)** topic, after [Feedlines](feedlines.md). Covers Basic exam section B-006 (Feedlines and Antenna Systems), topics B-006-005 and B-006-006. Before this: [Feedlines](feedlines.md), [Reactance and Impedance](reactance_and_impedance.md), and [Decibels](decibels.md).

A 50 Ω transceiver driving a 50 Ω feedline into a 50 Ω antenna delivers its power in one direction: out. Change any of those numbers and some of the power arrives at the antenna, finds an impedance it didn't expect, and turns around. Every SWR meter in every shack is measuring how much.

Two ideas cover it:

1. **A mismatch reflects power, and the reflection sets up standing waves.** The forward and reflected waves add and cancel along the line, and the standing wave ratio (SWR) is how far apart the peaks and dips are. It tells you how good the match is.
2. **Matching transforms one impedance into another.** Tuners do it with adjustable inductance and capacitance, transformers with turns ratios. Where the match is made decides how much the feedline benefits.

Testing and adjusting a transmitter on the air requires an Amateur Radio Operator Certificate with the right qualification for the band. A **dummy load**, a resistor that absorbs the transmitter's power instead of radiating it, lets a certificate holder test or adjust a transceiver without causing interference.

---

## Idea One: Reflections and Standing Waves

When a transmission line is terminated in its own [characteristic impedance](feedlines.md#characteristic-impedance), all the power travelling down it is absorbed by the load. When the antenna's impedance differs from the line's, part of it is reflected back toward the transmitter, and **standing waves** are produced on the line.

<figure markdown>
  ![Two graphs of RF voltage along a feedline from the radio to the antenna. Matched, SWR 1 to 1: the voltage is the same everywhere along the line. Mismatched, SWR 3 to 1: the voltage rises and falls in peaks and dips that stand still along the line, between a maximum and a minimum.](images/swr_and_matching/standing_waves.svg){ width="760" }
  <figcaption>Forward and reflected waves add in some places and cancel in others.</figcaption>
</figure>

The forward and reflected waves pass through each other. Where they're in step they add; where they're out of step they partly cancel. The result is a pattern of voltage peaks and dips that stays fixed along the line: a standing wave. The **standing wave ratio** is the highest voltage on the line divided by the lowest. A perfect match has no reflection, the same voltage everywhere, and an SWR of 1:1, the best impedance match possible.

How much power comes back follows from the SWR. The fraction of the voltage reflected, the reflection coefficient, is (SWR − 1) ÷ (SWR + 1), and the reflected power is its square:

$$
\text{reflected power} = \left(\frac{\text{SWR} - 1}{\text{SWR} + 1}\right)^2
$$

<figure markdown>
  ![Bars of reflected power at each SWR: SWR 1 to 1, 0 percent; 1.5 to 1, 4 percent; 2 to 1, 11 percent; 3 to 1, 25 percent; 5 to 1, 44 percent.](images/swr_and_matching/reflected.svg){ width="760" }
  <figcaption>Below 1.5:1, 4% or less comes back.</figcaption>
</figure>

For a purely resistive mismatch, the SWR is simply the ratio of the two impedances, larger over smaller. A 100 Ω antenna on 50 Ω coax gives an SWR of 2:1, and (1 ÷ 3)² = 11% of the power is reflected. Below 1.5:1 is a fairly good match.

### Reading the Meter

An **SWR meter** sits in the feedline and measures the **forward and reflected voltage**, then shows their ratio as SWR. What its readings mean:

- **1:1:** the best possible match.
- **Below 1.5:1:** a fairly good match; few transceivers will complain.
- **Very high:** something is open or shorted in the antenna system: a broken wire, a crushed cable, water in a connector. Both reflect almost everything.
- **Jumping around:** an intermittent connection somewhere in the antenna system.

An **antenna analyzer** goes further: it measures the SWR of the antenna system over a range of frequencies, so you can see where the antenna is resonant and trim its length to move that point where you want it.

!!! warning "Don't Transmit Into an Open or a Short"
    A transmitter driving an open or shorted feedline, or no antenna at all, sees nearly all its power reflected. Modern solid-state transceivers protect themselves by automatically reducing power when the mismatch is excessive; older and tube equipment may not, and the reflected power can damage the output stage. Test into an antenna or a dummy load, never into nothing.

### What High SWR Really Costs

The reflected power isn't simply destroyed. It travels back down the line, reflects again at the transmitter end, and heads back up, losing a little more in the cable on every trip. So the main adverse effect of high SWR is **increased transmission line loss**, and less RF energy transferred to the antenna. On a short run of low-loss line, a moderate SWR costs very little; on a long run of lossy coax at VHF, it can cost a lot.

<figure markdown>
  ![An SWR meter in the shack, a feedline with 3 dB of loss, and an antenna whose real SWR is 3 to 1. The reflection is attenuated twice, going and returning, so the meter reads only 1.67 to 1. The meter sees less reflected power and reports a lower SWR, but the antenna is no better matched.](images/swr_and_matching/masking.svg){ width="760" }
  <figcaption>A lossy line makes a bad antenna look good.</figcaption>
</figure>

Line loss also **lowers the SWR reading at the station**, because the reflected energy is attenuated on its way back. An antenna with a true SWR of 3:1, at the end of a line with 3 dB of loss, reflects 25% of the power that reaches it. That reflection loses 3 dB going up and 3 dB coming back, so the meter in the shack reads about 1.67:1. A suspiciously good SWR on a long, thin cable may simply mean the cable is eating the evidence.

---

## Idea Two: Matching One Impedance to Another

Between two purely resistive impedances, the most power reaches the load when the **load impedance equals the source impedance**. Matching makes the antenna system look like the impedance the transmitter wants, usually 50 Ω.

### The Antenna Tuner

An **antenna tuner** matches a transceiver to a mismatched antenna system by **adding capacitive or inductive reactance**, cancelling the antenna's own reactance and transforming its resistance. The simplest form is the L-network: one inductor and one capacitor, both adjustable.

<figure markdown>
  ![An L-network antenna tuner: from the transceiver's 50 ohm output, a variable inductor in series, then a variable capacitor from the junction to ground, then on to the feedline and antenna.](images/schematics/l_network.svg){ width="560" }
  <figcaption>A series inductor and a shunt capacitor: the simplest antenna tuner.</figcaption>
</figure>

Modern solid-state transceivers are designed for 50 Ω and reduce their power when they see much else, so an internal or external tuner is often used to let them **deliver rated power into a mismatched antenna system**.

A tuner's limit is where it sits. It fixes the match on its radio side only.

<figure markdown>
  ![Two stations feeding the same mismatched antenna. With the tuner at the radio, only the short link from radio to tuner is matched; the whole feedline from tuner to antenna still runs at high SWR, with extra loss. With the tuner at the antenna's feed point, the whole feedline is matched and low-loss.](images/swr_and_matching/tuner_location.svg){ width="760" }
  <figcaption>The radio is happy either way; the feedline only benefits when the match is made at the antenna.</figcaption>
</figure>

To minimize transmission line loss, the matching has to be done **at the junction between the transmission line and the antenna**. A tuner at the feed point gives less line loss than one beside the transceiver, which still leaves the whole feedline running at high SWR. And once an antenna is correctly matched to its line, the length of the line has no effect on the match.

### Transformers

A **transformer** matches impedances with a turns ratio, as on [Magnetism and Electromagnetism](https://electronics.bradpenney.io/magnetism/), and it can be designed to work over a wide bandwidth, unlike a tuned network that has to be readjusted when you change frequency. Impedance transforms by the square of the turns ratio, so the impedance ratio is what's quoted:

- A **folded dipole** has a feed point impedance close to 300 Ω. Feeding it with 50 Ω coax needs a 300 ÷ 50 = **6:1** impedance transformation.
- An **end-fed half-wave antenna (EFHW)** has a very high feed point impedance, so it's matched to 50 Ω coax with a high-ratio transformer at the feed point.

The [balun](feedlines.md#balanced-and-unbalanced-the-balun) is a close relative: it converts between balanced and unbalanced, and many baluns transform impedance at the same time.

---

## Common Misconceptions

- **"Reflected power burns up the transmitter."** Modern rigs fold back their power; the real cost is extra line loss.
- **"A low SWR in the shack proves the antenna is good."** Line loss lowers the reading.
- **"A tuner at the radio fixes the antenna."** It fixes what the radio sees; the feedline still carries the mismatch.
- **"An SWR of 1.5:1 needs fixing."** It reflects 4%; it's a fairly good match.
- **"Change the coax length to fix SWR."** On a correctly matched antenna, length has no effect; on a mismatched one it changes the reading, not the problem.

---

## Practice

??? question "1. A 100 Ω Antenna"

    A purely resistive 100 Ω antenna is fed with 50 Ω coax. What's the SWR, and what fraction of the power is reflected?

    ??? tip "Solution"
        **2:1**, and ((2 − 1) ÷ (2 + 1))² = 1/9 ≈ **11%**.

??? question "2. The Erratic Meter"

    Your SWR reading jumps around as the wind blows. What's the likely cause?

    ??? tip "Solution"
        An **intermittent connection** in the antenna system.

??? question "3. The Flattering Line"

    Why does line loss lower the SWR measured in the shack?

    ??? tip "Solution"
        The **reflected energy is attenuated** on its way back, so the meter sees less of it.

??? question "4. Maximum Power"

    For purely resistive source and load, what load impedance delivers maximum power?

    ??? tip "Solution"
        A load **equal to the source impedance**.

??? question "5. The Folded Dipole"

    A 50 Ω line feeds a folded dipole of about 300 Ω. What transformation ratio is needed?

    ??? tip "Solution"
        300 ÷ 50 = **6:1**.

??? question "6. Where to Tune"

    Why put an antenna tuner at the feed point instead of beside the radio?

    ??? tip "Solution"
        **Less transmission line loss**: the whole feedline runs matched.

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **Standing waves**

    ---

    A mismatch reflects power; forward and reflected waves form a fixed pattern on the line. SWR = Vmax ÷ Vmin.

-   **Reflected power**

    ---

    ((SWR − 1) ÷ (SWR + 1))². 1.5:1 reflects 4%, 2:1 reflects 11%, 3:1 reflects 25%.

-   **Meters**

    ---

    An SWR meter measures forward and reflected voltage. An analyzer shows SWR across a range of frequencies.

-   **The cost**

    ---

    Extra line loss and less power to the antenna. Line loss also flatters the shack reading.

-   **Matching**

    ---

    Tuners add inductive or capacitive reactance; transformers match over wide bandwidths. Match at the antenna for least loss.

-   **On the exam**

    ---

    1:1 is the best match; below 1.5:1 is fairly good. Erratic readings: intermittent connection. High SWR: an open or short; main effect, increased line loss. Mismatch produces standing waves and less energy to the antenna. SWR meter: forward and reflected voltage. Analyzer: SWR over a range of frequencies, for adjusting antenna length. Line loss lowers the station SWR reading. Solid-state rigs reduce power on excessive mismatch. Tuner: matches by adding reactance; lets the rig deliver rated power; near the feed point, less line loss. Maximum power: load equals source. Match at the line-antenna junction; then line length doesn't matter. Transformers: wide bandwidth; EFHW. 300 Ω folded dipole on 50 Ω: 6:1.

</div>

---

--8<-- "snippets/anki/swr_and_matching.md"

---

## What's Next

A match depends on what the antenna presents at its feed point, and that depends on its length and shape. [Dipoles and Verticals](dipoles_and_verticals.md) covers the two basic antennas: how long to cut them, where they radiate, and what their feed impedances are.

---

## Further Reading

**Related Articles**

- [Feedlines: Coax, Ladder Line, and Baluns Explained](feedlines.md) — characteristic impedance, loss, and baluns
- [Reactance and Impedance](reactance_and_impedance.md) — the reactance a tuner adds and cancels
- [Decibels: Ratios You Can Add](decibels.md) — line loss in dB, and why it counts twice for a reflection

**On Exploring Electronics**

- [Magnetism and Electromagnetism](https://electronics.bradpenney.io/magnetism/) — transformers and turns ratios
