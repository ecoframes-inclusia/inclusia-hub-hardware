---
doc_id: INC-HALL-PB
title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Product Brief"
subtitle: "What the HALL Board does for a screening"
layout: brief
doc_type: Product brief
board: "HALL Board"
board_version: "v1.0.0-rc.2"
applies_to: "HALL Board v1.0.0-rc.2 (layout of 24 Dec 2026, Gerber sha256 d07187e4…; not yet ordered)"
revision: "3.0"
status: Preliminary
date: 2026-12-27
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["rc.1 text: independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md), and Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md)", "rc.2 text: independent review by a separate Claude session, 23 Dec 2026 (REVIEW_r2.0.md, 42 findings); fixes in revision 2.1"]
approver: Kyriakos Liarakos (revision 3.0 approved 2026-12-27; revision 2.1 approved 2026-12-24; revision 2.0 approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "GitHub release hall-board-v1.0.0-rc.2 of https://github.com/ecoframes-inclusia/inclusia-hub-hardware (folder hall-board). The OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk, holds the board “HALL Board v1.0.0-rc.2” and follows when its page is published (OPEN). rc.1: release v1.0.0-rc.1 of the same repository"
summary: >-
  The HALL Board connects the Inclusia Hub to the cinema hall. It talks to the house lights, the projector and the
  fire alarm. Revision rc.2 takes all its power from the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 and has the projector's serial port on the
  board itself. It is a prototype design: the layout is complete and checked against the netlist and the part
  datasheets, and it is not ordered yet.
keywords: [product brief, HALL Board, accessibility, cinema, DMX, RS-232, relay, open hardware, Inclusia]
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
  - {rev: "2.0", date: 2026-12-21, status: Preliminary, change: "Revision for HALL Board v1.0.0-rc.2 (CHANGELOG_HALL_v1.0.0-rc.2.md). Power input removed (barrel jack, USB-C Power Delivery, eFuse, Power Board leads, live backup): the board now takes its power from the Motherboard v1.0.0-rc.2 and works only with it. RS-232 on an on-board DE-9 male (DTE) at the rear edge. Through-hole relays Panasonic TX2-5V. Size 79.4 × 51.0 mm plus a DE-9 tab. JLC Economic assembly, top side only, 67 parts; J611 fitted by the owner. Summary, features, specifications, block-diagram text, status, source line, glossary and warnings updated. rc.1 revision 1.8 stays valid for the rc.1 boards on order", by: HALL Board documentation session, ecn: "–"}
  - {rev: "2.1", date: 2026-12-24, status: Preliminary, change: "Fixes from the independent review of revision 2.0 (REVIEW_r2.0.md, 23 Dec 2026): source line names the GitHub release, OSHWLab page OPEN; schematic, 3D model and picture strip stated as published; fit result dated 21 Dec with the re-check after the Motherboard rc.2 changes OPEN; 260 °C rating marked [D; C]; wording 'designed only for' and 'everyone must be told'; related documents at revision 2.1. DMX output described as isolated against ground loops, not as a safety barrier. No change to the board", by: HALL Board documentation session, ecn: "–"}
  - {rev: "3.0", date: 2026-12-27, status: Preliminary, change: "Layout of 24 Dec 2026 (owner decisions of 24 Dec 2026): J602 moved to x 103.00, centred between the terminal blocks, DE-9 tab x 85-119; shell and board locks on their own nets CHASSIS_DE9_A and CHASSIS_DE9_B, joined by the shell and the case (screw posts hold the rear plate); revision strap U601 P17 = 1; Motherboard v1.0.0-rc.2 socket positions; file names and hashes of the new export; 27 Dec 2026: also designed for the Motherboard v1.0.0-rc.3 (checked on the design files of both boards); 5 V supply named PORT7, as on the Motherboard; circuit unchanged; schematic PDF of 27 Dec 2026 (4 pages)", by: HALL Board documentation session, ecn: "–"}
related:
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet (the source of every number on page 2)", rev: "3.0"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "3.0"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

Table: Which HALL Board goes with which Motherboard {#tab-pairing}

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this document) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (under development; rc.2 was ordered on 27 December 2026, rc.3 is for review and not ordered) | on the Motherboard; the HALL Board has none |
| v1.0.0-rc.1 | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2 (J201/J202)); its documents stay in release v1.0.0-rc.1 |

