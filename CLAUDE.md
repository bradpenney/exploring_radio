# CLAUDE.md

This file provides guidance to Claude Code when working with this repository.

## Shared standards (read first)

@../exploring_standards/core.md
@../exploring_standards/sites/radio.md

These imports load the estate standards from the private `exploring_standards`
repo, cloned beside this one. If they didn't load (not cloned on this machine),
run `gh repo clone bradpenney/exploring_standards ../exploring_standards` before
writing anything. The standards win over older wording in this file; `core.md`
says which detail file to read for each kind of work (figures: `figures.md`).

## Repository Overview

**Exploring Radio** teaches amateur radio to any curious adult, from studying for the Canadian Amateur Radio Operator Certificate to building antennas, understanding propagation, and making real contacts. It follows the same editorial standards as the other exploring_* sites.

This is a **hobby site**, like exploring_electronics and exploring_cnc. It isn't a career booster the way exploring_kubernetes or exploring_gitops are. The bar for accuracy is the same, though. A wrong frequency, power limit, or safety number here is as serious as a wrong command on the Kubernetes site. Some of these mistakes can put a reader outside the law or near a lethal hazard.

**Target Audience:** Anyone in Canada who wants to get on the air: hobbyists, preppers and emergency-communications volunteers, outdoors people, retirees, makers, and technical professionals. No electronics, radio, or coding background is assumed. Many readers arrive while studying for the Basic Qualification exam, and the site should get them through it *with understanding*, not by memorising the question bank.

**Brad's priority (2026-09-30, his words):** "while passing the exam is a concern, understanding this stuff is MUCH more important." He now plans to write the Basic exam around February–March 2027 (updated 2026-12-05; no date booked), aiming for 100%, and uses this site to study and review for it. Every article goes deeper than the exam asks (mechanism, the why, where the simple model breaks). The exam gets a short "On the exam" aside; it never decides an article's shape.

**Teaching Philosophy:** Every concept is grounded in something a reasonable adult already understands (ripples on a pond, a stadium crowd doing the wave, tuning a car radio) before the formal name or the formula appears. The exam is a milestone, not the goal. The goal is an operator who knows *why* the rules and the physics are what they are.

**Status (2026-10-11):** LIVE at radio.bradpenney.io since 2026-10-08 (repo github.com/bradpenney/exploring_radio, GitHub Pages on gh-pages, Cloudflare CNAME; LAN needs a Bindy CNAMERecord too, see bug-207). Getting Licensed complete (6 articles, all of B-001); Radio Fundamentals complete (6) and Antennas & Feedlines complete (4), Propagation complete (3), On the Air complete (6). Station & Safety STARTED 2026-12-07: why_interference_happens + curing_interference + landing page station_and_safety.md (map `ss`) cover all of B-008. B-003-001/014 (setting_up_a_station) and B-003-018 (shack_safety) done 2026-12-08. Next: the rest of Station & Safety (B-003-020 grounding_and_lightning, B-003-021 rf_exposure; see coverage/README.md). Hub link from bradpenney_io is still Brad's step.

**Author's journey:** Brad is studying for the Basic Qualification right now (started 2026-09-30) and doesn't have a call sign or any gear yet. Like the CNC site's X-Carve, Brad's own station becomes the worked example **as he actually acquires it**. Never invent equipment, a call sign, or on-air experience for him. Until he owns something, examples use generic, clearly representative gear ("a typical 5 W dual-band handheld").

## Regulatory Frame: Canada Only

This site teaches **Canadian** amateur radio. It does not cover FCC rules, US licence classes (Technician/General/Extra), or ARRL band plans except in a passing note where a reader would otherwise be confused (for example, a US-published book they picked up). Never present a US rule as if it applied in Canada.

### Primary sources (the only authorities for regulatory claims)

