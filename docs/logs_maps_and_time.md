---
date: "2026-10-12 18:00"
title: "Logs, Maps, and Time: QSL Cards, Bearings, and UTC"
description: "The paperwork of amateur radio: logbooks and QSL cards, azimuthal maps and long-path bearings, Maidenhead grid locators, UTC, and the NRC's CHU time signals from Ottawa."
---

# Logs, Maps, and Time: QSL Cards, Bearings, and UTC

!!! abstract "Beginner"
    The sixth article in the **[On the Air](on_the_air.md)** topic, after [Emergencies on the Air](emergencies_on_the_air.md). Covers Basic exam section B-002 (Operating and Procedures), topic B-002-009. Before this: [Making a Voice Contact](making_a_voice_contact.md) and [The Ionosphere and Skip](ionosphere_and_skip.md).

A contact with a station on the other side of the world takes a few minutes. Proving it happened, finding which way to point a beam to make it, and agreeing on what time it was takes a small set of tools every station keeps: a log, a map centred on home, a six-character grid code, and a clock set to UTC.

Two ideas cover them:

1. **Amateurs record and confirm their contacts,** in a log and with QSL cards or online confirmations, by habit and for awards, not because the law requires it.
2. **Location and time are shared references.** Bearings come from a map centred on your station, locations from a grid code, and times from one world clock, UTC.

---

## Idea One: Logs and Confirmations

A **logbook**, on paper or in software, records each contact: the date and time in UTC, the other station's call sign, the frequency or band, the mode, and the signal reports. Many operators log their unanswered CQ calls too. It's a good habit, and it's useful when an interference question comes up, but it isn't a regulatory requirement in Canada: neither RBR-4 nor the question bank treats a logbook as mandatory.

<figure markdown>
  ![A QSL card with format-example call signs: VA1XYZ in Halifax, Nova Scotia, grid FN84, confirming a contact with VE9ABC on 2027-01-15 at 19:42 UTC on 20 metres SSB, with a report of 59. Today the same proof is often an entry confirmed in a web-based logging system.](images/logs_maps_and_time/qsl.svg){ width="760" }
  <figcaption>A QSL card carries the same details as the log entry.</figcaption>
</figure>

A **QSL card** is written proof of a contact between two amateurs, named after the Q-code QSL, "I acknowledge receipt." Each station sends the other a card listing the date, UTC time, band, mode, and report. Today, proof of contact is just as often an entry confirmed in a **web-based logging system**, where both stations upload their logs and matching contacts are confirmed automatically. Either form counts toward operating awards, such as working every Canadian province or a hundred countries.

---

## Idea Two: Where and When

### Bearings and the Azimuthal Map

A radio signal between two points travels along a **great circle**, the shortest path over the curved Earth, which on an ordinary flat map looks curved. An **azimuthal map** is a projection centred on one location, and on it every straight line from the centre is a great circle. Its most useful function is to show the **bearing**, the compass direction, from home to anywhere in the world.

<figure markdown>
  ![An azimuthal map centred on Halifax, with north at the top. The short-path bearing to Auckland, New Zealand, is 259 degrees, west-southwest; the long path, the other way round the Earth, is 79 degrees, 180 degrees from the short path.](images/logs_maps_and_time/paths.svg){ width="760" }
  <figcaption>From Halifax, New Zealand is west-southwest the short way and east-northeast the long way.</figcaption>
</figure>

Every great circle goes all the way round the Earth, so there are two paths to any station: the **short path** and the **long path** the other way round. A beam pointed along the long path is aimed **180 degrees** from its short-path heading. From Halifax, the great-circle bearing to Auckland, New Zealand, is about 259°, west-southwest; the long path is about 79°. When local stations are working New Zealand and you can't hear it with your beam on the short path, try turning it 180 degrees: the long path may be open when the short one isn't, because propagation depends on which part of the path is in daylight.

### Grid Locators

In a VHF contest, the other operator may ask for your **grid square**: your location expressed as a 4- or 6-character Maidenhead locator code.

<figure markdown>
  ![A Maidenhead grid locator narrowing down Halifax. The field FN covers 20 by 10 degrees; the square FN84 covers 2 by 1 degree; the subsquare FN84fp covers 5 by 2.5 minutes.](images/logs_maps_and_time/grid.svg){ width="760" }
  <figcaption>Each pair of characters narrows the location further.</figcaption>
</figure>

The first two letters give a **field** of 20° of longitude by 10° of latitude; the next two digits a **square** of 2° by 1°; the last two letters a **subsquare** of 5′ by 2.5′. Halifax, at about 44.65° N and 63.57° W, works out to **FN84fp**: four characters, FN84, are enough for most contests.

### UTC

