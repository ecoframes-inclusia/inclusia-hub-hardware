---
doc_id: INC-AIN-AR
title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked before the first order of v1.0.0-rc.1, with every result traced to its source"
doc_type: Design analysis report
board: "Audio IN Card v1.0.0-rc.1 (three XLR inputs with 48 V phantom, one headset mic input, TDM output)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio IN Card v1.0.0-rc.1 (back silkscreen “INCLUSIA AUDIO IN CARD / REV A 2026-12”)"
revision: "1.6"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Independent AI-assisted review of the first draft, 13 Dec 2026 (REVIEW_r1.0.md), and a second-model review (Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026); every point checked against the design files; a second round with the BOM and the netlist, 14 Dec 2026 (REVIEW_r1.1.md)"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio IN Card v1.0.0-rc.1” (schematic INC-AIN-SCH, PCB INC-AIN-PCB; a copy of the as-ordered design), https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Before ordering, the Audio IN Card was checked file by file: netlist, part list, placement file and
  Gerber against each other, the 48 V phantom supply and input protection by calculation and simulation,
  and every capacitor against the worst voltage it can see. No open, short or wrong pin was found. A few
  margins are thin; they are stated as known limitations with a bench check. The open questions need the
  bench or a supplier answer. Nothing is measured yet.
