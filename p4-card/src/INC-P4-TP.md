---
doc_id: INC-P4-TP
title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages from unpowered checks to the screen output, pass limits traced to their calculations, and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
board: "P4 Card (encoder variant, slot S4; screen variant, slot S3)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3), order files of 13 Dec 2026 (copper state 7aa0bac99262e505), with one or two Waveshare ESP32-P4-Core-32MB modules fitted by hand"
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
  How to power and test the first P4 Cards one step at a time: unpowered checks, the power rails and
  their protection before any module is fitted, fitting the modules by hand, flashing and the recovery
  switch, the links in a motherboard slot, the current budget and heat, and the screen variant's panel output.
  Every expected value is a prediction with its source; nothing is measured yet.
keywords: [test plan, bring-up, bench test, ESP32-P4, power path, reset, hand soldering, MIPI DSI, P4 Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (REVIEW_r1.0.md) applied; technical-lead decisions P1–P6", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Gemini review of revision 1.1 (two models) and the boards inspector's recheck applied (REVIEW_r1.1.md); technical-lead decisions of 14 Dec 2026: R115/R145 100 kΩ, Hub driver rule, R607 and JP501", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "As-built correction: the BOM change of revision 1.2 was not applied; R115/R145 stay 10 kΩ (bench check and rework option), no-paste note for the module lands, Hub rule without a ready line", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: P4 slot card Rev A, P4 slot card, P4 slot card PCB, Encoder S4 card, INC-P4SC, P4_slot_card_STEP.zip); T0.7 log records the meter's range", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Design Analysis and Verification Report (the source of the C and S numbers)", rev: "1.7"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **Status: Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values.** Every “expected” value in this plan is a prediction: [C] calculated, [E] estimated, [D] datasheet or design document, or [T] target. Results go into a separate test report (INC-P4-TR-001), never into this plan.

### Scope and objectives

This plan covers the first assembled cards of the **Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3)**: JLCPCB Economic assembly, 188 parts on the top side; the Waveshare ESP32-P4-Core-32MB modules U201 and U301 are fitted by hand. The encoder carries both modules; the screen variant carries U201 only, plus the panel power lead, the display cable and the infrared lead. One bill of materials serves both variants; the variant is written into the ID EEPROM [D, design decision D6]. The plan answers five questions:

1. Do the power path, the two module rails, the reset chain and the protection work as calculated, before any module is fitted (stages 0 to 2)?
2. Are the hand-fitted modules soldered well, without X-ray (stage H and stage 3)?
3. Do USB flashing, the slot recovery switch (AUX1), the ID EEPROM and the slot links work (stages 4 and 5)?
4. Does the card stay inside its current budget and its temperature limits (stage 6)?
5. Does the screen variant power and drive the panel without tripping the Hub's panel feed (stage 7)?

“C” and “S” numbers (C1–C11, S1–S4) are the worst-case calculations and simulations in INC-P4-AR; “K” numbers (K1–K9) are the design risks listed there. Step numbers (T0.1 and so on) are the card's own bench test plan numbers, kept so that a result can be traced back; they do not follow the stage numbers, so @tab-stagemap lists the steps of each stage. @sec-tp-diffs lists where this plan differs from the card's bench test plan and from the independent bench bring-up guide.

### Test items and sample size

