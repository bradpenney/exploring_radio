---
date: "2026-12-08 10:00"
title: "Setting Up a Station: The HF Chain, Mics, and Keyers"
description: "How a ham HF station fits together: low-pass filter, SWR meter, tuner, antenna switch, dummy load, plus mics, speech processors, VOX, keyers, noise blankers."
---

# Setting Up a Station: The HF Chain, Mics, and Keyers

!!! abstract "Beginner"
    Covers Basic exam section B-003 (Station Assembly, Practice and Safety): station layout (B-003-001) and keys, microphones, speakers and receiver noise controls (B-003-014).

A high-frequency (HF, 3–30 MHz) station is a transceiver, an antenna, and a short row of boxes between them, each with one job. The order of that row matters more than any single box in it. This article is built on two ideas:

1. **The chain:** every box between the radio and the antenna has one job, and its place in the line follows from that job.
2. **The controls:** the signal you send is shaped at the operator's end, by the microphone, the speech processor and the key, and the noise you hear is shaped by the receiver's two noise tools.

Adjusting a transmitter on the air requires an Amateur Radio Operator Certificate with the right qualification for the band. Listening needs no certificate, and everything on the receive side here, from the noise blanker to the speaker, works on any radio you can tune.

---

## Idea One: The Chain

A typical HF station runs, in order: transceiver, low-pass filter, standing wave ratio (SWR) meter, antenna tuner, antenna switch, and then one of several antennas or a dummy load.