keywords: [verification, design review, Audio IN Card, phantom power, IEC 61938, TLV320ADC5140, derating, input protection, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, with the independent review (REVIEW_r1.0.md) and a second-model review (Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026) applied", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Second round of the second-model review (Gemini 4 Neon and Gemini 4 Carbon, with the BOM and the netlist; REVIEW_r1.1.md): microphone load corrected to about 2.2 kΩ, the ID write-protect path documented, test limits for 4.1 and the production test, CMRR, fault and headset-detect steps, phantom wording after resets, registers and terms. No change to the ordered board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Parts change before manufacture (decision IN-22, from the hardware inspector's finding F6 on revision 1.1): R206 is 10 kΩ instead of 100 kΩ and D402/D432/D462 are BAT46W (LCSC C7420332) instead of B5819W, so that diode leakage cannot hold the converter in shutdown. The order of 13 Dec 2026 was cancelled before payment and placed again on 14 Dec 2026 with BOM_v3 and CPL_v3 (D402/D432/D462 at 180° for JLCPCB's part model); the Gerber is unchanged. Design source named: the board in the Inclusia Hub EasyEDA project", by: Inclusia Hub design team, ecn: "IN-22"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, Audio IN card, Rev A, IN_card, PCB1_1, Board1, PCB1, EasyEDA project “Inclusia Audio IN card”, Audio_IN_card_RevA_y11_STEP.zip, SCH_Audio_IN_card_2026-12-14.pdf). The schematic PDF is a new export from the renamed design: title block and one note line per sheet only, no change to parts or connections. No change to the ordered board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Audio OUT Card and Power Board written as their official names. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-AIN-PB, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief", rev: "1.6"}
  - {id: INC-AIN-DS, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Datasheet", rev: "1.6"}
  - {id: INC-AIN-TP, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.6"}
  - {id: INC-AIN-BG, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.6"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

> [!IMPORTANT] **Status: Preliminary. Manufacturing order submitted 2026-12-14; under development; no measured values.** Every value in this report is calculated [C], estimated [E], taken from a datasheet or design document [D], or a target [T]. Unknowns are marked OPEN.

**What the card is.** The Inclusia Hub Audio IN Card v1.0.0-rc.1 is a 65 × 100 mm, 4-layer plug-in card for the Inclusia Hub motherboard. It brings live voices and line sound into the Hub: an audio describer's or interpreter's microphone, a presenter's headset, or the sound from a mixing desk. It has three balanced XLR inputs (IN1–IN3) with switchable 48 V phantom power and a relay-switched pad (−23.2 to −24.4 dB at the converter pin [C]), and one headset microphone input (IN4) with bias. A TI TLV320ADC5140 four-channel converter (U801) sends the four channels to the Hub on the slot's TDM A bus. The card makes its 48 V phantom supply from the slot 12 V (eFuse, boost converter, low-noise regulator) and its 3.3 V from the slot 5 V.

**Result.** The order files agree with each other: the netlist has 188 nets, 770 pins and 316 parts; the BOM and CPL hold the same 295 fitted parts, all on the top side. The hardware inspector (AI-assisted) found 0 opens and 0 shorts in the Gerber copper and no severity-1 or severity-2 item in the version-1 order set (13 Dec 2026, 06:04); its check of the JLCPCB form and the version-2 files (13 Dec 2026, 17:13) gave SUBMIT-OK with nothing to fix (inspector report AUDIO_IN_jlc-form_20261213-1713, @sec-inspector). Every polarised part sat the right way round in JLCPCB's placement preview (63 of 63 checked; 14 parts have no polarity). The phantom supply stays inside IEC 61938 limits with tolerances: 45.9–48.4 V open circuit, 47.15 V nominal [C]. In a hot-plug short with phantom on, the converter pin stays at or above −0.218 V against its −0.3 V absolute maximum [C, simulation]. The 12 V input stays under the 0.25 A card budget in the worst fault (all six phantom legs shorted): about 242 mA [C], a thin margin, so the staggered phantom start is a mandatory firmware rule. Every fitted capacitor meets the 80 % voltage derating rule in normal operation; the tightest are the six 47 µF 63 V input capacitors at 79 % (Annex B); the effective capacitance of the 100 V ceramic capacitors under DC bias and the reverse voltage on the 47 µF capacitors are OPEN.

**Known limitations, accepted for v1.0.0-rc.1** [D, AIN-DEC IN-18]: the phantom regulator has about 1.9 V of headroom in the worst case; the pad-mode common-mode rejection can fall to about 40 dB against a 50 dB target; the XLR pins need about 11–13 s, not 10 s, to fall below 5 V after phantom off; an open feedback resistor R319 would run the boost converter open-loop; a deliberate short on the 51 V rail is not a case v1.0.0-rc.1 must survive. Each is described in its section and listed in @sec-open.

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. The evidence has three kinds:

1. **Checks of the design files**: netlist, bill of materials (BOM), placement file (CPL), Gerber and drill files, compared with each other, with the part datasheets and with the slot standard. These are exact.
2. **Calculations and simulations** with part tolerances (voltage windows, currents, timing, temperatures, fault cases). Each names its inputs.
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and in the test plan INC-AIN-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist of the order set | 188 nets, 770 pins, 316 parts (295 fitted, 21 not fitted by design); before layout: 188 of 188 expected nets and 50 pin rules | [C] AIN-NET, AIN-PRE |
| Gerber copper net check | 215 copper nets, 849 pads, 1132 plated joins: 0 opens, 0 shorts. It counts every separate copper area, including pads on no named net, so it is higher than the netlist's 188 nets | [C] AIN-INS |
| EasyEDA design-rule check after reopen | 1686 items, 0 connection errors; all spacing items reviewed and accepted (@sec-layout) | [C] AIN-ORD |
| 48 V spacing | 0 copper gaps below the 0.20 mm project floor; smallest bare 48 V pad gap 0.287 mm, inside TI's own regulator land | [C] AIN-INS, AIN-ORD |
| BOM against CPL | 80 lines, 295 parts (BOM_v3); CPL 295 rows, all top side, the same designators | [C] this report |
| JLCPCB BOM match and placement preview | 80 of 80 lines matched (BOM_v3); 77 polarised parts: 63 PASS, 14 bidirectional, 0 FAIL (a preview only; the three BAT46W checked again at 180°) | [C] AIN-JLC |
| Converter shutdown line ADC_SHDNZ | changed before manufacture (IN-22): R206 10 kΩ and BAT46W gate diodes; 2.87 V at 75 °C with typical diode leakage, against the 2.0 V input-high minimum | [C] this report; [D] AIN-DEC |
| 5 V current | 166 mA before the motherboard's “go” (limit 0.35 A); 109 mA busy | [C] AIN-CALC |
| 12 V current, channel bleeders counted | about 179 mA with three 10 mA microphones; about 242 mA with all six legs shorted (limit 0.25 A) | [C] AIN-CALC, this report |
| Phantom supply | 45.9–48.4 V open circuit, 47.15 V nominal (48 ± 4 V); 6.78 kΩ per leg, legs matched within 0.2 % | [C] this report, AIN-PRE |
| Hot-plug short with phantom on | converter pin ≥ −0.218 V (absolute maximum −0.3 V) | [C] AIN-CALC (simulation) |
| Known limitations, accepted for v1.0.0-rc.1 | regulator headroom about 1.9 V; pad CMRR about 40 dB worst case (target 50 dB); XLR pins below 5 V after 11–13 s (target 10 s) | [C] this report; [D] AIN-DEC IN-18 |
| Capacitor voltage, worst case | 70 fitted capacitors; lowest margin 1.27× (47 µF 63 V at 49.5 V); 3 shield capacitors OPEN | [C] Annex B |
| Junction temperatures at 35 °C room + 15 K box | at most 73 °C (3.3 V regulator in a 5 V supply fault); at least 42 K below the 115 °C limits (rating − 10 K) | [E] AIN-CALC |
| Hardware inspector, order set version 1 (06:04) | PASS, no severity-1 or severity-2 item (BOM and CPL version 1, 78 lines, 292 parts) | [D] AIN-INS |
| Hardware inspector, JLCPCB form and version-2 files (17:13) | SUBMIT-OK (inspector report AUDIO_IN_jlc-form_20261213-1713) | on file |
| Relays and parts without a reflow rating | relay terminals rated 250 °C against JLCPCB's 255 ± 5 °C; JLCPCB asked to hand-solder or confirm: OPEN | [D] AIN-RFL, AIN-ORD |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project of the Inclusia Hub: Audio IN Card schematic (slot interface, logic power, 48 V supply, phantom switches, inputs 1–3, converter, expander, mechanics) and PCB, layout state “y11”.
- Order set of 13 Dec 2026, exported 03:55–04:00: Gerber archive (401,546 bytes, SHA-256 `0da7a179d60acac6…`), netlist (188 nets), and the BOM and CPL of version 2 (BOM_v2: 79 lines, 295 parts; CPL_v2: 295 rows). Version 2 adds only the three pad relays K501/K601/K701 to the version-1 files, so that JLCPCB fits them (AIN-ORD). Version 3 of 14 Dec 2026 is the one ordered: BOM_v3 (80 lines, 295 parts) changes R206 to 10 kΩ and D402/D432/D462 to BAT46W, and CPL_v3 turns these three diodes to 180° for JLCPCB's part model (@sec-shdnz, @sec-jlc; AIN-DEC IN-22). The Gerber archive and the netlist did not change.
- Copper of the exported board: hash `4a45165736eea328` over 188 nets, equal to the saved board [C, AIN-ORD].
- Board: 65.000 × 100.000 mm (outline Gerber), 1.6 mm thick, 4 layers, JLCPCB stack-up JLC041611-7628, 1 oz outer and inner copper, FR-4 as ordered TG135 (the requirements asked for TG155), ENIG finish, green mask, white silk, vias plugged, no impedance control ordered [D, AIN-JLC]. JLCPCB Economic assembly on the top side only.
- ENIG reason: 0.5 mm WQFN-24 (TLV320ADC5140, U801) and 0.45 mm VQFN-10 (TPS259470, U301) need a flat finish.
- Not fitted by design (DNP), 21 parts (316 − 295): the 15 bare test pads TP1001–TP1016 except TP1008 (removed), and C308, C313, R317, R501, R601, R701.
- Vias: the layout plan asked for tented vias; the order uses JLCPCB's plugged vias, as tented was not offered for this build [D, AIN-JLC].

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target or limit set by the design team, the slot standard or a requirement. [M] measured: none yet. A number without a marker is a count or a file fact. OPEN means not known yet. Requirements decided by the project lead are cited as [D]; requirements still proposed are cited as [T].

### How the checks were made

- **The design team's own scripts** check the design independently of EasyEDA: a static worst-case calculation (15 checks), a boost converter design check, a cycle-by-cycle boost load-step model, a circuit simulation of the input protection (four fault cases), a stress table checked with the circuit-design stress tool (41 rows), design-rule tests on the drawn values (13 rules, each mutation-tested with a planted fault), an electrical rule check and a netlist check against the design model (AIN-CALC, AIN-PRE).
- **The independent schematic review** (phase 4, 10 Dec 2026) was a separate AI-assisted reviewer that read the schematic, BOM and calculations. Its findings A1–D6 and questions Q1–Q9 are in @sec-review.
- **The hardware inspector (AI-assisted)** is a separate AI-assisted checker that reads only the exported files. It checked the routed board early (12 Dec 2026, 08:34) and the order set with the version-1 BOM and CPL (13 Dec 2026, 06:04), with a Gerber net check, spacing, via, edge, silkscreen and BOM/CPL checks. Its check of the filled JLCPCB form with the version-2 files (13 Dec 2026, 17:13) is in the inspector report AUDIO_IN_jlc-form_20261213-1713 (@sec-inspector).
- **The JLCPCB order pages** were checked on 13 Dec 2026: the BOM match and the placement preview against our pin-1 positions (@sec-jlc).
- **Checks made for this report**: BOM against CPL and netlist designators; drill counts from the Gerber archive; every fitted capacitor mapped to its nets from the netlist (Annex B); the scripts re-run on 13 Dec 2026; and a few new calculations, each marked “this report”: the phantom window on TI's typical reference, the channel bleeders in the 12 V budget, the pad-mode common-mode rejection over every tolerance corner, the discharge times, the eFuse and supervisor windows with resistor tolerances, the TDM timing table, the input capacitance and the 12 V start-up current. @sec-sims lists the models and @sec-files the files.
- **The independent review of this report** (13 Dec 2026) re-derived its numbers; every point was checked against the design files before a value was changed, and the design decisions it led to are in the decision log (AIN-DEC IN-18).

### Derating and thermal rules used {#sec-rules}

- **Voltage derating:** a capacitor or semiconductor may use at most 80 % of its voltage rating in the worst case, that is rating ÷ worst voltage ≥ 1.25. Other default limits of the stress tool: 90 % of an absolute maximum, 80 % current, 60 % power, 80 % pulse power, 70 % pulse energy [D, AIN-CALC].
- **5 V capacitors:** rated at least 10 V, because the slot 5 V can reach 5.96 V in a converter failure [D, slot standard v0.8.1].
- **Thermal:** every part at least 10 K below its temperature rating at 35 °C room temperature plus a 15 K rise inside the box (local ambient 50 °C) [D, AIN-REQ; box rise E].

### Abbreviations

Table: Abbreviations used in this report {#tab-abbr}

| Term | Meaning |
|---|---|
| ADC | Analogue-to-digital converter (here the TLV320ADC5140) |
| BOM | Bill of materials (part list) |
| CCM, DCM | Continuous and discontinuous conduction mode of the boost converter |
| CMRR | Common-mode rejection ratio of a balanced input |
| CPL | Component placement list (position and rotation of each part) |
| DNP | Do not populate: a footprint left empty by design |
| DRC, ERC | Design-rule check, electrical rule check |
| eFuse | Electronic fuse: a switch with current limit, under- and overvoltage cut-off |
| EIN | Equivalent input noise |
| ENIG | Electroless nickel, immersion gold (pad finish) |
| EP | Exposed pad under a chip package |
| ESD | Electrostatic discharge |
| HV050 | The design rule for 48 V nets (0.5 mm target spacing, 0.20 mm floor) |
| Ioff | Partial power-down: an input or output that draws no current while its chip is unpowered |
| LDO | Low-dropout linear regulator |
| MLCC | Multilayer ceramic capacitor |
| OVLO, UVLO | Overvoltage and undervoltage lockout |
| OVP | Overvoltage protection |
| P48 | 48 V phantom power as defined by IEC 61938 |
| PGA | Programmable gain amplifier |
| SYNC | The 400 kHz clock from the Hub that sets the boost switching frequency |
| TDM | Time-division multiplexed audio bus |
| THD | Total harmonic distortion |
| TVS | Transient voltage suppressor diode |
| X5R, X7R, C0G | Ceramic capacitor types (C0G has almost no voltage or temperature coefficient) |

## Design-file checks {#sec-filechecks}

@tab-filechecks lists the checks of the design files. Details are in the topic sections.

Table: Checks of the netlist, BOM, CPL, Gerber and drill files {#tab-filechecks}

| Check | Evidence | Result |
|---|---|---|
| Electrical rule check, netlist against the design model, design-rule tests, BOM, label check (before layout, after the phase-4 fixes) | AIN-PRE | ERC 0 errors, 0 warnings; 188 of 188 nets and 50 pin rules; design rules 13 of 13, each caught a planted fault; BOM PASS (78 lines, 292 fitted); label check 0 [C] |
| Netlist of the order set (13 Dec 2026, 03:55) | AIN-NET | 188 nets, 770 pins, 316 parts [C, this report] |
| BOM_v3 against CPL_v3 and the netlist | AIN-ORD, this report | the same 295 designators in BOM and CPL, all top side; the 21 netlist parts not in the BOM are exactly the DNP list; 70 fitted capacitors [C] |
| BOM_v2 and CPL_v2 against version 1 | AIN-ORD | exactly 1 BOM line and 3 CPL rows added (K501, K601, K701), copied from the full placement file [C] |
| BOM_v3 and CPL_v3 against version 2 | AIN-ORD, AIN-DEC IN-22 | 3 BOM lines changed (R206 to the 10 kΩ line; D402/D432/D462 on a new BAT46W line; D303 alone on the B5819W line), 80 lines, 295 parts; 3 CPL rows changed (D402/D432/D462 rotation 0° → 180°); nothing else [C] |
| EasyEDA project against the order files, 14 Dec 2026, after its part data were set to BOM_v3 | AIN-ORD | BOM (295 designators, same LCSC parts), CPL (positions, sides; rotations except the three 180° diodes), Gerber geometry of all 14 files and the netlist (188 nets) equal to the order files [C] |
| Copper of the export against the saved board | AIN-ORD | copper hash `4a45165736eea328` (188 nets) equal; 4068 tracks, 540 vias, 316 parts after reopen [C] |
| EasyEDA design-rule check after save and reopen | AIN-ORD | 1686 items, 0 connection errors; spacing items reviewed and accepted (@sec-drc) [C] |
| Gerber net check | AIN-INS | 215 copper nets, 849 pads, 1132 plated joins: 0 opens, 0 shorts [C] |
| Drill files | AIN-INS, this report | 592 plated holes: 540 vias (47 of 0.20 mm, 493 of 0.30 mm) and 52 through-hole pins (40 of 1.02 mm for J101, 12 of 1.00 mm for the four input headers) [C] |
| Outline and edge copper | AIN-GBR | outline 65.000 × 100.000 mm; inner pours 0.350 mm from every edge (rule 0.30 mm); outer copper at least 0.394 mm [C] |
| Back silkscreen | AIN-GBR | texts read correctly from the back; the QR code decodes; 0 of 2025 QR modules wrong in the back view [C] |
| JLCPCB BOM match and placement preview | AIN-JLC | 80 of 80 lines (BOM_v3); 63 PASS, 14 bidirectional, 0 FAIL; the three BAT46W checked again at 180° [C] |

## Analysis by topic {#sec-analysis}

### Power budget and in-rush {#sec-power}

**Topology.** The slot 5 V (J101 pins 2 and 4) feeds the relay coils and, through a 10 Ω and 10 µF filter (R202, C203), the TPS7A2033 3.3 V regulator (U201). A TPS3808G01 supervisor (U202) watches the slot 5 V; it holds the converter in shutdown and forces every phantom channel off when the 5 V stays below 4.11–4.44 V (4.27 V nominal) for about 1–2 s, because the switch gates hold their charge through a shorter dip (@sec-feed); it releases at 4.57 V or less [C, this report: TI's ±2 % threshold and 1.5–3 % hysteresis with the 1 % resistors; the design notes gave 4.11–4.41 V]. The slot 3.3 V (3V3_SLOT, pins 1 and 17) feeds the ID EEPROM, the slot side of the I²C buffer and the ID write-protect pull-up R101, which also reaches the expander through R102 (@sec-backfeed). The slot 12 V (pin 15, through a jumper on the motherboard) feeds only the phantom supply, through the eFuse U301 (@sec-efuse).

@tab-budget compares the card's currents with the slot limits.

Table: Power budget against the slot limits {#tab-budget}

| Rail | Limit | Card value | Result |
|---|---|---|---|
| 5 V before the hub's “go” | ≤ 0.35 A [D, slot standard] | 166 mA, including a 0.13 A in-rush allowance; relays and LEDs off [C] | PASS |
| 5 V busy | ID record 120 mA | 109 mA: 3.3 V loads 43 mA, three relay coils 63 mA, bleeder 2.3 mA [C] | PASS |
| 5 V peak | ID record 300 mA | covers the busy load and the 3.3 V soft start [C] | PASS |
| 3V3_SLOT | ≤ 5 mA [D] | ≤ 4 mA: EEPROM and buffer side A [C] | PASS |
| 12 V, three 10 mA microphones | 0.25 A budget [D]; ID record busy 180 mA [D, AIN-CALC §8.4] | about 179 mA at 11.7 V with the channel bleeders (163 mA without them) [C, this report] | PASS, 28 % margin to the budget; about 1 mA under the ID-record busy value (OPEN) |
| 12 V, all six legs shorted | 0.25 A [D]; ID record peak 250 mA | about 242 mA with the channel bleeders (227 mA without them) [C, this report] | PASS, about 3 % margin |
| 5 V input capacitance | ≤ 47 µF [D] | 20.1 µF on the slot 5 V and behind the 10 Ω filter; 33.8 µF with the 13.7 µF on 3V3 behind the soft-started 3.3 V regulator [C, this report] | PASS either way (whether the 13.7 µF counts is OPEN) |
| 12 V input capacitance | ≤ 120 µF [D] | 10 µF before the eFuse; about 25.6 µF behind it, charged under soft start [C, this report] | PASS |

**The 12 V figure with the channel bleeders.** The calculation script (re-run 13 Dec 2026) counts one 47 kΩ bleeder on P48. The phase-4 review added a 47 kΩ bleeder on each switched channel (R411, R441, R471). They draw about 1.0 mA each whenever a channel is on, with microphones as well as into shorts. At V51 51.5 V, 89 % efficiency and 11.7 V input the three add about 15 mA: about 179 mA with three 10 mA microphones and about 242 mA with all legs shorted, both with P48 at the top of its window (48.4 V) [C, this report]. The earlier hand figure of 249 mA in the design notes also stays below 0.25 A. The ID record states 180 mA as the 12 V busy current [D, AIN-CALC §8.4]; it was set from an earlier figure of 164 mA without the channel bleeders (163 mA in this report) and now leaves about 1 mA. The stated 180 mA stays for v1.0.0-rc.1, because it still covers the calculated worst case with P48 at the top of its window; the measured current replaces it after the production test (INC-AIN-TP) [D, AIN-DEC IN-19]. The margin to the 0.25 A budget is thin and was accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18]. **Firmware requirement (mandatory)** [D, AIN-DEC IN-18]: switch phantom on one channel at a time, using the hardware soft start, and the next channel only after the previous one has settled (at least 1.5 s apart [D, AIN-FW]). Bench tests 2.9 and 5.2 check it.

**Input capacitance.** On the slot 5 V the card has 10.1 µF directly and 10 µF behind the 10 Ω filter (20.1 µF). Behind the 3.3 V regulator there are 13.7 µF on 3V3, charged by the regulator's 0.75–1.15 ms soft start during the slot ramp, which gives 33.8 µF in all, the figure INC-AIN-DS also quotes. The converter's internal-regulator capacitors (22.2 µF) are charged only when firmware wakes the converter [C, this report]. Both figures are below the 47 µF limit. The slot standard does not say whether capacitance behind a soft-started regulator counts towards the 47 µF; it is listed as a minor OPEN point.

**In-rush.** 3.3 V start-up: about 13.7 µF × 3.3 V ÷ 0.75 ms ≈ 60 mA at most [C, this report]. 12 V start-up: the eFuse stays off until 10.1–10.8 V (@sec-efuse), then ramps its output at about 0.43 V/ms [D/C, AIN-DSR]. The boost converter then charges about 15.4 µF to 51 V in its 36 ms soft start; the input current at the end of the ramp is about 0.11 A [C, this report], under the eFuse limit and the 0.25 A budget. Each phantom channel ramps with a time constant of about 1.07 s [C], so switching a channel on adds a few milliamperes at 48 V.

### 12 V eFuse {#sec-efuse}

The TI TPS259470A (U301) protects the shared motherboard 12 V rail from a card fault. @tab-efuse lists its settings.

Table: eFuse settings {#tab-efuse}

| Function | Setting | Result |
|---|---|---|
| Current limit | RILM 6.8 kΩ | 0.416–0.562 A [C, AIN-CALC]; above the 0.25 A card budget, below the motherboard headroom as accepted in review B9 |
| Fault timer | CITIMER 1 nF | about 0.84 ms typical, 0.51–1.45 ms over tolerances [C] |
| Output ramp | CdVdt 4.7 nF 50 V | about 0.43 V/ms typical [C]; TI asks for a capacitor rated at least VIN + 5 V [D] |
| Undervoltage | 470 kΩ / 22 kΩ / 39 kΩ string, 1 % | on at 10.45 V nominal, 10.1–10.8 V worst case; off at 9.5 V nominal, 9.2–9.9 V [C, this report: TI thresholds 1.183–1.223 V rising, 1.076–1.116 V falling, with the 1 % resistors] |
| Overvoltage | same string | off at 16.3 V nominal, 15.8–17.0 V worst case; back on below 14.4–15.5 V [C, this report] |
| Fault mode | “A” variant, auto-retry | retries about every 110 ms until the fault clears [D, TI TPS25947 data sheet SLVSFC9C] |
| Status | FLT to expander P1.5; 12V_OK divider (100 kΩ / 39 kΩ, 1 %) to P1.1 | 12V_OK high 3.23–3.51 V at 11.7–12.3 V with the 1 % resistors (3.37 V at 12.0 V), 0 V with the eFuse off [C, this report] |
| Dissipation at 0.25 A | 45 mΩ maximum on-resistance | 2.8 mW, about 0.2 K rise [C] |

The eFuse's AUXOFF pin is not used as a “12 V good” signal, because its low level with no 12 V is not guaranteed below the expander's 0.99 V input threshold [D, AIN-DSR]; the divider on the eFuse output gives a defined 0 V instead. A short on V51 or its capacitors is not limited by the boost converter (it is a direct diode path from 12 V), so the eFuse is the only limit for it; this was accepted in review B9 (@sec-review).

### Phantom supply: boost converter {#sec-boost}

**Design.** A TI LM51551 controller (U302) with an IRLML0100 switch (Q302), a 330 µH shielded inductor (L301, SMDRI127-331MT), an SS1H10 diode (D301) and a 0.10 Ω current-sense resistor makes about 51 V (V51) from the slot 12 V. A TPS7A4001 regulator (U303) follows it and makes P48 (@sec-feed). @tab-boost gives the operating point from the design script (re-run 13 Dec 2026).

Table: Boost converter operating point (11.7 V in, 46 mA out) {#tab-boost}

| Item | Value | Note |
|---|---|---|
| Output V51 | 50.29–51.51 V [C] | divider 499 kΩ / 10.0 kΩ, 0.1 % |
| Duty cycle | 0.779 at 11.7 V [C] | below the controller's maximum duty (about 0.80; a TI question is OPEN) |
| Inductor ripple | 98 mA peak to peak (41 %) [C] | peak current 288 mA; inductor saturation 1.9 A [D] |
| Current limit | 0.93–1.07 A [C] | the eFuse limit (0.416–0.562 A) acts first |
| Slope compensation | 9357 V/s needed, 14112 V/s available [C] | about 66 % of the limit |
| Gate charge × frequency | 1.8 mA [C] | far below TI's 35 mA rule [D] |
| Current-sense filter | 100 Ω / 100 pF, 10 ns [C] | shorter than the 164 ns minimum on-time |
| Output ripple | 51 mV peak to peak at 2.0 µF effective; 101 mV at 1.0 µF [C] | 3 × 2.2 µF 100 V fitted (C314–C316); the effective value at 51 V is OPEN |
| Efficiency | 91.1 % [C] | 89 % used in the budget |
| Soft start | 36 ms with 0.47 µF [C] | long enough to start without reaching the current limit [C] |
| Start-up | 8.41–9.61 V [C] | masked by the eFuse undervoltage lockout (10.1–10.8 V) |

**Switching frequency and SYNC.** The RT resistor (56 kΩ, 1 %) sets about 388 kHz free-running; TI states the tolerance only at other RT values (±10 % to ±15 %), so with ±15 % and the resistor tolerance the free-running frequency is 325–450 kHz [C, this report]. The Hub's 400 kHz SYNC clock locks the converter so that its switching products do not beat with other cards. The controller accepts a sync clock within +25 % / −30 % of its typical free-running frequency [D, TI LM5155/LM51551 data sheet SNVSB75E], that is about 272–485 kHz [C]; the slot range of 360–440 kHz fits [D, slot standard]. The SYNC low level at the controller's UVLO/SYNC tap is 1.044–1.139 V, inside its 0.7–1.37 V window [C]. Since review B8, SYNC is AC-coupled (C322 1 nF, clamp D303): a SYNC line stuck high or low decays to “gate low”, so the converter free-runs instead of stopping (bench test 2.7).

**Loop.** The right-half-plane zero sits at about 26.3 kHz; the crossover was placed at about 5.26 kHz [C]. The script asks for RCOMP ≈ 5.2 kΩ and CCOMP ≈ 35 nF; 5.1 kΩ, 33 nF and a 100 pF high-frequency capacitor are fitted [C, D]. **No phase or gain margin was computed.** A cycle-by-cycle model of the fitted values (13 Dec 2026) gives, for a V51 load step 0 → 45 mA at 3.0 µF effective: a dip of 1.01 V, an overshoot of 0.65 V at load release and settling within 3.12 ms [C]. The bench limits are 1.5 × these values, rounded (dip 1.5 V, overshoot 1.0 V, settling 4.7 ms) [T, AIN-TST]; the model stays inside them at 1.5 µF and 4.0 µF effective (worst 1.16 V dip, 0.77 V overshoot, 3.85 ms) [C]. At light load (below about 7–16 mA) the converter runs in DCM; TI states no light-load behaviour for this part (OPEN, TI question). Bench test 2.10a measures the step response on every first card. **No loop margin will be measured on v1.0.0-rc.1**: the Bode plot (test 2.10b) needs R319 lifted, which recreates the open-loop case of review B7, and only two assembled cards exist, so it was dropped from the v1.0.0-rc.1 bring-up [D, AIN-DEC IN-18]. This is a known limitation.

**Overvoltage.** The controller stops switching at 107–113 % of its feedback reference (0.99–1.01 V) [D, TI LM5155/LM51551 data sheet SNVSB75E]. With the drawn 499 kΩ / 10.0 kΩ divider this is 53.8–58.2 V [C, this report]; the stress table and Annex B use the more conservative 58.8 V (113 % of the 52 V design target) [C, AIN-CALC]. Review B7 found that an open feedback top leg runs the converter open-loop, because the overvoltage protection is sensed on the same pin. The 0 Ω injection link R318 was removed, which removes one way this can happen. **An open R319 (499 kΩ, 0603) would still do it**, and no independent clamp was added: V51 could then rise above 60 V within milliseconds, and further at light load, towards the 100 V rating of the boost parts [E]; this is faster than a bench supply limit or an operator can react. This is a known limitation, accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18]. The guards are the unpowered check of the V51 divider (test 0.2d, about 509 kΩ) and watching V51 at the first 12 V power-up on a current-limited supply (INC-AIN-TP). Next version: an independent over-voltage clamp [D, AIN-DEC IN-18].

**Thermal.** The boost corner dissipates about 0.40 W in normal use and 0.49 W with all legs shorted (inductor 52 mW, switch 80 mW, diode 57 mW, controller 27 mW, sense resistor 4 mW, divider 13 mW, phantom regulator about 170–260 mW) [C, AIN-PRE]. Estimated temperatures: switch 56 °C, controller 60 °C [E].

### Phantom regulator, feed and switching {#sec-feed}

**P48.** The TPS7A4001 (U303) with a 392 kΩ / 10.0 kΩ 0.1 % divider gives 47.15 V nominal from the typical 1.173 V reference, and 45.9–48.4 V over TI's ±2.5 % overall accuracy and the 0.1 % divider: 1.173 V × (1 ± 2.5 %) × (1 + 392 kΩ ÷ 10.0 kΩ) [C, this report; D, TI TPS7A4001 data sheet SBVS162B: reference 1.161 / 1.173 / 1.185 V minimum / typical / maximum], inside IEC 61938's 48 ± 4 V [D]. The design notes first took the 1.161 V minimum reference as the nominal and gave 45.4–47.9 V; that window was too low by about 0.5 V. **Headroom.** V51 is 50.3–51.5 V [C], so the worst-case headroom (V51 minimum minus P48 maximum) is about 1.9 V, below the 2.0 V of the project's own design rule DR1 [C]. TI's accuracy condition (input at least 2 V above the nominal output, 49.15 V) is met with about 1.1 V to spare, and the dropout is far smaller than the headroom (TI: 290 mV typical at 20 mA [D]; the design notes allow up to 1.3 V [E, AIN-CALC]), so the regulator stays in regulation. The margin is thin; it was accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18], and bench test 2.4 measures P48 and V51 on each card. Next version: a 390 kΩ top resistor or a higher V51 [D, AIN-DEC IN-18]. TI specifies the ±2.5 % accuracy only up to 24 V input, because of package dissipation at full load [D]; the card dissipates at most about 0.27 W, so the figure is kept with an OPEN note (low risk).

**Output capacitor.** TI requires more than 4.7 µF on the regulator output for stability [D]. Review A1 found only 4.4 µF nominal and asked for at least 10 µF effective at 47 V. The fix fitted four 2.2 µF 100 V X7R capacitors (C317–C320, 8.8 µF nominal) [D]. **Their effective value at 47 V is not known** (the MLCC DC-bias data is OPEN). If the 45 % factor used for the boost output also applies here, the effective value would be about 4.0 µF, below TI's minimum [C, this report]. The fitted part is Murata GRM32ER72A225KA35L [D, BOM]; its DC-bias curve is OPEN. Bench test 2.17 (load step 1 → 40 mA, no ringing) is the gate. A card that rings waits for the next version or for a third party to fit more capacitance; adding a capacitor by hand on the project's own bench is not a fix path [D, AIN-DEC IN-18].

**Noise bypass.** A 10 nF 100 V capacitor from P48 to the feedback pin (C321, review B1) puts a zero at about 41 Hz, so the regulator's noise is not amplified by its 40× feedback gain in the audio band [C]. TI's noise figure with 10 nF is 60–100 µVrms at the reference output voltage [D]; the noise at 47 V is not stated (OPEN).

**Current limit.** All six legs shorted plus the bleeders draw about 47 mA from P48 [C, this report]. TI states a 309 mA typical current limit, largely independent of the output voltage [D, SBVS162B §7.3.1], far above 47 mA; the 51 mA minimum in the electrical table applies to 7–9 V input only. The question is closed [D, AIN-DEC IN-18]. Regulator dissipation in this case is about 0.27 W, junction about 68 °C [C, this report].

**Reverse protection.** A BAT46WJ Schottky diode (D302) from output to input, the regulator's reverse diode, keeps the regulator's output-above-input voltage small when the 12 V is removed with P48 charged. TI's limit is +0.3 V; no diode guarantees ≤ 0.3 V at the expected current (about 0.25 V typical at 1 mA, 25 °C [D]). OPEN (TI question); bench test 2.13. After the 12 V is removed, P48 falls below 5 V in about 1.0 s with every channel off; with channels on, and their switches assumed to stay on, the coupling capacitors hold P48 up for about 5–7 s [C, this report]. Bench test 2.14 measures both cases. D302 is chosen for this slow discharge; its rating for a short on V51, where P48's capacitors would discharge through it into the short, is not checked (@sec-open).

**Feed resistors.** Each leg has three 2.26 kΩ 0.1 % 1206 resistors in series: 6.78 kΩ per leg [D, BOM]. Hot and cold legs match within 0.2 % worst case [C, design rule DR8], inside IEC 61938's 0.4 % [D]. The requirement text asks for “6.81 kΩ ± 0.1 %” [D, AIN-REQ]; 6.78 kΩ is 0.44 % below that value. The design-rule test accepts 6.70–6.90 kΩ. This is a wording point only: the requirement text will be changed to the designed and ordered value, 6.78 kΩ per leg [D, AIN-DEC IN-18]. With one leg shorted, each resistor dissipates 113 mW, 45 % of its 0.25 W rating [C]. The source resistance of a phantom channel is 3.39 kΩ (both legs in parallel); the short-circuit current is at most 7.15 mA per leg (48.4 V ÷ 6.77 kΩ), 14.3 mA per channel [C, this report].

**Switching and ramp.** Each channel has a ZXMP10A13F P-channel switch (Q401, Q431, Q461) driven by an MMBT5551 from the expander. A 20 kΩ / 75 kΩ divider, a 470 kΩ resistor, a 2.2 µF capacitor and a BZT52C12 zener set the gate drive to −9.5 to −10.4 V over the P48 window and the turn-on time constant to about 1.07 s [C]; the zener limits the gate voltage to 12.6 V at most [D]. Since review B5, the supervisor's RESET removes every switch's base drive through D402/D432/D462 on a 5 V brown-out. The gate then discharges through R401 + R403 (490 kΩ) into C401 with a time constant of about 1.1 s, so phantom goes off only after about 1–2 s of reset, when the gate voltage reaches the switch's −2 to −4 V threshold [C, this report; D, Diodes ZXMP10A13F]. A shorter dip leaves phantom on, and an expander that kept its bits keeps the channel on afterwards (@sec-open). After a longer loss the expander resets, its pull-downs hold phantom off, and the channel stays off until firmware switches it on again.

**Discharge after phantom off.** Since review B2, a 47 kΩ bleeder per channel discharges the XLR pins after phantom off. The target is below 5 V within 10 s [T, AIN-REV B2]. Each pin discharges through its 47 µF coupling capacitor, the bleeder, the feed pair and the input network: the time constant is 4.8–5.0 s with nominal capacitors, so the pins fall below 5 V after about 11 s, and after up to about 13 s with capacitors at +20 % [C, this report]. **The 10 s target is not met by the calculation.** This was accepted for v1.0.0-rc.1 with a safety rule [D, AIN-DEC IN-18]: after phantom off, wait at least 15 s and measure below 5 V on the XLR pins before touching them. Bench test 2.15 measures the time on each card. Next version: bleeders of about 33 kΩ, with the 12 V budget checked again [D, AIN-DEC IN-18].

**Phantom rail sense.** P48_OK (100 kΩ / 7.5 kΩ) goes to expander P1.2: 3.14–3.45 V over the P48 window, 3.29 V nominal [C, this report]. The threshold of about 33 V was accepted (review Q8), and firmware also watches the eFuse FLT [D, AIN-PRE].

### Converter shutdown line ADC_SHDNZ {#sec-shdnz}

**Circuit.** ADC_SHDNZ is the converter's shutdown input (U801 pin 14), high to run. It joins the supervisor's open-drain output (U202 pin 6), the pull-up R206 to 3.3 V and the cathodes of D402, D432 and D462; each anode goes to the base of a phantom level shifter (Q402, Q432, Q462). There is no capacitor on the net [D, AIN-NET]. In normal running the three diodes are reverse biased by about 3 V, and their leakage flows through R206.

**Finding.** The hardware inspector's check of revision 1.1 (finding F6) showed that this leakage could hold the converter in shutdown with the first parts [D, AIN-INS]. The B5819W's typical reverse current at about 1 V is 4.5 µA at 25 °C and 55 µA at 75 °C [D, CJ B5819W datasheet, graph read]. With three diodes and the 100 kΩ pull-up, ADC_SHDNZ would sit at about 1.95 V at 25 °C, below the converter's 2.0 V minimum input-high level [D, TI SBAS892; C, this report]. The fault is safe (no audio, phantom off), but the card would not work, above all in the warm box.

**Change before manufacture (decision IN-22).** R206 is 10 kΩ, and D402/D432/D462 are BAT46W (LCSC C7420332, same SOD-123 footprint; reverse current at most 0.3 µA at 1.5 V and 25 °C) [D, AIN-DEC; Hongjiacheng BAT46W]. A 10 kΩ pull-up alone was not enough: it would push more B5819W leakage into the switch bases, which would reach 0.40 V at 55 °C and 0.67 V at 65 °C while the expander is not yet set up (20 kΩ to ground per base), enough to start a phantom channel with no command [C, this report].

Table: ADC_SHDNZ high level with typical diode leakage; 3 × typical leakage in brackets [C, this report] {#tab-shdnz}

| Parts | 25 °C | 40 °C | 55 °C | 75 °C |
|---|---|---|---|---|
| B5819W, R206 100 kΩ (first design) | 1.95 V (0.18 V) | 0.44 V | – | – |
| B5819W, R206 10 kΩ (not chosen) | – | – | 2.69 V (1.48 V) | – |
| BAT46W, R206 10 kΩ (as ordered) | 3.29 V | – | 3.19 V | 2.87 V (2.02 V) |

With the BAT46W the bases stay at or below 0.28 V at 75 °C [C, this report]. R206 has no timing role: the release delay comes from the supervisor's delay capacitor (12–28 ms), and the diode capacitance gives a rise time constant of about 3 µs with 10 kΩ [C]. The supervisor sinks at most 1.23 mA (0.33 mA for R206 plus about 0.3 mA through each base with phantom commanded on); its low output is at most 0.4 V at 1 mA [D, TI TPS3808; C]. The cost: while the supervisor holds RESET, each base sits at the supervisor's low output plus the BAT46W drop (at most 250 mV at 0.1 mA), about 0.05–0.08 V more than with the B5819W [D, Hongjiacheng BAT46W; E]. Bench step 5.3b of INC-AIN-TP records it, and the next version adds 10 kΩ base-emitter resistors (@sec-open).

JLCPCB's part model of the BAT46W is drawn the other way round from the B5819W's, so CPL_v3 places the three diodes at 180° (@sec-jlc).

### Common-mode rejection {#sec-cmrr}

The target is CMRR ≥ 60 dB at 1 kHz [T, AIN-REQ]. The converter's own CMRR is 60 dB typical, with no minimum [D, TI TLV320ADC5140 data sheet SBAS892A]. Review B3 found by worst-case arithmetic with 1 % parts: 28.6 dB in pad mode at 1 kHz, about 34 dB in microphone mode at 50 Hz (from the ±20 % 47 µF capacitors), and about 32 dB at 50 Hz from the ±10 % 2.2 µF coupling capacitors. The fix made the pad resistors 0.1 % (R514/R516 and their mirrors, 4.3 kΩ and 470 Ω); the review's targets for the bench are ≥ 50 dB in pad mode and 60 dB in microphone mode [T].

**This report repeated the pad-mode arithmetic** with the fitted parts: pad pair 0.1 %, the 2.2 kΩ discharge resistor and the 1.2 kΩ + 1.0 kΩ clamp resistors 1 % [D, BOM], the converter input at 10 kΩ per leg, equal on both legs (TI gives the 10 kΩ per pin, INxP and INxM [D, SBAS892A]). Every combination of tolerance extremes on the hot and cold legs was tried; the largest gain difference is about 1 %, that is **about 40 dB worst case** (39.1–40.5 dB for a converter input of 7–13 kΩ) [C, this report]. The first draft gave 43.7 dB; that figure leaves out the tolerance of the clamp resistors. With the discharge resistor at 0.1 % the worst case would be 42.8 dB; with the discharge and both clamp resistors at 0.1 %, about 48 dB [C, this report]. TI does not specify how well the converter's input impedance matches between the two pins of a channel; a mismatch there adds to these figures (OPEN). Typical boards are expected to be about 10 dB better than the worst case [E, AIN-REV B3]. **The worst case is below the 50 dB pad-mode bench target.** The target stays [T]; this was accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18], and bench test 4.13 measures the real value on each card. Next version: the pad network is retuned for CMRR [D, AIN-DEC IN-18]. Microphone-mode CMRR at 1 kHz depends on the microphone and cable and was not computed (OPEN). Bench test plan: 1 Vrms common mode at 50 Hz and 1 kHz in both modes (AIN-TST).

### Pad, levels and headroom {#sec-levels}

The converter's full scale is 2 Vrms differential, +8.2 dBu at its pins [D/C]. @tab-levels summarises the level plan.

Table: Level plan {#tab-levels}

| Case | Value | Marker |
|---|---|---|
| Pad loss at the converter pin, including the discharge resistor and the clamp resistors into 7–13 kΩ | −23.2 to −24.4 dB | [C] design rule DR11 |
| +24 dBu line in pad mode | at most +0.8 dBu at the pins, 7.4 dB under full scale | [C] |
| Pad input impedance | about 9.5 kΩ differential | [C] |
| Maximum input without the pad | target about +6 dBu or more before clipping [T]; 0 dBFS at about +9.7 to +10.7 dBu at the XLR, 0 dB gain, low-impedance source | [T]; [C, this report] |
| Microphone load (pad out) | about 2.2 kΩ differential at the lowest converter input impedance, 7 kΩ per pin (2.17 kΩ without the 22.5 Ω series resistor, 2.21 kΩ with it); about 2.3 kΩ at the typical 10 kΩ per pin. Each leg: the 6.78 kΩ feed, the discharge resistor 2.2 kΩ, the clamp path 2.2 kΩ into the converter pin, and the pad divider R514 + R516 (4.77 kΩ), which stays on node R in mic mode. Revision 1.0 gave 2.8 / 2.95 kΩ without the pad divider [C, this report; AIN-NET] | [C] |
| Condenser microphone, 10 mV/Pa, 94 dB SPL, 42 dB gain | −6.4 dBFS | [C] |
| Dynamic microphone, 1.5 mV/Pa, 94 dB SPL, 42 dB gain | −22.9 dBFS | [C] |
| Low-frequency response | −2.41 dB at 20 Hz, −0.67 dB at 40 Hz | [C] |

**Level without the pad.** In microphone mode the signal reaches the converter through the series resistors R2 (1.2 kΩ + 1.0 kΩ) into the converter input of 7–13 kΩ per pin, with the 2.2 kΩ discharge resistor and the 22.5 Ω series resistor ahead of them: a loss of 1.5–2.5 dB (1.8 dB at the typical 10 kΩ) [C, this report]. 0 dBFS at the converter (+8.2 dBu) therefore needs about +9.7 to +10.7 dBu at the XLR from a source of 50 Ω or less. The requirement's “about +6 dBu” was an early figure from the converter full scale alone [D, AIN-REQ]; it is kept as the minimum target, which the card meets by calculation with about 4 dB to spare. A 600 Ω source adds about 1.7 dB of loss. Bench test 4.16.

The −3 dB point lies below 20 Hz as asked. The ±0.5 dB flatness target does not hold below about 40–50 Hz with these coupling capacitors and the converter's 12 Hz digital high-pass filter [C]; the two targets of the requirements cannot both hold at 20 Hz, so this is a target note, not a defect. Distortion: the target is THD ≤ −70 dB at 1 kHz, +4 dBu, line mode [D, AIN-REQ]. The bench reads THD+N with TDM at 8 × 32, because in line mode a +4 dBu tone sits at about −28 dBFS, where 16-bit samples alone would limit THD+N to about −70 dB [C, this report; INC-AIN-TP 4.2]. Estimates: clamp-diode leakage −87 dB at a 55 °C card (−77 dB at 70 °C), TVS capacitance at node A about −75 dB at 1 kHz from a 600 Ω source, X7R coupling capacitor about −73 dB at 20 Hz [E/C, AIN-CALC]. Bench tests 4.2 and 4.3.

### Noise {#sec-noise}

By the project lead's decision, the card uses the TLV320ADC5140 as it is, with no preamplifier [D, AIN-REQ decision D1]. The noise target is therefore the converter's own: about −111 dBu A-weighted at 42 dB gain, read from TI's typical plot [D]; no guaranteed figure exists (OPEN). Resulting signal-to-noise ratios at 94 dB SPL: condenser 71 dB(A), dynamic 55 dB(A) [C]. A dynamic microphone is used with a phantom-powered inline booster [D, D1]. The 2.2 kΩ clamp resistors add about 6 nV/√Hz, far below the converter [C].

**Phantom noise.** P48 noise and the boost ripple are common mode. They reach the differential input only through the feed and input mismatch: about 3 × 10⁻⁵ of the rail noise, that is about 30 nV per 1 mVrms on P48, against the converter floor of about 2.1 µV [C, AIN-CALC]. The boost ripple (50–100 mV peak to peak before the regulator [C]) is far above the audio band; the regulator's rejection at 400 kHz is not stated by TI (OPEN). The target is ≤ 10 µVrms differential at the microphone pins [T]; bench tests 2.16 and 4.5. Crosstalk (≤ −80 dB [T]) was not computed (OPEN, bench).

### Input protection and ESD {#sec-protection}

**Chain per XLR leg** (from the connector inwards): ferrite bead and 470 pF 250 V C0G to ground; SMBJ58CA bidirectional TVS (standoff 58 V, clamp 93.6 V at 6.41 A [D]); 47 µF 63 V coupling capacitor (C1); 3 × 7.5 Ω pulse-rated 1206 resistors (R1, 22.5 Ω); the pad relay (Omron G6K: common to node A, normally closed to the pad, normally open direct); node A with an SMF5.0CA TVS (clamp 9.2 V at 21.7 A [D]) and the 2.2 kΩ discharge resistor; 2.2 µF 50 V X7R coupling capacitor (C2); 1.2 kΩ; a BAT54S clamp pair to ground and 3.3 V; 1.0 kΩ; a second BAT54S pair; the converter pin [D, AIN-CALC].

The simulation of the drawn values (1.2 kΩ + 1.0 kΩ clamp split) covered four cases. @tab-protection gives the results.

Table: Input protection simulation, drawn values {#tab-protection}

| Case | Converter pin | Stress | Marker |
|---|---|---|---|
| S1 phantom switched on | 1.34–1.58 V; no clamp current | — | [C] |
| S2 phantom on with a microphone drawing 10 mA | 1.36–1.49 V; no clamp current | — | [C] |
| S3 hot leg shorted to pin 1 with phantom up (use case 6) | minimum −0.189 V; −0.218 V with a cold-diode margin of 30 mV; maximum 1.967 V | R1 49.9 mJ, 1.65 A peak (64 % of its single-pulse curve); node-A TVS at most 16.9 mJ | [C] |
| S4 phantom switched off with a microphone connected (use case 8) | 1.15–1.42 V; no clamp current | — | [C] |

Use case 7 (phantom on into a line source) was not simulated as its own case; it is bounded by the feed: at most 7.15 mA per leg into a short [C, @sec-feed]. The converter's absolute maximum is −0.3 V [D]. In S3 the Schottky clamps keep the converter's internal ESD diodes off. TI gives no injection-current limit for these pins (OPEN, TI question). Bench tests 3.1–3.5.

**ESD.** The requirement is ±8 kV air and ±4 kV contact on the XLR and headset contacts (IEC 61000-4-2) [D, AIN-REQ]. The XLR legs rely on the ferrite, the 470 pF capacitor and the SMBJ58CA at the connector. The headset microphone line and the plug-detect line each have an H5VND5B diode (D801, D802; rated ±30 kV, 20 pF maximum [D]); the plug-detect diode was added after review B10. The plug-detect line has no series resistor [D, AIN-NET]. Cable shields connect to the chassis at the XLR; on the card each shield goes to ground through a 4.7 nF 100 V C0G capacitor with a DNP 0 Ω option [D]. No ESD calculation or test exists: OPEN, bench test 3.8 (last in the bring-up order).

**Hot-plug.** Cables are plugged at the XLR during shows with phantom on [D, AIN-REQ]. Case S3 covers the worst short. The other channels are not affected because each channel has its own feed and switch; the 12 V stays at or below the budget even with every leg shorted (@sec-power).

### Back-powering and powered-off-safe lines {#sec-backfeed}

The slot rule S-52 says that a card must not be powered through its signal lines while the motherboard keeps driving them [D, slot standard]. Review B4 found that BCLK and WS went into the converter through 220 Ω only; with the card unpowered they could push about 12 mA per line into the converter's pins and back-power the card's 3.3 V. @tab-backfeed lists each line from the motherboard after the fix.

Table: Lines from the motherboard and their powered-off behaviour {#tab-backfeed}

| Line (J101 pin) | Card part | Powered-off behaviour |
|---|---|---|
| TDM A BCLK (12), WS (35) | SN74LVC2G34 buffer U104 on the card 3.3 V, then 33 Ω | Ioff ±10 µA at 0–5.5 V with no supply [D, TI SN74LVC2G34 data sheet SCES359K] |
| ID write protect (slot 3.3 V, pins 1 and 17, through R101 10 kΩ and R102 1 kΩ) | expander U901 pin P1.6 (EXP_WP) | with the card 5 V off, at most about 0.3 mA flows into the unpowered expander pin [C, 3.36 V ÷ 11 kΩ]; TI gives no rating at VCC = 0 (OPEN). ID_WP then sits near that pin's clamp voltage, so the ID memory may not be write-protected while the card 5 V is off. Bench 1.6 records it. Decided: v1.0.0-rc.1 as ordered; the Hub writes the ID memory only in a programming mode with the card 5 V on; the next version pulls WP to the memory's own supply [C, this report; AIN-NET; D, AIN-DEC IN-21] |
| TDM A DIN (38), card output | 220 Ω from the converter output | limits current; the motherboard input has a 100 kΩ pull-down (review B6) [D] |
| Slot I²C SDA (3), SCL (5) | TCA9517A buffer U102, side A on 3V3_SLOT | high impedance when unpowered; no number given by TI (OPEN, minor) [D] |
| INT_N (16), card output | SN74LVC1G07 open-drain buffer U103 | Ioff ±10 µA [D, TI SN74LVC1G07 data sheet SCES296AG]; no card pull-up on the line |
| SYNC_400K (7) | 100 Ω, 1 nF coupling, FET gate | a FET gate cannot back-feed [D] |
| ID SDA (27), SCL (28) | AT24CS02 EEPROM on 3V3_SLOT | powered by the slot 3.3 V, so never back-fed [D] |

Bench test 1.6 checks this with 3V3_SLOT on, the card 5 V off and the TDM clocks running: no back-feed above 0.5 mA, card 3.3 V below 0.3 V [T].

**The 12 V sense lines into the expander.** 12V_OK (R306 100 kΩ / R307 39 kΩ) and P48_OK (R324 100 kΩ / R325 7.5 kΩ) feed expander inputs P1.1 and P1.2. With the card powered, 12V_OK reaches at most about 4.84 V just before the eFuse cuts off at 17.0 V (17.0 V × 39.39 kΩ ÷ 138.39 kΩ with 1 % resistors), and P48_OK at most about 3.45 V [C, this report]. Both are inside the expander's 5.5 V input rating for its 5 V tolerant ports and its −0.5 to 6 V absolute maximum [D, TI TCA9535 SCPS201F]; above VCC, TI notes only a rise in supply current [D]. If the card's 5 V is off while 12 V stays on (a fault; the slot brings 12 V up after 5 V [D, slot standard]), the dividers can push at most about 0.12 mA (12.3 V ÷ 100 kΩ) and 0.48 mA (48.4 V ÷ 100 kΩ) into the unpowered expander [C, this report]. TI gives no input rating at VCC = 0, so whether this back-feeds the card 3.3 V is OPEN; bench test 1.6b records it.

### TDM timing {#sec-tdm}

The first release runs 8 slots × 16 bits at 48 kHz (BCLK 6.144 MHz); the card is designed for 8 × 32 bits at 12.288 MHz, where the card's clock-to-output time must be at most about 49 ns [D, slot standard ID record]. @tab-tdm adds up the path at 12.288 MHz.

Table: Clock-to-output budget at 12.288 MHz {#tab-tdm}

| Part of the path | 20 pF on DIN | 60 pF on DIN | Marker |
|---|---|---|---|
| Buffer U104, 3.3 V, −40 to 125 °C | 4.6 ns | 4.6 ns | [D] |
| 33 Ω into the converter clock pin (about 10 pF) | 0.7 ns | 0.7 ns | [E] |
| Converter BCLK to data out, maximum | 18 ns | 18 ns | [D] at 25 °C, 20 pF |
| 220 Ω into the DIN load, full 10–90 % rise (2.2 τ) | 9.7 ns | 29 ns | [C] |
| **Total, conservative** | **33 ns** | **52 ns** | [C, this report] |
| Total with the DIN step to its 50 % point (0.69 τ) | 26 ns | 32 ns | [C, this report] |

The budget holds for a DIN load up to about 50 pF even with the conservative rise-time method [C]. TI gives the converter delay only at 25 °C and 20 pF, with no minimum (hold) value, and allows at most 50 pF on the pin [D]. **Motherboard load.** The motherboard design gives its DIN load at the slot pin as about 10 pF [E, AIN-DEC IN-18]: a 30 mm inner-layer stripline, two vias, a 100 kΩ pull-down stub and one SN74LVC1G125 buffer input of about 4 pF, with no series resistor. With 10 pF the path is about 28 ns [C, this report]; with the card's own pin and trace added it stays inside the 20 pF column, about 33 ns or less against the 49 ns budget. **12.288 MHz is therefore the plan** [D, AIN-DEC IN-18]. The load is an estimate until bench test 5.5 confirms it. If that test fails at 12.288 MHz, the fall-back is the first-release format at 6.144 MHz, where the bit period is twice as long [C]; this is a note for the firmware, not a design change. Bench test 5.5 runs both formats for 30 minutes with 0 bit errors.

### I²C and ID {#sec-i2c}

- The card's chips sit behind a TCA9517A buffer (U102): side A to the slot bus (3V3_SLOT, motherboard 4.7 kΩ pull-ups), side B to the card (card 3.3 V, 4.7 kΩ pull-ups R103/R104) [D].
- Addresses: TCA9535 expander 0x24, converter 0x4E [D, AIN-FW]. Neither is in the slot standard's reserved list [D]. The ID EEPROM (AT24CS02) is on the separate ID bus at 0x50 and 0x58.
- Side B carries only the converter and the expander, which pull below the buffer's 0.45 V input threshold (expander 3 mA at 0.4 V) [D, AIN-DSR]. Rise time on side B: 0.8473 × 4.7 kΩ × 50 pF ≈ 0.2 µs, inside the 0.3 µs of 400 kHz mode [C]. The ID bus runs at 100 kHz [D].
- The EEPROM's write protection is driven from expander P1.6 through 1 kΩ, so the ID record can be written without rework (review C1).
- Expander reset state: all phantom, pad and LED outputs low; firmware writes the output registers before the direction registers, so configuration cannot switch phantom on [D, AIN-FW]. The expander has no reset pin; review B5 made the phantom switches hardware-gated by the 5 V supervisor (@sec-feed).

### Thermal {#sec-thermal}

The thermal rule asks for every part at least 10 K below its rating at 35 °C room plus 15 K box rise [D/E, AIN-REQ]. @tab-thermal lists the estimates.

Table: Estimated temperatures at a 50 °C local ambient {#tab-thermal}

| Part | Estimate | Limit (rating − 10 K) | Marker |
|---|---|---|---|
| TPS7A2033 3.3 V regulator, 5 V supply fault 5.96 V | 73 °C | 115 °C | [E] (115 mW × about 200 K/W) |
| TPS7A4001 phantom regulator, all legs shorted | 68 °C | 115 °C | [C, this report] (0.27 W × 66.7 K/W [D]) |
| LM51551 controller | 60 °C | 115 °C | [E] |
| IRLML0100 boost switch | 56 °C | 140 °C | [C] |
| TLV320ADC5140 converter | 55 °C | 115 °C | [C] (0.15 W × 32.6 K/W [D]) |
| TPS259470A eFuse | 50.2 °C | 140 °C | [C] |
| 47 µF electrolytic capacitors (C1) | ≤ 55 °C case (bench limit) | rating 105 °C [D, JIERR RV series data sheet] | [T] |

The 15 K box rise is an estimate; the whole-box thermal run is planned as a gate before the enclosure is made (OPEN). The six 47 µF electrolytic capacitors sit at the input side, away from the boost corner; at 55 °C their estimated life is 14.6 years at 12 hours a day, 7.3 years at 65 °C [C, AIN-PRE]. The hardware inspector asked to confirm their 105 °C rating in the maker's datasheet: the JIERR RV series data sheet gives −40 to +105 °C and 2000 h at 105 °C for the fitted RV63V47M6X8 [D]; closed. Bench test 0.7 checks that the fitted part is this one. The clamp diodes are kept cool because their leakage sets part of the distortion (@sec-levels).

## Component stress and derating {#sec-stress}

The stress table has 41 rows covering every power part, the input protection and the fault cases; all 41 pass [C, AIN-CALC]. The tightest rows are listed in @tab-stress.

Table: Tightest rows of the stress table {#tab-stress}

| Part | Case | Stress / rating | Use | Limit |
|---|---|---|---|---|
| C1 47 µF 63 V electrolytic | phantom maximum at the switch (49.5 V simulation base, above the 48.4 V window) | 49.5 V / 63 V | 79 % | 80 % |
| TPS7A2033 input | 5 V converter fault, after the 10 Ω filter | 5.53 V busy (43 mA through the filter); about 5.9 V at light load / 6.5 V absolute maximum [C] | 85 % busy; about 92 % at light load, above the rule: a fault case only, below the absolute maximum, accepted for v1.0.0-rc.1; next version: a clamp or a part with a higher input rating [D, AIN-DEC IN-21] | 90 % |
| SMBJ58CA standoff | phantom maximum, no signal | 48.4 V / 58 V | 83 % | 100 % (standoff) |
| SMBJ58CA standoff | phantom maximum plus a +24 dBu line (8.7 V peak per leg) | 57.1 V / 58 V | 98 % | 100 % (standoff) |
| G6K relay coil | 5 V converter fault | 5.96 V / 7.5 V | 79 % | 80 % |
| Converter pin, negative | hot short, cold | 0.218 V / 0.3 V | 73 % | 100 % (never exceed) |
| R1 pulse | coupling-capacitor dump on a hot short | 64 % of the single-pulse curve | 64 % | 80 % |
| Node-A TVS energy | hot short | 16.9 mJ / 232 mJ (290 mJ × 0.8 at 70 °C) | 7 % | 70 % |
| Boost switch and diode reverse voltage | OVP | 59.7 V / 100 V | 60 % | 80 % |

**Fault case outside the table.** If the phantom regulator's pass element failed short, P48 would follow V51 (at most 51.5 V). The C1 capacitors would then see 51.5 V, 82 % of their 63 V rating: inside the rating, but above the 80 % derating limit [C, this report]. The SMBJ58CA would be at 89 % of its standoff voltage, and at 60.2 V (above its standoff) with a +24 dBu line on top. This single-fault case is not in the design's stress table; it is listed for the review (@sec-open). A 100 V-rated part (JIERR RV100V47M8X10, 8 × 10.5 mm) was found during part selection but not chosen [D, AIN-DSR].

**TVS margin.** The SMBJ58CA row at 98 % is not in the design's stress table [C, this report]. Above its standoff voltage a TVS starts to leak, which would add distortion before it adds risk. This was accepted for v1.0.0-rc.1 with a bench check [D, AIN-DEC IN-18]: test 3.7 records THD+N at +24 dBu with phantom on and off; a rise with phantom on points to TVS leakage. Next version: a 64 V standoff TVS [D, AIN-DEC IN-18].

**Reverse voltage on C1.** With phantom off, C1 sees about 0 V DC and up to about 0.7 V reverse at +24 dBu and 20 Hz; the maker states no reverse rating (OPEN) [C/D, AIN-DSR].

## Schematic review: phase-4 findings {#sec-review}

The independent review (AI-assisted, 10 Dec 2026) graded its findings 1 (must fix) to 4 (note). All were closed before layout; @tab-review lists the outcomes. Decisions were made by the design team under the project lead's delegation and are in the decision log (AIN-DEC).

Table: Phase-4 findings and outcomes {#tab-review}

| ID | Rank | Finding | Outcome |
|---|---|---|---|
| A1 | 1 | Phantom regulator output capacitance below TI's minimum | 4 × 2.2 µF 100 V fitted (C317–C320); effective value at 47 V OPEN (@sec-feed) |
| B1 | 2 | No noise bypass on the regulator feedback | C321 10 nF 100 V fitted |
| B2 | 2 | 47 V left on the XLR pins after phantom off | 47 kΩ bleeder per channel (R411, R441, R471); below 5 V after 11–13 s [C], accepted with a wait-and-measure rule (@sec-feed) |
| B3 | 2 | CMRR far below target | pad resistors 0.1 %; bench targets ≥ 50 dB pad, 60 dB microphone; worst case about 40 dB, recomputed in @sec-cmrr |
| B4 | 2 | TDM back-feed into the unpowered converter | SN74LVC2G34 Ioff buffer U104 and 33 Ω |
| B5 | 2 | Phantom safe state on a brown-out relied on the expander alone | supervisor RESET pulls the switches off (D402, D432, D462), after about 1–2 s because of the switch gate time constant (@sec-feed) |
| B6 | 2 | No pull-down on DIN | no change: the motherboard input has 100 kΩ; requirement text to update |
| B7 | 2 | An open in the feedback top leg runs the boost open-loop | R318 removed; the residual case of an open R319 is a known limitation, accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18] (@sec-boost) |
| B8 | 2 | SYNC stuck high stops the boost | C322 1 nF AC coupling and clamp D303: free-run in either stuck state |
| B9 | 2 | The card eFuse can pass up to 0.56 A on the shared 12 V | accepted: inside the motherboard headroom; limit 0.416–0.562 A |
| B10 | 2 | Headset plug-detect line without ESD protection | H5VND5B D802 fitted; no series resistor (netlist: J801.3, D802, R804 and U901.16 only) |
| C1 | 3 | ID record write needed rework | EEPROM write protection from expander P1.6 |
| C2 | 3 | Through-hole parts on economic assembly | fitted by JLCPCB (@sec-assembly) |
| C3 | 3 | Too few test points | test pads added (the later TP1008 was removed again) |
| C4 | 3 | Footprint text and part code differed | fixed; the build script cross-checks them |
| D1–D6 | 4 | Notes and drawing text | fixed or accepted (for example, the phantom LED shows the command, and P48_OK reports the rail) |
| Q1–Q9 | — | Questions | moved to bench tests (Q1 shutdown timing, Q2/Q3 distortion and clamp margin, Q4 relay pulse, Q5 headset ground) or answered (Q6–Q9) |

Later decisions (AIN-DEC): the relays were first planned for hand-fitting and are now in the JLCPCB BOM (@sec-assembly); 48 V spacing 0.5 mm as a target with a 0.20 mm floor (@sec-layout); no vias in SMD pads except the exposed-pad thermal vias and one listed exception; test pad TP1008 removed; the board points of the documentation review (IN-18: limitations accepted for v1.0.0-rc.1, tests 2.10b and 2.20 dropped, the next-version list).

## Layout checks {#sec-layout}

### Design rules and the EasyEDA check {#sec-drc}

The board uses the common Inclusia card rule set: 0.15 mm track and gap, vias 0.30/0.60 mm, with net classes for 12 V and 48 V (0.5 mm target spacing), 5 V, 3.3 V, the TDM clocks (50 Ω on layer 1 over the layer-2 ground), the boost switch node and the analogue input pairs [D, AIN-LAY]. Layer 2 is a solid ground plane.

The EasyEDA design-rule check after save and reopen listed 1686 items, with **0 connection errors** [C, AIN-ORD]. The rest are spacing and width items, all reviewed and accepted: 1532 HV050 items (48 V spacing under 0.5 mm; smallest 0.206 mm), 70 items of the 1 oz copper rule (smallest 0.274 mm), 62 part-to-part spacing items, and 11 + 11 track neck-downs at pads. Since no impedance control was ordered, the 50 Ω TDM class is a geometry rule only; at these clock rates and lengths (clocks 11.1–15.6 mm) this is not critical [C].

### Clearances, including 48 V

- The hardware inspector found **0 gaps below 0.20 mm** on the 48 V class and the boost switch node; 134 gaps lie between 0.20 and 0.40 mm, all on tracks under solder mask or inside one part's own land [C, AIN-INS].
- Bare 48 V pads closer than 0.4 mm: one pair, U303 pin 1 (P48) to pin 2 (feedback) at 0.287 mm, about 47 V across. This is TI's own land pattern for a part rated 100 V; it was accepted [D, AIN-ORD].
- Seven 48 V or 51 V tracks pass another part's bare pad at 0.212–0.325 mm (for example IN3 hot leg to the IN3 shield pad, 0.212 mm); all are at or above the 0.20 mm floor and the tracks are under mask; accepted [C, AIN-ORD].
- The spacing figures from IPC-2221 used to judge bare pads were taken without checking the standard; they are not relied on here (OPEN).
- The boost switch node and its snubber use the 48 V spacing rule; the smallest gap is 0.277 mm, across the snubber resistor itself [C, AIN-ORD].

### Vias

- 540 vias: 493 of 0.30/0.60 mm and 47 small ones of 0.20/0.45 mm, used for input-pair changes of layer, ground returns beside them and dog-bones [C, AIN-INS]. The inspector found no other-net copper within 0.20 mm of a via or 0.30 mm of a through-hole pin on any layer, and no mask web below 0.152 mm.
- One via per power net was checked by current instead of adding a second via: a 0.30 mm via carries about 0.71 A and a 0.20 mm via about 0.53 A at 10 K rise with 18 µm plating [C]. Worst currents: 12 V 0.249 A (2.8× margin), 5 V filter 0.164 A (4.3×), P48 per feed at most 51 mA (at least 10×) [C, AIN-ORD].

### Exposed-pad thermal vias

Vias in SMD pads are allowed only as exposed-pad thermal vias to the layer-2 ground: U801 (converter) 3 × 3, U303 (phantom regulator) 3 (one is just off the pad), U302 (boost controller) 1 [D, AIN-DEC; C, AIN-INS]. One exception is listed: a small via in the pad of R902 pin 1 (a 10 kΩ pull-down on the PH2 control line), where no other route was free. Solder could wick into it; bench test 0.4 compares its resistance with the same circuit on PH1.

### Edge and finger zones

The card has no edge fingers: the slot uses the right-angle header J101 on the bottom edge, and no copper lies within 0.6 mm of the bottom edge [C, AIN-GBR]. The inner ground pours keep 0.350 mm from every edge (rule 0.30 mm), outer copper at least 0.394 mm [C]. The solder side carries only through-hole pins; the upper 20 mm of the solder side is kept free of parts where possible for the enclosure's lid buttons [D, AIN-LAY]. Nothing crosses the rear edge, where the light-pipe fibres sit 1 mm behind the side-view LEDs.

### Analogue routing

No clock or switching line runs within 1 mm (in plan) of any input pair; the clocks have 95 % (layer 1 over layer 2) and 99 % (layer 4 under layer 3) reference copper [C, AIN-INS]. Hot and cold legs are routed side by side on layer 4 for 94–100 % of their length; pair lengths: IN1 77.7/79.1 mm, IN2 36.5/40.2 mm, IN3 11.0/11.9 mm [C]. Length differences up to 3.7 mm do not matter at audio frequencies [C]. A dead 3.3 V stub of about 6.3 mm is left, from R804 on layer 1 through a via to layer 4 [D, AIN-ORD]; it is harmless and moves to the next revision.

## Gerber and silkscreen checks {#sec-gerber}

- **Archive content:** four copper layers, two masks, top paste, two silkscreens, outline, document and drill-drawing layers, a plated-hole drill file and a via drill file [C, this report].
- **Outline:** 65.000 × 100.000 mm rectangle at the origin [C, AIN-GBR].
- **Back silkscreen** (read from the back view): “INCLUSIA AUDIO IN CARD”, “REV A  2026-12”, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0”, the EcoFrames gear mark and a QR code to the project's video channel. The QR code decodes at full and half resolution, and 0 of its 2025 modules differ from the plan in the back view (554 would differ if mirrored wrongly), which proves the mirroring [C]. Planned fills are found at 99.69–100 % [C]; there is no silk outside the planned items.
- **Top silkscreen:** 124 of 316 designators are printed; 192 are hidden, as in the board model [C, AIN-GBR]. One designator pair overlaps (R441 and D701); one designator (D742) loses 13–15 % of its ink to a pad; six TVS designators sit under their parts' bodies. Text height is 0.71–0.76 mm, below JLCPCB's 1.0 mm “clearly legible” height [C]. All are legibility notes; the board was ordered as it is. An internal assembly reference drawing (whole board and four 4:1 tiles) is used at the project's own bring-up; it is not part of this release. Builders find the hidden parts by their centres: CPL_v3 for the fitted parts and the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv` for all 316 positions.

## BOM, CPL and JLCPCB checks {#sec-jlc}

- **BOM and CPL:** BOM_v3 80 lines, 295 parts; CPL_v3 295 rows, all top side; the designator sets are equal [C, this report].
- **JLCPCB BOM match:** 80 of 80 lines detected and confirmed on 14 Dec 2026 (79 of 79 with BOM_v2 on 13 Dec), 295 placements, no substitution; 40 Basic and 40 Extended lines; all in stock at order time [D, AIN-JLC].
- **Placement preview:** 77 polarised parts were checked against our pad 1 with a script on calibrated captures of JLCPCB's preview (9.30 pixels per mm) and by eye: 63 PASS, 14 have no polarity (6 SMBJ58CA, 6 SMF5.0CA, 2 H5VND5B), 0 FAIL [C, AIN-JLC]. JLCPCB's pin-1 marks lie 0.12–0.77 mm from our pad 1 on chips and transistors and 0.96–1.07 mm on the relays, against 2.6–11 mm from the 180° position. The four through-hole headers have no mark; their bodies are drawn on the correct side. On 14 Dec 2026 JLCPCB's model of the new BAT46W (C7420332) showed the cathode mark on pad 2 at 0°: it is drawn the other way round from the B5819W's. CPL_v3 places D402, D432 and D462 at 180°, and the preview then showed the cathode mark on pad 1, at ADC_SHDNZ, for all three [C, AIN-JLC].
- **Limits of the preview:** JLCPCB states that the preview is for reference only and that the final placement is checked in its DFM analysis after the order. That result is still to be checked (OPEN). Non-polarised resistors and capacitors were not checked for rotation, as it does not matter for them.
- **Order settings** as filled: 4 layers, JLC041611-7628, 1.6 mm, 1 oz / 1 oz, FR-4 TG135, ENIG, green mask, white silk, vias plugged, minimum via 0.3 mm hole with 0.4/0.45 mm pad options, no impedance control, flying-probe electrical test [D, AIN-JLC].

## Assembly and reflow {#sec-assembly}

JLCPCB Economic assembly uses a fixed reflow profile of 255 ± 5 °C. The project rule asks that every reflowed part is rated for at least 260 °C; otherwise it is hand-fitted or goes on the order-day question list [D, AIN-RFL].

- **Relays K501/K601/K701** (Omron G6K-2F-Y-TR DC5): the maker rates the terminals at 250 °C and the case top at 255 °C [D, Omron G6K catalogue K106-E1], below the profile. They were first planned for hand-fitting, then added to the JLCPCB BOM (version 2) with an assembly remark asking JLCPCB to hand-solder them after reflow or to confirm reflow is fine, and to ask before production if neither is possible [D, AIN-ORD]. No same-footprint relay with a published reflow peak of at least 260 °C was found: Hongfa HFD4 245 °C, TE IM 250 °C, KEMET EE2 240 °C, Hongfa HFD3 245 °C [D, AIN-RFL]. **OPEN until JLCPCB answers.**
- **Parts with no published reflow rating,** listed in the same remark for confirmation: U101 (EEPROM), the six 47 µF capacitors, D302, D303, D501/D601/D701, the 12 BAT54S, Q301, Q402/Q432/Q462, Q501/Q601/Q701, the six ferrites and J902 [D, AIN-RFL]. **OPEN.**
- **Swaps made for reflow:** the 470 Ω pad resistors were changed to a Yageo 0.1 % part rated at least 260 °C; the zener is a part rated 260 °C [D, AIN-RFL]. The BAT46W gate diodes D402/D432/D462 of the parts change IN-22 are MSL 1 and rated 260 °C, so they left the list above [D, Hongjiacheng BAT46W].
- **Through-hole parts** J101 and the four input headers J501/J601/J701/J801 are fitted by JLCPCB [D].
- No part needs programming before assembly; the ID EEPROM is written on the board.

## Hardware inspector results {#sec-inspector}

The hardware inspector (AI-assisted) read only the exported files.

- **Early check of the routed board (12 Dec 2026, 08:34):** six items. A1 (input pairs not side by side) and A2 (vias in pads) were severity 2; A3 (bare 48 V pad gaps), A4 (boost node spacing), A5 (single power vias) and A6 (edge distance) were severity 3.
- **rc1 order set (13 Dec 2026, 06:04): PASS, no severity-1 or severity-2 item** [D, AIN-INS]. A1, A2, A4, A5 and A6 closed; A3 closed except a documentation gap, closed the same morning by listing the seven track-to-pad gaps as accepted (@sec-layout). Checks passed: manifest 24 of 24 files; the 18 unused J101 pins isolated; net check 0 opens, 0 shorts; hole clearances; vias in pads as listed; mask dams; 48 V spacing; power vias; analogue routing rules; edge distance; BOM and CPL (version 1, 78 lines, 292 parts); CPL rotations; capacitor voltages by net.
- **Improvement list:** 12 items, none blocking. Severity 3: the dead 3.3 V stub, the silkscreen notes, the via in R902's pad. A note on the stack-up name was withdrawn: JLC041611-7628 is the 1 oz inner-copper stack-up, as ordered.
- **JLCPCB form and full order set (13 Dec 2026, 17:13): SUBMIT-OK**, reported for the order form and the whole order set including the version-2 change (the three relays added to BOM and CPL). Report on file: inspector report AUDIO_IN_jlc-form_20261213-1713; it found nothing to fix (BOM/CPL delta, relay pin 1, remarks, 79/79 BOM match, placement 0 fail). The relay rows were also checked against the full placement file and in JLCPCB's preview (@sec-jlc).

- **Documents revision 1.1 (14 Dec 2026, 03:00): pass after three documentation fixes** [D, AIN-INS]. One new board point, F6 (severity 2): the leakage of the gate diodes could hold the converter's shutdown input low. It led to the parts change IN-22 before manufacture (@sec-shdnz) [D, AIN-DEC].

## Simulations and models {#sec-sims}

The design work used small Python 3 models instead of a circuit simulator; each runs from the command line with no other input. @tab-sims lists them. Their results are [C] values in this report; the limits of each model are stated with it.

Table: Models and simulations behind this report {#tab-sims}

| Model | Method and set-up | Results used here | Limits |
|---|---|---|---|
| Worst-case calculations (in_calcs) | closed-form worst case of budgets, regulators, the 12 V current and the regulator dissipation; 15 checks | budgets (@sec-power), regulator dissipation (@sec-feed) | the reference of the phantom regulator was entered at its minimum; this report corrects the window (@sec-feed) |
| Boost design (boost_design) | TI's design equations for the LM51551 at the fitted values | duty, currents, compensation targets (@sec-boost) | equations only, no margins |
| Boost load step (boost_step) | cycle-by-cycle peak-current-mode model; V51 load step 0 → 45 mA; output capacitance swept 1.5–4.0 µF | dip 1.01 V, overshoot 0.65 V, settling 3.12 ms at 3.0 µF (@sec-boost) | averaged within a cycle; ideal amplifier; no ESR; no regulator dynamics |
| Input protection (sim_input_protection_v2) | time-domain model of one input leg, backward-Euler with Newton steps; cases S1–S4; phantom base 49.5 V | @tab-protection | simple part models (piecewise-linear Schottky, ideal TVS knee); no cable or ESD model |
| Design-rule tests (design_rules_in) | rules DR1–DR11 on the netlist values, with mutation tests | DR8, DR11; DR1, DR2, DR4, DR6, DR7, DR10 as corrected here | DR1, DR2, DR7 and DR10 use the minimum regulator reference as the nominal; DR4 and DR6 leave out part of the threshold or resistor tolerance; this report gives the corrected windows |
| Stress table | 41 rows, rating against the worst case | @tab-stress, Annex B | the TVS row with signal and the regulator-short fault are added in this report |
| Checks of this report | short worst-case scripts: every tolerance corner of the pad network (CMRR), the discharge after phantom off and after 12 V off, the eFuse and supervisor windows, the 12 V current with the bleeders, the TDM sum | marked [C, this report] | kept with the documentation review record |

## Reliability estimates {#sec-reliability}

The parts that wear out are the six 47 µF electrolytic capacitors (C1) and the three pad relays. Method for the capacitors: life = rated life × 2^((rated temperature − operating temperature) ÷ 10), with the temperature at the capacitor body. @tab-life gives the estimate.

Table: Life estimates {#tab-life}

| Part | Rated life | Operating temperature | Estimated life | Verdict |
|---|---|---|---|---|
| C1, 47 µF 63 V (six) | 2000 h at 105 °C [D, JIERR RV series data sheet; fitted part checked in test 0.7] | 55 °C body, the bench limit [T] | 64 000 h: 14.6 years at 12 hours a day [C, AIN-PRE] | no lifetime target in AIN-REQ; recorded |
| C1 at a hotter body | as above | 65 °C [E] | 32 000 h: 7.3 years at 12 hours a day [C] | recorded |
| G6K pad relays (three) | maker's contact life not checked for this report | switched only when the pad setting is changed; the contacts carry the audio signal only | OPEN | OPEN |

The 10 °C rule is an approximation; ripple current in C1 is negligible because it carries only the audio signal and the phantom charge. A −20 % capacitance at end of life moves the C1 corner from 2.2 Hz to 2.8 Hz [C, AIN-PRE], which does not matter.

## Results against requirements {#sec-results}

@tab-results compares the design with the card requirements (AIN-REQ) and the slot standard.

Table: Results against requirements {#tab-results}

| Requirement | Target | Design result | Status |
|---|---|---|---|
| 5 V before the hub's “go” | ≤ 0.35 A [D] | 166 mA [C] | PASS |
| 5 V range | 4.73–5.12 V [D] | supervisor trips at 4.11–4.44 V; regulator headroom about 1.0 V after the 0.43 V drop across the 10 Ω filter at 43 mA [C] | PASS |
| 5 V input capacitance | ≤ 47 µF [D] | 20.1 µF on the 5 V rails; 33.8 µF with the 3.3 V rail [C] | PASS (interpretation OPEN) |
| 3V3_SLOT | ≤ 5 mA [D] | ≤ 4 mA [C] | PASS |
| 12 V budget | 0.25 A [D] | about 179 mA with three microphones; about 242 mA with every leg shorted [C] | PASS, thin margin; staggered phantom start mandatory [D, AIN-DEC IN-18] |
| 12 V input capacitance and ramp | ≤ 120 µF; ramp ≥ 10 ms [D] | 10 µF before the eFuse; eFuse soft start [C] | PASS |
| SYNC | 360–440 kHz; free-run if it stops [D] | lock range about 272–485 kHz; AC-coupled [C] | PASS by design; bench 2.6, 2.7 |
| Phantom voltage | 48 ± 4 V [D] | 45.9–48.4 V [C] | PASS; regulator headroom about 1.9 V, accepted, bench 2.4 |
| Feed resistors | 6.81 kΩ ± 0.1 %, matched ≤ 0.4 % [D] | 6.78 kΩ, matched ≤ 0.2 % [C] | matching PASS; requirement wording changes to the designed value [D, AIN-DEC IN-18] |
| Phantom default | off after any reset [D] | pull-downs, write order, supervisor gating [D] | PASS by design; bench 1.8, 5.3 |
| Hot-plug with phantom on (use case 6) | no damage | converter pin ≥ −0.218 V [C] | PASS (simulation); bench 3.3 |
| Phantom into a line source (use case 7) | ≤ 14 mA per leg [D] | ≤ 7.2 mA per leg [C] | PASS |
| Phantom discharge | XLR pins below 5 V within 10 s after phantom off [T, AIN-REV B2] | 11–13 s [C] | not met by calculation; accepted with a 15 s wait-and-measure rule [D, AIN-DEC IN-18]; bench 2.15 |
| Back-powering (use case 5) | no back-feed [D] | Ioff and powered-off-safe parts on every line [D] | PASS by design; bench 1.6 |
| Maximum input | +24 dBu with pad [D] | 7.4 dB under full scale [C] | PASS |
| THD | ≤ −70 dB, 1 kHz, +4 dBu [D] | −73 to −87 dB estimated [E] | bench 4.2, read as THD+N at 8 × 32 |
| CMRR | ≥ 60 dB at 1 kHz [T]; pad-mode bench target ≥ 50 dB [T] | pad about 40 dB worst case [C] | below the pad target by calculation; accepted, bench 4.13 [D, AIN-DEC IN-18] |
| Noise | ADC5140 as is, about −111 dBu A at 42 dB [D] | typical only [D] | OPEN, bench 4.5 |
| Phantom noise | ≤ 10 µVrms [T] | about 30 nV per mVrms on P48 [C] | bench 2.16 |
| Crosstalk | ≤ −80 dB [T] | not computed | OPEN, bench |
| Frequency response | −3 dB ≤ 20 Hz; ±0.5 dB [T] | −2.41 dB at 20 Hz, −0.67 dB at 40 Hz [C] | −3 dB PASS; ±0.5 dB from about 40–50 Hz to 20 kHz only |
| TDM | 8 × 16 at 6.144 MHz; designed for 12.288 MHz, ≤ 49 ns [D] | about 33 ns or less with the motherboard load of about 10 pF [E] | PASS by estimate; bench 5.5 |
| ESD | ±8 kV air, ±4 kV contact [D] | protection parts fitted; no test | OPEN, bench 3.8 |
| Thermal | ≥ 10 K below every rating [D] | at least 42 K below the 115 °C limits [E] | PASS (estimate) |
| Board | 65 × 100 × 1.6 mm, 4 layers, top-side assembly [D] | as ordered [D] | PASS |

## Open items and bench gates {#sec-open}

**Supplier answers**

- JLCPCB: hand-soldering or reflow confirmation for the relays, and confirmation for the parts with no reflow rating (@sec-assembly).
- JLCPCB: the DFM placement result after the order (@sec-jlc).
- TI (questions prepared, to be posted by the project lead): converter injection current and input-impedance tolerance; LM5155 slope compensation with sync, guaranteed maximum duty at 400 kHz and light-load behaviour; TPS7A4001 reverse-diode limit.
- Maker data: DC-bias curves of the 100 V 2.2 µF capacitors at 47–51 V (phantom regulator stability, boost loop); the reverse-voltage behaviour of the 47 µF capacitors (their 105 °C, 2000 h rating is confirmed in the maker's data sheet).

**Known limitations, accepted for v1.0.0-rc.1** [D, AIN-DEC IN-18]. Each has a bench check or a guard; none changes the ordered board.

- Phantom regulator headroom about 1.9 V in the worst case, against 2.0 V in the design rule (@sec-feed); bench 2.4.
- Pad-mode CMRR about 40 dB worst case against the 50 dB bench target (@sec-cmrr); bench 4.13.
- XLR pins below 5 V after 11–13 s, not 10 s, after phantom off (@sec-feed); wait 15 s and measure before touching; bench 2.15.
- 12 V current about 242 mA with every leg shorted, against 0.25 A; the staggered phantom start is a mandatory firmware requirement (@sec-power); bench 2.9 and 5.2.
- SMBJ58CA at 98 % of its standoff with phantom and a +24 dBu line (@sec-stress); bench 3.7.
- Effective capacitance on the phantom regulator output not known (@sec-feed); bench 2.17. No hand rework: a card that fails waits for the next version.
- An open R319 would run the boost open-loop; no independent clamp (@sec-boost). Guards: test 0.2d and the first-power watch on V51.
- No loop-margin measurement on v1.0.0-rc.1: test 2.10b is dropped because it needs R319 lifted (@sec-boost).
- A short on the 51 V rail is not a case v1.0.0-rc.1 must survive; the deliberate-short test 2.20 is dropped. D302 is already the reverse diode across the phantom regulator, but its rating for P48 discharging into such a short is not checked; sizing it is on the next-version list.

**Next-version list** [D, AIN-DEC IN-18]: a 390 kΩ phantom-regulator top resistor or a higher V51; bleeders of about 33 kΩ (with the 12 V budget checked again); a retuned pad network; an independent over-voltage clamp on V51; a 64 V standoff TVS; the reverse diode across the phantom regulator (D302) sized for a short on V51; the requirement wording 6.78 kΩ per leg; no via in R902's pad; the dead 3.3 V stub removed; silkscreen text at least 1.0 mm; the stale “DNP” mark on the relays K501, K601 and K701 cleared in the schematic (the order BOM and placement file already fit them) [D, AIN-DEC IN-19]; a hardware phantom-off (the supervisor output to the spare expander input P1.7 or the expander reset); exposed-pad vias filled and capped; the requirement figure “about +6 dBu without the pad” replaced by the calculated 0 dBFS level at the XLR, about +9.7 to +10.7 dBu, together with the 6.78 kΩ wording [D, AIN-DEC IN-20].

**Points from the second-model reviews that need or needed a design decision** (none changes the ordered board; the decided ones name their decision, the others are OPEN):

- Phantom through a short 5 V dip: the supervisor gate acts only after about 1–2 s, and the expander keeps its bits through a dip that leaves 3V3 above about 1.5 V, so a short dip resets the converter but leaves phantom as it was (@sec-feed). Decided [D, AIN-DEC IN-20]: at boot and after any detected converter reset the firmware sets every phantom channel off, sets the converter up again, and only after a converter reset with the card still powered switches phantom back on from the stored settings with the staggered start; the next version routes the supervisor output to the spare input P1.7 or the expander reset as a hardware phantom-off. Bench 5.3.
- Vias in the exposed pads of U801, U303 and U302 are open in the pad and were ordered with “plugged” via covering (@sec-layout). A mask plug from the top could lift a package; an open via can draw solder from the joint [E]. Checked by the design team in JLCPCB's production file before payment and at incoming inspection; next version: filled and capped [D, AIN-DEC IN-20].
- The 12 V sense lines into an unpowered expander with 12 V on (@sec-backfeed): TI gives no rating; bench 1.6b decides whether the next version adds series resistors or clamps [D, AIN-DEC IN-20].
- The ID write-protect path from the slot 3.3 V into the unpowered expander pin P1.6 (@sec-backfeed): at most about 0.3 mA, and the ID memory may not be write-protected while the card 5 V is off. Bench 1.6 records it. Decided: the Hub writes the ID memory only in a programming mode with the card 5 V on; the next version pulls WP to the memory's own supply [D, AIN-DEC IN-21].
- The supervisor's phantom-off path pulls the bases of Q402, Q432 and Q462 down through D402, D432 and D462 (BAT46W since IN-22; about 0.3 V expected at each base [E], @sec-shdnz); the transistors have no base-emitter resistor, so the margin between the supervisor's low output plus the diode drop and the transistor's turn-on voltage rests on datasheet values not checked here. Decided: bench 5.3b checks it (phantom off on all three channels; each base recorded, above 0.45 V referred); the next version adds 10 kΩ base-emitter resistors [D, AIN-DEC IN-21].
- U201 input during a 5 V converter fault at light load: about 5.9 V, about 92 % of its 6.5 V absolute maximum, above the 90 % rule (@sec-stress). Decided: accepted for v1.0.0-rc.1, a fault case only; next version: a clamp or a part with a higher input rating [D, AIN-DEC IN-21].
- HS_DET runs from J801 pin 3 to the expander with an ESD diode and a 100 kΩ pull-up but no series resistor. Decided: a handling note for v1.0.0-rc.1 (INC-AIN-DS, limitation 37); the next version adds 1 kΩ in series [D, AIN-DEC IN-21].

**Design questions for the review**

- C1 at 82 % of its rating if the phantom regulator fails short (@sec-stress).
- Closed: the ID record keeps 180 mA as the 12 V busy current (calculation about 179 mA); the production test writes the measured value [D, AIN-DEC IN-19] (@sec-power).
- 12 V fault level of the slot (Annex B); whether the 5 V input-capacitance limit counts capacitance behind a soft-started regulator (@sec-power).
- Shield capacitor voltage during ESD (Annex B); IPC spacing figures not checked against the standard (@sec-layout).
- Whole-box thermal run, which turns the 15 K box rise from an estimate into a result (@sec-thermal).

**Bench gates.** The bring-up order and limits are in INC-AIN-TP, with the row numbers used in this report: unpowered checks (0.1–0.7, including the V51 divider 0.2d and the R902 joint 0.4), logic power (1.1–1.9, including back-feed 1.6), the phantom supply (2.1–2.19, including the load step 2.10a, eFuse 2.12, discharge 2.14 and 2.15 and regulator stability 2.17; tests 2.10b and 2.20 are dropped for v1.0.0-rc.1), inputs and protection (3.1–3.10, with ESD last), audio (4.1–4.16), firmware and fault policy (5.1–5.9), thermal in the closed box (stage 6) and the production test (stage 7).

## Limits of this evidence {#sec-limits}

- The card is under development; no value is measured yet. Every result is a calculation, an estimate, a simulation, a datasheet figure or a file check.
- Calculations use datasheet limits where they exist and typical values where they do not; each typical value is marked. Several key figures exist only as typical values (converter noise, CMRR, BCLK-to-data delay at one temperature).
- The simulation covers four input fault cases with simple part models; it is not a full transient model of the cable, connector or ESD event.
- The boost loop is covered by a load-step model and by the bench load step only; no small-signal margin will be measured on v1.0.0-rc.1 (test 2.10b dropped). The light-load behaviour is not specified by TI.
- The box ambient (35 °C room + 15 K) is an estimate until the whole-box thermal run.
- The design scripts were re-run for this report; only the design-rule tests were mutation-tested.
- The hardware inspector's result on the JLCPCB form and the version-2 files (SUBMIT-OK) is in the inspector report AUDIO_IN_jlc-form_20261213-1713. The relay rows were also checked by file comparison and in JLCPCB's preview.
- These documents were written from the design records by the design team with AI assistance; the independent review and the hardware inspector checked the design files, not these documents.

## Files and reproduction {#sec-files}

The scripts behind this report are internal design records under the project's MIT licence; they are not part of this release, and publishing them is OPEN. Their results are quoted in this report with their markers. @tab-files lists them with the first 16 hexadecimal digits of their SHA-256, so a later release can be checked against this report.

Table: Files behind this report {#tab-files}

| File | Purpose | SHA-256 (first 16 digits) |
|---|---|---|
| in_calcs.py | worst-case calculations | aee33f03e4381d5d |
| boost_design.py | boost design equations | 512bfb910a33665d |
| boost_step.py | boost load-step model | fc674a238602a48c |
| sim_input_protection_v2.py | input protection model | d84e216b0661705b |
| sim_input_protection_v2.json | its results | 605d9ab70e4c3896 |
| stress.csv | stress table | 6e98bee1c76826b3 |
| design_rules_in.py | design-rule tests | a224951e757623e4 |
| INC-AIN-AR_annexB_capacitor_voltage.csv | Annex B, published with this report | — |

Each script runs with Python 3 from the design folder, for example `py -3 in_calcs.py`; the design-rule tests read the exported netlist. The checks of this report re-ran the scripts on 13 Dec 2026 and reproduced their published results.

## Annex A: Evidence register {-}

The evidence files are the design repository's internal records and are not part of the public release. The public release carries these documents, the order files (Gerber archive, BOM_v3, CPL_v3), the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv` (all 316 positions, with the parts not fitted; identical to the order set's full placement file) and `data/INC-AIN-AR_annexB_capacitor_voltage.csv`. @tab-register defines every evidence ID used in the Audio IN Card documents.

Table: Evidence IDs and their content {#tab-register}

| ID | Title and date | Content | Revision or hash |
|---|---|---|---|
| AIN-REQ | Audio IN Card requirements, 8 Dec 2026 | slot interface and limits, audio targets, use cases 1–11, fault policy, the project lead's decisions D1–D4 | revision 0.1 |
| AIN-DEC | Audio IN Card decision log, 10–14 Dec 2026 | decisions IN-01 to IN-21 (relays, 48 V spacing, via-in-pad rule, test pads, part swaps; IN-18: board-point decisions, 13 Dec 2026, on the points found in the documentation review: limitations accepted for v1.0.0-rc.1, tests dropped, the next-version list, the motherboard TDM load; IN-19: the ID-record 12 V busy value and the stale relay DNP mark; IN-20: phantom after resets, exposed-pad vias, the sense-line back-feed, the THD test basis; IN-21: the next-version decisions on the second round of the second-model review) | entries IN-01 to IN-21 |
| AIN-CALC | Architecture, parts and worst-case calculations, 8–10 Dec 2026, with the calculation scripts re-run 13 Dec 2026 | level plan, phantom, budgets, boost design, boost load-step model, input-protection simulation (version 2, four cases), stress table (41 rows) | phase 2 record with the phase 3 drawn-value table; scripts re-run 13 Dec 2026 |
| AIN-PRE | Pre-layout report, schematic revision 0.1, 10 Dec 2026 (boost-corner losses added 11 Dec) | electrical rule check, netlist against the model, design-rule tests with mutations, BOM check, calculation and simulation results, phase-4 closure table | phase 4 closed |
| AIN-REV | Phase-4 independent schematic review, findings, 10 Dec 2026 | findings A1, B1–B10, C1–C4, D1–D6, questions Q1–Q9, “checked OK” list | one issue |
| AIN-DSR | Datasheet reviews of the converter, the phantom chain and the support parts, with the summary and part-selection notes, 8–10 Dec 2026 | rating and application checks of every part against the maker's datasheet, part choices and cost pass | 9 Dec 2026 reviews; summary of 9 Dec 2026 |
| AIN-RFL | Reflow-temperature check for JLCPCB Economic assembly (10 Dec 2026) and relay alternatives research (13 Dec 2026) | reflow rating of every BOM part against 255 ± 5 °C, parts with no rating, swaps; relay alternatives with their reflow peaks | revision 2 (10 Dec 2026); research of 13 Dec 2026 |
| AIN-NET | Netlist of the order set, exported 13 Dec 2026, 03:55 (EasyEDA Pro 4.1, PADS format) | 188 nets, 770 pins, 316 parts | SHA-256 `fe67d98d5a1e1b0d8de120ad7916b6353c571515ca181e47ebfba6258957fe4d` |
| AIN-LAY | Layout handover notes, 10 Dec 2026 | placement order, net classes and spacing, heat path, light-pipe and connector zones, test-point access | revision 0.1 |
| AIN-GBR | Gerber check of the order set and top silkscreen audit, 13 Dec 2026 | outline, edge distances, back-silk mirroring and QR decode, planned fills; designator visibility, overlaps, ink on pads, text height | Gerber archive SHA-256 `0da7a179d60acac6f027d25555c0c136f12dd97b5b5af64a4cb4ae99cd126f99` (401,546 bytes) |
| AIN-INS | Hardware inspector (AI-assisted) reports on file: routed board, 12 Dec 2026, 08:34; rc1 order set, version 1 (before the relays were added to BOM and CPL), 13 Dec 2026, 06:04, with addendum of 06:15; JLCPCB form and full order set including the version-2 change, 13 Dec 2026, 17:13 (inspector report AUDIO_IN_jlc-form_20261213-1713); documents revision 1.1, 14 Dec 2026, 03:00 (report AUDIO_IN_docs-r1.1_20261214-0300), whose finding F6 led to decision IN-22 | net check, spacing, vias, edge, silkscreen, BOM/CPL, capacitor voltages, improvement list; the 17:13 form check: SUBMIT-OK, nothing to fix | order-set manifest SHA-256 starts `b0a90cd9`; set archive starts `cba01dac` |
| AIN-ORD | Order notes, 10–13 Dec 2026; order-set change note (version 2), 13 Dec 2026; parts change and re-order notes (version 3), with the check of the EasyEDA project against the order, 14 Dec 2026 | order settings, spacing and via decisions, design-rule check triage, Gerber checks, improvement status; the relay addition to BOM and CPL; the R206 and gate-diode change and the CPL_v3 rotations | BOM_v2 SHA-256 `5ababb8595e35eeb5319dc9c700d7258833732cd8336caacaaf112ee99bc0a59`; CPL_v2 SHA-256 `c74c84fc98b53369e94f148717f127b2b8f62fadef6be6101f076f3b7b88e755`; BOM_v3 SHA-256 `abe306892fc54eca3c291936d0ac7b10b4bb798301d3ae1ae3be0748355970fc`; CPL_v3 SHA-256 `c3ae5090ad9237928d0ebb74e87ed581d7d600236ba6998d44d8c750e2501168`; copper hash `4a45165736eea328` |
| AIN-JLC | JLCPCB order-page checks, 13 and 14 Dec 2026: form settings as filled, BOM match, placement preview | stack-up and options, 79 of 79 (13 Dec) and 80 of 80 (14 Dec) BOM lines, 77 polarised parts against our pad 1, the three BAT46W at 0° and 180° | BOM_v2/CPL_v2 and BOM_v3/CPL_v3 as above |
| AIN-TST | Audio IN Card bench test plan, 13 Dec 2026 | bring-up order, stages 0–7 with limits and sources, test points | revision 0.2 |
| AIN-FW | Audio IN Card firmware brief, 9 Dec 2026 | I²C addresses, safe state, bring-up order, phantom and relay sequences | draft |

Third-party datasheets used (cited by maker and part number, not attached): TI TLV320ADC5140 (SBAS892A), LM5155/LM51551 (SNVSB75E), TPS7A4001 (SBVS162B), TPS259470 (TPS25947 family, SLVSFC9C), TPS7A20 (SBVS338H), TPS3808, TCA9535 (SCPS201F), TCA9517A (SCPS245E), SN74LVC2G34 (SCES359K), SN74LVC1G07 (SCES296AG); Microchip AT24CS02 (DS20006330A); Omron G6K (catalogue K106-E1); Diodes ZXMP10A13F and BZT52C (the type values); Hongjiacheng BZT52C12 (the fitted part, LCSC C19077410: 260 °C, MSL 1, VZ 11.40–12.60 V); Infineon IRLML0100; Vishay SS1H10, CRCW1206-HP; Nexperia BAT46WJ, BAT54S; SXN SMDRI127; Murata GRM32ER72A225KA35L; Samsung and FH MLCCs; Yageo RT and CC series; JIERR RV63V47M6X8; Hongjiacheng SMBJ58CA and SMF5.0CA; H5VND5B.

## Annex B: Capacitor voltage check {-}

The full table, one row per capacitor group with its nets, is `data/INC-AIN-AR_annexB_capacitor_voltage.csv`. Nets come from the netlist of the order set; parts and ratings from BOM_v3 (no capacitor changed from BOM_v2) and the maker part numbers. Rule: rating ÷ worst voltage ≥ 1.25 (80 % derating); 5 V capacitors rated at least 10 V.

- **Worst case** = the highest voltage in normal operation at tolerance limits, plus the supply fault named in the slot standard (5 V at 5.96 V) and the protection limits (boost OVP 58.8 V, the conservative bound of the 53.8–58.2 V divider window; eFuse cut-off 17.0 V, the top of its 15.8–17.0 V window; TVS clamp voltages). P48 is taken at 48.4 V, the top of its window (@sec-feed); C1 at 49.5 V, the base value of the input-protection model.
- **Fault bound** (a separate column) = one regulator pass element shorted: the card 3.3 V regulator (3V3 at 5.96 V), the motherboard 3.3 V buck (3V3_SLOT at 5.96 V) or the phantom regulator (P48 at 51.5 V).

Table: Capacitor voltage summary (70 fitted capacitors; 2 not fitted by design) {#tab-capv}

| Capacitors | Rating | Net | Worst voltage | Ratio | Result |
|---|---|---|---|---|---|
| C511, C541, C611, C641, C711, C741 (47 µF electrolytic) | 63 V | XLR leg to C1 inner side | 49.5 V [C] (model base, above the 48.4 V window); fault bound 51.5 V | 1.27; fault 1.22 | PASS; fault bound below the derating rule (NOTE) |
| C510, C540, C610, C640, C710, C740 (470 pF C0G) | 250 V | XLR legs | 93.6 V TVS clamp [D] | 2.67 | PASS |
| C314–C316 (2.2 µF X7R) | 100 V | V51 | 58.8 V OVP [C] | 1.70 | PASS; open-R319 fault not bounded (OPEN) |
| C317–C320 (2.2 µF X7R), C321 (10 nF X7R) | 100 V | P48; P48 to LDO_FB | 48.4 V [C]; fault bound 51.5 V | 2.07; fault 1.94 | PASS |
| C401, C431, C461 (2.2 µF X7R) | 50 V | gate to P48 | 12.6 V zener clamp [D] | 3.97 | PASS |
| C512, C542, C612, C642, C712, C742 (2.2 µF X7R) | 50 V | node A to the clamp side | 9.2 V TVS clamp [D] | 5.43 | PASS |
| C304 (10 µF X5R); C305, C306 (100 nF) | 25 V; 50 V | 12V_F | 17.0 V eFuse cut-off [C] | 1.47; 2.94 | PASS |
| C301 (10 µF X5R) | 25 V | 12V_SLOT | 12.3 V [D]; no fault level in the slot standard | 2.03 | PASS (fault level OPEN) |
| C303 (4.7 nF), C302 (1 nF) | 50 V | eFuse dVdt, ITIMER | 22.0 V and 4 V, TI rating rules [D/C] | 2.27; 12.5 | PASS |
| C307 (4.7 µF X5R), C309 (470 nF) | 25 V | boost VCC, soft start | 7.0 V VCC maximum [D/C] | 3.57 | PASS |
| C310 (33 nF), C311, C312 (100 pF C0G) | 50 V | boost compensation, current sense | 2.8 V clamp [D]; 0.2 V [E] | 17.9; 250 | PASS |
| C322 (1 nF) | 50 V | SYNC coupling | 3.9 V [E]; fault bound 6.5 V | 12.8; fault 7.7 | PASS |
| C201, C203 (10 µF X5R); C202, C205 (100 nF, 1 nF) | 25 V; 50 V | 5V_SLOT, 5V_F, supervisor sense | 5.96 V converter fault [D] | 4.19; 8.39 | PASS |
| C101 (1 µF), C102, C103 (100 nF) | 50 V | 3V3_SLOT | 3.3 V nominal [D] (tolerance not stated in the slot standard); fault bound 5.96 V [C] | 15.2; fault 8.39 | PASS |
| 10 capacitors on 3V3 (100 nF and 1 µF); C807 (10 µF X5R) | 50 V; 25 V | 3V3 | 3.36 V [D]; fault bound 5.96 V | 14.9 / 7.44; fault 8.39 / 4.19 | PASS |
| C803–C806, C809, C810, C811, C812 | 25 V or 50 V | converter regulators, reference, bias, headset coupling | 2.0–3.36 V [D/C] | 7.44 or more | PASS |
| C501, C601, C701 (4.7 nF C0G) | 100 V | cable shield to ground | not computed (ESD) | n/a | OPEN, bench 3.8 |
| C308, C313 | not fitted | boost UVLO, snubber | not applicable | n/a | n/a |

**Summary:** 70 fitted capacitors; 67 pass the derating rule in the worst case with a lowest ratio of 1.27 (the six 47 µF 63 V capacitors at 49.5 V, 79 % of the rating) [C]; 3 shield capacitors are OPEN. In the fault bound, only the six 47 µF capacitors fall below the rule (ratio 1.22, 82 % of the rating), still inside their rating (@sec-stress). The 100 V MLCCs lose capacitance under DC bias; that affects regulator stability and the boost loop (@sec-feed, @sec-boost), not the voltage stress.

## Colophon {-}

- **Document**: INC-AIN-AR revision 1.6, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-AIN-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio IN Card v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-AIN-AR, revision 1.6). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos; a second-model review used Gemini 4 Neon and Gemini 4 Carbon. The independent schematic review and the hardware inspector were separate AI-assisted checkers that only read the design files. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; the project lead approves each release before it is published, and this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. No EMC, ESD or safety test has been made.
