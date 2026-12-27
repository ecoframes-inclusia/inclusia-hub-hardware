---
doc_id: INC-P4-AR
title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Design Analysis and Verification Report"
subtitle: "What has been checked so far for v1.0.0-rc.2: the changes from rc.1, the analyses redone for the new parts, the checks of the finished layout, and what stays OPEN until the bench"
doc_type: Design analysis report
board: "P4 Card (encoder build, slot S4; screen build, slot S3; combined build, slot S4)"
board_version: "v1.0.0-rc.2"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.2, all builds: schematic of 21 Dec 2026 (236 parts, 164 nets, 762 pins), J605 part swap and placement of 22 Dec 2026; board routed and order files checked on 24 Dec 2026"
revision: "2.1"
status: Preliminary
date: 2026-12-27
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Schematic sheets against the documents, 27 Dec 2026"]
approver: "Kyriakos Liarakos (revision 2.1 approved 2026-12-27)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro project of P4 Card v1.0.0-rc.2 (private while in design; to be shared on the OSHWLab page of “EcoFrames Inclusia Hub — One Screening for Everyone” with the release). The v1.0.0-rc.1 source is public at https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Analysis report of the P4 Card v1.0.0-rc.2. It lists the changes from rc.1, checks the schematic netlist and
  BOM by script, and redoes the analyses that the new parts touch: slot-priority power mux, panel eFuse,
  extra-display supply, card monitors, slot 5 V budget and heat of the combined build, capacitor voltages and
  reflow ratings. Five items were found while
  writing it. Release candidate v1.0.0-rc.2; revision 2.1 of 27 Dec 2026, Preliminary, approved on 27 Dec 2026.
keywords: [verification, design review, ESP32-P4, power path, eFuse, INA3221, TMP112, derating, reflow, open hardware, Inclusia]
revisions:
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Last revision for P4 Card v1.0.0-rc.1 (approved 18 Dec 2026); kept unchanged in docs_oshwlab", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-24, status: Draft, change: "First draft for P4 Card v1.0.0-rc.2: rc.2 changes, file checks by script, analyses redone for the new parts, findings F1–F5; copper checks added from the order-file export of 24 Dec 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.1", date: 2026-12-27, status: Preliminary, change: "Review of the schematic sheets against the documents (27 Dec 2026, 34 rows, 11 safety points) applied as far as it concerns rc.2: P7 current not measured (0.8 A is a firmware budget rule), J605 pin 1 is 5 V and at most 0.23 A, bench supply on J601 5.0 V with a 5.5 V limit (T12.7a stops at 5.5 V), shared P7 port on Motherboard v1.0.0-rc.2 and rc.3, box off before fitting, module lands bare gold (paste on every pad), TPS2116 values settled; block diagram links two-way. Approved 2026-12-27", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief", rev: "2.1"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Datasheet", rev: "2.1"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Bring-up and Test Plan", rev: "2.1"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Build and Ordering Note", rev: "2.1"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Design Analysis and Verification Report (previous board version)", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

> [!IMPORTANT] **Status: release candidate v1.0.0-rc.2. Revision 2.1 of 27 Dec 2026, Preliminary, approved on 27 Dec 2026. Calculated or from datasheets; no measured values yet.** Every value is calculated [C], estimated [E], taken from a datasheet or design document [D], or a target [T]. Copper results come from the board and Gerber export of 24 Dec 2026. The board maker’s impedance value for the pairs is OPEN.

**What the card is.** The **Inclusia Hub P4 Card v1.0.0-rc.2** is a 65 × 100 mm, 6-layer plug-in card for the Inclusia Hub. It carries one or two Waveshare ESP32-P4-Core-32MB modules, fitted by hand. One bare board and one parts list serve three builds: the **encoder** (slot S4, both modules compress the Hub's TDM audio to Opus), the **screen build** (slot S3, module M1 drives the 8-inch DSI touch screen and switches the panel's P7 supply) and, new in rc.2, the **combined build** (slot S4, M1 runs the screen and M2 encodes up to 16 streams (designed for this); card type 0x0006) [D]. The card is designed for **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** and fits every card slot (S1 to S7) of these Motherboards [D, Motherboard netlist: J1301 and J1401 carry the same signals on all 40 pins]. Planned: encoder and combined build in S4, screen build in S3, beside the screen lead J102. The card fits Motherboard v1.0.0-rc.1 too; there the P7 port feeds only the screen lead.

**What changed from rc.1.** A slot-priority power mux (TPS2116) replaces the two ideal diodes; an SN74LVC244A buffer and a gate on M2's own rail protect M2's slot inputs; the INT_N ready line is driven by both modules; an INA3221 current monitor and a TMP112 temperature sensor sit on the slot ID bus; a TPS259470A eFuse replaces the panel switch; a new connector J605 feeds an optional extra display; and the supervisor resistors are 47 kΩ (@sec-changes).

**Result so far.** The netlist and BOM were checked by script: 236 parts, 164 nets, 762 pins, no single-pin net; 228 parts placed by the factory, 6 positions not fitted, 2 module sites fitted by hand [C]. The slot header J501 uses the same 31 pins as rc.1 [C]. The analyses that the new parts touch were redone by the script `data/INC-P4-AR_r2_calc.py` from the inputs in the rc.2 sources, and every one passes on paper (@tab-key). Every capacitor is within its rating at the worst fault bound (Annex B). Every new reflowed part has a 260 °C rating except the 2N7002, which stays on the order-day list (@sec-assembly).

**Found while writing this report** (@sec-found): after a P7 over-voltage the panel eFuse could stay off at a normal P7 with the first divider values (F1, closed by the divider ruling of 22 Dec 2026); the extra-display budget leaves out the panel 3.3 V, which brought the margin to U601's minimum limit down to 0.11 A (F2, closed on paper by the 0.8 A rule for the P7 lead of 24 Dec 2026); the feedback 10 Ω resistors are called “not fitted” in two sources but must be fitted (F3); the slot 3.3 V figures count a second temperature sensor that was removed (F4); and the combined-build current is carried as a rounded-up planning figure (F5). None needs a schematic change; F1 and F2 are decided and keep a bench check. A review of 27 Dec 2026 compared the schematic sheets with the documents; its rows are applied as far as they concern rc.2 (@sec-found).

**What kind of evidence this is.** This is a design-stage report, not a test report. The evidence has three kinds:

1. **Checks of the design files** by script: netlist, BOM and the placement export, compared with each other and with the rc.2 sources. These are exact. The routed copper was checked the same way on 24 Dec 2026 (Gerber net check, DRC, drill, paste and silk checks), and checked a second time with separate scripts by the design team's board inspector (@tab-filechecks, CHK-R2-10).
2. **Calculations** with part tolerances. Each names its inputs; the inputs are the values in the rc.2 sources, which were not re-read from the datasheets for this revision.
3. **Bench gates**: the questions only hardware can answer (@sec-open), set up in INC-P4-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist (schematic of 21 Dec 2026) | 236 parts, 164 nets, 762 pins; 0 single-pin nets | [C] CHK-R2-01 |
| BOM against netlist | Frozen export of 22 Dec 2026: 61 lines, 228 parts, 54 part codes (27 JLCPCB Extended), J605 included; after the divider ruling (F1): 59 lines, 52 codes; not fitted: C106, C116, C146, JP501, R207, R208; hand-fitted: U201, U301 | [C] CHK-R2-02 |
| Slot header J501 | 31 pins connected, the same pins as rc.1; INT_N (pin 16) now driven | [C] CHK-R2-03 |
| Panel eFuse U601 current limit | 1.515 A nominal, 1.317–1.692 A; under the P7 port's 1.91 A minimum, above the 1.25 A uncapped panel; on Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the port also feeds the HALL Board and the front board | [C] @sec-screen |
| Panel eFuse over-voltage cut-off (backup) | R608 47 kΩ, R609 1 kΩ + R610 10 kΩ (ruling 22 Dec 2026): trips at 6.069–6.629 V, releases at 5.519–6.049 V; main protection is the Hub's P7 port cut-off at 5.64–5.86 V | [C] @sec-screen; F1 |
| Panel soft start | 0.06–0.28 V/ms: rise 18–83 ms; inrush 0.132 A or less into 470 µF | [C] @sec-screen |
| Extra-display switch U606 | limit 234 / 266 / 303 mA (minimum / nominal / maximum) | [C] @sec-screen |
| P7 budget with the extra display | 0.8 A or less in total at J601 (61 % of U601's 1.317 A minimum limit), a firmware rule; the P7 current is not measured: panel 5 V 0.4 A + panel 3.3 V 0.1 A + extra display at most 0.23 A (U606 limits at 0.23–0.30 A) | [C], [D] F2 |
| Slot 3.3 V load | 0.366 mA typical, 0.496 mA maximum running; 1.490 mA during an ID read; about 3.82 mA during a bench write (0.33 mA of it through R512); limit 5 mA | [C] @sec-monitors |
| ID bus addresses | ID memory 0x50/0x58, INA3221 0x43, TMP112 0x4B; 0x43 and 0x4B stay free of the addresses reserved by the Motherboard and slot standard (0x20, 0x21, 0x40, 0x41, 0x42, 0x48, 0x49, 0x4A, 0x4C, 0x70, 0x71 and the EEPROM block) | [D], [C] @sec-monitors |
| Combined build, slot 5 V | 0.7–0.75 A or more at peak (planning figure; the sum of the estimates is 0.63–0.73 A) against 0.85 A | [E] @sec-thermal; F5 |
| Card heat, combined build | 3.50–3.81 W | [E] @sec-thermal |
| Current shunts | 25 mV and 12.5 mW at 0.5 A; 0.8 mA per monitor step | [C] @sec-power |
| Module rails | 3.334–3.449 V static, up to 3.489 V in power-save mode, the normal mode of these modules (as rc.1); the 10 Ω in the feedback top adds 0.125 mV | [C] @sec-power |
| Capacitor voltage | 65 capacitors: 62 fitted, all within rating at the worst fault bound; lowest ratio 1.71 (47 µF, 10 V on P7) | [C] Annex B |
| Reflow rating of new parts | 260 °C [D] for all new parts except the 2N7002 (no rating; order-day list); J605 accepted at 255 ± 5 °C | [D] @sec-assembly |
| Routed copper | 164 nets, 0 open, 0 shorts in the Gerber files; 1185 vias; no phantom holes | [C] @tab-filechecks |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project of the P4 Card v1.0.0-rc.2: schematic INC-P4-SCH (9 pages) of 21 Dec 2026, exported as a netlist (236 parts, 164 nets, 762 pins) and a BOM (60 lines, 227 parts) at 23:44; the frozen export of 22 Dec 2026 (after the J605 swap and the placement tweaks) has the same netlist and a BOM of 61 lines and 228 parts [D]. This report uses the frozen export.
- 22 Dec 2026: J605 moved from hand fitting to factory fitting (decision of the project lead): 228 factory parts, 54 part codes [C]; 52 after the divider ruling of 22 Dec 2026 (F1). 27 codes are JLCPCB Extended [C, the frozen BOM against the JLC classes of the parts check of 21 Dec 2026, plus C138719 and C2845405, Extended].
- Placement of 22 Dec 2026, saved and reopened (snapshot “reopen2”): both module sites 0.5 mm higher than in rc.1, J501 6.66 mm from the M1 land [D].
- **Routing finished** on 23 Dec 2026 in the three steps of the routing plan (power and sense lines, signals, finish); order files exported and checked on 24 Dec 2026.
- Stack-up and finish as rc.1: JLC06161H-3313, 6 layers, 1.6 mm, 1 oz outer and 0.5 oz inner copper, ENIG, controlled impedance [D].
- **What rc.2 keeps from rc.1.** The module bucks, supervisors, brown-out watches, M2 enable delay, recovery mux, USB hub, panel LDO and the slot header pins are unchanged. Their analyses in INC-P4-AR r1.7 (C1–C11, S1, S2) still apply unless this report says otherwise; each is named where it is used.

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target or limit set by the design team, the Motherboard's slot standard or a requirement. [M] measured: none. A number without a marker is a count or a file fact. OPEN means not known yet.

### How the checks were made

- `data/INC-P4-AR_r2_calc.py` reads the rc.2 netlist and BOM, counts parts, nets and pins, maps the J501 and J605 pins and the module pads used, and redoes the analyses of @sec-analysis. It writes every result with its marker to `data/INC-P4-AR_r2_calc_results.csv`.
- `data/INC-P4-AR_r2_annexB.py` checks every capacitor's net, value and part against the netlist and BOM, checks that each capacitor is in exactly one row, and writes Annex B (`data/INC-P4-AR_annexB_capacitor_voltage.csv`).
- `data/INC-P4-AR_r2_wordcheck.py` checks the wording of these documents (Markdown and PDF) against the release rules.
- The datasheet values used are those stated in the rc.2 sources (change list, extra-display proposal, ID record draft), which name their datasheet tables; they were not re-read from the datasheets for this revision.
- No review from outside the design team exists yet. Inside the team, a second reviewer checked the order files of 24 Dec 2026 with separate scripts, and a schematic reviewer compared the schematic sheets with these documents on 27 Dec 2026 (@sec-found). The supervisor's rulings on the change list, the floor plan and the routing plan are listed in @tab-decisions.

### Abbreviations

Table: Abbreviations used in this report {#tab-abbr}

| Term | Meaning |
|---|---|
| 5V_OR | The card 5 V: output of the priority mux U101 (slot 5 V first, bench USB-C 5 V second); the name is kept from rc.1 |
| 5V_M1, 5V_M2 | 5V_OR behind the 50 mΩ current shunts, at the input of each module's buck |
| AUX_5V | 5 V for the extra display on J605 pin 1, from U606 |
| AUX1 | Slot pin 37; high or open selects M1 for recovery, low selects M2 |
| BOM, CPL | Bill of materials; component placement list |
| CdVdt | Capacitor that sets the eFuse's output slew rate (soft start) |
| CHIP_PU | Enable input of the ESP32-P4; low holds the chip in reset |
| Combined build | M1 runs the screen, M2 encodes up to 16 streams (designed for this), in slot S4 (card type 0x0006) |
| DNP | Do not place: a footprint left empty on purpose |
| DRC, ERC | Design-rule check, electrical rule check |
| DSI | MIPI Display Serial Interface (the panel's video link) |
| eFuse | Electronic fuse: a switch with current limit, over-voltage cut-off and soft start (U601, TPS259470A) |
| EMC, ESD | Electromagnetic compatibility; electrostatic discharge |
| go | The Hub's link message that allows heavy load after each module boot |
| ID bus | The slot's I²C lines on pins 27/28, read by the Hub only |
| ILIM, OVLO | Current limit; over-voltage lock-out (cut-off) |
| Ioff | An input or output that draws no current when its own supply is off |
| KILL7, FLT7 | Off switch and fault flag of the Power Board's panel feed P7 |
| M1, M2 | Module 1 (U201, lower site, every build) and module 2 (U301, upper site) |
| P7 | The Power Board's 5 V panel feed, on its own lead (screen and combined builds) |
| PR1 | Priority input of the TPS2116 mux |
| PSM | Power-save mode of the buck converter, at every normal module load |
| R1, R2, R3 | The steps of the rc.2 routing plan (power, signals, finish) |
| ROM loader | The chip's own flashing program in its read-only memory |
| SUP1_VDD, SUP2_VDD | Supply node of each module's TPS3839 supervisor (VMOD through 1 kΩ) |
| TDM | Time-division multiplexed audio bus |
| VMOD1, VMOD2 | The 3.39 V module rails |
| X5R, X7R, C0G | Ceramic capacitor types: 85 °C, 125 °C, and temperature-stable |

## Changes from rc.1 {#sec-changes}

The change list (draft 2 of 21 Dec 2026) names its items by letter (A–E) and carries numbered items from the next-revision list. The extra display has its own proposal. Every change below was accepted by the supervisor on 21 Dec 2026 unless the table says otherwise [D].

Table: What changed from v1.0.0-rc.1 to v1.0.0-rc.2 {#tab-changes}

| Item | rc.1 | rc.2 | Why |
|---|---|---|---|
| A, combined build | encoder or screen build | adds the combined build, card type 0x0006; screen on SPI CE0, encoder on SPI CE1; the slot UART stays with M1 | one card in one slot does both jobs; the product build waits for the bench numbers |
| B, INT_N (with item 20) | driver not fitted; the Hub polls | Q502 (gate M1 GPIO33) and Q503 (gate M2 GPIO33) wired-OR on INT_N, gates held low by R517/R519 100 kΩ; R206 1 kΩ joins M1 and M2 GPIO29 | a hardware “ready” line (rc.1 finding N5) |
| C, card monitors | none | INA3221 U504 (0x43) with 50 mΩ shunts R561/R562 in each buck input and P7 voltage on channel 3; TMP112 U505 (0x4B) between the modules; C502/C503 | the Hub sees module currents, the P7 voltage and the board temperature in the field |
| D, screen link on SPI | screen link on the slot UART | firmware only; no hardware change | – |
| E, panel power | TPS2553 switch, limit 1.318–1.540 A | TPS259470A eFuse: limit 1.31–1.69 A, backup over-voltage cut-off 6.07–6.63 V, soft start 10 nF | about 70–110 mΩ less in the P7 path [C, change list]; card-side over-voltage cut-off |
| Extra display | none | J605 (10-pin, 1.25 mm, latching); U606 TPS2553 5 V switch (0.23–0.30 A); ESD arrays U604/U605; series and bias resistors R611–R623; C609/C610 | an optional second screen driven by M1 |
| 26, power mux | two LM66100 ideal diodes: the higher supply wins (rc.1 P3) | TPS2116 slot-priority mux U101 with divider R106/R107 | the slot always has priority |
| 29, supervisor resistors | R115/R145 10 kΩ (rc.1 N4) | 47 kΩ | no supervisor trip with a reset held; CHIP_PU stays high with the reset gate leaking |
| 30, M2 input gate | M2 inputs driven through 100 Ω only (rc.1 N5) | U507 SN74LVC244A (TDM A/B, SCLK, MOSI) and U508 SN74LVC1G125 (CE1) on VMOD2, power-off protected; the CE1 pull-up moves to the slot side (VMOD1) | the slot cannot drive an unpowered M2 |
| 24, slot line routing | CE0 249.5 mm; TDM and SPI lines 65–135 mm | rules: CE0 direct; CE1, SCLK, MOSI and TDM each under 20 pF; no CE0 run parallel to DSI | rc.1 finding N1; result: CE0 81.5 mm, others 73.6–99.7 mm after the resistors [C] (line loads, R8) |
| 33, paste | the paste layer opened the module lands and JP501 (rc.1 P1) | no paste on U201/U301 and JP501 in the footprints | the files match the hand-fitting intent; no opening there in the Gerber paste layer of 24 Dec 2026 [C] |
| 6 | no pad | C106, a not-fitted 1206 pad for a second 47 µF on VBUS_F | room for more damping if the bench asks for it |
| 11 | no injection point | R120/R150 10 Ω in each buck's feedback top | loop measurement on the bench; fitted (F3) |
| 31 | R607 0402, 1/16 W | R607 1206, 1/4 W (100 Ω) | the shorted infrared lead stays within rating |
| 7, 8 | single power vias accepted | 2 or more vias at each power layer change, PANEL_5V and P7_IN included | panel path done: P7_IN on L1 without a via, PANEL_5V through two 0.30/0.60 mm vias [C]; slot 5 V still has single vias (finding below) |
| 14 | 0.198 mm drill on the small vias | drills set in mm: 0.20/0.45 mm signal, 0.30/0.60 mm power | the manufacturer's via classes |
| 15–17 | AUX1 and CE1 in the L4 ground; J501 6.16 mm from the M1 land | AUX1 and CE1 off L4; 6.66 mm | unbroken ground; stencil room |
| 35 | design pair widths | the manufacturer's adjusted DSI and USB widths: now in the drawn copper (207 track pieces changed on 24 Dec 2026, width only) | rc.1 production-file step |
| 27, 28 | – | **on HOLD**: VMOD set-point (27) and the UART gate during reset (28) | waits for the motherboard and the rc.1 bench |

## Requirements and design decisions {#sec-req}

The card requirements R1–R21 of rc.1 (INC-P4-AR r1.7) stay. rc.2 changes or adds the following; @sec-results gives the result for each.

Table: Requirements changed or added for rc.2 {#tab-req}

| ID | Requirement for rc.2 |
|---|---|
| R3 (changed) | The slot ID bus also carries the card monitors (INA3221, TMP112) on the slot 3.3 V; no monitor on an address reserved by the Motherboard and its slot standard (section 6.4): 0x20, 0x21, 0x40, 0x41, 0x42, 0x48, 0x49, 0x4A, 0x4C, 0x70, 0x71 and the EEPROM block; slot 3.3 V load at most 5 mA; ID record with the rc.2 additions |
| R4 (changed) | Before the go: at most 0.35 A from the slot 5 V and at most 0.05 A from P7; the panel eFuse and the extra-display switch off |
| R6 (changed) | The slot 5 V has priority over the bench USB-C 5 V; the bench 5 V never reaches slot pins 2/4 |
| R7 (changed) | INT_N driven open-drain by either module (wired-OR) |
| R8 (changed) | M2's slot inputs gated by power-off-protected parts on VMOD2; per line under 20 pF; CE0 routed direct |
| R14 (changed) | Combined build: peak slot 5 V against 0.85 A [D, change list] |
| R14a (changed) | Panel 5 V from P7 through an eFuse whose limit stays under the P7 port's 1.91 A minimum; over-voltage protection by the Hub's P7 port cut-off, with a card-side backup cut-off |
| Extra display | 3.3 V logic lines with series resistors and ESD parts; its own current-limited 5 V, off until M1 enables it; no back-feed above a few mA into an unpowered M1 |
| Reflow | Every new reflowed part rated for a 260 °C peak, or on the order-day list (card rule for JLC Economic assembly at 255 ± 5 °C) |

Table: Rulings for rc.2 (by the project lead, or by the AI-assisted technical lead of the Hub acting for him) {#tab-decisions}

| Date | Ruling | By |
|---|---|---|
| 21 Dec 2026 | Scope accepted: items A–D, musts 20, 24, 29, 30, 33, and the section-4 items; every new reflowed part needs a 260 °C check; items 27 and 28 on HOLD | technical lead |
| 21 Dec 2026 | Combined build: hardware support in rc.2; the product build waits for the bench numbers. Card type 0x0006 | technical lead; project lead (code) |
| 21 Dec 2026 | ID record: a combined-build code and a “card monitors present” flag; slot 3.3 V limit stays at 5 mA | technical lead |
| 21 Dec 2026 | Monitor addresses option A: INA3221 at 0x43 (A0 to the ID clock), one TMP112 at 0x4B (ADD0 to the ID clock); the second TMP112 (U506) removed; M2's die temperature comes from the module through the firmware | technical lead |
| 21 Dec 2026 | Panel eFuse TPS259470A approved, with conditions: 260 °C rating, current limit [C], soft start [C] | technical lead |
| 21 Dec 2026 | P7 shunt R563 removed; U504 channel 3 reads the P7 voltage only. Nothing measures the P7 current: R309 on the Motherboard is only a place to measure the screen current by hand (corrected by the review of 27 Dec 2026) | project lead |
| 21 Dec 2026 | Over-voltage divider R608 100 kΩ / R609 12 kΩ + R610 15 kΩ, all Basic parts; changed on 22 Dec 2026 to 47 kΩ / 1 kΩ + 10 kΩ (F1) (confirmed in the frozen netlist: R608 P7_IN to PNL_OVLO, R609 GND to PNL_OVLO_B, R610 PNL_OVLO_B to PNL_OVLO) | project lead |
| 22 Dec 2026 | J605 fitted by the factory | project lead |
| 24 Dec 2026 | P7 lead: total at J601 (panel 5 V, panel 3.3 V and extra display) at most 0.8 A in normal use; panel 5 V 0.4 A until T4.1 passes, then up to 0.7 A while the extra display is off; 0.4 A while it is on, extra display 0.3 A or less (since 27 Dec 2026: at most 0.23 A). Replaces the 0.8 A cap for the panel alone. Firmware rule | technical lead |
| 22 Dec 2026 | J605 reflow: the 255 ± 5 °C, 20 s soldering-heat test meets the card rule | technical lead |
| 15 Dec 2026 (rc.1) | Backlight cap 0.4 A until bench test T4.1 passes in the Hub | technical lead |
| 22 Dec 2026 | J602 16 mm from U601 (aim 15 mm or less): accepted as an exception | technical lead |
| 27 Dec 2026 | Review of the schematic sheets against the documents accepted (@sec-found): extra display at most 0.23 A; the Hub keeps the 4 s rule for every card; T12.7a ramps P7 to 5.5 V at most; a bench supply on J601 is 5.0 V with its voltage limit at 5.5 V at most | technical lead |

## Design-file checks {#sec-filechecks}

Table: Checks of the rc.2 schematic, BOM, placement and order files {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| CHK-R2-01 | Netlist counts by script | 236 parts, 164 nets, 762 connected pins; 0 single-pin nets [C] |
| CHK-R2-02 | BOM against netlist by script | Frozen BOM export of 22 Dec 2026: 61 lines, 228 parts, 54 part codes; netlist parts without a BOM line: C106, C116, C146, JP501, R207, R208 (not fitted) and U201, U301 (hand-fitted) [C] |
| CHK-R2-03 | Slot header J501 pin map | 31 pins connected, the same pins and functions as rc.1 (@tab-pins) [C] |
| CHK-R2-04 | J605 pin map | 12 pins connected (10 contacts and 2 shell tabs): @tab-j605 [C] |
| CHK-R2-05 | Module pad use | U201 (M1) 51 pads, U301 (M2) 30 pads; new on M1: pads 14 and 15 (extra-display power enable and fault), 16 and 17 (extra-display UART), 67–72 (extra-display SPI, DC, RST, IO); pad 45 drives Q502 on M1 and Q503 on M2 [C] |
| CHK-R2-06 | Capacitor nets, values and ratings | 65 capacitors: 62 fitted, 3 not fitted (C106, C116, C146); each in exactly one Annex B row; nets and part codes match [C] |
| CHK-R2-07 | Placement against the floor plan | Header to M1 land 6.66 mm; parts 5 mm or more from the module lands except the listed ring exceptions; guide strips clear [D, floor plan and layout plan] |
| CHK-R2-08 | ERC, DRC, connection check of the routed board, Gerber and drill checks, silk re-audit, BOM against CPL | ERC: warnings only. Gerber connection check: 164 nets, 0 open, 0 shorts. Paste: no opening on U201, U301, JP501. Silk: 157 labels printed, 79 hidden, no text on openings. BOM and CPL: the same 228 parts [C, export of 24 Dec 2026] |
| CHK-R2-09 | Phantom holes | The footprints of J401 and U601 carry hole fields at 8 spots that must not be drilled [D, routing plan]: none is drilled in the export of 24 Dec 2026 [C] |
| CHK-R2-10 | Second check of the order files with separate scripts | 164 nets, 762 connected pins: 0 open, 0 shorts. Smallest gap between two nets 0.148 mm (between via rings); filled area to another net 0.25 mm; copper to edge at least 0.30 mm; via hole to other copper 0.272 mm; hole to hole 0.30 mm. 1185 vias and 51 part holes, none extra. Pair track / gap read from the Gerber: DSI L1 0.138 / 0.362 mm, L3 0.125 / 0.297 mm; USB L1 0.170 / 0.316 mm, L3 0.150 / 0.250 mm. Narrow solder-mask dams: U601 0.090 mm (2 places), J401 0.098–0.099 mm (11 places), below the manufacturer's 0.10 mm: look for bridges [C, second check of the order files, 24 Dec 2026] |

## Analysis by topic {#sec-analysis}

All results in this section were recomputed by `data/INC-P4-AR_r2_calc.py` unless they are marked as carried from rc.1.

### Power path and rails {#sec-power}

**Topology.** The slot 5 V (J501 pins 2 and 4, net SLOT5V) and the bench USB-C VBUS (after 2 × 0.1 Ω and 47 µF, net VBUS_F) meet in the TPS2116 priority mux U101 [D, netlist: pin 1 GND, 2 and 7 output 5V_OR, 3 and 5 SLOT5V, 4 PR1, 6 VBUS_F]. The divider R106 100 kΩ / R107 33 kΩ sets PR1 = 0.248 × SLOT5V [C]; while PR1 is above the mux's reference the slot feeds the card, otherwise VBUS_F does. With the reference 0.92–1.08 V [D, TPS2116 §6.5] the switch-over lies at 0.92–1.08 V × (1 + 100k/33k) = 3.71–4.35 V, 4.03 V nominal, or 3.65–4.42 V with 1 % resistors [C]: a slot voltage below about 3.7–4.4 V counts as absent. U101 blocks reverse current on both inputs: blocking starts when the output is 42 mV (70 mV maximum) above the used input, and the leakage out of an input is 0.001 µA at 25 °C and 0.15 µA at 105 °C, typical, no maximum given [D, TPS2116 §6.5, §7.3.4]. 5V_OR feeds the two buck inputs through the 50 mΩ shunts R561 (5V_M1) and R562 (5V_M2), the hub LDO U403, the brown-out watches, the power LED and the M2 enable delay [D]. The slot 3.3 V (pins 1 and 17) powers only the three ID bus parts. P7 enters on J601 and passes the eFuse U601 to the panel 5 V (J602), the panel LDO U602 and the extra-display switch U606; P7 never meets the slot 5 V [D, netlist]. They are never joined, because the slot switch on the Motherboard blocks reverse current only while it is off [D, sheet 06].

Table: Power path calculations {#tab-power}

| ID | What | Result | Limit | Verdict |
|---|---|---|---|---|
| C1 (rc.1) | VMOD set-point, 221 kΩ / 47.5 kΩ 0.1 % | 3.334–3.449 V; up to 3.489 V in power-save mode [C, rc.1] | 3.33–3.47 V module-rail window; 3.6 V absolute maximum [D] | as rc.1: accepted on the ESP32-P4's 3.0–3.6 V (rc.1 P2); in power-save mode, the normal mode of these modules, a reading up to 3.489 V is good; 3.489 V is above the 3.47 V limit of the touch chip [D], so the touch part is not fed from VMOD1; lowering it is item 27, on HOLD |
| C1a | 10 Ω (R120/R150) in the feedback top: 0.594 V / 47.5 kΩ × 10 Ω | VMOD 0.125 mV higher [C] | – | negligible |
| C2 (rc.1) | 5V_OR brown-out, TPS3700 with 47 kΩ / 5.1 kΩ | falling 3.847–4.200 V; rising 3.936–4.242 V [C, rc.1] | rising at most 4.40 V; falling at least 3.80 V | PASS, unchanged |
| C4 (rc.1) | M2 enable delay, 1 MΩ and 10 µF | M2 leaves reset 0.70–3.71 s after power [C, rc.1]; with 47 kΩ on CHIP_PU each release takes up to about 1 ms longer | stagger above 0 | PASS, unchanged |
| C5 | Capacitance on the slot side: C101, C104, C105, C401 (1 µF), C112, C142 (10 µF), C113, C119, C143, C149 (100 nF) | 24.4 µF nominal [C, netlist], the same parts as rc.1 | at most 47 µF [D, the Motherboard's slot standard] | PASS, 52 % |
| P1 | Priority divider | PR1 = 0.248 × SLOT5V; 1.26 V at 5.08 V, 1.23 V at 4.97 V [C]; switch-over at 3.71–4.35 V, 4.03 V nominal (3.65–4.42 V with 1 % resistors) [C] | mux reference 0.92–1.08 V [D, TPS2116 §6.5] | PASS on paper: a normal slot is above it; bench step T12.3 checks it |
| P2 | Shunts R561/R562, 50 mΩ | 12.5 mV / 3.1 mW at 0.25 A; 18.5 mV / 6.8 mW at 0.37 A; 25 mV / 12.5 mW at 0.5 A [C] | buck input stays above the brown-out release | PASS: 25 mV is 0.5 % of 5 V |
| P3 | Shunt in a card 5 V fault, at the upper end of the S3/S4 slot limit, 0.85–1.17 A [D, slot standard §5.1] | 68 mW at 1.17 A [C] | 0.5 W rating of the WSLP0805 series [D, change list] | PASS, 14 % |

**Why the slot side did not grow.** The mux sits where the ideal diodes were, and the 47 µF on VBUS_F still sits behind it. C112 and C142 moved behind the shunts but still count against the slot (C5). The M2 enable capacitor sits behind 1 MΩ and does not count.

**Bench port.** With the USB-C cable in and the slot off, the card runs from VBUS through the mux. The slot 5 V pins stay unpowered [D]. The USB attach capacitance (about 25 µF plus 47 µF) is above USB 2.0's 10 µF rule, as in rc.1 [E]; the port is for bench use only. Do not connect a PC to J401 while the card is in a powered Hub until bench step T12.3 has passed; after that, only for service. The slot-first rule holds only while the slot is above about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C]; below that the PC feeds the card.

### Reset, start order, INT_N and the M2 input gate {#sec-reset}

- **Supervisor resistors (item 29).** R115 and R145 are 47 kΩ (C25792) [D, ruling of 23 Dec 2026; netlist and BOM of 24 Dec 2026]. With a reset held, the supervisor supply sags by about 69 mV and stays at 3.265 V or more, about 139 mV above the highest threshold (3.126 V) [C]. The reset loop that rc.1 allowed at the low VMOD corner cannot occur. CHIP_PU rises with τ = 0.47 ms (47 kΩ × 10 nF) and passes 75 % of VMOD about 0.7 ms after the supervisor releases, or about 1 ms with the worst-case leakage below [C]. The first rc.2 value was 100 kΩ: the SN74LVC1G125 reset gate may leak up to 10 µA when off [D], which could hold CHIP_PU at 2.32 V, below the 2.50 V input-high level; with 47 kΩ the worst case is 2.85 V [C]. The rework value is 47 kΩ (C25792), never 100 kΩ. 47 kΩ is an exception to the 10 kΩ pull-up rule for carrier boards; the supervisor still drives CHIP_PU in every state.
- **Brown-out path and start order** as rc.1 (S1, S2): M1 leaves reset 120–350 ms after VMOD1 is good; M2 0.70–3.71 s after slot power [C, rc.1]. M2 leaves reset 0.34–3.6 s after M1 (343 ms by simulation, 355 ms by hand) [C].
- **M2 input gate (item 30).** The six TDM lines, SCLK and MOSI reach M2 through U507 (SN74LVC244A) and CE1 through U508 (SN74LVC1G125), both on VMOD2 with their output enables tied to ground [D, netlist]. Both have power-off protection (Ioff) [D], so a slot line driven high while VMOD2 is off no longer pushes current into M2. Through a 100 Ω header resistor alone, a driven line puts about 27 mA ((3.45 V − 0.7 V) / 100 Ω) into a module without supply [C]; in rc.1 this reached M2 (finding N5). M1 still sits behind the 100 Ω resistors only: its protection is that the Motherboard keeps its drivers off until it has read the card ID [D, slot standard v0.8.3, power-on order]. The allowed input current of the ESP32-P4 pins is OPEN. Both steps apply: first the card ID, then for this card the ready line INT_N. The Hub keeps the 4 s rule (slot drivers off for at least 4 s after the slot 5 V is good) for every card, because it also meets rc.1 cards, which need it and have no INT_N; an rc.2 card on its own would not need it, because U507 and U508 protect M2. The gate adds 1–5 ns on M2's lines, equal on SCLK and MOSI because they share one package [E, D]. The CE1 pull-up (R545, 100 kΩ) is on the slot side, to VMOD1, so CE1 idles high whether M2 is powered or not [D, netlist]. U508's output also enables M2's MISO gate U547 [D].
- **INT_N (items B and 20).** Q502 and Q503 (2N7002) pull INT_N low, wired-OR; their gates are held low by R517 and R519 (100 kΩ) when the driving module is off or in reset [D]. The pull-up is on the Hub. With the card unpowered, INT_N sits at 3.3 V − 2 × 80 nA × 10 kΩ = 3.298 V against the Hub's 2.31 V input-high level [C, inputs from the change list]. PASS. A bench limit for this case is at least 0.9 × the pull-up rail (2.97 V with 3.3 V) [C], not 3.30 V, which a 3.3 V pull-up cannot reach.
- **M2 “up” link.** R206 (1 kΩ) joins M1 GPIO29 and M2 GPIO29; M2 drives, M1 reads [D]. If M2 drove it high into an unpowered M1, the current would be at most (3.489 V − about 0.6 V) / 1 kΩ ≈ 2.9 mA [C]; in normal use M1 is always powered first.
- **Recovery mux (R5)** as rc.1. The UART gate during reset still follows the module selection only (item 28, on HOLD); harmless while the module keeps its GPIO36 pull-up (rc.1 decision P5).
- **BOOT_N and the reset edges.** The Hub holds BOOT_N low 10 ms or more after the reset release; the chip needs 3 ms or more [D, firmware brief 2.7]. The edges on RESET_N, BOOT_N and NSEL1 are slower than the gate datasheet asks: accepted; the bench check is one clean reset [D, sheet 08].

### Card monitors on the slot ID bus {#sec-monitors}

**Parts and addresses.** U504 INA3221 has A0 on the ID clock line (address 0x43) and U505 TMP112 has ADD0 on the ID clock line (address 0x4B) [D, netlist: U504 pin 5 and U505 pin 4 on ID_SC]. The ID memory U501 stays at 0x50 with its serial number at 0x58 [D]. The Motherboard and its slot standard reserve 0x20, 0x21, 0x40, 0x41, 0x42, 0x48, 0x49, 0x4A, 0x4C, 0x70, 0x71 and the EEPROM block [D, slot standard v0.8.3 §6.4; Motherboard netlist]; the card's 0x43 and 0x4B stay free of them. The technical lead checked the motherboard's rc.2 netlist: 0x43 and 0x4B are free on the slot branch and the upstream bus, and the motherboard adds a rule to keep them free [D].

**INA3221 channels** [D, netlist]: channel 1 across R561 (5V_OR to 5V_M1), channel 2 across R562 (5V_OR to 5V_M2), channel 3 on P7_IN (voltage only, no shunt). With a 40 µV shunt step, one step is 0.8 mA [C]. Nothing measures the P7 current: on the Motherboard, R309 (10 mΩ) in the screen lead is only a place to measure the screen current by hand, and the HALL Board and front-board current do not pass through it [D, Motherboard netlist]. The alert outputs are not used.

**Unpowered parts on a live bus.** The INA3221's inputs may sit at the card 5 V while its supply (slot 3.3 V) is off: TI states that the bus voltages may be present with the supply off, and the input rating is −0.3 to +26 V with no supply condition [D, change list item C]. On the ID bus, the INA3221's SDA/SCL are rated 6 V and the TMP112's 4 V; neither loads the bus when unpowered [D]. The Hub opens a slot's ID branch only alone and only with the slot 5 V on [D].

Table: Slot 3.3 V load (one TMP112) {#tab-3v3}

| Case | INA3221 | TMP112 | AT24CS02 | Total | Limit |
|---|---|---|---|---|---|
| Running, typical | 350 µA | 10 µA | 6 µA standby | 0.366 mA [C] | 5 mA |
| Running, maximum | 450 µA | 40 µA | 6 µA | 0.496 mA [C] | 5 mA |
| ID read, maximum | 450 µA | 40 µA | 1.0 mA | 1.490 mA [C] | 5 mA |
| Bench write (JP501 bridged), maximum | 450 µA | 40 µA | 3.0 mA | about 3.82 mA, with 0.33 mA through R512 [C] | 5 mA |

The part currents are the datasheet values quoted in the change list [D]; the AT24CS02 figures are 5 V values, so the 3.3 V current is lower. While JP501 is bridged, R512 (10 kΩ from the slot 3.3 V to ID_WP) draws 0.33 mA more (3.3 V / 10 kΩ) [C, netlist]: about 3.82 mA in total, still under 5 mA. The ID record's slot 3.3 V field (2 mA) covers the 1.49 mA of an ID read [C]. The slot 3.3 V carries C501, C502 and C503 (100 nF each): 0.3 µF against the 10 µF rule [C].

**Bus load.** The card has three parts and no pull-ups on the ID bus; the Hub's pull-ups set the rise time. The pin capacitance of the three parts and the total are OPEN (datasheet values not in the sources). The routed lengths are 131.7 mm (data) and 138.4 mm (clock) [C]; at 0.154–0.18 pF/mm the tracks alone carry about 20–25 pF [E].

### Current budget and heat {#sec-thermal}

Table: Slot 5 V current per build {#tab-budget}

| Build and state | Slot 5 V | Limit | Verdict |
|---|---|---|---|
| Any build, before the go | 0.23–0.33 A [E, rc.1] | 0.35 A [T, slot rule] | PASS on paper, 6 % (rc.1 C9) |
| Encoder, busy (16 streams split 8/8) | about 0.53 A [E] | goes into the ID record | record |
| Encoder, peak | about 0.7 A [E] | 0.7 A target; slot S4 limit 0.85 A [D, design decision log, 21 Dec 2026] | at the target, as rc.1 |
| Screen build | about 0.3–0.4 A [E] | – | PASS |
| Combined build, peak | M1 screen 0.27–0.37 A, M2 at 16 streams 0.33 A or more (not measured), logic 0.03 A: sum 0.63–0.73 A [C from E]; planning figure 0.7–0.75 A or more [E] | 0.85 A, the limit of slot S4 (Power Board port) [D, design decision log, 21 Dec 2026] | about 0.10–0.15 A margin [E]; bench (F5) |

Inputs: no measured P4-Core current exists. The M2 figure comes from a bench kit running the 16-stream encoder at about 85 % processor load, with the current not measured [D, change list item A]. The card's INA3221 measures both module currents on the bench and in the field; the ID record takes the measured values.

**Heat.** At 0.70–0.75 A and 5.00–5.08 V the combined build takes 3.50–3.81 W from the slot [E]; in rc.1 the encoder was about 2.7 W busy and 3.5 W at peak [C, rc.1]. The new parts add little [C]: the two shunts 12 mW together in that case; U606 about 13 mW at 0.3 A (140 mΩ maximum on-resistance [D]); U601 about 34 mW at 1.1 A, taking the 28.3 mΩ typical on-resistance given for this eFuse family in the change list [D, C].

Table: Temperatures at a 35 °C room, fan on {#tab-heat}

| Part | Rating | Expected | Margin |
|---|---|---|---|
| P4-Core module, at about 0.53 A per card (at 0.70 A) | chip: ambient −40 to 85 °C next to it, no junction limit published [D, ESP32-P4 datasheet v0.7]; module: not stated | shield: loose card about 81 °C (93 °C); with the strip about 77 °C (87 °C); with the strip and the faster fan about 74 °C [C] | against the 75 °C target at usual load: −6 K, −2 K, +1 K |
| P4-Core module, combined build | as above | OPEN: M2 runs near full load with the screen on | bench |
| TPS259470A, TPS2553 (U606), INA3221, TMP112, SN74LVC244A | not in the rc.2 sources; 125 °C is usual for these parts [E] | about 72–76 °C, loose card, usual load [E, from the parts beside them]: each dissipates 34 mW or less | about 50 K [E] |
| X5R capacitors C114, C115, C144, C145 | 85 °C | loose card about 75 °C, heavy 85 °C; with the strip about 71 °C, heavy 80 °C [C] | loose and heavy: none; known limit |
| TPS3839, CH334F, crystal | 85 °C ambient | air beside them, loose card: 64 °C, heavy 71 °C [C] | at least 14 K |
| ID memory | 85 °C case [D, DS20006330] | loose card 72 °C, heavy 80 °C [C] | 13 K; heavy 5 K |

The box heat calculation of 24 Dec 2026 replaces the rc.1 figures. The contact between the card edge and its guide matters most: for long heavy use the card must be pressed against its guide by the spring strip and pad, never by the pad alone [D, design decision log, 24 Dec 2026]. Lasting current per card until the bench: loose card 0.38 A (0.28 A in a busy Hub); with the strip 0.50 A (0.40 A); with the strip and the faster fan 0.56 A (0.46 A) [C]. A thermal film (about 2 K) and a heat sink (about 1.7 K at the chip) bring little and are kept in reserve [C]. The TMP112 between the modules reports the board temperature to the Hub; M2's die temperature comes from the ESP32-P4's own sensor, only while M2 runs [D]. The ground pours lie on all six layers [C, copper export]; their effect on the module temperature is a bench question.

### Screen and extra-display power {#sec-screen}

**Panel eFuse U601 (item E).** TPS259470A with RILM = R601 2.2 kΩ, CdVdt = C608 10 nF, over-voltage divider R608 47 kΩ over R609 1 kΩ + R610 10 kΩ [D, ruling of 22 Dec 2026; netlist and BOM of 24 Dec 2026]. Its enable is PNL_EN (M1 GPIO27, 100 kΩ pull-down R602, so the panel is off at power-up); its fault output is PNL_FLT_N (10 kΩ pull-up R603) [D]. The input keeps 2 × 47 µF plus 100 nF (C601–C603) [D].

Table: Panel eFuse calculations {#tab-efuse}

| What | Inputs | Result | Limit | Verdict |
|---|---|---|---|---|
| Current limit | ILIM = 3334 / RILM [D, TI eq. 7]; tolerance interpolated from the table points 0.850–1.150 A at 3.32 kΩ and 1.800–2.200 A at 1.65 kΩ [D] | 1.515 A nominal; 1.317–1.692 A [C] (the change list rounds to 1.31–1.69 A) | above 1.25 A (uncapped panel); below 1.91 A (P7 port minimum) | PASS: 5 % above, 0.22 A below |
| Over-voltage cut-off (backup) | VOV(R) 1.183–1.223 V, VOV(F) 1.076–1.116 V, leakage ±0.1 µA [D]; divider 47 kΩ / 1 kΩ + 10 kΩ, 1 % with temperature (±1.65 %) | trip 6.069–6.629 V; release 5.519–6.049 V [C] | release above a normal P7 of about 5.3 V [E]; U606 below 7.0 V; U602 and the panel protected by the P7 port cut-off (5.64–5.86 V) | PASS (ruling F1-A); U606 95 % at the backup trip |
| Divider current | 5.3 V / 127 kΩ | 41.7 µA [C] | – | – |
| Soft-start slew | slew scaled from TI's table (1.8 nF: 0.87 V/ms; 3.3 nF: 0.5 V/ms) [D]; IdVdt spread 0.81–3.82 µA [D] | 0.157–0.165 V/ms typical; 0.06–0.28 V/ms over the spread [C] | – | – |
| Panel 5 V rise | 5 V / slew | 18–83 ms [C] | – | – |
| Inrush | 470 µF × 0.28 V/ms | 0.132 A or less [C] | 1.317 A minimum limit | PASS |
| Largest panel capacitance | 1.31 A / 0.28 V/ms | about 4.7 mF [C] (the change list says 4 mF) | panel input capacitance OPEN | PASS for any value up to 4.7 mF |

After an over-voltage event the eFuse restarts in current limit without its soft start [D], so the limit still bounds the restart current. Its fault timer pin ITIMER is left open (shortest blanking); whether the panel's start current needs more is a bench question (OPEN). Pin 3 (AUXOFF) stays open on purpose [D, sheet 06].

**Bench supply on J601.** Feed J601 only from the Hub's P7 port (5.64–5.86 V protection) [D]. If a bench supply is needed: 5.0 V, with its voltage limit at 5.5 V at most. U602 is rated 6.0 V absolute maximum [D, TLV757P §5.1]. The card's own cut-off (off at 6.07–6.63 V, on again at 5.52–6.05 V [C]) lies above that rating, so it cannot protect U602; it is a backup only. Bench step T12.7a ramps P7 from 5.0 V to 5.5 V and back, never higher, and meters PNL_OVLO at 5.0 V and 5.5 V; T12.7b checks the cut-off by driving the divider node (R608 pin 1 / TP16) with P7 at a normal 5.0 V. No trip test with P7 above 5.5 V.

**P7 path drop.** The P7 chain from the Power Board to the panel is about 430–480 mΩ [C/E, technical lead's note of 15 Dec 2026]; the backlight therefore starts capped at 0.4 A until bench test T4.1 passes in the Hub. The eFuse saves about 70–110 mΩ of it against the TPS2553 [C, change list]. J602 sits 16 mm from U601 (accepted exception). P7_IN runs from J601 to U601 on L1 (0.8 mm, 0.3 mm at the pin) without a via; PANEL_5V goes from U601 through two 0.30/0.60 mm vias to L6 (0.8 mm) and on to J602 [C, copper export].

**Extra-display switch U606.** TPS2553 from PANEL_5V (pin 6) to AUX_5V (pin 1, J605 pin 1), RILIM R621 100 kΩ, enable AUX_PWR_EN (M1 GPIO12) with the 100 kΩ pull-down R622, fault AUX_FLT_N (M1 GPIO13) with the 10 kΩ pull-up R623 to VMOD1, input 100 nF (C609), output 10 µF (C610) [D, netlist]. TI's equations for the limit (IOS = 25230 × R^−1.016, 23950 × R^−0.977, 22980 × R^−0.94, R in kΩ) [D] give 234 / 266 / 303 mA at 100 kΩ [C]. The display may use at most 0.23 A, the lowest limit, so it never trips U606; 0.30 A is the upper end of the limiter, not a usable load. U606 is a second limiter because the eFuse type of U601 cannot be set below 0.5 A [D, sheet 06]. The display's 5 V shares the P7 path: about 90 mV more drop at 0.3 A, the upper end of the limiter [E].

**Rule for the sum:** total at J601 (panel 5 V, panel 3.3 V and extra display) at most 0.8 A in normal use [D, design decision log, 24 Dec 2026]. This is a firmware budget rule: the P7 current is not measured, and the firmware keeps the rule by limiting the backlight level and the extra display. Until bench step T4.1 has passed in the Hub, the panel 5 V stays at 0.4 A or less (backlight cap). The current per backlight step comes from bench step T4.6: OPEN until then. The only hardware limit for the sum is U601, 1.317–1.692 A [C].

Table: P7 load through U601 {#tab-p7}

| Panel state | Panel 5 V | Panel 3.3 V | Extra display | Total | Against 1.317 A |
|---|---|---|---|---|---|
| Extra display on (any time), at its allowed 0.23 A | 0.4 A | 0.1 A | 0.23 A | 0.73 A [C] | 55 %, margin 587 mA |
| Extra display at U606's 303 mA upper limit (a bound, not a usable load) | 0.4 A | 0.1 A | 0.303 A | 0.803 A [C] | 61 %, margin 514 mA |
| Extra display off, after T4.1 | 0.7 A | 0.1 A | 0 A | 0.8 A [C] | 61 %, margin 517 mA |
| Not allowed: the earlier 0.8 A panel cap with the extra display on | 0.8 A | 0.1 A | 0.303 A | 1.203 A [C] | 91 %, margin 114 mA; breaks the 0.8 A rule (F2) |
| Not allowed: backlight not capped, extra display on | 1.15 A | 0.1 A | 0.303 A | 1.553 A [C] | above the limit |

**On the Motherboard side.** The card is designed for Motherboard v1.0.0-rc.2 and v1.0.0-rc.3. On these the P7 port also feeds the HALL Board 5 V and the front 5 V: normal use about 1.24 A in total [E]; a screen overload can reach about 2.09 A (1.69 A + about 0.40 A) against the port's 1.91 A minimum [C from E]. Then the port can switch off first: the HALL Board and the front board lose their 5 V and the HALL relays release; the hub processor stays on. In a Hub with these Motherboards a short or overload on J602 is made only as bench step T4.12, with nothing connected to the HALL relay contacts. The 1 A and 1.25 A panel loads of the bench steps are short bench readings above the normal limit; in the Hub about 0.44 A for the HALL Board and the front board comes on top of the 0.8 A [C from E]. “No P7 trip” holds only on Motherboard v1.0.0-rc.1, where the P7 port feeds only the screen lead: there a panel fault at U601's maximum limit, 1.692 A, stays 0.22 A under the 1.91 A P7 minimum [C], [D].

**Lead mistakes.** Fit or remove the card only with the box off and the power plug out [D, design decision log, 19 Dec 2026]. J602 pin 1 is +5 V and pin 2 ground. The screen lead (XH to MX1.25) is made by the builder, and nothing on the card protects the panel against a reversed lead [D, netlist]: before the first connection, check + and − at the panel plug with a meter against the panel's own marking, and the P7 lead the same way: a reversed P7 lead puts a negative voltage on the monitor U504, whose inputs take no more than −0.3 V [D, INA3221 datasheet §6.1]; the eFuse U601 withstands down to −15 V [D, TPS25947 datasheet]. J601 (P7 in) and J602 (panel 5 V out) are the same 2-pin XH connector and can be swapped. Then P7 feeds the panel net directly: the screen stays dark, U602 and U606 get supply before the firmware's go, and the eFuse's 1.31–1.69 A limit and its 6.07–6.63 V cut-off are by-passed: the card cannot switch it off. No damage is expected: U601 blocks reverse current [D, TPS25947 §8.1]. The P7 lead is labelled “P7 IN, J601”.

**Extra-display lines.** Table @tab-j605 gives the pin map [C, netlist]. Outputs from M1 pass 33 Ω; the two lines that the display drives (RX, IO) pass 1 kΩ, so a display with its own supply pushes at most (3.3 V − 0.6 V) / 1 kΩ = 2.7 mA into an unpowered M1 [C]. AUX_CS idles high (10 kΩ to VMOD1) and AUX_RST low (10 kΩ to ground), so a display stays deselected and in reset until M1 sets it up [D]. All eight lines have TPD4E05U06 arrays at the connector [D]. M1's GPIO12, 13, 20, 21 and 49–54 are 3.3 V pads from power-up (VDDPST_1, 2 and 6 on the module's 3.3 V) [D, P4-Core schematic]. J605 pin 1 carries 5 V (AUX_5V, from the panel 5 V through U606) [D, netlist], while the signals are 3.3 V logic: the display must take a 5 V supply and have 3.3 V signals. Never connect a display whose supply pin wants 3.3 V. A display with 5 V logic needs a level shifter in the lead [D]. The routing rule puts the lines on L6, 3 × the line width away from the DSI and USB pairs, over solid ground [D]. As routed, the two fastest lines run 87.0 mm (SCLK) and 84.3 mm (MOSI) on L6 [C].

Table: Extra-display connector J605 (HC-GH-10PWT, 10 contacts, 1.25 mm) {#tab-j605}

| Pin | Net | Card part in the line | M1 |
|---|---|---|---|
| 1 | AUX_5V | U606 output, C610 10 µF | – |
| 2 | GND | – | – |
| 3 | AUX_TX | R611 33 Ω, U604 | GPIO20 |
| 4 | AUX_RX | R617 1 kΩ, U604 | GPIO21 |
| 5 | AUX_SCLK | R612 33 Ω, U604 | GPIO49 |
| 6 | AUX_MOSI | R613 33 Ω, U604 | GPIO50 |
| 7 | AUX_CS | R614 33 Ω, R619 10 kΩ to VMOD1, U605 | GPIO51 |
| 8 | AUX_DC | R615 33 Ω, U605 | GPIO52 |
| 9 | AUX_RST | R616 33 Ω, R620 10 kΩ to ground, U605 | GPIO53 |
| 10 | AUX_IO | R618 1 kΩ, U605 | GPIO54 |
| shell tabs | GND | – | – |

**Infrared supply (item 31).** R607 is now a 1206 part rated 1/4 W [D, part series]. A shorted infrared lead puts 0.123 W into it (3.489 V² / 99 Ω) [C, rc.1]: 49 % of the rating. This closes the rc.1 R607 item.

### Slot buses: SPI, TDM, UART, ID {#sec-interfaces}

Table: Slot header J501 as used by the card (the Motherboard's slot standard; same pins as rc.1) {#tab-pins}

| Function | Pins |
|---|---|
| 5 V in; slot 3.3 V (ID bus parts only) | 2, 4; 1, 17 |
| UART to the selected module (in, out) | 8, 10 |
| RESET_N, BOOT_N, AUX1 | 11, 13, 37 |
| TDM A (bit clock, word select, data) | 12, 35, 40 |
| TDM B (bit clock, word select, data) | 18, 22, 29 |
| SPI MOSI, MISO, SCLK, CE0, CE1 | 19, 21, 23, 24, 26 |
| ID bus data, clock | 27, 28 |
| INT_N (ready line, driven in rc.2) | 16 |
| Ground (pin 39 also the presence pin) | 6, 9, 14, 20, 25, 30, 34, 39 |
| Not connected | 3, 5, 7, 15, 31, 32, 33, 36, 38 |

- **Line loads (R8, item 24).** Each Hub-driven line now sees M1's pad and one gate input (U507 or U508) instead of two module pads. The rule is under 20 pF per line, CE0 routed direct and no CE0 run parallel to DSI [D]. In rc.1 the routed lines carried 13–42 pF (rc.1 N1) [C, rc.1]. Slot lines after their 100 Ω resistors: CE0 81.5 mm, CE1 99.7 mm, SCLK 87.3 mm, MOSI 87.0 mm, TDM A 73.6–76.1 mm, TDM B 77.8–87.1 mm [C, copper export]. At 0.154–0.18 pF/mm (the rc.1 figure for CE0) the tracks alone carry about 13–15 pF (CE0), 15–18 pF (CE1) and 11–16 pF (SCLK, MOSI, TDM) [E]; the input pins come on top. CE0 is not the direct 50 mm route that was planned, but about a third of rc.1. CE1 can pass 20 pF with its pins [E]. The totals are OPEN: the pin capacitances are missing; the bench checks the edges. CE0 keeps at least 6.2 mm from every DSI track, edge to edge, on the same layer and on the other signal layers, so it does not run beside the DSI pairs [C, copper export].
- **Edges.** With 100 Ω at the header, about 35 Ω of driver resistance [E] and 20 pF, the 10–90 % edge is about 6 ns against the 81 ns half period of the 6.144 MHz bit clock and the 31 ns half period of a 16 MHz SPI clock [C].
- **MISO hand-over** as rc.1: each module's MISO passes a 1G125 opened only by its own chip select; the gate turns off within 5.0 ns, so the Hub needs a gap of more than 5 ns between CE0 and CE1 [D].
- **SPI timing.** The card's share of the MISO round trip was about 4–9 ns on rc.1 [C/E, change list]; M2's gate adds 1–5 ns on its SCLK. On rc.2 M1’s MISO path is 38.5 mm to its gate and M2’s 37.4 mm; the shared slot side is 78.1 mm [C]. The ESP32-P4 slave clock-to-output time and maximum slave clock are still not in the sources (bench).
- **Screen link on CE0 (item D)** is firmware only.

### USB, DSI and the stack-up {#sec-usb}

- **Hub and USB** as rc.1: CH334F (U402) from its own LDO U403, 12 MHz crystal without load capacitors, TPD4E05U06 (U401) at the port, 22 Ω in each module's pair [D]. The hub runs from 3.3 V because its V5 pin is rated 5.5 V and 5V_OR can peak at 5.96 V in a Hub converter fault [D, sheet 04].
- **Widths (item 35).** The drawn copper has the widths the manufacturer set for rc.1: DSI 100 Ω, L1 0.138 / 0.361 mm and L3 0.125 / 0.297 mm; USB 90 Ω, L1 0.170 / 0.315 mm and L3 0.150 / 0.250 mm [D; C, saved board of 24 Dec 2026]. A short piece of USB_DP/USB_DN at the USB-C socket J401 is 0.200 mm wide. If the manufacturer adjusts the widths under impedance control, the production file is checked before it is confirmed. rc.1 calculated 96–101 Ω and 87–95 Ω for these widths [C, rc.1].
- **Routing rules** [D, routing plan]: clearance 0.15 mm; copper to edge 0.30 mm; vias 0.20/0.45 mm for signals and 0.30/0.60 mm for power; power tracks 0.4 mm or wider on L1/L6; fast nets (DSI, USB) on L1/L3; no new via in or touching an SMD pad; 2 vias or more at each power layer change.
- **Results** [C, copper export]: DSI pairs 69.2–69.7 mm long, 2 vias per line; P and N within 0.01 mm over the full path, pair to pair 0.54 mm. USB: port to hub 37.2 mm; hub to M1 98.1 mm; hub to M2 48.1 mm, P and N within 0.01 mm over the full path. The impedance calculated for these widths is 96–101 Ω (DSI) and 87–95 Ω (USB) [C, rc.1]; the manufacturer's own value is OPEN: it needs the production file.
- **Copper resistance** [C, second check of the order files, 24 Dec 2026]: slot 5 V from J501 to U101 about 90 mΩ (90 mV at 1 A, 180 mV at 2 A); module 3.3 V 55 mV (M1) and 30 mV (M2) at 1 A; panel 5 V 22 mV at 1.5 A. The measured drops are OPEN: bench.

### Simulations {#sec-sim}

The four rc.1 simulations (INC-P4-AR r1.7, S1–S4) were not re-run for rc.2.

Table: Status of the rc.1 simulations for rc.2 {#tab-sim}

| ID | Scenario | rc.1 result | Does it still apply? |
|---|---|---|---|
| S1 | Power-up stagger and pre-go current | PASS | Yes: the M2 delay, bucks and supervisors are unchanged; 47 kΩ adds up to about 1 ms per release |
| S2 | Slot 5 V dips against the TPS3700 and TPS3839 | PASS with the S2 change | Mostly: the reset network is unchanged, but the dip through the input stage was estimated for the LM66100 body diode. Re-check with the TPS2116: OPEN |
| S3 | Bench USB-C hot-plug ringing | PASS with 2 × 0.1 Ω (R102, R103) and 47 µF (C103): 5.69 V or less, 7.45 V without them [C] | The damping network is unchanged; the mux input differs. Re-run: OPEN. Do not remove R102, R103 or C103 in repair |
| S4 | Panel short against P7's fast trip | PASS with 2 × 47 µF and the TPS2553 limit | Replaced by the eFuse. Its peak current in a hard short against the P7 port's 5.73 A fast trip is not yet checked: OPEN |

**Not simulated:** the buck loop (now with an injection point, R120/R150, for the bench), the INT_N timing, the U606 short, and the eFuse start with the real panel.

### Assembly: placement, reflow and hand-fitting {#sec-assembly}

- **Placement.** 228 parts on the top side by JLCPCB Economic assembly. Not placed on purpose: C106 (second VBUS_F capacitor), C116 and C146 (third buck output capacitors), JP501 (write-protect link), R207 and R208 (spare module links). U201 and U301 are fitted by hand [C, CHK-R2-02].
- **Paste (item 33).** The footprints of U201, U301 and JP501 have no paste openings; JLCPCB prints no paste there [D, layout plan]. Checked on the Gerber paste layer of 24 Dec 2026: 0 paste shapes at U201 and U301 (76 mask openings each), 700 on the whole board [C]. So the two module lands are bare gold (ENIG) and carry no solder, and JP501 stays open.
- **Module fitting.** The modules are fitted after assembly and need solder paste on every pad; each is soldered once (no second reflow). Maker profile of the sister module ESP32-P4-Module [D]: lead-free, peak about 238–241 °C, above 217 °C for about 70–80 s, solder once. At U301 a flat stencil can lie on the card. At U201, 14 small parts stand close to the land, so a flat stencil of the usual size does not lie flat: use a stencil with openings over those parts, or put the paste on the module. No fitting method has been tried on this version yet. The module must lie flat: press it flat on the card while the solder melts, with no solder or flux residue under it; a gap of only 0.1 mm under the module can cost up to 0.09 A of the lasting current [C]. Inspect and check VMOD and GND for shorts before power. The eleven extra-display resistors near M1 (3.63 mm or more from its land) are covered with polyimide tape during hot-air work [D, floor plan].

Table: Reflow rating of every new reflowed part (card rule: 260 °C, JLC Economic profile 255 ± 5 °C) {#tab-reflow}

| Part | Designators | Rating | Result |
|---|---|---|---|
| INA3221AIRGVR | U504 | moisture level 1, 260 °C [D] | PASS |
| TMP112AIDRLR | U505 | moisture level 1, 260 °C [D] | PASS |
| SN74LVC244APWR | U507 | moisture level 1, 260 °C [D] | PASS |
| SN74LVC1G125DBVR | U508 | as rc.1 (same part already on the card) [D] | PASS |
| WSLP0805R0500FEA, 50 mΩ | R561, R562 | resistance to soldering heat +260 °C, 10–12 s [D] | PASS |
| TPS2116DRLR | U101 | moisture level 1, 260 °C [D] | PASS |
| TPS259470ARPWR | U601 | moisture level 2, 260 °C, 1 year floor life [D] | PASS; keep the reel sealed |
| TPS2553DRVR | U606 | moisture level 1, 260 °C [D] | PASS |
| TPD4E05U06 | U604, U605 | as rc.1 (U401, U603) [D] | PASS |
| HC-GH-10PWT | J605 | 250–260 °C peak, 20 s; passed a 255 ± 5 °C, 20 s soldering-heat test; use within 24 h of opening the bag [D] | accepted by the technical lead (22 Dec 2026) |
| 2N7002 | Q502, Q503 (Q501 as rc.1) | no published 260 °C rating [D] | on the order-day list, as in rc.1 |
| 0402 thick-film resistors and 0402/0603 ceramic capacitors | the new 0402 resistors (R519, R609, R610, R611–R623 and others) and the new capacitors C502–C610 | as the rc.1 parts of the same series [E] | PASS on the rc.1 basis |
| 1206 thick-film resistor | R607 | as the 0402 parts of the same maker [E] | PASS on that basis; order-day check |

The rc.1 parts without a published 260 °C rating stay on the order-day list: CH334F, the 12 MHz crystal, the tact switches, 1N4148W, 2N7002 and the FPC connector [D].

### Component stress {#sec-stress}

Fault cases as rc.1: slot 5 V up to 5.70 V steady and 5.96 V for less than 105 µs; P7 up to 5.86 V (port OVLO maximum); VMOD at most 3.489 V [D, Power Board; C, rc.1]. New in rc.2: a backup cut-off of PANEL_5V at 6.07–6.63 V [C]; the main protection stays the P7 port cut-off.

Table: Voltage and current stress of the new or changed parts {#tab-stress}

| Part | Rating | Worst stress | Use | Result |
|---|---|---|---|---|
| TPS2116 inputs and output | 6 V absolute maximum, 5.5 V recommended [D, TPS2116 §6.1, §6.3] | 5.96 V (slot fault, less than 105 µs) | 99 % | accepted: the same case as the other 6 V parts |
| TPS259470A input | not in the rc.2 sources | 5.86 V | – | OPEN (the family is used on the Power Board at the same voltage) |
| TLV75733P (U602) and TPS2553 (U606) behind the eFuse | 6.0 V / 7.0 V absolute maximum [D] | 5.86 V steady (P7 port cut-off); 6.63 V at most if the port's cut-off fails (card backup cut-off) | 98 % / 84 % (U606 95 % in the backup case) | U602 under the W1 waiver as rc.1 (98 %) |
| INA3221 inputs | −0.3 to +26 V [D] | 5.96 V | 23 % | PASS |
| INA3221 SDA/SCL; TMP112 SDA/SCL | 6 V; 4 V [D] | slot logic at most 3.6 V | 60 %; 90 % | PASS |
| SN74LVC244A, SN74LVC1G125 inputs | 6.5 V [D] | 3.6 V | 55 % | PASS |
| WSLP0805 shunts | 0.5 W [D] | 68 mW at 1.17 A, the upper end of the S3/S4 slot limit [C] | 14 % | PASS |
| R607 (1206) | 1/4 W [D] | 0.123 W with the infrared lead shorted | 49 % | PASS (rc.1: about 200 %) |
| 2N7002 (Q502, Q503) | 60 V [D] | 3.3 V on INT_N | below 10 % | PASS |
| J605 contacts | not in the rc.2 sources | 0.303 A on pin 1 | – | OPEN |
| TPD4E05U06 (U604, U605) | 5.5 V working voltage [D] | 3.489 V | 63 % | PASS |
| Every fitted capacitor | 10–50 V [D] | worst voltage of its net, fault bounds included | at most 59 % | PASS (Annex B) |

### Reliability {#sec-rel}

Not applicable at this stage: no failure-rate prediction was made. Long-term stress is covered by the derating checks above.

## Found while writing this report {#sec-found}

**F1. The panel eFuse may stay off after a P7 over-voltage (old divider).** After a cut-off the TPS259470A turns on again only when its OV pin falls below VOV(F), 1.076–1.116 V [D]. Over the divider tolerance this is a P7 level of 4.982–5.333 V [C]. The script checked five P7 levels: at 4.9 V the eFuse always turns on again; at 5.0, 5.1, 5.2 and 5.3 V it depends on the part (OV pin 1.046–1.145 V) [C]. A normal P7 is about 5.0–5.3 V [E], so after a real over-voltage on P7 the panel (and the extra display) can stay off until P7 falls further, for example when the Hub switches P7 off and on with KILL7. The cut-off itself works as intended. **For decision (technical lead):** accept it as the intended behaviour after a Power Board fault, with a Hub rule (cycle P7 with KILL7 when the panel stays dark after an over-voltage), or move the divider. Bench (changed on 27 Dec 2026): P7 is never raised above 5.5 V; the cut-off is checked at the divider node with P7 at 5.0 V (T12.7b, INC-P4-TP). **Ruling (supervisor, 22 Dec 2026, F1-A):** R608 47 kΩ, R609 1 kΩ, R610 10 kΩ (all three already on the BOM). Release 5.519–6.049 V, trip 6.069–6.629 V [C], so F1 is closed. The panel's over-voltage protection is the Hub's P7 port cut-off (5.64–5.86 V); the card's cut-off is a backup. BOM 59 lines, 52 part codes.

**F2. The extra-display budget leaves out the panel 3.3 V.** The extra-display proposal adds 0.8 A (backlight cap) and 0.3 A (extra display) and gives 84 % of the 1.31 A minimum limit. The panel LDO takes up to 0.1 A more from the same PANEL_5V [D, rc.1]. With it: 1.203 A, 91 % of the 1.317 A minimum limit, margin 114 mA [C]. **Closed on paper by the rule of 24 Dec 2026:** total at J601 (panel 5 V, panel 3.3 V and extra display) at most 0.8 A in normal use [D, design decision log, 24 Dec 2026], so the panel 5 V stays at 0.4 A while the extra display is on (@tab-p7). It is a firmware rule, so the bench gate stays. **T4.4:** the rulings of 22 Dec 2026 counted an expansion feed on this port; the figures of 24 Dec 2026 replace them: Motherboard v1.0.0-rc.1 feeds only the screen lead from P7; on Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the HALL Board and front-board load on P7 has its own test, T4.12, made with nothing connected to the HALL relay contacts.

**F3. The feedback 10 Ω resistors must be fitted.** The next-revision list (item 11) and the change list call R120 and R150 “not-fitted 10 Ω in each buck feedback top”. In the netlist each sits in series between VMOD and the top of its feedback divider (VMOD1 to VMOD1_FBT, VMOD2 to VMOD2_FBT) [D, netlist], so without them the buck would have no feedback. The BOM fits both (10 Ω, 0402) [D]. This report follows the netlist and BOM: fitted. Their effect on VMOD is 0.125 mV [C].

**F4. The slot 3.3 V figures count a removed sensor.** The change list gives 0.37 mA typical and 0.53 mA maximum running, 1.53 mA during an ID read and 3.53 mA during a bench write, and about 0.4 µF on the slot 3.3 V. These count two TMP112s and C504; U506 and C504 are not in the frozen netlist or BOM (option A). With one TMP112: 0.366 / 0.496 / 1.490 mA, about 3.82 mA during a bench write (0.33 mA of it through R512 into the bridged JP501, added by the review of 27 Dec 2026) and 0.3 µF [C]. Both sets pass; this report, the datasheet, the test plan and the build guide use the one-TMP112 set.

**F5. Combined-build current.** The sum of the estimates in the change list is 0.63–0.73 A [C from E]; the change list carries “0.7–0.75 A or more” as the planning figure, with a margin of about 0.10–0.15 A to 0.85 A [E]. The 0.85 A is the limit of slot S4 (Power Board port); the decision log keeps it in its newest entry (21 Dec 2026). This report keeps the larger planning figure. The real value comes from the card's own monitor on the bench.

**Review of 27 Dec 2026 (schematic sheets against the documents).** The rc.2 schematic sheets were compared with the rc.2 documents and with the public rc.1 documents: 34 rows (Part 1: 22, of them 6 safety; Part 2: 12, of them 5 safety). All are applied in revision 2.1 as far as they concern rc.2. In this report: the P7 current is not measured; the extra display may use at most 0.23 A; the PR1 switch-over, the U101 rating, the reserved I²C list and the BOOT_N hold time are settled; the slot limit is 0.85–1.17 A; the Hub keeps the 4 s rule; the card is for Motherboard v1.0.0-rc.2 and v1.0.0-rc.3. Open points it leaves: the allowed input current of the ESP32-P4 pins, the current per backlight step (bench T4.6) and the stencil for the U201 site of rc.2 (@sec-open).

**Other differences between the sources** (no effect on the design; this report uses the newest source):

- Extended part types: 25 (change list, 21 Dec 22:30), 26 (after the J605 choice) and 27 (layout plan). Settled by script on the frozen BOM: 27 Extended, 27 Basic of 54 codes; after the divider ruling 27 Extended, 25 Basic of 52 codes [C].
- BOM size: the change list's section 5 gives 54 lines and 209 parts; the export of 21 Dec 23:44 has 60 lines and 227 parts. Settled by the frozen export of 22 Dec 2026: 61 lines, 228 parts, 54 codes; 59 lines and 52 codes after the divider ruling (F1) [C].
- Over-voltage divider: the change list text still contains an earlier 82 kΩ / 22 kΩ choice. The netlist and BOM of 24 Dec 2026 have the ruled values: R608 47 kΩ (C25792), R609 1 kΩ (C11702), R610 10 kΩ (C25744) [C] (F1).
- J605 pin 1: the extra-display proposal's pin table shows PANEL_5V. Settled by the frozen netlist: AUX_5V, behind U606 [D].
- Card bottom edge above the main board: 9.4 mm in the rc.1 datasheet (from an older version of the Motherboard's slot standard), 8.5 mm in its current version (seated height on the header body). This report uses 8.5 mm.
- Slot limit for the combined build: an older decision-log entry (18 Dec 2026) gave a lower slot minimum. The limit of slots S3 and S4 is the Power Board port, 0.85–1.17 A; the slot switch U1402 has no current limit of its own [D, slot standard §5.1; Motherboard netlist]. The newest entry (21 Dec 2026) keeps 0.85 A. This report uses 0.85 A.
- P7 lead: 75 mm in the rc.1 build note, 300 mm in the harness notes; the decision log of 21 Dec 2026 checks 215 mm needed of 300 mm in S4. This report uses 300 mm.
- Panel eFuse name: the change list says TPS259470A in places; the BOM part is TPS259470ARPWR (TPS259470A). The TPS2553 is now only U606 (extra display).
- eFuse limit 1.31 A (change list, rounded) against 1.317 A (script); largest panel capacitance 4 mF (change list, rounded down) against 4.7 mF (script). Both roundings are on the safe side.

## Rc.1 findings and how rc.2 answers them {#sec-decisions}

Table: rc.1 findings and decisions carried into rc.2 {#tab-rc1}

| rc.1 item | rc.1 finding | rc.2 | Status |
|---|---|---|---|
| P3 | The ideal-diode pair selected the higher supply | TPS2116 slot-priority mux | closed in the schematic; switch-over at about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C, TPS2116 §6.5]; bench step T12.3 |
| N4 | Supervisor supply sag with 10 kΩ | 47 kΩ (first rc.2 value 100 kΩ) | closed: ruling of 23 Dec 2026; 47 kΩ in the netlist and BOM of 24 Dec 2026 [C] |
| N5 | Hub lines drive an unpowered M2 | U507/U508 on VMOD2 with Ioff; ready line on INT_N | closed in the schematic |
| N1 | Slot lines over the 60 mm / 20 pF rule; CE0 249.5 mm | CE0 direct; every line under 20 pF | improved: CE0 81.5 mm; CE1 (99.7 mm) may pass 20 pF with its pins [E]: bench |
| N2 | DSI escapes on L1 at 92.6 Ω in the design files | drawn at 0.138 mm on L1, the width the manufacturer set for rc.1; 0.138 / 0.362 mm in the Gerber [C] | closed in the design files; the manufacturer's value needs the production file |
| N3 | Thermal estimate for 1 oz inner copper | thermal fill under the modules; TMP112 in the field | OPEN (bench) |
| P1, JP501 paste | Paste on the module lands and JP501 | no paste in the footprints | closed: no openings in the Gerber paste layer [C] |
| P4 | Panel current through one via | 2 vias or more | closed: two 0.30/0.60 mm vias [C] |
| R607 | 0402 part at about 200 % with a shorted lead | 1206, 49 % | closed |
| INT_N | Driver not fitted | Q502/Q503 fitted | closed |
| E4 | Automatic net names | every net named (item 4) | see CHK-R2-01 |
| P2 | VMOD up to 3.489 V | unchanged (item 27 on HOLD) | accepted as rc.1 |
| P5 | Slot UART reaches GPIO38 during reset | unchanged (item 28 on HOLD) | accepted as rc.1 |

## Results against the card requirements {#sec-results}

Table: Card requirements and how the rc.2 design meets them {#tab-results}

| Requirement | Design result | Status |
|---|---|---|
| R1 modules | as rc.1; both sites 0.5 mm higher | PASS on paper |
| R2 carrier rules | CHIP_PU driven by the supervisor through 47 kΩ in every state (an exception to the 10 kΩ rule) | PASS on paper |
| R3 ID bus | ID memory 0x50, INA3221 0x43, TMP112 0x4B; no reserved address; slot 3.3 V 1.49 mA or less outside a bench write | PASS on paper [C]; record parser OPEN (integ) |
| R4 before the go | 0.23–0.33 A [E]; eFuse and U606 off by pull-downs | PASS on paper, 6 % |
| R5 recovery | as rc.1 | PASS on paper |
| R6 bench USB-C | slot priority by the TPS2116; the bench 5 V never reaches the slot pins | PASS on paper; switch-over at about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C]; bench step T12.3 |
| R7 unused pins, INT_N | 9 pins unused; INT_N wired-OR, 3.298 V when unpowered | PASS [C] |
| R8 TDM | M2 inputs gated with Ioff; load rule under 20 pF | gate PASS; tracks 11–16 pF without pins [E]; bench |
| R9 SPI | CE0/CE1, MISO gated per module | PASS on paper for the logic; lengths as routed 81.5–99.7 mm [C]; bench |
| R12, R13a DSI and touch | widths drawn as the manufacturer set them for rc.1; 96–101 Ω calculated [C, rc.1] | PASS on paper; production file and bench picture test OPEN |
| R13 supplies | one buck and supervisor per module; 24.4 µF on the slot side | PASS [C] |
| R14 current | encoder about 0.7 A peak; combined build 0.7–0.75 A or more against 0.85 A [E] | PASS on paper; bench |
| R14a panel power | eFuse limit 1.317–1.692 A, under P7's 1.91 A; backup cut-off 6.069–6.629 V, release 5.519–6.049 V | PASS on paper (F1 closed by ruling) |
| Extra display | own 5 V switch 0.23–0.30 A, display load at most 0.23 A; pin 1 is 5 V, signals 3.3 V logic; series resistors and ESD; 2.7 mA or less back-feed | PASS on paper; F2 bench gate |
| R17 outline | 65.0 × 100.0 × 1.6 mm, top-side assembly, parts 12 mm or less | PASS [D] |
| R18 heat | shield at usual load about 81 °C loose, 77 °C with the strip, 74 °C with strip and faster fan [C]; combined build 3.50–3.81 W [E] | OPEN until the bench |
| R19 guide strips | no parts in the strips | PASS [D] |
| R21 slot pins | 31 pins connected, same as rc.1 | PASS [C] |
| Reflow | every new reflowed part 260 °C, J605 accepted, 2N7002 on the list | PASS [D] |

## Open items and bench gates {#sec-open}

Table: What only the manufacturer, the bench or a test lab can settle {#tab-open}

| Item | Question | Why the files cannot settle it yet |
|---|---|---|
| Copper left open | Pair impedance; line loads with the input pins; voltage drops of the supply paths; module temperature | Missing: the manufacturer's production file; the pin capacitances; measurements on the first cards |
| Files left open | Public file names, 3D model package and schematic PDF | Release step |
| G-MUX5V | TPS2116 switch-over on the bench (expected about 3.7–4.4 V; 3.65–4.42 V with 1 % resistors; T12.3); its Basic status | Level and rating now from the datasheet (TPS2116 §6.1, §6.3, §6.5); the real level needs the bench; the Basic status is not in the rc.2 sources |
| G-HOTPLUG, G-DIP | S3 and S2 with the TPS2116 | Not re-run |
| G-PANEL | eFuse limit, soft start with the real panel, ITIMER, hard short against P7's fast trip | S4 not re-run for the eFuse |
| G-OV (F1) | Divider reading at P7 5.0 V and 5.5 V (T12.7a: P7 from 5.0 V to 5.5 V and back, never higher); OVLO pin trip and release by driving the divider node with P7 at 5.0 V (T12.7b) | P7 itself is never raised above 5.5 V: U602 is rated 6.0 V and the card cut-off (6.07–6.63 V) lies above it |
| G-AUX (F2) | Panel 5 V at 0.4 A plus panel 3.3 V plus extra display at 0.23 A or less: at most 0.8 A at J601, no eFuse limit at that level; the firmware keeps the sum by limiting the backlight and the extra display; current per backlight step (T4.6) | Nothing measures the P7 current; the step current needs the bench; 0.51 A under U601's minimum limit on paper |
| G-POWER | Module currents in each build, the combined build against 0.85 A, the ID record values | No measured module current |
| G-HEAT | Module shield at 75 °C or less with the strip and the faster fan; combined build | Calculated only; no module rating from Waveshare |
| G-ID | ID record parser and registry entries (integ) | Hub software |
| G-SPI, G-TDM | SPI at 10–16 MHz with M2's gate; TDM at 6.144 MHz | Module slave timing not in the sources |
| G-FFC | Cable pin 1 to panel pin 1 | Depends on the real cable |
| Enclosure | Room for the J605 plug, the S4/S5 finger window for the P7 lead, the J602 lead length, the infrared receiver position | Enclosure design |
| G-FIT | First fitting of the P4-Core module; paste on the U201 land | No fitting method has been tried on this version yet. At U201, 14 small parts stand close to the land, so a flat stencil of the usual size does not lie flat: a stencil with openings over those parts, or paste on the module |
| Parts | J605 contact rating; module ESD and moisture ratings; M1 GPIO absolute maximum; allowed input current of the ESP32-P4 pins (behind the 100 Ω header resistors); 2N7002 reflow rating; card mass | Not in the sources |
| EMC, ESD, safety | Conformity of the complete Hub, with the new extra-display cable entry | Needs a test lab |

## Limits of this evidence {#sec-limits}

- Every current, temperature and margin is a design value until the bench gates pass.
- The slot 5 V feed from J501 to U101 is one 0.5 mm track with single 0.20 mm vias, about 90 mΩ: 90 mV at 1 A, 180 mV at 2 A [C]. It is accepted for rc.2, checked on the bench, and wider in the next version.
- The impedance of the DSI and USB pairs depends on the width change that the manufacturer makes under impedance control.
- The datasheet values come from the rc.2 sources, which quote their datasheet tables; they were not re-read for this revision.
- The module currents are estimates; the combined-build margin to 0.85 A is about 0.10–0.15 A on paper.
- The module temperature rating is not stated by Waveshare; the chip's 85 °C applies to the air next to it. The heat calculation is a few K uncertain. On a loose card in heavy use, four X5R capacitors reach their 85 °C rating and the space under the shield can go above 85 °C [C].
- The rc.1 simulations S2, S3 and S4 were not re-run for the new mux and eFuse.
- No review of the rc.2 documents from outside the design team exists yet. These documents were written from the design records by the design team with AI assistance. The project lead approves each release before it is published; this revision was approved on 27 Dec 2026.

## Annex A: Evidence register {-}

The files below are the design repository's internal records and are not part of the public release; the scripts and their result files are.

Table: Sources and scripts used in this report {#tab-register}

| Source | Content |
|---|---|
| `RC2_CHANGE_LIST_DRAFT2_2026-12-21.md` | Builds, INT_N, card monitors, panel eFuse, musts and section-4 items, reflow check, supervisor rulings |
| `RC2_AUX_DISPLAY_PROPOSAL_2026-12-21.md` | J605, U604–U606, pin choice, current limit, supervisor conditions |
| `RC2_ID_RECORD_CHANGE_DRAFT_2026-12-21.md` | ID record additions and values |
| `RC2_LAYOUT_PLAN_2026-12-22.md`, `FLOOR_PLAN_v1.md` | Placement, ring exceptions, rules, Extended part count, silk |
| `RC2_ROUTING_PLAN_2026-12-22.md` | Routing rules and steps R0–R3, R3 checklist |
| `P4_rc2_EXPORT_20261224-0628.md`, `P4_rc2_EXPORT3_20261224-1351.md` | Second check of the order files of 24 Dec 2026: nets, gaps, holes, pairs, copper resistance |
| `NEXT_REV.md` | Items carried into rc.2 and those on hold |
| `NAMING_NOTICE_2026-12-15.md` | Official name and document codes |
| rc.2 netlist and BOM, frozen export of 22 Dec 2026 | 236 parts, 164 nets, 762 pins; 61 lines, 228 parts, 54 codes |
| rc.2 order files, export of 24 Dec 2026 | 236 parts, 164 nets, 762 pins; 59 lines, 228 parts, 52 codes; Gerber, drill and position files |
| `data/INC-P4-AR_r2_calc.py` and `data/INC-P4-AR_r2_calc_results.csv` | Counts, pin maps and every recomputed value of @sec-analysis |
| `data/INC-P4-AR_r2_annexB.py` and `data/INC-P4-AR_annexB_capacitor_voltage.csv` | Annex B |
| `data/INC-P4-AR_r2_wordcheck.py` | Wording check of the documents |
| INC-P4-AR r1.7 | rc.1 analyses C1–C11, S1–S4, N1–N5 and decisions P1–P6, used where rc.2 keeps the circuit |
| Datasheets (as quoted in the sources) | TI TPS2116, TPS259470A, TPS2553, INA3221, TMP112, SN74LVC244A, SN74LVC1G125, TPD4E05U06; Vishay WSLP; HCTL HC-GH-10PWT; Microchip AT24CS02; Waveshare ESP32-P4-Core schematic |

## Annex B: Capacitor voltage check {-}

The full table, one row per capacitor group with its net, part, normal and worst voltage, is `data/INC-P4-AR_annexB_capacitor_voltage.csv`, made and checked against the rc.2 netlist and BOM by `data/INC-P4-AR_r2_annexB.py`. The worst case of each 3.3 V net includes a fault bound: a regulator whose pass switch fails short puts its 5 V input on the rail.

Table: Capacitor voltage summary (62 fitted capacitors; 3 not fitted) {#tab-capv}

| Capacitors | Rating | Net | Worst voltage | Ratio | Result |
|---|---|---|---|---|---|
| C101 (1 µF X5R) | 25 V | SLOT5V | 5.96 V, slot fault [D] | 4.19 | PASS |
| C102 (1 µF X5R); C103 (47 µF X5R) | 25 V; 10 V | VBUS_F | 5.69 V, hot plug (rc.1 S3) [C] | 4.39; 1.76 | PASS |
| C104, C105, C401 (1 µF); C119, C149 (100 nF X7R) | 25 V; 16 V | 5V_OR | 5.96 V [D] | 4.19; 2.68 | PASS |
| C112, C142 (10 µF); C113, C143 (100 nF), net changed in rc.2 | 25 V; 16 V | 5V_M1, 5V_M2 | 5.96 V [D] | 4.19; 2.68 | PASS |
| C111, C141 (270 pF C0G, feed-forward) | 50 V | feedback top (behind the 10 Ω) | 2.90 V normal; 5.96 V fault bound [C] | 8.39 | PASS |
| C114, C115, C144, C145 (10 µF); C201–C203, C301–C303, C521–C527, C541–C547 (100 nF) | 25 V; 16 V | VMOD1, VMOD2 | 3.489 V normal; 5.96 V fault bound [C] | 4.19; 2.68 | PASS |
| C505, C506 (100 nF), new | 16 V | VMOD2 (U507, U508) | 5.96 V fault bound [C] | 2.68 | PASS |
| C117, C147; C118, C148 (10 nF X7R) | 50 V | supervisor supply; CHIP_PU | 5.96 V fault bound [C] | 8.39 | PASS |
| C150 (10 µF) | 25 V | VMOD2_EN | 5.96 V [C] | 4.19 | PASS |
| C402, C403 (1 µF); C405 (10 µF); C404 (100 nF) | 25 V; 25 V; 16 V | HUB_3V3 | 3.333 V normal; 5.96 V fault bound [C] | 4.19; 4.19; 2.68 | PASS |
| C501, C502, C503 (100 nF), C502/C503 new | 16 V | 3V3_SLOT | 5.96 V generic bound [E] | 2.68 | PASS |
| C601, C602 (47 µF X5R); C603 (100 nF) | 10 V; 16 V | P7_IN | 5.86 V, P7 OVLO maximum [D] | 1.71; 2.73 | PASS |
| C604 (1 µF); C609 (100 nF), new | 25 V; 16 V | PANEL_5V | 5.86 V [D] (P7 port cut-off; card backup cut-off 6.63 V or less) | 4.27; 2.73 | PASS |
| C610 (10 µF X5R), new | 25 V | AUX_5V | 5.86 V [D] | 4.27 | PASS |
| C608 (10 nF X7R), new | 50 V | PNL_DVDT (eFuse soft start) | 5.86 V used as a bound [E] | 8.53 | PASS |
| C605 (1 µF); C606 (100 nF) | 25 V; 16 V | PANEL_3V3 | 3.333 V normal; 5.86 V fault bound [C] | 4.27; 2.73 | PASS |
| C607 (100 nF) | 16 V | IR_VS (VMOD1 through 100 Ω) | 5.96 V fault bound [C] | 2.68 | PASS |
| C106 (47 µF pad); C116, C146 (10 µF) | not fitted | VBUS_F; VMOD1, VMOD2 | not applicable | not applicable | n/a |

The three 47 µF, 10 V parts have the lowest ratio: within their rating at the worst transient and 2.0 × the 5 V working voltage, which meets the parts check rule [D]. They lose most of their capacitance under DC bias; that affects the damping (S3, S4), not the voltage stress, and is a bench item.

## Colophon {-}

- **Document**: INC-P4-AR revision 2.1, Preliminary, 2026-12-27. Approved 2026-12-27.
- **Source**: `src/INC-P4-AR.md`, made into this PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC. Calculations by the scripts in the design team's `data/` folder (Annex A).
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.2 - Design Analysis and Verification Report* (INC-P4-AR, revision 2.1). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this card were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos, who decides every design choice and approves each release before it is published. This revision was approved on 27 Dec 2026. No measurements exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub. EMC and safety conformity are not established.