- **Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects the power to come in through the HALL Board.
- **HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches; the Power Board is then fed from the Motherboard v1.0.0-rc.2, and the firmware is planned to get a setting for this case.


### Name and one-line role

**Inclusia Hub HALL Board v1.0.0-rc.2**: the board that links the Inclusia Hub to the cinema hall. The Hub is an open-source box for accessible cinema screenings.

### In short

The HALL Board sits on top of the Hub's main board, at the back of the box. It talks to the house lights, the projector and the fire alarm. In this revision it has no power input of its own: it takes its power from the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, so it is designed only for these main boards. The projector's serial socket is now on the board, at the rear edge. It is a prototype design: the layout is complete and checked against the netlist and the part datasheets, and it is not ordered yet. The earlier revision rc.1 keeps its own documents.

### Picture

A block diagram is on page 2 (`figures/block_diagram.svg`). The outline drawing (`figures/board_outline.svg`) is in the datasheet INC-HALL-DS. The schematic (`Inclusia_HALL_Board_v1.0.0-rc.2_20261224_SCH.pdf`) and the 3D model (`Inclusia_HALL_Board_v1.0.0-rc.2_20261224_STEP.zip`) are published with this document set; their names and SHA-256 values are in the README of the `hall-board` folder. A picture strip of rc.2 is on the release page, captioned “a computer image made from its order files, not a photograph”.

### Key features

- Numbers marked [C] are calculated, [D] come from part datasheets or design documents, [E] are estimates and [T] are targets the design aims for. OPEN marks what is not yet known. None are measured yet.
- House lights over DMX512, through an output isolated against ground loops (isolator chip rated 5 kVrms for one minute [D]; this rating belongs to the chip, not to the board, and the board is not a safety barrier).
- Projector control over RS-232, on a 9-pin DE-9 male socket at the rear edge of the board, wired like a computer's serial port (DTE) [D]. No ribbon lead is needed.
- Two relay contacts for venue signals: through-hole Panasonic TX2-5V relays, change-over contacts, with both poles of each relay wired in parallel [D].
- Two contact inputs, for example the venue's fire alarm (a volt-free contact, or an isolated 5–24 V signal).
- Powered from the Motherboard v1.0.0-rc.2 through the 2 × 8 link underneath; no power input of its own.
- Every part that the factory solders in its reflow oven is rated for at least 260 °C [D; C: for the 1N4148W-7-F diodes the rating follows from their moisture level MSL 1], so the board fits the factory's simpler one-sided assembly.
- No processor and no software on the board itself: the Hub's main processor runs everything.

### What the board does for a screening

The Inclusia Hub lets every person at a screening choose how they follow the film: their own soundtrack language, audio description, subtitles, or sound sent straight to their earbuds or hearing aids. Everyone watches the same screening together.

A screening is more than the film. The lights go down, the projector starts, and if the fire alarm sounds, everyone must be told. The HALL Board:

- **dims and raises the house lights** with the film, over the standard lighting cable (DMX);
- **talks to the projector** over its serial port, with the cable plugged straight into the board's DE-9 socket;
- **reacts to the fire alarm**: the Hub is designed to mute the programme sound, bring the house lights to full, pause the film and show a message on the screen and on every smartphone, so that people who cannot hear the alarm are told too. This is a firmware function and has not yet run on a board. It works alongside the venue's fire safety and never replaces it;
- **switches venue signals** with its two relays, for example a "show running" lamp;
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

## Page 2: Specifications, status and contacts {#sec-page2}

### Key specifications

