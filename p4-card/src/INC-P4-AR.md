---
doc_id: INC-P4-AR
title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked before the first order of v1.0.0-rc.1, from the requirements to the routed 6-layer board, with every result traced to its source"
doc_type: Design analysis report
board: "P4 Card (encoder variant, slot S4; screen variant, slot S3)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3), order files of 13 Dec 2026 (copper state 7aa0bac99262e505; Gerber archive SHA-256 starts 2075412589c3e0ee)"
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
  Before ordering, the P4 Card v1.0.0-rc.1 was checked from its requirements to the routed 6-layer board: worst-case
  calculations, four circuit simulations (three failed as first drawn and pass with the adopted changes),
  pre-layout checks, an independent net check of the Gerber files (0 opens, 0 shorts) and the design-rule
  check. Three items found while writing this report, two found in the review of revision 1.1 (one of them is a v1.0.0-rc.1 limitation with a bench check and a two-resistor rework) and the open questions go to the bench. Nothing is
  measured yet.
keywords: [verification, design review, ESP32-P4, power path, reset, simulation, derating, impedance, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (REVIEW_r1.0.md) applied; technical-lead decisions P1–P6", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Gemini review of revision 1.1 (two models) and the boards inspector's recheck applied (REVIEW_r1.1.md); technical-lead decisions of 14 Dec 2026: R115/R145 100 kΩ, Hub driver rule, R607 and JP501", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "As-built correction: the BOM change of revision 1.2 was not applied; R115/R145 stay 10 kΩ (bench check and rework option), no-paste note for the module lands, Hub rule without a ready line", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: P4 slot card Rev A, P4 slot card, P4 slot card PCB, Encoder S4 card, INC-P4SC, P4_slot_card_STEP.zip)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Pair widths of DSI and USB as adjusted by the manufacturer, production file checked on 17 Dec 2026; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

> [!IMPORTANT] **Status: Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values.** Every value in this report is calculated [C], estimated [E], taken from a datasheet or design document [D], or a target [T]. Unknowns are marked OPEN.

**What the card is.** The **Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3)** is a 65 × 100 mm, 6-layer plug-in card for the Inclusia Hub motherboard. It carries one or two Waveshare ESP32-P4-Core-32MB modules, fitted by hand. With two modules in slot S4 it is the **encoder**: both modules take the Hub's two TDM audio buses and return compressed (Opus) audio over the slot SPI link. With one module in slot S3 it is the **screen variant**: module 1 drives the Hub's 8-inch touch panel over 2-lane MIPI DSI, switches the panel's own 5 V feed (lead P7 from the Power Board) and reads an infrared receiver. One bill of materials and one Gerber set serve both; the variant is set by what is fitted and written into the ID EEPROM. Each module has its own TPS62825 buck (3.39 V nominal), TPS3839 supervisor and 5 V brown-out detector; module 2 starts 0.70–3.71 s after power [C]. A CH334F USB hub on the top-edge USB-C lets both modules be flashed on the bench, and the slot UART, RESET_N and BOOT_N reach the module chosen by the AUX1 pin.

**Result.** The order files match the schematic: 198 parts, 127 nets and 616 pins in the netlist; the BOM has 45 lines and 188 placed parts; the CPL has 198 rows, all on the top side, and its 10 extra rows are exactly the documented not-fitted parts and the two modules [C]. The independent design review's Gerber net check found 0 opens and 0 shorts on all 6 layers; the EasyEDA design-rule check after save and reopen shows 0 connection errors and 156 accepted spacing and pair items. Simulation S1 passed as drawn; S2, S3 and S4 **failed as first drawn** and pass with the adopted changes, all made with JLC Basic parts. Several margins stay below 10 % on paper (@tab-margins); each has a bench pulse test in INC-P4-TP.

**Found while writing this report** (@sec-found): the routed copper of the slot TDM and SPI lines is longer than the card's 60 mm rule (65–250 mm), and the DSI escapes on layer 1 are outside the impedance table; both were accepted for v1.0.0-rc.1 by the technical lead on 13 Dec 2026, with the bench check pending (T6.2, T6.2b, T6.3, T4.10). The module temperature estimate was made for 1 oz inner copper while the board was ordered with 0.5 oz; accepted the same day, with a bench thermocouple check (T8.1).

**Found in the review of revision 1.1** (@sec-found): with a reset held by a button or the slot, the 10 kΩ from each supervisor's output to CHIP_PU loads the supervisor's own supply, which could start a reset loop at the low VMOD corner (N4). Version v1.0.0-rc.1 is kept as ordered with 10 kΩ (decision of the project lead, 14 Dec 2026): the bench checks every card, a module that keeps resetting gets R115 or R145 changed to 100 kΩ, and the next board version fits 100 kΩ. The Hub's TDM and SPI lines can drive module 2 while it is still unpowered (N5); the motherboard keeps its slot S4 drivers off for at least 4 s after slot power good (decision of the technical lead, 14 Dec 2026).

**Revision 1.1** applies an independent review of the revision 1.0 documents. Each point was checked against the design files before a change. The main corrections: the start-up surge of S1 is at most 0.48 A (0.7 A is the budget); VMOD can read up to 3.489 V in power-save mode; the paste layer opens the module lands; the panel current changes layer through a 0.30/0.60 mm via; the slot UART reaches GPIO38 during reset; and the two ideal diodes select the higher supply. The technical lead's decisions P1–P6 are in @tab-decisions. **Revision 1.2** applies a review of the revision 1.1 documents by two AI models and the boards inspector's recheck (P4SC-REV-007): findings N4 and N5, the R607 rating, the JP501 paste opening, the SPI edge check in N1 and the decisions of 14 Dec 2026.

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. The manufacturing order was submitted on 13 Dec 2026; the board is under development, with no measured values yet. The evidence has three kinds:

1. **Checks of the design files**: netlist, BOM, CPL, Gerber and drill files and the board's copper export, compared with each other, with the part datasheets and with the slot standard. These are exact.
2. **Calculations and simulations** with part tolerances (voltage windows, timing, currents, temperatures, transients). Each names its inputs.
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and set up in the test plan INC-P4-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist of the order set | 198 parts, 127 nets, 616 pins; 127 of 127 nets as intended before layout | [C] P4SC-CHK-001, P4SC-CHK-008 |
| Gerber net check (independent review) | 0 opens, 0 shorts on 6 layers; 820 vias and 51 plated through-holes | [C] P4SC-REV-004 |
| EasyEDA design-rule check after save and reopen | 0 connection errors; 156 accepted items (140 part outlines, 14 hole-to-track gaps of at least 0.275 mm, 2 USB pair sections) | [C] P4SC-CHK-002 |
| BOM against CPL | 45 lines, 188 parts; CPL 198 rows, all top side; the 10 rows without a BOM line are the not-fitted list | [C] P4SC-CHK-008 |
| Module rail | set-point 3.334–3.449 V worst case; up to 3.489 V in power-save mode at normal module loads, 19 mV over the 3.47 V window, accepted for v1.0.0-rc.1 (P2); ESP32-P4 supply 3.0–3.6 V | [C] C1; [D] ESP32-P4 |
| Module 2 start | CHIP_PU2 released 0.70–3.71 s after power; at least 343 ms after module 1 | [C] S1 |
| Supervisor supply with a reset held | 10 kΩ as ordered: 3.034–3.175 V, inside the 3.003–3.126 V threshold, reset loop possible at VMOD 3.334 V (as ordered); with 100 kΩ (rework option, next board version): at least 3.30 V | [C] N4 |
| Module 2 inputs before its rail is up | about 25 mA per driven line into module 2's input clamps; the Hub keeps its S4 drivers off for at least 4 s after slot power good | [C] N5; [D] motherboard rule |
| 5 V current, encoder | 0.23–0.33 A before the Hub's “go” (limit 0.35 A); about 0.53 A busy; about 0.7 A peak (target 0.7 A, slot fuse at least 0.80 A) | [E] C9 |
| Simulations | S1 PASS; S2, S3 and S4 FAIL as drawn, PASS with the adopted changes | [C] S1–S4 |
| Panel switch (screen variant) | limit 1.318–1.540 A; a hard short keeps P7 at or below 5.5 A, under its 5.73 A fast trip | [C] S4 |
| Capacitor voltage | every fitted capacitor within its rating at the worst fault bound; lowest ratio 1.7 (the 47 µF 10 V parts), 2.7 or more for all others | [C] Annex B |
| Impedance | DSI 99.6 Ω on L3; USB 90.0 Ω on L1 and 90.6 Ω on L3 (field solver); the manufacturer adjusted the widths slightly, production file checked on 17 Dec 2026 (@tab-pairs-made) | [C] P4SC-LAY-001 |
| Independent reviews | schematic PASS with 4 severity-3 notes; rc1 order set PASS, no severity-1 item open; review of the revision 1.0 documents applied in revision 1.1; review of the revision 1.1 documents applied in revision 1.2 | [D] P4SC-REV-001, P4SC-REV-004, P4SC-REV-005, P4SC-REV-006, P4SC-REV-007 |
| Found while writing this report and in its review | slot line lengths, DSI layer-1 escapes and the copper weight of the thermal estimate: accepted for v1.0.0-rc.1, bench checks pending; supervisor supply (N4): as ordered, bench check and rework option; module 2 back-feed (N5): motherboard rule | @sec-found |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project “EcoFrames Inclusia Hub — One Screening for Everyone”: board “P4 Card v1.0.0-rc.1” with the schematic INC-P4-SCH and the PCB INC-P4-PCB, copper state `7aa0bac99262e505` (a hash of all copper, read back after the last save).
- Order set of 13 Dec 2026, 05:35: Gerber archive (817,738 bytes, SHA-256 starts `2075412589c3e0ee`), BOM (45 lines, 188 parts), CPL (198 rows), netlist (198 parts, 127 nets, 616 pins), and the copper export used for P4SC-CHK-009. The release publishes the same three order files as `order_files/Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip`, `Inclusia_P4_Card_v1.0.0-rc.1_BOM.csv` and `Inclusia_P4_Card_v1.0.0-rc.1_CPL.csv`, byte-identical to the files uploaded for the order (ordered as `Gerber_Encoder_6L_final.zip`, `BOM.csv` and `CPL.csv`).
- Board: 65.0 × 100.0 × 1.6 mm, 6 layers, stack-up JLC06161H-3313 (1 oz outer, 0.5 oz inner copper) with impedance control, ENIG finish, green mask, white silk, filled and capped via-in-pad (POFV); JLCPCB Economic assembly on the top side only; photo confirmation and bake not requested [D, order notes].
- **Design history.** The card was designed for 4 layers (JLC041611-7628, 1 oz inner). On 12 Dec 2026 the project lead moved it to 6 layers, because the 4-layer route could not be completed: with the no-via-in-pad rule, 52 of 97 nets failed the first routing pass [D, decision S7]. Earlier design notes that show 4 layers, the 4-layer DSI width or two BOMs are superseded.
- The schematic PDF of the release is `Inclusia_P4_Card_v1.0.0-rc.1_SCH.pdf`, exported from this design state after the names were aligned and the sheets were laid out more clearly (parts, nets and copper unchanged).
- **Supervisor resistors as ordered (N4).** R115 and R145 are 10 kΩ, as in the schematic PDF and the order files of 13 Dec 2026. A change to 100 kΩ was planned before assembly in revision 1.2 of this report but not applied: v1.0.0-rc.1 is kept as ordered (decision of the project lead, 14 Dec 2026). The limitation, its bench check and the rework (100 kΩ, LCSC C25741, two parts per card) are in finding N4; the next board version fits 100 kΩ.

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target or limit set by the design team, the slot standard or a requirement. [M] measured: none yet. A number without a marker is a count or a file fact. OPEN means not known yet.

### How the checks were made

