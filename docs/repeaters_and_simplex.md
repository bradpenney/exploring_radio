---
date: "2026-10-12 10:00"
title: "Repeaters and Simplex: Using VHF and UHF Locally"
description: "How amateur repeaters work: input and output frequencies, the 600 kHz offset on 2 m, CTCSS tones, time-out timers, and repeater etiquette, plus when and how to move to simplex."
---

# Repeaters and Simplex: Using VHF and UHF Locally

!!! abstract "Beginner"
    The second article in the **[On the Air](on_the_air.md)** topic, after [The Amateur's Code](amateurs_code.md). Covers Basic exam section B-002 (Operating and Procedures), topic B-002-001 and the simplex questions of B-002-003. Before this: [Ground Wave and Line of Sight](ground_and_line_of_sight.md) and [Modulation](modulation.md).

Most new Canadian amateurs make their first contact through a repeater: a handheld radio, a few watts, and a machine on a hilltop or tower that hears them across a city and passes the signal on. A 5 W handheld in a valley can't reach a friend on the far side of the hill. The repeater on top can reach both.

Two ideas cover local VHF and UHF operating:

1. **A repeater hears on one frequency and talks on another.** Its main purpose is to increase the range of portable and mobile stations, and it works because its antenna is high, where [line of sight](ground_and_line_of_sight.md#idea-two-line-of-sight) reaches far.
2. **A repeater is shared, so its etiquette is about leaving room.** Short transmissions, pauses for others, and moving to **simplex**, direct radio-to-radio contact, when you don't need the repeater.

The Basic qualification covers every amateur band above 30 MHz, including 2 m (144–148 MHz) and 70 cm (430–450 MHz), where most repeaters are. Transmitting needs that certificate; listening to a repeater doesn't, and it's the best way to learn how one sounds before your first call.

---

## Idea One: How a Repeater Works

A repeater is a receiver and a transmitter connected together, on a high site. It listens on its **input** frequency and simultaneously retransmits whatever it hears on its **output** frequency.

<figure markdown>
  ![Two handhelds on opposite sides of a hill that blocks the direct path between them. A repeater on the hilltop receives handheld A on its input frequency, 146.040 megahertz in this example, and retransmits on its output, 146.640 megahertz, which handheld B hears. The input is 600 kilohertz below the output, the usual 2 metre pairing.](images/repeaters_and_simplex/repeater.svg){ width="760" }
  <figcaption>You transmit on the input; everyone hears you on the output.</figcaption>
</figure>

The difference between the two frequencies is the **offset**. On the 2 m band, the standard difference between a repeater's transmit and receive frequencies is **600 kHz**. Your radio handles it automatically once the offset is programmed: you listen on the output and transmit 600 kHz away, on the input.

### The Band Plan

Repeaters, simplex channels, satellites, and weak-signal modes all share 144–148 MHz. Who goes where is set by a **band plan**, a voluntary division of the band that keeps incompatible modes from interfering with each other. In Canada, Radio Amateurs of Canada (RAC) publishes it.

<figure markdown>
  ![The 2 metre band from 144 to 148 megahertz, laid out according to the Radio Amateurs of Canada band plan approved in 2020. APRS is at 144.390 megahertz. Repeater outputs are at 145.100 to 145.500 and 146.610 to 147.390 megahertz; repeater inputs at 146.010 to 146.370 and 147.600 to 147.990 megahertz; satellites at 145.800 to 146.000; FM simplex at 146.400 to 146.595, with 146.520 the national calling frequency. Inputs and outputs are paired 600 kilohertz apart.](images/repeaters_and_simplex/band_plan.svg){ width="760" }
  <figcaption>The band edges are law; the segments inside are a gentlemen's agreement.</figcaption>
</figure>

From the [RAC 2 m band plan](https://www.rac.ca/?p=4072), approved in October 2020:

| Segment | Use | Status |
|---|---|---|
| 144.000–148.000 MHz | The 2 m band | Law (RBR-4 Schedule I) |
| 144.390 MHz | National APRS frequency | Band-plan convention |
| 146.010–146.370 MHz | Repeater inputs, 600 kHz below outputs 146.610–146.970 | Band-plan convention |
| 146.400–146.595 MHz | FM simplex | Band-plan convention |
| 146.520 MHz | National FM calling frequency | Band-plan convention |
| 147.000–147.390 MHz | Repeater outputs, 600 kHz below inputs 147.600–147.990 | Band-plan convention |

**Frequency coordination** goes a step further. Before a repeater goes on the air, a local coordination body recommends frequencies carefully, to minimize interference with neighbouring repeaters and other users. The RAC plan says to consult your local coordination body for repeater frequencies in your area.

### Tones and Timers

Two features control who gets through a repeater and for how long:

- **CTCSS (Continuous Tone-Coded Squelch System).** A steady sub-audible tone, below the voice band, sent along with your audio. A receiver set for CTCSS activates its audio output only when that tone is present. Many repeaters require the right tone before they'll pass a signal, which keeps out interference and signals meant for other repeaters on the same channel.
- **Time-out timer.** A repeater interrupts lengthy transmissions. If you talk too long without a break, it stops repeating you until you let go of the microphone.

<figure markdown>
  ![A voice signal between 300 and 3,000 hertz is transmitted with a steady low tone added below the voice band. A repeater receiver set for continuous tone-coded squelch passes the audio only when the right tone is present, and stays silent without it.](images/repeaters_and_simplex/ctcss.svg){ width="760" }
  <figcaption>No tone, no access.</figcaption>
</figure>

---

## Idea Two: Sharing the Repeater

A repeater may cover a whole region, so everyone in range shares it. The conventions all make room for someone else:

- **Calling a station you know:** say their call sign, then your own: "VE1ABC, this is VA1XYZ." (Both are made-up format examples.)
- **Joining a conversation:** say your call sign during a break between transmissions.
- **Pause before and between transmissions,** so anyone else wanting the repeater, especially with an emergency, has a chance to break in.
- **Keep transmissions short.** A long transmission may prevent someone with an emergency from using the repeater, and it may trip the time-out timer.
- **Use plain language.** On a voice repeater, ask "Where are you?" rather than using Morse-style codes.
- **Signal reports through a repeater** describe what you actually hear: the quality of the station's signal and audio *as heard through the repeater*, since you're not hearing them directly.

### Moving to Simplex

**Simplex** means transmitting and receiving on the same frequency, radio to radio, without a repeater. Use it whenever signals between you are reliable without the repeater, which frees the repeater for people who need its range.

<figure markdown>
  ![Your friend is talking through a repeater. If you tune to the repeater's input frequency and can hear your friend's signal directly, without the repeater, you're close enough to move to a simplex channel and free the repeater for others.](images/repeaters_and_simplex/simplex.svg){ width="760" }
  <figcaption>If you can hear their input, you don't need the repeater.</figcaption>
</figure>

- **Check first:** most radios have a "reverse" button that swaps to the repeater's input. If you can clearly receive the other station there, you can talk simplex.
- **Choose simplex frequencies carefully.** Don't pick a frequency that's the input to a local repeater, or you'll be heard through it. If you find yourself on one, move.
- **Calling frequency, then move.** Use 146.520 MHz to find someone, then move to another clear simplex channel, as the band plan asks.
- **Keep local contacts local.** Use VHF and UHF for local communications, which leaves the HF bands clear for the long-distance contacts they're best suited to.

---

## Common Misconceptions

- **"The offset is something I choose."** It's set by the repeater; on 2 m it's 600 kHz.
- **"A repeater that won't open is broken."** It may need a CTCSS tone your radio isn't sending.
- **"146.520 is for long conversations."** It's a calling frequency: make contact, then move.
- **"The band plan is law."** Only the band edges are; the plan is voluntary, but everyone follows it.

---

## Practice

??? question "1. Why a Repeater?"

    What is a repeater's main purpose?

    ??? tip "Solution"
        To **increase the range of portable and mobile stations**.

??? question "2. The Offset"

    What's the standard difference between a 2 m repeater's transmit and receive frequencies?

    ??? tip "Solution"
        **600 kHz.**

??? question "3. Silent Repeater"

    A repeater ignores your signal although you're strong into it. Your radio has CTCSS turned off. What's likely wrong?

    ??? tip "Solution"
        The repeater **requires a CTCSS tone**; without it, its receiver doesn't pass your audio.

??? question "4. Joining In"

    How do you join a conversation already in progress on a repeater?

    ??? tip "Solution"
        **Say your call sign during a break** between transmissions.

??? question "5. Simplex?"

    How can you tell whether you could talk to a station simplex instead of through the repeater?

    ??? tip "Solution"
        **Listen on the repeater's input frequency**; if you hear them clearly, simplex will work.

??? question "6. The Long Talker"

    Why keep repeater transmissions short?

    ??? tip "Solution"
        A long transmission may **prevent someone with an emergency** from using the repeater.

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **Repeaters**

    ---

    Receive on the input, retransmit on the output, from a high site. Extend the range of portable and mobile stations.

-   **Offsets and plans**

    ---

    2 m offset: 600 kHz. Band plans are voluntary; coordination recommends frequencies to avoid interference.

-   **Tones and timers**

    ---

    CTCSS: a sub-audible tone that opens the receiver. Time-out timers cut off long transmissions.

-   **Etiquette**

    ---

    Their call, then yours. Join in a break. Pause, keep it short, use plain language.

-   **Simplex**

    ---

    Same frequency, no repeater. Check the input first; avoid repeater inputs; 146.520 to call, then move.

-   **On the exam**

    ---

    Contact on a repeater: their call sign, then yours. Main purpose: range for portable and mobile stations. Frequency coordination: recommending frequencies to minimize interference. Time-out timer: interrupts lengthy transmissions. CTCSS: sub-audible tone that activates receiver audio. Pause to listen for others; keep it short for emergencies; join with your call sign in a break; "Where are you?". 2 m offset: 600 kHz. Simplex: same frequency; use it when signals are reliable without the repeater; VHF/UHF for local; avoid repeater inputs; test by listening on the repeater input; move off a repeater frequency. Signal report through a repeater: quality as heard through the repeater.

</div>

---

--8<-- "snippets/anki/repeaters_and_simplex.md"

---

## What's Next

Repeaters carry most local talk; the rest of the bands are reached by calling and answering directly. [Making a Voice Contact](making_a_voice_contact.md) covers phonetics, calling CQ, sharing a busy band, and signal reports.

---

## Further Reading

**Band Plans & Clubs**

- [RAC Canadian Two Metre (2m) Band Plan](https://www.rac.ca/?p=4072) — repeater, simplex, satellite, and digital segments, approved October 2020

**Related Articles**

- [Ground Wave and Line of Sight](ground_and_line_of_sight.md) — why a repeater's height gives it range
- [Modulation](modulation.md) — FM, deviation, and why repeaters use it
- [What You May Transmit](what_you_may_transmit.md) — the 2 m and 70 cm bands Basic opens