| Source | What it governs | Current version (verified 2026-09-30) |
|---|---|---|
| [Radiocommunication Act](https://laws-lois.justice.gc.ca/eng/acts/r-2/) | The legal authority for everything below | Consolidated online |
| [RBR-4](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/regulations-reference-rbr/rbr-4-standards-operation-radio-stations-amateur-radio-service) | Operating standards: bands per qualification, power, bandwidth, identification | Issue 3, July 2022 |
| [RIC-3](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/radiocom-information-circulars-ric/ric-3-information-amateur-radio-service) | Qualifications, privileges, exam structure, the Basic syllabus | Issue 5, March 2022 |
| [Basic Qualification question bank](https://ised-isde.canada.ca/site/amateur-radio-operator-certificate-services/en/downloads) | The exam's actual question pool | 15 July 2025 edition |
| [RIC-1](https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/licences-and-certificates/radiocom-information-circulars-ric/ric-1-guide-examiners-accredited-conduct-examinations-amateur-radio-operator-certificates) | How exams are administered by accredited examiners | Check at write time |
| RIC-9 (Call Sign Policy) | Call sign prefixes and formats | Check at write time |
| Health Canada **Safety Code 6** + ISED **RSS-102** | Radio-frequency (RF) exposure limits | Check at write time |
| ISED **CPC-2-0-03** | Antenna system siting and land-use consultation | Check at write time |
| [Radio Amateurs of Canada (RAC)](https://www.rac.ca/) band plans | Voluntary band-usage conventions (not law) | Check at write time |

**Rules for regulatory content:**

- **Never state a regulatory fact from memory.** Fetch the current ISED document with WebFetch at write time, cite it inline, and name its issue or date. ISED revises these documents, and a stale number published confidently is the worst failure this site can have.
- **Law vs convention.** RBR-4 is law, and a RAC band plan is a gentlemen's agreement. Every frequency statement must say which one it comes from. "The 2 m band is 144–148 MHz" (RBR-4) is not the same kind of claim as "FM simplex calling is on 146.520 MHz" (band-plan convention).
- **Re-verify on edit.** When touching a published article that states a regulatory number, re-check that number against the source.
- **Terminology.** In Canada, amateurs hold an **Amateur Radio Operator Certificate** with one or more **qualifications** (Basic, Basic with Honours, Advanced, Morse code). There is no separate station licence. Use "certificate" and "qualification" in regulatory contexts. "Licence" is fine colloquially (it's what people search for), but the first use in an article should say what the formal term is. Use Canadian spelling throughout: *licence* (noun), *license* (verb), *metre*, *colour*, *centre*.

### Verified facts (2026-09-30, from RIC-3 Issue 5 / RIC-1 / RBR-4 Issue 3; RBR-4 items re-read in full 2026-10-08, still Issue 3, July 2022)

These were checked for the site scaffold. Re-verify before publishing them in an article.

- The Basic exam has **100 questions**, one drawn from each of 100 topic areas. The pass mark is **70%**, and **80%+ is Basic with Honours**.
- **Basic** gives access to all amateur bands **above 30 MHz**. **Basic with Honours** adds all bands **below 30 MHz** (HF). **Morse code** (5 words per minute, 100% receiving pass mark) combined with Basic also gives HF access, and so does Basic combined with **Advanced** (RBR-4 Schedule I lists every band below 30 MHz as "B and 5, B/H, B and A", and every band above it as "B"; Schedule I runs from 135.7 kHz to 250 GHz, with a maximum bandwidth per band in Column II).
- **Advanced** is a separate **50-question** exam with a **70%** pass mark. It adds higher power, the right to build and modify transmitters, the right to set up repeaters and club stations, and remote control.
- **Power (RBR-4 section 10):** Basic: 250 W DC input "to the anode or collector circuit of the transmitter stage that supplies radio frequency energy to the antenna", or, as RF output "measured across an impedance-matched load", 560 W PEP for any single-sideband emission or 190 W carrier power for any other emission. Advanced: 1,000 W DC input, or 2,250 W PEP (SSB) / 750 W carrier. Section 10.1: an amplifier at the station "shall not be capable of exceeding by more than 3 dB" those limits. Quote RBR-4 directly when publishing this, because the definitions matter.
- **Identification (RBR-4 section 9):** "in English or French, at the beginning and end of each period of exchange of communication or test transmission, and at intervals of no more than 30 minutes throughout."
- **Other RBR-4 rules worth an article:** unmodulated carriers below 30 MHz only for brief tests; AM limited to 100% modulation; stations need a way to determine transmit frequency to crystal-calibrator accuracy and to indicate or prevent overmodulation (section 11); antenna siting follows CPC-2-0-03 (section 12); change of mailing address to ISED within 30 days (section 13).

## Site Boundaries: Radio vs Electronics

The exam's **B-004 Circuit Components** and **B-005 Basic Electronics and Theory** overlap heavily with [exploring_electronics](https://electronics.bradpenney.io). The no-repetition rule applies *across* sites too:

- **exploring_electronics owns** DC circuit theory: voltage, current, resistance, Ohm's law, series/parallel, reading schematics, resistor codes, general components, and microcontrollers. Radio articles **link to** these and never re-teach them.
- **exploring_radio owns** everything that only matters because of radio frequency: frequency and wavelength, alternating current (AC) as it applies to RF, reactance, resonance, tuned circuits, impedance matching, decibels, modulation, antennas, feedlines, propagation, interference, RF exposure, and operating.
- **The bridge pattern:** when an exam section needs DC basics, write a short radio-angle bridge ("the exam asks you to compute power in a dummy load, which is Ohm's law, covered on Exploring Electronics"), link out, and then add only what is radio-specific.
- If radio genuinely needs an electronics concept that exploring_electronics hasn't published yet, **flag it to Brad** as a gap on the electronics site rather than writing it here. It belongs there.
- Before writing any article in Radio Fundamentals, check exploring_electronics' `mkdocs.yaml` for what's published.

### "Before This" Prerequisites (Brad, 2026-10-01)

Readers need electricity before radio, and that material lives on exploring_electronics. Two mechanisms carry it:

- **`docs/start_here.md`** is the ordered path: each electronics article it depends on, a one-line "why it matters for radio", and the exam topics (question-bank IDs, e.g. `B-005-002`) it covers. When electronics publishes a page radio needs (inductors and capacitors, diodes, transistors), add a row there. Its figure is a clickable transit map from `illustrations/start_here.py`, inlined with a snippets `--8<--` line so its links work (an `<img>` kills links); keep its stops and numbers in sync with the table.
- **Every radio article's difficulty admonition names its prerequisites** in one sentence with absolute links, e.g. *"Before this: [Ohm's Law and Power](https://electronics.bradpenney.io/ohms_law/) and [AC vs DC](https://electronics.bradpenney.io/ac_dc/)."* Absolute `https://electronics.bradpenney.io/<slug>/` URLs only: htmlproofer can't check them, so confirm each slug exists in electronics' `mkdocs.yaml` nav (and isn't in its exclude glob) before linking. It's still one admonition, never a second box.
- **Two-way since 2026-10-08.** Radio is live, so electronics links to it sparingly (home card, network list, ac_dc, magnetism, circuit_foundations). Link only to live radio pages, and only where the reader is plainly heading toward radio.
- Topic numbers come from the question bank (`anki/basic_questions.json`), not memory: check a topic's actual questions before tagging an article with it.

## Content Architecture: Topics

Same model as exploring_electronics and exploring_cnc: **no tiers, no paywall**, organised purely by topic, with a per-article difficulty tag.

**The seven stable topics**, and the Basic syllabus sections (RIC-3 §5.1) each one carries:

| # | Topic | Scope | Exam sections |
|---|---|---|---|
| 1 | **Getting Licensed** | The certificate, qualifications, the exam, call signs, what each qualification permits, the Radiocommunication Act and RBR-4 | B-001 Regulations and Policies |
| 2 | **Radio Fundamentals** | Frequency, wavelength, AC/RF, reactance and resonance, decibels, modulation (AM, FM, SSB, CW), receivers and transmitters as block diagrams | B-004 Circuit Components, B-005 Basic Electronics and Theory (radio-specific parts only; see Site Boundaries) |
| 3 | **Antennas & Feedlines** | Dipoles, verticals, Yagis, coax, standing wave ratio (SWR), baluns, matching | B-006 Feedlines and Antenna Systems |
| 4 | **Propagation** | Ground wave, line of sight, the ionosphere, skip, solar cycle, VHF/UHF effects | B-007 Radio Wave Propagation |
| 5 | **On the Air** | Repeaters, simplex, phonetics, Q-codes, contacts, nets, logging, emergency communications | B-002 Operating and Procedures |
| 6 | **Station & Safety** | Station assembly, power supplies, grounding and bonding, lightning, RF exposure, towers, interference and filtering | B-003 Station Assembly, Practice and Safety; B-008 Interference and Suppression |
| 7 | **Digital Modes & SDR** | Beyond the exam: APRS, FT8, Winlink, software-defined radio (SDR) receivers | (none, post-licence) |

**Practical Tools** is a cross-cutting reference shelf (CHIRP radio programming, RTL-SDR receivers, antenna analysers, SWR meters, logging software, the ISED exam generator), **not** a topic. It gets its own top-level nav section.

**Navigation rules:**

- Nav is **topic-first**: each topic is its own top-level nav group. There's no tier wrapper.
- Add a topic to the nav **only once it has a published article**. Never show empty groups.
- **Every topic with two or more articles gets a landing page**, as on exploring_electronics (Brad, 2026-10-02): a flat `docs/<topic>.md` first in its nav group as `Overview`, articles in reading order grouped into stages with one-line hooks. The homepage links topic cards to landing pages rather than listing every article.
- **Directory stays flat** (`docs/*.md`, plus `tools/`) until a topic has about three or more articles.

**Suggested build order** (follows Brad's own exam study, not a publishing schedule): Getting Licensed first (it frames everything), then Radio Fundamentals → Antennas & Feedlines → Propagation → On the Air → Station & Safety. Digital Modes & SDR comes after Brad has a call sign. This is an ordering, not a timeline. No cadence commitments.

**Difficulty tags + exam tag:** every article carries a `!!! abstract "Beginner"` / `"Intermediate"` / `"Advanced"` admonition right under the H1. When the article covers exam material, that same admonition names the section, e.g. *"Covers Basic exam section B-006 (Feedlines and Antenna Systems)."* It's one admonition, never two stacked boxes.

- **Beginner**: no prior radio or electronics knowledge. Most exam-path articles are Beginner.
- **Intermediate**: assumes the Basic Qualification level of knowledge (or equivalent). Requires a **"Where You Might Have Seen This"** section that bridges to everyday technology (car radio, Wi-Fi router, phone signal bars, a garage door opener) or the reader's own on-air experience.
- **Advanced**: Advanced Qualification material (transmitter design, amplifiers, repeater systems) or deep technical treatment. Colleague-to-colleague.

## Flashcards: Per-Article Anki Decks (Brad, 2026-12-05)

Each article can end with its own small Anki deck, built by the shared builder in `../exploring_toolkit` (its README has the full rules). A reader adds an article's cards when they finish it, so their deck grows article by article. There is **no all-in-one deck**.

- **Card source:** `anki/articles/<slug>.py` (an `ARTICLE` plus `cards()`); site settings in `anki/site.toml`. Pilot: `decibels`.
- **Build:** `poetry install --with anki` once (the toolkit is pinned to a release tag in `pyproject.toml`), then `poetry run exploring-toolkit anki build . --dry-run`, then without `--dry-run`. CI runs `exploring-toolkit anki check .` and fails the deploy if a deck or block is stale. It writes `docs/downloads/<slug>.apkg` and the generated block `snippets/anki/<slug>.md`. Never hand-edit the block.
- **Placement:** the article includes the block with `--8<-- "snippets/anki/<slug>.md"` between its Quick Recap and What's Next, separated by `---` rules.
- **Same bar as the article, same edit:** when an article changes, its cards change with it. Concept cards in the article's own words; problem cards computed answer-first in exact numbers and checked a second way, with values in the article's realistic ranges.
- **Frozen once shipped:** `model_id`, `guid_namespace`, topic names, a published article's slug and title, card keys. Only ever raise a `variants` count.
- **As few cards as the article's ideas need, usually 10 to 15; never more than 20** (Brad, 2026-12-05; the builder enforces 20). One concept card per idea a reader should still know in six months, one problem card per calculation the article actually teaches. A reader adds every article's deck, and daily reviews run at roughly ten times the new cards per day, so each card has to earn its place. Pilots: ohms_law 14, decibels 13.
- **Retrofit over time**, article by article; `poetry run exploring-toolkit anki status .` lists which pages have decks.
- The guide page is `docs/tools/flashcards.md` (Practical Tools).
- **The exam-prep deck is separate (Brad, 2026-12-05).** The full ISED bank deck (`anki/build_deck.py`, page `tools/ised_basic_anki_deck.md`, nav label "Exam Prep: The ISED Question Bank") is a different job: the whole bank, worded as the exam words it, one download. Per-article decks never contain bank questions, and the two use different note types, GUID namespaces and top-level decks.

## Important Preferences

**Git Operations**: The user handles all git operations (commits, pushes, etc.) themselves. Do not commit or push changes.

**MkDocs Operations:** `poetry run mkdocs build --strict` is allowed for verification. `mkdocs serve` is allowed only as a short-lived test on a non-default port (not 3000, and not 8123, which is Home Assistant), never left running. The user handles real previews and all deploys.

**No devcontainer** on this site, matching exploring_cnc (Brad declined one for that hobby site).

---

## SEO Strategy and Publication Process

Same draft/publish workflow as the sibling sites.

### Required Metadata for Every Article

```yaml
---
date: "YYYY-MM-DD HH:MM"
title: "Title With a Colon: Must Be Quoted"
description: Compelling description for search results (150-160 chars ideal)
---
```

- `date:` is required on every article (RSS feed and sitemap `lastmod`).
- Quote any title containing a colon.
- Titles ≤60 characters, descriptions ≤160.
- Search terms people actually use belong in titles and descriptions: "ham radio", "amateur radio licence Canada", "Basic Qualification exam".

### The Exclude Plugin

The exclude plugin is **commented out in `mkdocs.yaml`** because no draft articles exist yet. When the first draft lands:

1. Uncomment the `exclude:` block and list each draft file path.
2. Record the list below.

**Current exclude configuration:** none (no drafts).

**Published pages:** `shack_safety.md` (S&S #2, 2026-12-08; B-003-018; CCOHS electrical, welding-electric [rescue order: call, don't touch, power off at panel/unplug, first aid] and lockout pages cached in .cache/src/; 30 V justified via NIOSH wet skin 1,000 Ω as quoted on electronics → 30 mA; NIOSH 20 mA = breathing paralysis, 100 mA = fibrillation, so the bank's '20 mA fatal' and 'heart' answers are two mechanisms (exam tip); switching-supply input caps ≥ 120·√2 ≈ 170 V; shock physics delegated to electronics voltage/current/capacitors; editorial pass 2026-12-21), `setting_up_a_station.md` (S&S #1 in reading order, 2026-12-08; B-003-001 + B-003-014; chain order from the bank, LPF/SWR/tuner detail delegated by link to curing_interference + swr_and_matching; speech-processor envelope illustrative 6%→16% avg/peak), `station_and_safety.md` (landing, map `ss`), `curing_interference.md` (S&S #2, 2026-12-07; B-008-005 + cures of 001/002; ISED Interference page 2025-08-22 and Cutting-through-interference pages 2025-10-24 cached in .cache/src/; schematics low_pass_pi, high_pass_t; stub 300/21.2 x 0.66 = 2.33 m), `why_interference_happens.md` (S&S #1, 2026-12-07; B-008-001/003/004 + mechanism of 002; ITU RR Art. 1 definitions via 47 CFR 2.1; computed key-click spectra, E = sqrt(30PG)/d, IM3 146.26 MHz), `getting_licensed.md` (landing page, transit map via `illustrations/landing_pages.py` + `transit.py` copied from electronics), `on_the_air.md` (landing, map `oa`), `logs_maps_and_time.md` (OtA #6; B-002-009; NRC CHU page; Halifax FN84fp, Auckland 259°/79° computed), `emergencies_on_the_air.md` (OtA #5; B-002-008; RAC ACS replaced ARES 2021, rac.ca/acs/), `morse_and_q_codes.md` (OtA #4; B-002-005/007; ITU-R M.1677-1 text in .cache/src/itu), `making_a_voice_contact.md` (OtA #3; B-002-002/003/004/006; RST from ARRL operating aid via acsu.buffalo.edu; sideband LSB<10 MHz/USB above stated as convention), `repeaters_and_simplex.md` (OtA #2; B-002-001 + simplex; RAC 2 m band plan Oct 2020, 600 kHz from segment pairing), amateurs_code.md gained its missing What's Next — On the Air COMPLETE, all B-002 covered, `propagation.md` (landing, map `pr`), `sun_and_propagation.md` (Prop #3, 2026-10-12; B-007-005 + SID + sporadic E/aurora/scatter; NOAA SWPC F10.7 [Penticton since 1947], radio blackouts, ionosphere pages — swpc.noaa.gov redirects to spaceweather.gov), `ionosphere_and_skip.md` (Prop #2; B-007-002/003/006 + HF parts of 004; UCAR scied region heights; hop geometry 2R·acos(R/(R+h))), `ground_and_line_of_sight.md` (Prop #1; B-007-001 + VHF parts of 004/007/008; 4/3-earth horizon 4.12(√h1+√h2)) — Propagation COMPLETE, all B-007 covered, `beam_antennas.md` (A&F #4, 2026-10-11; B-006-009/011/013; bank lengths = reflector 150/f, driven 143/f, director 136/f, loops 306/f; tower danger box) — A&F COMPLETE, all of B-006 covered, `dipoles_and_verticals.md` (A&F #3, 2026-10-11; B-006-007/008/010/012; power-line danger box; flags bank's 223 MHz 67 cm = 150/f vs 143/f), `antennas_and_feedlines.md` (landing, map `af`/ANTENNAS in landing_pages.py), `swr_and_matching.md` (A&F #2, 2026-10-11; B-006-005/006; schematic l_network), `feedlines.md` (A&F #1, 2026-10-11; B-006-001..004; Belden 8240/8267 datasheets saved .cache/src/belden/ [gzip-encoded PDFs: gunzip first]). A&F plan: feedlines → SWR & matching → dipoles/verticals/polarization (B-006-007/008/010/012) → beams: Yagis & quads (009/011/013). `transmitters_and_receivers.md` (Radio Fundamentals #6, 2026-10-11; B-003-002..006 + receiver parts of 010, 011-003/009/010/011, 013-001; superhet 455 kHz worked example; Radio Fundamentals plan COMPLETE), `modulation.md` (Radio Fundamentals #5, 2026-10-11; B-003-011/012/013 + mode/filter parts of 010; RBR-4 s.11 (AM ≤100%, overmodulation indicator) + Schedule I bandwidths; Carson's rule 16 kHz; receiver internals/AGC/sensitivity/IF/squelch left for the transmitters & receivers article), `resonance.md` (Radio Fundamentals #4, 2026-10-09; B-005-012 + trap B-006-008-010; schematics series_lc, parallel_lc; B-005 radio-owned topics now all covered), `reactance_and_impedance.md` (Radio Fundamentals #3, 2026-10-09; B-005-010; first radio schematic `schematics/circuits/rf_filter.py` — needs `poetry install --with schematics`), `radio_fundamentals.md` (landing page, map `rf` in landing_pages.py FUNDAMENTALS), `decibels.md` (Radio Fundamentals #2, 2026-10-09; B-005-008 + B-002-006 S-meter + B-006 dBi; IARU R1 HF Manager's Handbook 4.1.3: 6 dB/S-unit, S9 = −73 dBm HF; dipole 2.15 dBi; RBR-4 10.1 3 dB), `what_is_a_radio_wave.md` (Radio Fundamentals #1, 2026-10-09; B-005-007 + B-006-008 wavelength/speed; ITU RR Art. 2 via 47 CFR 2.101, SI brochure c; links out to electronics ac_dc/magnetism for frequency/period/fields). Radio Fundamentals plan, in order: what_is_a_radio_wave → decibels (B-005-008) → reactance & impedance (B-005-010) → resonance & tuned circuits (B-005-012) → modulation (CW/AM/SSB/FM) → transmitters & receivers (superhet; B-003 parts); landing page `radio_fundamentals.md` once 2+ articles. `antennas_and_neighbours.md` (Getting Licensed, 2026-10-08; CPC-2-0-03 Issue 6 July 2022 [live page confirmed current; DGSO-001-26 May 2026 proposes changes — portal, 3× radius — NOT yet in force, revisit], Safety Code 6 2015 Table 5, EMCAB-2 Issue 1 June 1994; B-001-023/024/025; flags SC6 not stating the 'body absorbs most' reason) — B-001 now fully covered across 6 articles, `who_enforces_the_rules.md` (Getting Licensed, 2026-10-08; Act ss. 2, 4(1), 5(1)(d)(j)(l), 5(2), 6(1), 8, 8.1, 9(1), 10(1)-(2), 15.1 [AMP: individual ≤$25,000, subsequent ≤$50,000], 15.11(2); Regs ss. 2, 38, 45; B-001-001/003), `across_borders.md` (Getting Licensed, 2026-10-08; ITU RR Art. 25 via ANCOM extract `.cache/src/ancom25.pdf` [ITU PDF blocks curl], Art. 5 regions via 47 CFR 2.104, RBR-4 ss. 3.2/6/7/9, RIC-3 s.8, Regs s.42, 47 CFR 97.107/97.115/97.119(g), UNCLOS art. 3; B-001-014/020/021), `what_you_may_say.md` (Getting Licensed, 2026-10-08; Regs ss. 39, 40, 44, 46–49, 54, Act definition + ss. 5(1)(l), 9, 9.1, 10, RBR-4 s.8, ITU RR 4.9; B-001-005 to 012; flags that s.39 says "licence" and that the bank's "amateur traffic may be divulged" isn't found in Act/Regs), `what_you_may_transmit.md` (Getting Licensed, 2026-10-08; RBR-4 sections 3–11 + Schedule I notes, B-001-013/015/016/017/018/019), `getting_your_certificate.md` (Getting Licensed, first article, in nav for review 2026-10-08; RIC-3 Issue 5, RIC-1 Issue 8, RIC-9, RBR-4, Regulations, ISED fees/how-to pages, RAC requirements), `index.md`, `tools/ised_basic_anki_deck.md` (2026-09-30), `amateurs_code.md` (On the Air, in nav for Brad's review 2026-10-02; first article). `start_here.md` (top of nav, in nav for review 2026-10-01; the electricity prerequisites path).

### The Anki Deck (rebuild when ISED publishes a new bank)

1. Download the delimited ZIP (`https://apc-cap.ic.gc.ca/datafiles/amat_basic_quest.zip`) and the PDF bank from ISED's downloads page; put the TXT in `anki/source/`.
2. `python3 anki/parse_bank.py <bank.pdf> anki/basic_questions.json` (needs poppler's `pdftotext`; must report 984-ish questions, 0 problems).
3. `poetry install --with anki && poetry run python anki/build_deck.py` — the delimited TXT is authoritative; PDF order is used only where the two agree.
4. Update `BANK_DATE`, the disputed-question list on the deck page, and the counts; re-run `python3 illustrations/anki_deck.py`.
5. The 2025-07-15 files disagree on 11 questions (listed on the deck page): the PDF misfiles the OCF-antenna question under B-003-019-008, omits "chassis ground", and adds "stereo amplifiers". Worth reporting to ISED's Amateur Radio Service Centre if Brad wants.

### How to Publish an Article

1. Complete the [Quality Standards Checklist](#quality-standards-checklist).
2. Remove the article's line from the exclude glob (the entire line, not commented).
3. Uncomment or add it in `nav:`, and uncomment its topic group if this is the topic's first article.
4. Update `docs/index.md`'s topic list.
5. `poetry run mkdocs build --strict`, then `grep -o '<loc>[^<]*</loc>' site/sitemap.xml | grep <slug>`.
6. Update the exclude/published lists above.

### SEO Checklist

- [ ] Frontmatter present (date, title, description), title unique
- [ ] All images have alt text
- [ ] Internal links point only to published articles; no "coming soon" links
- [ ] External links validated with WebFetch (ISED URLs move; re-check every one)
- [ ] One H1, hierarchical headings
- [ ] No duplicated content, on this site or exploring_electronics

---

## CRITICAL: No Repetition, Respect the Reader's Time

1. **Cross-link instead of repeating**, including across to exploring_electronics.
2. **Only repeat for a significantly different perspective**, and say what the new angle is.
3. **Progressive depth**: build on earlier articles without re-explaining them.
4. **Audit before publishing**: use the Explore agent to search this site *and* exploring_electronics for the concepts being explained.

---

## Project Structure

- `docs/`: Markdown content, flat (grouped by topic in nav)
  - `tools/`: Practical Tools reference shelf
  - `images/`: diagrams and photos; `images/schematics/` holds generated schematic SVGs
  - `stylesheets/extra.css`: shared brand layer (byte-identical across sites) + site-specific section
- `coverage/`: per-chapter coverage maps of the AVARC online Basic course (2026-12-05), with `README.md` as the index and source-use rules. Electronics-owned chapters (2, 3, 4A, 4B, 9, 10) live in `exploring_electronics/coverage/`. Mark rows ✅ as articles land
- `schematics/`: schemdraw source (see `schematics/README.md`)
- `branding/`: `make_logo.py` regenerates the mascot from the networking mascot (Oswald Bold, OFL, bundled). It writes `branding/exploring_radio.png`; copy it to `docs/images/` and the repo root. It takes ~2 min (per-pixel loop).
- `overrides/`: footer (Buy Me a Coffee), analytics hostname gate, sitemap `lastmod` from `date:`
- `mkdocs.yaml`, `pyproject.toml`

## Common Commands

```bash
poetry install
poetry run mkdocs build --strict
poetry run mkdocs serve -a 127.0.0.1:8471      # short-lived test only
poetry install --with schematics && poetry run python schematics/build.py
```

---

## Content Guidelines

### Tone and Style

- **Beginner**: mentor voice, warm but adult-to-adult. Physical analogies (water, ripples, springs, swings), no software analogies. Explain consequences before any risky step.
- **Intermediate**: peer-to-peer. Assumes Basic-level knowledge. Everyday-technology bridges.
- **Advanced**: colleague-to-colleague, standards and engineering depth.

**Hooks state the practice as a fact rather than guessing at the reader's history.** Write "Every repeater in Canada is listening on one frequency and talking on another," not "You've probably heard a repeater…". Don't write reader biography.

**Prose register:** follow the cross-site standards in memory. Em-dashes stay under 1 per 100 words, spell out every acronym on first use (radio is acronym-dense: SWR, CTCSS, PEP, SSB, VHF, APRS, all of them), use no generic `note` admonitions, never stack admonitions, and give every heading its own lead sentence.

**Required sections (every article):**

1. Opening hook with real-world context
2. **"Where You Might Have Seen This"** (Intermediate/Advanced only)
3. Core content with real frequencies, real numbers, worked calculations
4. Safety warnings where relevant
5. Practice exercises with nested solutions (`??? question` containing `??? tip "Solution"`)
6. Quick Recap
7. What's Next (above Further Reading)
8. Further Reading, by category: **Regulations** (ISED), **Band Plans & Clubs** (RAC), **Deep Dives**, **Related Articles** (including exploring_electronics)

### Radio-Specific Writing Guidelines

#### Transmitting Requires a Qualification

Anything that tells the reader to **transmit** must say, where the instruction first appears, that transmitting on amateur frequencies requires an Amateur Radio Operator Certificate with the right qualification for that band. Listening needs no certificate. Receiver projects (SDR, scanner listening, tuning in a repeater) are the right hands-on work for pre-licence readers, and articles should say so. Never suggest transmitting "just to test" without a qualification, and never suggest a handheld "works on" non-amateur frequencies (GMRS, FRS, marine, business bands) as if that were allowed. Out-of-band transmission is a real, common violation.

#### Safety: NEVER Skip These

Use `!!! danger` for life-safety hazards, with the *why* at Beginner:

- **Antennas and power lines**: the leading cause of death in the hobby. Any antenna-raising article states the fall-distance rule (the antenna must not be able to reach a power line if it falls, in any direction).
- **RF exposure**: cite Health Canada Safety Code 6 / ISED RSS-102. Higher power, higher frequency, and closeness to the antenna all raise exposure. Handhelds are held close to the eyes and head.
- **Towers and climbing**: fall protection, and never climb alone.
- **Lightning**: disconnect and ground feedlines. Explain what grounding does and doesn't protect.
- **High voltage** in linear amplifiers, tube equipment, and switching power supplies. Capacitors hold a charge after power-off.
- **Lithium batteries** in handhelds and portable packs.

Use `!!! warning` for equipment damage: transmitting into no antenna or a badly mismatched load, reverse polarity on a 13.8 V supply, overdriving an amplifier.

#### Numbers, Units, and Calculations

- SI units with symbols: kHz, MHz, GHz, W, mW, dB, dBm, Ω, m, cm. Write "146.520 MHz", not "146.52" or "146.52 megs".
- **Bands are named by wavelength and frequency together** the first time: "the 2 m band (144–148 MHz)".
- **Show every calculation as a worked example** (wavelength = 300 / f(MHz) in metres, dipole length, dB arithmetic), and **verify every computed number** with a quick Python check before publishing. State the approximation, such as the 0.95 velocity/end-effect factor in "half-wave dipole ≈ 143 / f(MHz) m", and where it comes from.
- Math follows the cross-site rule: no inline `$...$` in prose, and LaTeX only in display blocks for worked math.

#### Exam Material

- **The one exception is the Anki deck** (`docs/tools/ised_basic_anki_deck.md`, built by `anki/build_deck.py`), which reproduces the whole bank verbatim under ISED's non-commercial terms with the required attribution. Articles still never reproduce it.
- **Teach the concept, don't reproduce the bank.** Refer to question IDs (e.g., `B-006-003-001`) when useful, and paraphrase rather than quote whole questions. Practice exercises are original, exam-*style* questions.
- Every exam-path article ends its recap with **"On the exam"**: the specific facts the Basic exam tests from this section, verified against the current question bank's answers.
- When the question bank's expected answer is a simplification, teach the fuller truth *and* say what the exam wants. Don't leave a reader to fail a question because the site was more precise than the bank.

#### Call Signs and Phonetics

- Brad's own call sign becomes the worked example once he has one (record it here when issued). Until then, describe the *format* (prefix + digit + suffix, e.g. "VA1 plus a two- or three-letter suffix for Nova Scotia"), verified against RIC-9, and never present a made-up call sign as a real station. If an example is unavoidable, mark it as a format example.
- Use ITU phonetics (Alfa, Bravo, Charlie…, with the ITU spellings "Alfa" and "Juliett").

#### Diagrams

**No mermaid (Brad, 2026-09-30).** Figures are hand-built 3D-lit SVGs generated by Python scripts in `illustrations/<page>.py`, in the house style from exploring_electronics' `illustrations/conductors_and_insulators.py` (lit spheres, glassy shells, panels, gloss, perspective). Use as many figures as a page can carry. The mermaid notes below are superseded.

- **Mermaid**: block and logical diagrams (transmitter/receiver chains, repeater offset flow, station layout, propagation paths as structure). Use structural shapes (branches, hubs, decision trees) and never linear A→B→C restatements. Avoid nested subgraphs.
- **schemdraw schematics**: real circuits (tuned circuits, filters, a dipole feed). Always build through `site_drawing()` in `schematics/style.py` (warm ink for the light maker theme). schemdraw has antenna and ground elements.
- **SVG illustrations**: for things neither tool draws well (waveforms, standing waves, ionospheric skip geometry), generated SVG in the shared palette; `render_all()` runs it through `illustrations/relight.py` for the light maker page (2026-12-21).
- **Photos**: real gear and real builds (Brad's, once he has them). In Beginner articles, put the photo first and then the schematic.

**Mermaid colour scheme (shared with the other sites):**

- Standard Node (Slate 800): `fill:#2d3748,stroke:#cbd5e0,stroke-width:2px,color:#fff`
- Highlighted Node (Amber 600): `fill:#d97706,stroke:#cbd5e0,stroke-width:2px,color:#fff`
- Darker Node (Slate 900): `fill:#1a202c,stroke:#cbd5e0,stroke-width:2px,color:#fff`
- Warning/Danger (Red 600): `fill:#c53030,stroke:#cbd5e0,stroke-width:2px,color:#fff`
- Success/Output (Green 700): `fill:#2f855a,stroke:#cbd5e0,stroke-width:2px,color:#fff`

#### Software and Tools

Command line first, with minimal GUIs, following the cross-site rule. For radio that means CHIRP's CLI where it's practical, `rtl_sdr`/`rtl_fm`, and Linux-native tools, with GUI tools named honestly when no CLI equivalent exists (WSJT-X for FT8, for example). Cross-link Exploring Linux for anything shell-related.

### Article Layouts by Type

**Concept articles** (What Is a Radio Wave?, Decibels, How the Ionosphere Works): hook → structural mermaid diagram → core explanation with worked numbers → card grid of variants/cases → safety → exercises → recap with "On the exam" → What's Next → Further Reading.

**Regulatory articles** (Getting Your Certificate, What Basic Lets You Do): hook → the rule, quoted and cited from the ISED source with its issue → *why* the rule exists → a table of privileges/limits → common misconceptions (including US-rule confusion) → exercises → recap with "On the exam" → What's Next → Further Reading (Regulations first).

**Hands-on articles** (Build a 2 m Dipole, Listen to a Repeater with an SDR): what you'll build → licence note (listen vs transmit) → parts list with exact values → worked calculation → step-by-step → verification (analyser/SWR reading, what "good" looks like) → troubleshooting (collapsible) → exercises → What's Next → Further Reading.

### Cross-Linking Strategy

- **exploring_electronics** is the primary sibling. Link for every DC/component concept (see Site Boundaries).
- **Exploring Linux** for SDR tooling and shell use.
- **Exploring Networking** for digital-mode concepts that are really networking (packet, APRS as a network, Winlink as store-and-forward).
- **Exploring Computer Science** for sampling, the Fourier transform, and encoding when SDR and digital modes need them.

---

## Quality Standards Checklist

**✅ Accuracy (non-negotiable on this site):**

- [ ] Every regulatory claim cited to a current ISED document, fetched at write time, with its issue/date
- [ ] Every frequency labelled as law (RBR-4) or convention (RAC band plan)
- [ ] Every computed number verified with a Python check
- [ ] "On the exam" facts match the current question bank's answer key
- [ ] No US rules presented as Canadian
- [ ] Transmit instructions carry the qualification note

**✅ Content Quality:**

- [ ] **No-repetition audit** across this site *and* exploring_electronics
- [ ] Opening hook states a practice/fact, not reader biography
- [ ] Safety addressed at the right tag level (never skipped)
- [ ] Practice exercises with nested solutions
- [ ] Quick Recap (+ "On the exam" for exam-path articles), What's Next, Further Reading

**✅ Tone and Formatting:**

- [ ] Correct voice for the difficulty tag; difficulty + exam section in one admonition under the H1
- [ ] Every acronym spelled out on first use
- [ ] Canadian spelling; "certificate"/"qualification" in regulatory contexts
- [ ] SI units with symbols; bands named with wavelength + frequency on first mention
- [ ] All code blocks have `title=` and `linenums="1"`
- [ ] Blank lines before all lists
- [ ] At least one structural mermaid diagram in every substantial article, in the slate/amber scheme
- [ ] Emoji limited (1–3, strategic)

**✅ Integration:**

- [ ] Links only to published articles; external links validated with WebFetch
- [ ] Referenced from the previous article's What's Next
- [ ] `docs/index.md` topic list updated

---

## Final Notes

The goal is an operator who **passes the Basic exam with Honours because they understand it**, then keeps going: building antennas, reading the bands, and helping when the power goes out. Err on the side of:

- Primary sources over summaries, and ISED over forums
- More safety context, especially antennas near power lines and RF exposure
- Showing the calculation rather than stating the answer
- Linking to exploring_electronics rather than re-explaining
