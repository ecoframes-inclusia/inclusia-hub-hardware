---
doc_id: INC-AOUT-PB
title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief"
subtitle: "What the Audio OUT Card does for a screening"
layout: brief
doc_type: Product brief
board: "Audio OUT Card (eight balanced XLR line outputs, operator headphone output, TDM input)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio OUT Card v1.0.0-rc.1"
revision: "1.5"
status: Preliminary
date: 2026-12-28
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, see the colophon)"]
reviewers: ["Sophia Papachristou, independent review (AI-assisted, see the colophon)"]
approver: Kyriakos Liarakos (project owner)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio OUT Card v1.0.0-rc.1” (schematic INC-AOUT-SCH, PCB INC-AOUT-PCB), https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  The Audio OUT Card sends the sound of the Inclusia Hub out of the box: to amplifiers, hearing loops,
  assistive-listening transmitters or a mixing desk, and to the operator's headphones. Every output stays
  muted until the Hub switches it on. Preliminary. Under development;
  no measured values.
keywords: [product brief, Audio OUT Card, line output, XLR, PCM1690, headphone output, audio description, hearing loop, assistive listening, accessibility, cinema, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-14, status: Preliminary, change: "First issue, from the design files", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio OUT card Rev A, AOUT card, OUT_card, PCB1); PhotoMOS changed to photorelay (Toshiba's term for the TLP172AM); the schematic, 3D model, placement list and assembly drawing files renamed to match; the schematic re-exported from the renamed project with the standard title block and a name line on every sheet, and two outdated sheet notes corrected (headphone gain −0.513; CS2100 note); the printed mark quoted with single spaces. No design, value or order change.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-15, status: Preliminary, change: "r1.2: naming corrections after r1.1 (former names: see 1.1): company name EcoFrames non-profit organisation; the printed mark quoted in full; official titles in the citation and the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance in the form used for all Inclusia Hub documents; order, review and approval dates and statements removed; safety notes of the README added as a box; related documents at revision 1.5. No change to the board", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical change: the firmware cap of the headphone level is −12 dB, not −3 dB, until the temperature of the headphone amplifier U1201 is measured (INC-AOUT-TP step 10.4), because U1201 is close to its 300 mW package rating at full scale (calculated 277 mW); the values that depend on the cap follow", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical text change: the card fits every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AOUT-DS, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Datasheet", rev: "1.5"}
  - {id: INC-AOUT-AR, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.5"}
  - {id: INC-AOUT-TP, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.5"}
  - {id: INC-AOUT-BG, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## What the card is and who it helps {#sec-page1}

**Inclusia Hub Audio OUT Card v1.0.0-rc.1**: the plug-in card that sends the sound of the Hub out of the box. The Hub is an open-source box for accessible cinema screenings: *one screening for everyone*. The other documents are listed in @sec-page3. Marks: [D] datasheet or design document, [C] calculated, [E] estimated, [T] design target; OPEN: not settled yet.

### What the card does for a screening

At an accessible screening, several sound streams run at once: the film sound, audio description and interpretation into other languages. The Hub mixes them; the Audio OUT Card sends each mix, on its own balanced line output, to the equipment that brings it to the people who use it.

- **Blind and partially sighted people** follow the film with audio description, through an assistive-listening transmitter and personal receivers fed from one output.
- **Deaf and hard-of-hearing people** who use hearing aids or cochlear implants with a telecoil, or assistive-listening receivers, get the sound from a hearing-loop driver or a transmitter on another output.
- **People who follow the film in another language** get the interpretation on its own output and transmitter channel.
- **The hall** gets the film sound through an amplifier and speakers, or the venue's mixing desk.
- **The operator** checks any of this on headphones from the operator output.

The Hub sets which mix goes to which output (planned firmware; OPEN). The card is **open hardware**: anyone can build, repair and adapt it.

### What the card connects to

- **The Hub motherboard**, through the right-angle 2 × 20-pin slot header J101 on the bottom edge [D]. It plugs in vertically, in every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, once that slot's 12 V jumper is fitted; usual place S2 [D]. The slot brings digital audio (TDM), I²C control, 5 V and 12 V; the 12 V needs the slot's 12 V jumper link fitted on the motherboard [D]. An ID memory tells the Hub what the card is and the power it needs [D].
- **Eight XLR sockets on the back panel**, through four 4-pin leads, two channels per lead [D]. The cable shield is joined to the chassis at the XLR socket only [D].
- **The operator headset jack** (3.5 mm, left wall of the Hub [D]), through one 4-pin lead [D]: the sound of outputs 7 and 8 [D]. Its microphone goes to the Audio IN Card.

## Key facts and overview {#sec-page2}

Table: Key facts of the Audio OUT Card (from INC-AOUT-DS, which names each source; none measured yet) {#tab-pbspec}

| Item | Value |
|---|---|
| Outputs | 8 balanced line outputs, XLR on the back panel, wired to the card [D] |
| Output level | Target +15 dBu at 0 dBFS into 10 kΩ [T]; +15.39 dBu unloaded, +15.24 dBu into 10 kΩ, +14.87 to +15.75 dBu into 10 kΩ over part tolerances [C]; about +13.5 dBu into 600 Ω [C] |
| Frequency response | −0.16 dB at 20 kHz (output filter −0.12 dB [C], converter −0.04 dB [D]); −3 dB at 4.1 Hz into 10 kΩ and 46 Hz into 600 Ω, at worst 4.8 Hz and 54 Hz [C] |
| Headphone output | 1 stereo output, same sound as outputs 7 and 8 [D]; about 0.46 V rms into 32 Ω at full level [C]; the Hub starts at −12 dB and allows no more until the amplifier's temperature is measured [D] |
| Audio in | TDM, 8 × 32-bit slots, 24-bit, bit clock 12.288 MHz, 48 kHz [D]; TI PCM1690 digital-to-analogue converter (DAC) [D] |
| Muting | 18 photorelay switches (TLP172AM): 2 per output, 2 for the headphones; open, so muted, without power [D]; all mute when 12 V falls below 9.80–10.60 V [C] |
| Power from the slot | 12 V: about 212 mA busy, about 343 mA worst case [C], within the declared 250 mA busy and 380 mA peak [D]. 5 V: 0.067 A busy, 0.232 A peak [C], declared 80 mA and 240 mA [D] |
| Board | 65.0 × 100.0 × 1.6 mm, 6 layers, gold-flash (ENIG) finish [D]; 422 parts in 59 lines of the parts list (BOM), top side only [D] |

![Block drawing in three parts. On the left, the Hub motherboard mixes film sound, audio description and interpretation into eight channels and sends them as TDM digital audio, I²C control and 5 V and 12 V power to the slot header J101 of the Audio OUT Card (usual place slot S2; S1 to S7 possible). Inside the dashed card edge, the audio goes from J101 to the eight-channel DAC PCM1690, then to eight balanced output stages OPA1612, then through mute switches, two per output, to the back panel. A second path takes outputs 7 and 8 from the DAC to the headphone amplifier and its own mute switches, then to the headset jack on the left wall. Below, the I/O expander and ID memory receive the I²C control and switch the mute switches on; the supplies and the 12 V supervisor receive the power and mute all outputs when 12 V is low. On the right, the back panel with eight XLR line outputs feeds an amplifier and hall speakers, a hearing-loop driver, an assistive-listening transmitter, and a mixing desk or recorder; the headset jack feeds the operator headphones. A legend tells power, audio, control and the card edge apart by line style. The text version below gives the same content.](figures/pb_overview.svg)

Figure: How the Audio OUT Card sits in the Hub and what plugs into it {#fig-pboverview}

**Text version.** Hub motherboard → slot header J101 (usual place slot S2; S1 to S7 possible): TDM audio, I²C, 5 V and 12 V. On the card: DAC (digital-to-analogue converter, PCM1690) → 8 balanced output stages (OPA1612) → mute switches, 2 per output → 8 XLR outputs, back panel → amplifier, hearing-loop driver, transmitter, mixing desk or recorder. DAC outputs 7 and 8 → headphone amplifier → mute switches → headset jack, left wall → operator headphones. I²C → I/O expander (a chip with extra on/off lines: mute, 12 V sense, lights) and ID memory; the expander unmutes the switches. 5 V and 12 V → supplies and 12 V supervisor (a chip that watches the 12 V supply), which mutes all outputs when 12 V is low.

**Words used.** *Balanced*: two signal wires and a shield; it rejects hum picked up on the cable. *XLR*: the round, locking three-pin audio connector. *Line level*: the level between audio devices. *dBu*, *dBFS*: units of audio level; 0 dBFS is the full digital level. *Ω, kΩ*: ohm and kilohm, units of resistance; 10 kΩ is a usual line input, 600 Ω a heavier, older one. *V rms*: the effective value of an alternating voltage. *TDM*: one wire set that carries several audio channels in turn. *photorelay*: a switch with no moving parts, worked by a small built-in light. *Hearing loop*: a wire loop around the hall that sends sound to hearing aids with a telecoil. *Phantom power*: 48 V [D] sent down a cable by a microphone input. *I²C*: a two-wire control bus.

## Safety, status and documents {#sec-page3}

> [!WARNING] **Safety notes for the Audio OUT Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Take the headset off before the box is switched on or off: at power-off a step of up to about 5.4 V (calculated) can reach the headphones even when they are muted (to be measured).
> - XLR outputs 7 and 8 and the headphones share one digital level: raising one raises the other, and muting XLR 7 and 8 does not mute the headset.
> - Never feed phantom power into the outputs: that the card survives it, powered or not, is not proven yet.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

### Safety by design

- **Muted until the Hub says so.** Each output leg passes through a photorelay switch that is open, so muted, whenever it is not driven [D]. After any start or reset, resistors hold every mute line off; the Hub's unmute command is the only "go" [D].
- **Unmute after a wait.** The Hub unmutes the outputs no sooner than 16 s after the card's 12 V comes up, the headphones no sooner than 20 s [D], so that the capacitors that block steady voltage in each output have charged. By design no thump should reach speakers or ears (to be confirmed on the bench).
- **Silence at every frequency.** A muted switch alone still lets a faint trace of high-pitched sound through (about −40 dB at 20 kHz [C]), so the Hub also mutes the converter digitally, before it opens the switches.
- **Mute again when 12 V is missing.** A supervisor chip that watches the 12 V supply removes the drive of every mute switch when 12 V falls below 9.80–10.60 V [C]; a sense input tells the Hub "12 V missing" [D]. After a power loss or reset the card comes back muted, and the Hub repeats its start sequence [D].
- **Phantom power by mistake.** Two 100 V capacitors per leg [D] and clamp diodes, which divert excess voltage to the supply, are designed to stand 48 V phantom power fed into an output [C].
- **Hearing safety.** Headphone volume starts at −12 dB, with a user-set maximum; the Hub never goes above −12 dB until the temperature of the headphone amplifier is measured, because the amplifier is close to its 300 mW package rating at full scale (277 mW [C]) [D] (planned firmware). Until then the user can only turn the volume down from the start level.

Table: Status, licences, supporters, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | v1.0.0-rc.1 prototype, not for sale. Preliminary. Under development; no measured values. The parts list may still change (OPEN). |
| **Licences, source** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. Source: the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone” and the order files, https://oshwlab.com/info765/project_vvfmarmk. |
| **Supporters** | None named in this revision; the project lead sets the wording (OPEN). |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. Entered in EasyEDA Spark 2026. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief* (INC-AOUT-PB, revision 1.5). EcoFrames non-profit organisation, Greece. |

**Planned for the bench** (all OPEN; the steps are in INC-AOUT-TP): every audio figure (level, response, noise, distortion); the clock check (v1.0.0-rc.1 clocks the converter from the Hub's bit clock, with no separate clock chip [D]; if that adds distortion, the next board version adds the chip back); clicks at mute and unmute, power-off and 12 V loss while playing; 48 V phantom power into each output and a shorted XLR pin with phantom on; heat, every part at least 10 °C below its limit at 35 °C room temperature [T]; the Hub firmware's start and mute sequence, not yet run on a card. Not in INC-AOUT-TP: electromagnetic compatibility (EMC: not disturbing, and not being disturbed by, other equipment) and electrical safety, judged for the whole Hub (OPEN).

**Documents.** **INC-AOUT-PB** product brief (this document) · **INC-AOUT-DS** datasheet, the source of every number · **INC-AOUT-AR** design analysis and verification report · **INC-AOUT-TP** bring-up and test plan · **INC-AOUT-BG** build and ordering note. Files: `order_files/` (Gerber board-making files, BOM and placement file); `schematic/` (the schematic); `3d/` (3D model, STEP and zipped); `data/` (assembly drawing, capacitor-voltage table, all 434 placement positions: 422 fitted, 12 left empty [D]).

> [!WARNING] Prototype for use inside the Inclusia Hub only. Fit and remove the card with the box switched off. Never feed phantom power to the outputs on purpose. Read INC-AOUT-TP before the first power-up.

## Colophon {-}

- **Document**: INC-AOUT-PB revision 1.5, 2026-12-28, Preliminary.
- **Source**: `docs_oshwlab/src/INC-AOUT-PB.md`, built with `tools/docbuild.py` (INC-STD-DOC rev 0.1).
- **Tools**: markdown-it-py (Python 3.12), Microsoft Edge (headless), PyMuPDF; checked with veraPDF 1.30.3 (PDF/UA-1, PDF/A-2a); EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. Document: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0); hardware: CERN-OHL-S-2.0; scripts: MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief* (INC-AOUT-PB, revision 1.5). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. A prototype for use inside the Inclusia Hub; INC-AOUT-DS is the reference for every number.