Table: Test items {#tab-items}

| Item | Quantity | Used for | Why this number |
|---|---|---|---|
| P4 Card v1.0.0-rc.1, assembled, modules not fitted | every card delivered | Stages 0 and 1 | The modules are soldered once, with no second reflow [D, order notes]; removing one with hot air is a repair that risks the module and its neighbours, so a card fault found later can cost one or two modules |
| First-article card, modules not fitted | at least 1 | Stage 2 (pulse and fault tests) | T2.5 shorts a module rail and needs a card with no module; modules are soldered once, and removing one with hot air is a repair that risks the module and its neighbours |
| Encoder variant (U201 and U301 fitted) | at least 2 | Stages H to 6 | The design passes when the stages pass on at least 2 cards per variant [T, card test plan §15] |
| Screen variant (U201 fitted, panel leads) | at least 2 | Stages H to 4, 6 and 7 | As above |
| Waveshare ESP32-P4-Core-32MB | 1 or 2 per card | Stage H onwards | Chip revision v3.1 or later only (marking G, H or J; F is rejected) [D, module requirement R1] |

### Order of work in the box

The motherboard and the Power Board are brought up first with their own test plans. Stages 0 to 4 need only the card, bench supplies, a PC and a slot breakout (a mating header with sources for the slot lines). Stage 5 needs the motherboard slot S4 (encoder) or S3 (screen variant) and a test firmware. Stage 7 needs the 8-inch DSI panel, both types of 22-pin flat cable, the panel power lead and the infrared receiver.

Table: Stages and their steps {#tab-stagemap}

| Stage | Steps |
|---|---|
| 0 Unpowered | T0.1, T0.2, T0.3, T0.6, T0.7 |
| 1 First power, no modules | T1.1–T1.5, T2.6, T5.6a |
| 2 Rails and protection before the modules | T2.1, T2.3, T2.4, T2.5, T2.7, T3.1–T3.7 |
| H Fitting the modules | H.1–H.6 |
| 3 Modules fitted, card alone | T7.1, T7.2, T2.2, T5.8, T5.6, T5.7, T5.1, T6.4, T5.4 |
| 4 Slot interface on the breakout | T6.1, T6.1a, T6.6, T5.5, T5.2, T5.3, T5.9 |
| 5 Links in the motherboard slot | T11.1, T11.3, T6.2, T6.2b, T6.3, T6.3b, T6.5 |
| 6 Current budget, heat and soak | T7.3, T7.4, T10.1, T8.1, the heat rows of @tab-s6heat |
| 7 Screen variant | T0.5, T4.1–T4.11, T11.2 |
| 8 EMC and ESD pre-scan | T9.1, T9.2 |

### Rules for every stage

- Work through the stages in order. **A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.**
- Use a current-limited bench supply for every first power-up: slot 5 V at 5.00 V on J501 pins 2 and 4, current limit 100 mA without modules and 0.6 A with modules, unless a step says otherwise [D, card test plan §0; technical lead decision 2026-12-13 (P6): 0.6 A is above the 0.48 A worst start-up surge of S1 and below the 0.80 A slot fuse minimum, so the supply does not limit during a surge and cause a false brown-out].
- Record the card serial number, the variant, the module serial and marking in each position, date, room temperature, instrument and settings for every reading.
- Keep scope captures of T3.1, T3.4, T4.3, T5.6 and T7.2: they are the bench evidence for simulations S1–S4 [T, card test plan §15].
- No panel power before the cable check T0.5 has passed, and no firmware that switches the panel on before the Hub's “go” (@sec-tp-safety).

### Abbreviations

Table: Abbreviations used in this plan {#tab-tp-abbr}

| Term | Meaning |
|---|---|
| 5V_OR | The card's 5 V node after the two ideal diodes (slot 5 V or the bench USB-C 5 V) |
| AUX1 | Slot pin 37; high or open selects module 1 for recovery, low selects module 2 |
| BCLK, WS | Bit clock and word (frame) select of a TDM audio bus |
| BOOT_N, RESET_N | Slot pins 13 and 11; they reach the module selected by AUX1 |
| CARD_DIS_S4 | Motherboard line that switches off its drivers to slot S4 (high = off) |
| CE0, CE1 | Slot SPI chip selects (pins 24 and 26) for module 1 and module 2 |
| CHIP_PU | Enable input of the ESP32-P4; low holds the chip in reset |
| CRC | Cyclic redundancy check of a data frame |
| DNP | Do not place: a footprint left empty on purpose |
| DSI | MIPI Display Serial Interface (the panel's video link) |
| EMC, ESD | Electromagnetic compatibility; electrostatic discharge |
| FFC | Flexible flat cable (the 22-pin, 0.5 mm display cable) |
| FLT7, KILL7 | Fault flag and off switch of the Power Board's panel feed P7, read and set by the motherboard firmware |
| go | The Hub's link message that allows heavy load after each module boot (encoding, or the panel switch) |
| ID record | The card's identity data in the ID EEPROM (variant, currents, TDM formats) |
| NSEL1 | Inverted AUX1 inside the card's recovery switch |
| P7 | The Power Board's 5 V panel feed, on its own lead (screen variant only) |
| PNL_EN | Module 1's enable line for the panel switch U601 (high = panel on) |
| PSM | Power-save mode of the buck converter, below about 0.53 A per buck |
| QFN, VSON, WSON | Leadless IC packages with their pads under the body |
| ROM loader | The chip's built-in boot program used for flashing |
| SPI | Serial peripheral interface (the slot link that carries the encoded audio) |
| SUP1_VDD, SUP2_VDD | Supply node of each module's TPS3839 supervisor (VMOD through 1 kΩ) |
| TDM | Time-division multiplexed audio bus |
| TP | Test pad (bare copper pad, no part) |
| USB-Serial-JTAG | The ESP32-P4's built-in USB port for flashing and console |
| VMOD1, VMOD2 | The 3.39 V module rails of module 1 and module 2 |
| WP | Write protection input of the ID EEPROM |

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supply | Two channels, 0–6 V, at least 3 A, current limit and readout: slot 5 V on J501, and P7 on J601 [D, card test plan §1] |
| Pulse and dip source | MOSFET switch with a function generator, or a programmable supply with steps of 10 µs or shorter (dip and over-voltage tests) |
| Electronic load | At least 3 A, constant current and transient mode: module rails before the modules are fitted, panel 5 V (J602), panel 3.3 V |
| Meters | Digital multimeter with diode test and a µA range (T1.4); LCR meter with DC bias (or a bias jig) for the capacitor check T2.7 |
| Scope and current probe | 4 channels, at least 200 MHz; current probe of at least 20 A peak and 5 MHz, or a 10 mΩ shunt; 500 ns resolution or better for the short tests |
| USB | 1 m USB-C cable and a 5.25 V supply with a USB-C breakout (hot-plug test); PC with esptool or ESP-IDF; 3.3 V USB-to-UART adapter |
| Slot breakout | J501 mate with sources and pull-ups for RESET_N, BOOT_N, AUX1, UART pins 8/10, SPI, TDM A/B, 3V3_SLOT and the ID I²C (with its own 2.2–4.7 kΩ pull-ups: the card has none) [D, netlist] |
| Motherboard and Power Board | Slot S4 (encoder) or S3 (screen variant), with KILL7 and FLT7 readable |
| Screen set | 8-inch DSI panel; both 22-pin 0.5 mm cable types (same-side and opposite-side contacts); panel power lead; TSOP-class infrared receiver and remote |
| Temperature | Type K thermocouples (at least 4) or an infrared camera; the closed box, or a heated box at 35 °C and 40 °C |
| Clock | Frequency counter with at least 0.1 ppm resolution at 12 MHz, with a low-capacitance active probe (1 pF class) or a near-field loop (T6.4) |
| EMC | Near-field probe; ESD gun, or the test lab |
| Module fitting | Flux, fine soldering iron, solder wick, hot air, stereo microscope; no new paste and no stencil [D, technical lead decision 2026-12-13 (P1)] |
| Safety | ESD wrist strap and grounded mat; heat-resistant mat |

**Test pads.** Bare round pads of 1.5 mm with no silk label. Coordinates in mm, Gerber frame [D, layout]. TP2 was moved out of the field to (35.3, 16.0), on the copper next to U201's CHIP_PU pad; its place in the field is empty. Ground for probes: TP14, TP15, or J501 pins 6, 9 and 14.

Table: Test pads of v1.0.0-rc.1 {#tab-tps}

| Pad | Net | x (mm) | y (mm) |
|---|---|---|---|
| TP1 | VMOD1 | 40.0 | 69.5 |
| TP2 | CHIP_PU1 (moved out of the field, next to U201's CHIP_PU pad) | 35.3 | 16.0 |
| TP3 | M1_GPIO35 (module 1 boot pin) | 45.0 | 69.5 |
| TP4 | M1_U0TXD | 47.5 | 69.5 |
| TP5 | M1_U0RXD | 50.0 | 69.5 |
| TP6 | VMOD2 | 40.0 | 72.0 |
| TP7 | CHIP_PU2 | 42.5 | 72.0 |
| TP8 | M2_GPIO35 (module 2 boot pin) | 45.0 | 72.0 |
| TP9 | M2_U0TXD | 47.5 | 72.0 |
| TP10 | M2_U0RXD | 50.0 | 72.0 |
| TP11 | SLOT5V | 40.0 | 74.5 |
| TP12 | 3V3_SLOT | 42.5 | 74.5 |
| TP13 | PANEL_5V | 45.0 | 74.5 |
| TP14 | GND | 47.5 | 74.5 |
| TP15 | GND | 50.0 | 74.5 |

Other nodes are probed at part pins. Use the placement file (CPL) or the assembly reference drawing of the order set to find parts: 31 small passive labels are not printed on the silk [D, order notes].

Table: Probe points without a test pad {#tab-probes}

| Net | Probe at | Used in |
|---|---|---|
| VBUS_F | C103, or U102 pin 1 | T3.1 hot-plug peak |
| 5V_OR | C104 or C105 | T2.1, T3.1–T3.7 |
| VMOD2_EN | C150 | T2.6 (enable delay of module 2) |
| SUP1_VDD, SUP2_VDD | C117, C147 | T3.6 (supervisor supply pulled low on a brown-out) |
| BO1_OUT, BO2_OUT | U113, U143 pin 1 | T2.1 brown-out trips |
| CHIP_PU1, CHIP_PU2 | TP2, TP7 (or C118, C148) | reset tests |
| VMOD1_SW, VMOD2_SW | switch end of L111, L141 | T2.5, T9.1 |
| HUB_3V3 | C402 | T1.3 |
| NSEL1 | R516 pin 2 | T5.5 |
| P7_IN | C601 | T4.3–T4.5 |
| PANEL_5V | TP13, or C604 and J602 | T1.5, T4.1–T4.4 |
| PNL_ILIM, PNL_FLT_N, PNL_EN | U601 pins 2, 3, 4 | T4.2, T4.8 |
| PANEL_3V3 | C605 | T4.7 |
| IR_VS | C607 | T4.9 |

Table: Bench wiring of J501 without a motherboard (pin 1 at the front edge) {#tab-wiring}

| Function | J501 pins | Bench source |
|---|---|---|
| SLOT5V | 2, 4 | Supply at 5.00 V, current limit as each step says |
| GND | 6, 9, 14, 20, 25, 30, 34, 39 | Supply and logic ground (pin 39 is also the presence pin, tied to GND on the card) |
| 3V3_SLOT (ID EEPROM supply only) | 1, 17 | 3.3 V, current limit at most 50 mA |
| ID_SD, ID_SC | 27, 28 | I²C master with 2.2–4.7 kΩ pull-ups to 3V3_SLOT |
| INT_N | 16 | 10 kΩ pull-up to 3.3 V (T6.6) |
| RESET_N, BOOT_N, AUX1 | 11, 13, 37 | 3.3 V logic |
| UART to the selected module | 8 (to the card), 10 (from the card) | 3.3 V USB-to-UART adapter |
| SPI | 19 MOSI, 21 MISO, 23 SCLK, 24 CE0, 26 CE1 | Stage 5 only (motherboard) |
| TDM A, TDM B | A: 12 BCLK, 35 WS, 40 data; B: 18 BCLK, 22 WS, 29 data | Stage 5 only (motherboard) |
| Not connected on this card | 3, 5, 7, 15, 31, 32, 33, 36, 38 | Leave open |

## Safety during tests {#sec-tp-safety}

- **Low voltage only.** Every voltage on the card is about 5 V or less. The hazards are shorts, hot parts and hot tools.
- **Never plug or unplug the card with the slot powered.** Switch the slot off in the motherboard firmware first.
- **Modules are soldered once, with no second reflow.** Removing a module with hot air is a repair that risks the module and its neighbours; plan the tests so that it is never needed. Never fit a module on a card that has not passed stages 0 and 1 [D, order notes]. The rail short of T2.5 is done only on a card without modules.
- **Panel cable first.** Never power the panel through a cable that has not passed T0.5: a cable with the wrong contact side puts the panel's pin 1 (3.3 V) on its pin 22 [D, independent review EN-03].
- **Panel off until “go”.** The panel switch (U601) stays off from power-up until the Hub's go; firmware must keep PNL_EN low until then [D, requirement R14a].
- **Backlight cap.** The firmware caps the backlight at about 0.8 A of panel current. The cap protects the panel's MX1.25 power contact (about 1 A per contact [E, distributor data]) and keeps the panel at its 50 °C limit [E, thermal model] [D, technical lead decision 2026-12-13 (P4)]. On the card the panel 5 V changes layer through one 0.30/0.60 mm via at (29.44, 80.18) [C, copper export]; its temperature is checked in @tab-s6heat. Run uncapped only for the short readings that ask for it (T4.6 and the via row of @tab-s6heat).
- **ID write protection.** JP501 is never soldered. It is shorted with fine tweezers only while the ID record is written, then released [D, design team decision 2026-12-13].
- **Bench USB-C.** The top-edge USB-C is a service port for work with the lid off [D, enclosure design]. Its hot-plug peak is a design gate (T3.1). The slot 5 V and the USB 5 V are ORed: the higher one feeds the card. **Do not connect J401 to a PC while the card is in a powered Hub** [D, technical lead decision 2026-12-13 (P3)].
- **Hot work.** Hot air and hot plates reach several hundred °C; let the card cool before touching it. Keep hot air off the already-fitted module when fitting the second one.
- **ESD.** Wrist strap and grounded mat; the module pins, USB and DSI lines are sensitive.

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks (as delivered, modules not fitted)

If the manufacturer did not fit a through-hole connector (J501, J601, J602, J604), the project lead fits it first: J501 seated flat, pins square to the edge, pin 1 at the front [D, card test plan step 0].

Table: Stage 0 {#tab-s0}

| Step | Do | Expected | Source |
|---|---|---|---|
| T0.1 | Look: LED D101/D201/D301 and diode D111/D141/D142 polarity; J501 pin 1 at the front; no bridges on U402 (QFN, 0.5 mm pitch), U111/U141 (VSON) and U601 (WSON) | as drawn | [D, independent review; design notes] |
| T0.2 | Resistance to GND with the red (positive) lead on the rail: SLOT5V, 5V_OR, VBUS_F, VMOD1, VMOD2, HUB_3V3, 3V3_SLOT, P7_IN, PANEL_5V, PANEL_3V3. Then reverse the leads and record only | red lead on the rail: above 1 kΩ on every rail; 5V_OR about 26 kΩ or less (two brown-out dividers of 52.1 kΩ in parallel, plus loads), lower if the meter's test voltage lights D101 through R104 (2.2 kΩ). Reversed: record only, diode readings are expected | [E]; [C, netlist values 47 kΩ + 5.1 kΩ; R104 2.2 kΩ and D101 from 5V_OR to GND] |
| T0.3 | No short between adjacent pins of J501 (40), J603 (22), J601, J602, J604 | above 1 MΩ, except between GND pins | [T, card test plan] |
| T0.6 | Not-fitted check: Q502, R517, C116, C146, R206, R207, R208 lands empty; JP501 open (ohmmeter across its two pads, and look for a bridge: the paste layer opens its pads too); U201 and U301 lands under the microscope | parts as listed; JP501 above 1 kΩ, no bridge; module lands bare or evenly tinned, flat, no bridges | [D, order notes, not-fitted list]; [C, the paste layer of the order files opens all 152 module pads; whether the factory stencil leaves them out is OPEN until the production-file step]; [D, technical lead decision 2026-12-13 (P1)] |
| T0.7 | R115 and R145 value: ohmmeter from U112 pin 2 (red) to TP2 (black), and from U142 pin 2 (red) to TP7 (black); in this polarity D111/D141 block the 470 Ω path; read after C118/C148 have charged; record the meter's range | as ordered 8–10.5 kΩ each (10 kΩ fitted; unpowered parts in parallel can lower the reading a little); above 50 kΩ after the 100 kΩ rework of finding N4 | [D, netlist and order files: 10 kΩ; v1.0.0-rc.1 kept as ordered, project lead 2026-12-14]; [D, finding N4 of INC-P4-AR: rework option] |

### Stage 1: first power, slot 5 V only, no modules (every card)

Card on the bench, modules not fitted, slot 5 V at 5.00 V on J501 pins 2 and 4, current limit 100 mA.

Table: Stage 1 {#tab-s1}

| Step | Do | Expected | Source |
|---|---|---|---|
| T1.1 | Input current, no module, no USB host | at most 50 mA | [E, C9: card logic about 0.03 A] |
| T1.2 | Meter TP1 (VMOD1) and TP6 (VMOD2), no load | 3.334–3.489 V (C1 plus up to 40 mV power-save rise) | [C, C1]; [D, motherboard component check, PSM rise]; [D, technical lead decision 2026-12-13 (P2)] |
| T1.3 | Meter HUB_3V3 at C402 | 3.267–3.333 V | [D, TLV75733P] |
| T1.4 | Back-feed: slot supply off and disconnected from J501, bench USB-C on J401. Meter SLOT5V (TP11) to GND (TP14); then a µA meter from TP11 to TP14 | at most 0.1 V; current: record, expected at most 2.7 µA | [D, LM66100 out-to-in leakage, at most 2.7 µA up to 85 °C] |
| T1.5 | P7 at 5.0 V on J601, no module (PNL_EN held low by R602); meter PANEL_5V (TP13) | at most 0.1 V (panel switch off) | [D, netlist R602 100 kΩ pull-down] |
| T2.6 | Scope VMOD2_EN (C150) and VMOD2 (TP6) at power-up, 10 power-ups | one clean rise each time, no chatter or restart; VMOD2 starts 0.6–3.4 s after the slot 5 V | [C, C4: RC delay 585–3360 ms] |
| T5.6a | Scope TP2 and TP7 against the slot 5 V, 10 power-ups | CHIP_PU1 high 121.7–353.2 ms (up to 354.6 ms after the 100 kΩ rework) and CHIP_PU2 high 0.70–3.71 s after power; one clean rise each, no repeated reset. A module that keeps resetting: rework its R115 or R145 to 100 kΩ (N4) and repeat | [C, S1; plus up to 1.4 ms for the rise through 100 kΩ and 10 nF after the rework (N4)] |

**Stop rule.** If any step of stage 1 fails, no module may be fitted on that card.

### Stage 2: rails and protection before the modules (first article, design gates)

These pulse and fault tests check the margins that are under 10 % in the analysis. They run on at least one card **before its modules are fitted**; the module load is an electronic load on TP1 or TP6. T2.5 must run before fitting: the modules are soldered once, and a short on a fitted module's rail would risk the module.

Table: Stage 2 {#tab-s2}

| Step | Do | Expected | Source |
|---|---|---|---|
| T2.1 | Ramp the slot 5 V slowly up and down; scope BO1_OUT and BO2_OUT | rising trip 3.936–4.242 V; falling trip 3.847–4.200 V | [C, C2] |
| T2.3 | Load step 0.1 to 0.45 A on each VMOD at 4.75 V input; scope VMOD and CHIP_PU | VMOD minimum above 3.141 V; no change on CHIP_PU | [C, S2 fix: supervisor threshold through 1 kΩ, at most 3.141 V] |
| T2.4 | VMOD ripple at about 0.33 A load (busy module) | at most 30 mV peak to peak | [E]; [C, C9: 0.25 A at 5 V is about 0.33 A at 3.39 V] |
| T2.5 | Short VMOD to GND for 10 ms (no module); current probe on the inductor | hiccup about 13 µs on, 100 µs off; inductor peak at most 4.95 A; recovers by itself; no damage | [C, C3: 4.9 A worst case]; [D, TPS62825 §7.3.5; inductor saturation 4.95 A] |
| T2.7 | Capacitance of loose C96123 (47 µF, 10 V) and C96446 (10 µF) from the same reel, at 5 V DC bias | C96123 at least 15 µF each (S3, S4 assume 15–20 µF); C96446 expected 4–6 µF, pass at least 3 µF each | [E, S3 and S4 assume 15–20 µF effective]; [E, C5: the 10 µF 0603 keeps about 40–60 % at 5 V]; [D, TPS62825: at least 3 µF effective input capacitance] |
| T3.1 | Hot plug: 1 m cable from 5.25 V into J401, card unpowered, then again with the slot on, 10 times each; scope VBUS_F and 5V_OR | VBUS_F at most 5.69 V; 5V_OR at most 5.54 V; never above 5.8 V | [C, S3 with the 0.2 Ω + 47 µF fix] |
| T3.2 | Bench USB-C from a 4.75 V source through 0.3 Ω, card drawing 0.53 A | 5V_OR at least 4.42 V (above the 4.242 V rising trip) | [C, S3: 66–106 mV drop] |
| T3.3 | Slot over-voltage: 5.96 V for 100 µs, then 5.70 V for 1 s | no damage; VMOD 3.334–3.489 V; no reset needed | [C, C10, 6 V parts at 98–99 %, waived]; [D, Power Board fault bounds] |
| T3.4 | Slot dips 0.5–2 V deep, 50 µs to 1 ms wide; scope CHIP_PU1/2 and SUP1_VDD | either no change on CHIP_PU, or a low of at least 120 ms; never a low shorter than 1 ms | [C, S2]; [D, ESP32-P4 reset low time at least 1 ms] |
| T3.5 | Slot dips 0.3–0.5 V, any width; scope SLOT5V, 5V_OR and CHIP_PU | record the 5V_OR drop (ideal-diode body-diode mode); a reset of at least 120 ms is allowed and logged; a short pulse fails | [E, S2] |
| T3.6 | Ramp the slot 5 V down to 3.5 V and back | both CHIP_PU low for at least 120 ms; restart clean; SUP1_VDD and SUP2_VDD pulled to 2.75–2.89 V | [C, S2 fix] |
| T3.7 | Slot 5 V to 0 V with 0.44 A on each VMOD | CHIP_PU below 0.75 V while VMOD is still at or above 3.0 V | [C, S2: VMOD at least 3.10 V when the reset arrives] |

### Stage H: fitting the modules by hand

Only on a card that passed stages 0 and 1. The project lead fits the modules [D, order notes].

- **H.1 Check the module.** Chip marking G, H or J (revision v3.1 or later); F is rejected (T0.4) [D, requirement R1].
- **H.2 Prepare the lands, no new paste.** The paste layer of the order files opens the module pads, and v1.0.0-rc.1 is kept as ordered, so expect tinned lands. Tinned lands: wick each land flat first, then flux. Bare lands: flux them. No stencil and no new paste [D, technical lead decision 2026-12-13 (P1)].
- **H.3 Solder once.** Fine iron or hot air, per the module maker's hand-soldering guidance. The encoder needs both modules; fit both before any power. No second reflow of a fitted module; removing one with hot air is a repair that risks the module and its neighbours [D, order notes; P1].
- **H.4 Look, without X-ray.** Module flat; under magnification no bridge along the castellations, especially at CHIP_PU (pad 1), the UART pads and the rail pads 74–76 [D, card test plan step 3].
- **H.5 Short check, before any power.** Buzz VMOD1 and VMOD2 against GND for shorts [D, P1]; then resistance from GND to VMOD1 and VMOD2 and to TP2–TP5, TP7–TP10, compared with the same card before fitting. This finds shorts only; every test-pad net also reaches other parts on the card. Limit OPEN: record the first card as the reference.
- **H.6 Functional proof of the joints.** A module that boots, prints its ROM log on TP4 (or TP9), enters the ROM loader on BOOT and answers on USB is soldered on its power, reset, UART and USB pads (stage 3). The ground pads cannot be proven without X-ray; the heat run of stage 6 is the indirect check [D, card test plan §2].

### Stage 3: modules fitted, card alone on the bench

Slot 5 V at 5.00 V, current limit 0.6 A (P6), unless stated. Cards of the screen variant have U201 only; the U301 rows do not apply to them.

Table: Stage 3 {#tab-s3}

| Step | Do | Expected | Source |
|---|---|---|---|
| T7.1 | 5 V current with the modules booted and idle, before any go | at most 0.35 A steady; predicted 0.23–0.33 A (encoder) | [T, slot pre-go rule, requirement R4]; [E, C9]; [C, S1] |
| T7.2 | Scope the slot 5 V current during start-up | surges shorter than 1 ms; predicted typical 0.18–0.27 A, worst corner 0.48 A; pass at most 0.7 A peak (the budget), below the slot fuse minimum of 0.80 A | [C, S1]; [D, slot standard] |
| T2.2 | VMOD1 and VMOD2 at 4.40 V and at 5.25 V input, modules running | 3.334–3.489 V: the bucks run in power-save mode below about 0.53 A, so at every normal module load, and VMOD can sit up to 40 mV above C1 | [C, C1, C3]; [D, motherboard component check, PSM rise]; [D, technical lead decision 2026-12-13 (P2)] |
| T5.8 | Boot log on TP4 (module 1) and TP9 (module 2) at 115200 baud, ground on TP14 | ROM log shows chip revision v3.1 or later; firmware runs at 400 MHz | [D, requirement R1]; [E, ROM log baud rate] |
| T5.6 | Time from the slot 5 V to the CHIP_PU2 release (TP7), 10 cold starts | 0.70–3.71 s; the firmware on the Hub side waits at least 4 s before it talks to module 2, then polls | [C, S1]; [D, independent review EN-02] |
| T5.7 | Stagger between the CHIP_PU1 and CHIP_PU2 releases | at least 343 ms | [C, S1; C4 gives 355 ms] |
| T5.1 | J401 to a PC | the CH334F hub and 2 USB-Serial-JTAG devices enumerate (1 on the screen variant); flash and verify each module | [D, requirement R6] |
| T6.4 | CH334F 12 MHz clock, measured directly: frequency counter with a low-capacitance active probe on HUB_XO (Y401 pin 3), or a near-field loop over Y401. Not by counting USB start-of-frame packets, which measures the host's clock | within ±500 ppm; record the value (crystal ±10 ppm, ±20 ppm over temperature, plus load pulling) | [D, USB 2.0: ±500 ppm for the high-speed upstream link; the links to the modules are full-speed]; [D, crystal data] |
| T5.4 | Buttons SW201/SW202 (module 1) and SW301/SW302 (module 2): press and release at 0.05 s, 0.3 s and 1 s, 10 times each; scope CHIP_PU (TP2, TP7) and SUP1_VDD / SUP2_VDD (C117, C147) | clean reset or download each time; CHIP_PU low at most 0.1 V while pressed; the module starts again after the release, with no repeated reset; record SUP_VDD while the reset is held (as ordered about 3.03–3.18 V). After the 100 kΩ rework: SUP_VDD at least 3.25 V and CHIP_PU above 0.75 × VMOD within about 5 ms of the release. A module that keeps resetting: rework its R115 or R145 to 100 kΩ (N4) and repeat | [C, N4: as ordered SUP_VDD 3.03–3.18 V while held; 3.489 V × 100 Ω / 10.1 kΩ is about 0.03 V; after the rework at least 3.30 V and 75 % of VMOD 1.4 ms after release]; 3.25 V and 5 ms [T] |

### Stage 4: slot interface on the breakout (ID, INT_N and the recovery switch)

Breakout on J501 as @tab-wiring. 3V3_SLOT at 3.3 V on pins 1 and 17 for T6.1.

Table: Stage 4 {#tab-s4}

| Step | Do | Expected | Source |
|---|---|---|---|
| T6.1 | ID EEPROM: read at 0x50 (0x58 = ID page); short JP501's two pads with fine tweezers (no solder), write the ID record, release, read back | answers at 0x50 and 0x58; read-back CRC correct; WP current while shorted about 0.33 mA | [D, requirement R3]; [C, 3.3 V / R512 10 kΩ] |
| T6.1a | With JP501 open again, try a second write; read back | the write is refused; content unchanged, CRC correct | [D, design team decision 2026-12-13] |
| T6.6 | INT_N with a 10 kΩ pull-up on pin 16: power, boot, reset and flash both modules | pin 16 stays at least 0.9 × the pull-up rail in every state (Q502 and R517 not fitted; the firmware polls) | [D, order notes, not-fitted list] |
| T5.5 | AUX1 high (3.3 V): meter NSEL1 | at most 0.3 V | [E]; [D, 2N7002 threshold 1.0–2.5 V] |
| T5.2 | AUX1 high: BOOT_N low plus a RESET_N pulse, UART on pins 8/10; meter TP2 while RESET_N is low; scope SUP1_VDD as in T5.4 | module 1 enters the ROM loader and flashes; module 2 keeps running; CHIP_PU1 at most 0.14 V while RESET_N is low; no repeated reset after the release; SUP1_VDD recorded (at least 3.25 V after the 100 kΩ rework) | [D, requirement R5]; [C, C7; N4] |
| T5.3 | AUX1 low: the same for module 2; meter TP7 | module 2 flashes; module 1 keeps running; CHIP_PU2 at most 0.14 V | [D, requirement R5]; [C, C7] |
| T5.9 | Power-up with BOOT_N idle and the slot UART idle (high), 10 times | normal boot from flash every time | [D, requirement R5]; [D, decision D2: the slot UART reaches GPIO38 during reset, which cannot change the boot mode because GPIO36 is pulled up on the module (P5)] |

### Stage 5: links in the motherboard slot

Card in slot S4 (encoder) or S3 (screen variant), slot switched off while plugging. Motherboard test firmware. The encoder rows apply to S4; T6.5 applies to S3. **J401 stays unplugged while the card is in a powered Hub** (P3): flash the test firmware in stage 3 and read the results through the motherboard. The hub clock check T6.4 is in stage 3.

Table: Stage 5 {#tab-s5}

| Step | Do | Expected | Source |
|---|---|---|---|
| T11.1 | Slot power-on order; the card stays quiet until its ID is read | ID read by the motherboard; slot current inside the pre-go allowance | [D, slot standard v0.8] |
| T11.3 | Encoder in S4: scope TDMA_BCLK at U301 pad 4, CE1 at U301 pad 13 and VMOD2 (TP6) from slot power-on, 5 power-ups | both lines low or high-impedance (below 0.5 V) for at least 4 s after slot power good; VMOD2 does not rise before its enable delay (no back-feed) | [D, motherboard rule of 14 Dec 2026: CARD_DIS_S4 held high for at least 4 s (N5)]; [C, N5: about 25 mA per driven line into an unpowered module]; 0.5 V [T] |
| T6.2 | SPI link (K3) at 10 MHz, then at 16 MHz, with CE0 and CE1 alternating; scope the gap between the chip selects | 0 CRC errors in 30 min at each speed; chip-select gap above 5 ns | [C/E, C8]; [D, SN74LVC1G125 enable and disable times] |
| T6.2b | Scope at the module castellations: SCLK at U301 pad 10, CE0 at U201 pad 13, CE1 at U301 pad 13 | record the 10–90 % edge times and ringing; predicted edges below 10 ns | [E, INC-P4-AR: routed lengths above the 60 mm card rule] |
| T6.3 | TDM (K2) 8 × 16 bit at 6.144 MHz on A and B into both modules; 16-stream sweep; scope TDMA_BCLK at U301 pad 4 (the far module) | bit-exact for hours; record the edges; encoder load logged | [D, requirement R8; first release]; [C, C8] |
| T6.3b | TDM 8 × 24 and 8 × 32 at 12.288 MHz, only after K2 is solved in firmware | bit-exact, or the format is not offered in the ID record | [D, requirement R8]; [E, ESP32-P4 slave clock limit about 7.8 MHz, about 10 MHz on revision 3] |
| T6.5 | Screen variant: the screen link UART at 4 Mbaud on pins 8/10 | 0 errors in 30 min | [D, requirement R16a] |

### Stage 6: current budget, heat and soak

Table: Stage 6, current budget and soak {#tab-s6}

| Step | Do | Expected | Source |
|---|---|---|---|
| T7.3 | Encoder busy (16 streams) and peak current on the slot 5 V (K5) | busy about 0.53 A [E]; peak at most 0.7 A and below the slot fuse minimum of 0.80 A | [E, C9]; [D, slot standard] |
| T7.4 | Write the measured peak and busy currents into the ID record (5 V at 0x1C/0x3E; panel feed at 0x42/0x44 on the screen variant, 0 on the encoder) | measured values, not the estimates | [D, requirement R3] |
| T10.1 | 24 h in the box at busy load, power cycle every 5 min (at least 200 cycles) | every cycle: both modules up, module 2 within 4 s, no lost or short reset | [C, S1, S2] |

Heat run: closed box, fan on, encoder at full encode load (both modules, 16 streams), at least 1 h; screen variant at full white with the backlight at its cap. Read T8.1 at 30 min and at 60 min and use the higher value; read every row of @tab-s6heat at 60 min. **Ambient correction:** run at a 35 °C room if possible; otherwise add (35 °C − measured room temperature) to each reading [E: the rise above room is taken as constant over a few kelvin]. **Junction or case:** limits are junction values where the part is rated by junction; the reading is the case (thermocouple on the top) or the board next to the part, plus the offset given in the table. The 40 °C fan-off case is a check only.

Table: Stage 6, module case temperature (K6) {#tab-s6case}

| Step | Do | Expected | Source |
|---|---|---|---|
| T8.1 | Encoder at full encode load (both modules, 16 streams) in the closed box; thermocouple on each module's shield; read at 30 min and at 60 min of the heat run and keep the higher value; apply the ambient correction above (35 °C room, fan on) | record the value; pass: case at most the module rating minus 10 K (75 °C if the 85 °C class applies). Predicted about 69–71 °C: the 6-layer board lies between the modelled 4-layer cases with 1 oz (about 69 °C) and 0.5 oz (about 71 °C) inner copper | [E, thermal model]; module rating OPEN (K6); [D, design team decision 2026-12-13: 0.5 oz inner copper accepted, no thermal re-run] |

Table: Stage 6, temperature limits (K6) {#tab-s6heat}

| Part | Limit | Expected | Source |
|---|---|---|---|
| P4-Core module case (T8.1) | module rating minus 10 K (75 °C if the 85 °C class applies) | about 69–71 °C (encoder); the screen variant about 1 K warmer | [E, thermal model]; module rating not stated by the maker (K6, OPEN) |
| TPS3839 U112, U142 (ambient-rated) | case or board next to it at most 75 °C; dissipation in µW, so junction = case | about 60–65 °C | [C, C11: 85 °C minus 10 K] |
| TPS62825 U111, U141 | junction at most 115 °C; junction = board next to the part + about 5 K | junction about 75 °C | [C, C11: 125 °C minus 10 K]; [E, part notes: about 0.09 W, junction about board + 5 K] |
| TLV75733P U602 (panel 3.3 V, 100 mA) | junction at most 115 °C; junction = board at its GND pin + about 12 K (ψJB 63.8 °C/W × 0.195 W) | junction about 72 °C (board about 60 °C) | [C, C6: 125 °C minus 10 K] |
| TLV75733P U403 (hub 3.3 V, about 25 mA) | junction at most 115 °C; junction = board at its GND pin + about 3 K (63.8 °C/W × 0.05 W) | junction about 63–67 °C | [C, C6] |
| TPS2553 U601 at 0.8 A | junction at most 95 °C; junction = board next to the part + about 6 K (0.09 W × 72 °C/W) | junction about 66 °C | [C, C11: 105 °C rating minus 10 K; C6] |
| CH334F, crystal, ID EEPROM (ambient-rated) | board next to the part at most 75 °C | about 55–60 °C | [C, C11: 85 °C minus 10 K] |
| Panel (not the card), backlight capped at 0.8 A | at most 50 °C | 50.3–50.8 °C at full backlight without the cap | [E, thermal model] |
| PANEL_5V via at (29.44, 80.18), 0.30/0.60 mm, the panel current's layer change (infrared camera; screen variant, full white, backlight at the 0.8 A cap, then 100 % briefly) | at most 10 K above the board next to it, at the cap; uncapped logged only | below +10 K at about 0.9 A | [C, copper export]; [E: about 1.3 A at +10 K, the order notes' 1 A for a 0.20 mm via scaled to the larger barrel] |

### Stage 7: screen variant (U201 only, P7 lead, panel and infrared)

After stage 3, on a card of the screen variant. T0.5 comes first, unpowered. Panel power and the panel come only after T4.2–T4.5 have passed with a load.

Table: Stage 7 {#tab-s7}

| Step | Do | Expected | Source |
|---|---|---|---|
| T0.5 | Unpowered (K8, EN-03): meter J603 pins 1, 2, 3 and 22 through each real 22-pin cable to the panel's pins. J603 has contacts on both sides; the panel end sets the cable face | pin 1 to panel pin 1, pin 22 to panel pin 22, no pin to a wrong pin. If one cable type gives pin 1 to pin 22, use the other type | [D, independent review EN-03; panel pinout] |
| T4.1 | PANEL_5V at 0.8 A and 1.25 A load, P7 at 5.0 V; measure at the panel end of the lead | at least 4.75 V | [D, requirement R14a]; drop from P7 to the panel not calculated (OPEN) |
| T4.2 | Ramp the load on J602 until the panel switch limits | 1.318–1.540 A | [C, S4 with RILIM 18.0 kΩ] |
| T4.3 | Hard short at J602 and at the panel end, 5 times each; current probe on the P7 lead; read FLT7 | P7 peak below 5.73 A, or above it for less than 500 ns; no P7 trip (FLT7 stays clear); P7_IN at most 6.0 V, predicted at most 5.0 V; record the switch peak | [C, S4: at most 5.5 A; V_IN at most 5.0 V]; [D, Power Board: P7 trips at 3 × 1.91 A within 500 ns]; [D, the panel LDO U602 behind the switch is rated 6.0 V] |
| T4.4 | Hold a short for 1 s with 0.25 A on the motherboard's expansion feed | P7 does not time out (1.79 A total, below 1.91 A); the switch cycles thermally | [C, S4] |
| T4.5 | Plug the live P7 lead into J601, 10 times; scope P7_IN | overshoot at most 7 % (at most 5.35 V) | [C, S4] |
| T4.6 | P7 current (panel and panel LDO) at full white, with the backlight at the cap and at 100 % (briefly) | about 0.9 A capped; at most 1.25 A uncapped; above about 1.25 A the fallback TPS25530 switch is needed (design decision D4) | [E, C9: panel about 0.8 A capped, 1.15 A uncapped, plus at most 0.1 A for the LDO]; [C, S4] |
| T4.7 | Panel 3.3 V current at FFC pin 1, touch active | at most 100 mA (design load); record the value | [E, 0.03/0.05/0.08 A estimate]; [C, C6] |
| T4.8 | PNL_FLT_N during a short; PNL_EN from power-up until the go | PNL_FLT_N low while the switch limits; panel off from power-up until the go | [D, firmware rule H1, requirement R4] |
| T4.9 | Infrared receiver: decode a remote on module 1; then short the infrared lead supply for at most 1 s (R607 is a 1/16 W part and takes about 0.12 W in a short) | decode correct; short current at most 36 mA; module 1 keeps running | [C: 3.489 V / 99 Ω (R607 100 Ω, 1 %; VMOD in power-save mode)] |
| T4.10 | Panel picture on DSI, touch at 0x14 or 0x5D, backlight at 0x45 (register 0x86) | stable test picture; touch follows a finger to all four corners; backlight steps on command | [D, requirements R12, R13a] |
| T4.11 | Touch I²C firmware rule: with PNL_EN low and module 1 running, meter PANEL_3V3 (at C605), PANEL_SDA and PANEL_SCL (at R604 and R605); then switch the panel on and start the touch driver | panel off: PANEL_3V3, SDA and SCL below 0.3 V (no back-feed from the module's I²C pins); the driver starts only after PNL_EN is high; SDA and SCL open-drain with no internal pull-ups (the card's 2.2 kΩ pull-ups go to the panel 3.3 V) | [D, technical lead decision 2026-12-14: touch I²C open-drain, no internal pull-ups, init after PNL_EN]; [D, netlist: SDA/SCL from U201 pads 18/19 to J603 with R604/R605]; 0.3 V [T] |
| T11.2 | Panel on through the go; backlight steps; KILL7 | no P7 trip; KILL7 cuts P7 | [D, Power Board] |

### Stage 8: EMC and ESD pre-scan

Table: Stage 8 {#tab-s8}

| Step | Do | Expected | Source |
|---|---|---|---|
| T9.1 | Near-field scan over U111/U141 (2.2 MHz switching) and along the display cable | record; v1.0.0-rc.1 has no not-fitted EMI parts | [D, next-revision list item 12] |
| T9.2 | ESD ±4 kV contact and ±8 kV air on the display cable, the infrared lead and the USB-C shell | no damage; recovers without a power cycle (a reset is allowed) | [T, requirement R12: ESD return to the card ground] |

> [!WARNING] **EMC and safety conformity are OPEN.** Stage 8 is a pre-scan, not a conformity test. The card has no radio of its own; EMC and electrical safety are tested on the complete Hub by a test lab.

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not (INC-P4-AR, “Open items and bench gates”). Each has a fallback.

Table: Bench gates {#tab-gates}

| Gate | Steps | Pass | Fallback |
|---|---|---|---|
| G-RAIL | T1.2, T1.3, T2.2 | VMOD 3.334–3.489 V; HUB_3V3 3.267–3.333 V | design team decision; the VMOD floor margin is 4 mV (C1); the top is accepted for v1.0.0-rc.1 (P2) |
| G-STEP | T2.3, T2.4 | VMOD above 3.141 V in the step; no CHIP_PU change; ripple at most 30 mV | Next board version: setpoint or output capacitance (next-revision list item 9) |
| G-SHORT | T2.5 | inductor peak at most 4.95 A, hiccup, recovery | TDK TFM252012ALMA-R47MTAA (saturation 5.8 A) [D, C3] |
| G-EN | T2.6, T5.6a, T5.6, T5.7 | one clean EN rise; CHIP_PU2 0.70–3.71 s; stagger at least 343 ms | firmware waits at least 4 s, then polls (EN-02); otherwise design team decision |
| G-BROWNOUT | T2.1, T3.2, T3.6 | trips 3.936–4.242 V rising, 3.847–4.200 V falling; at least 4.42 V on a 4.75 V port; full reset on a brown-out | design team decision |
| G-DIP | T3.4, T3.5, T3.7 | no CHIP_PU low shorter than 1 ms; reset before VMOD falls below 3.0 V | design team decision (none defined yet) |
| G-HOTPLUG | T3.1, T2.7 | VBUS_F at most 5.69 V; 5V_OR at most 5.54 V; C96123 at least 15 µF at 5 V | Next board version: pad for a second 47 µF next to C103 (next-revision list item 6); v1.0.0-rc.1: design team decision |
| G-OV | T3.3 | 6 V parts survive the 5.96 V / 5.70 V fault | design team decision (waiver review) |
| G-FIT | T0.6, H.1–H.6, T5.8, T5.1 | lands bare or evenly tinned; chip v3.1 or later; no short; boot log, ROM loader and USB on each module | rework the joints with an iron; removing a module with hot air is a repair that risks the module and its neighbours |
| G-SUP (N4) | T0.7, T5.4, T5.2, T5.6a | as ordered (10 kΩ): no repeated reset at power-up or after a held reset; after a rework: SUP_VDD at least 3.25 V while a reset is held | a module that keeps resetting: rework its R115 or R145 to 100 kΩ (LCSC C25741) and repeat (N4); the next board version fits 100 kΩ |
| G-MUX | T5.2–T5.5, T5.9, T5.4 | each module flashes from the slot while the other runs; CHIP_PU at most 0.14 V; NSEL1 at most 0.3 V | design team decision; AUX1 series resistor in the next board version only if needed (item 21) |
| G-ID | T6.1, T6.1a, T6.6 | ID written and protected; INT_N undriven | fit Q502 and R517 in a later order if an interrupt is wanted |
| G-SPI (K3) | T6.2, T6.2b | 0 CRC errors at 10 and 16 MHz | stay at 10 MHz; K3 fallback: a UART link with Opus at 96k [D, risk K3] |
| G-TDM (K2) | T6.3, T6.3b | 8 × 16 at 6.144 MHz bit-exact; higher formats only if bit-exact | do not offer the higher formats |
| G-USB | T5.1, T6.4 | hub and devices enumerate; clock within ±500 ppm, measured at the crystal | design team decision |
| G-M2IN (N5) | T11.3 | no Hub drive into module 2 before it is powered | motherboard firmware rule; next board version: gate module 2's inputs |
| G-POWER (K4, K5) | T7.1–T7.4 | pre-go at most 0.35 A; peak at most 0.7 A; measured values in the ID record | design team decision; the ID record takes the measured values |
| G-HEAT (K6) | T8.1, @tab-s6heat | module case at most the rating minus 10 K (75 °C if 85 °C applies); every row inside its limit | Next board version: 1 oz inner copper, or copper and thermal vias under the module land (item 22), only if the case comes within 10 K of the rating |
| G-FFC (K8) | T0.5 | pin 1 to pin 1 through the cable | the other cable type; next board version: mirror J603 (item 19) |
| G-PANEL | T4.1–T4.9 | switch limit 1.318–1.540 A; no P7 trip; panel at most 1.25 A | TPS25530 switch (design decision D4) |
| G-DSI (K9) | T4.10 | stable picture and touch | design team decision |
| G-VIA | via row of @tab-s6heat | via at (29.44, 80.18) at most +10 K at the backlight cap | keep the cap; next board version: at least 2 vias (item 7) |
| G-SOAK | T10.1 | 200 clean cycles | design team decision |

## Coverage {#sec-tp-coverage}

Table: What each requirement or risk is tested by {#tab-coverage}

| Requirement or risk | Steps |
|---|---|
| Never feed the slot 5 V from the card; dev 5 V never reaches pins 2/4 (R6) | T1.4 |
| Module rail 3.334–3.489 V (power-save rise accepted, P2), no nuisance reset (R13) | T1.2, T2.2, T2.3, T2.4 |
| Module 2 starts after module 1 (R13) | T2.6, T5.6a, T5.6, T5.7 |
| Clean reset on dips and brown-outs | T2.1, T3.4–T3.7 |
| Input protection: hot plug and slot over-voltage | T3.1, T3.3, T2.7 |
| Pre-go current at most 0.35 A; peak at most 0.7 A (R4, R14, K4, K5) | T7.1–T7.4 |
| Chip revision and 400 MHz (R1, K7) | H.1, T5.8 |
| Hand-fitted modules without X-ray | H.4–H.6, T5.8, T5.1, heat run |
| USB service port and flashing (R6) | T5.1, T5.4, T6.4 |
| Reset supervisor supply under a held reset (N4) | T0.7, T5.4, T5.2 |
| No drive into module 2 before it is powered (N5) | T11.3 |
| Recovery and flashing through the slot (R5) | T5.2, T5.3, T5.5, T5.9 |
| ID EEPROM and the ID record (R3) | T6.1, T6.1a, T7.4 |
| Unused slot pins and INT_N (R7) | T0.3, T6.6 |
| TDM in and SPI out (R8, R9, K2, K3) | T6.2, T6.2b, T6.3, T6.3b |
| DSI, touch, backlight and infrared (R12, R13a, R15a, K9) | T0.5, T4.9, T4.10, T4.11 |
| Panel power, panel off until go, P7 never tripped (R14a, K8) | T1.5, T4.1–T4.8, T11.2 |
| Heat at the design ambient (R18, K6) | T8.1, @tab-s6heat |
| Simulations S1–S4 on hardware | S1: T5.6, T5.7, T7.2; S2: T3.4, T3.5; S3: T3.1; S4: T4.3, T4.4 |

## Record, data and pass decision {#sec-tp-record}

- **Entry.** A card enters stage 1 only after stage 0 passed, stage H only after stage 1 passed, and stage 7 only after T0.5 passed.
- **Pass per card.** Every row of the per-card production test below inside its limit; rows marked “record” are kept for the test report and do not decide a pass.
- **Gates** are run per design on at least one card per variant (@tab-items). A failed gate stops further cards of this revision until the design team decides the fallback.
- **Exit.** The design can be called released when stages 0 to 8 pass on at least 2 cards per variant, every simulation S1–S4 has a matching bench result, and the test report INC-P4-TR-001 is approved. The first order has 2 assembled cards and 4 modules, so both cards are fitted as encoders: it can meet the encoder rule only if both cards pass, and the screen-variant rule needs a later build (OPEN).
- **File names.** Keep scope captures and logs as `<step>-<yyyymmdd>-<hhmm>-<serial>`, for example `T3.1-20261220-1430-P4SC-003`, with the test report.

Table: Per-card production test after the first article (5–10 minutes per card) {#tab-prod}

| Step | Check | Pass | Source |
|---|---|---|---|
| P1 | Rail resistances as T0.2 | as T0.2 | [E] |
| P2 | Chip marking | revision v3.1 or later | [D, R1] |
| P3 | Slot 5 V current, modules fitted, before go | at most 0.35 A | [T, R4]; [C, S1] |
| P4 | VMOD1, VMOD2; HUB_3V3 | 3.334–3.489 V; 3.267–3.333 V | [C, C1]; [D, P2]; [D] |
| P5 | Module 2 start time (encoder) | at most 4 s | [C, S1] |
| P6 | Flash both modules over USB-C; AUX1 select test on the breakout | correct | T5.1–T5.3 |
| P7 | ID record with the variant field written (JP501 shorted by tweezers), read back, released | CRC correct; write refused afterwards | [D, R3] |
| P8 | Screen variant: PANEL_5V with a 1 A load; one hard short at J602 | 4.75–5.30 V; limit 1.318–1.540 A; no P7 trip | [D, R14a]; [C, S4] |
| P9 | Screen variant: picture, touch and infrared | correct | [D, R12–R15a] |
| P10 | Store the results with the serial number | – | – |

## Differences from the card test plan and the bench guide {#sec-tp-diffs}

Table: Changes against the card's bench test plan (11 Dec 2026, updated 13 Dec 2026) and the independent bench bring-up guide (11 Dec 2026) {#tab-diffs}

| Item in the earlier text | Value used here | Why |
|---|---|---|
| T2.5: short VMOD with the module “removed” | before the modules are fitted (stage 2) | The modules are soldered once, with no second reflow; removing a module with hot air for the test would be a repair that risks the module and its neighbours |
| T2.3, T2.4, T3.7 with a module fitted | with an electronic load before fitting | Protects the modules in the fault tests; the load values come from C9 and S2 |
| T7.2: surges at most 0.48 A for less than 1 ms | pass at most 0.7 A peak; predicted at most 0.48 A (typical 0.18–0.27 A) | 0.48 A is the simulation's worst corner and 0.7 A the peak budget it must stay under (revision 1.0 of this plan misread the budget as a result) |
| Bench limit 0.5 A with modules | 0.6 A | Technical lead decision P6: above the 0.48 A worst surge, below the 0.80 A slot fuse minimum |
| T2.2: VMOD 3.334–3.449 V with modules | 3.334–3.489 V | The bucks run in power-save mode at every normal module load; technical lead decision P2 |
| Step 3: no paste on the module lands from the factory; own stencil | lands expected tinned, v1.0.0-rc.1 kept as ordered (T0.6); no new paste, no stencil (H.2, H.3) | The paste layer of the order files opens all 152 module pads; technical lead decision P1 |
| T4.3: P7_IN at most 6.5 V | at most 6.0 V | 6.5 V is the switch's recommended maximum; the panel LDO behind it is rated 6.0 V |
| T4.9: short at most 34 mA | at most 36 mA | 3.489 V / 99 Ω with the resistor tolerance and the power-save rise |
| T5.9: no slot signal reaches GPIO34–38 during reset | normal boot every time | The slot UART does reach GPIO38 during reset; it is harmless because GPIO36 is pulled up on the module (D2, P5) |
| T6.4: hub clock by start-of-frame counting, in the slot | measured at the crystal, in stage 3 | Counting start-of-frame measures the host's clock, and J401 must not be used in a powered Hub (P3) |
| T5.4: CHIP_PU level only | plus SUP_VDD and no repeated reset (at least 3.25 V after a rework); new T0.7 checks R115/R145 | Finding N4 of INC-P4-AR revision 1.2: with 10 kΩ a held reset could trip the supervisor |
| T0.2: meter in both polarities, both must exceed 1 kΩ | red lead on the rail decides; the reversed reading is recorded | Diode paths make the reversed reading low on a good card |
| T2.7: no limit for C96446 | at least 3 µF at 5 V | The TPS62825 needs at least 3 µF effective at its input |
| Heat limits without junction or case | junction limits with the offset used; U403 added; U602 at 115 °C junction | C6 and C11 give junction values |
| No check of the Hub lines before module 2 is powered | T11.3 | Finding N5 of INC-P4-AR revision 1.2 |
| No firmware check of the touch I²C | T4.11 | Technical lead decision of 14 Dec 2026 |
| Panel 5 V via at (34.05, 78.4) | via at (29.44, 80.18) | The copper export shows the panel current changes layer through the 0.30/0.60 mm via; the 0.20 mm vias at U602 carry only the panel LDO current (P4) |
| T2.6: EN crossing 0.6–3.4 s; T5.6: release 0.70–3.71 s | both kept, in stage 1 (T2.6, T5.6a) and stage 3 (T5.6) | C4 gives the enable delay; S1 adds the supervisor delay to the release |
| T5.2/T5.3: no reset level | CHIP_PU at most 0.14 V while RESET_N is low | The calculated level of the mux reset path (C7) is now checked |
| T2.7: “a second C96123 needs NEXT_REV item 5” | the next-revision list item 6 | The list was renumbered on 13 Dec 2026 |
| No edge check on SPI and TDM | T6.2b and the scope rows of T6.3 | While writing INC-P4-AR the routed lengths were found above the 60 mm card rule (65–250 mm; CE0 about 36–42 pF, accepted for v1.0.0-rc.1 as a known exception); these steps are the proof |
| No higher TDM formats | T6.3b | Requirement R8 and risk K2: the hardware is ready, the formats are offered only after the bench |
| No functional DSI step | T4.10 | Requirements R12 and R13a; production check P9 had it only as one line |
| Bench guide: module 2 starts 0.7–3.7 s | 0.70–3.71 s | Same figure, not rounded |
| Thermal: module case at most 75 °C, expected 69–70 °C; no timed step | T8.1: case at most the rating minus 10 K, read at 30 and 60 min of the 1 h heat run at full encode load (the higher value), corrected to 35 °C room; expected about 69–71 °C | The board was ordered with 0.5 oz inner copper; the design team accepted it without a thermal re-run (13 Dec 2026), with this bench check |

## Annex A: Blank measurement log {-}

Copy one log per card. Write the card serial, the variant, the module marking and serial in each position, date, room temperature and operator above the table. The cells “Measured”, “Pass” and “Instrument / file” show a dash (–) until they are filled in at the bench.

Table: Measurement log template {#tab-log}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| T0.1 | Polarity, pin 1, fine-pitch joints | as drawn | as drawn | – | – | – |
| T0.2 | Rail resistances to GND, red lead on the rail (10 rails) | no short | above 1 kΩ each; reversed recorded | – | – | – |
| T0.3 | Adjacent pins of J501, J603, J601, J602, J604 | open | above 1 MΩ | – | – | – |
| T0.6 | Not-fitted parts; JP501; module lands | as listed | as listed; JP501 above 1 kΩ; lands bare or evenly tinned, no bridges | – | – | – |
| T0.7 | R115 / R145 in circuit (record the meter's range) | about 10 kΩ as ordered (100 kΩ after a rework) | 8–10.5 kΩ as ordered; above 50 kΩ after a rework | – | – | – |
| T1.1 | Input current, no modules | about 30 mA | at most 50 mA | – | – | – |
| T1.2 | VMOD1 / VMOD2, no load | about 3.40 V | 3.334–3.489 V | – | – | – |
| T1.3 | HUB_3V3 | 3.3 V | 3.267–3.333 V | – | – | – |
| T1.4 | SLOT5V with USB-C only; current to GND | 0 V; at most 2.7 µA | at most 0.1 V; current recorded | – | – | – |
| T1.5 | PANEL_5V with PNL_EN low | 0 V | at most 0.1 V | – | – | – |
| T2.6 | VMOD2 start, 10 power-ups | one clean rise | 0.6–3.4 s, no chatter | – | – | – |
| T5.6a | CHIP_PU1 / CHIP_PU2 release, no modules | 0.2 s / 2.2 s | 121.7–353.2 ms (354.6 ms after a rework) / 0.70–3.71 s | – | – | – |
| T2.1 | Brown-out trips rising / falling | inside the window | 3.936–4.242 / 3.847–4.200 V | – | – | – |
| T2.3 | VMOD minimum in the 0.1–0.45 A step | record | above 3.141 V; no CHIP_PU change | – | – | – |
| T2.4 | VMOD ripple at 0.33 A | record | at most 30 mV p-p | – | – | – |
| T2.5 | Inductor peak in a short; recovery | below 4.9 A | at most 4.95 A; recovers | – | – | – |
| T2.7 | C96123 / C96446 at 5 V bias | 15–20 µF / 4–6 µF | at least 15 µF / at least 3 µF | – | – | – |
| T3.1 | VBUS_F / 5V_OR hot-plug peak, 10 + 10 plugs | 5.69 / 5.54 V | at most 5.69 / 5.54 V; never 5.8 V | – | – | – |
| T3.2 | 5V_OR on a 4.75 V port at 0.53 A | at least 4.42 V | at least 4.42 V | – | – | – |
| T3.3 | 5.96 V / 5.70 V fault | no damage | no damage; VMOD in window | – | – | – |
| T3.4 | CHIP_PU on 0.5–2 V dips | no change or full reset | no low shorter than 1 ms | – | – | – |
| T3.5 | 5V_OR drop on 0.3–0.5 V dips | record | no short pulse | – | – | – |
| T3.6 | Reset length; SUP_VDD level on a brown-out | 120–350 ms; 2.75–2.89 V | at least 120 ms; 2.75–2.89 V | – | – | – |
| T3.7 | VMOD when CHIP_PU falls on power loss | at least 3.10 V | at least 3.0 V | – | – | – |
| H.1 | Chip marking U201 / U301 | G, H or J | not F | – | – | – |
| H.4 | Module flat, no bridges | yes | yes | – | – | – |
| H.5 | Short check of VMOD and test pads | no short | OPEN: first card is the reference | – | – | – |
| T7.1 | 5 V current before go | 0.23–0.33 A | at most 0.35 A | – | – | – |
| T7.2 | Start-up surge peak and width | 0.18–0.27 A typical, at most 0.48 A, below 1 ms | at most 0.7 A | – | – | – |
| T2.2 | VMOD at 4.40 V and 5.25 V input | about 3.40 V | 3.334–3.489 V | – | – | – |
| T5.8 | Chip revision and clock in the boot log | v3.1 or later, 400 MHz | v3.1 or later | – | – | – |
| T5.6 | CHIP_PU2 release, 10 cold starts | 0.70–3.71 s | 0.70–3.71 s | – | – | – |
| T5.7 | Stagger of the two releases | about 2 s | at least 343 ms | – | – | – |
| T5.1 | USB devices on the PC; flash and verify | hub + 2 (encoder) | all enumerate; verify correct | – | – | – |
| T6.4 | Hub crystal frequency error at HUB_XO | within ±30 ppm plus pulling | within ±500 ppm | – | – | – |
| T5.4 | Buttons, 10 presses each: CHIP_PU low level; SUP_VDD while held; CHIP_PU rise after release | about 0.03 V; 3.03–3.18 V as ordered (at least 3.30 V after a rework); about 0.15 ms as ordered (1.4 ms after a rework) | at most 0.1 V; no repeated reset (at least 3.25 V after a rework); within about 5 ms; clean each time | – | – | – |
| T6.1 | ID read, write with JP501 shorted, read-back | correct | CRC correct | – | – | – |
| T6.1a | Write with JP501 open | refused | refused | – | – | – |
| T6.6 | INT_N level in every state | pull-up level | at least 0.9 × the rail | – | – | – |
| T5.5 | NSEL1 with AUX1 high | low | at most 0.3 V | – | – | – |
| T5.2 | Module 1 flashed from the slot; CHIP_PU1 low level; SUP1_VDD | flashes; below 0.14 V; 3.03–3.18 V as ordered (at least 3.30 V after a rework) | flashes; at most 0.14 V; no repeated reset (at least 3.25 V after a rework) | – | – | – |
| T5.3 | Module 2 flashed from the slot; CHIP_PU2 low level | flashes; below 0.14 V | flashes; at most 0.14 V | – | – | – |
| T5.9 | Normal boot, 10 power-ups | 10 of 10 | 10 of 10 | – | – | – |
| T11.1 | ID read in the slot; quiet until then | read | read; inside the allowance | – | – | – |
| T11.3 | TDMA_BCLK and CE1 at U301 after slot power-on; VMOD2 | low or high-impedance | below 0.5 V for at least 4 s; no early VMOD2 rise | – | – | – |
| T6.2 | SPI CRC errors at 10 / 16 MHz; chip-select gap | 0 / 0 | 0 in 30 min each; gap above 5 ns | – | – | – |
| T6.2b | SCLK, CE0, CE1 edge times and ringing | below 10 ns | record | – | – | – |
| T6.3 | TDM 8 × 16 at 6.144 MHz; BCLK edge at module 2 | bit-exact | bit-exact | – | – | – |
| T6.3b | TDM 8 × 24 / 8 × 32 | record | bit-exact or not offered | – | – | – |
| T6.5 | Screen link errors at 4 Mbaud (screen variant) | 0 | 0 in 30 min | – | – | – |
| T7.3 | Busy / peak current (encoder) | 0.53 / 0.7 A | peak at most 0.7 A | – | – | – |
| T7.4 | ID record current fields | measured | measured values written | – | – | – |
| T8.1 | Module case at 30 and 60 min of full encode load (the higher), corrected to 35 °C room (each module) | about 69–71 °C | rating minus 10 K (75 °C if 85 °C applies) | – | – | – |
| Heat | TPS3839, TPS62825, LDO, TPS2553, hub, via | as @tab-s6heat | as @tab-s6heat | – | – | – |
| T10.1 | Soak, 200 power cycles | all clean | all clean; module 2 within 4 s | – | – | – |
| T0.5 | Display cable pin 1 to panel pin 1, each cable type | one type correct | pin 1 to pin 1 | – | – | – |
| T4.1 | Panel-end voltage at 0.8 A / 1.25 A | above 4.75 V | at least 4.75 V | – | – | – |
| T4.2 | Panel switch limit | 1.32–1.54 A | 1.318–1.540 A | – | – | – |
| T4.3 | P7 peak on a hard short; FLT7; P7_IN | at most 5.5 A | below 5.73 A (or under 500 ns); no trip; at most 6.0 V | – | – | – |
| T4.4 | 1 s short with 0.25 A on the expansion feed | no P7 time-out | no P7 time-out | – | – | – |
| T4.5 | P7 plug-in overshoot, 10 plugs | at most 7 % | at most 5.35 V | – | – | – |
| T4.6 | P7 current, capped / uncapped | about 0.9 A / at most 1.25 A | at most 1.25 A | – | – | – |
| T4.7 | Panel 3.3 V current | 0.03–0.08 A | at most 100 mA | – | – | – |
| T4.8 | PNL_FLT_N on a short; panel off until go | as stated | as stated | – | – | – |
| T4.9 | Infrared decode; short current (short at most 1 s) | decodes; about 34 mA | at most 36 mA; module 1 runs | – | – | – |
| T4.10 | Picture, touch, backlight | correct | correct | – | – | – |
| T4.11 | PANEL_3V3, SDA, SCL with the panel off; touch init after PNL_EN | below 0.3 V; after | below 0.3 V; after | – | – | – |
| T11.2 | Go, backlight steps, KILL7 | no trip | no P7 trip; KILL7 cuts P7 | – | – | – |
| T9.1 | Near-field scan | record | record | – | – | – |
| T9.2 | ESD on cable, infrared lead, USB-C shell | no damage | no damage; recovers | – | – | – |

## Colophon {-}

- **Document**: INC-P4-TP revision 1.7, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-P4-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.1 - Bring-up and Test Plan* (INC-P4-TP, revision 1.7). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos. The independent bench bring-up guide quoted here was written by a separate AI-assisted reviewer. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published; this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. EMC and safety conformity are not established.
