---
doc_id: INC-S31-PB
title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Product Brief"
subtitle: "What the S31 radio card does for a screening"
layout: brief
doc_type: Product brief
board: "S31 Card (two-module LE Audio broadcast card)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub S31 Card v1.0.0-rc.1 (silkscreen “INCLUSIA S31 CARD / REV A 2026-12”)"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk (the complete design source)"
summary: >-
  The S31 Card is the radio card of the Inclusia Hub. It carries two 2.4 GHz radio modules that send the
  Hub's audio channels as Bluetooth LE Audio broadcasts, so that people can listen on their own earbuds,
  hearing aids or smartphones. Preliminary: release candidate v1.0.0-rc.1;
  the card is under development, and no value is measured yet.
keywords: [product brief, S31 Card, ESP32-S31, LE Audio, broadcast audio, assistive listening, accessibility, cinema, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent AI-assisted review (REVIEW_r1.0.md) applied: shortened toward two pages, firmware behaviour stated as intent, complete-source statement", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Two AI-assisted reviews (REVIEW_r1.2.md) applied: OPEN defined, build note in the warning and related documents, hand-fit stencil not yet published", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "r1.3: names aligned to the Inclusia naming standard 2026-12-14 (former names: S31 card Rev A, rev A2, INC-S31C). No technical change; schematic PDF re-exported with the new names", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Power Board written as its official name; “next board version” as in the other boards; official titles in the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance renewed; order, review and approval dates and order status removed; safety warning extended. No change to the circuit or to any value", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-S31-DS, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Datasheet (the source of every number on page 2)", rev: "1.7"}
  - {id: INC-S31-TP, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
  - {id: INC-S31-BG, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Page 1: Name, purpose and features {#sec-page1}

**Inclusia Hub S31 Card v1.0.0-rc.1**: the plug-in card that sends the film's sound to the audience's own earbuds, hearing aids and smartphones by radio. The Hub is an open-source box for accessible cinema screenings.

**Status: Preliminary. Release candidate v1.0.0-rc.1; under development; no measured values.**

### Key features

- Marks: [D] from a datasheet or design document, [C] calculated, [E] estimated, [T] a design target; OPEN marks a question not settled yet. Nothing is measured yet.
- A Hub holds two S31 Cards. Each card has two module positions; each takes the **Inclusia S31 module** (with a 2.4 GHz amplifier) or the **Espressif ESP32-S31-WROOM-3U** (without one): same footprint and pins [D]. The modules are fitted by hand.
- Each module has its own antenna socket; a thin cable runs to an antenna socket on the back of the Hub [D].
- Power from the slot's 5 V: 0.425 A busy, 0.634 A peak per card [C]. A USB-C port is for bench work only.
- An ID memory tells the Hub what card sits in the slot and how much power it needs [D].

### What the card does for a screening

Many people hear a film better when the sound goes straight into their ears, without the echo of the hall; others want another language or an audio description track. The S31 Card:

- **broadcasts the Hub's audio channels** over Bluetooth LE Audio broadcast (marketed as Auracast™ broadcast audio), which newer hearing aids, earbuds and smartphones can receive, with no pairing and no limit on listeners;
- **carries several programmes at once**: each module takes two channels, eight per Hub with two cards [C];
- **is designed to keep the radios quiet until the Hub says “go”** after every start [T] (the firmware is not written yet);
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

Range in a hall is not measured (OPEN); radio approval is OPEN (page 2). Block diagram: page 2.

## Page 2: Specifications, status and contacts {#sec-page2}

Table: Key specifications (from INC-S31-DS; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Radio | Bluetooth LE, 2402–2480 MHz, LE Audio broadcast; one u.FL antenna socket per module [D] |
| Transmit power at the socket | Inclusia S31 module up to about +19 dBm [E]; Espressif module up to 19 dBm [D]; venue setting lower, set by firmware [T] |
| Audio input | Two TDM buses from the Hub; first firmware release planned at 8 channels × 16 bit, 6.144 MHz bit clock [T] |
| Power | Slot 5 V: 0.425 A busy, 0.634 A peak per card [C] |
| Size | 65.0 × 100.0 × 1.6 mm, 4 layers, 116 factory-placed parts plus the 2 modules [D] |

![Simplified block diagram of the S31 Card in two bands, slot interface and radios above, power and USB below; the text version below gives the same content.](figures/block_diagram.svg)

Figure: What the S31 Card connects {#fig-pbblock}

**Text version.**

- The slot header J101 brings 5 V, the slot 3.3 V, control buses, a serial link, reset, boot, module select, an interrupt line and two digital audio buses.
- The ID memory U101 is read by the Hub. An expander (U103) behind a buffer (U102) holds module 1 in reset or releases module 2; supervisors hold each module in reset until its supply is good.
- The audio buses and the serial input reach both modules through 220 Ω resistors.
- Each module's antenna socket feeds a cable to the back panel and an antenna outside the box.
- Power: slot 5 V and USB-C 5 V meet in a power switch (U202) that prefers the slot; two regulators (U203, U204) make a 3.3 V supply for each module.
- USB: the USB-C port feeds a USB hub (U501) linked to both modules for bench programming.

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | v1.0.0-rc.1 prototype. Preliminary. Release candidate v1.0.0-rc.1; under development; no measured values. Firmware not written. Not for sale. |
| **Radio approval** | OPEN. The modules do all the transmitting, and neither type has a certificate that covers this use (INC-S31-DS). No unit leaves the project before this is settled. |
| **Licences and source** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. Order files, schematic PDF, 3D model and document sources: https://github.com/ecoframes-inclusia/inclusia-hub-hardware, folder `s31-card`. Complete design source: EasyEDA Pro project “EcoFrames Inclusia Hub — One Screening for Everyone”, project page on OSHWLab: https://oshwlab.com/info765/project_vvfmarmk. The stencil for hand-fitting the modules is not published yet (OPEN). |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. Entered in EasyEDA Spark 2026. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub S31 Card v1.0.0-rc.1 - Product Brief* (INC-S31-PB, revision 1.7). EcoFrames non-profit organisation, Greece. |

**Words used.** *LE Audio broadcast*: Bluetooth sound from one transmitter to any number of listeners, with no pairing. *Module*: a small ready-made radio board soldered onto the card. *u.FL*: a tiny push-on antenna socket. *TDM*: one wire set that carries several audio channels in turn. Bluetooth® and Auracast™ are trademarks of Bluetooth SIG, Inc.; the card is not qualified by Bluetooth SIG (OPEN).

> [!WARNING] Prototype for use inside the Inclusia Hub only. Fit or remove the card only with the box off and the power plug out. Use only the antenna of the Hub's kit. Do not transmit with an Inclusia S31 module until the firmware has its transmit-power ceiling: too much drive destroys the module's amplifier. Read INC-S31-BG before fitting the modules and INC-S31-TP before the first power-up. The full safety notes are in INC-S31-DS, INC-S31-BG and INC-S31-TP.

## Colophon {-}

- **Document**: INC-S31-PB revision 1.7, Preliminary, 2026-12-28.
- **Source**: `docs_oshwlab/src/INC-S31-PB.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project; see the project page on OSHWLab.
- **How to cite**: EcoFrames (2026). *Inclusia Hub S31 Card v1.0.0-rc.1 - Product Brief* (INC-S31-PB, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
