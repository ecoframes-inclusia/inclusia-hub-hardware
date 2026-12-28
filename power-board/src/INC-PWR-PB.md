---
doc_id: INC-PWR-PB
title: "Inclusia Hub Power Board v1.0.0-rc.1 - Product Brief"
subtitle: "What the Power Board does for a screening, in two pages"
layout: brief
doc_type: Product brief
board: "Power Board"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Power Board v1.0.0-rc.1"
revision: "1.4"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  The Power Board keeps the Inclusia Hub running. It takes power from the wall adapter, makes it safe and
  steady, and shares it with every other board in the box. It is a prototype under development: the design is
  finished and checked, and there are no measured values yet.
keywords: [product brief, Power Board, accessibility, cinema, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-06, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Power Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-07, status: Preliminary, change: "Related documents at rev 1.1 (order files final7)", by: Power Board design session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-15, status: Preliminary, change: "r1.2: names aligned to the Inclusia naming standard 2026-12-14 (former names: Power board, PWR Power Board; files Power_Board_v1.0.0-rc.1_schematic_A3.pdf, power_board_v1.0.0-rc.1_20261206_final6.step, Power_board_v1.0.0-rc.1_STEP.zip); official titles; company name EcoFrames non-profit organisation; related documents at their current revisions. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-18, status: Preliminary, change: "Source line with the full project name and web address; new picture of the board as the factory delivers it; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order, review and approval dates removed; related documents at their new revisions. Technical text change: 5 V for the card slots instead of a USB port; corrected block diagram", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-PWR-DS, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet (the source of every number on page 2)", rev: "1.7"}
  - {id: INC-PWR-AR, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

### Name and one-line role

**Inclusia Hub Power Board v1.0.0-rc.1**: the board that powers every other board in the Inclusia Hub, an open-source box for accessible cinema screenings.

### In short

The Power Board keeps the Hub running. It takes power from the wall adapter. It makes the power safe and steady. It shares the power with every other board in the box. It is a prototype under development: the design is finished and checked, and there are no measured values yet.

### The board

![The Power Board seen from above at an angle: a square green board, 100 by 100 millimetres, with a long black 40-pin socket along the front edge, two small power input connectors on the neighbouring left edge, and a band of eight identical port circuits across the middle.](figures/board_picture_hero.jpg)

Figure: The Power Board as the factory delivers it, shown from its order files (December 2026) {#fig-pbpicture}

### Key features

- Numbers marked [C] are calculated and [E] are estimated by simulation. None are measured yet.
- Runs from one or two 12–24 V adapters; the stronger one takes over.
- 5 V for the processors, radio transmitters, screen and card slots, up to 5 A, and 12 V for the audio cards and the fan, up to 1 A [C, INC-PWR-DS].
- Nine separately protected outputs: within the box's load rules, a fault on one card does not stop the others.
- Rides through short power dips on a 24 V adapter: about 16 ms at typical load, about 11 ms when the box is busy [E, INC-PWR-DS].
- One touch button with a coloured ring: green on, blue standby, red fault.
- Tells the main processor about faults, temperatures and the button over a two-wire link.

### What the board does for a screening

The Inclusia Hub lets every person at a screening choose how they follow the film: their own soundtrack language, audio description, subtitles, or sound sent straight to their earbuds or hearing aids. Everyone watches the same screening together. The box sends all of this from one place, through its radio transmitter cards.

For that to work during a whole film, the power must never fail in the middle of a scene. The Power Board:

- **keeps the sound and subtitles going** through a brief dip in the power, for about 11–16 ms on a 24 V adapter;
- **protects each card on its own**, so that, within the box's load rules, one faulty card cannot take the audio description or the subtitles away from everyone else;
- **switches on by itself** after a power cut, so the organisers do not need to restart it;
- **uses one big, easy-to-find touch button** with a coloured ring, so the box can be switched on and off without looking at small labels;
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

## Page 2: Specifications, status and contacts {#sec-page2}

### Key specifications

Table: Key specifications (copied from INC-PWR-DS; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Input | 12–24 V, two inputs; switches off above 30.1 V [C] |
| 5 V output | 5.00 V, 5 A continuous, 8 protected ports [C] |
| 12 V output | 12.0 V, 1 A, 1 protected port [C] |
| Ride-through | About 16 ms at 24 V, typical load; about 11 ms busy [E] |
| Size | 100 × 100 mm, 4 layers, parts on one side, six M2.5 mounting holes |

### Block diagram

![Block diagram: two 12–24 V inputs with fuses and surge diodes feed two ideal-diode switches and a protected rail with a ride-through bank. It feeds a 5 V converter and a 12 V converter. The 5 V converter feeds eight protected ports and the 12 V converter one protected port, all to the motherboard socket. A standby supply powers the button, the control logic and the hub link. Solid arrows show power flow, dashed lines control signals; the button on the lid and the control logic signal each other in both directions.](figures/block_diagram.svg)

Figure: How the power flows through the board {#fig-pbblock}

**Text version.** Two inputs → protection → 5 V converter and 12 V converter → nine protected ports → one socket to the motherboard. A small standby supply, always on, runs the button and the control logic.

### Status, licences and contact

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | v1.0.0-rc.1, release candidate. Design checked and frozen; under development; no measured values yet. Not for sale. |
| **Licences** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. |
| **Source** | EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk. |
| **Programme** | Entered in EasyEDA Spark 2026. |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub Power Board v1.0.0-rc.1 - Product Brief* (INC-PWR-PB, revision 1.4). EcoFrames non-profit organisation, Greece. |

### Warnings

> [!WARNING] This is a prototype for use inside the Inclusia Hub only. Plug and unplug the motherboard socket only with the box switched off. Read the test plan INC-PWR-TP before the first power-up.

## Colophon {-}

- **Document**: INC-PWR-PB revision 1.4, Preliminary.
- **Source**: `docs_oshwlab/src/INC-PWR-PB.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Power Board v1.0.0-rc.1 - Product Brief* (INC-PWR-PB, revision 1.4). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements exist yet; values are calculated, simulated or from datasheets, as marked.
