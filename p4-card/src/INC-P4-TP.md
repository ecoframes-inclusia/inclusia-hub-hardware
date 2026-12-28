---
doc_id: INC-P4-TP
title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Bring-up and Test Plan"
subtitle: "Bench stages from unpowered checks to the screen output, pass limits traced to their calculations, the new rc.2 hardware, and a blank measurement log for v1.0.0-rc.2"
doc_type: Test plan
board: "P4 Card (encoder build, slot S4; screen build, slot S3; combined build, slot S4)"
board_version: "v1.0.0-rc.2"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.2 (encoder, screen and combined builds), schematic and board of 24 Dec 2026; with one or two Waveshare ESP32-P4-Core-32MB modules fitted by hand"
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
  How to power and test the first P4 Cards v1.0.0-rc.2 one step at a time: unpowered checks, the power rails and
  their protection before any module is fitted, fitting the modules by hand, flashing and the recovery
  switch, the links in a motherboard slot, the current budget and heat, the panel output, and the rc.2 additions
  (panel eFuse and over-voltage cut-off, extra display power, card monitors, module 2 input gate, INT_N, combined build).
  Release candidate v1.0.0-rc.2; revision 2.2, Preliminary. Every expected value is a prediction with its source.
keywords: [test plan, bring-up, bench test, ESP32-P4, power path, reset, hand soldering, MIPI DSI, eFuse, INA3221, P4 Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (AI-assisted, REVIEW_r1.0.md) applied; technical-lead decisions P1–P6", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Review of revision 1.1 (AI-assisted) and the boards inspector's recheck applied (REVIEW_r1.1.md); technical-lead decisions of 14 Dec 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Correction to the specified state: R115/R145 stay 10 kΩ on v1.0.0-rc.1 (bench check and rework option), no-paste note for the module lands, Hub rule without a ready line", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14; T0.7 log records the meter's range", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks (last revision for v1.0.0-rc.1)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-24, status: Draft, change: "Draft for v1.0.0-rc.2: steps for the TPS2116 slot-priority mux, the TPS259470A panel eFuse (limit, soft start, over-voltage cut-off), the extra display power U606 and J605, the INA3221 and TMP112 monitors, the module 2 input gate, INT_N from both modules, R115/R145 47 kΩ and the combined build; copper rows from the board export of 24 Dec 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.1", date: 2026-12-27, status: Preliminary, change: "Review (AI-assisted) of the schematic sheets against the documents (34 rows, 11 safety points) applied as far as it concerns rc.2: P7 current not measured (0.8 A is a firmware budget rule), J605 pin 1 is 5 V and at most 0.23 A, bench supply on J601 5.0 V with a 5.5 V limit (T12.7a stops at 5.5 V), shared P7 port on Motherboard v1.0.0-rc.2 and rc.3, box off before fitting, module lands bare gold (paste on every pad), TPS2116 values settled; block diagram links two-way", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.2", date: 2026-12-28, status: Preliminary, change: "Author block, statement on AI assistance and dates in line with the project's documentation rule; no technical change", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief", rev: "2.2"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Datasheet", rev: "2.2"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Design Analysis and Verification Report (the source of the C and S numbers)", rev: "2.2"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Build and Ordering Note", rev: "2.2"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **Status: release candidate v1.0.0-rc.2. Revision 2.2, Preliminary. Calculated or from datasheets; no measured values yet.** Every “expected” value in this plan is a prediction: [C] calculated, [E] estimated, [D] datasheet or design document, or [T] target. Copper facts come from the board export of 24 Dec 2026; the board maker's impedance value for the pairs is OPEN. Results go into a separate test report, never into this plan.

### Scope and objectives

This plan covers the first assembled cards of the **Inclusia Hub P4 Card v1.0.0-rc.2 (encoder build, slot S4; screen build, slot S3; combined build, slot S4)**: JLCPCB Economic assembly, 228 factory-fitted parts on the top side [C, frozen rc.2 netlist and BOM export of 22 Dec 2026: 236 parts, 228 in the BOM (61 lines; 59 lines and 52 part codes after the over-voltage divider change), U201 and U301 fitted by hand, 6 pads empty]. The encoder carries both modules; the screen build carries U201 only, plus the panel power lead, the display cable and the infrared lead; the combined build carries both modules, with module 1 on the screen and module 2 encoding 16 streams (card type 0x0006; offered as a product build only after the bench numbers of @sec-tp-rc2) [D, rc.2 change list §1.1]. One bill of materials serves every build; the build is written into the ID EEPROM [D, design decision D6].

Steps carried over from v1.0.0-rc.1 keep their numbers. The rc.2 hardware adds the steps T12.1 to T12.17 (@sec-tp-rc2); rc.1 steps whose part changed are rewritten in place and listed in @tab-diffs. The plan answers six questions:

1. Do the power path, the two module rails, the reset chain and the protection work as calculated, before any module is fitted (stages 0 to 2)?
2. Are the hand-fitted modules soldered well, without X-ray (stage H and stage 3)?
3. Do USB flashing, the slot recovery switch (AUX1), the ID EEPROM and the slot links work (stages 4 and 5)?
4. Does the card stay inside its current budget and its temperature limits (stage 6)?
5. Does the screen build power and drive the panel without tripping the Hub's panel feed (stage 7)?
6. Do the rc.2 additions work as calculated: the slot-priority mux, the panel eFuse with its over-voltage cut-off, the extra display power, the monitors, the module 2 input gate, INT_N from both modules, and the combined build's current and heat (stage 9)?

“C” and “S” numbers (C1–C11, S1–S4) are the worst-case calculations and simulations in INC-P4-AR; “K” numbers (K1–K9) are the design risks listed there. Step numbers (T0.1 and so on) are the card's own bench test plan numbers, kept so that a result can be traced back; they do not follow the stage numbers, so @tab-stagemap lists the steps of each stage. @sec-tp-diffs lists where this plan differs from the card's bench test plan and from the independent bench bring-up guide.

### Test items and sample size

Table: Test items {#tab-items}

| Item | Quantity | Used for | Why this number |
|---|---|---|---|
| P4 Card v1.0.0-rc.2, assembled, modules not fitted | every card | Stages 0 and 1; T12.1–T12.4 of stage 9 | The modules are soldered once, with no second reflow [D, design decision]; removing one with hot air is a repair that risks the module and its neighbours, so a card fault found later can cost one or two modules |
| First-article card, modules not fitted | at least 1 | Stage 2 (pulse and fault tests) | T2.5 shorts a module rail and needs a card with no module; modules are soldered once, and removing one with hot air is a repair that risks the module and its neighbours |
| Encoder build (U201 and U301 fitted) | at least 2 | Stages H to 6 | The design passes when the stages pass on at least 2 cards per build [T, card test plan §15] |
| Screen build (U201 fitted, panel leads) | at least 2 | Stages H to 4, 6, 7 and 9 | As above |
| Combined build (U201 and U301 fitted, panel leads) | at least 1 for the bench numbers; 2 before it is offered | Stages H to 9, with T12.16 and T12.17 | Design decision: rc.2 supports the build, the product build waits for the bench numbers [D, rc.2 change list] |
| Waveshare ESP32-P4-Core-32MB | 1 or 2 per card | Stage H onwards | Chip revision v3.1 or later only (marking G, H or J; F is rejected) [D, module requirement R1] |

### Order of work in the box

The motherboard and the Power Board are brought up first with their own test plans. Stages 0 to 4 need only the card, bench supplies, a PC and a slot breakout (a mating header with sources for the slot lines). Stage 5 needs Motherboard v1.0.0-rc.2 (or v1.0.0-rc.3, with the same slot and P7 circuit) and a test firmware. The card fits every card slot (S1 to S7) of these Motherboards [D, Motherboard net list: J1301 and J1401 carry the same signals on all 40 pins]; planned are slot S4 for the encoder and combined builds and slot S3 for the screen build, beside the screen lead J102. On Motherboard v1.0.0-rc.1 the card fits too; there the P7 port feeds only the screen lead (T4.3, T4.4). Stage 7 needs the 8-inch DSI panel, both types of 22-pin flat cable, the panel power lead and the infrared receiver. Stage 9 needs, in addition, a small display with a 5 V supply and 3.3 V signals (or an electronic load) with a 10-pin GH-type lead for J605, an I²C master on the slot ID bus, and, for the over-voltage cut-off, a lab supply of 2.0 V or less with a 1 mA current limit and a 10 kΩ series resistor (T12.7b). P7 on J601 never goes above 5.5 V (@sec-tp-safety).

Table: Stages and their steps {#tab-stagemap}

| Stage | Steps |
|---|---|
| 0 Unpowered | T0.1, T0.2, T0.3, T0.6, T0.7, T12.1 |
| 1 First power, no modules | T1.1–T1.5, T2.6, T5.6a, T12.2–T12.4 |
| 2 Rails and protection before the modules | T2.1, T2.3, T2.4, T2.5, T2.7, T3.1–T3.7, T12.5–T12.8 |
| H Fitting the modules | H.1–H.6 |
| 3 Modules fitted, card alone | T7.1, T7.2, T2.2, T5.8, T5.6, T5.7, T5.1, T6.4, T5.4, T12.9 |
| 4 Slot interface on the breakout | T6.1, T6.1a, T6.6, T5.5, T5.2, T5.3, T5.9, T12.10, T12.11 |
| 5 Links in the motherboard slot | T11.1, T11.3, T6.2, T6.2b, T6.3, T6.3b, T6.5 |
| 6 Current budget, heat and soak | T7.3, T7.4, T10.1, T8.1, T12.16, T12.17, the heat rows of @tab-s6heat |
| 7 Screen build | T0.5, T4.1–T4.12, T11.2, T12.12–T12.15 |
| 8 EMC and ESD pre-scan | T9.1, T9.2 |
| 9 rc.2 additions (@sec-tp-rc2) | T12.1–T12.17: the stage column of @tab-rc2 says where each step runs; T12.16 and T12.17 (stage 6) are the combined-build bench |

### Rules for every stage

- Work through the stages in order. **A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.**
- Use a current-limited bench supply for every first power-up: slot 5 V at 5.00 V on J501 pins 2 and 4, current limit 100 mA without modules and 0.6 A with modules, unless a step says otherwise [D, card test plan §0; technical lead decision (P6): 0.6 A is above the 0.48 A worst start-up surge of S1 and below the slot limit (0.85 A for S4 [D, design decision log, 21 Dec 2026]), so the supply does not limit during a surge and cause a false brown-out]. **Combined build:** its peak is about 0.7–0.75 A or more (estimated) [E, rc.2 change list], above 0.6 A; the bench limit for T12.16 and T12.17 is OPEN (design team decision before the step).
- Record the card serial number, the build, the module serial and marking in each position, date, room temperature, instrument and settings for every reading.
- Keep scope captures of T3.1, T3.4, T4.3, T5.6 and T7.2: they are the bench evidence for simulations S1–S4 [T, card test plan §15].
- No panel power before the cable check T0.5 has passed, and no firmware that switches the panel on before the Hub's “go” (@sec-tp-safety).

### Abbreviations

Table: Abbreviations used in this plan {#tab-tp-abbr}

| Term | Meaning |
|---|---|
| 5V_OR | The card's 5 V node after the slot-priority mux U101 (slot 5 V, or the bench USB-C 5 V when the slot 5 V is absent or low: a slot voltage below about 3.7–4.4 V counts as absent) |
| 5V_M1, 5V_M2 | Buck inputs of module 1 and module 2, after the 50 mΩ shunts R561 and R562 |
| AUX1 | Slot pin 37; high or open selects module 1 for recovery, low selects module 2 |
| AUX_5V, AUX_PWR_EN, AUX_FLT_N | The extra display's 5 V (J605 pin 1, after U606), its enable (module 1 GPIO12) and its fault flag (module 1 GPIO13) |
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
| eFuse | U601 TPS259470A: the panel feed's switch with current limit, soft start (dV/dt), over-voltage cut-off and fault flag |
| ID record | The card's identity data in the ID EEPROM (build, currents, TDM formats) |
| INA3221, TMP112 | The card monitors U504 (address 0x43) and U505 (address 0x4B) on the slot ID bus |
| NSEL1 | Inverted AUX1 inside the card's recovery switch |
| OVLO | Over-voltage lock-out: the eFuse cuts the panel feed off above its trip and restarts below its release |
| P7 | The Power Board's 5 V panel feed, on its own lead (screen and combined builds) |
| PNL_EN | Module 1's enable line for the panel eFuse U601 (high = panel on) |
| PSM | Power-save mode of the buck converter, below about 0.53 A per buck |
| QFN, VSON, WSON | Leadless IC packages with their pads under the body |
| ROM loader | The chip's own boot program in ROM used for flashing |
| SPI | Serial peripheral interface (the slot link that carries the encoded audio) |
| SUP1_VDD, SUP2_VDD | Supply node of each module's TPS3839 supervisor (VMOD through 1 kΩ) |
| TDM | Time-division multiplexed audio bus |
| TP | Test pad (bare copper pad, no part) |
| USB-Serial-JTAG | The ESP32-P4's on-chip USB port for flashing and console |
| VMOD1, VMOD2 | The 3.39 V module rails of module 1 and module 2 |
| WP | Write protection input of the ID EEPROM |

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supply | Two separate channels, at least 3 A each, current limit and current readout [D, card test plan §1]: slot 5 V on J501 (0–6 V, for the slot over-voltage step T3.3), and P7 on J601 at 5.0 V with its voltage limit set to 5.5 V at most [D, schematic sheet 06_SCREEN]. The P7 channel's meter is the P7 current reading on the bench. Lab supply of 2.0 V or less with a 1 mA current limit and a 10 kΩ series resistor for T12.7b |
| Pulse and dip source | MOSFET switch with a function generator, or a programmable supply with steps of 10 µs or shorter (dip and over-voltage tests) |
| Electronic load | At least 3 A, constant current and transient mode: module rails before the modules are fitted, panel 5 V (J602), panel 3.3 V |
| Meters | Digital multimeter with diode test and a µA range (T1.4); LCR meter with DC bias (or a bias jig) for the capacitor check T2.7; DC clamp meter or series ammeter for the P7 current on the P7 lead in the Hub (nothing in the Hub reads it) |
| Scope and current probe | 4 channels, at least 200 MHz; current probe of at least 20 A peak and 5 MHz, or a 10 mΩ shunt; 500 ns resolution or better for the short tests |
| USB | 1 m USB-C cable and a 5.25 V supply with a USB-C breakout (hot-plug test); PC with esptool or ESP-IDF; 3.3 V USB-to-UART adapter |
| Slot breakout | J501 mate with sources and pull-ups for RESET_N, BOOT_N, AUX1, UART pins 8/10, SPI, TDM A/B, 3V3_SLOT and the ID I²C (with its own 2.2–4.7 kΩ pull-ups: the card has none) [D, netlist] |
| Motherboard and Power Board | Motherboard v1.0.0-rc.2 (or v1.0.0-rc.3): slot S4 (encoder and combined builds) or S3 (screen build, beside the screen lead J102), with KILL7 and FLT7 readable; Motherboard v1.0.0-rc.1 for T4.3 and T4.4, if at hand |
| Screen set | 8-inch DSI panel; both 22-pin 0.5 mm cable types (same-side and opposite-side contacts); panel power lead; TSOP-class infrared receiver and remote |
| Temperature | Type K thermocouples (at least 4) or an infrared camera; the closed box, or a heated box at 35 °C and 40 °C |
| Clock | Frequency counter with at least 0.1 ppm resolution at 12 MHz, with a low-capacitance active probe (1 pF class) or a near-field loop (T6.4) |
| EMC | Near-field probe; ESD gun, or the test lab |
| Module fitting | Lead-free solder paste and a way to put it on every pad (at U301 a flat stencil; at U201 a stencil with openings over the 14 nearby parts, or paste on the module); flux; hot air or hot plate; fine soldering iron; solder wick; stereo microscope; a way to press the module flat while the solder melts [D, design decision log, 27 Dec 2026] |
| Safety | ESD wrist strap and grounded mat; heat-resistant mat |

**Test pads.** Bare round pads of 1.5 mm. Coordinates in mm, board frame, read by script from the placed rc.2 model of 22 Dec 2026 [C, `INC-P4-PB-TP-BG_r2_counts.py`]: the 15 pads keep the v1.0.0-rc.1 nets and positions, and TP2 is still at (35.3, 16.0), next to U201's CHIP_PU pad. The next-revision items 2/3 (TP labels or a legend, TP2 back into the field, pads for HUB_3V3, PANEL_3V3, 5V_OR and VBUS_F) are not on rc.2. New: TP16, PNL_OVLO, Ø1.0 mm at (28.7, 74.3) [C]. Other copper runs 0.052–0.087 mm from the mask opening at TP1, TP3, TP4, TP6–TP8 and TP11–TP13; at TP12 a slip can touch CHIP_PU2: use a fine tip [C]. Ground for probes: TP14, TP15, or J501 pins 6, 9 and 14.

Table: Test pads of v1.0.0-rc.2 (same positions in the board export of 24 Dec 2026) {#tab-tps}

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

Other nodes are probed at part pins. Use the placement file (CPL) or the silk label map (PDF) to find parts: in rc.2, 157 labels are printed on the top silk and 79 are hidden [C, silk check of the board export of 24 Dec 2026]; the public label map is OPEN: release step.

Table: Probe points without a test pad {#tab-probes}

| Net | Probe at | Used in |
|---|---|---|
| VBUS_F | C102 or C103, or U101 pin 6 | T3.1 hot-plug peak, T12.2, T12.3 |
| 5V_OR | C104 or C105 | T2.1, T3.1–T3.7, T12.2, T12.3 |
| MUX_PR1 | R106/R107 junction (U101 pin 4) | T12.3 |
| 5V_M1, 5V_M2 | C113, C143 (buck side of R561, R562) | T12.9 |
| VMOD2_EN | C150 | T2.6 (enable delay of module 2) |
| SUP1_VDD, SUP2_VDD | C117, C147 | T3.6 (supervisor supply pulled low on a brown-out) |
| BO1_OUT, BO2_OUT | U113, U143 pin 1 | T2.1 brown-out trips |
| CHIP_PU1, CHIP_PU2 | TP2, TP7 (or C118, C148) | reset tests |
| VMOD1_SW, VMOD2_SW | switch end of L111, L141 | T2.5, T9.1 |
| HUB_3V3 | C402 | T1.3 |
| NSEL1 | R516 pin 2 | T5.5 |
| P7_IN | C601 | T4.3–T4.5 |
| PANEL_5V | TP13, or C604 and J602 | T1.5, T4.1–T4.4 |
| PNL_EN, PNL_OVLO, PNL_FLT_N, PNL_DVDT, PNL_ILIM | U601 pins 1, 2, 4, 7, 9 (or R602, R608 pin 1, R603, C608, R601) | T4.2, T4.8, T12.5–T12.7 |
| AUX_5V | C610, or J605 pin 1 | T12.8, T12.12–T12.14 |
| AUX_PWR_EN, AUX_FLT_N | R622 pin 1; R623 pin 2 | T12.8, T12.12, T12.13 |
| INT_N; M2_INT_DRV | J501 pin 16 (Q502/Q503 drains); Q503 gate (R519) | T6.6, T12.11 |
| PANEL_3V3 | C605 | T4.7 |
| IR_VS | C607 | T4.9 |

Table: Bench wiring of J501 without a motherboard (pin 1 at the front edge) {#tab-wiring}

| Function | J501 pins | Bench source |
|---|---|---|
| SLOT5V | 2, 4 | Supply at 5.00 V, current limit as each step says |
| GND | 6, 9, 14, 20, 25, 30, 34, 39 | Supply and logic ground (pin 39 is also the presence pin, tied to GND on the card) |
| 3V3_SLOT (ID EEPROM and monitors only) | 1, 17 | 3.3 V, current limit at most 50 mA; current meter in series for T12.10 |
| ID_SD, ID_SC | 27, 28 | I²C master with 2.2–4.7 kΩ pull-ups to 3V3_SLOT |
| INT_N | 16 | 10 kΩ pull-up to 3.3 V (T6.6) |
| RESET_N, BOOT_N, AUX1 | 11, 13, 37 | 3.3 V logic |
| UART to the selected module | 8 (to the card), 10 (from the card) | 3.3 V USB-to-UART adapter |
| SPI | 19 MOSI, 21 MISO, 23 SCLK, 24 CE0, 26 CE1 | Stage 5 only (motherboard) |
| TDM A, TDM B | A: 12 BCLK, 35 WS, 40 data; B: 18 BCLK, 22 WS, 29 data | Stage 5 only (motherboard) |
| Not connected on this card | 3, 5, 7, 15, 31, 32, 33, 36, 38 | Leave open |

## Safety during tests {#sec-tp-safety}

- **Low voltage only.** Every voltage on the card is about 5 V or less. The hazards are shorts, hot parts and hot tools.
- **Box off before fitting or removing the card.** Fit or remove the card only with the box off and the power plug out. Plug or unplug the screen cable and the leads only with the box off [D, design decision log, 19 Dec 2026]. On the bench, switch the supplies off first; the only live plugging is the bench step T4.5, never in the Hub.
- **Panel power lead polarity.** J602 pin 1 is +5 V, pin 2 ground. The panel power lead (XH to MX1.25) is made by the builder, and nothing on the card protects the panel against a reversed lead [D, net list: J602.1 = PANEL_5V, J602.2 = GND, no part in series]. Before the first connection, check + and − at the panel plug with a meter against the panel's own marking.
- **P7 lead polarity.** Check + and − of the P7 lead for J601 with a meter before its first connection: a reversed P7 lead puts a negative voltage on the monitor U504, whose inputs take no more than −0.3 V [D, INA3221 datasheet §6.1]; the eFuse U601 withstands down to −15 V [D, TPS25947 datasheet].
- **J601 and J602 can be swapped.** J601 (P7 in) and J602 (panel 5 V out) are the same 2-pin XH connector [D, net list and parts list]. Swapped, P7 feeds the panel net directly: the screen stays dark, U602 and U606 get supply before the firmware's go, and the eFuse's 1.31–1.69 A limit and its 6.07–6.63 V cut-off are by-passed: the card cannot switch it off. No damage is expected: U601 blocks reverse current [D, TPS25947 §8.1]. Label the P7 lead “P7 IN, J601” and check both plugs before power.
- **P7 on J601: 5.5 V at most.** Feed J601 only from the Hub's P7 port (cut-off 5.64–5.86 V) [D, Power Board]. A bench supply on J601 is set to 5.0 V, with its voltage limit at 5.5 V at most [D, schematic sheet 06_SCREEN]. The panel LDO U602 is rated 6.0 V absolute maximum [D, TLV757P datasheet §5.1]; the card's own cut-off (off at 6.07–6.63 V, on again at 5.52–6.05 V [C]) lies above that rating, so it cannot protect U602: it is a backup only.
- **P7 and the slot 5 V are never joined**, on the bench or in the Hub: the Motherboard's slot switch blocks reverse current only while it is off [D, schematic sheet 06]. On the bench, keep the two supply channels apart.
- **Modules are soldered once, with no second reflow.** Removing a module with hot air is a repair that risks the module and its neighbours; plan the tests so that it is never needed. Never fit a module on a card that has not passed stages 0 and 1 [D, design decision]. The rail short of T2.5 is done only on a card without modules.
- **Panel cable first.** Never power the panel through a cable that has not passed T0.5: a cable with the wrong contact side puts the panel's pin 1 (3.3 V) on its pin 22 [D, independent review (AI-assisted) EN-03].
- **Panel off until “go”.** The panel eFuse (U601) stays off from power-up until the Hub's go; firmware must keep PNL_EN low until then [D, requirement R14a; rc.2 change list E: EN/UVLO ← PNL_EN with the 100 kΩ pull-down R602].
- **Extra display off until firmware turns it on.** U606 stays off (AUX_PWR_EN held low by R622, 100 kΩ). Firmware turns it on only after the bench has shown J602 at least 4.75 V with the aux load (T12.14) [D, rc.2 aux proposal §0]. **J605 pin 1 carries 5 V** (AUX_5V, from the panel 5 V through U606) [D, net list]; the signals are 3.3 V logic. The display must take a 5 V supply and have 3.3 V signals: never connect a display whose supply pin wants 3.3 V. A 5 V logic display needs a level shifter in its lead [E, rc.2 aux proposal]. Load at most 0.23 A: U606 limits at 0.23–0.30 A [C]; 0.30 A is the upper end of the limiter, not a usable load.
- **Backlight cap.** The firmware caps the backlight at **0.4 A** of panel current until T4.1 passes in the Hub; the P7 chain is about 430–480 mΩ [C/E] [D, design decision log, 15 Dec 2026]. After T4.1 the rule is: total at J601 (panel 5 V, panel 3.3 V and extra display) at most 0.8 A in normal use [D, design decision log, 24 Dec 2026], so the panel 5 V may take up to 0.7 A while the extra display is off; while it is on, the panel 5 V stays at 0.4 A or less and the extra display at 0.23 A or less. This is a firmware rule: the P7 current is not measured (no monitor on the card or the Motherboard reads it [D, Motherboard v1.0.0-rc.2 net list]); the firmware keeps the 0.8 A by limiting the backlight level and the extra display, and the current per backlight step comes from T4.6 (OPEN until then). The only hardware limit for the sum is U601, 1.31–1.69 A [C]. The cap also protects the panel's MX1.25 power contact (about 1 A per contact [E, distributor data]) and keeps the panel at its 50 °C limit [E, thermal model] [D, technical lead decision (P4)]. In rc.2 the panel current changes layer once: PANEL_5V, through two 0.30/0.60 mm vias at (31.15, 80.80) and (31.75, 80.80); P7_IN reaches U601 on L1 without a via [C, copper export]. Run uncapped only for the short readings that ask for it (T4.6 and the via row of @tab-s6heat).
- **ID write protection.** JP501 is never soldered. It is shorted with fine tweezers only while the ID record is written, then released [D, design team decision].
- **Bench USB-C.** The top-edge USB-C is a service port for work with the lid off [D, enclosure design]. Its hot-plug peak is a design gate (T3.1). In rc.2 the mux U101 (TPS2116) gives the slot 5 V priority: the USB 5 V feeds the card only when the slot 5 V is absent or low [D, next-revision list item 26]: the slot-first rule holds only while the slot is above the switch-over level of about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C, TPS2116 §6.5], so a slot voltage below about 3.7–4.4 V counts as absent, and below it the PC feeds the card. **Do not connect J401 to a PC while the card is in a powered Hub** [D, technical lead decision (P3)]; the rule stays for rc.2 until T12.3 has passed, and after that J401 in a powered Hub is for service only.
- **Hot work.** Hot air and hot plates reach several hundred °C; let the card cool before touching it. Keep hot air off the already-fitted module when fitting the second one.
- **ESD.** Wrist strap and grounded mat; the module pins, USB and DSI lines are sensitive.

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks (card as assembled, modules not fitted)

If the manufacturer did not fit a through-hole connector (J501, J601, J602, J604), the project lead fits it first (J605 is a JLC-fitted SMD part in rc.2 [D, owner decision, “jlc fit”]): J501 seated flat, pins square to the edge, pin 1 at the front [D, card test plan step 0].

Table: Stage 0 {#tab-s0}

| Step | Do | Expected | Source |
|---|---|---|---|
| T0.1 | Look: LED D101/D201/D301 and diode D111/D141/D142 polarity; J501 pin 1 at the front; no bridges on U402 (QFN, 0.5 mm pitch), U111/U141 (VSON), U101 (SOT-583, 0.5 mm pitch), U601 (VQFN-10, 0.45 mm pitch), U504 (QFN-16), U606 (WSON-6) and U604/U605; the new parts as T12.1 | as drawn | [D, independent review (AI-assisted); design notes]; [D, rc.2 BOM footprints] |
| T0.2 | Resistance to GND with the red (positive) lead on the rail: SLOT5V, 5V_OR, 5V_M1, 5V_M2, VBUS_F, VMOD1, VMOD2, HUB_3V3, 3V3_SLOT, P7_IN, PANEL_5V, AUX_5V, PANEL_3V3. Then reverse the leads and record only | red lead on the rail: above 1 kΩ on every rail; 5V_OR about 26 kΩ or less (two brown-out dividers of 52.1 kΩ in parallel, plus loads), lower if the meter's test voltage lights D101 through R104 (2.2 kΩ). Reversed: record only, diode readings are expected | [E]; [C, netlist values 47 kΩ + 5.1 kΩ; R104 2.2 kΩ and D101 from 5V_OR to GND] |
| T0.3 | No short between adjacent pins of J501 (40), J603 (22), J601, J602, J604 | above 1 MΩ, except between GND pins | [T, card test plan] |
| T0.6 | Not-fitted check: C106, C116, C146, R207, R208 lands empty; Q502, R517 and R206 fitted (new in rc.2); JP501 open (ohmmeter across its two pads, and look for a bridge); U201 and U301 lands under the microscope | parts as listed; JP501 above 1 kΩ, no bridge; module lands bare gold (no solder on them), flat, no bridges | [C, rc.2 netlist against the placed model: 8 parts not in the BOM]; [D, rc.2 change list item 20]; [D, rc.2 layout plan: no paste on U201/U301 and JP501 in the footprints' paste layer (item 33); the order files put no paste there and JLCPCB prints none]; no opening in the Gerber paste layer of 24 Dec 2026 [C] |
| T0.7 | R115 and R145 value: ohmmeter from U112 pin 2 (red) to TP2 (black), and from U142 pin 2 (red) to TP7 (black); in this polarity D111/D141 block the 470 Ω path; read after C118/C148 have charged; record the meter's range | 30–50 kΩ each (47 kΩ fitted in rc.2; unpowered parts in parallel can lower the reading) | [D, next-revision item 29, ruling: 47 kΩ, C25792]; lower limit 30 kΩ [T], it still tells 47 kΩ from the 10 kΩ of rc.1 |

### Stage 1: first power, slot 5 V only, no modules (every card)

Card on the bench, modules not fitted, slot 5 V at 5.00 V on J501 pins 2 and 4, current limit 100 mA.

Table: Stage 1 {#tab-s1}

| Step | Do | Expected | Source |
|---|---|---|---|
| T1.1 | Input current, no module, no USB host | at most 50 mA | [E, C9: card logic about 0.03 A] |
| T1.2 | Meter TP1 (VMOD1) and TP6 (VMOD2), no load | 3.334–3.489 V (C1 plus up to 40 mV power-save rise) | [C, C1]; [D, motherboard component check, PSM rise]; [D, technical lead decision (P2)] |
| T1.3 | Meter HUB_3V3 at C402 | 3.267–3.333 V | [D, TLV75733P] |
| T1.4 | Back-feed: slot supply off and disconnected from J501, bench USB-C on J401. Meter SLOT5V (TP11) to GND (TP14); then a µA meter from TP11 to TP14 | at most 0.1 V; current: almost nothing expected (reverse blocking starts when the output is 42 mV, 70 mV maximum, above the used input; leakage out of an input 0.001 µA at 25 °C and 0.15 µA at 105 °C, typical, no maximum given): record | [D, requirement R6]; [D, next-revision item 26: U101 TPS2116 slot-priority mux]; [D, TPS2116 datasheet §6.5 and §7.3.4] |
| T1.5 | P7 at 5.0 V on J601, no module (PNL_EN held low by R602); meter PANEL_5V (TP13) and AUX_5V (C610) | both at most 0.1 V (eFuse and aux switch off) | [D, rc.2 netlist: R602 and R622 100 kΩ pull-downs] |
| T2.6 | Scope VMOD2_EN (C150) and VMOD2 (TP6) at power-up, 10 power-ups | one clean rise each time, no chatter or restart; VMOD2 starts 0.6–3.4 s after the slot 5 V | [C, C4: RC delay 585–3360 ms] |
| T5.6a | Scope TP2 and TP7 against the slot 5 V, 10 power-ups | CHIP_PU1 high 121.7–354.6 ms and CHIP_PU2 high 0.70–3.71 s after power; one clean rise each, no repeated reset; once up, with the card warm, CHIP_PU1 and CHIP_PU2 at least 3.0 V | [C, S1; plus up to about 1 ms for the rise through 47 kΩ (R115/R145, fitted in rc.2) and 10 nF (N4)] |

Stage 1 also runs T12.2–T12.4 of @tab-rc2 (slot-priority mux and the module 2 input gate).

**Stop rule.** If any step of stage 1 fails, no module may be fitted on that card.

### Stage 2: rails and protection before the modules (first article, design gates)

These pulse and fault steps check the margins that are under 10 % in the analysis; stage 2 also runs T12.5–T12.8 of @tab-rc2 (panel eFuse, over-voltage cut-off and aux limit, with the enables driven from the bench). They run on at least one card **before its modules are fitted**; the module load is an electronic load on TP1 or TP6. T2.5 must run before fitting: the modules are soldered once, and a short on a fitted module's rail would risk the module.

Table: Stage 2 {#tab-s2}

| Step | Do | Expected | Source |
|---|---|---|---|
| T2.1 | Ramp the slot 5 V slowly up and down; scope BO1_OUT and BO2_OUT | rising trip 3.936–4.242 V; falling trip 3.847–4.200 V | [C, C2] |
| T2.3 | Load step 0.1 to 0.45 A on each VMOD at 4.75 V input; scope VMOD and CHIP_PU | VMOD minimum above 3.141 V; no change on CHIP_PU | [C, design decision: threshold through 1 kΩ, at most 3.141 V] |
| T2.4 | VMOD ripple at about 0.33 A load (busy module) | at most 30 mV peak to peak | [E]; [C, C9: 0.25 A at 5 V is about 0.33 A at 3.39 V] |
| T2.5 | Short VMOD to GND for 10 ms (no module); current probe on the inductor | hiccup about 13 µs on, 100 µs off; inductor peak at most 4.95 A; recovers by itself; no damage | [C, C3: 4.9 A worst case]; [D, TPS62825 §7.3.5; inductor saturation 4.95 A] |
| T2.7 | Capacitance of loose C96123 (47 µF, 10 V) and C96446 (10 µF) from the same reel, at 5 V DC bias | C96123 at least 15 µF each (S3, S4 assume 15–20 µF); C96446 expected 4–6 µF, pass at least 3 µF each | [E, S3 and S4 assume 15–20 µF effective]; [E, C5: the 10 µF 0603 keeps about 40–60 % at 5 V]; [D, TPS62825: at least 3 µF effective input capacitance] |
| T3.1 | Hot plug: 1 m cable from 5.25 V into J401, card unpowered, then again with the slot on, 10 times each; scope VBUS_F and 5V_OR | VBUS_F at most 5.69 V; 5V_OR at most 5.54 V; never above 5.8 V | [C, S3 with the 0.2 Ω + 47 µF fix] |
| T3.2 | Bench USB-C from a 4.75 V source through 0.3 Ω, card drawing 0.53 A | 5V_OR at least 4.42 V (above the 4.242 V rising trip) | [C, S3: 66–106 mV drop] |
| T3.3 | Slot over-voltage: 5.96 V for 100 µs, then 5.70 V for 1 s | no damage; VMOD 3.334–3.489 V; no reset needed | [C, C10, 6 V parts at 98–99 %, waived]; [D, Power Board fault bounds] |
| T3.4 | Slot dips 0.5–2 V deep, 50 µs to 1 ms wide; scope CHIP_PU1/2 and SUP1_VDD | either no change on CHIP_PU, or a low of at least 120 ms; never a low shorter than 1 ms | [C, S2]; [D, ESP32-P4 reset low time at least 1 ms] |
| T3.5 | Slot dips 0.3–0.5 V, any width; scope SLOT5V, 5V_OR and CHIP_PU | record the 5V_OR drop (in rc.2 through the TPS2116 mux; the S2 figures are for the rc.1 ideal diodes; the re-run for the mux is OPEN); a reset of at least 120 ms is allowed and logged; a short pulse fails | [E, S2] |
| T3.6 | Ramp the slot 5 V down to 3.5 V and back | both CHIP_PU low for at least 120 ms; restart clean; SUP1_VDD and SUP2_VDD pulled to 2.75–2.89 V | [C, S2 fix] |
| T3.7 | Slot 5 V to 0 V with 0.44 A on each VMOD | CHIP_PU below 0.75 V while VMOD is still at or above 3.0 V | [C, S2: VMOD at least 3.10 V when the reset arrives] |

### Stage H: fitting the modules by hand

Only on a card that passed stages 0 and 1. The project lead fits the modules [D, design decision].

- **H.1 Check the module.** Chip marking G, H or J (revision v3.1 or later); F is rejected (T0.4) [D, requirement R1]. The underside must be flat with no bare copper; if not, stop and ask the project lead [D, design decision log, 24 Dec 2026].
- **H.2 Prepare the lands and apply paste.** The two module lands are bare gold (ENIG) and carry no solder: the order files put no paste on U201, U301 and JP501 and JLCPCB prints none there [D, rc.2 layout plan, item 33]; the Gerber paste layer of 24 Dec 2026 has no opening there [C]. The modules are fitted after assembly and need lead-free solder paste on every pad. At U301 a flat stencil can lie on the card. At U201, 14 small parts stand close to the land, so a flat stencil of the usual size does not lie flat: use a stencil with openings over those parts, or put the paste on the module. No fitting method has been tried on this version yet [D, design decision log, 27 Dec 2026].
- **H.3 Solder once.** Place the module on the pasted lands and solder it once, with hot air or a hot plate. Maker profile of the sister module ESP32-P4-Module: lead-free, peak about 238–241 °C, above 217 °C for about 70–80 s, solder once [D, module maker's profile]. Press the module flat on the card while the solder melts; no solder or flux residue under it: a gap of only 0.1 mm under the module can cost up to 0.09 A of the lasting current [C]. The encoder needs both modules; fit both before any power. No second reflow of a fitted module; removing one with hot air is a repair that risks the module and its neighbours [D, design decision].
- **H.4 Look, without X-ray.** Module flat; under magnification a joint on every edge pad and no bridge along the castellations, especially at CHIP_PU (pad 1), the UART pads and the rail pads 74–76 [D, card test plan step 3].
- **H.5 Short check, before any power.** Buzz VMOD1 and VMOD2 against GND for shorts [D, P1]; buzz neighbouring edge pads of different nets, and each signal pad against GND [D, design decision log, 24 Dec 2026]; then resistance from GND to VMOD1 and VMOD2 and to TP2–TP5, TP7–TP10, compared with the same card before fitting. This finds shorts only; every test-pad net also reaches other parts on the card. Limit OPEN: record the first card as the reference.
- **H.6 Functional proof of the joints.** A module that boots, prints its ROM log on TP4 (or TP9), enters the ROM loader on BOOT and answers on USB is soldered on its power, reset, UART and USB pads (stage 3). The ground pads cannot be proven without X-ray; the heat run of stage 6 is the indirect check [D, card test plan §2].

### Stage 3: modules fitted, card alone on the bench

Slot 5 V at 5.00 V, current limit 0.6 A (P6), unless stated. Cards of the screen build have U201 only; the U301 rows do not apply to them. Stage 3 also runs T12.9 of @tab-rc2 (monitor readings against the bench).

Table: Stage 3 {#tab-s3}

| Step | Do | Expected | Source |
|---|---|---|---|
| T7.1 | 5 V current with the modules booted and idle, before any go | at most 0.35 A steady; predicted 0.23–0.33 A (encoder) | [T, slot pre-go rule, requirement R4]; [E, C9]; [C, S1] |
| T7.2 | Scope the slot 5 V current during start-up | surges shorter than 1 ms; predicted typical 0.18–0.27 A, worst corner 0.48 A; pass at most 0.7 A peak (the budget), below the 0.85 A slot limit | [C, S1]; [D, design decision log, 21 Dec 2026] |
| T2.2 | VMOD1 and VMOD2 at 4.40 V and at 5.25 V input, modules running | 3.334–3.489 V: the bucks run in power-save mode below about 0.53 A, so at every normal module load, and VMOD can sit up to 40 mV above C1 | [C, C1, C3]; [D, motherboard component check, PSM rise]; [D, technical lead decision (P2)] |
| T5.8 | Boot log on TP4 (module 1) and TP9 (module 2) at 115200 baud, ground on TP14 | ROM log shows chip revision v3.1 or later; firmware runs at 400 MHz | [D, requirement R1]; [E, ROM log baud rate] |
| T5.6 | Time from the slot 5 V to the CHIP_PU2 release (TP7), 10 cold starts | 0.70–3.71 s; the firmware on the Hub side waits at least 4 s before it talks to module 2, then polls | [C, S1]; [D, independent review (AI-assisted) EN-02] |
| T5.7 | Stagger between the CHIP_PU1 and CHIP_PU2 releases | at least 0.34 s (calculated window 0.34–3.6 s) | [C, S1 gives 343 ms; C4, the hand calculation, gives 355 ms] |
| T5.1 | J401 to a PC | the CH334F hub and 2 USB-Serial-JTAG devices enumerate (1 on the screen build); flash and verify each module | [D, requirement R6] |
| T6.4 | CH334F 12 MHz clock, measured directly: frequency counter with a low-capacitance active probe on HUB_XO (Y401 pin 3), or a near-field loop over Y401. Not by counting USB start-of-frame packets, which measures the host's clock | within ±500 ppm; record the value (crystal ±10 ppm, ±20 ppm over temperature, plus load pulling) | [D, USB 2.0: ±500 ppm for the high-speed upstream link; the links to the modules are full-speed]; [D, crystal data] |
| T5.4 | Buttons SW201/SW202 (module 1) and SW301/SW302 (module 2): press and release at 0.05 s, 0.3 s and 1 s, 10 times each; scope CHIP_PU (TP2, TP7) and SUP1_VDD / SUP2_VDD (C117, C147) | clean reset or download each time; CHIP_PU low at most 0.1 V while pressed; the module starts again after the release, with no repeated reset; SUP_VDD at least 3.25 V while the reset is held; CHIP_PU above 0.75 × VMOD within about 5 ms of the release | [C, N4 with 47 kΩ (fitted in rc.2): SUP_VDD at least 3.265 V while held, 75 % of VMOD 0.7–1 ms after release]; 3.25 V and 5 ms [T] |

### Stage 4: slot interface on the breakout (ID, INT_N and the recovery switch)

Breakout on J501 as @tab-wiring. 3V3_SLOT at 3.3 V on pins 1 and 17 for T6.1. Stage 4 also runs T12.10 and T12.11 of @tab-rc2 (monitor addresses, 3V3_SLOT current, INT_N from both modules).

Table: Stage 4 {#tab-s4}

| Step | Do | Expected | Source |
|---|---|---|---|
| T6.1 | ID EEPROM: read at 0x50 (0x58 = ID page); short JP501's two pads with fine tweezers (no solder), write the ID record, release, read back | answers at 0x50 and 0x58; read-back CRC correct; WP current while shorted about 0.33 mA | [D, requirement R3]; [C, 3.3 V / R512 10 kΩ] |
| T6.1a | With JP501 open again, try a second write; read back | the write is refused; content unchanged, CRC correct | [D, design team decision] |
| T6.6 | INT_N with a 10 kΩ pull-up on pin 16: power, boot, reset and flash both modules, with test firmware that does not drive INT_DRV (module 1 GPIO pad 45) or M2_INT_DRV (module 2 GPIO33, pad 45) | pin 16 stays at least 0.9 × the pull-up rail in every state: Q502 and Q503 are fitted in rc.2 and held off by R517 and R519 (100 kΩ) | [D, rc.2 change list B and item 20] |
| T5.5 | AUX1 high (3.3 V): meter NSEL1 | at most 0.3 V | [E]; [D, 2N7002 threshold 1.0–2.5 V] |
| T5.2 | AUX1 high: BOOT_N low plus a RESET_N pulse, BOOT_N held low 10 ms or more after the RESET_N release (the chip needs 3 ms or more [D, firmware brief item 2.7]), UART on pins 8/10; meter TP2 while RESET_N is low; scope SUP1_VDD as in T5.4 | module 1 enters the ROM loader and flashes; module 2 keeps running; CHIP_PU1 at most 0.14 V while RESET_N is low; one clean reset, no repeated reset after the release; SUP1_VDD at least 3.25 V. The edges on RESET_N, BOOT_N and NSEL1 are slower than the gate datasheet asks: accepted, and one clean reset is the bench check | [D, requirement R5]; [C, C7; N4 with 47 kΩ]; [D, schematic sheet 08: slow edges accepted] |
| T5.3 | AUX1 low: the same for module 2; meter TP7 | module 2 flashes; module 1 keeps running; CHIP_PU2 at most 0.14 V | [D, requirement R5]; [C, C7] |
| T5.9 | Power-up with BOOT_N idle and the slot UART idle (high), 10 times | normal boot from flash every time | [D, requirement R5]; [D, decision D2: the slot UART reaches GPIO38 during reset, which cannot change the boot mode because GPIO36 is pulled up on the module (P5)] |

### Stage 5: links in the motherboard slot

Card in a slot of Motherboard v1.0.0-rc.2 (or v1.0.0-rc.3): S4 for the encoder and combined builds, S3 for the screen build (beside the screen lead J102); the card fits every card slot S1 to S7 [D, Motherboard net list]. Fit or remove the card only with the box off and the power plug out (@sec-tp-safety). Motherboard test firmware. The encoder rows apply to S4; T6.5 applies to S3. **J401 stays unplugged while the card is in a powered Hub** (P3): flash the test firmware in stage 3 and read the results through the motherboard. The hub clock check T6.4 is in stage 3.

Table: Stage 5 {#tab-s5}

| Step | Do | Expected | Source |
|---|---|---|---|
| T11.1 | Slot power-on order: both steps apply, first the card ID, then for this card the ready line INT_N; the Hub keeps its drivers off for at least 4 s after the slot 5 V is good (the 4 s rule, kept for every card); the card stays quiet until then | ID read by the motherboard, then INT_N seen; slot current inside the pre-go allowance | [D, the Motherboard's slot standard, power-on order]; [D, Hub firmware rule: the 4 s rule stays, because the Hub also meets rc.1 cards, which need it and have no INT_N] |
| T11.3 | Encoder or combined build in S4: scope M2_TDMA_BCLK at U301 pad 4, M2_CE1 at U301 pad 13 and VMOD2 (TP6) from slot power-on, 5 power-ups | both lines low or high-impedance (below 0.5 V) until VMOD2 is up; VMOD2 does not rise before its enable delay (no back-feed). In rc.2 the gate U507/U508 on VMOD2 blocks the lines in hardware; the Hub still keeps its 4 s rule for every card, because it also meets rc.1 cards, which need it and have no INT_N | [D, rc.2 change list item 30: SN74LVC244A and SN74LVC1G125 on VMOD2, Ioff]; [D, motherboard rule: CARD_DIS_S4 held high for at least 4 s (N5)]; 0.5 V [T] |
| T6.2 | SPI link (K3) at 10 MHz, then at 16 MHz, with CE0 and CE1 alternating; scope the gap between the chip selects | 0 CRC errors in 30 min at each speed; chip-select gap above 5 ns | [C/E, C8]; [D, SN74LVC1G125 enable and disable times] |
| T6.2b | Scope at the module castellations: SCLK at U301 pad 10, CE0 at U201 pad 13, CE1 at U301 pad 13 | record the 10–90 % edge times and ringing; predicted edges below 10 ns | [E, INC-P4-AR: routed lengths above the 60 mm card rule] |
| T6.3 | TDM (K2) 8 × 16 bit at 6.144 MHz on A and B into both modules; 16-stream sweep; scope TDMA_BCLK at U301 pad 4 (the far module) | bit-exact for hours; record the edges; encoder load logged | [D, requirement R8; first release]; [C, C8] |
| T6.3b | TDM 8 × 24 and 8 × 32 at 12.288 MHz, only after K2 is solved in firmware | bit-exact, or the format is not offered in the ID record | [D, requirement R8]; [E, ESP32-P4 slave clock limit about 7.8 MHz, about 10 MHz on revision 3] |
| T6.5 | Screen build: the screen link UART at 4 Mbaud on pins 8/10 | 0 errors in 30 min | [D, requirement R16a] |

### Stage 6: current budget, heat and soak

Table: Stage 6, current budget and soak {#tab-s6}

| Step | Do | Expected | Source |
|---|---|---|---|
| T7.3 | Encoder busy (16 streams) and peak current on the slot 5 V (K5) | busy about 0.53 A [E]; peak at most 0.7 A and below the 0.85 A slot limit | [E, C9]; [D, design decision log, 21 Dec 2026] |
| T7.4 | Write the measured peak and busy currents into the ID record (5 V at 0x1C/0x3E; panel feed at 0x42/0x44 on the screen and combined builds, 0 on the encoder); combined build: card type 0x0006; rc.2 record fields (monitors flag, channel use, shunt values) as the rc.2 ID record draft (OPEN until approved) | measured values, not the estimates | [D, requirement R3]; [D, rc.2 change list: card type 0x0006, ID record ruling] |
| T10.1 | 24 h in the box at busy load, with the spring strip, the pad and the faster fan, power cycle every 5 min (at least 200 cycles) | every cycle: both modules up, module 2 within 4 s, no lost or short reset | [C, S1, S2] |

**Three heat runs** [D, design decision log, 24 Dec 2026], each 2 h, with cards in S3 and S4 at the same time: (1) card loose in its guide, fan at 1170 rpm; (2) spring strip and pad fitted, 1170 rpm; (3) spring strip and pad fitted, 2200 rpm, noise noted at 1 m. No thermal film and no heat sink; they are tried only if run 3 fails. Log the INA3221 module currents and the TMP112 in every run, and read the body of C114 or C115 and of C604 or C605 (fine thermocouple or infrared camera). For these runs only, the firmware current limits are off and someone watches: stop when a shield goes above 85 °C [T].

Heat run: closed box, fan on, encoder at full encode load (both modules, 16 streams), 2 h; screen build at full white with the backlight at its cap; combined build as T12.17. Read T8.1 at 60 min and at 120 min and use the higher value; read every row of @tab-s6heat at 120 min. **Ambient correction:** run at a 35 °C room if possible; otherwise add (35 °C − measured room temperature) to each reading [E: the rise above room is taken as constant over a few kelvin]. **Junction or case:** limits are junction values where the part is rated by junction; the reading is the case (thermocouple on the top) or the board next to the part, plus the offset given in the table. The 40 °C fan-off case is a check only.

Table: Stage 6, module case temperature (K6) {#tab-s6case}

| Step | Do | Expected | Source |
|---|---|---|---|
| T8.1 | Encoder at full encode load (both modules, 16 streams) in the closed box; thermocouple on each module's shield; all three heat runs; read at 60 min and at 120 min and keep the higher value; apply the ambient correction above (35 °C room, fan on) | record the value and the card current. Target: shield at most 75 °C. Predicted at about 0.53 A per card: run 1 about 81 °C, run 2 about 77 °C, run 3 about 74 °C. The current at which each run would reach 75 °C sets the firmware limit for release | [C, box heat calculation of 24 Dec 2026], a few K uncertain; [D, design decision log, 24 Dec 2026] |

Table: Stage 6, temperature limits (K6) {#tab-s6heat}

| Part | Limit | Expected | Source |
|---|---|---|---|
| P4-Core module shield (T8.1) | at most 75 °C, our target | at usual load (heavy load, 0.70 A): loose card about 81 °C (93 °C); with the strip about 77 °C (87 °C) | [C, box heat calculation of 24 Dec 2026]. The chip maker gives −40 to 85 °C for the air next to the chip [D, ESP32-P4 datasheet v0.7] and no junction limit; Waveshare states no rating for the module |
| TPS3839 U112, U142 (ambient-rated) | case or board next to it at most 75 °C; dissipation in µW, so junction = case | loose card: board 75–76 °C, heavy 85–86 °C; air beside it 64 °C, heavy 71 °C | [C, box heat calculation of 24 Dec 2026]; against the air limit it passes |
| TPS62825 U111, U141 | junction at most 115 °C; junction = board next to the part + about 5 K | junction about 80 °C, loose card, usual load [E, board as at C114] | [C, C11: 125 °C minus 10 K]; [E, part notes: about 0.09 W, junction about board + 5 K] |
| TLV75733P U602 (panel 3.3 V, 100 mA) | junction at most 115 °C; junction = board at its GND pin + about 12 K (ψJB 63.8 °C/W × 0.195 W) | junction about 85–87 °C, loose card, usual load (board as at C604, about 73–75 °C) [E] | [C, C6: 125 °C minus 10 K] |
| TLV75733P U403 (hub 3.3 V, about 25 mA) | junction at most 115 °C; junction = board at its GND pin + about 3 K (63.8 °C/W × 0.05 W) | junction about 75 °C, loose card, usual load (board as at U402, about 72 °C) [E] | [C, C6] |
| TPS259470A U601 at 0.8 A | junction limit OPEN (rating not in the rc.2 design files); dissipation about 0.02 W | board next to the part: record | [C: 0.8 A² × 28.3 mΩ typical]; [D, rc.2 change list E: RON 28.3 mΩ typical] |
| TPS2553 U606 (aux 5 V) at 0.3 A | junction at most 95 °C; junction = board next to the part + about 1 K (0.009 W × 72 °C/W) | about the board temperature | [C, C11 as for the v1.0.0-rc.1 TPS2553: 105 °C rating minus 10 K]; [D, rc.2 aux proposal: 100 mΩ] |
| INA3221 U504, TMP112 U505 | board next to the part at most 75 °C [T, as the other ambient-rated parts] | about 72–76 °C, loose card, usual load [E, from the parts beside them] | TMP112 reading recorded against a thermocouple (T12.17) |
| CH334F U402, crystal Y401 (ambient-rated) | air next to the part at most 75 °C | loose card: board 72 °C, heavy 81 °C (the hub 2–3 K more); air 64 °C, heavy 71 °C | [C, box heat calculation of 24 Dec 2026] |
| ID memory U501 (85 °C is a case limit) | case at most 75 °C | loose card: 72 °C, heavy 80 °C, which is 5 K over our target and 5 K below the rating | [C, box heat calculation of 24 Dec 2026]; [D, AT24CS02 datasheet DS20006330, table 4-1] |
| X5R capacitors, 85 °C types: C114 or C115 (3.4 V output of U111), C604 or C605 (panel supply) | body at most 75 °C at usual load; at most 82 °C in heavy use | C114, C115: loose card about 75 °C, heavy about 85 °C, the rating itself; with the strip about 71 °C, heavy about 80 °C. C604, C605 not calculated for these states | [C, box heat calculation of 24 Dec 2026]; heavy limit: 85 °C minus 3 K [T] |
| Panel (not the card), panel 5 V capped at 0.7 A | at most 50 °C | 50.3–50.8 °C at full backlight without the cap | [E, thermal model] |
| PANEL_5V and P7_IN vias, the panel current's layer changes (infrared camera; screen build, full white, backlight at the cap, then 100 % briefly) | at most 10 K above the board next to them, at the cap; uncapped logged only | two 0.30/0.60 mm vias at (31.15, 80.80) and (31.75, 80.80) [C, copper export] | [E: about 1.3 A at +10 K for one 0.30/0.60 mm via, as v1.0.0-rc.1] |

### Stage 7: screen build (U201 only, P7 lead, panel and infrared)

After stage 3, on a card of the screen build (and on the combined build). T0.5 comes first, unpowered, and before the first connection of the panel power lead, check + and − at the panel plug with a meter against the panel's own marking (J602 pin 1 +5 V, pin 2 ground; @sec-tp-safety). Panel power and the panel come only after T4.2–T4.5 have passed with a load. Name the Motherboard version in the log of every step in the Hub. With Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 the P7 port also feeds the HALL Board and the front board (normal about 1.24 A in total [E]): there a short or overload on J602 is made only as T4.12, with nothing connected to the HALL relay contacts. Stage 7 also runs T12.12–T12.15 of @tab-rc2 (extra display on J605).

Table: Stage 7 {#tab-s7}

| Step | Do | Expected | Source |
|---|---|---|---|
| T0.5 | Unpowered (K8, EN-03): meter J603 pins 1, 2, 3 and 22 through each real 22-pin cable to the panel's pins. J603 has contacts on both sides; the panel end sets the cable face | pin 1 to panel pin 1, pin 22 to panel pin 22, no pin to a wrong pin. If one cable type gives pin 1 to pin 22, use the other type | [D, independent review (AI-assisted) EN-03; panel pinout] |
| T4.1 | PANEL_5V at 0.4 A, 0.8 A and 1.25 A load, P7 at 5.0 V; measure at the panel end of the lead; repeat in the Hub (nothing connected to the HALL relay contacts). The 1.25 A load is a short bench reading above the normal 0.8 A limit; in the Hub on Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 about 0.44 A for the HALL Board and the front board comes on top [C from E] | at least 4.75 V; the backlight cap stays at 0.4 A until this passes in the Hub | [D, requirement R14a]; [C/E, rc.2 change list E: P7 chain about 430–480 mΩ]; the card's own copper takes about 22 mV at 1.5 A [C, second check of the order files of 24 Dec 2026]; the whole drop from P7 to the panel is OPEN: this measurement |
| T4.2 | Ramp the load on J602 until the eFuse limits (as T12.5, now with module 1 driving PNL_EN). On the bench (P7 from the bench supply) or in a Hub with Motherboard v1.0.0-rc.1; with Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 only as T4.12, nothing connected to the HALL relay contacts | 1.31–1.69 A | [C, rc.2 change list E: RILM 2.2 kΩ, ILIM = 3334 / RILM, tolerance from the ILIM table] |
| T4.3 | Hard short at J602 and at the panel end, 5 times each; current probe on the P7 lead; read FLT7; log the Motherboard version. Motherboard v1.0.0-rc.1: as written. Motherboard v1.0.0-rc.2 or v1.0.0-rc.3: the shorts are made only under the conditions of T4.12, with nothing connected to the HALL relay contacts | P7 peak below 5.73 A, or above it for less than 500 ns; on Motherboard v1.0.0-rc.1 no P7 trip (FLT7 stays clear); on v1.0.0-rc.2 or v1.0.0-rc.3 the P7 port may switch off first (up to about 2.09 A against its 1.91 A minimum [C from E]): record FLT7 and the HALL Board 5 V, judged as T4.12; P7_IN at most 6.0 V; PANEL_5V at or below 6.0 V, measured at C604; a short P7_IN peak between 6.0 and 6.5 V while U601 is off: write it down and ask, do not call it a pass; record the eFuse peak. Prediction OPEN: S4 was for the rc.1 TPS2553 and is not re-run yet for the TPS259470A | [D, Power Board: P7 trips at 3 × 1.91 A within 500 ns]; [D, rc.2 change list E: OPEN, the P7 port's fast trip against the eFuse peak]; [D, the panel LDO U602 behind the eFuse is rated 6.0 V] |
| T4.4 | Motherboard v1.0.0-rc.1 (its P7 port feeds only the screen lead): hold a short on J602 for 1 s | P7 does not time out (the eFuse folds back and limits first); record the P7 current (clamp or series meter on the P7 lead). An overload at the eFuse's maximum limit, 1.692 A, stays 0.22 A under the 1.91 A P7 minimum (calculated). Motherboard v1.0.0-rc.2 or v1.0.0-rc.3: no 1 s short here; use T4.12, with nothing connected to the HALL relay contacts | [C, ILIM 1.317–1.692 A]; [D, Power Board: 1.91 A]; [D, design decision log, 24 Dec 2026] |
| T4.5 | Bench step only, never in the Hub: P7 from the bench supply at 5.0 V (voltage limit 5.5 V); plug the live P7 lead into J601, 10 times; scope P7_IN | overshoot at most 7 % (at most 5.35 V); below the P7 port cut-off (5.64 V) and the eFuse backup trip (6.07 V), so the panel stays on | [C, S4, rc.1 input network]; [C, OVLO R608 47 kΩ, R609 1 kΩ + R610 10 kΩ] |
| T4.6 | P7 current (panel and panel LDO) at full white, with the backlight at the cap and at 100 % (briefly); read it on the P7 bench channel's meter, or in the Hub with a clamp or series meter on the P7 lead (nothing in the Hub reads it); record the current per backlight step for the firmware | panel 5 V at most 0.4 A while the interim cap applies (total 0.5 A or less); later at most 0.8 A in total at J601 (panel 5 V 0.7 A), extra display off; with the extra display on: panel 5 V at most 0.4 A, extra display at most 0.23 A, total at most 0.8 A; at most 1.25 A uncapped and extra display off (a short reading above the normal limit), below the eFuse minimum 1.31 A | [D, design decision log, 24 Dec 2026]; [E, C9: 1.15 A uncapped, plus at most 0.1 A for the LDO]; [C, rc.2 change list E] |
| T4.7 | Panel 3.3 V current at FFC pin 1, touch active | at most 100 mA (design load); record the value | [E, 0.03/0.05/0.08 A estimate]; [C, C6] |
| T4.8 | PNL_FLT_N during a short; PNL_EN from power-up until the go | PNL_FLT_N low while the eFuse limits; panel off from power-up until the go | [D, firmware rule H1, requirement R4]; [D, rc.2 change list E: FLT → PNL_FLT_N, R603 10 kΩ] |
| T4.9 | Infrared receiver: decode a remote on module 1; then short the infrared lead supply for at most 1 s (R607 is a 1206 part in rc.2 and takes about 0.12 W in a short) | decode correct; short current at most 36 mA; module 1 keeps running | [C: 3.489 V / 99 Ω (R607 100 Ω, 1 %; VMOD in power-save mode)] |
| T4.10 | Panel picture on DSI, touch at 0x14 or 0x5D, backlight at 0x45 (register 0x86) | stable test picture; touch follows a finger to all four corners; backlight steps on command | [D, requirements R12, R13a] |
| T4.11 | Touch I²C firmware rule: with PNL_EN low and module 1 running, meter PANEL_3V3 (at C605), PANEL_SDA and PANEL_SCL (at R604 and R605); then switch the panel on and start the touch driver | panel off: PANEL_3V3, SDA and SCL below 0.3 V (no back-feed from the module's I²C pins); the driver starts only after PNL_EN is high; SDA and SCL open-drain with no internal pull-ups (the card's 2.2 kΩ pull-ups go to the panel 3.3 V) | [D, technical lead decision: touch I²C open-drain, no internal pull-ups, init after PNL_EN]; [D, netlist: SDA/SCL from U201 pads 18/19 to J603 with R604/R605]; 0.3 V [T] |
| T4.12 | Screen overload with the HALL Board and the front board connected; Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 (same P7 circuit), in the Hub, nothing connected to the HALL relay contacts. First normal use for 10 min: screen on, total at J601 at most 0.8 A. Then an electronic load on J602 instead of the panel: ramp until U601 limits, hold 1 s, take the load off; 5 times. Log the card's P7 current (clamp or series meter on the P7 lead; nothing in the Hub reads it), FLT7, the HALL Board 5 V, the front 5 V and the hub processor | normal use: no P7 trip, predicted port current about 1.24 A [E]. Overload: the hub processor keeps running without a reset; the HALL Board 5 V and the front 5 V may drop (relays release): record how far and for how long; both come back after the overload, by themselves or on the Hub's command: record which. Predicted overload up to about 2.09 A (1.69 A + about 0.40 A) against the 1.91 A P7 minimum [C from E] | [E] for Motherboard v1.0.0-rc.2 and v1.0.0-rc.3, [D, Motherboard net list: the P7 port also feeds the HALL Board and the front board]; [D, design decision log, 24 Dec 2026]; [D, Power Board: 1.91 A]; [C, ILIM 1.317–1.692 A] |
| T11.2 | Panel on through the go; backlight steps; KILL7 | no P7 trip; KILL7 cuts P7 | [D, Power Board] |

### Stage 8: EMC and ESD pre-scan

Table: Stage 8 {#tab-s8}

| Step | Do | Expected | Source |
|---|---|---|---|
| T9.1 | Near-field scan over U111/U141 (2.2 MHz switching), along the display cable and the J605 lead | record; rc.2 adds no EMI parts (item 12 waits for the rc.1 bench) | [D, next-revision list item 12; rc.2 change list §4] |
| T9.2 | ESD ±4 kV contact and ±8 kV air on the display cable, the infrared lead, the J605 lead and the USB-C shell | no damage; recovers without a power cycle (a reset is allowed) | [T, requirement R12: ESD return to the card ground] |

> [!WARNING] **EMC and safety conformity are OPEN.** Stage 8 is a pre-scan, not a conformity test. The card has no radio of its own; EMC and electrical safety are checked on the complete Hub by a test lab.

### Stage 9: rc.2 additions {#sec-tp-rc2}

These steps cover the hardware that is new in v1.0.0-rc.2. Each step runs in the stage given in its second column, so the order of @tab-stagemap still holds. Steps marked “no module” run with the modules not fitted and drive the enable lines from the bench: PNL_EN at R602 pin 1 and AUX_PWR_EN at R622 pin 1, each from 3.3 V through 1 kΩ (the 100 kΩ pull-downs stay in place). P7 on J601 comes from the bench supply at 5.0 V, with its voltage limit at 5.5 V at most (@sec-tp-safety). Limits come from the rc.2 change list and the aux display proposal; the [C] values there are worst-case with 1 % resistors.

Table: Stage 9, rc.2 additions {#tab-rc2}

| Step | Stage | Do | Expected | Source |
|---|---|---|---|---|
| T12.1 | 0 | Look at the new parts: pin 1 of U101 (SOT-583), U601 (VQFN-10), U504 (QFN-16), U505 (SOT-563), U507 (TSSOP-20), U508 (SOT-23-5), U604, U605, U606 (WSON-6), Q502, Q503; J605 flat on the board with both mounting tabs soldered; R561 and R562 (50 mΩ) in place | pin 1 as the polarity annex of INC-P4-BG; no bridges | [C, placed model of 22 Dec 2026]; [D, rc.2 BOM] |
| T12.2 | 1 | Slot-priority mux, no module: slot 5 V at 5.00 V and bench USB-C at 5.0 V both on; read the USB current, then remove and restore the slot 5 V; scope SLOT5V, VBUS_F, 5V_OR, BO1_OUT and BO2_OUT | slot present: the card runs from the slot (USB current about 0, record); slot removed: 5V_OR follows VBUS_F; slot restored: 5V_OR follows the slot; SLOT5V never driven from the USB side (as T1.4); record any dip of 5V_OR at each change | [D, next-revision item 26: TPS2116 slot priority]; [D, requirement R6] |
| T12.3 | 1 | Slot-priority switch-over point: bench USB-C at 5.0 V; ramp the slot 5 V slowly from 0 to 5.25 V and back; scope MUX_PR1 and 5V_OR | change-over at a slot voltage of 3.71–4.35 V, 4.03 V nominal (3.65–4.42 V with 1 % resistors: the pass limit), where MUX_PR1 = 0.248 × SLOT5V crosses the TPS2116 reference; one clean change each way, no oscillation; record the slot voltage at each change-over | [C, R106 100 kΩ / R107 33 kΩ: 0.92–1.08 V × (1 + 100k/33k)]; [D, TPS2116 datasheet SLVSFG1A §6.5: VREF 0.92 / 1.00 / 1.08 V] |
| T12.4 | 1 | Module 2 input gate, no module: card unpowered (no slot 5 V, no USB); breakout drives TDM A and B (6 lines), SCLK, MOSI and CE1 at 3.3 V; meter the module 2 side of U507/U508 at the U301 lands (pads 4 and 13, and the other gated pads) and VMOD2 (TP6) | module 2 side below 0.5 V; VMOD2 below 0.5 V (no back-feed through the gate) | [D, rc.2 change list item 30: SN74LVC244A and SN74LVC1G125 on VMOD2, Ioff]; 0.5 V [T, as T11.3] |
| T12.5 | 2 | Panel eFuse limit, no module: P7 at 5.0 V on J601, PNL_EN high from the bench; ramp the load on J602 until U601 limits; scope PNL_FLT_N (R603 pulls it to VMOD1) | limit 1.31–1.69 A; PNL_FLT_N low while it limits, high again after the load is reduced; record both | [C, rc.2 change list E: RILM R601 2.2 kΩ, ILIM = 3334 / RILM = 1.52 A nominal, tolerance 1.31–1.69 A] |
| T12.6 | 2 | Panel soft start, no module: 470 µF on J602, no other load; P7 at 5.0 V; switch PNL_EN low to high; scope PANEL_5V and the P7 current | PANEL_5V rises in about 18–83 ms; inrush at most 0.13 A; record the slew rate (predicted 0.06–0.28 V/ms) | [C, rc.2 change list E: CdVdt C608 10 nF, IdVdt 0.81–3.82 µA] |
| T12.7a | 2 | Backup over-voltage divider, no module: PNL_EN high, 0.1 A load on J602; bench supply on J601 with its voltage limit at 5.5 V; ramp P7 slowly from 5.0 V to 5.5 V and back to 5.0 V; meter PNL_OVLO (R608 pin 1 or TP16) at 5.0 V and at 5.5 V; scope P7_IN and PANEL_5V. **Never raise P7 above 5.5 V**: the panel LDO U602 is rated 6.0 V absolute maximum, and 5.5 V leaves room for meter and supply error. This step does not trip the cut-off; the cut-off itself is checked only by T12.7b, with P7 at 5.0 V. No card is used as a sacrifice | PANEL_5V stays on from 5.0 V to 5.5 V; PNL_OVLO 0.923–0.974 V at 5.0 V and 1.015–1.071 V at 5.5 V (0.948 V and 1.043 V nominal) [C], below VOV(R) minimum 1.183 V. Over-voltage protection is the Hub's P7 port cut-off (5.64–5.86 V, checked on the Power Board); the card's cut-off (off at 6.07–6.63 V) lies above the 6.0 V rating of U602, so it cannot protect U602: it is a backup only | [C, R608 47 kΩ, R609 1 kΩ + R610 10 kΩ, 1 % with temperature: divider ratio 0.1846–0.1948 (11/58 = 0.1897 nominal), trip 6.069–6.629 V, release 5.519–6.049 V; PNL_OVLO = P7 × ratio]; [D, TLV757P datasheet §5.1: VIN absolute maximum 6.0 V]; [D, schematic sheet 06_SCREEN: bench supply on J601 at 5.0 V, voltage limit 5.5 V]; [D, TPS25947 datasheet SLVSFC9C §6.5, OVLO rows: VOV(R) 1.183 / 1.20 / 1.223 V, VOV(F) 1.076 / 1.09 / 1.116 V min / typ / max]; [D, design decision log, 22 Dec 2026] |
| T12.7b | 2 | Functional trip with P7 at a normal 5.0 V, no module: PNL_EN high, 0.1 A load on J602. Drive the PNL_OVLO net from a lab supply (current limit 1 mA) through a 10 kΩ series resistor, at the PNL_OVLO test point TP16 (28.7, 74.3) or at R608 pin 1 (U601 pin 2 net; the R609 pads are on GND and PNL_OVLO_B, not on PNL_OVLO). Meter the pin voltage at U601 pin 2 or R608 pin 1. (1) Ramp the supply up from 0.9 V in steps of 10 mV or less until PANEL_5V turns off: the pin voltage is the rising threshold. (2) Ramp down until PANEL_5V turns on again: the falling threshold; the difference is the hysteresis. (3) Remove the source: PANEL_5V must come back by itself, with no P7 or slot power cycle. The supply reaches about 1.45–1.53 V at the trip [C]. **Never take the pin above 1.5 V** (recommended maximum) and never exceed its absolute maximum of 6.5 V; keep the supply at 2.0 V or less | Rising threshold 1.183–1.223 V; falling threshold 1.076–1.116 V; hysteresis 0.067–0.147 V (typical 0.11 V); after the source is removed the pin returns to 0.92–0.97 V and PANEL_5V comes back without a power cycle, so the F1 fault (panel stays off after a cut-off) is gone | [D, TPS25947 datasheet SLVSFC9C §6.5, OVLO rows: VOV(R) 1.183 / 1.20 / 1.223 V, VOV(F) 1.076 / 1.09 / 1.116 V min / typ / max]; [D, SLVSFC9C §6.1 absolute maximum VOVLO 6.5 V; §6.3 recommended VOVLO at most 1.5 V]; [C, pin at P7 5.0 V: 5.0 V × 0.1846–0.1948; supply = (pin − 0.501 V) / 0.471 with the 10 kΩ source against the divider's 8.9 kΩ]; [D, design decision log, 22 Dec 2026] |
| T12.8 | 2 | Aux 5 V limit, no module: P7 at 5.0 V, PNL_EN high. First AUX_PWR_EN low: meter AUX_5V. Then AUX_PWR_EN high: ramp a load on J605 pin 1 (pin 2 GND) until U606 limits; then a hard short on J605 pin 1 for at most 1 s; scope AUX_FLT_N (R623 to VMOD1) and PANEL_5V | AUX_PWR_EN low: AUX_5V at most 0.1 V. Limit 234–303 mA (nominal 266 mA); AUX_FLT_N low while it limits, high again after; U601 does not limit (PNL_FLT_N stays high); PANEL_5V stays up | [C, rc.2 aux proposal §0: R621 100 kΩ, TI SLVS841G eq. 1–3]; [C, aux budget: panel 5 V 0.4 A + panel 3.3 V 0.1 A + 0.303 A = 0.803 A, 61 % of the 1.317 A eFuse minimum]; the 0.8 A total is a firmware rule [D, design decision log, 24 Dec 2026] |
| T12.9 | 3 | Monitors against the bench, modules running: read INA3221 (0x43) channel 1 and 2 shunt and bus voltages, channel 3 bus voltage, and TMP112 (0x4B); compare with the slot 5 V supply current, the P7 voltage on a meter, and a thermocouple between the modules | channel 1 + channel 2 + the card logic (about 0.03 A) agree with the supply current (agreement limit OPEN: set from the first card); shunt drop about 25 mV at 0.5 A; channel 3 reads P7; channel 3 shunt reads about 0 (no shunt); TMP112 agrees with the thermocouple (record) | [C, rc.2 change list C: 50 mΩ, 0.8 mA steps, 25 mV at 0.5 A]; [D, R563 removed: channel 3 is P7 voltage only; the P7 current is not measured, on the card or on the Motherboard]; [E, C9: logic 0.03 A] |
| T12.10 | 4 | ID bus: 3V3_SLOT at 3.3 V with a µA meter in series; scan the bus; read the ID EEPROM, then write it with JP501 shorted (as T6.1). Then 3V3_SLOT off with the card on the bench USB-C: check that SDA and SCL still reach the pull-up level | answers at 0x43, 0x4B, 0x50 and 0x58 only; 3V3_SLOT current at most 0.50 mA idle (0.37 mA typical), at most 1.49 mA during an ID read; during the write with JP501 bridged about 3.8 mA (3.49 mA + 0.33 mA through R512), pass at most 3.9 mA; always at most 5 mA; with 3V3_SLOT off the bus is not held low | [D, schematic sheet 05_SLOT_ID: addresses 0x43 and 0x4B]; [C, 3V3_SLOT budget with one TMP112 (U506 removed): INA3221 0.45 mA + TMP112 0.04 mA maximum, EEPROM read 1.0 mA, write 3.0 mA; JP501 bridged: 3.3 V / R512 10 kΩ = 0.33 mA, so 3.82 mA during the write]; [D, INA3221 inputs allowed with VS = 0; INA3221 and TMP112 do not load an unpowered bus] |
| T12.11 | 4 | INT_N from both modules: 10 kΩ pull-up to 3.3 V on pin 16; test firmware drives INT_DRV (module 1) high, then low; then M2_INT_DRV (module 2 GPIO33) high, then low. Then both modules unpowered (slot 5 V off), pull-up still on | each module alone pulls pin 16 low: at most 0.3 V; released: at least 0.9 × the pull-up rail; card unpowered: INT_N at least 0.9 × the pull-up rail (2.97 V with 3.3 V; predicted about 3.298 V), above the 2.31 V input-high level | [D, rc.2 change list B: Q503 2N7002, R519 100 kΩ, M2_INT_DRV = U301 pad 45]; [C, rc.2 change list B: 3.3 V − 2 × 80 nA × 10 kΩ]; 0.3 V [T, as T5.5] |
| T12.12 | 7 | Extra display: a small display with a 5 V supply and 3.3 V signals, at most 0.23 A, on J605 (pin 1 is 5 V; serial on pins 1–4, or SPI on pins 1, 2 and 5–10); firmware turns AUX_PWR_EN on after the go and drives the display | display works; AUX_FLT_N stays high; AUX_5V present only after AUX_PWR_EN | [D, rc.2 aux proposal: pinout of section 0; use of pins 1–10] |
| T12.13 | 7 | Aux fault handling in firmware: short J605 pin 1 for at most 1 s with the firmware running | AUX_FLT_N low; the firmware switches AUX_PWR_EN off and reports it; module 1 and the main panel keep running; no P7 trip (FLT7 clear) | [C, aux budget as T12.8]; [D, rc.2 aux proposal: FAULT = AUX_FLT_N (module 1 GPIO13)] |
| T12.14 | 7 | Main panel voltage with the aux load: main panel at its backlight cap and 0.23 A on J605 (or the real aux display at its peak, at most 0.23 A); measure at the panel end of the J602 lead, in the Hub | at least 4.75 V; predicted drop about 70 mV more than without the aux load (0.23 A × about 0.3 Ω) [C from E]. 0.30 A is the upper end of the U606 limiter, not a usable load. Firmware switches the aux display on only after this step has passed | [D, rc.2 aux proposal §0: firmware rule]; [E, about 0.3 Ω shared P7 chain] |
| T12.15 | 7 | Back-feed from J605 into an unpowered module 1: a self-powered display (or 3.3 V through the lead) holds AUX_RX and AUX_IO high while the card is off; measure the current in each line | at most 2.7 mA per line | [C, rc.2 aux proposal: R617/R618 1 kΩ] |
| T12.16 | 6 | Combined build current: card in S4 with module 1 driving the screen and module 2 encoding 16 streams, 30 min, screen on; read the slot 5 V current per module (INA3221 channels 1 and 2) and the P7 current with a clamp or series meter on the P7 lead (nothing in the Hub reads it); record busy and peak | record; predicted slot 5 V peak about 0.7–0.75 A or more (estimated; the sum of the estimates is 0.63–0.73 A) against the 0.85 A limit of S4 [D, design decision log, 21 Dec 2026]; whether the screen and 16 streams on one card fit the lasting current limit is OPEN until this step [D, design decision log, 24 Dec 2026]; the pass limit is set by the design team after it; the measured values go into the ID record (T7.4) | [E, rc.2 change list §1.1]; [D, rc.2 change list §5: combined-build bench] |
| T12.17 | 6 | Combined build heat: heat run as @tab-s6case with the T12.16 load, 2 h, with the spring strip and pad fitted; module cases, U111/U141, U601, U606; TMP112 reading logged against a thermocouple | card heat about 3.5–3.8 W; every part inside its row of @tab-s6heat | [E, rc.2 change list §1.1] |

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not (INC-P4-AR, “Open items and bench gates”). Each has a fallback. The rc.2 gates are at the end of the table.

Table: Bench gates {#tab-gates}

| Gate | Steps | Pass | Fallback |
|---|---|---|---|
| G-RAIL | T1.2, T1.3, T2.2 | VMOD 3.334–3.489 V; HUB_3V3 3.267–3.333 V | design team decision; the VMOD floor margin is 4 mV (C1); the top, up to 3.489 V in power-save mode (the normal mode of these modules), is accepted (P2) |
| G-STEP | T2.3, T2.4 | VMOD above 3.141 V in the step; no CHIP_PU change; ripple at most 30 mV | Next board version: setpoint or output capacitance (next-revision list item 9) |
| G-SHORT | T2.5 | inductor peak at most 4.95 A, hiccup, recovery | TDK TFM252012ALMA-R47MTAA (saturation 5.8 A) [D, C3] |
| G-EN | T2.6, T5.6a, T5.6, T5.7 | one clean EN rise; CHIP_PU2 0.70–3.71 s; stagger at least 0.34 s | firmware waits at least 4 s, then polls (EN-02); otherwise design team decision |
| G-BROWNOUT | T2.1, T3.2, T3.6 | trips 3.936–4.242 V rising, 3.847–4.200 V falling; at least 4.42 V on a 4.75 V port; full reset on a brown-out | design team decision |
| G-DIP | T3.4, T3.5, T3.7 | no CHIP_PU low shorter than 1 ms; reset before VMOD falls below 3.0 V | design team decision (none defined yet) |
| G-HOTPLUG | T3.1, T2.7 | VBUS_F at most 5.69 V; 5V_OR at most 5.54 V; C96123 at least 15 µF at 5 V | rc.2: fit a second 47 µF (C96123) on the not-fitted 1206 pad C106 on VBUS_F (next-revision list item 6) |
| G-OV | T3.3 | 6 V parts survive the 5.96 V / 5.70 V fault | design team decision (waiver review) |
| G-FIT | T0.6, H.1–H.6, T5.8, T5.1 | lands bare gold (no solder on them); module flat, soldered once, no solder or flux residue under it; chip v3.1 or later; no short; boot log, ROM loader and USB on each module | rework the joints with an iron; removing a module with hot air is a repair that risks the module and its neighbours |
| G-SUP (N4) | T0.7, T5.4, T5.2, T5.6a | 47 kΩ fitted in rc.2: CHIP_PU at least 3.0 V warm; no repeated reset at power-up or after a held reset; SUP_VDD at least 3.25 V while a reset is held | design team decision |
| G-MUX | T5.2–T5.5, T5.9, T5.4 | each module flashes from the slot while the other runs; CHIP_PU at most 0.14 V; NSEL1 at most 0.3 V | design team decision; AUX1 series resistor in the next board version only if needed (item 21) |
| G-ID | T6.1, T6.1a, T6.6, T12.11 | ID written and protected; INT_N high unless a module drives it; each module can pull it low | firmware polls the SPI status instead of using INT_N |
| G-SPI (K3) | T6.2, T6.2b | 0 CRC errors at 10 and 16 MHz | stay at 10 MHz; K3 fallback: a UART link with Opus at 96k [D, risk K3] |
| G-TDM (K2) | T6.3, T6.3b | 8 × 16 at 6.144 MHz bit-exact; higher formats only if bit-exact | do not offer the higher formats |
| G-USB | T5.1, T6.4 | hub and devices enumerate; clock within ±500 ppm, measured at the crystal | design team decision |
| G-M2IN (N5) | T11.3, T12.4 | no Hub drive into module 2 before it is powered | the Hub's 4 s rule (CARD_DIS_S4 held high at least 4 s) stays for every card, because the Hub also meets rc.1 cards, which need it |
| G-POWER (K4, K5) | T7.1–T7.4 | pre-go at most 0.35 A; peak at most 0.7 A; measured values in the ID record | design team decision; the ID record takes the measured values |
| G-HEAT (K6) | T8.1, @tab-s6heat | module shield at most 75 °C in run 3; every row inside its limit; lasting current limits set from the three runs | First: thermal film or heat sink (the reserve), then lower current limits. Next board version: 1 oz inner copper, or copper and thermal vias under the module land (item 22), only if the case comes within 10 K of the rating |
| G-FFC (K8) | T0.5 | pin 1 to pin 1 through the cable | the other cable type; next board version: mirror J603 (item 19) |
| G-PANEL | T4.1–T4.9, T4.12 | eFuse limit 1.31–1.69 A; total at J601 at most 0.8 A in normal use; no P7 trip in normal use; T4.12: the hub processor stays on in a screen overload | backlight cap; T4.12: a drop of the HALL Board 5 V and the front 5 V in a screen overload is accepted [D, design decision log, 24 Dec 2026] |
| G-DSI (K9) | T4.10 | stable picture and touch | design team decision |
| G-VIA | via row of @tab-s6heat | PANEL_5V and P7_IN vias at most +10 K at the backlight cap | keep the cap |
| G-SOAK | T10.1 | 200 clean cycles | design team decision |
| G-MUX5V | T1.4, T12.2, T12.3 | slot first; clean change-over; no back-feed to the slot | keep the J401 rule (no PC on J401 in a powered Hub) |
| G-EFUSE | T12.5–T12.7, T4.2, T4.3, T4.8 | limit 1.31–1.69 A; rise 18–83 ms; PNL_OVLO at P7 5.0 V and 5.5 V inside its window, no cut-off up to 5.5 V (P7 never above 5.5 V); OVLO pin thresholds 1.183–1.223 V rising, 1.076–1.116 V falling; panel back without a power cycle | design team decision; resistor change of R601, C608 or R608–R610 |
| G-AUX | T12.8, T12.12–T12.15 | aux limit 234–303 mA; fault flag; panel end at least 4.75 V with the aux load; back-feed at most 2.7 mA | keep AUX_PWR_EN off in firmware; leave J605 unused |
| G-MON | T12.9, T12.10 | 0x43 and 0x4B answer; 3V3_SLOT within budget; readings agree with the bench | firmware ignores the monitors (record flag); design team decision |
| G-COMBINED | T12.16, T12.17 | slot 5 V peak and heat inside the limits the design team sets after the bench | the combined build is not offered; encoder and screen builds only |

## Coverage {#sec-tp-coverage}

Table: What each requirement or risk is checked by {#tab-coverage}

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
| Panel power, panel off until go, P7 not tripped in normal use (R14a, K8) | T1.5, T4.1–T4.8, T4.12, T11.2 |
| Heat at the design ambient (R18, K6) | T8.1, @tab-s6heat |
| Simulations S1–S4 on hardware | S1: T5.6, T5.7, T7.2; S2: T3.4, T3.5; S3: T3.1; S4: T4.3, T4.4 (S2 and S4 re-run for rc.2: OPEN) |
| Slot 5 V priority over the bench USB-C (item 26) | T1.4, T12.2, T12.3 |
| Panel eFuse: limit, soft start, over-voltage cut-off (item E) | T12.5–T12.7, T4.2, T4.3, T4.8 |
| Extra display connector J605 and its 5 V limit | T12.8, T12.12–T12.15 |
| Card monitors and the 3V3_SLOT budget (item C) | T12.9, T12.10 |
| INT_N from both modules (items B, 20) | T6.6, T12.11 |
| Module 2 input gate (item 30) | T11.3, T12.4 |
| Combined build (item A) | T12.16, T12.17, T7.4 |

## Record, data and pass decision {#sec-tp-record}

- **Entry.** A card enters stage 1 only after stage 0 passed, stage H only after stage 1 (with T12.2–T12.4) passed, and stage 7 only after T0.5 passed.
- **Pass per card.** Every row of the per-card production test below inside its limit; rows marked “record” are kept for the test report and do not decide a pass.
- **Gates** are run per design on at least one card per build (@tab-items). A failed gate stops further cards of this revision until the design team decides the fallback.
- **Exit.** The design can be called released when stages 0 to 9 pass on at least 2 cards per build offered, every simulation S1–S4 has a matching bench result, and the test report is approved. The number of rc.2 cards and modules is OPEN.
- **File names.** Keep scope captures and logs as `<step>-<yyyymmdd>-<hhmm>-<serial>`, for example `T12.7-20270110-1430-<serial>`, with the test report.

Table: Per-card production test after the first article (5–10 minutes per card) {#tab-prod}

| Step | Check | Pass | Source |
|---|---|---|---|
| P1 | Rail resistances as T0.2 | as T0.2 | [E] |
| P1a | New parts look and the not-fitted list as T12.1 and T0.6 | as drawn | [C, placed model] |
| P2 | Chip marking | revision v3.1 or later | [D, R1] |
| P3 | Slot 5 V current, modules fitted, before go | at most 0.35 A | [T, R4]; [C, S1] |
| P4 | VMOD1, VMOD2; HUB_3V3 | 3.334–3.489 V; 3.267–3.333 V | [C, C1]; [D, P2]; [D] |
| P5 | Module 2 start time (encoder) | at most 4 s | [C, S1] |
| P6 | Flash both modules over USB-C; AUX1 select test on the breakout | correct | T5.1–T5.3 |
| P7 | ID record with the build field written (JP501 shorted by tweezers), read back, released | CRC correct; write refused afterwards | [D, R3] |
| P8 | Screen and combined builds, on the bench with P7 from the bench supply (5.0 V, voltage limit 5.5 V), or in a Hub with Motherboard v1.0.0-rc.1; never in a Hub with Motherboard v1.0.0-rc.2 or v1.0.0-rc.3: PANEL_5V with a 1 A load (a short bench reading above the 0.8 A normal limit); one hard short at J602; J605 short (if J605 is used) | 4.75–5.30 V; eFuse limit 1.31–1.69 A; aux limit 234–303 mA; no P7 trip (Motherboard v1.0.0-rc.1 only) | [D, R14a]; [C, rc.2 change list E; rc.2 aux proposal] |
| P9 | Screen and combined builds: picture, touch and infrared | correct | [D, R12–R15a] |
| P9a | ID bus scan: 0x43, 0x4B, 0x50, 0x58; INA3221 and TMP112 readings plausible | as T12.10 | [D, rc.2 change list C] |
| P10 | Store the results with the serial number | – | – |

## Differences from the card test plan and the bench guide {#sec-tp-diffs}

Table: Changes against revision 1.7 of this plan (v1.0.0-rc.1) {#tab-diffs-rc2}

| Item in revision 1.7 | Value used here (rc.2) | Why |
|---|---|---|
| U101/U102 LM66100 ideal-diode OR; T1.4 leakage at most 2.7 µA | U101 TPS2116 slot-priority mux; T1.4 current recorded, almost nothing expected (leakage 0.001 µA typical at 25 °C; the datasheet gives no maximum); new T12.2, T12.3 with the switch-over at about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C] | Next-revision item 26; [D, TPS2116 §6.5, §7.3.4] |
| U601 TPS2553, limit 1.318–1.540 A (RILIM 18.0 kΩ) | U601 TPS259470A eFuse, limit 1.31–1.69 A (RILM 2.2 kΩ); soft start and over-voltage cut-off (T12.5–T12.7) | rc.2 change list item E |
| T4.4: 1.79 A total below the 1.91 A P7 minimum | T4.4 for Motherboard v1.0.0-rc.1: at most 1.692 A, screen lead only; T4.12 (new) for Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 with the HALL Board and the front board, nothing connected to the HALL relay contacts; T4.2, T4.3 and P8 name the Motherboard version, and “no P7 trip” is expected only on Motherboard v1.0.0-rc.1 | eFuse limit [C]; [D, design decision log, 24 Dec 2026]; [D, Motherboard net list: the P7 port also feeds the HALL Board and the front board] |
| Bench supply: two channels, 0–6 V | P7 channel at 5.0 V with its voltage limit at 5.5 V at most; T12.7a ramps P7 to 5.5 V only, the cut-off is checked by T12.7b | Panel LDO U602 rated 6.0 V absolute maximum [D, TLV757P §5.1]; [D, schematic sheet 06_SCREEN] |
| T4.5: live P7 plugging, place not named | bench step only, never in the Hub; the card is fitted or removed only with the box off and the power plug out | [D, design decision log, 19 Dec 2026] |
| Backlight cap about 0.8 A | 0.4 A until T4.1 passes in the Hub; then at most 0.8 A in total at J601, extra display included | Design decision log, 15 Dec 2026 (rc.2 change list E); [D, design decision log, 24 Dec 2026] |
| R115/R145 10 kΩ, 100 kΩ as a rework | 47 kΩ fitted; T0.7, T5.4, T5.2, T5.6a limits for 47 kΩ | Next-revision item 29 |
| Q502, R517, R206 not fitted; INT_N undriven | fitted; Q503 and R519 added; T6.6 and T12.11 | Items 20 and B |
| T11.3 relies on the motherboard rule only | gate U507/U508 on VMOD2; T12.4 added; the Hub keeps its 4 s rule for every card, because it also meets rc.1 cards | Item 30; [D, Hub firmware rule] |
| Module lands tinned from the order's paste layer | no paste on U201/U301 and JP501 in the footprints: the lands are bare gold (ENIG) and carry no solder; the modules need solder paste on every pad, soldered once, pressed flat while the solder melts (H.2, H.3) | Item 33; [D, design decision log, 27 Dec 2026] |
| PANEL_5V via at (29.44, 80.18) | two 0.30/0.60 mm vias at (31.15, 80.80) and (31.75, 80.80) [C] | Items 7/8 |
| No monitors | INA3221 0x43, TMP112 0x4B; T12.9, T12.10 | Item C; R563 removed (channel 3 reads the P7 voltage only; the P7 current is not measured) |
| No extra display | J605, U604/U605, U606; T12.8, T12.12–T12.15 | Owner decision, rc.2 aux proposal |
| Encoder and screen variants | plus the combined build (card type 0x0006); T12.16, T12.17 | Item A |
| Test pads TP1–TP15 | unchanged; TP16 (PNL_OVLO) added [C] | See the test pad note in @sec-tp-equipment |

The table below is kept from revision 1.7: it lists where the rc.1 plan differs from the earlier bench plan and the independent bench guide, and still applies to the steps carried over.

Table: Changes against the card's bench test plan (11 Dec 2026, updated 13 Dec 2026) and the independent bench bring-up guide (11 Dec 2026) {#tab-diffs}

| Item in the earlier text | Value used here | Why |
|---|---|---|
| T2.5: short VMOD with the module “removed” | before the modules are fitted (stage 2) | The modules are soldered once, with no second reflow; removing a module with hot air for the test would be a repair that risks the module and its neighbours |
| T2.3, T2.4, T3.7 with a module fitted | with an electronic load before fitting | Protects the modules in the fault tests; the load values come from C9 and S2 |
| T7.2: surges at most 0.48 A for less than 1 ms | pass at most 0.7 A peak; predicted at most 0.48 A (typical 0.18–0.27 A) | 0.48 A is the simulation's worst corner and 0.7 A the peak budget it must stay under (revision 1.0 of this plan misread the budget as a result) |
| Bench limit 0.5 A with modules | 0.6 A | Technical lead decision P6: above the 0.48 A worst surge, below the 0.85 A slot limit [D, design decision log, 21 Dec 2026] |
| T2.2: VMOD 3.334–3.449 V with modules | 3.334–3.489 V | The bucks run in power-save mode at every normal module load; technical lead decision P2 |
| Step 3: no paste on the module lands in the order files; own paste | rc.2: the same again; lands bare gold, no solder on them (T0.6); solder paste on every pad, solder once (H.2, H.3). Revision 1.7 expected tinned lands (decision P1, since replaced) | The rc.2 order files put no paste on U201, U301 and JP501 (item 33); [D, design decision log, 27 Dec 2026] |
| T4.3: P7_IN at most 6.0 V | same, and PANEL_5V at or below 6.0 V, measured at C604 | the panel LDO U602 behind the switch is rated 6.0 V; a short P7_IN peak between 6.0 and 6.5 V while U601 is off: write it down and ask, do not call it a pass |
| T4.9: short at most 34 mA | at most 36 mA | 3.489 V / 99 Ω with the resistor tolerance and the power-save rise |
| T5.9: no slot signal reaches GPIO34–38 during reset | normal boot every time | The slot UART does reach GPIO38 during reset; it is harmless because GPIO36 is pulled up on the module (D2, P5) |
| T6.4: hub clock by start-of-frame counting, in the slot | measured at the crystal, in stage 3 | Counting start-of-frame measures the host's clock, and J401 must not be used in a powered Hub (P3) |
| T5.4: CHIP_PU level only | plus SUP_VDD and no repeated reset (at least 3.25 V after a rework); new T0.7 checks R115/R145 | Finding N4 of INC-P4-AR revision 1.2: with 10 kΩ a held reset could trip the supervisor |
| T0.2: meter in both polarities, both must exceed 1 kΩ | red lead on the rail decides; the reversed reading is recorded | Diode paths make the reversed reading low on a good card |
| T2.7: no limit for C96446 | at least 3 µF at 5 V | The TPS62825 needs at least 3 µF effective at its input |
| Heat limits without junction or case | junction limits with the offset used; U403 added; U602 at 115 °C junction | C6 and C11 give junction values |
| No check of the Hub lines before module 2 is powered | T11.3 | Finding N5 of INC-P4-AR revision 1.2 |
| No firmware check of the touch I²C | T4.11 | Technical lead decision |
| Panel 5 V via at (34.05, 78.4) | via at (29.44, 80.18) | The copper export shows the panel current changes layer through the 0.30/0.60 mm via; the 0.20 mm vias at U602 carry only the panel LDO current (P4) |
| T2.6: EN crossing 0.6–3.4 s; T5.6: release 0.70–3.71 s | both kept, in stage 1 (T2.6, T5.6a) and stage 3 (T5.6) | C4 gives the enable delay; S1 adds the supervisor delay to the release |
| T5.2/T5.3: no reset level | CHIP_PU at most 0.14 V while RESET_N is low | The calculated level of the mux reset path (C7) is now checked |
| T2.7: “a second C96123 needs NEXT_REV item 5” | the next-revision list item 6 | The list was renumbered |
| No edge check on SPI and TDM | T6.2b and the scope rows of T6.3 | While writing INC-P4-AR the routed lengths were found above the 60 mm card rule (65–250 mm; CE0 about 36–42 pF, accepted for v1.0.0-rc.1 as a known exception); these steps are the proof |
| No higher TDM formats | T6.3b | Requirement R8 and risk K2: the hardware is ready, the formats are offered only after the bench |
| No functional DSI step | T4.10 | Requirements R12 and R13a; production check P9 had it only as one line |
| Bench guide: module 2 starts 0.7–3.7 s | 0.70–3.71 s | Same figure, not rounded |
| Thermal: module case at most 75 °C, expected 69–70 °C; no timed step | T8.1: shield at most 75 °C, read at 60 and 120 min of three 2 h heat runs (the higher value), corrected to 35 °C room; expected about 74–81 °C, depending on the spring strip and the fan [C] | The stack-up has 0.5 oz inner copper; the design team accepted it without a thermal re-run, with this bench check |

## Annex A: Blank measurement log {-}

Copy one log per card. Write the card serial, the build, the module marking and serial in each position, date, room temperature and operator above the table. The cells “Measured”, “Pass” and “Instrument / file” show a dash (–) until they are filled in at the bench.

Table: Measurement log template {#tab-log}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| T0.1 | Polarity, pin 1, fine-pitch joints | as drawn | as drawn | – | – | – |
| T0.2 | Rail resistances to GND, red lead on the rail (13 rails) | no short | above 1 kΩ each; reversed recorded | – | – | – |
| T0.3 | Adjacent pins of J501, J603, J601, J602, J604, J605 | open | above 1 MΩ | – | – | – |
| T0.6 | Not-fitted parts; JP501; module lands | as listed | as listed; JP501 above 1 kΩ; lands bare gold, no solder on them; no bridges | – | – | – |
| T0.7 | R115 / R145 in circuit (record the meter's range) | about 47 kΩ | 30–50 kΩ | – | – | – |
| T1.1 | Input current, no modules | about 30 mA | at most 50 mA | – | – | – |
| T1.2 | VMOD1 / VMOD2, no load | about 3.40 V | 3.334–3.489 V | – | – | – |
| T1.3 | HUB_3V3 | 3.3 V | 3.267–3.333 V | – | – | – |
| T1.4 | SLOT5V with USB-C only; current to GND | 0 V; almost nothing (0.001 µA typical) | at most 0.1 V; current recorded | – | – | – |
| T1.5 | PANEL_5V and AUX_5V with PNL_EN low | 0 V | at most 0.1 V | – | – | – |
| T2.6 | VMOD2 start, 10 power-ups | one clean rise | 0.6–3.4 s, no chatter | – | – | – |
| T5.6a | CHIP_PU1 / CHIP_PU2 release, no modules | 0.2 s / 2.2 s | 121.7–354.6 ms / 0.70–3.71 s | – | – | – |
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
| H.1 | Underside of each module flat, no bare copper | yes | yes | – | – | – |
| H.4 | Module flat, a joint on every edge pad, no bridges | yes | yes | – | – | – |
| H.5 | Short check of VMOD, test pads and neighbouring edge pads | no short | OPEN: first card is the reference | – | – | – |
| T7.1 | 5 V current before go | 0.23–0.33 A | at most 0.35 A | – | – | – |
| T7.2 | Start-up surge peak and width | 0.18–0.27 A typical, at most 0.48 A, below 1 ms | at most 0.7 A | – | – | – |
| T2.2 | VMOD at 4.40 V and 5.25 V input | about 3.40 V | 3.334–3.489 V | – | – | – |
| T5.8 | Chip revision and clock in the boot log | v3.1 or later, 400 MHz | v3.1 or later | – | – | – |
| T5.6 | CHIP_PU2 release, 10 cold starts | 0.70–3.71 s | 0.70–3.71 s | – | – | – |
| T5.7 | Stagger of the two releases | about 2 s | at least 0.34 s | – | – | – |
| T5.1 | USB devices on the PC; flash and verify | hub + 2 (encoder) | all enumerate; verify correct | – | – | – |
| T6.4 | Hub crystal frequency error at HUB_XO | within ±30 ppm plus pulling | within ±500 ppm | – | – | – |
| T5.4 | Buttons, 10 presses each: CHIP_PU low level; SUP_VDD while held; CHIP_PU rise after release | about 0.007 V; at least 3.265 V; about 0.7 ms | at most 0.1 V; at least 3.25 V, no repeated reset; within about 5 ms; clean each time | – | – | – |
| T6.1 | ID read, write with JP501 shorted, read-back | correct | CRC correct | – | – | – |
| T6.1a | Write with JP501 open | refused | refused | – | – | – |
| T6.6 | INT_N level in every state, modules not driving it | pull-up level | at least 0.9 × the rail | – | – | – |
| T5.5 | NSEL1 with AUX1 high | low | at most 0.3 V | – | – | – |
| T5.2 | Module 1 flashed from the slot; CHIP_PU1 low level; SUP1_VDD | flashes; below 0.14 V; at least 3.265 V | flashes; at most 0.14 V; at least 3.25 V, no repeated reset | – | – | – |
| T5.3 | Module 2 flashed from the slot; CHIP_PU2 low level | flashes; below 0.14 V | flashes; at most 0.14 V | – | – | – |
| T5.9 | Normal boot, 10 power-ups | 10 of 10 | 10 of 10 | – | – | – |
| T11.1 | ID read in the slot, then INT_N; quiet until then; Motherboard version | read | read; inside the allowance | – | – | – |
| T11.3 | M2_TDMA_BCLK and M2_CE1 at U301 after slot power-on; VMOD2 | low or high-impedance | below 0.5 V until VMOD2 is up; no early VMOD2 rise | – | – | – |
| T6.2 | SPI CRC errors at 10 / 16 MHz; chip-select gap | 0 / 0 | 0 in 30 min each; gap above 5 ns | – | – | – |
| T6.2b | SCLK, CE0, CE1 edge times and ringing | below 10 ns | record | – | – | – |
| T6.3 | TDM 8 × 16 at 6.144 MHz; BCLK edge at module 2 | bit-exact | bit-exact | – | – | – |
| T6.3b | TDM 8 × 24 / 8 × 32 | record | bit-exact or not offered | – | – | – |
| T6.5 | Screen link errors at 4 Mbaud (screen build) | 0 | 0 in 30 min | – | – | – |
| T7.3 | Busy / peak current (encoder) | 0.53 / 0.7 A | peak at most 0.7 A | – | – | – |
| T7.4 | ID record current fields | measured | measured values written | – | – | – |
| T8.1 run 1 | Shield, higher of 60 and 120 min, corrected to 35 °C room (each module, S3 and S4); card loose, 1170 rpm; card current | about 81 °C | record | – | – | – |
| T8.1 run 2 | As run 1, with spring strip and pad, 1170 rpm | about 77 °C | record | – | – | – |
| T8.1 run 3 | As run 2, 2200 rpm; noise at 1 m | about 74 °C | 75 °C | – | – | – |
| Heat | C114 or C115; C604 or C605: body, each run, corrected to 35 °C room | C114, C115 about 71–75 °C | 75 °C usual, 82 °C heavy | – | – | – |
| Heat | TPS3839, TPS62825, LDO, TPS259470A, TPS2553 (U606), monitors, hub, vias | as @tab-s6heat | as @tab-s6heat | – | – | – |
| T10.1 | Soak, 200 power cycles | all clean | all clean; module 2 within 4 s | – | – | – |
| T0.5 | Display cable pin 1 to panel pin 1, each cable type | one type correct | pin 1 to pin 1 | – | – | – |
| T4.1 | Panel-end voltage at 0.4 A / 0.8 A / 1.25 A (1.25 A: short reading), bench and Hub; Motherboard version | above 4.75 V | at least 4.75 V | – | – | – |
| T4.2 | Panel eFuse limit; bench or Motherboard v1.0.0-rc.1 (rc.2/rc.3: as T4.12) | 1.52 A nominal | 1.31–1.69 A | – | – | – |
| T4.3 | P7 peak on a hard short; FLT7; P7_IN; PANEL_5V at C604; Motherboard version | OPEN (S4 re-run) | below 5.73 A (or under 500 ns); no trip on Motherboard v1.0.0-rc.1 (rc.2/rc.3: trip recorded, judged as T4.12); P7_IN at most 6.0 V (6.0–6.5 V while U601 is off: write it down and ask); PANEL_5V at most 6.0 V | – | – | – |
| T4.4 | 1 s short on J602, Motherboard v1.0.0-rc.1 | at most 1.692 A | no P7 time-out | – | – | – |
| T4.5 | P7 plug-in overshoot, 10 plugs (bench only) | at most 7 % | at most 5.35 V | – | – | – |
| T4.6 | Total at J601: interim cap / later cap / extra display on / uncapped (short) | 0.5 A / 0.8 A / 0.8 A / at most 1.25 A | 0.5 / 0.8 / 0.8 / 1.25 A | – | – | – |
| T4.7 | Panel 3.3 V current | 0.03–0.08 A | at most 100 mA | – | – | – |
| T4.8 | PNL_FLT_N on a short; panel off until go | as stated | as stated | – | – | – |
| T4.9 | Infrared decode; short current (short at most 1 s) | decodes; about 34 mA | at most 36 mA; module 1 runs | – | – | – |
| T4.10 | Picture, touch, backlight | correct | correct | – | – | – |
| T4.11 | PANEL_3V3, SDA, SCL with the panel off; touch init after PNL_EN | below 0.3 V; after | below 0.3 V; after | – | – | – |
| T4.12 | Screen overload with the HALL Board and the front board, Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, nothing on the HALL relay contacts | normal about 1.24 A [E]; overload up to about 2.09 A [C from E] | processor keeps running; HALL Board 5 V and front 5 V come back | – | – | – |
| T11.2 | Go, backlight steps, KILL7 | no trip | no P7 trip; KILL7 cuts P7 | – | – | – |
| T9.1 | Near-field scan | record | record | – | – | – |
| T9.2 | ESD on cable, infrared lead, J605 lead, USB-C shell | no damage | no damage; recovers | – | – | – |
| T12.1 | New parts: pin 1, bridges, J605 tabs | as drawn | as INC-P4-BG polarity annex | – | – | – |
| T12.2 | Slot priority: source with both present; change-overs; 5V_OR dips | slot | slot first; clean | – | – | – |
| T12.3 | Change-over slot voltage, rising / falling | 4.03 V nominal (3.71–4.35 V) | 3.65–4.42 V; one clean change each way | – | – | – |
| T12.4 | Module 2 side of the gate and VMOD2 with the slot lines driven, card off | 0 V | below 0.5 V | – | – | – |
| T12.5 | Panel eFuse limit (bench enable); PNL_FLT_N | 1.52 A nominal | 1.31–1.69 A; flag low while limiting | – | – | – |
| T12.6 | PANEL_5V rise time; inrush into 470 µF | 18–83 ms; at most 0.13 A | 18–83 ms; at most 0.13 A | – | – | – |
| T12.7a | PNL_OVLO at P7 5.0 V / 5.5 V; PANEL_5V on up to 5.5 V (P7 never above 5.5 V) | 0.948 V / 1.043 V nominal | 0.923–0.974 V / 1.015–1.071 V | – | – | – |
| T12.7b | OVLO pin rising / falling threshold; hysteresis; panel back after the source is removed (P7 5.0 V) | inside the datasheet window; yes | 1.183–1.223 V / 1.076–1.116 V; 0.067–0.147 V | – | – | – |
| T12.8 | AUX_5V with AUX_PWR_EN low; aux limit; AUX_FLT_N; PNL_FLT_N | 0 V; 266 mA nominal | at most 0.1 V; 234–303 mA; flag low; U601 not limiting | – | – | – |
| T12.9 | INA3221 ch1 + ch2 + logic against the supply; ch3 against P7; TMP112 against a thermocouple | agree | agreement limit OPEN; record | – | – | – |
| T12.10 | ID bus addresses; 3V3_SLOT current idle / ID read / write; bus with 3V3_SLOT off | 0x43, 0x4B, 0x50, 0x58 | at most 0.50 / 1.49 / 3.9 mA (write with JP501 bridged, about 3.8 mA), always at most 5 mA; bus not held low | – | – | – |
| T12.11 | INT_N low by module 1, by module 2; released; card unpowered | low / high / about 3.298 V | at most 0.3 V; at least 0.9 × rail; at least 0.9 × rail (2.97 V at 3.3 V) | – | – | – |
| T12.12 | Extra display on J605 | works | works; AUX_FLT_N high | – | – | – |
| T12.13 | Aux short with firmware running | flag low, aux off | no P7 trip; module 1 and panel keep running | – | – | – |
| T12.14 | Panel end with the aux load (0.23 A), in the Hub | about 70 mV lower | at least 4.75 V | – | – | – |
| T12.15 | Back-feed current per line from J605, card off | at most 2.7 mA | at most 2.7 mA | – | – | – |
| T12.16 | Combined build: slot 5 V per module, busy / peak; P7 (clamp or series meter) | peak about 0.7–0.75 A or more | at most 0.85 A; release limit by the design team | – | – | – |
| T12.17 | Combined build heat; TMP112 against a thermocouple | about 3.5–3.8 W | as @tab-s6heat | – | – | – |

## Colophon {-}

- **Document**: INC-P4-TP revision 2.2, Preliminary. Release candidate v1.0.0-rc.2.
- **Source**: `src/INC-P4-TP.md`, made with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. Counts and positions by `data/INC-P4-PB-TP-BG_r2_counts.py` from the frozen rc.2 netlist and BOM export of 22 Dec 2026 and the placed model of the same day.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.2 - Bring-up and Test Plan* (INC-P4-TP, revision 2.2). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Bring-up guide**: The independent bench bring-up guide quoted here was written by a separate AI-assisted reviewer.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. EMC and safety conformity are not established.

**Values:** No measurements of this card exist yet; values are calculated, estimated, from datasheets or targets, as marked.