<figure markdown>
  ![The HF station chain, one job per box, in order. The transceiver makes the signal. The low-pass filter, connected as close as possible to the transceiver output, removes harmonics. The SWR meter, right after the filter, checks the match. The antenna tuner makes the match. The antenna switch selects antenna A, antenna B, or a dummy load, which turns the power into heat instead of radiating it. With an external amplifier the chain is transceiver, amplifier, low-pass filter, SWR meter, tuner, switch: the filter moves to the amplifier's output, because the last stage that can make harmonics is the one it has to follow.](images/setting_up_a_station/hf_chain.svg){ width="800" }
  <figcaption>Each box does one thing, and the order follows from what it does.</figcaption>
</figure>

### Low-Pass Filter: Closest to the Transmitter

The low-pass filter's job is to stop the transmitter's **harmonics**, the unwanted multiples of its frequency that land in the very high frequency (VHF) range above HF. [Curing Interference](curing_interference.md#the-low-pass-filter-at-the-transmitter) covers how it works. Here the question is only where it goes, and the answer follows from the job: **as close as possible to the transmitter's output**, so that every harmonic the transmitter makes passes through it before it reaches a cable long enough to radiate.

- **With an external amplifier**, the filter goes **as close as possible to the amplifier's output**. An amplifier makes harmonics of its own, so the filter has to follow the last stage that can create them.
- **Modern transceivers have a low-pass filter built in**, on the output, for the same reason: to reduce harmonic emissions at the source. An external one adds attenuation where a neighbour's television needs more.

### SWR Meter: Right After the Filter

The SWR meter measures how well the antenna system matches the transmitter. [SWR and Matching](swr_and_matching.md#reading-the-meter) explains what its readings mean. In the chain it goes **right after the low-pass filter**, on the transmitter side of the tuner, so that it reads the match the tuner is making: you adjust the tuner while watching the meter.

### Antenna Tuner: Making the Match

The antenna tuner adds inductive or capacitive reactance to make a mismatched antenna system look like 50 Ω to the transmitter. That's what lets you use an antenna **on a band it wasn't designed for**, within limits [SWR and Matching](swr_and_matching.md#the-antenna-tuner) sets out: the tuner satisfies the radio, but the feedline beyond it still runs mismatched.

A modern transceiver's final amplifier is **solid-state**, designed for a 50 Ω load, and it cuts its own power when it sees much else. An antenna's impedance changes with frequency, so when you change frequency, especially by a large amount, **the tuner may need readjusting**. Many transceivers have an automatic tuner built in for exactly this.

### Antenna Switch and Dummy Load

The antenna switch **selects which antenna, or the dummy load, the station feeds**. One switch lets a single transceiver use a dipole for 40 m and a vertical for 20 m without swapping connectors.

A **dummy load** is a non-inductive resistor, usually 50 Ω, that **dissipates the radio frequency (RF) energy as heat instead of radiating it**. It's where you test a transmitter, set the microphone gain, or tune an amplifier without putting a signal on the air and interfering with anyone.

!!! warning "Never transmit into nothing"
    Transmitting with the switch on an unused position, or into a disconnected or broken feedline, puts nearly all the power back into the transmitter. Modern rigs fold back their power to protect themselves; older and tube equipment can be damaged. Check the switch position before you key up.

---

## Idea Two: The Controls

The chain carries the signal; the operator shapes it, first at the microphone and the key, and then on receive with the noise controls.

### Microphones and Gain

Most amateur microphones are one of two types:

- **Dynamic:** a diaphragm moves a coil in a magnetic field, which generates the audio voltage. Its internal parts are **like a loudspeaker's**, run in reverse: the same coil-and-magnet principle covered in [Magnetism and Electromagnetism](https://electronics.bradpenney.io/magnetism/).
- **Electret:** a permanently charged capacitor whose plate moves with the sound. It needs a small bias voltage, usually supplied by the transceiver through the microphone connector.

Microphones differ in output level, and voices differ in loudness, so **the microphone gain has to be set before you use a microphone with a transceiver for the first time**. Most radios do this against their automatic level control (ALC) meter, ideally into a dummy load. Too much gain overmodulates the transmitter and causes the splatter described in [Modulation](modulation.md#when-modulation-goes-wrong).

### The Speech Processor

A **speech processor** compresses the voice before it reaches the transmitter: loud syllables are held back and quiet ones are brought up. On a single-sideband (SSB) transmitter, the output power follows the voice, so its **peak envelope power (PEP)** is set by the loudest moment and most of each sentence sits well below it.

<figure markdown>
  ![A speech processor raises the average power, not the peak. Two versions of the same illustrative voice envelope with the same peak envelope power. Without processing, the average power is about 6 percent of the peak. With processing, the quiet syllables are lifted toward the peak and the average is about 16 percent. The peak can't rise.](images/setting_up_a_station/speech_processor.svg){ width="760" }
  <figcaption>Same peak, more of the time near it.</figcaption>
</figure>

A transmitter already at 100% modulation can't raise its peak any further. What a processor changes is **the average power**: more of the voice sits near the peak, so more of the transmitter's capacity carries speech. Properly adjusted, this **improves intelligibility**, especially for a weak signal in noise. Turned up too far, it distorts the voice and widens the signal, which is why [Modulation](modulation.md#when-modulation-goes-wrong) lists excessive speech processing beside excessive microphone gain as a cause of splatter.

### VOX and Transmit/Receive Switching

A transceiver uses one antenna for both directions. Its **transmit/receive (T/R) switching** connects the antenna to the receiver while listening and to the transmitter while sending, and it protects the receiver from the transmitter's power.

Something has to tell it when to switch:

- **Push-to-talk (PTT):** a button on the microphone or a foot switch.
- **Voice-operated transmit (VOX):** a circuit that **transmits automatically when you speak into the microphone** and returns to receive when you stop. It frees your hands, but it has to be adjusted so that room noise, or the radio's own speaker, doesn't key the transmitter.

On continuous wave (CW), Morse sent by keying the carrier, the same switching can run fast enough to listen between your own dots and dashes: that's the full break-in described in [Morse Code and Q-Codes](morse_and_q_codes.md#sending-and-listening-at-once).

### Keys and Keyers

A **straight key** is a single switch: down for the length of each dot or dash, with all the timing done by hand. Most CW operators instead use **paddles** with an **electronic keyer**, which sends a stream of dots while one paddle is held and dashes while the other is held.

<figure markdown>
  ![An electronic keyer times the dits and dahs for you. The letters C Q sent twice. Hand-sent on a straight key, an illustrative version, the elements vary in length and spacing. Sent by a keyer, every dah is three dits long, the gaps inside a letter are one dit, and the gap between letters is three dits, the proportions of ITU-R M.1677-1. You squeeze the paddle; the keyer sends perfectly proportioned characters at the speed you set.](images/setting_up_a_station/keyer.svg){ width="760" }
  <figcaption>The keyer owns the timing; you own the letters.</figcaption>
</figure>

The keyer helps form good characters **by regulating the lengths of the dits and dahs**, and the spaces between them, to the proportions in [Morse Code and Q-Codes](morse_and_q_codes.md#idea-one-a-code-of-timing): a dash is three dots. You choose the letters and the speed; it does the timing.

### Speakers, Headphones, and Noise

On receive, the audio ends at a speaker or headphones. Headphones help most with weak signals in a noisy room, and before either, the receiver has two different tools for noise.

<figure markdown>
  ![Two receiver noise tools, for two kinds of noise. A noise blanker handles short, strong pulses such as ignition noise and electric fences: each pulse is recognised and the receiver is muted for it, so the output is the signal with gaps where the pulses were. DSP noise reduction handles steady hiss and static: it analyses the noise and signal and partly removes the noise; some always remains. Illustrative waveforms.](images/setting_up_a_station/noise_tools.svg){ width="760" }
  <figcaption>Match the tool to the kind of noise.</figcaption>
</figure>

- **Noise blanker:** recognises **high-amplitude, short-duration pulses** and blanks the receiver for each one. It's most effective against **impulse noise**: vehicle ignition, electric fences, some power-line arcing. Against steady noise it does nothing, and on a crowded band strong signals can fool it into adding distortion of its own.
- **Digital signal processing (DSP) noise reduction:** **analyses the characteristics of the noise and the signal** and removes part of the noise. It works on steady hiss and static. It can't separate noise from signal perfectly, so turned up hard it makes voices sound watery.

---

## Common Misconceptions

- **"A tuner makes any antenna work well."** It makes the transmitter happy. The antenna radiates no better, and the feedline between tuner and antenna still runs mismatched.
- **"The low-pass filter can go anywhere in the line."** It belongs at the transmitter's output, or the amplifier's if there is one, before harmonics reach a cable that can radiate them.
- **"A speech processor raises my peak power."** At 100% modulation the peak is fixed; the processor raises the average.
- **"The noise blanker fixes all noise."** It's for short pulses. Steady hiss is a job for noise reduction.

---

## Practice

??? question "1. Adding an Amplifier"

    You add an external amplifier after your transceiver. Where does the low-pass filter go now?

    ??? tip "Solution"
        **As close as possible to the amplifier's output.** The amplifier can make harmonics too, so the filter has to follow it.

??? question "2. The Meter's Place"

    Why does the SWR meter go between the low-pass filter and the tuner, rather than after the tuner?

    ??? tip "Solution"
        It has to read **the match the tuner is making**, as the transmitter sees it, so it sits on the transmitter side of the tuner. You adjust the tuner while watching the meter.

??? question "3. Quiet Testing"

    You want to set your microphone gain without putting a signal on the air. What do you select on the antenna switch?

    ??? tip "Solution"
        **The dummy load.** It dissipates the RF as heat instead of radiating it.

??? question "4. Band Change"

    You move from 7.050 MHz to 7.250 MHz on a solid-state transceiver and an external tuner, and the radio cuts its power. What probably needs adjusting?

    ??? tip "Solution"
        **The antenna tuner.** The antenna's impedance changed with frequency, and the solid-state final amplifier reduces power when the match is poor.

??? question "5. The Processor"

    Your SSB signal is fully modulated. What does switching on a properly adjusted speech processor change, and why does that help?

    ??? tip "Solution"
        It **raises the average power** (the peak can't rise), so more of your voice sits near full output and your signal is **easier to understand** through noise.

??? question "6. Which Noise Tool?"

    A neighbour's electric fence puts a regular tick-tick-tick on 80 m. Which receiver control helps most?

    ??? tip "Solution"
        **The noise blanker.** The fence makes short, strong pulses, exactly what a blanker recognises and removes.

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **The chain**

    ---

    Transceiver, low-pass filter, SWR meter, tuner, antenna switch, antennas or dummy load. One job per box.

-   **Placement**

    ---

    Low-pass filter at the transmitter's output, or the amplifier's. SWR meter right after the filter.

-   **Tuner and load**

    ---

    The tuner lets an antenna work off its design band and needs retuning with frequency on solid-state rigs. The dummy load turns power into heat.

-   **Microphones**

    ---

    Dynamic: built like a loudspeaker. Set the microphone gain before first use. A speech processor raises average power and intelligibility.

-   **Switching and keying**

    ---

    T/R switching shares one antenna. VOX transmits when you speak. A keyer times the dits and dahs.

-   **Noise**

    ---

    Noise blanker: short, strong pulses. DSP noise reduction: steady noise, partly removed.

-   **On the exam**

    ---

    Low-pass filter: as close as possible to the transceiver output, or to the external amplifier's output; built-in to reduce harmonics. SWR meter: checks the match, inserted right after the low-pass filter. Antenna switch: selects antenna or dummy load. Tuner: use an antenna off its band; adjust on frequency change with a solid-state final. Dummy load: dissipates RF, prevents radiation. Electronic keyer: regulates dit and dah lengths. Set microphone gain before first use. Speech processor: improves intelligibility; at 100% modulation, increases average power. VOX: transmits when you speak. T/R switching: one antenna for transmit and receive. Dynamic microphone: like a loudspeaker. Noise blanker: high-amplitude short-duration impulse noise. DSP noise reduction: analyses noise and signal, partly removes noise.

</div>

---

--8<-- "snippets/anki/setting_up_a_station.md"

---

## What's Next

A clean, well-built station still has to live with its neighbours. [Why Interference Happens](why_interference_happens.md) follows the signal past your antenna, into televisions, stereos and telephones, and sorts each problem by where its fix belongs.

---

## Further Reading

- [SWR and Matching: Standing Waves, Tuners, and Transformers](swr_and_matching.md) — the SWR meter and the antenna tuner in depth
- [Curing Interference: Filters, Ferrites, and Neighbours](curing_interference.md) — how the low-pass filter works, and the other filters
- [Modulation](modulation.md) — microphone gain, ALC and splatter
- [Morse Code and Q-Codes](morse_and_q_codes.md) — the timing a keyer enforces
