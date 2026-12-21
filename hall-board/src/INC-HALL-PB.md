---
doc_id: INC-HALL-PB
title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Product Brief"
subtitle: "What the HALL Board does for a screening"
layout: brief
doc_type: Product brief
board: "HALL Board"
board_version: "v1.0.0-rc.1"
applies_to: "HALL Board v1.0.0-rc.1"
revision: "1.8"
status: Preliminary
date: 2026-12-21
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md)", "Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md); every point checked against the design files, no number taken from a reviewer"]
approver: Kyriakos Liarakos (approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “HALL Board v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  The HALL Board connects the Inclusia Hub to the cinema hall and brings its power in. It talks to the house
  lights, the projector and the fire alarm, and it lets the box run from a normal adapter or a USB-C laptop charger.
  It is a prototype: the layout is complete and checked against the netlist and the part datasheets, and the first
  boards are ordered for bench tests.
keywords: [product brief, HALL Board, accessibility, cinema, DMX, USB-C, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: status wording, USB-C start caveat, isolation rating, fire-alarm timing as a target, block-diagram text, STEP file", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: readiness wording, [T] marker defined, source markers on the specification table, short glossary, plain screw instruction, block-diagram text as a list, STEP note (U605 missing), approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); source line names the board; pictures on the project page", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Wording of the note on pictures of the board; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-21, status: Preliminary, change: "Wording of the 1.3 entry in this revision history", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet (the source of every number on page 2)", rev: "1.9"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

### Name and one-line role

**Inclusia Hub HALL Board v1.0.0-rc.1**: the board that links the Inclusia Hub to the cinema hall and brings its power in. The Hub is an open-source box for accessible cinema screenings.

### In short

The HALL Board sits on top of the Hub's main board, at the back of the box. It talks to the house lights, the projector and the fire alarm. It also takes the box's power from a normal adapter or from a USB-C laptop charger. It is a prototype: the layout is complete and checked against the netlist and the part datasheets, and the first boards are ordered for bench tests.

### Picture

A block diagram is on page 2, and the outline drawing is in the datasheet INC-HALL-DS. The 3D model of the board is published as `Inclusia_HALL_Board_v1.0.0-rc.1_STEP.zip` (the USB-C controller U605 has no 3D model and is missing from it); pictures of the board are on the project page.

### Key features

- Numbers marked [C] are calculated, [D] come from part datasheets or design documents, and [T] are targets the design aims for. None are measured yet.
- Two ways to power the box: a 12–24 V adapter, or a USB-C charger of 60 W or more [C, INC-HALL-DS]. Starting the box from USB-C alone is the first bench test (T-PD-DB) and is not yet confirmed.
- With a 24 V adapter, a plugged-in USB-C charger stays ready as a live backup.
- House lights over DMX512, through an isolated output (isolator chip rated 5 kVrms for one minute [D]; this rating belongs to the chip, not to the board).
- Projector control over RS-232.
- Two contact inputs, for example the venue's fire alarm (a volt-free contact, or an isolated 5–24 V signal), and two relay contacts for venue signals.
- No processor and no software on the board itself: the Hub's main processor runs everything.

### What the board does for a screening

The Inclusia Hub lets every person at a screening choose how they follow the film: their own soundtrack language, audio description, subtitles, or sound sent straight to their earbuds or hearing aids. Everyone watches the same screening together.

A screening is more than the film. The lights go down, the projector starts, and if the fire alarm sounds, everyone must know at once. The HALL Board:

- **dims and raises the house lights** with the film, over the standard lighting cable (DMX);
- **talks to the projector** over its serial port;
- **reacts to the fire alarm**: the Hub is designed to mute the programme sound, bring the house lights to full, pause the film and show a message on the screen and on every phone within about half a second [T], so that people who cannot hear the alarm are told too. The firmware for this is not written yet. It works alongside the venue's fire safety and never replaces it;
- **runs from a laptop charger** when there is no adapter at hand (to be confirmed on the bench);
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

## Page 2: Specifications, status and contacts {#sec-page2}

### Key specifications

Table: Key specifications (copied from INC-HALL-DS; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Power inputs | Barrel jack 12–24 V (5.5 × 2.5 mm, centre +) [T]; USB-C PD, asks for 20 V at 3 A [C] |
| USB-C protection | On only between 18.0 and 22.0 V; current limit 4.04 A typical [C] |
| Hall interfaces | DMX512 out (isolated), RS-232, 2 contact inputs, 2 relay contacts (1 A at 30 V DC, safety extra-low voltage only) [D] |
| Link to the Hub | One 2 × 8 socket underneath; two chips on the Hub's I²C control bus, at addresses 0x76 and 0x4D [D] |
| Size | 104.6 × 56.3 mm, 4 layers, 113 parts, sits 11.04 mm above the main board [D] |

### Block diagram

![Simplified block diagram of the HALL Board in two bands, hall control and power inputs; the text version below gives the same content.](figures/block_diagram.svg)

Figure: What the HALL Board connects {#fig-pbblock}

**Text version.**

- Hall control: the link to the main board carries the DMX transmit line straight to the isolated DMX driver; the I/O expander switches that driver on.
- Hall control: a serial bridge drives the RS-232 output for the projector.
- Hall control: the I/O expander reads the two contact inputs and drives the two relays.
- Power: the barrel jack is wired straight to input 1 of the Power Board.
- Power: the USB-C port feeds a Power Delivery controller, then an electronic fuse, then input 2 of the Power Board.

### Status, licences and contact

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | v1.0.0-rc.1, release candidate. Design frozen; ordered 2026-12-13; under development; no measured values. Not for sale. |
| **Licences** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. |
| **Source** | EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “HALL Board v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk. |
| **Programme** | Entered in EasyEDA Spark 2026. |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.1 - Product Brief* (INC-HALL-PB, revision 1.8). EcoFrames non-profit organisation, Greece. |

### Words used

Table: Short glossary {#tab-pbwords}

| Word | Meaning |
|---|---|
| DMX (DMX512) | The standard cable signal that controls stage and house lights |
| RS-232 | An older serial cable link, still used to control many projectors |
| USB-C PD | USB-C Power Delivery: the charger and the device agree on a higher voltage, here 20 V |
| I²C | A short two-wire control bus between chips; each chip has its own address, such as 0x76 |
| Isolated | No wire connection across the part, so a fault on one side cannot reach the other |
| Electronic fuse (eFuse) | A chip that switches the power on and off and cuts it on overload |
| Volt-free contact | A switch contact that carries no voltage of its own, such as a fire-alarm relay contact |

### Warnings

> [!WARNING] This is a prototype for use inside the Inclusia Hub only. Fit and remove the board only with the box switched off, and screw all four mounting screws in before turning the power on. Relay contacts and inputs are for safety extra-low voltage only: never connect mains. Read the test plan INC-HALL-TP before the first power-up.

## Colophon {-}

- **Document**: INC-HALL-PB revision 1.8, Preliminary, 2026-12-21.
- **Source**: `docs_oshwlab/src/INC-HALL-PB.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.1 - Product Brief* (INC-HALL-PB, revision 1.8). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed these documents; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 21 Dec 2026. No measurements exist yet; values are calculated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
