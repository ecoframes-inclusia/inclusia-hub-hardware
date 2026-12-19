---
doc_id: INC-MB-PB
title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Product Brief"
subtitle: "What the Motherboard does for a screening"
layout: brief
doc_type: Product brief
board: "Motherboard"
board_version: "v1.0.0-rc.1"
applies_to: "Motherboard v1.0.0-rc.1"
revision: "1.4"
status: Preliminary
date: 2026-12-19
lang: en-GB
language_name: English
authors: ["Motherboard documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Not yet reviewed (independent review planned)"]
approver: "Kyriakos Liarakos (approved 2026-12-19)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Motherboard v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  The Motherboard is the main board of the Inclusia Hub. It carries the processor and joins everything else: seven
  card slots for audio, radio and screen cards, the network, a USB service port, a memory card, the front panel, the
  fan and the HALL Board. It is a prototype: the layout is complete and checked against the netlist and the part
  datasheets, and the first boards are being prepared for bench tests.
keywords: [product brief, Motherboard, accessibility, cinema, ESP32-P4, card slots, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-19, status: Preliminary, change: "First issue", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-19, status: Preliminary, change: "Related documents brought up to date (DS 1.1, TP 1.1, AR 1.1, BG 1.2); no content change", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-19, status: Preliminary, change: "Related documents at the design state SL8D (DS 1.2, TP 1.2, AR 1.2, BG 1.3); no content change: the SL8D part changes do not alter what this brief states", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-19, status: Preliminary, change: "Release set of 19 Dec 2026: related revisions updated; no technical change", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-19, status: Preliminary, change: "Release revision: public source location set (OSHWLab project of the Inclusia Hub, board Motherboard v1.0.0-rc.1); approved for publication by the project lead on 2026-12-19", by: Motherboard documentation session, ecn: "–"}
related:
  - {id: INC-MB-DS, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Datasheet (the source of every number on page 2)", rev: "1.4"}
  - {id: INC-MB-BG, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
  - {id: INC-MB-TP, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.4"}
  - {id: INC-MB-AR, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.4"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

### Name and one-line role

**Inclusia Hub Motherboard v1.0.0-rc.1**: the main board of the Inclusia Hub, which carries the processor and joins all the other boards and cards. The Hub is an open-source box for accessible cinema screenings.

### In short

The Motherboard lies at the bottom of the box. The Power Board plugs into its side, the cards stand in its seven slots, and the HALL Board sits above its rear part. It runs the whole Hub through one processor module. It is a prototype: the layout is complete and checked against the netlist and the part datasheets, and the first boards are being prepared for bench tests.

### Picture

A block diagram is on page 2. The front page of the schematic shows a top view of the board drawn from its manufacturing files. The 3D model is published as `Inclusia_Motherboard_v1.0.0-rc.1_STEP.zip`.

### Key features

- Numbers marked [C] are calculated and [D] come from part datasheets or design files. None are measured yet.
- One processor for the whole Hub: an ESP32-P4 module (Waveshare ESP32-P4-Core-32MB) [D].
- Seven card slots in the Raspberry Pi 40-pin order. Each slot has its own switched 5 V with a current reading and its own 3.3 V supply; four slots can also give 12 V [D]. A card's signal lines stay switched off until the processor has read what the card is [D].
- Three digital audio buses (TDM A, B and C) run to the cards [D].
- A 3-port network switch: a network socket at the back, one port to the card in slot S7, one to the processor [D].
- A USB-C service port at the back: a laptop reaches the processor's console and its USB port through a USB hub on the board [D].
- A microSD card slot, a fan controller with temperature sensors, and current monitors on every slot [D].
- A front-panel header for buttons, a rotary knob, a talk button and lights, and a plug for extra I²C sensors [D].

### What the board does for a screening

The Inclusia Hub lets every person at a screening choose how they follow the film: their own soundtrack language, audio description, subtitles, or sound sent straight to their earbuds or hearing aids. Everyone watches the same screening together.

The Motherboard is where these choices meet. It:

- **carries the sound**: the audio cards in its slots exchange many channels with each other over the three audio buses, so one soundtrack can go to many listeners at once;
- **powers and watches each card**: it switches on a slot's power when a card is plugged in, connects the card's signal lines only after it has read what the card is, and reads each slot's current;
- **connects the Hub** to the venue network, to a laptop for set-up and to the hall equipment through the HALL Board;
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

## Page 2: Specifications, status and contacts {#sec-page2}

### Key specifications

Table: Key specifications (from the design files; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Power input | From the Power Board through a 40-pin header: eight 5 V ports and one 12 V port [D] |
| Board rails | Processor rail about 3.39 V and logic rail about 3.33 V, each from its own step-down converter [C] |
| Processor | ESP32-P4 module, fitted by hand after assembly [D] |
| Card slots | 7, Raspberry Pi 40-pin order; switched 5 V and own 3.3 V per slot; 12 V on slots S1, S2, S4 and S6 [D] |
| Interfaces | Ethernet 10/100 (RJ45), USB-C service port, microSD, fan header, front-panel header, I²C sensor plug, HALL Board link [D] |
| Size | 185.2 × 125.3 mm, 8 copper layers, 652 parts, 629 of them placed by the assembler [D] |

### Block diagram

![Block diagram of the Motherboard in two bands: power, processor and interfaces at the top, the seven card slots below; the text version below gives the same content.](figures/block_diagram.svg)

Figure: What the Motherboard connects {#fig-pbblock}

**Text version.**

- Power: the Power Board feeds the Motherboard through the 40-pin header J101. Two step-down converters make the processor rail VMOD and the logic rail V3V3.
- Processor: the ESP32-P4 module U201 drives three audio buses, the UARTs, an SPI bus and two I²C buses, and it connects to the network, USB and microSD.
- Network: the 3-port switch U501 links the processor, the RJ45 socket at the back and the card in slot S7.
- USB: the USB-C service port feeds a USB hub, which reaches the processor's USB port, its console through a USB-to-UART bridge, and its USB serial/JTAG port.
- Control: an I²C tree with 2 multiplexers reaches 9 I/O expanders, 6 current monitors, 3 temperature sensors, the fan controller and the sensor plug.
- Slots: each of the seven slots has its own 5 V switch, 3.3 V regulator, I/O expander and signal buffers; 12 V is available on four slots.

### Status, licences and contact

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | Release candidate v1.0.0-rc.1; under development; no measured values. Not for sale. |
| **Licences** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. |
| **Source** | EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Motherboard v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk. |
| **Contact** | EcoFrames non-profit organisation, Greece. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub Motherboard v1.0.0-rc.1 - Product Brief* (INC-MB-PB, revision 1.4). EcoFrames non-profit organisation, Greece. |

### Words used

Table: Short glossary {#tab-pbwords}

| Word | Meaning |
|---|---|
| Card | A plug-in board that stands in one of the Motherboard's slots, such as the Audio IN Card |
| TDM | Time-division multiplexing: many audio channels share one set of wires, each in its own time slot |
| I²C | A short two-wire control bus between chips; each chip has its own address |
| Step-down converter | A circuit that turns a higher voltage into a lower one with little loss |
| USB hub | A chip that lets one USB cable reach several USB devices |
| ESP32-P4 | The processor chip on the module that runs the Hub |

### Warnings

> [!WARNING] This is a prototype for use inside the Inclusia Hub only. Fit or remove the Motherboard, the HALL Board and the Power Board lead only with the box switched off. Never connect mains to any connector of the board. Read the build note INC-MB-BG before fitting the processor module.

## Colophon {-}

- **Document**: INC-MB-PB revision 1.4, Preliminary, 2026-12-19.
- **Source**: `docs_oshwlab/src/INC-MB-PB.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Motherboard v1.0.0-rc.1 - Product Brief* (INC-MB-PB, revision 1.4). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 19 Dec 2026. No measurements exist yet; values are calculated or from datasheets and design files, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
