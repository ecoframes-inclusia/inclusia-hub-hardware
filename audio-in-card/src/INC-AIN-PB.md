---
doc_id: INC-AIN-PB
title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief"
subtitle: "What the Audio IN Card does for a screening"
layout: brief
doc_type: Product brief
board: "Audio IN Card v1.0.0-rc.1 (three XLR inputs with 48 V phantom, one headset mic input, TDM output)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio IN Card v1.0.0-rc.1"
revision: "1.7"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio IN Card v1.0.0-rc.1” (schematic INC-AIN-SCH, PCB INC-AIN-PCB; a copy of the released design), https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  The Audio IN Card brings live voices and line sound into the Inclusia Hub: an audio describer's or an
  interpreter's microphone, a presenter's headset or a mixing desk. The Hub sends it to every listener.
keywords: [product brief, Audio IN Card, microphone input, phantom power, XLR, TLV320ADC5140, audio description, assistive listening, accessibility, cinema, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, with two review rounds (AI-assisted; REVIEW_r1.0.md) applied", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Second round of the second-model review (AI-assisted, with the BOM and the netlist; REVIEW_r1.1.md): microphone load corrected to about 2.2 kΩ, the ID write-protect path documented, test limits for 4.1 and the production test, CMRR, fault and headset-detect steps, phantom wording after resets, registers and terms. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Parts change (decision IN-22, from the hardware inspector's finding F6 on revision 1.1): R206 is 10 kΩ instead of 100 kΩ and D402/D432/D462 are BAT46W (LCSC C7420332) instead of B5819W, so that diode leakage cannot hold the converter in shutdown. The order files are BOM_v3 and CPL_v3 (D402/D432/D462 at 180° for JLCPCB's part model); the Gerber is unchanged. Design source named: the board in the Inclusia Hub EasyEDA project", by: Inclusia Hub design team, ecn: "IN-22"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, Audio IN card, Rev A, IN_card, PCB1_1, Board1, PCB1, EasyEDA project “Inclusia Audio IN card”, Audio_IN_card_RevA_y11_STEP.zip, SCH_Audio_IN_card_2026-12-14.pdf). The schematic PDF is a new export from the renamed design: title block and one note line per sheet only, no change to parts or connections. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Audio OUT Card and Power Board written as their official names. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order, review and approval dates removed; related documents at their new revisions; technical text changes: box with the safety notes of the README and the schematic. No change to the board", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AIN-DS, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Datasheet (the source of every number on page 2)", rev: "1.7"}
  - {id: INC-AIN-TP, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

**Inclusia Hub Audio IN Card v1.0.0-rc.1**: the plug-in card that brings microphones and line sound into the Hub, an open-source box for accessible cinema screenings: *one screening for everyone*. **Status: Preliminary. Under development; no measured values.**

### Key features

Marks: [D] datasheet or design document, [C] calculated, [E] estimated, [T] design target; nothing is measured yet.

- **Three balanced inputs** on XLR sockets on the back of the Hub, for a condenser microphone, a dynamic microphone with an inline booster, or line sound up to +24 dBu [D].
- **48 V phantom power** per input, switched on one at a time by the Hub; off at every start-up [D].
- A **pad** per input, switched by a relay, lets one socket take a quiet microphone or a loud line signal [D].
- **One headset microphone input** from the Hub's 3.5 mm headset socket, with microphone bias [D].
- A four-channel audio converter, the TI TLV320ADC5140, sends all four inputs to the Hub as digital audio [D].
- Lights by the XLR sockets show where the Hub has switched phantom power on, as its screen does [D].
- An ID memory tells the Hub what card sits in the slot and how much power it needs [D].

### What the card does for a screening

An accessible screening often needs live voices: an audio describer for blind and partially sighted people, an interpreter for people who follow in another language, or a presenter. The Audio IN Card:

- **brings those voices into the Hub**, which sends them to the audience through its other cards: to headphones, to the hearing aids and earbuds of people who are hard of hearing, or to the hall;
- **takes the cinema's own sound** from a mixing desk as a line input, so it can reach every listener too;
- **is designed to be safe**: phantom power stays off until the Hub switches it on, and each input is designed to survive a cable plugged in or pulled out while phantom power is on [T] (no bench check yet);
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

Sound quality and noise are not measured yet (OPEN). There is no photograph of a built card.

**Words used.** *Phantom power*: 48 V sent down a microphone cable to power a condenser microphone. *XLR*: the round, locking three-pin microphone connector. *Pad*: a switch that lowers a loud signal. *dBu*: a unit of audio level. *TDM*: one wire set that carries several audio channels in turn. *Balanced*: two signal wires and a shield, which rejects hum picked up along the cable. *Inline booster*: a small adapter that takes phantom power and raises the level of a dynamic microphone. *I²C*: a two-wire control bus.

## Page 2: Specifications, status and contacts {#sec-page2}

Table: Key specifications (from INC-AIN-DS, which names each source; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Inputs | 3 balanced inputs (XLR on the back panel, wired to the card) and 1 headset microphone input [D] |
| Input level | Microphone level up to line level; up to +24 dBu with the pad switched in [D] |
| Phantom | 48 V nominal per input, switched per input, off at start-up; 45.9–48.4 V open circuit [C] |
| Audio out | Digital audio (TDM) to the Hub; first firmware release planned at 8 slots × 16 bit, 48 kHz [T] |
| Power | Slot 5 V: 109 mA busy [C], 300 mA peak (planned ID-record value) [D]. Slot 12 V, for phantom power only: about 179 mA with three microphones, about 242 mA in the worst case [C], under the 250 mA budget, with phantom switched on one input at a time [D] |
| Size | 65.0 × 100.0 × 1.6 mm, 4 layers, no mounting holes; 295 parts for factory assembly [D] |

![Two drawings. On the left, a block diagram of the Audio IN Card inside a dashed card edge: the headset input and the three XLR inputs on the left pass through microphone bias, protection, phantom feeds and pads to the four-channel converter, which sends digital audio to the Hub through the slot header J101 on the right; the Hub sends the clocks back. Below, 12 V from the slot feeds the fuse and the 48 V phantom supply, 5 V from the slot feeds a 3.3 V supply, and the control buses from the slot reach the I/O expander and the ID memory. On the right, the card outline, 65.0 by 100.0 millimetres, with the slot header on the bottom edge, and a legend that tells power, audio and control lines apart by line style. The text version below gives the same content.](figures/pb_overview.svg)

Figure: Block diagram (left) and overall size (right) of the Audio IN Card {#fig-pbblock}

**Text version.** Headset input 4 → mic bias and protection → converter; XLR inputs 1–3 → protection, phantom feed and pad relay → converter. The four-channel converter sends TDM audio through the slot header J101 to the Hub, which sends the clocks back. 12 V from the slot (≤ 0.25 A) → fuse and 48 V phantom supply → 48 V (≤ 47 mA) to the phantom feeds. 5 V from the slot (≤ 0.3 A) → 3.3 V supply → 3.3 V (≤ 45 mA) to the converter and logic; 5 V also drives the relay coils. The I²C and ID buses from the slot reach the I/O expander (phantom, pads, lights) and the ID memory. Card: 65.0 × 100.0 mm, slot header on the 65 mm bottom edge.

Table: Status, licences, supporters, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | Prototype v1.0.0-rc.1, not for sale. Preliminary. Under development; no measured values. Firmware not written. Conformity OPEN: EMC (EN 55032 class B, EN 55035) and phantom power (IEC 61938) are design targets. |
| **Licences, source** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. Source: the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone” (board “Audio IN Card v1.0.0-rc.1”) and the order files, https://oshwlab.com/info765/project_vvfmarmk. |
| **Supporters** | None named in this revision; the project lead sets the wording (OPEN). |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. Entered in EasyEDA Spark 2026. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief* (INC-AIN-PB, revision 1.7). EcoFrames non-profit organisation, Greece. |

> [!WARNING] Prototype for use inside the Inclusia Hub only. Fit and remove the card with the box switched off. Phantom power can harm some unbalanced line equipment: switch it on only for inputs with a microphone that needs it. Read INC-AIN-TP before the first power-up.

> [!WARNING] **Safety notes for the Audio IN Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Phantom power (about 47 V) can harm unbalanced line equipment and some ribbon microphones. Switch it on only for a microphone that needs it.
> - The phantom lights show the command, not the voltage. After phantom is switched off, the XLR pins need about 11 to 13 s to fall below 5 V (calculated): wait 15 s and measure before you touch them or plug in other equipment.
> - Before the first power-up, measure TP1005 (V51) to GND without power: about 509 kΩ. Above 550 kΩ, do not apply 12 V (feedback resistor R319 open).
> - TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. P48 can stay up for several seconds after power-off.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

## Colophon {-}

- **Document**: INC-AIN-PB revision 1.7. Status: Preliminary. Under development; no measured values.
- **Source**: `src/INC-AIN-PB.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief* (INC-AIN-PB, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