- **The design team's own scripts**: a worst-case tolerance stack over every corner (C1–C11), four circuit simulations in Python with scripts and outputs kept (S1–S4), a netlist check against the design model (127 of 127 nets), a design-rule check that caught 18 of 18 planted errors, a BOM check, a label check, a route checker (clearance and open nets), a read-back of the board after every change (copper hash, part pins), a body-gap check for the part-outline DRC items, a via-in-pad list, a silk overlap audit, and a test that decodes the back-side QR code from the Gerber back view.
- **The independent design review** is a separate AI-assisted reviewer that only reads the files. It checked the schematic (10 Dec 2026), every part value and pin against the datasheets (11 Dec), wrote the bench bring-up guide (11 Dec), inspected the routed order set with its own Gerber net check (13 Dec, 04:37) and re-checked the rc1 set (13 Dec, 05:49). Its findings are graded severity 1 (must fix), 2 (must decide) or 3 (note).
- **Checks made for this report** (P4SC-CHK-008 to P4SC-CHK-010): BOM against CPL; the lengths of the fast and slot nets from the copper export; and the voltage of every capacitor from the netlist (Annex B).
- Only the design-rule checker was mutation-tested (18 planted errors caught); the other scripts were not.

### Abbreviations

Table: Abbreviations used in this report {#tab-abbr}

| Term | Meaning |
|---|---|
| 5V_OR | The card's 5 V node after the two ideal diodes (slot 5 V or bench USB-C 5 V) |
| AUX1 | Slot pin 37; high or open selects module 1 for recovery, low selects module 2 |
| BOM, CPL | Bill of materials; component placement list |
| CARD_DIS_S4 | Motherboard line that switches off its drivers to slot S4 (high = off) |
| CHIP_PU | Enable input of the ESP32-P4; low holds the chip in reset |
| CRC | Cyclic redundancy check of a data frame |
| DNP | Do not place: a footprint left empty on purpose |
| DRC, ERC | Design-rule check, electrical rule check |
| DSI | MIPI Display Serial Interface (the panel's video link) |
| EMC, ESD | Electromagnetic compatibility; electrostatic discharge |
| ENIG | Electroless nickel, immersion gold (pad finish) |
| FFC | Flexible flat cable (the 22-pin, 0.5 mm display cable) |
| go | The Hub's link message that allows heavy load after each module boot |
| ILIM, OVLO | Current limit; over-voltage lock-out |
| Ioff | An input that draws no current when its own supply is off |
| KILL7, FLT7 | Off switch and fault flag of the Power Board's panel feed P7 |
| P7 | The Power Board's 5 V panel feed, on its own lead (screen variant only) |
| PNL_EN | Module 1's enable line for the panel switch U601 (high = panel on) |
| POFV | Plated over filled via: a via inside a pad, filled with epoxy and capped with copper |
| PSM | Power-save mode of the buck converter, below about 0.53 A per buck, so at every normal module load |
| ROM loader | The chip's built-in boot program used for flashing |
| SMD | Surface-mount device (a part or pad without a hole) |
| SUP1_VDD, SUP2_VDD | Supply node of each module's TPS3839 supervisor (VMOD through 1 kΩ) |
| TDM | Time-division multiplexed audio bus |
| tRST | Minimum low time of CHIP_PU for a clean reset (1 ms) |
| VMOD1, VMOD2 | The 3.39 V module rails |
| X5R, X7R, C0G | Ceramic capacitor types: 85 °C, 125 °C, and temperature-stable |

## Requirements and design decisions {#sec-req}

The card requirements were set in phase 1 (R1–R21, P4SC-REQ-001) and the main choices in phase 2 (D1–D7, P4SC-DEC-001). @sec-results gives the result for each requirement.

Table: Card requirements (short form) {#tab-req}

| ID | Requirement |
|---|---|
| R1 | Waveshare ESP32-P4-Core-32MB modules; chip revision v3.1 or later; firmware at 400 MHz |
| R2 | Module carrier rules: pads 51–53 open; pad 54 the only pull-up reference for GPIO 39–48; CHIP_PU driven by the card in every state (the module has no pull-up on it) |
| R3 | ID EEPROM on slot pins 27/28 at 0x50, powered from 3V3_SLOT only, write protection that can be opened; ID record v1 (variant, currents, TDM formats) |
| R4 | Go after boot: before the go the card draws at most 0.35 A at 5 V and at most 0.05 A from the aux lead |
| R5 | Recovery: slot UART, RESET_N and BOOT_N reach the module chosen by AUX1; the other keeps running; no slot signal on a strap pin during reset; no DTR/RTS auto-reset |
| R6 | Bench USB-C service hub; the bench 5 V and the slot 5 V joined by ideal diodes; the bench 5 V never reaches slot pins 2/4 |
| R7 | Unused slot pins not connected; INT_N transistor footprint not fitted; PRES_N (pin 39) to ground |
| R8 | TDM A and B to both modules as slave inputs; first release 8 × 16 bit at 6.144 MHz; per line at most 60 mm, at most 20 pF, at most 2 inputs |
| R9 | Opus out over the slot SPI: CE0 to module 1, CE1 to module 2, each MISO gated by its own chip select |
| R10, R11 | Timing by firmware (no hardware); 2–3 spare module-to-module links, not fitted |
| R12, R13a | 2-lane DSI to a 22-pin 0.5 mm FFC, 100 Ω pairs over unbroken ground; touch and backlight over the FFC's I²C |
| R14a | Panel 5 V from P7 through a card switch, off until the go; P7 and the slot 5 V never joined |
| R15a, R16a | Infrared receiver lead; the screen link on the slot UART (pins 8/10) |
| R13 | Slot 5 V only; one buck per module (the motherboard's VMOD design); a supervisor per module; module 2 enabled after module 1; at most 47 µF on the slot 5 V |
| R14 | Encoder at most 0.7 A peak, about 0.5 A busy; screen variant about 0.3–0.4 A plus the panel on P7 |
| R17 | 65 × 100 × 1.6 mm; slot header pin 1 at the front; top-side assembly; parts at most 12 mm high |
| R18 | Heat recipe (modules low and at the front, ground vias at every ground castellation); every part at least 10 K below its rating at a 35 °C room, fan on |
| R19 | 3 mm edge strips clear for the card guides |
| R20 | ENIG, controlled impedance for the DSI pairs, copper at least 0.3 mm from the edges, common parts with the other boards |
| R21 | Every slot pin checked against the slot standard v0.8 |

Table: Design decisions (by the project lead, or by the AI-assisted technical lead of the Hub acting for him; see CONTRIBUTORS) {#tab-dec}

| ID | Decision | Why |
|---|---|---|
| D1 | Module 2's buck enable delayed by an RC from 5V_OR (1 MΩ, 10 µF, 1N4148W discharge diode) | Keeps module 2 independent of module 1; the boot peaks do not add (C4, S1) |
| D2 | No 3 ms UART0 hold-off gate; the gates select the module only | GPIO37/38 act as straps only when GPIO35 and GPIO36 are both low, and GPIO36 has a 10 kΩ pull-up on the module, so the slot UART cannot change the boot mode [D, ESP32-P4 strapping, P4-Core schematic]; see P5 in @tab-decisions |
| D3 | TLV75733P LDO on the card for the panel 3.3 V and the touch pull-ups | The touch chip's absolute maximum is 3.47 V, too close to VMOD; no usable 3.3 V reaches slot S3 [D] |
| D4 | TPS2553 panel switch; TPS25530 as the fallback if the panel needs more than about 1.25 A | The switch limit stays under P7's 1.91 A minimum, so a panel short stays on the card (threshold moved from 1.45 A by S4) |
| D5 | DSI pairs on inner layer L3 over solid ground | Espressif hardware design guidelines; keeps the front-edge heat path unbroken |
| D6 | One BOM and one Gerber set for both variants | One order; the variant comes from the fitted modules and the ID record |
| D7 | JLC Economic assembly | The card build standard v2 of the Hub |
| 6L | 6 layers, JLC06161H-3313 (12 Dec 2026) | The 4-layer route could not be completed (S7) |
| VIP | Filled and capped via-in-pad, 0.20/0.45 mm vias (12 Dec 2026) | Fine-pitch escapes and decoupling on 6 layers |
| L4 | AUX1 and CE1 routed on L4, the inner ground layer, with stitching (project lead's idea, accepted 13 Dec 2026) | The last two open nets could not be routed on the signal layers within their length targets |
| W1 | The 6 V parts accepted against the slot's 5.96 V fault peak (unified waiver, 10 Dec 2026) | The Power Board confirmed the peak lasts less than 105 µs [D] |

## Design-file checks {#sec-filechecks}

Table: Checks of the schematic, BOM, CPL, Gerber, drill and copper files {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| P4SC-CHK-001 | Before layout: ERC, netlist against the design model, design rules with planted errors, BOM, label lint | ERC 0 errors, 5 attribute-match warnings; 127 of 127 nets, 198 parts, 616 pins; 18 of 18 planted errors caught; BOM 0 fails (2 cosmetic notes); label lint 0. Gate result 32 PASS, 0 FAIL, 26 OPEN or NOT RUN, 2 not applicable; part audit 4 WAIVED (the 6 V parts) [C] |
| P4SC-CHK-002 | EasyEDA DRC after save, close and reopen of the rc1 board | 156 items, 0 connection errors. Accepted: 140 part-to-part spacings (outline boxes; the bodies are at least 0.05 mm apart by the body-gap script); 14 hole-to-track gaps of 0.275–0.298 mm on 0.20/0.45 mm vias against the 0.25 mm rule of that via class (copper gap at least 0.15 mm [C]); 2 module-2 USB pair sections of ±1.27 mm each, matched end to end across R303/R304 (skew 0.000 mm [C]) |
| P4SC-CHK-003 | Read-back of the board after the last change | Copper state `7aa0bac99262e505` equal to the plan; the same after save, close and reopen; 198 parts [C] |
| P4SC-CHK-004 | Via-in-pad list | 131 vias in or touching SMD pads, all on the pad's own net, 0 next to another net's pad [C] |
| P4SC-CHK-005 | Order-set manifest and checks | File hashes and counts recorded; set checks: no failures [C] |
| P4SC-CHK-006 | Back-side QR code decoded from the Gerber back view | 0 module differences to the plan; decodes; back texts read correctly [C] |
| P4SC-CHK-007 | Silk audit after the designator clean-up | 0 labels closer than 0.15 mm to another; 31 passive labels hidden; all 52 IC, transistor, diode, inductor, connector and switch labels visible [C] |
| P4SC-CHK-008 | BOM against CPL, made for this report | BOM 45 lines (43 distinct LCSC codes: 22 Basic, 21 Extended; two codes sit on two lines each), 188 designators; CPL 198 rows, all top side; every BOM designator is in the CPL; the 10 CPL rows without a BOM line are C116, C146, JP501, Q502, R206, R207, R208, R517, U201 and U301, the not-fitted list of the order notes; 55 capacitors fitted, 2 not fitted [C] |
| P4SC-CHK-009 | Lengths of the fast and slot nets from the copper export, made for this report | DSI and USB pairs, @sec-usb; slot TDM and SPI lines above the 60 mm rule, @sec-found [C] |
| P4SC-CHK-010 | Voltage of every capacitor against its rating, made for this report | Annex B [C] |
| P4SC-REV-001 … 005 | Independent reviews (@sec-decisions) | No severity-1 or severity-2 item open in the rc1 order set |

## Analysis by topic {#sec-analysis}

### Power path and rails {#sec-power}

**Topology.** The slot 5 V (J501 pins 2 and 4, net SLOT5V) and the bench USB-C VBUS meet in two LM66100 ideal diodes, wired as TI's dual ideal-diode ORing circuit for continuous output power (LM66100 datasheet §9.2.2, Fig. 17), to form 5V_OR. The pair selects the higher supply: the slot keeps the load until VBUS_F is 0–80 mV higher (turn-off threshold of U101, whose CE is VBUS_F [D, LM66100; netlist]), and the bench 5 V never reaches the slot pins. **Decision (technical lead, 13 Dec 2026, P3):** “the higher supply feeds the card” is accepted for the bench-only port; do not connect J401 to a PC while the card is in a powered Hub; next board version: a priority power mux (TPS2116). VBUS first passes 2 × 0.1 Ω in series and a 47 µF capacitor (net VBUS_F; the S3 change). 5V_OR feeds the two TPS62825 bucks (0.47 µH) for VMOD1 and VMOD2, the hub LDO U403 (TLV75733P, HUB_3V3 for the CH334F), the two TPS3700 brown-out detectors and the module 2 enable RC. 3V3_SLOT (pins 1 and 17) powers only the ID EEPROM. On the screen variant, P7 enters on J601 and passes the TPS2553 switch U601 to the panel 5 V (J602) and to the panel LDO U602 (panel 3.3 V on FFC pin 1); P7 never meets the slot 5 V [D, netlist].

Table: Power path calculations {#tab-power}

| ID | What | Result | Limit | Verdict |
|---|---|---|---|---|
| C1 | VMOD set-point: feedback 594–606 mV and ±50 nA [D, TI]; 221 kΩ / 47.5 kΩ, 0.1 %, 25 ppm/K (0.225 % with temperature) | 3.334–3.449 V [C]; nominal 3.392 V | 3.33–3.47 V module-rail window [D, motherboard requirement]; 3.6 V absolute maximum [D] | PASS for the set-point: 4 mV above the floor, 21 mV below the top. In power-save mode (below about 0.53 A per buck, C3, so at every normal module load) VMOD rises about 10 mV typical, up to 40 mV [D, motherboard component check], to at most 3.489 V [C]: 19 mV over the window. Accepted for v1.0.0-rc.1 (P2): inside the ESP32-P4 supply range of 3.0–3.6 V [D, ESP32-P4 datasheet Tables 5-1/5-2, through the project's part notes] |
| C2 | 5V_OR brown-out trip: TPS3700 with 47 kΩ / 5.1 kΩ (1.5 %: 1 % initial plus 100 ppm/K over 50 K), thresholds 387–400 mV falling, 396–404 mV rising [D] | falling 3.847–4.200 V; rising 3.936–4.242 V [C] | rising at most 4.40 V (weak USB port) [E]; falling at least 3.80 V (the buck needs at least 3.48 V in) | PASS: 158 mV (3.6 %) on the rising side |
| C3 | Inductor: 0.47 µH ±20 %, saturation 4.95 A at a 30 % drop [D, INPAQ]; buck limit 2.74–3.9 A with 60 ns delay [D, TI] | peak 1.26 A at 0.5 A busy; 4.9 A in a hard output short [C] | 4.95 A | PASS in normal running (25 %); at the rating in a short (99 %), fault only, inside the buck's hiccup mode |
| C4 | Module 2 enable RC: 1 MΩ ±1.5 % (1 % initial plus 100 ppm/K over 50 K), 10 µF ±25 %, EN threshold 0.4–1.0 V, 5V_OR 4.40–5.25 V [D] | delay 585–3360 ms; stagger to module 1 355–3590 ms [C] | stagger above 0 | PASS. A 1 µF capacitor gave −171 to +566 ms (module 2 could boot first) and failed |
| C5 | Capacitance on the slot 5 V | 24.4 µF nominal [C, netlist], less after DC bias; surge about 66 mA from the slot's 1.9 ms soft start plus about 0.15 A for the first buck [C/E] | at most 47 µF [D, slot standard]; 0.35 A before the go | PASS, 48 % |
| C6 | LDO and switch temperatures | panel LDO at 100 mA: at most 100 °C on the JEDEC model (231 °C/W), about 72 °C with board copper; hub LDO about 67 °C; TPS2553 at 0.8 A about +6 K [C] | 125 °C minus 10 K | PASS, at least 25 K |
| S3 | Bench USB-C hot-plug, with the change | 5.69 V at the LM66100 input, 5.54 V on 5V_OR [C] | 5.8 V target, 6.0 V absolute maximum [D] | PASS, 5 % and 4 % |

**Why the rail sits at 3.39 V.** It is the motherboard's VMOD design, copied unchanged. The TPS3839G33 supervisor resets at 3.003–3.126 V [D]; 3.39 V nominal keeps a normal load dip clear of that window, and the 3.6 V absolute maximum of the module stays 111 mV above the worst case in power-save mode (3.489 V) [C].

**Not on the slot 5 V.** The 47 µF on VBUS_F sits behind its ideal diode, the panel parts hang on P7, and the module 2 enable capacitor sits behind 1 MΩ, so none counts against the 47 µF rule (C5). With the bench USB-C plugged in, the source sees about 25 µF plus 47 µF, above the 10 µF attach rule of USB 2.0 [E]; the port is for bench use only, so this is recorded, not waived (OPEN, G3 of the pre-layout gate).

### Reset, enable and start order {#sec-reset}

- **Supervisor per module.** A TPS3839G33 watches the module rail and drives CHIP_PU through 10 kΩ (R115, R145, as ordered; 100 kΩ after the rework of finding N4, and in the next board version), with a fast discharge path of 470 Ω and a 1N4148W, and 10 nF on CHIP_PU; the module has no pull-up or capacitor of its own on this pad [D, P4-Core schematic]. CHIP_PU is released 120–350 ms after the rail passes 3.003–3.126 V [D, TI]; with 100 kΩ × 10 nF it would reach 75 % of VMOD about 1.4 ms after the supervisor's output goes high [C]. The supervisor's own supply is VMOD through 1 kΩ with 10 nF (the S2 change). 100 kΩ would be an exception to the 10 kΩ pull-up rule for carrier boards; the supervisor still drives CHIP_PU in every state.
- **Reset levels (C7).** The supervisor sinks 6.2 mA through the 470 Ω path (TI recommends at most 8 mA); CHIP_PU falls to 0.40 V at most, below the 0.75 V input-low limit [D]; the fall time constant is 4.7 µs, far shorter than the 1 ms minimum reset. A reset from the slot through the recovery switch (SN74LVC1G125 and 100 Ω) pulls CHIP_PU to at most 0.14 V with a 34 mA peak (50 mA rating) [C; C7 used 10 kΩ, so the level is lower with 100 kΩ]. 470 Ω replaced 330 Ω, which would have sunk 8.8 mA. After the diode stops conducting, the 100 kΩ pulls CHIP_PU the rest of the way down with τ = 1 ms (0.1 ms with 10 kΩ), far inside the 120 ms minimum reset [C].
- **Brown-out (S2 change).** The TPS3700 output no longer pulls CHIP_PU directly. It pulls the supervisor's supply node through 4.7 kΩ to 2.75–2.89 V, below the supervisor's threshold, so a 5 V brown-out always gives the full 120–350 ms reset. The cost is a reset about 25 µs later on a sudden power loss; VMOD is still at least 3.10 V at that moment [C, S2].
- **Start order (S1).** Module 1's CHIP_PU is released 121.7–353.2 ms after power, module 2's 0.696–3.713 s (after the 100 kΩ rework each rise takes up to about 1.4 ms longer [C, N4]); the stagger is 343–3591 ms in the worst case and at least 417 ms in 200,000 Monte Carlo runs [C]. Firmware on the Hub side must wait at least 4 s before it talks to module 2, then poll (review EN-02).
- **Recovery switch (R5).** AUX1 (pin 37) has a 10 kΩ pull-up to VMOD1, so open means module 1. A 2N7002 (Q501) inverts it to NSEL1. Per module, SN74LVC1G125 gates pass the slot UART, the MISO line (enabled by the module's own chip select) and the reset and boot pull-downs; SN74LVC1G32 gates combine RESET_N and BOOT_N with the selection (10 × 1G125 and 4 × 1G32 in total). The UART gates follow the selection only (U521 enabled by NSEL1, U541 by AUX1 [D, netlist]), so the selected module sees the slot UART line, idle high through R518, on U0RXD = GPIO38 while it is in reset. This cannot change the boot mode, because GPIO36 is pulled up on the module (decision D2). BOOT_N reaches GPIO35 only as a deliberate download request. **Decision (technical lead, 13 Dec 2026, P5):** harmless; it depends on the module keeping its GPIO36 pull-up, so it is recorded as a module-revision dependency in the slot standard's next-revision list.
- **AUX1 has no series resistor**, an exception to the slot's series-resistor rule: it drives only Ioff gate inputs and the 2N7002 gate. If the motherboard drives AUX1 high while VMOD1 is off, the 10 kΩ pull-up feeds at most 0.33 mA into VMOD1, the same accepted case as RESET_N and BOOT_N [C, order notes].
- **Bench buttons** SW201/SW202 (module 1) and SW301/SW302 (module 2) act through 100 Ω on the same pull-down nodes; CHIP_PU then falls to about 0.03 V (3.489 V × 100 Ω / 10.1 kΩ) [C]. While a button holds the reset, the supervisor supply sags to 3.03–3.18 V as ordered, or by at most 34 mV after the 100 kΩ rework (N4).

**Firmware rules that protect the hardware** (the firmware is still to be checked on this card): keep the panel switch off from power-up until the go; cap the backlight at about 0.8 A of panel current (the panel's 50 °C limit in the thermal model, and its MX1.25 power contact of about 1 A); wait at least 4 s before using module 2, then poll; use KILL7 and FLT7 as the box-level backstop for P7 [D, firmware rule H1]. **Added 14 Dec 2026 (technical lead):** drive the touch I²C open-drain with no internal pull-ups, and start it only after PNL_EN is high, so module 1 never feeds the switched-off panel 3.3 V through the 2.2 kΩ pull-ups (TP T4.11); on the Hub side, keep CARD_DIS_S4 high (S4 drivers off) for at least 4 s after slot power good, then check that both modules answer within about 10 s of power-up, else switch the lines off again (N5, TP T11.3). Version v1.0.0-rc.1 has no hardware “ready” line; the next board version fits Q502, R517 and R206 (1 kΩ) so the card can signal “ready” on INT_N.

### Current budget and thermal {#sec-thermal}

Table: 5 V current of the encoder (worst variant) on the slot 5 V {#tab-budget}

| State | 5 V current | Limit | Verdict |
|---|---|---|---|
| Ramp and module 1 soft start (module 2 off) | about 0.2 A [C/E] | 0.35 A before the go [T, R4] | PASS |
| Both modules booted and idle, before the go | 0.23–0.33 A [E] | 0.35 A | PASS, 6 %; bench K4 |
| Start-up surges (S1) | shorter than 1 ms; typical 0.18–0.27 A, worst corner 0.48 A [C] | 0.7 A peak budget; slot fuse minimum 0.80 A [D] | PASS |
| Busy (16 streams) | about 0.53 A [E] | goes into the ID record | record |
| Peak | about 0.7 A [E] | 0.7 A target; slot fuse 0.80–1.11 A [D, slot standard] | at the target (0 %); 0.10 A under the fuse minimum |

Inputs: no measured P4-Core current exists; the module figures are estimates (0.10–0.15 A idle, about 0.25 A busy, about 0.33 A peak per module at 5 V), taken at the 5 V side as 0.75 × the 3.39 V current (90 % buck efficiency) [E]. The card logic adds about 0.03 A [E]. The 5 V arrives on 2 header pins rated 2.5 A each [D]. The **screen variant** draws about 0.3–0.4 A from the slot [E]; its panel takes about 0.8 A at the backlight cap (1.15 A uncapped) plus at most 0.1 A for the panel LDO, so about 0.9 A on P7 with the backlight capped and at most 1.25 A uncapped, against the TPS2553's 1.5 A rating and 1.318 A minimum limit and P7's 1.91 A minimum [C]. The ID record takes the measured values (TP step T7.4).

Table: Temperatures at a 35 °C room, fan on (C11; module case from the thermal model) {#tab-heat}

| Part | Rating | Expected | Margin |
|---|---|---|---|
| P4-Core module | not stated by Waveshare (K6); ESP32-P4 chip in an 85 °C class [E] | case about 69–71 °C (encoder), with a gap pad under each module; the screen variant about 1 K warmer [E, thermal model; 6-layer board between the 4-layer 1 oz and 0.5 oz cases, N3] | about 14–16 K if 85 °C applies [E] |
| TPS3839G33 | 85 °C | about 60–65 °C, at least 5 mm from the module on its cool side | at least 20 K |
| TPS62825 | 125 °C junction | about 75 °C junction | 50 K |
| CH334F | 85 °C ambient | about 55 °C (top-edge zone) | 30 K |
| Crystal, ID EEPROM, LEDs, connectors, buttons | 85 °C | at most 60 °C | at least 25 K |
| TLV75733P panel (U602) / hub (U403) | 125 °C junction | junction at most 100 °C on the JEDEC model, about 72 °C with board copper / about 63–67 °C (C6) | at least 25 K |
| TPS2553 | 125 °C junction; the 1.5 A rating and the current limit are specified up to 105 °C [D] | about 66 °C at 0.8 A | 39 K to 105 °C |
| Panel (not on the card) | 50 °C | 50.3–50.8 °C at full backlight | firmware cap at about 0.8 A [E, thermal model] |

### Slot buses: SPI, TDM, UART, ID {#sec-interfaces}

Table: Slot header J501 as used by the card (slot standard v0.8) {#tab-pins}

| Function | Pins |
|---|---|
| 5 V in; 3V3_SLOT (ID EEPROM only) | 2, 4; 1, 17 |
| UART to the selected module (in, out) | 8, 10 |
| RESET_N, BOOT_N, AUX1 | 11, 13, 37 |
| TDM A (bit clock, word select, data) | 12, 35, 40 |
| TDM B (bit clock, word select, data) | 18, 22, 29 |
| SPI MOSI, MISO, SCLK, CE0, CE1 | 19, 21, 23, 24, 26 |
| ID EEPROM data, clock | 27, 28 |
| INT_N (driver not fitted; firmware polls) | 16 |
| Ground (pin 39 also the presence pin) | 6, 9, 14, 20, 25, 30, 34, 39 |
| Not connected | 3, 5, 7, 15, 31, 32, 33, 36, 38 |

- **TDM in (R8).** Bus A and bus B reach both modules as slave inputs, through 100 Ω at the header, with 100 kΩ pull-downs. C8 estimated 11–17 pF per line for at most 60 mm of 4-layer microstrip (0.08–0.12 pF/mm), 2 module inputs of 2–5 pF each and 0.5 pF for the resistor pad [E]. With 100 Ω and 20 pF the edge is about 4.4 ns (10–90 %) against the 81 ns half period at 6.144 MHz [C]. The first release uses 8 × 16 bit at 6.144 MHz [D]; 8 × 32 at 12.288 MHz needs a solution for the ESP32-P4 slave clock limit first (about 7.8 MHz, about 10 MHz on revision 3 [E]; K2). The routed lengths are in @sec-found.
- **SPI out (R9).** SCLK and MOSI reach both modules; CE0 selects module 1, CE1 module 2. Each module's MISO passes an SN74LVC1G125 enabled by its own chip select, then 22 Ω, so a deselected module never drives MISO. The card's share of the MISO path is about 6 ns (gate delay 1.0–4.5 ns, 22 Ω × about 25 pF, trace) of the motherboard's 45–60 ns round trip [E]; a chip-select change cannot overlap if the master leaves more than 5 ns between chip selects (disable at most 5.0 ns, enable at least 1.0 ns [D]). The Opus load is about 2.05 Mbit/s (16 × 128 kbit/s) plus framing, about 15–25 % of a 10–16 MHz link [E]. The ESP32-P4 slave clock-to-output time and its maximum slave clock were not found (K3, bench).
- **UART.** Pins 8 and 10 pass the same gates (at most 5 ns added) plus 22 Ω at the transmit output; the screen link runs at up to 4 Mbaud (250 ns per bit) [C].
- **ID EEPROM (R3).** AT24CS02 at 0x50 (0x58 for the ID page) on 3V3_SLOT. The card has no I²C pull-ups (the motherboard has them). WP is held high by 10 kΩ (R512), so the EEPROM is protected; JP501 is a bare two-pad footprint, shorted with tweezers only while the record is written [D, order notes]. The paste layer opens its two pads too (@sec-assembly).
- **INT_N.** The open-drain driver Q502 and its pull-down R517 are not fitted; the firmware polls (TP step T6.6).

### USB service port, DSI and the stack-up {#sec-usb}

- **Hub.** The CH334F (U402) runs in its 3.3 V mode from HUB_3V3 (TLV75733P U403 on 5V_OR, 3.267–3.333 V [D]). Its 12 MHz crystal (YXC X322512MMB4SI, load 10 pF) needs no load capacitors. The OVCUR# input has a 10 kΩ pull-up (R403, review EN-01). The upstream port from J401 passes a TPD4E05U06 ESD array (U401); J401 has 5.1 kΩ CC pull-downs. The module ports have 22 Ω in series (R203/R204, R303/R304).
- **Stack-up.** JLC06161H-3313, 6 layers, 1.6 mm, 1 oz outer and 0.5 oz inner copper [D, JLCPCB]. L1 signals and parts; L2 solid ground; L3 signals (DSI, USB); L4 solid ground (plus AUX1 and CE1, @tab-layout); L5 power pours (5V_OR, VMOD1, VMOD2) with a ground fill; L6 slow signals and power. Fast nets stay off L6 [D, decision S7]. Heat: the 2 oz of inner copper in total (1.5 oz of it in solid ground) puts the board between the two modelled 4-layer cases, module case about 69–71 °C [E]; accepted without a thermal re-run, bench check T8.1 (N3).

Table: Impedance-controlled widths (P4SC-LAY-001) {#tab-imp}

| Pair | Layer | Width / gap | Impedance | Source |
|---|---|---|---|---|
| DSI, 100 Ω differential | L3 | 0.127 / 0.295 mm | 99.6 Ω [C] | field solver calibrated on the manufacturer's calculator for this stack-up, within 1–2.6 %; 0.127 mm is the smallest width the EasyEDA pair rule accepts |
| USB, 90 Ω differential | L1 | 0.174 / 0.312 mm | 90.0 Ω [C] | as above |
| USB, 90 Ω differential | L3 | 0.153 / 0.247 mm | 90.6 Ω [C] | as above |

The manufacturer fine-tuned the DSI and USB pair widths for its own process; the centre lines did not move. Its production file was checked on 17 Dec 2026: every pair stays within ±10 % of its target by calculation [C]. Nothing is measured on a board yet. The published Gerber files keep the design widths, so ask your manufacturer for the adjusted widths.

Table: Pair widths before and after the manufacturer's adjustment {#tab-pairs-made}

| Pair | Layer | Design width / gap | Adjusted width / gap | Impedance after adjustment |
|---|---|---|---|---|
| DSI, 100 Ω | L1 (escapes) | 0.168 / 0.332 mm, 92.6 Ω | 0.138 / 0.361 mm | 97–101 Ω [C] |
| DSI, 100 Ω | L3 | 0.127 / 0.295 mm, 99.6 Ω | 0.125 / 0.297 mm | 96–100 Ω [C] |
| USB, 90 Ω | L1 | 0.174 / 0.312 mm, 90.0 Ω | 0.170 / 0.315 mm | 88–91 Ω [C] |
| USB, 90 Ω | L3 | 0.153 / 0.247 mm, 90.6 Ω | 0.150 / 0.250 mm; about 9 mm of USB_DP/USB_DN stays at 0.153 mm | 87–95 Ω [C] |

The ranges are calculated for two etching cases [C]. They leave out the solver's own error of 1–2.6 %; even with it, every pair stays within ±10 % of its target.

- **Pair lengths (P4SC-CHK-009).** Each DSI line is 69.71–70.15 mm long; P and N of each pair are equal within 0.001 mm; 55.5–62.0 mm of each line runs on L3 at the controlled width [C]. The upstream USB pair is 37.2 mm (P and N 0.017 mm apart), the module 1 pair 98.6 mm and the module 2 pair 48.6 mm end to end, both with 0.000 mm skew [C]. The independent review found all USB, DSI and bit-clock nets at least 1.0 mm from the board edge except at the connectors.
- **Ground under the pairs.** L3 lies between two solid ground planes (L2, L4), so a pair on L3 has a continuous reference; the 16 nets that cross the AUX1/CE1 slot in L4 are all slow (no DSI, USB or clock) [C, order notes].

### Screen variant power {#sec-screen}

- **Panel switch.** TPS2553 (U601) with RILIM 18.0 kΩ (0603, 1 %): limit 1.318–1.540 A [C, S4]. Its input has 2 × 47 µF plus 100 nF (C601–C603). Module 1 drives its enable (PNL_EN, 100 kΩ pull-down, so the panel is off at power-up) and reads its fault output (PNL_FLT_N, 10 kΩ pull-up).
- **P7 from the Power Board** [D]: limit 1.91–2.58 A; fast trip at 3 × the limit within 500 ns; timer 1.02–3.51 ms; thermal retry 110 ms; OVLO 5.64–5.86 V; firmware off switch KILL7 and fault flag FLT7, which switch the whole P7 port including the motherboard's expansion feed.
- **Panel 3.3 V.** The panel LDO (U602) is fed from the switched panel 5 V, so “panel off until go” switches the panel's 3.3 V too. A mirrored ribbon that shorts 3.3 V to ground is handled by the LDO's foldback (755 mA typical) and thermal shutdown; firmware sees the touch I²C fail and turns the switch off [D, TI].
- **Touch and infrared.** The touch I²C has 2.2 kΩ pull-ups to the panel 3.3 V and a TPD4E05U06 ESD array (U603) with the infrared line. The infrared receiver is fed from VMOD1 through 100 Ω (R607), which limits a lead short to at most 36 mA (3.489 V / 99 Ω) [C]. R607 is a 0402 part rated 1/16 W [D, resistor series]; a shorted lead puts 0.123 W into it (3.489² / 99 Ω) [C], about twice its rating. **Decision (technical lead, 14 Dec 2026):** the bench short of TP T4.9 lasts at most 1 s; the next board version uses a larger package or a higher value.
- **Panel 5 V via.** The panel current leaves U601 on L1 and changes to L6 through one 0.30/0.60 mm via at (29.44, 80.18) on its way to J602 [C, copper export: net PANEL_5V has 6 vias; the five 0.20/0.45 mm vias, two of them in U602's pads at (34.05, 78.4) and (35.95, 78.4), carry only the panel LDO's current of at most 0.1 A]. The order notes named the 0.20 mm via at (34.05, 78.4) as the panel's layer change; revision 1.0 of this report repeated that. A 0.30 mm via carries about 1.3 A at +10 K [E: the order notes' 1 A for a 0.20 mm via, scaled to the larger barrel], which covers the uncapped 1.25 A on paper. **Decision (technical lead, 13 Dec 2026, P4):** the backlight cap stays, resting on the panel's MX1.25 power contact (about 1 A per contact [E, distributor data]) and the panel temperature; the next board version keeps at least 2 vias on the panel 5 V. Bench: the via row of TP stage 6.

### Simulations {#sec-sim}

Python models of the power path, with the part tolerances at every corner; scripts and outputs are kept with the design (P4SC-SIM-001).

Table: Simulations S1–S4 {#tab-sim}

| ID | Scenario | As first drawn | Change adopted | With the change | Bench |
|---|---|---|---|---|---|
| S1 | Power-up stagger and pre-go current, encoder (corners plus 200,000 Monte Carlo runs) | **PASS**: stagger 343–3591 ms (Monte Carlo minimum 417 ms); steady pre-go at most 0.33 A; surges shorter than 1 ms, typical 0.18–0.27 A, worst corner 0.48 A, inside the 0.7 A peak budget | none | – | T5.6, T5.7, T7.2 |
| S2 | Slot 5 V dips against the TPS3700 and TPS3839 (6 corners × 1254 dips) | **FAIL**: CHIP_PU pulses of 40 µs to 1 ms (shorter than tRST) for dips of about 0.8–2 V and 0.1–1 ms; 212–383 failing dips per corner; a possible dip through the LM66100 body diode [E] | TPS3700 output moved to the supervisor's supply node: 1 kΩ, 10 nF and 4.7 kΩ (all Basic, already on the BOM) | **PASS**: 0 failing dips in 6 corners; CHIP_PU low at most 0.4 V; reset about 25 µs later on a sudden loss, VMOD at least 3.10 V then | T3.4–T3.7 |
| S3 | Bench USB-C hot-plug ringing (864 runs) | **FAIL**: up to 7.45 V at the LM66100 input and 7.38 V on 5V_OR (6.0 V absolute maximum) | 2 × 0.1 Ω in series with VBUS and 47 µF, 10 V on the LM66100 input | **PASS**: at most 5.69 V and 5.54 V; drop on a weak bench port 66–106 mV | T3.1, T3.2, T2.7 |
| S4 | Panel short against P7's fast trip | **FAIL**: the P7 lead rings with the small switch input capacitance, P7 sees 6.6–8.9 A and trips (taking the motherboard's expansion feed with it); a steady short at the old 15.0 kΩ limit plus the 0.25 A expansion feed reaches 2.08 A, above P7's 1.91 A | 2 × 47 µF, 10 V at the TPS2553 input; RILIM 15.0 kΩ to 18.0 kΩ | **PASS**: P7 at most 5.5 A on every short (trip at 5.73 A); steady 1.79 A, below 1.91 A; live plug-in overshoot at most 7 % | T4.2–T4.5 |

**What the simulations assume.** The S3 and S4 margins assume 15–20 µF effective per 47 µF, 10 V part at 5 V [E]; the DC-bias curve was not read (OPEN, bench T2.7). If it is lower, a second capacitor on VBUS_F would help, but v1.0.0-rc.1 has no pad for it (next-revision item 6). The body-diode dip of S2 is an estimate and is settled on the bench (T3.5). **Not simulated**: the buck control loop (v1.0.0-rc.1 has no injection point), the load step, the input filter against the buck input impedance, the button and logic timing beyond N4, and the unpowered-neighbour cases (pre-layout gates D3 and D5–D7: NOT RUN; D4 closed by a static check, @sec-prelayout; the Hub driving an unpowered module 2 is N5). The buck output network (2 × 10 µF plus 100 nF at the buck, plus about 40 µF on the module [E]) is inside TI's checked table; the load step is a bench gate (T2.3).

Table: Margins below 10 % and their bench test {#tab-margins}

| Item | Margin | Bench step |
|---|---|---|
| C1 VMOD floor | 4 mV (0.1 %) | T2.3 |
| C1 VMOD top in power-save mode | 19 mV over the 3.47 V window (accepted, P2); 111 mV under 3.6 V | T1.2, T2.2 |
| C2 rising brown-out trip against 4.40 V | 3.6 % | T2.1, T3.2 |
| C3 inductor in a hard short | 1 % (fault only) | T2.5 |
| C9 pre-go current; peak | 6 %; 0 % | T7.1, T7.3 |
| C10 6 V parts at the 5.96 V fault | 1–2 % (waived) | T3.3 |
| S3 LM66100 input; 5V_OR against the trip | 5 %; 4 % | T3.1, T3.2 |
| S4 P7 peak; P7 steady | 4 %; 6 % | T4.3, T4.4 |
| Panel need 1.25 A against the 1.318 A switch minimum | 5.6 % | T4.2, T4.6 |

### Pre-layout checks {#sec-prelayout}

The pre-layout gate (P4SC-CHK-001, 11 Dec 2026) had 32 PASS, 0 FAIL, 26 OPEN or NOT RUN and 2 not applicable rows; no check failed. How its open questions ended:

- **Test points** (none in the netlist): 15 bare test pads TP1–TP15 were added in the layout, with no BOM line (S5, review EN-P1).
- **FFC contact side** (EN-03, K8): not an order blocker; checked on the bench with both cable types before any panel power (TP step T0.5).
- **DC bias of the 47 µF parts**: OPEN, bench T2.7. **No pad for a second 47 µF on VBUS_F**: not added; next revision.
- **Slot header and the module stencil**: J501 sits 6.16 mm from the U201 land against a 6.5 mm stencil ring. Revision 1.0 planned a hand stencil trimmed to at most 6 mm; under decision P1 the modules are fitted without new paste, so no hand stencil is used. The next board version keeps the 6.5 mm (@sec-nextrev).
- **Unpowered neighbours (D4).** The card's pull-ups into a switched-off Hub (card powered from the bench USB-C, or a slot powered while the Hub logic is not): the motherboard's S4 parts are Ioff types on the slot 3.3 V, so only µA-level leakage flows; harmless. Closed by the boards inspector's static check of 14 Dec 2026 [D]. The reverse case, the Hub driving the unpowered module 2, is N5.
- **ERC warnings** (5 attribute-match warnings): not explained in writing in the records read for this report (OPEN, cosmetic).
- **Firmware brief**: the rules are listed in @sec-reset; a separate firmware brief file was not found (OPEN).
- **Order-day items**: reflow ratings and stock, @sec-assembly.

### Layout and order-set verification {#sec-layout}

Table: Checks of the routed board {#tab-layout}

| Check | Result |
|---|---|
| Gerber net check (independent review) | 0 opens, 0 shorts on all 6 layers; 263 copper nets, 818 pads, 1691 plated-hole joins; AUX1 and CE1 closed on L4 [C] |
| Holes | 871 plated holes: 820 vias (340 of 0.20/0.45 mm, 480 of 0.30/0.60 mm) and 51 through-hole pins; no other-net copper within 0.20 mm of a via or 0.30 mm of a through-hole [C] |
| Via-in-pad (POFV) | 131 vias in or touching SMD pads, all on the pad's net; 93 of them have their drill inside a pad; aspect ratio 8:1; at least 0.45 mm from every plated or non-plated hole (minimum found 3.59 mm) [C] |
| Mask dams | 0 vias closer than 0.10 mm to a mask opening; 3 closer than 0.152 mm. Two ground vias were moved before the export (dam 0.084 and 0.090 mm, now 0.112 and 0.111 mm) [C] |
| Copper to the board edge | at least 0.300 mm [C] |
| Card guide strips (3 mm at both long edges, up to 84 mm height) | no via, track centre line or part pad inside them [C, copper export] |
| Power vias | 10 single 0.20/0.45 mm vias on power feeds below 1 A accepted (SLOT5V at most 0.7 A peak, USB 5 V at most 0.7 A, 3V3_SLOT below 0.1 A) [C]; the independent review counted 70 power islands on one via, all below 1 A, and passed them as listed; module rails have 4 paths at each buck output; the panel 5 V changes layer through a 0.30/0.60 mm via (@sec-screen) |
| AUX1 and CE1 on L4 | AUX1 31.4 mm, CE1 54.5 mm on L4; L4 ground still one piece of 585 mm² with 337 ground vias; stitching vias at most 9.1 mm apart along the slot; a ground via within 0.66–0.90 mm of each layer change, 1.20 mm at one CE1 via (slow line, accepted) [C] |
| Outline and silk | 65.0 × 100.0 mm; 0 text-on-text spots (40 before the clean-up); label ink lost to pads at most 31 % per label, legibility only [C] |
| rc1 set re-check | every Gerber layer pixel-identical to the inspected set except the silk text; drill files identical; PASS [C, P4SC-REV-005] |

### Assembly: placement, reflow and hand-fitting {#sec-assembly}

- **Placement.** 188 parts on the top side by JLCPCB Economic assembly. The 10 CPL rows without a BOM line are not placed on purpose; the manufacturer is told “do not place” for exactly these: Q502 and R517 (INT_N driver), C116 and C146 (third buck output capacitor), R206–R208 (spare module links), JP501 (write-protect footprint), U201 and U301 (consigned modules) [D, order notes; C, P4SC-CHK-008].
- **Reflow.** Economic assembly uses a fixed 255 ± 5 °C profile. The parts without a published 260 °C rating are on the order-day question list for the manufacturer: CH334F, the 12 MHz crystal, the tact switch, 1N4148W, 2N7002 and the JUSHUO FPC connector (its specification shows only a 260 ± 5 °C, 5 s solder-heat test). The answers are OPEN in this report. Photo confirmation and baking were not requested (project lead's default) [D, order notes].
- **Through-hole connectors.** J501, J601, J602 and J604 are in the BOM. If one is missing on delivery, the project lead fits it before the first power (TP stage 0).
- **Module lands.** The design intent was no factory paste on U201 and U301 [D, order notes], but the paste layer of the order files opens all 152 module pads (76 per module) [C, Gerber paste layer], and the assembly remark only says “do not place”. Version v1.0.0-rc.1 is kept as ordered, so the lands are expected to arrive tinned; anyone ordering this design should ask the manufacturer not to print paste on U201, U301 and JP501, and the next board version removes them from the paste layer. **Decision (technical lead, 13 Dec 2026, P1):** the modules are fitted without new paste. Bare lands: flux, then iron or hot air per the module maker's hand-soldering guidance. Tinned lands: wick each land flat first, flux, then the same method. Inspect for bridges and check VMOD and GND for shorts before power. Each module is soldered once. The module footprint is identical to the motherboard's P4-Core footprint on all 76 pads [D, parts and pins check].
- **JP501 paste.** The paste layer also opens both JP501 pads (two openings of 0.54 × 0.58 mm, 0.27 mm apart) [C, Gerber paste layer, checked by the boards inspector], so the write-protect jumper could arrive bridged, which would leave the ID EEPROM writable. Version v1.0.0-rc.1 is kept as ordered; TP T0.6 checks JP501 open with an ohmmeter, and a bridge is removed with wick before the ID record is written. The next board version removes JP501 from the paste layer.
- **Inspection without X-ray.** The test-pad field gives each module's rail, CHIP_PU, boot pin and UART; a module that boots, prints its ROM log, enters the ROM loader and enumerates on USB is soldered on those pads. The ground pads cannot be proven without X-ray; the heat run is the indirect check.
- **Silk.** 31 small passive labels are hidden; the assembly reference drawing of the order set shows every part [D, order notes].
- **Stock.** The TPS3839G33 has no second source in SOT-23-3; its stock and that of the INPAQ inductor and the JUSHUO connector were checked on order day [D, order notes].

### Component stress {#sec-stress}

Fault cases: slot 5 V steady up to 5.70 V (the Power Board's over-voltage trip) and 5.96 V for less than 105 µs; P7 up to 5.86 V (OVLO maximum); VMOD at most 3.489 V in power-save mode [D, Power Board; C, C1, P2].

Table: Voltage and current stress (C10) {#tab-stress}

| Part | Rating | Worst stress | Use | Result |
|---|---|---|---|---|
| TPS62825 input | 6.0 V absolute maximum (5.5 V recommended) [D] | 5.96 V peak, 5.70 V steady | 99 %, 95 % | waived (W1), same as the motherboard's VMOD |
| TLV75733P input, hub (slot side) / panel (P7 side) | 6.0 V absolute maximum [D] | 5.96 V / 5.86 V | 99 % / 98 % | waived (W1) |
| LM66100 input and output | 6.0 V absolute maximum [D] | 5.96 V | 99 % | waived (W1) |
| TPS2553 input | 7.0 V absolute maximum (6.5 V recommended) [D] | 5.86 V | 84 % | PASS |
| TPS3700 supply / sense input | 20 V / 7 V [D] | 5.96 V / 0.57 V | 30 % / 8 % | PASS |
| SN74LVC1G125 / 1G32 | 6.5 V [D] | 3.49 V supply; slot inputs at most 3.6 V | 55 % | PASS |
| CH334F (3.3 V mode) | 4.0 V absolute maximum [D] | 3.333 V | 83 % | PASS |
| TPD4E05U06 | 5.5 V working voltage [D] | at most 3.6 V | 65 % | PASS |
| Inductor (C3) | saturation 4.95 A [D] | 4.9 A in a hard short | 99 % | at the rating, fault only |
| TPS3839 output | 8 mA recommended [D] | 6.2 mA | 78 % | PASS |
| SN74LVC1G125 output (CHIP_PU pull-down) | ±50 mA [D] | 34 mA peak | 68 % | PASS |
| 1N4148W / 2N7002 | 100 V / 60 V [D] | at most 5.96 V | below 10 % | PASS |
| R607 (0402, infrared supply) | 1/16 W [D] | 0.123 W with the infrared lead shorted [C] | about 200 % | short at most 1 s on the bench (T4.9); larger in the next board version (14 Dec 2026) |
| JST XH contacts (P7 in, panel out) | 3 A [D] | at most 1.25 A | 42 % | PASS |
| FPC pin 1 (panel 3.3 V) | 0.5 A per contact [D] | at most 0.1 A (design load) | 20 % | PASS |
| Every fitted capacitor | 10–50 V [D] | worst voltage of its net, fault bounds included | at most 59 % | PASS (Annex B) |

### Reliability {#sec-rel}

Not applicable at this stage: no failure-rate prediction was made. Long-term stress is covered by the derating checks above.

## Found while writing this report {#sec-found}

N1–N3 come from the order files and the design notes, but were not found in the routing or review records. All three were decided by the technical lead of the Hub on 13 Dec 2026 (accepted for v1.0.0-rc.1, each with a bench check). N4 and N5 were found in the review of revision 1.1 (P4SC-REV-007) and decided on 14 Dec 2026.

**N1. Slot TDM and SPI lines are longer than the card's 60 mm rule (P4SC-CHK-009).** The rule for each motherboard-driven line is at most 60 mm, at most 20 pF and at most 2 inputs (R8; the same load figures apply to SCLK, MOSI and the chip selects, C8). The copper export of the rc1 board gives:

Table: Routed copper and load of the motherboard-driven slot lines {#tab-lengths}

| Net | J501 pin | Header to series resistor (mm) | Series resistor to the modules (mm) | Total (mm) | Vias | Load: trace plus 2 inputs of 2–5 pF and the resistor pad |
|---|---|---|---|---|---|---|
| TDMA_BCLK | 12 | 21.5 | 47.1 | 68.6 | 3 | 13.2–19.2 pF |
| TDMA_WS | 35 | 30.8 | 49.4 | 80.3 | 4 | 15.1–21.1 pF |
| TDMA_DOUT | 40 | 19.6 | 51.8 | 71.4 | 4 | 13.9–19.9 pF |
| TDMB_BCLK | 18 | 17.5 | 54.0 | 71.5 | 3 | 13.6–19.6 pF |
| TDMB_WS | 22 | 13.6 | 56.3 | 69.9 | 3 | 13.4–19.4 pF |
| TDMB_DOUT | 29 | 6.5 | 58.3 | 64.8 | 3 | 12.9–18.9 pF |
| SPI_SCLK | 23 | 28.1 | 60.7 | 88.8 | 4 | 16.1–22.1 pF |
| SPI_MOSI | 19 | 21.6 | 67.1 | 88.7 | 5 | 15.7–21.7 pF |
| CE1 | 26 | 22.9 | 111.8 | 134.7 | 10 | 21.6–27.6 pF |
| CE0 | 24 | 15.9 | 233.7 | 249.5 | 18 | 36.1–42.1 pF |

Lengths are the sum of all copper on each net, both modules' branches included [C]. The trace capacitance comes from the calibrated 6-layer field solver used for the impedance widths: 0.116 pF/mm on L1 and 0.134 pF/mm on L3 for the 0.15 mm tracks [C]; the inputs are 2–5 pF each and the resistor pad 0.5 pF (C8) [E]. The TDM lines sit at the 20 pF rule; SCLK, MOSI and CE1 slightly above it; **CE0 is about twice the rule.** CE0 needs only to join R509, the M1 module pad 13, R525 and the M1 MISO gate (all within x 32.5–54.9, y 10.8–36.3 mm), but the router took it round the module (233.7 mm on L1 and L3). Its 138 mm on L3 shares the DSI layer: no part of it runs parallel to a DSI line for more than 2.3 mm within 2 mm, and the closest approach is 0.43 mm at one point [C, copper export]. **Effect** [C/E]: each line sees the 100 Ω at the header plus the output resistance of the motherboard driver (about 35 Ω [E]); the 10–90 % edge is 2.2 × R × C. **TDM lines** (at most about 21 pF): edge about 6 ns against the 81 ns half period of the 6.144 MHz bit clock. **SPI_SCLK and SPI_MOSI** (about 22 pF): τ about 3 ns, edge about 7 ns against the 31 ns half period of a 16 MHz SPI clock. **CE0** (about 42 pF): edge about 13 ns; as a select line it has to settle only before the first clock edge, so it costs set-up time, not data. The SPI comparison was checked by the boards inspector. The expected risk is slower edges, not a logic error. On the motherboard each slot's chip selects are separate nets with their own buffers, so the loads of other slots do not add [D, motherboard design; confirmation by the motherboard design pending]. **Decision (13 Dec 2026):** accepted for v1.0.0-rc.1 as a known exception (CE0 about 36–42 pF against the 20 pF rule). Proof on the bench: TP steps T6.2 (0 CRC errors at 16 MHz) and T6.2b (edges at the far module). Next revision: a direct CE0 route of about 50 mm.

**N2. DSI escapes on layer 1.** Each DSI line runs 8.2–14.6 mm on L1 at 0.168 mm width with a 0.332 mm gap (the escapes at the module and at the connector) and the rest on L3 at the controlled 0.127/0.295 mm [C, copper export]. The same field solver gives **92.6 Ω** differential for the L1 escapes, 7.4 % under 100 Ω and inside the ±10 % class [C]; the widths were also given to the manufacturer in the PCB remark for confirmation. The manufacturer adjusted these escapes to 0.138 mm with a 0.361 mm gap, which gives 97–101 Ω [C]; the 92.6 Ω applies to the design files only. **Decision (13 Dec 2026):** accepted. Bench: TP step T4.10 (stable picture) and risk K9.

**N3. The module temperature estimate was made for 1 oz inner copper (decided).** The thermal model gave the module case about 69 °C (encoder) with 1 oz inner copper and about 71 °C with 0.5 oz, and stated that 1 oz is needed; the screen variant runs about 1 K warmer [E, thermal model, 4-layer board]. The board was ordered as 6 layers with 0.5 oz inner copper. **Decision (technical lead, 13 Dec 2026): accepted as ordered, no thermal re-run.** The 6-layer board has 2 oz of inner copper in total (L2–L5 at 0.5 oz each), 1.5 oz of it in solid ground (L2, L4 and the L5 fill), so it sits between the two modelled 4-layer cases: about 69–71 °C [E]; the sensitivity is about 2 K, and the margin to an assumed 85 °C rating about 14–16 K. The bench thermocouple step T8.1 checks it. 1 oz inner copper is a candidate for the next board version only if the bench value comes within 10 K of the module rating.

**N4. Supervisor supply sag while a reset is held (found in the review of revision 1.1).** The circuit per module [D, netlist]: VMOD1 → R114 1 kΩ → SUP1_VDD (C117 10 nF; R119 4.7 kΩ from the brown-out output BO1_OUT) → U112 TPS3839G33, whose push-pull output drives CHIP_PU1 through R115 (C118 10 nF on CHIP_PU1). The buttons and the recovery switch pull CHIP_PU1 low through R522 100 Ω. Module 2 is the same (R144, C147, R149, U142, R145, C148, R542). The supervisor's thresholds are VIT− 3.003 / 3.08 / 3.126 V (minimum / typical / maximum), its detection delay 20 µs typical with no maximum, and its reset time 120–350 ms [D, TPS3839].

- **With R115 = 10 kΩ, as ordered.** While a reset is held, the supervisor's output sources about 0.30 mA into CHIP_PU, and the 1 kΩ drops SUP1_VDD to 0.910 × VMOD: 3.034 / 3.086 / 3.138 / 3.175 V at VMOD 3.334 / 3.392 / 3.449 / 3.489 V [C]. That is inside the threshold window, so a supervisor can trip during a long press and stretch the reset by up to its reset time after the release.
- **When the supervisor's output goes high again** (after a trip, or at power-up) it charges C118 from 0 V through R115, and SUP1_VDD dips: at VMOD 3.334 V it reaches 3.093 V and stays below a 3.126 V part for about 37 µs, longer than the 20 µs typical detection delay [C, transient model; re-run for this report: 3.092 V, 38 µs]. At that corner a reset loop was possible (release, dip, trip, 120–350 ms reset, release again). At VMOD 3.392 V and above the dip stays above 3.126 V [C].
- **With R115 = 100 kΩ.** The sag is 33 mV: SUP1_VDD at least 3.301 V while a reset is held and at least 3.303 V at the release, about 175 mV above the highest threshold [C]. CHIP_PU then rises with τ = 1 ms (100 kΩ × 10 nF) and reaches 75 % of VMOD about 1.4 ms after the release [C].
- **Alternative rejected:** R114 at 100 Ω would shrink the sag, but the brown-out divider (R114 with R119 4.7 kΩ) would then hold SUP1_VDD at 4.7 / 4.8 × 3.334 V = 3.27 V, above 3.126 V, so a 5 V brown-out would no longer reset the module [C].
- **Origin.** The S2 change added R114; its effect on the supervisor's output load was not checked then.

**Decision:** Version v1.0.0-rc.1 is kept as ordered with R115 and R145 at 10 kΩ (decision of the project lead, 14 Dec 2026); the change to 100 kΩ recommended by the technical lead is a rework option on the bench and a change for the next board version. The brown-out path stays as it is (R114 at 100 Ω would stop the brown-out reset). 100 kΩ is an exception to the 10 kΩ pull-up rule for carrier boards; the supervisor still drives CHIP_PU. Bench: TP T0.7 (value), T5.4, T5.2 and T5.6a (as ordered: no repeated reset; after a rework: SUP_VDD at least 3.25 V while a reset is held, CHIP_PU up within about 5 ms of the release). A module that keeps resetting: R115 or R145 → 100 kΩ (LCSC C25741) and repeat.

**N5. Module 2's inputs can be driven before module 2 is powered (found in the review of revision 1.1).** The six TDM lines and SPI_SCLK and SPI_MOSI reach both modules, and CE1 reaches module 2 (U301 pad 13), through 100 Ω only, with 100 kΩ pull-downs and no Ioff gate [D, netlist: R501–R508, R510]. VMOD2 is off for the 0.59–3.36 s enable delay of module 2 (C4) and is held low by the TPS62825's active discharge (75–400 mA while EN is low and the input is present [D, TPS62825]). A line driven high in that window pushes about 25 mA into U301's input clamps [C: (3.3 V − about 0.7 V) / 100 Ω]. **Decision (technical lead, 14 Dec 2026):** the motherboard keeps CARD_DIS_S4 high for at least 4 s after slot power good [D, motherboard decision log of 14 Dec 2026]; its S4 drivers are LVC244 buffers enabled by that line, so they stay high-impedance [D, boards inspector]. Bench: TP T11.3. Next board version: gate module 2's slot inputs and add a hardware “ready” line on INT_N.

## Review findings and decisions {#sec-decisions}

Table: Findings and decisions (made by the project lead, or by the AI-assisted technical lead of the Hub acting for him; see CONTRIBUTORS) {#tab-decisions}

| ID (severity) | Finding | Decision | Re-check |
|---|---|---|---|
| EN-01 (3, schematic review, 10 Dec) | CH334F over-current input needs a pull-up | R403 10 kΩ added | netlist 127 of 127 [C] |
| EN-02 (3) | Module 2 starts up to 3.71 s after power | Firmware waits at least 4 s, then polls | bench T5.6 |
| EN-03 (3) | FFC contact side and pin 1 at the panel not proven | Not an order blocker; both cable types bought; bench T0.5 before any panel power; the next board version mirrors J603 if needed | bench |
| EN-04 (3) | Flash paths, brown-out, module 2 delay and panel limit not documented | Written into the card test plan (now INC-P4-TP) | not needed |
| EN-P1 (11 Dec) | No test pads; modules fitted by hand without X-ray | 15 bare test pads TP1–TP15 (S5) | Gerber |
| Parts and pins check (11 Dec) | Every part value and pin against its datasheet | PASS; module footprint identical to the motherboard's on all 76 pads; capacitors at least 2 × the 5 V working voltage | not needed |
| E1 (routing review) | AUX1 has no series resistor | Accepted exception: AUX1 drives only Ioff inputs and a MOSFET gate; pull-up back-feed at most 0.33 mA | closed in the rc1 review |
| E2 (routing review) | USB-C J401 pads showed a hole field | Land checked against the HRO drawing: plain SMD pads; the field is a library artefact that is not drilled | Gerber: no such holes |
| E3 (routing review) | Via-in-pad list incomplete | Completed: 131 rows | closed |
| E4 (3) | Some nets have automatic names in the flying-probe file | Connectivity correct; name every net in the next board version | open (cosmetic) |
| E5 (routing review) | Ground pour 0.275 mm from the outline | Pour inset changed; copper now at least 0.300 mm from the edge | closed |
| N1 (2, order-set review, 13 Dec) | 8 placeable parts off the BOM but not listed as not fitted | Not-fitted list with reasons added to the order notes; “do not place” for exactly those | closed in the re-check |
| N2 (3) | BOM line for C1525 (100 nF) has an empty manufacturer part field | Cosmetic: the manufacturer matches by its own part code; fill it in the next board version | open (cosmetic) |
| S1 (3) | Silk labels overlap and lose ink to pads | 86 labels moved, 31 passive labels hidden, assembly reference drawing added | 0 text-on-text; closed |
| Mask dams (own check before export) | Two ground vias 0.084/0.090 mm from other-net pads | Moved by 0.02–0.03 mm (0.112/0.111 mm) | DRC and read-back |
| DRC classes (12 Dec) | Hole-to-track below 0.30 mm on the small vias | Rule 0.25 mm for the 0.20/0.45 via class only | 14 items, at least 0.275 mm |
| Power tracks across the header keep-out (12 Dec) | VMOD1, USB 5 V, UART, 3V3_SLOT and SLOT5V cross the J501 channel keep-out | Accepted for v1.0.0-rc.1; route around in the next board version | not needed |
| Single power vias (12 Dec) | Power feeds on one via | 8 second vias added, 3 vias enlarged (one of them the panel 5 V via at (29.44, 80.18)); 10 single vias below 1 A accepted | route check |
| INT_N (13 Dec) | Interrupt driver not needed by the firmware | Q502 and R517 not fitted; firmware polls | bench T6.6 |
| Third buck output capacitor | 2 × 10 µF plus 100 nF is inside TI's table | C116, C146 not fitted | bench T2.3 |
| Inductor | INPAQ part at its saturation current in a hard short | INPAQ fitted; TDK TFM252012ALMA-R47MTAA (5.8 A) is the fallback | bench T2.5 |
| N1, N2 of this report | @sec-found | Accepted for v1.0.0-rc.1 by the technical lead, 13 Dec 2026: CE0 as a known exception (about 36–42 pF against the 20 pF rule); DSI L1 escapes at 92.6 Ω in the design files (97–101 Ω after the manufacturer's adjustment, @tab-pairs-made) | bench T6.2, T6.2b, T6.3, T4.10 |
| N3 of this report | Thermal estimate made for 1 oz inner copper; board ordered with 0.5 oz | Accepted as ordered, no thermal re-run (technical lead, 13 Dec 2026); 1 oz inner copper in the next board version only if the bench comes within 10 K of the rating | bench T8.1 |
| P1 (review of r1.0, 13 Dec) | The paste layer opens all 152 module pads; the order intent was no paste | Version v1.0.0-rc.1 kept as ordered: the lands are expected tinned. Fitting without new paste: flux, iron or hot air; tinned lands wicked flat first; inspect and check for shorts before power | TP T0.6, H.2, H.3, H.5 |
| P2 | VMOD up to 3.489 V in power-save mode, 19 mV over the 3.47 V window | Limit 3.334–3.489 V for every reading, with or without modules; accepted for v1.0.0-rc.1 (ESP32-P4 supply 3.0–3.6 V [D]) | TP T1.2, T2.2, P4 |
| P3 | The ideal-diode pair selects the higher supply, not the slot | Accepted for the bench-only port; do not connect J401 to a PC while the card is in a powered Hub; next board version: priority power mux (TPS2116) | TP safety rules |
| P4 | The panel current changes layer through the 0.30/0.60 mm via at (29.44, 80.18), not the 0.20 mm via at (34.05, 78.4) | Infrared check moved to that via; the backlight cap rests on the panel's MX1.25 contact (about 1 A) and the panel temperature; the next board version keeps at least 2 vias | TP stage 6, via row |
| P5 | The slot UART reaches GPIO38 of the selected module during reset | Harmless because GPIO36 is pulled up on the module (D2); recorded as a module-revision dependency in the slot standard's next-revision list | TP T5.9 |
| P6 | The 0.5 A bench limit was only 4 % above the 0.48 A worst surge | Bench current limit with modules 0.6 A | TP rules, stage 3 |
| N4 (review of r1.1, 14 Dec) | With a reset held, the 10 kΩ from the supervisor output to CHIP_PU pulls the supervisor's supply into its threshold window; a reset loop was possible at VMOD 3.334 V | Version v1.0.0-rc.1 kept as ordered at 10 kΩ (project lead); bench check on every card; rework R115/R145 to 100 kΩ (C25741) if a module keeps resetting; next board version: 100 kΩ; brown-out path unchanged | TP T0.7, T5.4, T5.2, T5.6a |
| N5 | The Hub's TDM, SPI and CE1 lines can drive module 2 through 100 Ω while VMOD2 is off (about 25 mA per line) | The motherboard keeps CARD_DIS_S4 high for at least 4 s after slot power good; the next board version gates module 2's inputs and adds a hardware ready line | TP T11.3 |
| R607 | 0402, 1/16 W; a shorted infrared lead gives 0.123 W | Bench short at most 1 s; next board version: larger package or higher value | TP T4.9 |
| JP501 paste | The paste layer opens JP501's pads as well as the module lands | Version v1.0.0-rc.1 kept as ordered; JP501 checked open on the bench, a bridge removed with wick; the next board version removes it from the paste layer | TP T0.6 |
| Pull-up back-feed (D4) | Card pull-ups into a switched-off Hub | Harmless: the motherboard's S4 parts are Ioff types on the slot 3.3 V, µA-level leakage (boards inspector); D4 closed | not needed |
| Touch I²C firmware | Module 1 could feed the switched-off panel 3.3 V through the touch pull-ups | Open-drain, no internal pull-ups, touch start only after PNL_EN is high | TP T4.11 |

## Results against the card requirements {#sec-results}

Table: Card requirements and how the design meets them {#tab-results}

| Requirement | Design result | Status |
|---|---|---|
| R1 modules | ESP32-P4-Core-32MB on the motherboard's footprint; chip revision checked at fitting | PASS on paper; bench H.1, T5.8 |
| R2 carrier rules | CHIP_PU driven by the supervisor in every state, through 10 kΩ as ordered (100 kΩ after the N4 rework and in the next board version: an exception to the 10 kΩ rule); module footprint as on the motherboard | PASS on paper (independent schematic and pin review); N4 is a v1.0.0-rc.1 limitation with a bench check, T0.7, T5.4 |
| R3 ID EEPROM | AT24CS02 at 0x50 on 3V3_SLOT; protected by default; tweezers-only write | PASS on paper; bench T6.1 |
| R4 pre-go current | 0.23–0.33 A [E] against 0.35 A | PASS on paper, 6 %; bench T7.1 |
| R5 recovery | AUX1 switch with 1G125/1G32 gates; the slot UART reaches GPIO38 during reset, and the boot mode is protected by the module's GPIO36 pull-up (D2, P5) | PASS on paper; bench T5.2–T5.9 |
| R6 bench USB-C | two ideal diodes, the higher supply feeds the card (P3); the bench 5 V never reaches the slot pins; reverse leakage at most 2.7 µA [D] | PASS on paper; bench T1.4, T5.1 |
| R7 unused pins | 9 unused pins isolated (independent check); PRES_N to ground | PASS [C] |
| R8 TDM | both modules, 100 Ω at the header; routed copper 65–80 mm per line | 60 mm rule exceeded; accepted for v1.0.0-rc.1 (N1); bench check pending (T6.3) |
| R9 SPI | CE0/CE1, MISO gated per module; routed copper 89–250 mm | PASS on paper for the logic; length accepted for v1.0.0-rc.1 (N1); bench check pending (T6.2, T6.2b) |
| R12, R13a DSI and touch | L3 pairs 99.6 Ω; touch I²C on the FFC with its own 3.3 V | PASS on paper; L1 escapes at 92.6 Ω in the design files accepted (N2), 97–101 Ω after the manufacturer's adjustment; bench check pending (T4.10) |
| R14a panel power | TPS2553, off until the go; P7 separate from the slot 5 V | PASS on paper; bench T4.1–T4.8 |
| R13 supplies | one TPS62825 and one supervisor per module; RC delay for module 2; 24.4 µF on the slot 5 V | PASS [C] |
| R14 current | about 0.7 A peak against the 0.7 A target | PASS on paper, 0 % margin; bench T7.3 |
| R17 outline | 65.0 × 100.0 × 1.6 mm; top-side assembly; 6 layers instead of 4 (decision 6L) | PASS with the recorded change |
| R18 heat | module case about 69–71 °C (encoder), screen variant about 1 K warmer [E]; module rating not stated | OPEN (K6); 0.5 oz inner copper accepted (N3); bench T8.1 |
| R19 guide strips | no via, track centre line or part pad in the strips | PASS [C] |
| R20 build | ENIG; controlled impedance; copper at least 0.300 mm from the edge. Changed by decision: Economic assembly (D7) and 0.20 mm vias with via-in-pad (VIP) | PASS with the recorded changes |
| R21 slot pins | 40 of 40 against slot standard v0.8; J501 pin nets confirmed by the independent review | PASS [C] |

## Open items and bench gates {#sec-open}

Table: What only hardware, the manufacturer or a test lab can settle (set-ups and pass limits in INC-P4-TP) {#tab-open}

| Item | Question | Why the files cannot settle it |
|---|---|---|
| G-RAIL, G-STEP | VMOD 3.334–3.489 V (power-save rise included); above 3.141 V in a 0.45 A step | 4 mV floor margin; the power-save rise is not specified by TI; no loop model |
| G-SHORT | Inductor at most 4.95 A in a hard short | Saturation is soft; at the rating on paper |
| G-EN, EN-02 | One clean enable rise; module 2 released 0.70–3.71 s after power | Slow RC edge through a threshold with hysteresis; no slew rule from TI |
| G-SUP (N4) | As ordered (10 kΩ): no reset loop at power-up or after a held reset; after a 100 kΩ rework: supervisor supply at least 3.25 V while a reset is held | The loop depends on the actual VMOD and threshold of each card; the supervisor's detection delay has no maximum |
| G-M2IN (N5) | No Hub drive into module 2 before it is powered | Depends on the motherboard firmware rule |
| G-DIP, G-BROWNOUT | No CHIP_PU pulse shorter than 1 ms on any dip; trips inside 3.847–4.242 V | Ideal-diode body-diode dips are an estimate |
| G-HOTPLUG | VBUS_F at most 5.69 V; 47 µF parts at least 15 µF at 5 V | DC-bias curve not read; cable behaviour |
| G-OV | 6 V parts survive the 5.96 V / 5.70 V fault | Waived on paper |
| G-FIT, K7 | Hand-fitted modules; chip v3.1 or later boots at 400 MHz | No X-ray; first run of revision-3 silicon on this card |
| G-MUX | Each module flashes from the slot; 2N7002 at 3.4 V gate drive | The transistor's on-resistance is not given at 3.4 V |
| G-SPI, K3 | 0 CRC errors at 10 and 16 MHz | ESP32-P4 slave timing not found; routed lengths (N1) |
| G-TDM, K2 | 8 × 16 at 6.144 MHz bit-exact; higher formats | ESP32-P4 slave clock limit about 7.8–10 MHz [E]; routed lengths (N1) |
| G-POWER, K4, K5 | Pre-go at most 0.35 A; peak at most 0.7 A; measured values in the ID record | No measured module current |
| G-HEAT, K6 | Module case at most the rating minus 10 K (75 °C if 85 °C applies), read at 30 and 60 min of a 1 h run at full encode load, corrected to a 35 °C room | Module rating not stated; the 6-layer board is bracketed by the model, not modelled (N3, accepted) |
| G-FFC, K8 | Cable pin 1 to panel pin 1 | Depends on the real cable and panel |
| G-DSI, K9 | Stable picture; touch | DSI route past the module 2 site; L1 escapes (N2) |
| G-PANEL | Switch limit 1.318–1.540 A; no P7 trip; panel at most 1.25 A | Real panel current and switch peak |
| G-VIA | Panel 5 V via at (29.44, 80.18) at most +10 K at the backlight cap | Single via; estimate only |
| Module lands (P1) | Tinned on delivery (expected) | The paste layer opens the module pads; v1.0.0-rc.1 is kept as ordered |
| Manufacturer | Impedance widths within ±10 %; stencil without the U201/U301 pads (P1); reflow answers for the 6 parts without a 260 °C rating | Production-file step and order-day answers |
| K1 | Module supply for 3 or 4 modules per Hub | Checked by the project lead with the module maker |
| EMC, ESD, safety (not a bench gate) | Conformity of the complete Hub | Needs a test lab |

## Lessons for the next revision {#sec-nextrev}

None of these blocks the v1.0.0-rc.1 order. They come from the next-revision list (P4SC-NR-001); “after bench” means the v1.0.0-rc.1 bench result decides.

- **Silk and documentation:** re-place the dense designators (or use a fabrication drawing); label the test pads, bring TP2 back into the field and add pads for HUB_3V3, PANEL_3V3, 5V_OR and VBUS_F; name every net; fill the C1525 manufacturer field.
- **Power and protection:** a priority power mux (TPS2116) on the two 5 V inputs (P3); a not-fitted pad for a second 47 µF on VBUS_F; at least 2 vias of 0.30/0.60 mm on the panel 5 V; second vias on the other single power vias; a not-fitted 10 Ω in each buck's feedback top for loop measurement; places for an RC snubber on the switch nodes and a ferrite on the panel 5 V if the near-field scan asks for them; after bench: a higher-saturation inductor or a re-tuned set-point if a margin measures tight, and the TPS25530 if the panel draws more than about 1.25 A.
- **Layout and manufacturing:** place to the default spacing so the DRC is clean without accepted classes; use 0.25/0.30 mm drills where there is room and keep 0.20 mm only for via-in-pad; leave a routing channel on a signal layer instead of routing AUX1 and CE1 in the L4 ground; route power around the header keep-out; keep the module land at least 6.5 mm from J501 so the stencil fits; take the module pads and JP501's pads out of the paste layer, so the files match the hand-fitting intent (P1); set the pour-to-edge clearance at the start.
- **After bench:** mirror the J603 pin order if the real cable needs it (EN-03); fit the INT_N driver only if the firmware wants it; add a series resistor on AUX1 only if a test shows a problem; add copper or thermal vias under the modules if the case exceeds 75 °C.
- **From this report:** a direct CE0 route of about 50 mm, and shorter slot routes or an agreed rule (N1); DSI escape widths in the impedance table (N2); 1 oz inner copper only if the bench module temperature comes within 10 K of the rating (N3).
- **From the review of revision 1.1 (14 Dec 2026):** R115/R145 at 100 kΩ in the schematic and BOM (N4); gate module 2's slot inputs, so that nothing drives them before VMOD2 is up, and fit Q502, R517 and R206 (1 kΩ) so the card can signal “ready” on INT_N (N5); R607 in a larger package or with a higher value; module lands and JP501 out of the paste layer.

## Limits of this evidence {#sec-limits}

- No measurement exists. Every current, temperature, transient and margin is a design value until the bench gates pass.
- The module currents are estimates; no measured P4-Core current exists (K5). The pre-go margin is 6 % and the peak margin 0 % on paper.
- The module temperature rating is not stated by Waveshare (K6). The module temperature of the 6-layer board with 0.5 oz inner copper is bracketed by two 4-layer model cases, not modelled itself (N3, accepted with a bench check).
- The S3 and S4 margins depend on the effective capacitance of the 47 µF, 10 V parts at 5 V, which was estimated, not read from a curve.
- The impedance widths come from a field solver calibrated on the manufacturer's calculator; the manufacturer adjusted the widths slightly, and its production file was checked on 17 Dec 2026 (@tab-pairs-made); no impedance is measured yet. The DSI escapes on L1 come out at 92.6 Ω (N2) and were given to the manufacturer in the PCB remark.
- The slot line lengths exceed the card rule (N1). The design estimate C8 used 4-layer values; the routed check N1 uses the 6-layer field solver.
- VMOD can read up to 3.489 V in power-save mode, 19 mV above the motherboard's module-rail window; accepted for v1.0.0-rc.1 (P2). The size of the power-save rise is a design-note value, not a TI specification.
- The module lands may arrive tinned (P1) until the manufacturer confirms the stencil.
- The bench USB-C port presents more than USB 2.0's 10 µF attach limit; it is a bench port only.
- Six parts have no published 260 °C reflow rating; the manufacturer's answers are not part of this report.
- The 6 V parts (bucks, LDOs, ideal diodes) run at 98–99 % of their absolute maximum in the slot fault case; this rests on the Power Board's bound of less than 105 µs at 5.96 V.
- No EMC, ESD or safety test exists; they are done on the complete Hub with a test lab. The card has no radio.
- These documents were written from the design records by the design team with AI assistance. The documents themselves were reviewed in revision 1.0 by an independent AI-assisted reviewer (P4SC-REV-006) and in revision 1.1 by two further AI models with the boards inspector's recheck (P4SC-REV-007); each point was checked against the design files before a change. The project lead approves each release before it is published; this revision was approved on 18 Dec 2026.

## Annex A: Evidence register {-}

The evidence files are the design repository's internal records and are not part of the public release. The public release carries these documents, the schematic PDF, the order files (`order_files/Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip`, `Inclusia_P4_Card_v1.0.0-rc.1_BOM.csv`, `Inclusia_P4_Card_v1.0.0-rc.1_CPL.csv`) and `data/INC-P4-AR_annexB_capacitor_voltage.csv`. No 3D model of the card is published.

Table: Evidence IDs and their content {#tab-register}

| ID | Content |
|---|---|
| P4SC-REQ-001 | Card requirements R1–R21 and risks K1–K9, phase 1 |
| P4SC-DEC-001 | Phase 2 part choices and decisions D1–D7 |
| P4SC-CALC-001 | Phase 3 worst-case calculations C1–C11, inputs from the Power Board, the thermal model and the enclosure design, and the layer decisions S5–S7 |
| P4SC-SIM-001 | Simulation report S1–S4 with scripts and outputs |
| P4SC-CHK-001 | Pre-layout verification report (ERC, netlist against the model, design rules, BOM, label lint, part audit) |
| P4SC-CHK-002 | EasyEDA DRC after save and reopen, with the triage of the accepted items |
| P4SC-CHK-003 | Read-back of the board after the last change (copper state hash, parts) |
| P4SC-CHK-004 | Via-in-pad list |
| P4SC-CHK-005 | Order-set manifest and set checks |
| P4SC-CHK-006 | Back-side QR test on the Gerber back view |
| P4SC-CHK-007 | Silk audit |
| P4SC-CHK-008 | BOM and CPL cross-check made for this report |
| P4SC-CHK-009 | Fast and slot net lengths from the copper export, made for this report |
| P4SC-CHK-010 | Capacitor voltage check made for this report (Annex B) |
| P4SC-LAY-001 | Layout and order notes: stack-up, impedance widths, design-rule classes, via and stencil notes |
| P4SC-REV-001 | Independent schematic inspection, 10 Dec 2026 (EN-01 to EN-04) |
| P4SC-REV-002 | Independent part-value and pin check, 11 Dec 2026 |
| P4SC-REV-003 | Independent bench bring-up guide, 11 Dec 2026, encoder part |
| P4SC-REV-004 | Independent inspection of the routed order set with Gerber net check, 13 Dec 2026, 04:37 (N1, S1, E4, N2; E1–E5 closed) |
| P4SC-REV-005 | Independent re-check of the rc1 order set, 13 Dec 2026, 05:49 (PASS) |
| P4SC-REV-006 | Independent review of the revision 1.0 documents, 13 Dec 2026 (REVIEW_r1.0.md); applied in revision 1.1 with decisions P1–P6 |
| P4SC-REV-007 | Review of the revision 1.1 documents by two AI models (Gemini 4 Neon and Gemini 4 Carbon), 14 Dec 2026, with the boards inspector's recheck against the netlist and BOM (REVIEW_r1.1.md); applied in revision 1.2 with the technical-lead decisions of 14 Dec 2026 (N4, N5 and the rows of @tab-decisions); revision 1.3 records v1.0.0-rc.1 as ordered (N4 not applied before assembly) |
| P4SC-TP-001 | Card bench test plan, 11 Dec 2026, updated 13 Dec 2026 |
| P4SC-NR-001 | Next-revision list, 13 Dec 2026 |
| Datasheets | Waveshare ESP32-P4-Core-32MB; Espressif ESP32-P4; TI TPS62825, TPS3839, TPS3700, LM66100, TLV757P, TPS2553, TPD4E05U06, SN74LVC1G125, SN74LVC1G32; WCH CH334; Microchip AT24CS02; INPAQ WIP252012P; HRO TYPE-C-31-M-12; JUSHUO AFC24-S22FIA-00; YXC X322512MMB4SI; Samsung CL-series capacitors |

## Annex B: Capacitor voltage check {-}

The full table, one row per capacitor group with its net, part and source, is `data/INC-P4-AR_annexB_capacitor_voltage.csv`. Nets come from the order netlist; ratings from the BOM part numbers. The worst case of each 3.3 V net includes a fault bound: a regulator whose pass switch fails short puts its 5 V input on the rail.

Table: Capacitor voltage summary (55 fitted capacitors; 2 not fitted) {#tab-capv}

| Capacitors | Rating | Net | Worst voltage | Ratio | Result |
|---|---|---|---|---|---|
| C101 (1 µF X5R) | 25 V | SLOT5V | 5.96 V, slot fault [D] | 4.2 | PASS |
| C102 (1 µF X5R); C103 (47 µF X5R) | 25 V; 10 V | VBUS_F | 5.69 V, hot plug with the S3 change [C] | 4.4; 1.76 | PASS |
| C104, C105, C401 (1 µF); C112, C142 (10 µF); C113, C119, C143, C149 (100 nF X7R) | 25 V; 25 V; 16 V | 5V_OR | 5.96 V [D] | 4.2; 4.2; 2.7 | PASS |
| C111, C141 (270 pF C0G, feed-forward) | 50 V | VMOD to feedback | 2.90 V normal; 5.96 V fault bound [C] | 8.4 | PASS |
| C114, C115, C144, C145 (10 µF); 20 of the 29 × 100 nF: C201–C203, C301–C303, C521–C527, C541–C547 | 25 V; 16 V | VMOD1, VMOD2 | 3.489 V normal; 5.96 V fault bound [C] | 4.2; 2.7 | PASS |
| C117, C147; C118, C148 (10 nF X7R) | 50 V | supervisor supply; CHIP_PU | 3.489 V normal; 5.96 V fault bound [C] | 8.4 | PASS |
| C150 (10 µF) | 25 V | VMOD2_EN | 5.96 V [C] | 4.2 | PASS |
| C402, C403 (1 µF); C404 (100 nF); C405 (10 µF) | 25 V; 16 V; 25 V | HUB_3V3 | 3.333 V normal; 5.96 V fault bound [C] | 4.2; 2.7; 4.2 | PASS |
| C501 (100 nF) | 16 V | 3V3_SLOT | 5.96 V generic bound [E] | 2.7 | PASS |
| C601, C602 (47 µF X5R); C603 (100 nF) | 10 V; 16 V | P7_IN | 5.86 V, P7 OVLO maximum [D] | 1.71; 2.7 | PASS |
| C604 (1 µF) | 25 V | PANEL_5V | 5.86 V [D] | 4.3 | PASS |
| C605 (1 µF); C606 (100 nF) | 25 V; 16 V | PANEL_3V3 | 3.333 V normal; 5.86 V fault bound [C] | 4.3; 2.7 | PASS |
| C607 (100 nF) | 16 V | IR_VS (VMOD1 through 100 Ω) | 5.96 V fault bound [C] | 2.7 | PASS |
| C116, C146 (10 µF) | not fitted | VMOD1, VMOD2 | not applicable | not applicable | n/a |

The three 47 µF, 10 V parts have the lowest ratio: within their rating at the worst transient, and 2.0 × the 5 V working voltage, which meets the parts check rule [D]. They also lose most of their capacitance under DC bias; that affects S3 and S4, not the voltage stress, and is covered by bench T2.7.

## Colophon {-}

- **Document**: INC-P4-AR revision 1.7, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-P4-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-P4-AR, revision 1.7). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos. The independent design review was a separate AI-assisted reviewer that only read the design files. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published; this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. EMC and safety conformity are not established.
