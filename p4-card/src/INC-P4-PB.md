---
doc_id: INC-P4-PB
title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief"
subtitle: "What the encoder, screen and combined builds do for a screening"
layout: brief
doc_type: Product brief
board: "P4 Card (encoder build, slot S4; screen build, slot S3; combined build, slot S4)"
board_version: "v1.0.0-rc.2"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.2, all builds: encoder (slot S4), screen (slot S3) and combined (slot S4); schematic and board of 24 Dec 2026"
revision: "2.2"
status: Preliminary
date: 2026-12-28
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, see the colophon)"]
reviewers: ["Sophia Papachristou, independent review (AI-assisted, see the colophon)"]
approver: "Kyriakos Liarakos (project owner)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "Design files: the schematic PDF and the manufacturing files in this folder (GitHub, p4-card/). EasyEDA Pro project: “EcoFrames Inclusia Hub — One Screening for Everyone” on OSHWLab, https://oshwlab.com/info765/project_vvfmarmk."
summary: >-
  One plug-in card design, three uses in the Inclusia Hub: with two ESP32-P4 modules it compresses up to 16 audio
  streams for smartphones (encoder); with one it drives the Hub's 8-inch touch screen (screen build); the combined build
  does both in one slot. Release candidate v1.0.0-rc.2; revision 2.2 (Preliminary).
keywords: [product brief, P4 Card, ESP32-P4, Opus encoder, MIPI DSI, touch screen, accessibility, cinema, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (AI-assisted, REVIEW_r1.0.md) applied: header resistors and the 5 V OR, status wording, panel current", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Review of revision 1.1 (AI-assisted) and the boards inspector's recheck applied (REVIEW_r1.1.md): USB-C bench use, related revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Correction to the specified state in the related documents (v1.0.0-rc.1 kept as specified); related revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks (last revision for v1.0.0-rc.1)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-24, status: Draft, change: "Draft for v1.0.0-rc.2: combined build, aux display connector J605, card monitors, panel eFuse with over-voltage cut-off, slot-priority power mux, module 2 input gate, INT_N from both modules; counts from the rc.2 netlist", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.1", date: 2026-12-27, status: Preliminary, change: "Review (AI-assisted) of the schematic sheets against the documents (34 rows, 11 safety points) applied as far as it concerns rc.2: P7 current not measured (0.8 A is a firmware budget rule), J605 pin 1 is 5 V and at most 0.23 A, bench supply on J601 5.0 V with a 5.5 V limit (T12.7a stops at 5.5 V), shared P7 port on Motherboard v1.0.0-rc.2 and rc.3, box off before fitting, module lands bare gold (paste on every pad), TPS2116 values settled; block diagram links two-way", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.2", date: 2026-12-28, status: Preliminary, change: "Author block, statement on AI assistance and dates in line with the project's documentation rule; no technical change", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Datasheet", rev: "2.2"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Bring-up and Test Plan", rev: "2.2"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Build and Ordering Note", rev: "2.2"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Name, purpose and features {#sec-page1}

**Inclusia Hub P4 Card v1.0.0-rc.2 (encoder build, slot S4; screen build, slot S3; combined build, slot S4)**: one plug-in card design that, depending on what is fitted and loaded, prepares the film's sound for the audience's smartphones, runs the Hub's touch screen, or does both. The Hub is an open-source box for accessible cinema screenings.

**Status: release candidate v1.0.0-rc.2. Revision 2.2, Preliminary. Calculated or from datasheets; no measured values yet.** Release v1.0.0-rc.1 (documents revision 1.7) does not change.

### Key features

- Marks: [D] from a datasheet or design document, [C] calculated, [E] estimated, [T] a design target; OPEN marks a question not settled yet.
- **One bare board and one parts list for every build** [D]. The factory fits the same 228 parts on every card [C, netlist and placement]; the builder adds one or two **Waveshare ESP32-P4-Core-32MB** modules (U201, U301) by hand, with solder paste on every pad:
  - **encoder build (planned for slot S4)**: both modules encode;
  - **screen build (planned for slot S3)**: module 1 only, with the leads to the screen, the panel power and the infrared receiver;
  - **combined build (planned for slot S4)**: module 1 runs the screen and module 2 encodes up to 16 streams (designed for this). rc.2 has the hardware for it; it is offered as a product build only after the bench numbers [D].
- **Designed for Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** and fits every card slot (S1 to S7) of them [D]. Planned: the encoder and combined builds in slot S4, the screen build in slot S3, beside the screen lead J102.
- **New in rc.2** [D]:
  - a 10-pin connector (J605) for a small extra display (5 V supply on pin 1, 3.3 V signals, at most 0.23 A), with its own 5 V current limit of 234–303 mA [C];
  - card monitors on the slot ID bus: current into each module's 5 V supply, the panel feed voltage, and the temperature between the modules;
  - the panel feed passes an eFuse (TPS259470A) with a current limit of 1.31–1.69 A [C] and a backup over-voltage cut-off at 6.07–6.63 V [C]; the main over-voltage protection is the Hub's P7 port cut-off at 5.64–5.86 V [D];
  - the slot 5 V has priority over the bench USB-C 5 V while the slot is above about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C] (priority switch U101);
  - the Hub's audio and SPI lines cannot drive module 2 while it is unpowered (input gate U507, U508);
  - both modules can signal the Hub on the slot's interrupt line (INT_N).