Table: Key specifications (from the rc.2 design files and INC-HALL-DS; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Power | From the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 only, through the link underneath: 5 V, 3.3 V, and 12 V for the contact inputs [D]. No power input of its own. Relay coils 28 mA each at 5 V [D] |
| Hall interfaces | DMX512 out (isolated); RS-232 on a DE-9 male socket (DTE) at the rear edge; 2 contact inputs; 2 relay contacts (relay rated 2 A at 30 V DC [D]; the design asks for 1 A at 30 V DC [T]; safety extra-low voltage only) |
| Link to the Hub | One 2 × 8 socket underneath, fitted by the owner; two chips on the Hub's I²C control bus, at addresses 0x76 and 0x4D [D]. Designed only for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 |
| Size | 79.4 × 51.0 mm, plus a 34 mm wide tab at the rear that carries the DE-9 (56.8 mm deep with the tab) [D, C]; 4 layers [D]; sits 11.04 mm above the main board [D] |
| Assembly | 67 parts on 29 parts-list lines, fitted by JLCPCB on the top side only (Economic assembly) [D]; every reflowed part rated at least 260 °C [D; C] |

### Block diagram

![Simplified block diagram of the HALL Board: the link to the main board and the four hall interfaces; the text version below gives the same content.](figures/block_diagram.svg)

Figure: What the HALL Board connects {#fig-pbblock}

**Text version.**

- Link: the 2 × 8 socket to the Motherboard (v1.0.0-rc.2 or v1.0.0-rc.3) brings in the power (5 V, 3.3 V and 12 V) and the DMX transmit line. The I²C control bus runs in both directions. One shared interrupt line goes back to the Motherboard; the drawing names it without an arrow.
- Hall control, one direction: the DMX transmit line goes straight to the isolated DMX driver and on to the DMX connector; the I/O expander switches that driver on.
- Hall control, both directions: data runs between the serial bridge, the RS-232 driver and the DE-9 socket for the projector.
- Hall control, one direction: the two contact inputs come in from their terminal block through opto-couplers to the I/O expander; the I/O expander drives the two relays, whose contacts go to their terminal block.

### Status, licences and contact

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | v1.0.0-rc.2, release candidate, layout of 24 Dec 2026 (serial socket centred, its shell on its own net, a revision mark; the 21 Dec layout was never made). Checked on 21 Dec 2026: netlist compared with rc.1, Gerber net check with 0 opens and 0 shorts, pre-order inspection passed, fit on the Motherboard v1.0.0-rc.2 passed (check of 21 Dec; the Motherboard rc.2 has changed since, and the fit check is to be repeated: OPEN). Not yet ordered; no measured values. Not for sale. rc.1 boards keep the rc.1 documents. |
| **Licences** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. |
| **Source** | GitHub release hall-board-v1.0.0-rc.2, https://github.com/ecoframes-inclusia/inclusia-hub-hardware (folder `hall-board`). The OSHWLab project page https://oshwlab.com/info765/project_vvfmarmk (board “HALL Board v1.0.0-rc.2”) follows when it is published (OPEN). |
| **Programme** | Part of the Inclusia Hub entry in EasyEDA Spark 2026 (rc.1 boards are ordered from the board maker; rc.2 is the current design). |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Product Brief* (INC-HALL-PB, revision 3.0). EcoFrames non-profit organisation, Greece. |

### Words used

Table: Short glossary {#tab-pbwords}

| Word | Meaning |
|---|---|
| DMX (DMX512) | The standard cable signal that controls stage and house lights |
| RS-232 | An older serial cable link, still used to control many projectors |
| DE-9 | The 9-pin, D-shaped socket used for RS-232 |
| DTE | Data terminal equipment: the pin wiring of a computer's serial port |
| I²C | A short two-wire control bus between chips; each chip has its own address, such as 0x76 |
| Isolated | No wire connection across the part. Here it keeps the grounds of the venue's DMX lighting and of the Hub apart, against ground loops; it is not a safety barrier |
| Change-over contact | A relay contact with three terminals: common, normally open and normally closed |
| Volt-free contact | A switch contact that carries no voltage of its own, such as a fire-alarm relay contact |

### Warnings

> [!WARNING] This is a prototype for use inside the Inclusia Hub only, on a Motherboard v1.0.0-rc.2 or v1.0.0-rc.3. The board has no power input of its own and is designed only for these main boards. Fit and remove the board only with the box switched off, and screw all four mounting screws in before turning the power on. Relay contacts and inputs are for safety extra-low voltage only: never connect mains. Read the test plan INC-HALL-TP before the first power-up.

## Colophon {-}

- **Document**: INC-HALL-PB revision 3.0, Preliminary, 2026-12-27.
- **Source**: `docs_rc2/src/INC-HALL-PB.md`, made into HTML and PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Product Brief* (INC-HALL-PB, revision 3.0). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed the rc.1 documents; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published. Revision 3.0 was approved on 27 Dec 2026; revision 2.1 was approved on 24 Dec 2026 and revision 2.0 on 21 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
