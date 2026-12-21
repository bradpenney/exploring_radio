---
date: "2026-12-08 14:00"
title: "Shack Safety: Shock, Stored Charge, and a Locked Station"
description: "Ham shack safety: keeping others off your transmitter, why about 30 V is where shock danger starts, interlocks and stored charge, and rescuing someone safely."
---

# Shack Safety: Shock, Stored Charge, and a Locked Station

!!! abstract "Beginner"
    The second article in the **[Station & Safety](station_and_safety.md)** topic, after [Setting Up a Station](setting_up_a_station.md). Covers Basic exam section B-003 (Station Assembly, Practice and Safety), topic B-003-018: station security and electrical hazards. Before this: [Voltage](https://electronics.bradpenney.io/voltage/) and [Current](https://electronics.bradpenney.io/current/) on Exploring Electronics.

A station is a room full of power supplies, batteries and transmitters, and anyone who can reach the switch can use it. Shack safety comes down to two kinds of control, and this article is built on them:

1. **Control of the station:** nobody transmits on it unless you're there and they're allowed to.
2. **Control of the energy:** nobody touches a circuit until it's dead, and nobody touches a person caught in one until the circuit is dead.

Two terms come up throughout. **Mains** is the household alternating-current (AC) supply at the wall outlet: 120 V in Canada, with 240 V for some appliances. A **power supply** converts it to the low direct current (DC) a transceiver runs on, usually 13.8 V. The physics of shock, and why current rather than voltage does the damage, is on Exploring Electronics in [Voltage](https://electronics.bradpenney.io/voltage/#safety-voltage-pushes-current-hurts) and [Current](https://electronics.bradpenney.io/current/#safety-current-is-what-hurts). This article applies it to a radio station.

---

## Idea One: Keep the Station Yours

Transmitting on the amateur bands takes an **Amateur Radio Operator Certificate**, issued by Innovation, Science and Economic Development Canada (ISED). Under section 46 of the Radiocommunication Regulations, someone without one may take part in operating an amateur station only "under the supervision and in the presence of" a certificate holder, as [What You May Say](what_you_may_say.md#idea-two-someone-qualified-is-always-responsible) explains. A transmitter that anyone in the house can switch on is a violation waiting for a curious visitor, and the holder shares responsibility for what it sends.

<figure markdown>
  ![Keeping the station yours: take away the way to transmit. At home, a key-operated switch in the main power line: with the key out, the whole station is dead, supply, transceiver, amplifier and all. In the car, take the microphone with you: with no microphone, nobody can talk on the radio while the car is parked. Someone without a certificate may operate only with a qualified person present and supervising.](images/shack_safety/security.svg){ width="760" }
  <figcaption>Remove the one thing that makes it transmit.</figcaption>
</figure>

The reliable cure is to take away the one thing the station can't work without:

- **At home:** a **key-operated switch in the main power line** feeding the station. With the key in your pocket, the power supply, transceiver and any amplifier are all dead, and children can't reach a live supply either.
- **In the car:** **take the microphone with you** when you leave. A mobile transceiver without its microphone can't transmit voice, and the radio itself can stay installed.

A locked door to the shack does the same job. Neither one makes the equipment safe to open, though: a key switch keeps the station off, but working inside a unit takes a pulled plug, which is where the second idea starts.

---

## Idea Two: Respect the Energy

A station holds three kinds of dangerous energy: the mains wiring, the high voltage stored inside some power supplies and amplifiers, and the enormous current a battery can deliver. Each one hurts people in a different way.

### Why Thirty Volts

The question bank gives **30 V** as the lowest voltage usually considered hazardous. The number makes sense once it's run through Ohm's law with the body figures from the US National Institute for Occupational Safety and Health (NIOSH), as quoted on Exploring Electronics: skin resistance of about 100,000 Ω when dry and as low as 1,000 Ω when wet, and current thresholds measured for 60 Hz AC.

<figure markdown>
  ![Why about 30 volts is where danger starts: current through the body, I equals V divided by R, on a log scale. Through dry skin of about 100,000 ohms, 12 volts drives 0.12 milliamps, 30 volts 0.3, 120 volts 1.2 and 240 volts 2.4. Through wet skin of about 1,000 ohms, 12 volts drives 12 milliamps, below the 16 milliamp let-go limit; 30 volts drives 30 milliamps, above the 20 milliamps that can paralyze breathing; 120 volts drives 120 and 240 volts 240 milliamps, above the 100 milliamp fibrillation threshold. Resistances and thresholds from NIOSH, as quoted on Exploring Electronics.](images/shack_safety/body_current.svg){ width="760" }
  <figcaption>Through wet skin, 30 V already drives more current than it takes to stop breathing.</figcaption>
</figure>

Through wet skin, 30 V drives:

\[ I = \frac{V}{R} = \frac{30\ \text{V}}{1{,}000\ \Omega} = 0.030\ \text{A} = 30\ \text{mA} \]

That's past the **20 mA** at which NIOSH puts paralysis of the breathing muscles, which is fatal if the current isn't stopped. The same sum at 12 V gives 12 mA, under the 16 mA at which an average man can still let go of what he's gripping. Dry skin holds 30 V to 0.3 mA, below the 1 mA that can barely be felt. Sweat, a wet hand or broken skin takes that protection away, so the hazard threshold is set by the wet case.

NIOSH's table describes two ways a small current kills. At about 20 mA, the muscles that work the lungs lock up for as long as the current flows. At about 100 mA, the heart's rhythm breaks down into **ventricular fibrillation**, a quivering that pumps no blood. The heart is especially exposed because its rhythm is itself run by small electrical signals, and how much current reaches it depends on the path. A current from one hand to the other runs straight across the chest, which is why people who work near live equipment keep one hand away from it.

!!! tip "On the exam: 20 mA and the heart"
    The question bank asks two separate questions: the smallest current that can be fatal (20 mA) and the organ a very small current can fatally affect (the heart). In NIOSH's table, 20 mA is the breathing-paralysis figure and the heart's fibrillation threshold is about 100 mA, so the two answers describe two different ways the same small current kills.

### Batteries: Low Voltage, Huge Current

A 12 V car starter battery can't push a dangerous current through your skin, but it can deliver **hundreds of amps into a short circuit**. A wrench that bridges its terminals gets red-hot in seconds and can make the battery explode, as [Voltage](https://electronics.bradpenney.io/voltage/#safety-voltage-pushes-current-hurts) on Exploring Electronics describes. The hazard is burns, fire and flying acid, not shock. Keep metal tools and jewellery away from the terminals. A mobile radio's positive lead gets a fuse close to the battery, so that a cable chafed through to the car's metal body blows the fuse instead of turning the whole cable into a heating element.

### Interlocks and Stored Charge

A **linear amplifier** is a separate box that raises a transceiver's output power, and one built around vacuum tubes runs them at hundreds or thousands of volts. Its power supply converts mains to that high DC with a transformer and a rectifier, then smooths the result with large **filter capacitors**. Many such units have an **interlock**: a switch on the cover that **cuts the power when the cabinet is opened**, so that whoever opens it isn't shocked.

<figure markdown>
  ![Inside a high-voltage power supply cabinet: the interlock and the charge it can't remove. An interlock switch on the cover cuts the mains to the transformer and rectifier when the cover is opened. But the filter capacitors that store the high voltage still hold their charge for minutes to days; a bleeder resistor drains them, slowly, if it's working. So before you touch anything: unplug, wait, discharge, then measure 0 volts.](images/shack_safety/interlock.svg){ width="760" }
  <figcaption>The interlock removes the supply, not the stored charge.</figcaption>
</figure>

An interlock disconnects the supply, but the filter capacitors keep their charge after the power is gone, for minutes or for days. A **bleeder resistor** wired across them is meant to drain that charge, slowly, and it can fail open without any sign. [Capacitors](https://electronics.bradpenney.io/capacitors/#safety-charge-outlasts-the-power) on Exploring Electronics explains why the charge outlasts the power. The safe way to discharge a high-voltage capacitor is through a resistor, on an insulated shorting stick, never with a screwdriver, where the sudden current welds and spatters metal.

Low-voltage equipment isn't free of this. A switching power supply, the light kind most 13.8 V supplies now are, rectifies mains directly into its input capacitors, so they charge to at least the peak of the 120 V AC waveform:

\[ V_{\text{peak}} = 120\ \text{V} \times \sqrt{2} \approx 170\ \text{V} \]

The output may be 13.8 V, but the inside of the case is not.

### Troubleshooting: Dead First

The risk of troubleshooting a live power supply is **electric shock**, so before checking a fault in a mains-operated supply, **turn it off and unplug the power cord**. The front-panel switch isn't enough: it may break only one side of the line, and it does nothing about stored charge. The order is unplug, open, discharge the filter capacitors, and confirm 0 V with a meter before touching anything.

The Canadian Centre for Occupational Health and Safety (CCOHS) describes the workplace version of this as [lockout](https://www.ccohs.ca/oshanswers/hsprograms/lockout.html): isolate every energy source, lock it off, relieve any stored energy, and verify before work starts. CCOHS is explicit that push buttons and control switches don't count as isolation, which is the same reason a front-panel switch doesn't. At home, a pulled plug in sight of the bench is the equivalent.

!!! danger "Never open mains or high-voltage equipment you aren't trained to service"
    Mains wiring at 120 V and 240 V, and the stored high voltage in amplifiers and switching supplies, can kill. If a repair needs the cover off a mains-powered unit, it needs someone trained for it.

---

## When Someone Is Caught

When a person is in contact with a live circuit, the instinct to grab them is the one that makes two victims: touch them while the current is flowing and it flows through you too. CCOHS's guidance on [what to do in case of electric shock](https://www.ccohs.ca/oshanswers/safety_haz/welding/electric.html) sets the order.

<figure markdown>
  ![Someone is in contact with a live circuit: the order matters. One: call 911 for medical help immediately. Two: don't touch them with bare hands while they're still in contact. Three: cut the power at the breaker panel, or unplug the equipment; switching it off isn't enough. Four: first aid, and CPR only if you're trained. If the power can't be turned off, insulate yourself first, with dry gloves or cloth on your hands and dry wood or cardboard underfoot, and push the person or the wire away with something dry and non-conducting, such as a wooden broom. Steps one and three can happen together if someone else is there.](images/shack_safety/rescue.svg){ width="760" }
  <figcaption>Make the circuit dead before you make contact.</figcaption>
</figure>

!!! danger "De-energize before you touch"
    Call for medical help. **Do not touch the person** while they're in contact with the source. **Turn off the power** at the breaker panel or fuse box, or unplug the equipment: CCOHS warns that just switching the equipment off isn't enough. Then give first aid, and cardiopulmonary resuscitation (CPR) only if you're trained. If the power truly can't be cut, cover your hands, stand on something dry and insulating, and push them clear with a dry wooden broom handle. A downed power line is different: stay well back, call 911, and let the utility make it safe.

Two details from the same guidance matter after the person is free. Don't move them if a fall may have injured their neck or spine, unless you must. And treat any electrical burn as serious: there may be one where the current entered and another where it left, and the damage underneath is often far worse than the skin shows. Anyone who has taken a real shock needs medical attention even if they seem fine.

---

## Common Misconceptions

- **"12 V can't hurt me, so the car battery is safe."** It can't shock you through dry skin, but its short-circuit current starts fires and melts tools.
- **"The interlock made it safe to touch."** It removed the supply. The filter capacitors stay charged until you've discharged them and measured 0 V.
- **"It's a 13.8 V supply, so there's nothing dangerous inside."** The output is 13.8 V; a switching supply's input capacitors charge to about 170 V from the mains.

---

## Practice

??? question "1. The Curious Visitor"

    A friend without a certificate is staying at your house while you're at work. What's the simplest way to make sure your station can't be used, and why is it necessary?

    ??? tip "Solution"
        **A key-operated switch in the station's main power line**, with the key in your pocket. Section 46 allows someone without a certificate to operate only under the supervision and in the presence of a certificate holder, so with you at work, any transmission they made would be unlawful.

??? question "2. Parked Overnight"

    Your car, with a mobile transceiver installed, is parked on the street. Turning the radio off doesn't stop someone using it. What does, and why?

    ??? tip "Solution"
        **Take the microphone with you.** Anyone can turn a radio back on, but a mobile transceiver without its microphone can't transmit voice.

??? question "3. Wet Hands"

    Using NIOSH's figure of 1,000 Ω for wet skin, how much current would 48 V push through a person? How does that compare with the 20 mA at which NIOSH puts paralysis of the breathing muscles?

    ??? tip "Solution"
        \( I = 48\ \text{V} \div 1{,}000\ \Omega = 0.048\ \text{A} = 48\ \text{mA} \), more than twice 20 mA.

??? question "4. The Open Cabinet"

    You've opened the cover of an amplifier's high-voltage supply, and the interlock has cut the mains. Is it safe to touch?

    ??? tip "Solution"
        **No.** The filter capacitors can still hold a lethal charge, and the bleeder resistor that should drain them may have failed. Unplug it, discharge the capacitors through a resistor on an insulated shorting stick, and confirm 0 V with a meter first.

??? question "5. On the Floor"

    You find someone slumped against a power supply, still holding a live lead. What do you do, in order?

    ??? tip "Solution"
        **Call for help, don't touch them, turn off the power at the panel or unplug the supply, then give first aid.** If the power can't be cut, insulate yourself and push them clear with something dry and non-conducting.

---

## Quick Recap

<div class="grid cards two-col" markdown>

-   **Station security**

    ---

    A station that anyone can switch on can be used by someone who isn't allowed to transmit, so take away what it needs to work: the power key at home, the microphone in the car.

-   **Thirty volts**

    ---

    Wet skin lowers the body's resistance enough for 30 V to drive about 30 mA, more than the 20 mA that can stop breathing.

-   **Two ways to kill**

    ---

    A small current can paralyze the breathing muscles or throw the heart into fibrillation, and current across the chest is the most dangerous path.

-   **Batteries**

    ---

    A car battery is a fire and burn hazard rather than a shock hazard, because of the hundreds of amps it can push into a short circuit.

-   **Stored charge**

    ---

    An interlock or a pulled plug removes the supply, but not the charge in the filter capacitors, which has to be discharged and measured before anyone touches the circuit.

-   **Rescue**

    ---

    Contact with a live person puts you in the circuit too, so the power comes off before anyone touches them.

</div>

---

--8<-- "snippets/anki/shack_safety.md"

---

## What's Next

The hazards so far come from inside the shack. [Why Interference Happens](why_interference_happens.md) turns outward, to what a station's signal does to the televisions, stereos and telephones around it.

---

## Further Reading

- [CCOHS: Welding, Electrical Safety](https://www.ccohs.ca/oshanswers/safety_haz/welding/electric.html) — includes what to do in case of electric shock
- [CCOHS: Electrical Safety, Basic Information](https://www.ccohs.ca/oshanswers/safety_haz/electrical.html) — injuries, power lines, and general precautions
- [CCOHS: Lockout/Tag Out](https://www.ccohs.ca/oshanswers/hsprograms/lockout.html) — isolating energy sources before work
- [What You May Say](what_you_may_say.md) — section 46 and who may operate your station
- [Current](https://electronics.bradpenney.io/current/) (Exploring Electronics) — the NIOSH table of currents and their effects
- [Capacitors](https://electronics.bradpenney.io/capacitors/) (Exploring Electronics) — why charge outlasts the power, and how to discharge it
