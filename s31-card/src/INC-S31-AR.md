---
doc_id: INC-S31-AR
title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked before the first order of v1.0.0-rc.1, with every result traced to its source"
doc_type: Design analysis report
board: "S31 Card (two-radio plug-in card for the Inclusia Hub)"
board_version: "v1.0.0-rc.1"
applies_to: "S31 Card v1.0.0-rc.1 (order files of 12 Dec 2026, layout route b19; Gerber archive SHA-256 starts f439533291e6e4d1)"
revision: "1.6"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Independent design review (AI-assisted, read-only checks of the design files, 10 to 13 Dec 2026, quoted here)", "Independent pre-layout schematic review, 8 Dec 2026 (findings F1 to F16)", "Google Gemini 4 Neon and Gemini 4 Carbon: two independent reviews of revision 1.1, 13 Dec 2026 (REVIEW_r1.2.md); every point checked against the netlist, BOM and design log"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Before ordering, the S31 Card was checked file by file: schematic, part list, placement file and Gerber
  against each other, the module land against the Espressif datasheet, and every capacitor against the worst
  voltage it can see. No open, short or wrong pin was found; the open questions need the bench. Nothing is
  measured yet.
keywords: [verification, design review, ESP32-S31, USB hub, power path, derating, land pattern, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review r1.0 fixed: rail limit at light load, joint check by function, layer-3 gap decision, order status, no STEP model, plain role names, abbreviations", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini reviews (REVIEW_r1.2.md) applied: count note on S31-CHK-001, Espressif module current, U501 ground, slot signal pins on USB-C power, hub supply gate, joint gate, public file list", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "r1.3: names aligned to the Inclusia naming standard 2026-12-14 (former names: S31 card Rev A, rev A2, INC-S31C). No technical change; schematic PDF re-exported with the new names", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Power Board written as its official name; “next board version” as in the other boards; official titles in the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-S31-DS, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Datasheet", rev: "1.6"}
  - {id: INC-S31-TP, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.6"}
  - {id: INC-S31-BG, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.6"}
  - {id: INC-S31M-RQ, title: "Inclusia S31 module requirements", rev: "0.3"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

> [!IMPORTANT] **Status: Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values.** Every value in this report is calculated [C], estimated [E], taken from a datasheet or design document [D], or a target [T]. Unknowns are marked OPEN.

**What the card is.** The S31 Card v1.0.0-rc.1 is a 65 × 100 mm, 4-layer plug-in card for the Inclusia Hub motherboard. It carries two radio module positions, U301 and U401. They take either **the Inclusia S31 module** (ESP32-S31 chip, flash, 40 MHz crystal, SKY66112-11 2.4 GHz amplifier and a u.FL antenna socket on a 22 × 24 mm land-grid module with no metal can) or **the Espressif ESP32-S31-WROOM-3U** (same footprint and pinout, no amplifier). Firmware tells the two apart by the IO2 strap. The card makes its own two 3.3 V rails, has a 2-port USB hub (CH334F) so both modules can be flashed over one USB-C socket, and joins the slot buses (I²C, UART and two TDM audio buses).

**Result.** The order files match the schematic: 93 nets and 493 pins in the netlist; 0 open nets and 0 design-rule violations in the route check; 0 connection, netlist and clearance errors in the EasyEDA design-rule check after save and reopen. Every polarised part sits the right way round in JLCPCB's own placement preview (30 of 30). The module land now matches Espressif's land drawing (Fig. 11-2) within 2.2 µm on the centre pads. Every capacitor has at least 2.7× margin to the worst voltage of its net, fault cases included (Annex B). The independent design review found no severity-1 or severity-2 item in the rc1 order set; its severity-3 notes are listed in @sec-decisions.

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. The manufacturing order was submitted on 13 Dec 2026; the board is under development, with no measured values yet. The evidence has three kinds:

1. **Checks of the design files**: schematic netlist, bill of materials (BOM), placement file (CPL), Gerber and drill files, compared with each other, with the part datasheets and with the slot standard. These are exact.
2. **Calculations** with part tolerances (voltage windows, timing, currents, junction temperatures). Each names its inputs.
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and in the test plan INC-S31-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist of the order set | 93 nets, 493 pins; equal to the design model before layout (93 of 93 nets) | [C] S31-CHK-001, S31-CHK-009 |
| Route check of the rc1 board | 2013 track lines, 643 vias: 0 violations, 0 open nets | [C] S31-CHK-003 |
| EasyEDA design-rule check after save and reopen | 0 connection, 0 netlist, 0 clearance errors; 17 part-spacing items and 3 USB pair-length items accepted (@tab-filechecks) | [C] S31-CHK-002 |
| BOM against CPL | 30 BOM lines, 116 parts; CPL 116 rows, all on the top side; the same 116 designators in both | [C] S31-CHK-010 |
| Pin 1 and polarity in JLCPCB's placement preview | 30 of 30 polarised parts PASS (JLCPCB mark 0.03–0.75 mm from our pin 1, at least 2.1 mm from the 180° position) | [C] S31-CHK-008 |
| Module land against the Espressif drawing | 98 edge and corner pads within 0.002 mm; 9 centre pads within 2.2 µm; mask equal to copper within 2.4 µm; no drill in any pad | [C] S31-CHK-006 |
| Module 3.3 V rail | 3.230–3.474 V static; at most 3.554 V at light load, 46 mV under the module's 3.6 V absolute maximum | [C] S31-CALC-001 (C1, C2) |
| 5 V current per card | 0.156 A before the motherboard's “go”, 0.425 A busy, 0.634 A peak | [C] S31-CALC-002 |
| Capacitor voltage, worst case | every fitted capacitor at least 2.7× its worst voltage, fault bounds included | [C] Annex B |
| Buck junction temperature at the 66.9 °C design ambient | 101.2 °C busy (target at most 115 °C) | [C] S31-CALC-002 |
| Independent design review of the rc1 order set | PASS, no severity-1 or severity-2; severity-3 notes E3, T1 and E6 accepted | [D] S31-REV-008 |
| Radio conformity (EU Radio Equipment Directive) | OPEN for both module types (@sec-rf) | [D] S31-MOD-001, S31-MOD-002 |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project “EcoFrames Inclusia Hub — One Screening for Everyone”: S31 Card schematic (slot, power, module 1, module 2, USB) and PCB, layout route b19.
- Order set of 12 Dec 2026, 22:40: Gerber archive (541,964 bytes, SHA-256 starts `f439533291e6e4d1`), BOM (30 lines, 116 parts), CPL (116 rows) and the netlist (93 nets, 493 pins).
- Board: 65 × 100 mm, 1.6 mm thick, 4 layers, stack-up JLC041611-7628, ENIG finish, green mask, white silk; JLCPCB Economic assembly on the top side only; 5 boards [D, order notes].
- The schematic PDF of the release (`Inclusia_S31_Card_v1.0.0-rc.1_SCH.pdf`, exported from the renamed design; the parts and nets are those of the 13 Dec 2026 export) matches the order set: test pad TP116 is gone (deleted on 12 Dec; the TDM A bit clock is probed at R101 pin 2 instead) and R311/R411 are fitted. An earlier export of 11 Dec 2026 still showed both old states; it is superseded.

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target or limit set by the design team, the slot standard or a requirement. [M] measured: none yet. A number without a marker is a count or a file fact. OPEN means not known yet.

### How the checks were made

- **The design team's own scripts** check the board model independently of EasyEDA: a route checker (clearances, open nets), a checker for the signals on inner layer 3, a read-back of copper, vias, silk and part pins against the plan, a Gerber check of the module land against the Espressif drawing, and Gerber difference checks between order sets.
- **The independent design review** is a separate AI-assisted reviewer that only reads the files. It checked the schematic (10 Dec 2026), part values and every pin against the datasheets (11 Dec), the placement (11 Dec), the routing (12 Dec, with a Gerber net check: 0 opens, 0 shorts), the re-check after fixes, the brand silk and the rc1 order set (12 Dec, 23:01). Its findings are graded severity 1 (must fix), 2 (must decide) or 3 (note).
- **The JLCPCB placement preview** of the order was checked on 13 Dec 2026 against our pin-1 positions (@sec-assembly).
- **Checks made for this report** (S31-CHK-010, S31-CHK-011): BOM against CPL, the paste and drill layers of the Gerber archive, and the copper of inner layer 3 under the USB pairs.
- Only the design-rule checker was mutation-tested (a planted fault was caught, S31-CHK-001); the other scripts were not.

### Abbreviations

Table: Abbreviations used in this report {#tab-abbr}

| Term | Meaning |
|---|---|
| BOM | Bill of materials (part list) |
| CPL | Component placement list (position and rotation of each part) |
| DRC, ERC | Design-rule check, electrical rule check |
| eFuse | One-time programmable fuse bits inside the ESP32-S31 chip |
| EIRP | Effective isotropic radiated power (transmitter power plus antenna gain minus cable loss) |
| EN | Enable input of a module; low holds it in reset |
| ENIG | Electroless nickel, immersion gold (pad finish) |
| JEDEC | Electronics standards body; its test board defines the thermal resistance in datasheets |
| JTAG | Debug interface of the chip |
| LGA | Land-grid array: a package with flat pads underneath and no pins |
| MSL | Moisture sensitivity level of a part before reflow |
| PSM | Power-save mode of the buck converter at light load |
| RED | EU Radio Equipment Directive 2014/53/EU |
| ROM loader | The chip's built-in boot program used for flashing |
| Strap | A pin read once at reset to select a mode |
| TDM | Time-division multiplexed audio bus |
| u.FL | Small coaxial antenna socket on the module |
| X5R, X7R | Ceramic capacitor types rated to 85 °C and 125 °C |

## Design-file checks {#sec-filechecks}

Table: Checks of the schematic, BOM, CPL, Gerber and drill files {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| S31-CHK-001 | Before layout: electrical rule check (ERC), netlist against the design model, part geometry, design rules, BOM, label lint | ERC 0 errors (7 warnings: 4 attribute-match, 3 off-grid on U201, all reviewed); netlist 93 of 93 nets, 157 parts, 494 pins (before test pad TP116 was removed on 12 Dec 2026; the order netlist has 156 parts and 493 pins, S31-CHK-009); geometry 5 of 5; design rules 44 of 44 with a planted fault caught; BOM PASS; label lint 0 [C] |
| S31-CHK-002 | EasyEDA design-rule check after save, close and reopen of the rc1 board | 0 connection, 0 netlist, 0 clearance errors. Accepted: 17 “device to device” spacings of 0.07–0.25 mm against a 0.25 mm rule (part outlines only; the bodies do not touch) and 3 USB pair length differences (module 1 pair 9.4 mm, module 2 pair 2.8 mm, upstream pair 1.3 mm): the largest, 9.4 mm, is about 63 ps [C, 6.7 ps/mm], under 0.1 % of the 83 ns full-speed bit time |
| S31-CHK-003 | Route check of the rc1 board (own checker) | 2013 track lines, 643 vias, 0 violations, 0 open nets [C] |
| S31-CHK-004 | Signals on inner layer 3 (rule set “decision A”) | PASS: 99 tracks, 322.3 mm in total; 0 zone violations; 12 approved 90° crossings; 9 approved short passes in the module escape rows; 0 decision-A violations [C] |
| S31-CHK-005 | Read-back of the board against the plan | 172 copper groups MATCH; 643 vias = 563 of 0.30/0.60 mm + 80 of 0.30/0.45 mm; silk MATCH; part pins: 0 moved, 0 net changes [C] |
| S31-CHK-006 | Gerber check of the module lands against Espressif Fig. 11-2 | PASS: centre-pad copper within 2.2 µm, mask equal to copper within 2.4 µm, mask web 0.123 mm, 40 ground vias per module between the centre pads, 0 drills in pads [C] |
| S31-CHK-007 | Gerber difference against the previous order set; distances of changed copper; back-silk orientation | Only the top solder mask differs; changed copper at least 2.37 mm from the fiducials and 6.2 mm from J101; back silk reads correctly [C] |
| S31-CHK-008 | JLCPCB placement preview, 13 Dec 2026 | 30 of 30 polarised parts PASS; J201 and J101 checked by body; module lands bare [C] |
| S31-CHK-009 | Order-set manifest | Gerber archive hash and size, BOM 30 lines, CPL 116 rows, netlist 93 nets and 493 pins, recorded [C] |
| S31-CHK-010 | Cross-check made for this report | BOM and CPL hold the same 116 designators, all top side; 26 fitted capacitors; the top paste layer has no opening on either module land; U501 has one centre paste window of 2.24 × 2.24 mm and 24 pin windows; drill files hold 643 vias of 0.30 mm (repeated in the via file), 40 header holes of 1.02 mm, 4 slots of 0.80 mm and 2 non-plated holes of 0.60 mm (USB-C shell and pegs) [C] |
| S31-CHK-011 | Copper of inner layer 3 under the USB pairs on layer 4 (Gerber rendered at 20 µm per pixel), made for this report | Gaps found under two pairs; reviewed 2026-12-13, accepted for v1.0.0-rc.1, no change; see @sec-usb [C] |
| S31-REV-001 … 008 | Independent reviews (@sec-decisions) | No severity-1 or severity-2 item open in the rc1 order set |

## Analysis by topic {#sec-analysis}

### Power path and rails {#sec-power}

**Topology.** The slot 5 V (J101 pins 2 and 4, net SLOT5V) and the USB-C VBUS meet in a TPS2116 priority power mux (U202). The slot always wins while it is on. The mux output CARD5V feeds two TLV62569 buck converters with 2.2 µH inductors: U203 makes 3V3_A (module 1, the hub and the logic) and U204 makes 3V3_B (module 2). The slot 3.3 V (SLOT3V3, pins 1 and 17) only powers the ID EEPROM side; it never meets the card rails (test 0.2 in INC-S31-TP) [D, S31-REQ-001].

Table: Power path calculations (PHASE 2 worst case) {#tab-power}

| ID | What | Result | Limit | Verdict |
|---|---|---|---|---|
| C1 | Rail set-point, static (feedback 0.588–0.612 V [D]; 110 kΩ / 24 kΩ ±1 %, built as 100 k + 10 k and 22 k + 2 k) | 3.230–3.474 V [C] | module 3.0–3.6 V [D] | PASS |
| C2 | Rail with the light-load (power-save) offset of 0–2.3 % [D] | at most 3.554 V [C] | 3.6 V absolute maximum [D] | PASS, 46 mV |
| C3 | Start-up overshoot of 0–60 mV [D] | at most 3.534 V [C] | 3.6 V | PASS, 66 mV |
| C4 | Nuisance-reset gap: rail minus load dip minus trace drop minus the supervisor threshold (3.003–3.126 V [D]) | +34 mV worst with a 60 mV dip [E] | above 0 | PASS on paper; the load-step dip must stay at or below 93 mV (bench gate G-STEP) |
| C5 | Slot-priority threshold (TPS2116 PR1, 100 kΩ / 33 kΩ, reference 0.92–1.08 V [D]) | 3.65–4.42 V [C] | below the 4.78 V slot minimum [D] | PASS, 0.36 V |
| C12 | Card 5 V input capacitance | at most 31 µF nominal [C] | at most 47 µF [D, slot standard] | PASS |
| C13 | Buck output network: 22 µF at the module + the module's own capacitance (14.5 µF on the Inclusia S31 module) | 36.5 µF nominal [C]; 26.5 µF in the review's lower case | 10–47 µF [D, TI] | PASS by the vendor table; the loop is checked by the load step (G-STEP) |
| C14 | Buck dropout on USB power | needs at least 3.53 V in [C] | USB VBUS at least 4.4 V at the card [E] | PASS |
| C15 | TPS2116 loss | 19 mW [C] | not applicable | PASS |

**Why the rail sits at 3.35 V.** The TPS3839G33 supervisor resets at 3.003–3.126 V [D]. A 3.3 V rail with a normal load dip could touch that window. The design keeps 3.35 V nominal so the reset gap (C4) stays positive, and accepts the 46 mV margin to the 3.6 V absolute maximum at light load (C2). Both ends have a bench gate: the load-step dip (at most 93 mV) and the release overshoot (at most 3.60 V) [D, review F4; S31-CALC-001].

**The USB hub on 3V3_A.** The CH334F runs in its 3.3 V mode (V5 = VDD33 = 3V3_A, recommended 3.15–3.5 V [D, WCH datasheet V2.91 §4.2]). This removes a 5.5 V-rated pin from the 5 V rail, which can reach 5.96 V in a slot fault. The light-load corner of 3.554 V is 54 mV over WCH's recommended maximum and far under its absolute maximum; it was accepted as a reviewed corner [D, S31-CALC-001].

**3V3_B is never switched alone.** If buck B fails while buck A runs, module 2 loses power while module 1 and the hub stay up. This fault case has no protection on the card (OPEN, recorded in the order notes).

### Reset, enable and boot {#sec-reset}

- **Supervisor and delay.** Each module's EN comes from its own TPS3839G33 through 10 kΩ with 1 µF to ground. EN is released 131–367 ms after the rail is up [C, C6], far above the module's 1 ms minimum [D].
- **Slot reset.** The slot's RESET_N drives each EN through an SN74LVC1G07 open-drain buffer (U303, U403) and 220 Ω (R310, R410). With RESET_N low, EN is at most 0.09 V [C, C7] against a 0.485 V limit (0.15 × 3.23 V), and the discharge current is at most 15 mA [C]. The open-drain buffers replaced Schottky diodes after the datasheet check (A2).
- **Module selection (AUX1, slot pin 37).** High or open selects module 1. Low holds module 1 in reset and connects RESET_N and BOOT_N to module 2 through pass transistors; with AUX1 high their body diodes block a low level, so module 2 is cut off from both lines [D, S31-CALC-001, update of 9–10 Dec 2026].
- **I/O expander.** A TCA9555 at address 0x24 behind a TCA9517 buffer: P0.0 resets module 1; P0.1 releases module 2, which is held in reset by default. The slot I²C runs at 100 kHz or less on this card [D, S31-REQ-001; S31-REV-002].
- **Straps.** BOOT_N reaches IO61 of both modules (10 kΩ pull-ups on IO60/IO61). R311 and R411 (10 kΩ) pull IO37 low on each module and are fitted in this order. IO2 is the module-type strap on the Inclusia S31 module; the card leaves module pads 6, 8 and 9 (the amplifier controls) open [D, schematic sheets 3 and 4].
- **Firmware rules** that protect the hardware: never burn the eFuse that selects JTAG; no eFuse writes on the 3.35 V rail; the ROM boot text appears on the shared UART [D, review F6/F7].

### Power budget and thermal {#sec-thermal}

Table: 5 V current per card (power script, re-run 10 Dec 2026 with the hub at 85 mA on 3V3_A) {#tab-budget}

| Case | 5 V current | Limit | Verdict |
|---|---|---|---|
| Before the “go” (module 1 processor only, module 2 in reset) | 0.156 A [C] | 0.35 A pre-ID allowance [D, slot standard 5.2] | PASS |
| Busy (two broadcasts per module, at the transmit cap) | 0.425 A [C] | goes into the ID record | record |
| Peak (both modules at about +19 dBm at the u.FL) | 0.634 A [C] | goes into the ID record | record |
| Sizing ceiling (0.6 A per module rule) | 1.109 A [C] | not applicable | information |
| Two cards at peak on the Power Board 5 V port shared by slots S5 to S7 (port P6) | 1.267 A [C] | 1.59 A minimum [D] | PASS, 20 % margin |

Inputs: module peak 322 mA at 3.3 V [D, module design analysis A4], buck efficiency at least 85 % [E], logic 12 mA [E], hub 85 mA [D, WCH §6.1; for two full-speed devices the datasheet gives 21–25 mA, so 85 mA is conservative], rail 3.474 V, slot input 4.78 V. The proposed ID record is 650 mA peak and 450 mA busy at 5 V [C, S31-CALC-002]; the bench values replace it.

**Thermal.** The design ambient at the card is 66.9 °C, the binding value set by the project lead on 9 Dec 2026 [T]. Buck U203 reaches 101.2 °C busy [C, JEDEC thermal resistance 188.2 K/W; target at most 115 °C]. With both modules held at full power it would reach 115.2 °C; this is not an operating state and is shown for information only, because the card's 1 oz planes conduct heat better than the JEDEC board [E]. The tightest other parts are the USB-C socket J201 (rated 80 °C, 13 K above the ambient) and the X5R capacitors (85 °C, 18 K) [C, C11]. At an 85 °C ambient these would fail, so the 66.9 °C limit is binding. Bench gate G-HEAT checks the buck case at most 105 °C.

### USB hub, pairs and stack-up {#sec-usb}

- **Hub.** The CH334F (U501) takes the upstream port from J201 through an SRV05-4 ESD array (U201). Downstream port 1 goes to module 1 and port 2 to module 2, each through 22 Ω series resistors (R307/R308, R407/R408). The 12 MHz crystal Y501 (C50430, load 10 pF) matches the hub's built-in load [D, WCH §6.1]. The hub reset parts and the self-power sense (Q501, Q502, R502–R505) are not fitted; bench test 2.4d decides whether they are needed [D, S31-REV-001 F3].
- **Stack-up.** JLC041611-7628, 1.6 mm, 1 oz on all four layers: L1 0.035 mm, prepreg 0.203 mm, L2 0.030 mm, core 1.03 mm, L3 0.030 mm, prepreg 0.203 mm, L4 0.035 mm [D, JLCPCB]. L1 signals and parts; L2 solid ground; L3 power pours (3V3_A, 3V3_B) with slow signals and ground at the USB-C end; L4 signals and ground. No impedance control was ordered [D, decision log 13 Dec 2026]: the module links are full speed, and the short upstream pair, which can run at high speed, is routed to the calculated 90 Ω width and checked on the bench (INC-S31-TP step 2.4e).
- **90 Ω pairs.** Width 0.283 mm, gap 0.203 mm, calculated with JLCPCB's tool for L1 over L2 [C, S31-LAY-001]; the stack is symmetric, so the same pair on L4 over L3 copper has the same impedance [C]. The pair router reports equal leg lengths within each routed section (skew at most 0.01 mm) and a ground via beside each of the 13 USB signal vias, 0.85–1.70 mm away [C]. The upstream pair runs 49.96 mm per leg on L4; the hub-to-resistor links run on L1 (56.98 mm and 40.73 mm); the module pairs run on L4 (47.51 mm and 29.48 mm). The upstream D+ has a third via, which joins the socket's second D+ contact [C, pair-router output].
- **Speed.** The module links are full speed (12 Mb/s). The upstream link can run at high speed (480 Mb/s) when the PC port supports it [D, S31-REV-002]. The 1.3 mm length difference of the upstream pair is about 9 ps [C, about 6.7 ps/mm], under 0.5 % of the 2.08 ns high-speed bit time.
- **Layer-3 gaps under the USB pairs (S31-CHK-011). Reviewed by the design team 2026-12-13: accepted for v1.0.0-rc.1, no change.** The layer-4 pairs use inner layer 3 as their nearest reference. In the Gerber, layer 3 has no copper under about 11–12.5 mm of the 47 mm module 1 pair: two crossings of the 0.3 mm split between the 3V3_A and 3V3_B pours near (26, 38) mm and one stretch of 5.6–6.6 mm near (32–37, 40–44) mm. The upstream pair crosses the split between the 3V3_A pour and the layer-3 ground near (14, 84) mm over about 0.7 mm. The rest of the missing copper is via clearance.
  - Module pairs (full speed, 12 Mb/s, edges of 4 ns or more): the gaps are not significant at this speed [E].
  - Upstream pair (high speed, 480 Mb/s): a 0.7 mm crossing is electrically short next to the edge, whose rise length on FR-4 is about 10 mm or more [E]. The remaining concern is the return current, which must jump between the 3V3_A pour and ground. No 3V3_A-to-ground capacitor sits within 5 mm of the crossing; the nearest are C402 (100 nF, 3V3_B) at 22.5 mm and C501 (100 nF, 3V3_A) at 28.6 mm [C, placement file and netlist].
  - Bench: steps 2.4e and 2.4f of INC-S31-TP (gate G-HUB) record the upstream speed and check error-free transfers. If high speed misbehaves, the upstream link is forced to full speed for now.
  - Next board version: ground on layer 3 under both pairs, or a 3V3_A-to-ground stitching capacitor at the crossing.

### Slot buses: I²C, UART and TDM {#sec-interfaces}

- **I²C and ID.** The ID EEPROM (AT24CS02 at 0x50, SOT-23-5 pinout confirmed against Microchip DS20006330A Table 2-1) is powered from SLOT3V3 and has no pull-ups on the card (the motherboard has 4.7 kΩ). The card branch (TCA9517 to the TCA9555) is limited to 100 kHz, because 400 kHz is not guaranteed through the buffer [D, S31-REV-002]. INT_N is pulled low by a 2N7002 whose on-resistance is not specified at 3.3 V, so its low level is a bench check (at most 0.3 V) [D].
- **UART.** The slot transmit line (pin 8) reaches both modules' RX0 through 220 Ω (R107) with a 100 kΩ pull-up. Both modules' TX0 lines meet in an open-drain AND of two SN74LVC1G07 buffers (U104, U105) with a 1 kΩ pull-up (R119) on pin 10. A module in reset leaves its TX line high-impedance, so the other module still talks [C, scenario 9]. The rise time at 4 Mbaud must stay at or below 60 ns (gate G-UART) [D, review F1].
- **TDM.** Bus A (IO38/39/40, module pads 49–51) and bus B (IO45/46/47, pads 55–57) reach both modules through 220 Ω series resistors R101–R106 at the header. The time constant is 4.8 ns against the 40.7 ns half period at 12.288 MHz [C, C16]. The first release uses 8 × 16 slots at 6.144 MHz; 8 × 24 at 9.216 MHz and 8 × 32 at 12.288 MHz are offered only after the bench (gate G-TDM) [D, S31-REQ-001].
- **TDM legs on layer 3.** Four TDM nets use short layer-3 legs (22.5–56.5 mm in total per net, each run at most 25 mm), cross the layer-4 USB pair only at 90°, and have a ground via within 1 mm of every layer change except three reviewed waivers [C, S31-CHK-004].

### Module land pattern and the centre-pad fix {#sec-land}

The U301/U401 footprint copies the ESP32-S31-WROOM-3U pinout and land exactly, so both module types fit. On 12 Dec 2026 the land was re-checked against Espressif's drawing (datasheet v0.7, pre-release, 3 Sep 2026, Fig. 11-2) and the centre ground pad was corrected (review items E1 and E2):

- 9 square centre pads of 1.8 mm, turned 45°, on a 2.35 mm pitch; the pin-1 corner of the first pad is cut by 0.919 mm, as drawn [D].
- The 9 vias that sat inside the centre pads were removed. 40 ground vias of 0.30/0.45 mm per module now sit in the gaps between the centre pads, tented, outside every pad [C, S31-CHK-006].
- Layer 1 has a 6.5 mm square ground fill under the centre. The centre pads have 0 mask expansion (mask equal to copper); the other 98 pads keep +0.0508 mm [C].
- The 98 edge and corner pads match Fig. 11-2 within 0.002 mm [C].

The datasheet is a pre-release; a change in the final datasheet would need a re-check (OPEN).

### Assembly: placement, reflow, paste and hand-fitting {#sec-assembly}

- **Placement file.** 116 parts, all top side. The 40 parts not fitted by design (the two modules, 7 capacitors, 2 transistors, 5 resistors and 24 test pads) are left out of the CPL so JLCPCB cannot place them [C, S31-CHK-010]. Rotations were checked in JLCPCB's preview: all 30 polarised parts PASS, including U501 (QFN-24 at 90°, its pin-1 mark at the right corner) and the four LEDs (anode on pad 1) [C, S31-CHK-008]. All capacitors are ceramic and have no polarity.
- **Reflow.** JLCPCB Economic assembly uses a fixed 255 ± 5 °C profile. Every fitted part has a published rating of 260 °C or more, except the CH334F, for which WCH publishes no reflow peak or moisture level (JLCPCB lists it as MSL 3) [D]. It is on the order-day question list. The parts are not baked before assembly, by the project lead's decision of 13 Dec 2026 (OPEN until the hub works on the bench).
- **U501 vias under the centre pad (review E6, severity 3).** Four 0.30 mm vias sit inside U501's 2.90 mm centre-pad mask opening and under its single 2.24 × 2.24 mm paste window [C, Gerber; the order notes round it to 2.23 mm]; they are open on top and covered on the bottom. Solder may run into them, and small solder bumps under the bottom mask near (38.5, 71) mm are possible; nothing sits there. Pass on the bench: the hub enumerates and the CH334F side fillets look good. Next board version: four paste windows that avoid the vias, or filled and plated-over vias [D, S31-REV-008]. The centre pad is U501's only ground connection [C, netlist], so the joint matters.
- **Module lands.** JLCPCB puts no paste on the module lands (review S31-P2; the paste layer has no opening there [C, S31-CHK-010]). The project lead fits both modules by hand with a separate 0.10–0.12 mm land-pattern stencil (centre pads at 50–60 % paste) and hot air or a hot plate [D, S31-LAY-001]. The lands are 5.0 mm apart, so paste is printed on both lands before either module is placed (review S31-P1). Parts keep at least 3.02 mm and 3.04 mm clear around the lands so the stencil lies flat; two alignment dots per land (1.0 mm copper, 2.0 mm mask opening) locate it [C].
- **Centre pads optional.** The edge and corner pads are soldered; the centre pads may be soldered too (paste or solder on the 9 diamond pads). The gap vias are tented and outside the pads, so they do not take solder. Their mask ring is only 0.11–0.13 mm (review E3, accepted); with hand soldering, use a little more solder [D, order notes].
- **Inspection without X-ray.** Each module has test pads for 3V3, EN, IO61 (boot), TX, RX and USB D+/D− (TP301–TP307, TP401–TP407). A resistance or diode test on these pads finds shorts only: each pad's net also reaches other parts on the card (for example EN reaches C303, Q301 and Q302; USB D+ reaches R307 and the hub), so an open module pad still gives a reading [C, netlist]. The joints are proven by looking (module flat, no bridges) and by function: the module boots (ROM boot text on the UART), answers EN and BOOT, and enumerates on USB (INC-S31-TP stages H and 2). The ground and centre pads cannot be proven without X-ray; the heat test (gate G-HEAT) is the indirect check.
- **Text size (review T1, severity 3).** The top text is at JLCPCB's minimum height (1.0 mm, 0.15 mm stroke); this affects legibility only.

### Radio and certification {#sec-rf}

- **RF path.** The u.FL socket is on each module; the card has no RF track. A pigtail (RG1.13, 200 mm for slot S5, 150 mm for slot S7) runs to a rear-panel SMA socket and a 1.9 dBi antenna (VSWR below 1.5) [D, order notes]. Ground is solid under the u.FL corner of each module position [D, S31-MOD-001].
- **Output power.** The EU planning value is 9.5 dBm EIRP including antenna gain and cable loss (cable about 0.5–0.7 dB [E]), because broadcast Bluetooth is treated as non-hopping (10 dBm/MHz) [D, S31-MOD-002]. The Espressif module reaches this without an amplifier. The Inclusia S31 module can give up to about +19 dBm at the u.FL [E]; its chip setting must stay at or below +3 dBm so the amplifier input stays at or below its +5 dBm absolute maximum [D, S31-MOD-001].
- **Module type.** Firmware reads IO2 at boot with the internal pull-up: low means the Inclusia S31 module (pull-down on the module, ratio 0.050–0.097 × VDD against the 0.25 × VDD input-low limit [C, module analysis]), high means the Espressif module [D, S31M-RQ-008]. The transmit-power ceiling and this check must exist in firmware before the first power-up with an amplifier module [D, module risk analysis row 1].
- **Amplifier rules.** The amplifier sleeps while the chip is in reset (S31M-RQ-007); the amplifier module is a transmit-only broadcaster (S31M-RQ-027); harmonics at the u.FL must be at or below −32 dBm at 4.8–5.0 and 7.2–7.5 GHz at the highest output (S31M-RQ-041) [T].
- **Conformity (OPEN).** The Inclusia S31 module is our own radio design and has no module certificate [D, S31M-RQ-081], so the radio conformity of the Hub with it under the EU Radio Equipment Directive is OPEN. The Espressif ESP32-S31-WROOM-3U had no S31 certificate in Espressif's list when the module study was written; once certified, its approval covers only antennas of the tested type and gain, and the Hub still needs its own assessment (OPEN) [D, S31-MOD-002]. A test lab must confirm the classification of the broadcast before any box leaves the team [D].

### Component stress {#sec-stress}

Table: Voltage and temperature stress of the parts with the smallest margins {#tab-stress}

| Part | Stress | Rating | Margin and note |
|---|---|---|---|
| TPS2116 (U202), TLV62569 (U203, U204) | Slot 5 V at most 5.96 V in a 5 V converter fault [D, slot standard]; at most 5.82 V with about 31 µF on the card [D, Power Board answer] | 6 V absolute maximum [D] | 0.18 V with the card's capacitance, 0.04 V at the generic bound; fault case only, normal at most 5.06 V [D] |
| SRV05-4 (U201) | VBUS 5.25–5.5 V [D] | working voltage 5.0 V, breakdown at least 6.0 V [D] | above the working voltage: more leakage (accepted, as with the earlier part) |
| CH334F (U501) | 3V3_A at most 3.554 V [C] | recommended 3.15–3.5 V [D] | 54 mV over the recommended maximum at light load; accepted corner |
| Module (U301, U401) | rail at most 3.554 V [C] | 3.6 V absolute maximum [D] | 46 mV |
| SN74LVC1G07 (U303, U403) | EN discharge at most 15 mA [C] | output low level given up to 16 mA [D] | inside the datasheet test point |
| J201 USB-C socket | air at most 66.9 °C [T] | 80 °C [D] | 13 K |
| X5R capacitors | air at most 66.9 °C [T] | 85 °C [D] | 18 K |
| TLV62569 junction | 101.2 °C busy [C] | 115 °C target (125 °C minus 10 K) [T] | 13.8 K |
| Every fitted capacitor | worst voltage of its net, fault bounds included | 16 V or 25 V [D] | at least 2.7× (Annex B) |

### Simulations {#sec-sim}

Not applicable: no circuit simulation was run for this card. TI gives no usable model of the TLV62569 loop with this load, so the output network is checked against TI's tested capacitor cells and settled by the load-step bench gate (G-STEP) [D, S31-CALC-001].

### Reliability {#sec-rel}

Not applicable at this stage: no failure-rate prediction was made. Long-term stress is covered by the derating checks above (voltage, junction temperature, ambient against part ratings).

## Review findings and decisions {#sec-decisions}

Table: Findings and decisions (made by the project lead, or by the AI-assisted technical lead of the Hub acting for him; see CONTRIBUTORS) {#tab-decisions}

| ID (severity) | Finding | Decision | Re-check |
|---|---|---|---|
| F1–F16 (pre-layout review, 8 Dec) | 16 schematic findings, among them the UART pull-up (F1), hub back-feed (F3), rail level (F4), firmware rules (F6, F7), test pads out of the BOM (F9), the AT24CS02 pinout (F13) | All resolved before layout: R119 1 kΩ; hub in 3.3 V mode; rail kept at 3.35 V with bench test 1.3b; firmware rules written; pinout confirmed against Microchip DS20006330A | pre-layout checks S31-CHK-001 |
| A1, A2 (datasheet check, 9 Dec) | A single gate part (1G09) and B5819W Schottky diodes did not meet the datasheet limits | Two SN74LVC1G07 as an open-drain AND (UART); SN74LVC1G07 buffers on EN | C7 [C] |
| B1–B7 (datasheet check, 9 Dec) | Best-practice items | Approved by the project lead | not needed |
| S31-01 (3) | First flash without a motherboard needs a procedure | AUX1 link to ground plus test pads TP403/TP402 (INC-S31-TP step 2.0) | bench |
| S31-02 (3) | Text in notes drifted from the schematic | Corrected | not needed |
| S31V-1 (3) | Crystal LCSC code differed between files | BOM uses C50430 (load 10 pF) | BOM |
| S31-P1 (3) | Module lands 5.0 mm apart | Print paste on both lands before placing either module | build note |
| S31-P2 (3) | No JLCPCB paste on the module lands | Lands not fitted; paste layer has no opening there | Gerber [C] |
| S1 (routing review) | Single vias on three power feeds | Second via added at each | route check |
| S2 (routing review) | Order notes incomplete | Stack-up, hashes and “upload CPL, not the full CPL” added | not needed |
| S3 (routing review) | Shallow crossings of layer-3 TDM legs with slow layer-4 nets | Accepted: slow lines, every parallel run below 3 mm | not needed |
| S4 (routing review) | Three tented vias inside fiducial mask windows | Moved at least 0.5 mm clear | Gerber difference |
| S5 (routing review) | Ground pour too close to the board edge | Pour edge 0.50 mm; copper at least 0.60 mm from the edge | re-check PASS |
| S6 (routing review) | USB-C socket overhangs the top edge by 1.01 mm | Closed: about 10.9 mm free to the lid; the USB-C port is a service port, used with the lid off | decision log |
| N1 (re-check, 12 Dec) | TDMA_WS and TDMA_DOUT run about 0.65–0.73 mm and 0.95–1.03 mm from the bottom edge (the two sources measure to different edge references) | Accepted for EMC margin only; at least 1 mm in the next revision | not needed |
| B1, I1 (re-check) | Capacitor part number note; DRC time stamp | Added to the order notes | not needed |
| E1, E2 (12 Dec) | Module centre land did not match Fig. 11-2; vias inside the centre pads | Land redrawn; 40 gap vias; mask expansion 0 on the centre pads | S31-CHK-006 PASS |
| E3 (3) | Mask ring of the gap vias only 0.11–0.13 mm | Accepted by design; more solder if the centre is hand-soldered | not needed |
| T1 (3) | Top text at JLCPCB's minimum size | Accepted: legibility only | not needed |
| E6 (3, 13 Dec) | Four vias inside U501's centre-pad paste window | No order change; bench check; fix in the next board version | bench (G-HUB) |
| K2 (order day) | Vias next to pads cannot all be plugged | Via covering “plugged” stays; JLCPCB leaves the vias near pads as drawn | not needed |
| Finish and quantity | Surface finish and number of boards | ENIG (flat pads for the hand-fitted modules); 5 boards, all assembled | not needed |

## Results against the card requirements {#sec-results}

Table: Card requirements and how the design meets them {#tab-results}

| Requirement | Design result | Status |
|---|---|---|
| Outline and slot header per slot standard v0.8 | 65 × 100 mm; 2 × 20 right-angle header on the bottom edge; slot header pins checked against slots S5 and S7 in the routing review | PASS [C] |
| Never feed the slot 3.3 V or 5 V from the card | SLOT3V3 separate; TPS2116 blocks reverse current, at most 0.15 µA leakage into the slot pins [D] | PASS on paper; bench 0.2 and 1.4 |
| Pre-ID current at most 0.35 A | 0.156 A [C] | PASS on paper; bench 2.2 |
| Input capacitance at most 47 µF | at most 31 µF [C] | PASS |
| ID EEPROM at 0x50 on 3V3_SLOT | AT24CS02 fitted; write protection pad TP101 | PASS on paper; bench 3.1 |
| Both modules on both TDM buses | yes, 220 Ω series per line | PASS on paper; bench G-TDM |
| Both modules flashable over one USB-C socket | 2-port hub; each module's own USB-Serial-JTAG | PASS on paper; bench G-HUB |
| Module rail inside 3.0–3.6 V | 3.230–3.554 V [C] | PASS on paper; bench G-RAIL |
| Two module types on one footprint | WROOM-3U land per Fig. 11-2; IO2 strap tells them apart | PASS on paper; bench stage 4 |

## Open items and bench gates {#sec-open}

Table: What only hardware or a test lab can settle (set-ups and pass limits in INC-S31-TP) {#tab-open}

| Gate | Question | Why the files cannot settle it |
|---|---|---|
| G-RAIL | Rails 3.23–3.554 V with no module (light load, C1 + C2), 3.23–3.47 V under load (C1), never above 3.60 V at start-up, at room temperature, hot and cold | Feedback tolerance is given only at 25 °C; the light-load offset depends on the load |
| G-STEP | Load-step dip at most 93 mV; release overshoot at most 3.60 V | No usable vendor model; C4 depends on it |
| G-HOTPLUG | USB VBUS peak at hot-plug at most 5.8 V | Cable and charger behaviour; snubber R211 + C208 ready if needed |
| G-EN | EN at most 0.10 V with RESET_N low, at most 0.3 V hot; release 131–367 ms | Buffer leakage and timing spread |
| G-SWITCH | Slot and USB change-over at 3.65–4.42 V without a rail dip | Mux timing with the real load |
| G-HUB | Hub enumerates both modules; supply at the hub 3.15–3.50 V with module 1 running (3.50–3.554 V recorded as the accepted corner); crystal starts cold; upstream speed and error-free transfers; U501 joints (E6) | Unbaked CH334F (MSL 3); vias in the centre pad; layer-3 gaps under the pairs (accepted for v1.0.0-rc.1) |
| G-BACKFEED | Current into the D+ line of a PC that is off | Hub without VBUS detection |
| G-UART | UART_OUT rise time at most 60 ns at 4 Mbaud | Line capacitance in the slot |
| G-I2C | 10^5 transfers at 100 kHz without error; INT_N at most 0.3 V | Buffer and transistor behaviour at 3.3 V |
| G-SLOTPINS | With the card on USB-C in a switched-off Hub, the 3V3_A pull-ups on slot pins 8, 10, 11, 13 and 37 must not drive current into the motherboard | Motherboard of 10 Dec 2026: per-slot buffers without current when unpowered, about 33 µA in total, no shared line [D, inspector report 2026-12-13]; the final motherboard must keep them (OPEN) |
| G-TDM | 8 × 16 at 6.144 MHz bit-exact for hours; higher formats only if they pass | Real line lengths and ringing |
| G-POWER | 5 V current before the go, busy and peak; values go into the ID record | Real module currents |
| G-HEAT | Buck case at most 105 °C, air at most 66.9 °C, at the transmit cap for 1 h | Board heat spreading |
| G-FIT | Module hand-fit: no short at the test pads, side fillets good, every module function proven (TP H.7) | No X-ray |
| G-RF | Both module types: transmit-power ceiling, conducted power, harmonics pre-scan, range check | Needs the module, firmware and instruments |
| RED (not a bench gate) | Radio conformity under the EU Radio Equipment Directive for both module types | Needs a test lab and the module certificate status |

## Limits of this evidence {#sec-limits}

- No measurement exists. The rail levels, the load step, the hot-plug peak, the hub and all radio values are design assumptions until the bench gates pass.
- The Espressif datasheet of the ESP32-S31-WROOM-3U is a pre-release (v0.7). The land and the electrical limits used here may change with the final datasheet (OPEN).
- The power budget uses 322 mA per module [D, module analysis A4]; the module requirement S31M-RQ-050 states 304 mA worst case at about +19 dBm, so the budget is conservative for the Inclusia S31 module. The Espressif WROOM-3U datasheet lists 340 mA peak at 19 dBm Bluetooth LE [D]. The module study estimates about 347 mA for a module without an amplifier at full chip power, 8 % above the budget value, and about 225 mA at the EU planning EIRP [E, S31-MOD-002]; firmware sets the lower level.
- The CH334F has no published reflow rating and is ordered without a bake (OPEN until stage 2 of the test plan passes).
- The layer-3 gaps under the USB pairs (@sec-usb) were found while writing this report, after the order; the design team accepted them for v1.0.0-rc.1 on 2026-12-13. Their effect on the high-speed upstream link is known only from the bench (G-HUB).
- If buck B fails while buck A runs, module 2 is unpowered while module 1 and the hub run; the card has no protection for this case (OPEN).
- The 66.9 °C ambient is a design value from the whole-box model, not a measurement. J201 and the X5R capacitors would be out of rating at 85 °C.
- No EMC, ESD or radio test exists; they are done on the complete box with a test lab.
- These documents were written from the design records by the design team with AI assistance; the independent reviews listed in @sec-decisions checked the design files, not these documents.

## Annex A: Evidence register {-}

The evidence files are the design repository's internal records and are not part of the public release. The public release carries these documents, the schematic PDF, the order files (Gerber, BOM, CPL), the netlist (ordered as `S31_card_netlist_PADS.txt`) and `data/INC-S31-AR_annexB_capacitor_voltage.csv`.

Table: Evidence IDs and their content {#tab-register}

| ID | Content |
|---|---|
| S31-REQ-001 | Card requirements and decisions, phase 1 (requirements R1–R12, slot standard v0.8 conformance) |
| S31-CALC-001 | Phase 2 worst-case calculations C1–C16 and scenarios 1–9, with the 9–10 Dec 2026 updates (AUX1, part swaps, hub in 3.3 V mode) |
| S31-CALC-002 | Power and junction-temperature script and its output, re-run 10 Dec 2026 |
| S31-CHK-001 | Pre-layout verification report, revision A2 (ERC, netlist against the model, geometry, design rules, BOM, label lint) |
| S31-CHK-002 | EasyEDA design-rule check after save and reopen, with the triage of the accepted items |
| S31-CHK-003 | Route check output of the rc1 board |
| S31-CHK-004 | Layer-3 signal check output |
| S31-CHK-005 | Read-back of copper, vias and silk against the plan; part-pin check |
| S31-CHK-006 | Gerber check of the module land against Espressif Fig. 11-2 |
| S31-CHK-007 | Gerber difference against the previous set; changed-copper distances; back-silk check |
| S31-CHK-008 | JLCPCB placement preview check, 13 Dec 2026, with screenshots |
| S31-CHK-009 | Order-set manifest (file list, hash, counts) |
| S31-CHK-010 | BOM, CPL, paste and drill cross-check made for this report |
| S31-CHK-011 | Layer-3 copper under the layer-4 USB pairs, rendered from the Gerber, made for this report |
| S31-LAY-001 | Layout handover and preparation: stack-up, 90 Ω calculation, design rules, stencil plan |
| S31-DEC-001 | Design decision log, card entries of 8–13 Dec 2026; card layout decision table |
| S31-REV-001 | Independent pre-layout review (F1–F16) and the design response, 8 Dec 2026 |
| S31-REV-002 | Datasheet check of every part (A1, A2, B1–B7), 9 Dec 2026 |
| S31-REV-003 | Independent schematic inspection, 10 Dec 2026 (S31-01, S31-02) |
| S31-REV-004 | Independent part-value and pin check, 11 Dec 2026 (S31V-1) |
| S31-REV-005 | Independent placement inspection, 11 Dec 2026 (S31-P1, S31-P2) |
| S31-REV-006 | Independent routing inspection and re-check, 12 Dec 2026 (S1–S6, N1, B1, I1) |
| S31-REV-007 | Brand silk check, 12 Dec 2026 |
| S31-REV-008 | Independent inspection of the rc1 order set, 12 Dec 2026, 23:01 (E3, T1), and note E6 of 13 Dec 2026 |
| S31-MOD-001 | Inclusia S31 module requirements (INC-S31M-RQ rev 0.3), carrier notes for the S31 Card, module design and risk documents |
| S31-MOD-002 | Radio study for the S31 modules: EU limits, planning EIRP, range, certification notes |
| S31-TP-001 | Card bench test plan, revision 0.2 (9 Dec 2026) |
| S31-TP-002 | Independent bench bring-up guide, 11 Dec 2026, S31 part |
| Datasheets | Espressif ESP32-S31-WROOM-3U v0.7; TI TPS2116, TLV62569, TPS3839, TCA9517A, TCA9555, SN74LVC1G07; WCH CH334 V2.91; Microchip AT24CS02 DS20006330A; SRV05-4 Rev 2.2; HRO TYPE-C-31-M-12; YXC X322512MMB4SI |

## Annex B: Capacitor voltage check {-}

The full table, one row per capacitor group with its net, is `data/INC-S31-AR_annexB_capacitor_voltage.csv`. Nets come from the netlist of the order set. The worst case of each 3.3 V net includes a fault bound: a buck whose high-side switch fails short puts CARD5V (at most 5.96 V) on the rail.

Table: Capacitor voltage summary (26 fitted capacitors; 7 not fitted by design) {#tab-capv}

| Capacitors | Rating | Net | Worst voltage | Ratio | Result |
|---|---|---|---|---|---|
| C101, C102 (100 nF X7R) | 16 V | SLOT3V3 | 5.96 V, fault bound [C] | 2.7 | PASS |
| 10 × 100 nF X7R on 3V3_A; C502 1 µF; C301 22 µF | 16 V; 25 V; 25 V | 3V3_A | 5.96 V, fault bound; 3.554 V normal [C] | 2.7; 4.2; 4.2 | PASS |
| 4 × 100 nF X7R on 3V3_B; C401 22 µF | 16 V; 25 V | 3V3_B | 5.96 V, fault bound; 3.554 V normal [C] | 2.7; 4.2 | PASS |
| C201 (1 µF X5R) | 25 V | SLOT5V | 5.96 V in a converter fault [D] | 4.2 | PASS |
| C202 (1 µF X5R) | 25 V | VBUS | 5.8 V bench limit [T] | 4.3 | PASS (gate G-HOTPLUG) |
| C203, C204, C206 (10 µF X5R) | 25 V | CARD5V | 5.96 V [C] | 4.2 | PASS |
| C303, C403 (1 µF X5R) | 25 V | M1_EN, M2_EN | 5.96 V, fault bound; 3.554 V normal [C] | 4.2 | PASS |
| C208, C209, C210, C304, C305, C404, C405 | not fitted | VBUS_SNB, feedback, module USB | not applicable | not applicable | n/a |

The X5R 22 µF parts lose capacitance under DC bias; that affects the buck loop (C13), not the voltage stress, and is covered by gate G-STEP.

## Colophon {-}

- **Document**: INC-S31-AR revision 1.6, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-S31-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub S31 Card v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-S31-AR, revision 1.6). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos. The independent design review was a separate AI-assisted reviewer that only read the design files. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. Radio conformity is not established (@sec-rf).