Radio crosses time zones in milliseconds, so activity schedules, log entries, and contact confirmations use **UTC, Coordinated Universal Time**, the successor to Greenwich Mean Time. Its reference meridian, zero longitude, passes through **Greenwich, in the United Kingdom**.

<figure markdown>
  ![Two clocks. A net scheduled for 19:00 UTC is at 13:00, 1 PM, local time in a time zone six hours behind UTC.](images/logs_maps_and_time/utc.svg){ width="760" }
  <figcaption>Subtract your zone's offset to get local time.</figcaption>
</figure>

To convert, apply your time zone's offset. In a zone at UTC − 6, a net scheduled for 19:00 UTC meets at 13:00, 1 PM local.

### Time and Frequency Stations

Accurate time and frequency come by radio, too. The National Research Council of Canada's station [CHU](https://nrc.canada.ca/en/certifications-evaluations-standards/canadas-official-time/nrc-shortwave-station-broadcasts-chu), 15 km southwest of Ottawa, broadcasts Canada's official time continuously on **3,330, 7,850, and 14,670 kHz**, announcing UTC each minute, and its carriers double as standard frequencies. The United States stations WWV and WWVH do the same. For amateurs, they provide accurate and precise time and frequency references: set the station clock, or check a receiver's calibration, with no internet required.

---

## Common Misconceptions

- **"Canadian rules require a log."** Logging is good practice, not a regulatory requirement.
- **"A beam only points one way to a station."** There's always a long path, 180 degrees from the short one.
- **"Log in local time."** Use UTC, so both stations' logs match.
- **"A grid square is a postal code."** It's a latitude-longitude code, the same everywhere in the world.

---

## Practice

??? question "1. QSL"

    What is a QSL card?

    ??? tip "Solution"
        **Written proof of a contact** between two amateurs.

??? question "2. Azimuthal Map"

    What's the most useful function of an azimuthal map centred on your location?

    ??? tip "Solution"
        To **show the bearing to any location**.

??? question "3. Long Path"

    Your short-path heading to a station is 259°. Where do you point for the long path?

    ??? tip "Solution"
        **79°**, 180 degrees away.

??? question "4. Grid Square"

    What is a contester asking for when they ask for your grid square?

    ??? tip "Solution"
        Your **location as a 4- or 6-character code**.

??? question "5. The Net"

    You're in a zone at UTC − 6. When is a net scheduled for 19:00 UTC?

    ??? tip "Solution"
        **13:00, 1 PM local.**

??? question "6. CHU"

    What do CHU, WWV, and WWVH provide for amateurs?

    ??? tip "Solution"
        **Accurate and precise time and frequency signals.**

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **Logs**

    ---

    Date and UTC time, call sign, band, mode, reports. Good practice, not a regulatory requirement.

-   **Confirmations**

    ---

    QSL cards or web-based logging systems: proof of contact, and the basis of awards.

-   **Bearings**

    ---

    An azimuthal map centred on home shows the bearing to anywhere. Long path: 180° from short path.

-   **Grid locators**

    ---

    4 or 6 characters: field, square, subsquare. Halifax is FN84fp.

-   **Time**

    ---

    UTC, referenced to Greenwich. CHU (Ottawa), WWV, and WWVH broadcast time and frequency standards.

-   **On the exam**

    ---

    QSL card: written proof of communication; proof via QSL card or web-based logging. Azimuthal map: a projection centred on a location; shows the bearing to any location. Grid square: a 4- or 6-character location code. Long path: 180 degrees from short path; if you can't hear a station, turn 180 degrees. A logbook isn't a regulatory requirement. UTC: Greenwich, United Kingdom. UTC − 6, 19:00 UTC: 1 PM. CHU, WWV, WWVH: accurate time and frequency signals.

</div>

---

--8<-- "snippets/anki/logs_maps_and_time.md"

---

## What's Next

That completes On the Air: [the landing page](on_the_air.md) lists all six articles. Which bands are open, and when, is the subject of [Propagation](propagation.md); what a station does to the equipment around it is the subject of [Station & Safety](station_and_safety.md).

---

## Further Reading

**Deep Dives**

- [NRC shortwave station broadcasts (CHU)](https://nrc.canada.ca/en/certifications-evaluations-standards/canadas-official-time/nrc-shortwave-station-broadcasts-chu) — Canada's official time on 3,330, 7,850, and 14,670 kHz

**Related Articles**

- [Making a Voice Contact](making_a_voice_contact.md) — the signal reports that go in the log
- [The Ionosphere and Skip](ionosphere_and_skip.md) — why a long path can be open when the short one isn't
- [Beam Antennas](beam_antennas.md) — the directional antennas bearings are for