- An ID memory tells the Hub which build sits in the slot and how much power it needs [D].
- A USB-C port and a small USB hub reach both modules for bench work with the lid off [D].

### What the card does for a screening

Many people hear a film better on their own earbuds, or want another language or audio description, on their smartphone. The P4 Card:

- **as the encoder**, compresses up to **16 audio streams** from the Hub's two digital audio buses to the Opus format for the smartphones [T], and passes them to the Hub's main processor over the slot's SPI bus;
- **as the screen build**, drives the 8-inch touch screen on the Hub's front and reads the infrared remote receiver;
- **as the combined build**, does both in one slot (the screen on module 1, 16 streams on module 2), leaving a slot free;
- **is designed to keep heavy loads off until the Hub says “go”** after every start (encoding; panel power; the extra display's power) [T]; the firmware is still to be checked on this card;
- **is open hardware**: a cinema, a school or a community group can build, repair and adapt it.

How many smartphones can listen depends on the Hub's network (OPEN). Block diagram: @fig-pbblock.

## Specifications, status and contacts {#sec-page2}

Table: Key specifications (from the rc.2 design files; none measured yet) {#tab-pbspec}

| Parameter | Value |
|---|---|
| Processor | Waveshare ESP32-P4-Core-32MB module: ESP32-P4 at 400 MHz, 32 MB PSRAM, 32 MB flash; chip revision v3.1 or later [D] |
| Audio input (encoder) | TDM buses A and B from the Hub, to both modules; first firmware release planned at 8 channels × 16 bit, 6.144 MHz bit clock [T] |
| Screen output (screen and combined builds) | 2-lane MIPI DSI on a 22-pin 0.5 mm flat cable; touch on I²C; infrared receiver lead [D]. Extra display on J605: UART, or SPI with DC, reset and one spare line; 3.3 V logic signals, 5 V supply on pin 1 [D], at most 0.23 A [C] |
| Power, encoder | Slot 5 V: about 0.53 A busy, 0.7 A peak; 0.23–0.33 A before “go” [E, as rc.1]. Lasting current is limited by a firmware rule for heat: 0.56 A at most, with the card pressed by its spring strip and the faster fan; less without them (INC-P4-DS) [C] |
| Power, combined | Slot 5 V peak about 0.7–0.75 A or more (estimated; the sum of the estimates is 0.63–0.73 A), against the 0.85–1.17 A current limit of slot S4 (Power Board port) [D, slot standard; design decision log, 21 Dec 2026]; card heat about 3.5–3.8 W [E]; whether it fits the lasting current limit is OPEN; bench values needed before the build is offered |
| Power, panel feed | From the P7 lead (J601): at most 0.8 A in total in normal use for the panel 5 V, the panel 3.3 V and the extra display, a firmware budget rule [D]. Nothing measures the P7 current: the firmware keeps the rule by limiting the backlight and the extra display. Backlight capped at 0.4 A of panel current until the panel-voltage check passes in the Hub [D]; the card's only hardware limit for the sum is the eFuse, 1.31–1.69 A [C]; the extra display may draw at most 0.23 A, its own switch limits at 0.23–0.30 A [C]. On Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the P7 port also feeds the HALL Board and the front board, so a screen overload can switch the port off and the HALL Board's relays then release [E] |
| Monitors | INA3221 at 0x43 (module 1 and module 2 supply current, P7 voltage); TMP112 at 0x4B (between the modules), on the slot ID bus [D] |
| Size | 65.0 × 100.0 × 1.6 mm, 6 layers [D]; 236 parts in the schematic: 228 factory-fitted (BOM 59 lines, 52 part codes, 27 of them JLCPCB Extended), 2 hand-fitted modules, 6 pads left empty [C] |

![Block diagram of the P4 Card in two bands, slot interface, modules and screen connections above, power, reset and USB below; the text version below gives the same content.](figures/INC-P4-PB_block_diagram.svg)

Figure: What the P4 Card v1.0.0-rc.2 connects {#fig-pbblock}

**Text version.**

- The slot header J501 brings 5 V, the slot 3.3 V, the ID bus, a serial link, reset, boot, a module-select line, two digital audio buses, the SPI bus with two chip selects, and the interrupt line INT_N.
- The Hub talks with the ID memory U501 (0x50) and the monitors U504 (INA3221, 0x43) and U505 (TMP112, 0x4B) over the ID bus, which carries data both ways. A select line (AUX1) and a small gate network per module route the serial link, reset and boot to one module at a time. The audio, SPI and chip-select lines to module 2 pass a gate (U507, U508) that is powered by module 2's own supply.
- Module M1 (U201) is fitted in every build. Module M2 (U301) is fitted in the encoder and combined builds. Both can pull INT_N low (Q502, Q503).
- Screen connections: module M1 (U201) works with the flat cable J603 (display and touch), the infrared lead J604 and the extra display connector J605; signals go both ways on these links. The P7 lead J601 feeds the panel power lead J602 through the eFuse U601 (TPS259470A), and J605 pin 1 gets 5 V through its own limit switch U606. They are fitted on every card.
- Power: the switch U101 feeds the card 5 V from the slot when the slot 5 V is present (above about 3.7–4.4 V), otherwise from the bench USB-C; the USB 5 V never reaches the slot. A 50 mΩ shunt per module (R561, R562) feeds two regulators (U111, U141) that make a 3.39 V supply for each module; supervisors hold each module in reset until its supply is good and on a 5 V brown-out.
- USB: the USB-C port exchanges data both ways through a USB hub (U402) with both modules, for bench programming.

Table: Status, licences, contact and citation {#tab-pbfacts}

| Item | Content |
|---|---|
| **Status** | Release candidate v1.0.0-rc.2. Revision 2.2, Preliminary. Board data: 6 layers, 1185 vias, 164 nets with 0 open and 0 shorts, smallest gap between nets 0.148 mm [C]; the manufacturer's impedance value for the pairs is OPEN: it needs the production file. Not for sale. |
| **Compliance** | No radio. EMC and safety testing: OPEN. No unit leaves the project before this is settled. |
| **Licences and source** | Hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0; scripts MIT. The complete source is the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk. |
| **Contact** | EcoFrames non-profit organisation, Greece, through the OSHWLab project page. |
| **How to cite** | EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief* (INC-P4-PB, revision 2.2). EcoFrames non-profit organisation, Greece. |

**Words used.** *Module*: a small ready-made processor board soldered onto the card. *Opus*: an open audio compression format. *TDM*: one wire set that carries several audio channels in turn. *DSI*: the display link of the screen. *SPI*: a fast serial bus between the card and the Hub's main processor. *eFuse*: an electronic switch that limits current and cuts off over-voltage.

> [!WARNING] Prototype for use inside the Inclusia Hub only. Fit or remove the card only with the box switched off and its power plug out; plug or unplug the screen cable and leads only with the box switched off. The screen power lead is made by the builder and nothing on the card protects the panel against a reversed lead: before the first connection, check + and − at the panel plug with a meter against the panel's own marking, and check the P7 lead for J601 the same way: a reversed P7 lead can damage the monitor U504. J601 and J602 are the same 2-pin connector: label the P7 lead, because a P7 lead put into J602 feeds the panel directly, past the cut-off and the current limit. Feed J601 from the Hub's P7 port; if a bench supply is needed, set it to 5.0 V with its voltage limit at 5.5 V at most. The USB-C port J401 is for bench work: do not connect a PC to it while the card is in a powered Hub until bench step T12.3 (INC-P4-TP) has passed, and after that only for service. Use only ESP32-P4 modules with chip revision v3.1 or later. The extra display connector J605 carries 5 V on pin 1 and 3.3 V logic signals: use only a display that takes a 5 V supply and 3.3 V signals and draws at most 0.23 A; never connect a display whose supply pin wants 3.3 V. Read INC-P4-BG before fitting the modules and INC-P4-TP before the first power-up.

## Colophon {-}

- **Document**: INC-P4-PB revision 2.2, Preliminary. Release candidate v1.0.0-rc.2.
- **Source**: `src/INC-P4-PB.md`, made with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. Counts by `data/INC-P4-PB-TP-BG_r2_counts.py` from the frozen rc.2 netlist and BOM export of 22 Dec 2026 and the placed model of the same day.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief* (INC-P4-PB, revision 2.2). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.

**Values:** No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
