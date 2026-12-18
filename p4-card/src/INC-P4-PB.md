---
doc_id: INC-P4-PB
title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief"
subtitle: "What the encoder and screen variants do for a screening"
layout: brief
doc_type: Product brief
board: "P4 Card (encoder variant, slot S4; screen variant, slot S3)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.1, both variants: encoder variant (slot S4) and screen variant (slot S3)"
revision: "1.7"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Independent AI-assisted review of revision 1.0, 13 Dec 2026 (REVIEW_r1.0.md); every point checked against the design files", "Gemini 4 Neon and Gemini 4 Carbon review of revision 1.1, 14 Dec 2026, every point checked against the design files and rechecked by the boards inspector"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk (the complete design source)"
summary: >-
  One plug-in card design, two uses in the Inclusia Hub: with two ESP32-P4 modules it compresses up to 16 audio
  streams for phones (encoder); with one it drives the Hub's 8-inch touch screen (screen variant). Preliminary:
  manufacturing order submitted 2026-12-13; under development; no measured values.
keywords: [product brief, P4 Card, ESP32-P4, Opus encoder, MIPI DSI, touch screen, accessibility, cinema, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (REVIEW_r1.0.md) applied: header resistors and the 5 V OR described as ordered, order status wording, panel current", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Gemini review of revision 1.1 and the boards inspector's recheck applied (REVIEW_r1.1.md): USB-C bench use, related revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "As-built correction in the related documents (v1.0.0-rc.1 kept as ordered); related revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: P4 slot card Rev A, P4 slot card, P4 slot card PCB, Encoder S4 card, INC-P4SC, P4_slot_card_STEP.zip)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet (the source of every number on page 2)", rev: "1.7"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

**Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3)**: one plug-in card design that, depending on what is fitted, either prepares the film's sound for the audience's phones or runs the Hub's touch screen. The Hub is an open-source box for accessible cinema screenings.

**Status: Preliminary. Order submitted 2026-12-13; under development; no measured values.**

### Key features

- Marks: [D] from a datasheet or design document, [C] calculated, [E] estimated, [T] a design target; OPEN marks a question not settled yet. Nothing is measured yet.
- **One bare board and one parts list for both variants** [D]. The factory fits the same parts on every card; what the builder adds decides the variant:
  - **encoder variant (slot S4)**: two **Waveshare ESP32-P4-Core-32MB** modules (U201 and U301), fitted by hand;
  - **screen variant (slot S3)**: one module (U201) and the leads to the screen, the panel power and the infrared receiver.
- Power from the slot's 5 V. The screen panel has its own 5 V feed (the P7 lead) through a switch on the card, kept apart from the slot's 5 V [D].
- An ID memory tells the Hub which variant sits in the slot and how much power it needs [D].
- A USB-C port and a small USB hub reach both modules for bench work with the lid off [D].

### What the card does for a screening

Many people hear a film better on their own earbuds, or want another language or audio description, on their phone. The P4 Card:

- **as the encoder**, compresses up to **16 audio streams** from the Hub's two digital audio buses to the Opus format for the phones [T], and passes them to the Hub's main processor over the slot's SPI bus (about 2.05 Mbit/s [C]);
- **as the screen variant**, drives the 8-inch touch screen on the Hub's front and reads the infrared remote receiver;
- **is designed to keep heavy loads off until the Hub says “go”** after every start (encoding; panel power) [T]; the firmware is still to be checked on this card;
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

How many phones can listen depends on the Hub's network (OPEN). Block diagram: page 2.

## Page 2: Specifications, status and contacts {#sec-page2}

Table: Key specifications (from INC-P4-DS; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Processor | Waveshare ESP32-P4-Core-32MB module: ESP32-P4 at 400 MHz, 32 MB PSRAM, 32 MB flash; chip revision v3.1 or later [D] |
| Audio input (encoder) | TDM buses A and B from the Hub, to both modules; first firmware release planned at 8 channels × 16 bit, 6.144 MHz bit clock [T] |
| Screen output (screen variant) | 2-lane MIPI DSI on a 22-pin 0.5 mm flat cable (100 Ω pairs); touch on I²C; infrared receiver lead [D] |
| Power, encoder | Slot 5 V: about 0.53 A busy, 0.7 A peak; 0.23–0.33 A before “go” [E] |
| Power, screen variant | Slot 5 V: about 0.3–0.4 A [E]. Panel from the P7 lead: about 0.9 A with the backlight capped, up to 1.25 A uncapped [E]; switch limit 1.32–1.54 A [C] |
| Size | 65.0 × 100.0 × 1.6 mm, 6 layers, 188 factory-fitted parts plus 1 or 2 hand-fitted modules [D] |

![Block diagram of the P4 Card in two bands, slot interface, modules and screen connections above, power, reset and USB below; the text version below gives the same content.](figures/block_diagram.svg)

Figure: What the P4 Card connects {#fig-pbblock}

**Text version.**

- The slot header J501 brings 5 V, the slot 3.3 V, the ID bus, a serial link, reset, boot, a module-select line, two digital audio buses and the SPI bus with two chip selects.
- The ID memory U501 is read by the Hub. The audio, SPI and serial lines from the Hub pass 100 Ω resistors at the header. A select line (AUX1) and a small gate network per module route the serial link, reset and boot to one module at a time; each module's SPI data output is switched on only by its own chip select.
- Module M1 (U201) is fitted on every card. Module M2 (U301) is fitted on the encoder only.
- Screen connections: the flat cable J603 (display and touch), the P7 lead J601 through the switch U601 to the panel power lead J602, and the infrared lead J604. They are fitted on every card and used on the screen variant.
- Power: slot 5 V and USB-C 5 V meet in two ideal diodes (U101, U102): the higher supply feeds the card, and the USB 5 V never reaches the slot; two regulators (U111, U141) make a 3.39 V supply for each module; supervisors hold each module in reset until its supply is good and on a 5 V brown-out.
- USB: the USB-C port feeds a USB hub (U402) linked to both modules for bench programming.

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | Prototype, version v1.0.0-rc.1. Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values. Firmware still to be checked on this card. Not for sale. |
| **Compliance** | No radio. EMC and safety testing: OPEN (INC-P4-DS). No unit leaves the project before this is settled. |
| **Licences and source** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. The complete source is the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk, with the order files. |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. Entered in EasyEDA Spark 2026. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief* (INC-P4-PB, revision 1.7). EcoFrames non-profit organisation, Greece. |

**Words used.** *Module*: a small ready-made processor board soldered onto the card. *Opus*: an open audio compression format. *TDM*: one wire set that carries several audio channels in turn. *DSI*: the display link of the screen. *SPI*: a fast serial bus between the card and the Hub's main processor.

> [!WARNING] Prototype for use inside the Inclusia Hub only. Fit and remove the card, and plug or unplug the screen cable and leads, with the box switched off. Use only ESP32-P4 modules with chip revision v3.1 or later. The USB-C port is for the bench only, with the card out of the Hub. Read INC-P4-BG before fitting the modules and INC-P4-TP before the first power-up.

## Colophon {-}

- **Document**: INC-P4-PB revision 1.7, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-P4-PB.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project shared on the OSHWLab page.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief* (INC-P4-PB, revision 1.7). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this card were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published; this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
