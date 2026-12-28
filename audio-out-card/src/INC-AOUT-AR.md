---
doc_id: INC-AOUT-AR
title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked before the first order of v1.0.0-rc.1, with every result traced to its source"
doc_type: Design analysis report
board: "Audio OUT Card (eight balanced XLR line outputs, operator headphone output, TDM input)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio OUT Card v1.0.0-rc.1"
revision: "1.5"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio OUT Card v1.0.0-rc.1” (schematic INC-AOUT-SCH, PCB INC-AOUT-PCB), https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Before ordering, the Audio OUT Card was checked file by file: netlist, part list, placement file and
  Gerber against each other, the output stage, mute and supplies by calculation, and every capacitor
  against the worst voltage it can see. No open, short or wrong pin was found. A few margins are thin
  or not yet known; they are stated with a bench check. The open questions need the bench or a supplier
  answer. Nothing is measured yet.
keywords: [verification, design review, Audio OUT Card, PCM1690, OPA1612, photorelay mute, phantom power, derating, TDM, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-14, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, written from the order set", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio OUT card Rev A, AOUT card, OUT_card, PCB1); PhotoMOS changed to photorelay (Toshiba's term for the TLP172AM); the schematic, 3D model, placement list and assembly drawing files renamed to match; the schematic re-exported from the renamed project with the standard title block and a name line on every sheet, and two outdated sheet notes corrected (headphone gain −0.513; CS2100 note); the printed mark quoted with single spaces. No design, value or order change.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-15, status: Preliminary, change: "r1.2: naming corrections after r1.1 (former names: see 1.1): company name EcoFrames non-profit organisation; the printed mark quoted in full; official titles in the citation and the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-18, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance in the form used for all Inclusia Hub documents; order, review and approval dates and statements removed; safety notes of the README added as a box; related documents at revision 1.5. No change to the board", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical change: the firmware cap of the headphone level is −12 dB, not −3 dB, until the temperature of the headphone amplifier U1201 is measured (INC-AOUT-TP step 10.4), because U1201 is close to its 300 mW package rating at full scale (calculated 277 mW); the values that depend on the cap follow", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical text change: the card fits every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; calculated temperatures of the X5R capacitors with and without the pad and spring strip at the front guide; card mean 74 °C [C], not 63–65 °C [E]", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-AOUT-PB, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief", rev: "1.5"}
  - {id: INC-AOUT-DS, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Datasheet", rev: "1.5"}
  - {id: INC-AOUT-TP, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.5"}
  - {id: INC-AOUT-BG, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

> [!IMPORTANT] **Status: Preliminary. Under development; no measured values.** Every value in this report is calculated [C], estimated [E], taken from a datasheet or design document [D], or a target [T]. Unknowns are marked OPEN.

**What the card is.** The Audio OUT Card v1.0.0-rc.1 is a 65 × 100 mm, 6-layer plug-in card for the Inclusia Hub motherboard. The motherboard sends eight channels of digital audio (film sound, audio description, interpretation) to the card on the slot's TDM C bus. A TI PCM1690 converter (U301) and eight OPA1612 output stages turn them into eight balanced line outputs on XLR sockets on the back panel, for amplifiers, hearing-loop drivers, assistive-listening transmitters or a mixing desk. A Nisshinbo (formerly JRC) NJM4556AM amplifier (U1201) drives an operator headphone output from channels 7 and 8. Every output leg has its own photorelay switch (TLP172AM), open when unpowered: the outputs stay muted until the Hub unmutes them, and they mute again if the 12 V supply is missing.

**Result.** The order files agree with each other: the netlist has 434 parts, 282 nets and 1125 connected pins; the BOM (59 lines, 422 parts) and the placement file (434 rows, all top side) hold the same designators, and the 12 positions not fitted are exactly R102 and the 11 bare test pads [C, this report]. The hardware inspector (AI-assisted) passed the order gate with no severity-1 item and gave SUBMIT-OK for the order set [D, AOUT-INS]. All 79 polarised parts showed pin 1 in the expected corner in JLCPCB's placement viewer; INC-AOUT-BG Annex A lists them [D, AOUT-JLC]. Full scale is +15.39 dBu balanced with no load and +15.24 dBu into 10 kΩ at the nominal converter supply, +13.5 dBu into 600 Ω [C]. A phantom supply fed back into an output puts 39.8 V across the 100 V DC block, and a short at the XLR pin then dumps at most about 0.83 A for 0.44 ms into the clamp diodes [C]. The 12 V current is about 343 mA in the worst case against the declared 380 mA peak [C, this report]. All 130 fitted capacitors meet the 80 % voltage derating rule in normal operation; the lowest ratio is 2.02 (the two 220 µF headphone capacitors) [C, Annex B].

**Points to watch, found or confirmed by this report.** The headphone amplifier can dissipate about 277 mW with a full-scale sine on both channels, close to its 300 mW package rating, and its junction temperature cannot be computed because the maker gives no thermal resistance (OPEN, bench). The design team caps the headphone level in firmware at −12 dB digital until the temperature is measured (@sec-hp). The nine 1.5 kΩ LED-string resistors run at about 65 % of their 0.1 W rating, above the 60 % power rule; they were accepted for v1.0.0-rc.1 [C; D, AOUT-DEC]. The card's capacitance on the slot 5 V is 42.7 µF nominal and reaches the 47 µF limit at +10 % tolerance; accepted [C; D, AOUT-DEC]. With a full-scale signal and a fast 12 V drop, the op amps may start to clip at about the same 12 V level at which the supervisor mutes; the Hub soft-mutes the card first on any slot power warning [C/E; D, AOUT-DEC]. Each is described in its section and listed in @sec-open with the design team's ruling.

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. The evidence has three kinds:

1. **Checks of the design files**: netlist, bill of materials (BOM), placement file (CPL), Gerber and drill files, compared with each other, with the part datasheets and with the slot standard. These are exact.
2. **Calculations** with part tolerances (levels, voltage windows, currents, timing, temperatures, fault cases). Each names its inputs.
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and in the test plan INC-AOUT-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist of the order set | 434 parts, 282 nets, 1125 connected pins; before layout: expected nets 260 of 260, pin rules 64 of 64 | [C] AOUT-NET, this report; AOUT-CALC |
| BOM against CPL and netlist | 59 lines, 422 parts; CPL 434 rows, all top side; not in the BOM: R102 and 11 test pads | [C] this report |
| Design-rule tests on the BOM values | 13 of 14 pass; DR14 (headphone gain window 0.20–0.30) fails with the released gain 0.513, because the rule was not updated after the value change | [C] this report; [D] AOUT-DEC |
| EasyEDA design-rule check after reload | 3080 items, 0 connection errors; every spacing item in an accepted class (@sec-drc) | [C] AOUT-ORD |
| Hardware inspector, order gate and submit check | PASS, no severity-1 item; SUBMIT-OK for the order set | [D] AOUT-INS |
| JLCPCB BOM match and pin 1 | 59 of 59 lines matched; pin 1 in the expected corner for all 79 polarised parts (INC-AOUT-BG Annex A) | [D] AOUT-JLC |
| Full scale (0 dBFS), balanced | +15.39 dBu with no load, +15.24 dBu into 10 kΩ at VCC_A 5.04 V; +14.87 to +15.75 dBu into 10 kΩ over supply and resistor tolerance, +14.33 to +16.26 dBu with the converter's maximum gain error; +13.5 dBu into 600 Ω | [C] this report |
| 12 V current | about 343 mA worst (hot card, 600 Ω loads, headphones at full scale) against the declared 380 mA peak; about 212 mA busy against 250 mA | [C] this report |
| 5 V current | 0.232 A peak with in-rush, 0.067 A busy (pre-ID limit 0.35 A) | [C] AOUT-CALC |
| Mute on a missing 12 V | supervisor mutes every output below 9.80–10.60 V | [C] DR5 |
| Phantom fed into an output | 39.8 V across the DC block (100 V parts); short-circuit dump 0.83 A peak, 0.44 ms | [C] this report |
| TDM C at 12.288 MHz | bit period 81.4 ns against 40 ns minimum; about 27 ns of the 40.7 ns half period left for set-up after the 10 ns requirement and skew | [C/E] this report |
| Capacitor voltage, worst case | 130 fitted capacitors; lowest ratio 2.02; fault bound lowest 1.02 (220 µF headphone capacitors, amplifier stuck high) | [C] Annex B |
| Junction temperatures at 70 °C local | converter regulator 96 °C, OPA1612 90–96 °C, PCM1690 95 °C; headphone amplifier OPEN | [C/E] @sec-thermal |
| Parts without a published 260 °C rating | 19 LCSC parts listed in the assembly remark for JLCPCB to confirm: OPEN | [D] AOUT-ORD |

> [!WARNING] **Safety notes for the Audio OUT Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Take the headset off before the box is switched on or off: at power-off a step of up to about 5.4 V (calculated) can reach the headphones even when they are muted (to be measured).
> - XLR outputs 7 and 8 and the headphones share one digital level: raising one raises the other, and muting XLR 7 and 8 does not mute the headset.
> - Never feed phantom power into the outputs: that the card survives it, powered or not, is not proven yet.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project of the Inclusia Hub: Audio OUT Card schematic (slot interface, power, converter, channels 1–8, headphones, control, connectors, mechanics) and PCB, order set “apO9e”.
- Order set: Gerber archive (996,434 bytes, SHA-256 `e23468e6fc848c3b…`), BOM (59 lines, 422 parts), CPL (434 rows), netlist, IPC-D-356A netlist. The Gerber of apO9e differs from the inspected apO9b/apO9c files only in the back silkscreen (test-point table), and apO9d only in the top silkscreen [C, AOUT-GBR]. The BOM of apO9c changed four resistor values from apO9 (@sec-hp); the netlist connectivity did not change [D, AOUT-DEC].
- Board: 65.000 × 100.000 mm (outline Gerber), 6 layers, JLCPCB stack-up JLC06161H-3313 (1.6 mm nominal; 1.538 mm finished thickness in JLCPCB's nominal stack-up data [D]), outer copper 1 oz, inner 0.5 oz, FR-4 TG155, ENIG 1 µ", green mask, white silk, all 0.20 mm vias epoxy-filled and capped (POFV), IPC Class 2, no impedance control [D, AOUT-JLC]. JLCPCB Economic assembly, top side only.
- Not fitted by design (DNP, not in the BOM), 12 positions: R102 (ID write enable) and the bare test pads TP1501 and TP1505–TP1514. Deleted from the design before this release (not DNP): the CS2100 clock chip and its crystal and parts, R302, R1304 and C314.

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target or limit set by the design team, the slot standard or a requirement. [M] measured: none yet. A number without a marker is a count or a file fact. OPEN means not known yet. Bench rows are numbered as in the design team's bench test plan (AOUT-TST), on which INC-AOUT-TP is built.

### How the checks were made

- **The design team's own scripts** check the design independently of EasyEDA: a worst-case calculation sheet (levels, filter, phantom fault, power-up, mute drive, supervisor, regulators, budgets), 14 design-rule tests on the drawn values, each mutation-tested with a planted fault, an electrical rule check and a netlist check against the design model (AOUT-CALC).
- **The independent schematic review** (phase 4) was a separate AI-assisted reviewer that read the schematic, netlist, BOM and calculations. Its findings A1–D6 are in @sec-review.
- **A second-model review** (AI-assisted) read the design text, BOM and netlist with names removed; every claim was checked against the netlist, BOM or datasheet before it was listed (AOUT-REV, @sec-review).
- **The hardware inspector (AI-assisted)** is a separate checker that reads only the exported files: routing, order gate, BOM rows, Gerber identity, silkscreen and the filled JLCPCB form (AOUT-INS, @sec-inspector).
- **The JLCPCB order pages** were checked: BOM match, parts not assembled and pin 1 in the 2D placement viewer (@sec-jlc).
- **Checks made for this report**: BOM against CPL and netlist designators; drill counts and the outline from the Gerber archive; every fitted capacitor mapped to its nets from the netlist (Annex B); the design-rule tests re-run on the BOM of this release; and new calculations, each marked “this report”: the level window with the converter supply window and gain error, the 12 V budget with nine op amps and the headphone string, the input capacitances, the headphone pre-charge, the noise estimate, the LED-string resistor power, the headphone amplifier dissipation and the TDM timing. They are in the script `ar_checks.py` (@sec-files).

### Derating and thermal rules used {#sec-rules}

- **Voltage derating:** a capacitor or semiconductor may use at most 80 % of its voltage rating in the worst case, that is rating ÷ worst voltage ≥ 1.25. Power: at most 60 % of a resistor's rating in normal operation. The same limits are used on the Audio IN Card [D, AOUT-CALC].
- **5 V capacitors:** rated at least 10 V, because the slot 5 V can reach 5.96 V in a converter failure [D, slot standard v0.8.1].
- **Thermal:** every part at least 10 K below its temperature rating at 35 °C room temperature, fan on [D, AOUT-REQ]. The Audio OUT Card is the warmest card; its local ambient is taken as 70 °C [E, AOUT-CALC]. The card mean is calculated at about 74 °C, 83 °C at heavy load [C, this report].

### Abbreviations

Table: Abbreviations used in this report {#tab-abbr}

| Term | Meaning |
|---|---|
| BCK, BCLK | Bit clock of the TDM bus (BCK at the converter pin) |
| BOM | Bill of materials (part list) |
| CPL | Component placement list (position and rotation of each part) |
| DNP | Do not populate: a footprint left empty by design |
| DRC, ERC | Design-rule check, electrical rule check |
| dBFS, dBu | Level relative to digital full scale; level relative to 0.7746 V rms |
| ENIG | Electroless nickel, immersion gold (pad finish) |
| ESD | Electrostatic discharge |
| LDO | Low-dropout linear regulator |
| LRCK, WS | Frame clock of the TDM bus |
| MFB | Multiple-feedback filter stage |
| MLCC | Multilayer ceramic capacitor |
| OVLO | Over-voltage lockout (here the Power Board's 12 V cut-off at 15.7 V) |
| P48 | 48 V phantom power as defined by IEC 61938 |
| Photorelay | Opto-coupled MOSFET switch (TLP172AM) |
| POFV | Plated over filled via: epoxy-filled and capped via |
| SCKI | System clock input of the PCM1690 |
| TDM | Time-division multiplexed audio bus |
| THD+N | Total harmonic distortion plus noise |
| VIP | Via in pad |
| VMID | The op-amp mid-rail reference, half of 12V_A |
| X7R, X5R, X7S, C0G | Ceramic capacitor types (C0G has almost no voltage or temperature coefficient) |

### Models and calculations {#sec-sims}

The design work used small Python 3 scripts instead of a circuit simulator; each runs from the command line with no other input. @tab-sims lists them.

Table: Models behind this report {#tab-sims}

| Model | Method | Results used here | Limits |
|---|---|---|---|
| Calculation sheet (calcs) | closed-form worst case: level, filter, headroom, low-frequency corner, phantom fault, power-up bump (time-step model), mute drive, supervisor, regulators, budgets | @sec-output, @sec-protection, @sec-pop, @sec-supplies | written before capture: supervisor 240 kΩ / 10 kΩ and ± 1.5 % (drawn 220 kΩ / 9.1 kΩ, ± 2 %, recomputed by DR5); eight op amps in the budget (recomputed here) |
| Design-rule tests (design_rules_out) | 14 rules on the drawn BOM values, each with a planted-fault mutation | DR1–DR14 | DR14 not updated after the headphone gain change |
| Checks of this report (ar_checks) | worst-case formulas on the specified values; netlist-to-capacitor map; Annex B table | marked [C, this report] | noise is an estimate; budgets use datasheet maxima where they exist and typicals where not |

No circuit simulation of the output stage, the mute transients or the phantom short was made (OPEN); the bench rows named in each section replace it.

## Requirements summary {#sec-req}

The requirements come from the project lead's decisions for the card (AOUT-REQ) and the slot standard v0.8.1. @tab-req lists those this report checks; @sec-results gives the results.

Table: Requirements checked in this report {#tab-req}

| Area | Requirement | Source |
|---|---|---|
| Outputs | eight balanced line outputs on XLR (two channels per 4-pin XH header), operator headphone output from channels 7 and 8, digital volume | [D] AOUT-REQ |
| Level | 0 dBFS = +15 dBu | [D] AOUT-REQ |
| Muting | one photorelay per leg, normally open = muted when unpowered; muted after any reset; the Hub's unmute write is the card's “go” | [D] AOUT-REQ |
| 12 V missing | the card detects a missing 12 V itself and reports it over I²C | [D] AOUT-REQ, slot standard |
| Protection | a phantom supply fed back into an output must not damage the card | [D] AOUT-REQ |
| Bus | TDM C, 8 slots × 32 bits at BCLK 12.288 MHz, BCLK used as the converter system clock (256 fs); every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, once that slot's 12 V jumper is fitted; usual place S2 | [D] AOUT-REQ; slots [D] AOUT-DEC |
| 5 V | at most 0.35 A before the Hub's go; input capacitance ≤ 47 µF; port 4.73–5.06 V, 5.96 V in a converter failure | [D] slot standard |
| 12 V | input capacitance ≤ 120 µF; slot ramp ≥ 10 ms; only after the slot 5 V | [D] slot standard |
| 3V3_SLOT | ≤ 5 mA, ID memory and bus buffer only | [D] slot standard |
| Back-feed | no back-powering through signal lines of an unpowered card | [D] slot standard |
| Thermal | ≥ 10 K below every rating at 35 °C room; electrolytics rated 105 °C | [D] AOUT-REQ |
| Frequency response | −0.5 to +0.1 dB, 20 Hz–20 kHz into 10 kΩ | [T] AOUT-TST |
| Crosstalk (layout) | ≤ −80 dB at 10 kHz between routed nets | [T] AOUT-DEC |
| Build | top-side assembly only; JLCPCB Basic parts first; reflowed parts rated ≥ 260 °C or listed for JLCPCB | [D] project rules |

No numeric noise, distortion or ESD target is set for the card in AOUT-REQ (OPEN); this report gives estimates against the converter's own figures.

## Design-file checks {#sec-filechecks}

Table: Checks of the netlist, BOM, CPL, Gerber and drill files {#tab-filechecks}

| Check | Evidence | Result |
|---|---|---|
| ERC, netlist against the design model, pin rules, design-rule tests, BOM (after the phase-4 fixes) | AOUT-CALC | ERC 0 errors (15 test-point name warnings); 260 of 260 nets; 64 of 64 pin rules; design rules 14 of 14 with 14 of 14 mutations caught; BOM against netlist PASS [C] |
| Hard-coded pin rules against the EasyEDA symbols and pads | AOUT-CALC | one rule wrong (LED pin 1 is the anode, not the cathode); fixed in the model and in EasyEDA, re-checked PASS; the tantalum and 220 µF pad 1 = + confirmed [C] |
| Netlist of the order set | AOUT-NET | 434 parts, 282 nets, 1125 connected pins [C, this report] |
| BOM against CPL and netlist | this report | 59 lines, 422 parts; CPL 434 rows, all on the top layer; the same 422 designators in both; the 12 CPL rows not in the BOM are exactly the DNP list [C] |
| Capacitors | this report | 130 fitted capacitors, each mapped to its two nets (Annex B) [C] |
| Design-rule tests re-run on the BOM of this release | this report | DR1–DR13 PASS; DR14 FAIL (gain 0.513 against its old 0.20–0.30 window) — a stale rule, not a board fault (@sec-hp) [C] |
| BOM and CPL changes after the order gate | AOUT-DEC | only R1202, R1206, R1211, R1212 changed (values); Gerber and drill identical to the inspected set [D] |
| EasyEDA DRC after save and reload | AOUT-ORD | 3080 items, 0 connection errors (@sec-drc) [C] |
| Copper of the EasyEDA board against the checked routing file | AOUT-ORD | 11079 of 11097 segments; the 18 missing are each ≤ 0.0027 mm long (14 zero-length dots deleted on purpose, 4 dropped by EasyEDA); 1398 vias equal [C] |
| Gerber net check | AOUT-INS | 0 opens (order gate, check G1) [D] |
| Drill files | this report | 1398 plated vias of 0.2032 mm and 60 through-hole pins (40 of 1.02 mm for J101, 20 of 1.00 mm for the five XH headers); no non-plated holes [C] |
| Outline | this report | 65.000 × 100.000 mm rectangle at the origin [C] |
| Gerber sets apO9d and apO9e | AOUT-GBR | apO9d changes only the top silkscreen, apO9e only the back silkscreen; every other file identical in content [C] |

## Analysis by topic {#sec-analysis}

### Power budget and in-rush {#sec-power}

**Topology.** The slot 5 V (J101 pins 2 and 4) feeds only the AMS1117-3.3 regulator U201, which makes the card 3V3 for the converter's digital supply and the logic. The slot 3.3 V (3V3_SLOT, pins 1 and 17) feeds only the ID memory U101 and the slot side of the I²C buffer U102. The slot 12 V (pin 15, through the slot's 12 V jumper on the motherboard) passes the ferrite FB201 to become 12V_A, which feeds the nine OPA1612, the headphone amplifier, the mute LED supply and, through a 33 Ω pre-drop (three 100 Ω 1206 in parallel) and the TPS7A4901 regulator U202, the converter's analogue supply VCC_A [D, AOUT-NET].

Table: Power budget against the slot limits and the ID record {#tab-budget}

| Rail | Limit | Card value | Result |
|---|---|---|---|
| 5 V before the Hub's go | ≤ 0.35 A [D, slot standard] | 0.232 A peak including the in-rush of the 3.3 V capacitors, 0.067 A busy [C, AOUT-CALC] | PASS |
| 5 V, ID record | 240 mA peak, 80 mA busy [D, AOUT-FW] | covers 0.232 / 0.067 A [C] | PASS |
| 3V3_SLOT | ≤ 5 mA [D] | ID memory and buffer side A only [D, AOUT-NET]; no figure computed | PASS by design (bench row 3) |
| 12 V worst | ID record 380 mA peak [D, AOUT-FW] | about 343 mA [C, this report] | PASS, about 10 % margin |
| 12 V busy | ID record 250 mA [D] | about 212 mA [C, this report] | PASS |
| 12 V, slot standard row | 0.45 A worst [D, slot standard] | about 343 mA [C] | PASS (the standard's row and the ID record differ; @sec-open) |
| 5 V input capacitance | ≤ 47 µF [D] | 10.1 µF on 5V_SLOT plus 32.6 µF on 3V3 behind the AMS1117, which has no soft start: 42.7 µF nominal, 47.0 µF at +10 % [C, this report] | PASS nominal; at the limit with tolerance (@sec-open) |
| 12 V input capacitance | ≤ 120 µF [D] | 41.1 µF on 12V_SLOT, 12V_A and 12V_PRE; 73.4 µF with VCC_A behind the regulator [C, this report] | PASS |

**The 12 V worst case.** The calculation sheet first gave 0.295 A peak with eight op amps at their 25 °C current; review B6 recounted nine op amps (U204 is the ninth), their current over temperature and full-scale signal into 600 Ω loads, and the declared peak became 380 mA [D, AOUT-REV B6; AOUT-FW]. This report adds the headphone mute string (a ninth LED string since review B4) and the doubled headphone gain (@sec-hp): 9 × 11 mA op-amp current at the 5.5 mA per channel maximum over temperature [D, TI OPA1612 data sheet SBOS450C §6.5], 110 mA for the converter's analogue supply [D, TI PCM1690 data sheet SBAS448B §6.7], 12 mA for the NJM4556A [D, Nisshinbo (formerly JRC) NJM4556AM data sheet], 13 mA for the headphones at full scale, 9 LED strings at up to 6.6 mA (59 mA), 3 mA for bias and logic, and 47 mA for full scale into 600 Ω on all 16 legs (average supply current of a single-supply stage, Ipk ÷ π per leg): about 343 mA [C, this report]. The busy figure uses typical op-amp and converter currents, 10 kΩ loads and the headphones at the default −12 dB: about 212 mA [C, this report]. Both fit the ID record.

**Input capacitance.** On the 5 V side the AMS1117 has no soft start, so the 3V3 capacitors (two 10 µF tantalum, 10 µF, 2 × 1 µF and six 100 nF) charge with the slot ramp and count with the 10.1 µF on 5V_SLOT. With +10 % capacitance tolerance the sum is 47.0 µF, exactly the limit; under DC bias the ceramic part is lower, so the real value is below it [E]. The slot standard's in-rush check (at most 0.14 A into 47 µF) still holds [D, slot standard]. The VMID capacitors (66 µF) charge through the 50 kΩ of the divider (R215 ∥ R216), and each 220 µF headphone capacitor through 20 kΩ (left R1211 + R1204, right R1212 + R1208); neither is an in-rush load [C].

**In-rush.** 12 V: the slot ramps 12 V in about 12–18 ms, at least 10 ms [D, slot standard]. 73.4 µF × 12.3 V ÷ 12 ms ≈ 75 mA, or 90 mA at a 10 ms ramp [C, this report], if the VCC_A regulator's soft start (10 nF on NR/SS) is not faster than the slot ramp. The soft-start time was not extracted from the datasheet (OPEN, low risk: the 33 Ω pre-drop limits the regulator's input current to about 0.2 A in any case [C]). Bench row 6 records the 12 V start-up current.

### Supply regulators {#sec-supplies}

Table: Card supplies {#tab-supplies}

| Rail | Part | Setting | Window | Notes |
|---|---|---|---|---|
| 3V3 | AMS1117-3.3 (U201) | fixed | 3.201–3.399 V over load and temperature [D, AMS1117 data sheet] | headroom 1.33 V at 4.73 V input and the highest output, against a dropout of 1.1 V typical, 1.3 V maximum at 0.8 A [D]; dissipation 0.18 W, 0.27 W in a 5 V converter failure [C] |
| VCC_A | TPS7A4901 (U202) | 39 kΩ / 12 kΩ, 1 % | 5.04 V nominal (VFB 1.185 V), 4.92–5.23 V worst case [C, DR4] | input at least 7.70 V at 11.4 V and 110 mA through the 33 Ω pre-drop [C]; 0.41 W worst [C]; inside the PCM1690's 4.5–5.5 V recommended supply [D, SBAS448B §6.3] |
| VMID | 100 kΩ / 100 kΩ divider, OPA1612 follower (U204A), 47 Ω + 22 µF | half of 12V_A | 5.64–6.21 V at 11.4–12.3 V [C, this report] | time constant 2.2 s (50 kΩ × 44 µF) [C, DR7] |
| 12V_LED | SS8550 switch (Q202) | gated by the supervisor | 12V_A minus about 0.2 V [E] | supply of the nine mute LED strings (@sec-mute) |

**3V3.** The AMS1117 was chosen because its 15 V input rating survives the 5.96 V converter-failure level, which some small LDOs do not [D, AOUT-CALC]. Two concerns from review stay open for the bench: the maker asks for 22 µF tantalum at the output for stability, and the card fits 2 × 10 µF tantalum (C203, C220) with about 12.6 µF of ceramics in parallel (review B8; bench: load step on 3V3); and the AMS1117 needs a minimum load of 5 mA typical, 10 mA maximum to regulate [D, AMS1117 data sheet note 5], while the card's 3V3 load with the converter clocks stopped is only a few milliamperes (review C4; bench row 3 measures 3V3 with 5 V only). The converter's digital supply limit is 3.6 V; a creep above 3.4 V would show at row 3.

**VCC_A.** TI gives the reference only at 25 °C (VREF 1.176–1.212 V at NR/SS) and an overall output accuracy of ±2.5 % [D, TI TPS7A49 data sheet SBVS121E §6.5]; the design-rule window 4.92–5.23 V uses the reference window with 1 % resistors [C, DR4]. TI's minimum output capacitor is 2.2 µF [D]; VCC_A has 30 µF of ceramics and the converter's 1 µF and 100 nF capacitors at both supply pins [D, AOUT-NET]. The noise bypass (10 nF on NR/SS and 10 nF feed-forward, C211 and C210) follows TI's low-noise set-up, 21 µVrms at 5 V out in TI's test [D, SBVS121E §6.5].

**VMID.** The divider R215/R216 sets VMID_RAW; U204A buffers it, and R217 (47 Ω) isolates the buffer from the 22 µF C218 [D, AOUT-NET]. Review B3 found that the VMID capacitors would discharge through the op-amp input protection diodes at power-off; D203 and D204 (B5819W) now discharge VMID_RAW and VMID into 12V_A instead [D, AOUT-REV B3]. VMID carries about 1.0 mA of DC load (the 12 kΩ reference resistors of the eight filter stages), so it sits about 0.05 V below the buffer output [C, this report]. VMID is common to both legs of every output, so its noise and hum appear as common mode and are rejected by a balanced input [C]; on the single-ended headphone path they are not (review A3 of the second-model review, @sec-hp).

### 12 V supervisor, “12 V present” and mute gating {#sec-mute}

![Block diagram of the mute gating. The 12V_A sense divider, 220 kilohm over 9.1 kilohm, trips at 9.80 to 10.60 V and feeds the supervisor U203, a TPS3808G01 on 3V3. The global mute line MUTE_ALL_N from expander pin P1.0, held low at reset by a 10 kilohm pull-down, drives the supervisor's manual-reset input. The supervisor output SUP_OK drives the LED supply switch Q201 and Q202, which makes 12V_LED. 12V_LED feeds nine strings, one per line channel and one for the headphone pair: each runs through 1.5 kilohm and the LEDs of the two photorelay switches of that channel to an MMBT3904 switched by the channel's expander bit, CH1_ON to CH8_ON or HP_ON. A channel sounds only if 12 V is above the trip level, MUTE_ALL_N is 1 and its own bit is 1; with no power anywhere there is no LED current and every photorelay is open. The text version below the figure gives the same content.](figures/ar_mute_gating.svg)

Figure: Mute gating: three conditions in series must all be true before a channel sounds {#fig-mute}

**Text version.** 12V_A → R208 220 kΩ / R209 9.1 kΩ → U203 SENSE. Expander U1301 P1.0 (MUTE_ALL_N, R211 10 kΩ to GND) → U203 MR. U203 RESET (SUP_OK, R210 22 kΩ to 3V3) → R212 → Q201 → R213 → Q202 (SS8550, emitter on 12V_A) → 12V_LED. 12V_LED → R415 1.5 kΩ → K401 LED → K402 LED → Q401 collector; Q401 base from CH1_ON through R416 10 kΩ, R420 100 kΩ pull-down. The same for CH2–CH8 and for the headphones (R1213, K1201, K1202, Q1201, HP_ON with a 10 kΩ pull-down).

**Supervisor.** The TPS3808G01 compares SENSE with 0.405 V ± 2 % [D, TI TPS3808 data sheet SBVS050N §6.5]. With 220 kΩ / 9.1 kΩ (1 %) it mutes every output when 12V_A falls below 9.80–10.60 V and releases at 10.92 V or less (3 % maximum hysteresis) [C, DR5; this report]. This is below the 11.4 V minimum of the slot 12 V, so a healthy supply never mutes [C]. RESET is released 12–28 ms after the 12 V is good (CT open) [D, SBVS050N §6.6]. The supervisor runs from 3V3, so with no 5 V there is no RESET-high and no LED supply: muted [C]. The fitted part is the WSON-6 version (TPS3808G01DRVR); its pin-out was checked against the netlist [D, AOUT-DSR correction].

**Global mute.** MUTE_ALL_N drives the supervisor's manual-reset input. TI states an internal 70–90 kΩ pull-up on MR [D, SBVS050N §7.3.3]. Review B1 found that the first 100 kΩ pull-down left MR at 1.57–1.94 V, above its 0.99 V low threshold, so the global mute was not held at reset; R211 is now 10 kΩ, giving MR 0.42 V or less [C, DR12].

**12 V present (P1.1).** Review A1 found that the first “12 V present” bit, taken from SUP_OK, sat at about 1.5 V, between the expander's input thresholds, and could never read 1 [D, AOUT-REV A1]. P1.1 now has its own divider from 12V_A (R218 100 kΩ / R219 33 kΩ): 2.98 V at 12.0 V, at least 2.44 V at 10.0 V and at most 3.95 V at 15.7 V, inside the expander's 5.5 V recommended input maximum (6 V absolute maximum) [C, DR11; D, TI TCA9535 data sheet]. P1.1 reads 1 above about 9.3 V (8.9–9.7 V with the expander's 0.7 × VCC threshold) [C, this report], independent of the global mute. Between about 9.3 V and the supervisor trip the card therefore reports “12 V present” while the hardware already mutes; firmware treats P1.1 = 1 as necessary, not as “unmuted” [C].

**Drive levels.** Each string carries 5.3–6.6 mA (12V_A 11.4–12.3 V, LED forward voltage 1.1–1.4 V) [C, DR6; this report], above the TLP172AM's 3 mA maximum trigger current and at or above its 5 mA recommended minimum [D, Toshiba TLP172AM data sheet §7, §11]. Q202 carries the nine strings, about 59 mA, with about 2.4 mA of base current (forced gain about 25, against the SS8550's 200–350 gain group) [C; D, BOM]. The channel transistors run at a forced gain of about 25 [C].

**Fail-safe states.** At reset every expander pin is an input; 100 kΩ pull-downs hold CH1_ON–CH8_ON low, 10 kΩ pull-downs hold HP_ON and MUTE_ALL_N low [D, AOUT-NET]. The TCA9535 was chosen over the TCA9555 because the latter has internal 100 kΩ pull-ups that would unmute at power-on [D, AOUT-CALC]. Firmware writes the output registers before the direction registers: configuration register 0x06 = 0x00 (P0.0–P0.7 outputs) and 0x07 = 0xE2, which makes P1.0 and P1.2–P1.4 outputs and P1.1 and P1.5–P1.7 inputs [D, AOUT-FW]. The phase-4 review gave 0x07 = 0xF2; that value predates HP_ON on P1.4 and would leave the headphone mute an input, so 0xE2 is the correct value [C, AOUT-NET: U1301 pin 17 = HP_ON].

### Converter and TDM C timing {#sec-tdm}

**Format and mode.** The PCM1690 takes 24-bit left-justified TDM or I²S TDM, eight channels on DIN1, 32 bit clocks per channel [D, SBAS448B §7.4.2]. With SCKI = BCK = 256 fs at 48 kHz it must run in software (I²C) control mode [D, Table 5]. Review A3 found that the default “Auto” sampling mode picks dual rate at 256 fs, which would lose channels 5–8; the firmware sets register 0x40 = 0xED: system and mode-control resets released (MRST = SRST = 1), single rate (SRDA = 01), and the automatic mute on DAC disable, asynchronous detect and SCKI halt, with zero detect off so that silence does not mute (AMUTE = 1011). Register 0x41 = 0x80 + the format code matching the motherboard: PSMDA = 1, so an output power-down goes to VCOM (@sec-pop) [D, AOUT-DEC ruling, checked against SBAS448B Table 12; AOUT-REV A3]. Bench row 9 (the “T7” test) proves the rate, format and channel map.

**SCKI = BCK.** The datasheet needs no phase relation between SCKI and BCK/LRCK, only a fixed ratio [D, SBAS448B §7.4.3]. On the card, DAC_SCKI is joined to DAC_BCK by the 0 Ω link R304 [D, AOUT-NET]. The system-clock requirements are a 27 ns minimum period, 10 ns minimum high and low, and a **40–60 % duty cycle** [D, SBAS448B §6.8]. At 12.288 MHz the period is 81.4 ns [C], so the duty cycle is the binding limit: the high time must stay between 32.6 and 48.8 ns [C]. The TDM C source is the ESP32-P4 I²S controller behind the motherboard's slot buffer. The design team's firmware rule makes BCLK an even integer division of the audio clock (planned: audio clock 49.152 MHz ÷ 4; never ÷ 1 or an odd number; MCLK at 512 or 1024 fs on all three buses), so its duty cycle is 50 % nominal and about 47.5–52.5 % with buffer and track asymmetry [E; D, AOUT-DEC]: the motherboard guarantees 40–60 % by firmware rule, and this is verified at the bench (OPEN until then): the motherboard bring-up scope check at the slot, and bench row 9 at TP1509. Clock quality (jitter) with BCLK as the converter's system clock is checked by bench row 23, which compares THD+N with a clean 12.288 MHz clock.

Table: TDM C timing at BCLK 12.288 MHz {#tab-tdm}

| Item | Requirement | Card value | Marker |
|---|---|---|---|
| BCK period | ≥ 40 ns (TDM) | 81.4 ns | [D] SBAS448B §6.10; [C] |
| BCK high and low | ≥ 15 ns | about 40.7 ns at 50 % duty | [D]; [C] |
| SCKI (= BCK) duty cycle | 40–60 % | motherboard value OPEN | [D] §6.8; bench row 9 |
| LRCK and DIN set-up / hold to BCK rising | ≥ 10 ns each | the motherboard launches on the falling edge: 40.7 ns nominal each way | [D] AOUT-CALC |
| Edge time through the 100 Ω series resistors | — | about 2.2 ns 10–90 % into about 10 pF | [C/E] this report |
| Skew between BCK, LRCK and DIN on the card | — | three equal paths (buffer, connector, 100 Ω, about 10 mm of track) | [E] below 3 ns |
| Margin after set-up and skew | > 0 | about 27 ns | [E] this report |

**Back-feed.** Review B7 found that 100 Ω alone would let a running bus push about 27 mA into an unpowered converter. It was closed by the motherboard: bus C reaches each slot only through a per-slot LVC244 buffer that is high-impedance while the slot is off, with its enable off until the firmware enables the slot [D, AOUT-REV B7; AOUT-FW]. BCK and LRCK also have internal 50 kΩ pull-downs [D, SBAS448B §6.5]. A bench TDM source has no such buffer: with the clocks running and the card's 5 V off, each line could push about 27 mA through its 100 Ω into the unpowered converter, above its ±10 mA input-current limit [C; D, SBAS448B §6.1]. On the bench the clocks are therefore stopped before the 5 V goes off and started only after 3V3 is up [D, AOUT-DEC].

**Converter control pins.** MODE and ADR0 to ground and ADR1 high set I²C mode at address 0x4E [D, SBAS448B §7.3; AOUT-NET]. RST is pulled to 3V3 by 10 kΩ against its internal pull-down: 2.75 V, above the 2.0 V input-high level [C, AOUT-REV]. The hardware analogue-mute input AMUTEI is tied to 3V3 (R302 deleted), so the converter mutes only over I²C; pop control relies on the photorelay sequence (@sec-pop) [D, AOUT-FW].

### Analogue output stage {#sec-output}

![Signal chain of one output channel, CH1 shown with its reference designators. The converter output pair VOUT1P and VOUT1M feeds filter stage U401A, gain 0.8, 51 kHz, Q 0.70, whose output is the hot leg; inverter U401B, 10 kilohm over 10 kilohm, makes the cold leg. Each leg then passes a 22 ohm build-out resistor, the photorelay mute switch, node X with a clamp diode pair to ground and 12V_A and a 100 kilohm bias to VMID, a 47 ohm 1206 surge resistor, the DC block of two 4.7 microfarad 100 V capacitors, and node Y with a 22 kilohm bleeder, a ferrite and 1 nF to ground, before header J1401. A note box explains that the op-amp side lies between ground and 12V_A, that the photorelay never sees phantom DC, that X is held at VMID while muted, and that phantom fed into an output gives about 39.8 V across the DC block, which a short discharges through the 47 ohm resistor at about 0.83 A for 0.44 ms. The text version below the figure gives the same content.](figures/ar_output_leg.svg)

Figure: One output channel from the converter to the XLR pins {#fig-leg}

**Text version.** U301 VOUTnP/VOUTnM → MFB stage (R1 15 kΩ, R2 12 kΩ, R3 820 Ω, C1 1.5 nF C0G differential, C2 330 pF C0G; TI Fig. 40 topology with the reference at VMID) → HOT; HOT → 10 kΩ / 10 kΩ inverter → COLD. Per leg: 22 Ω → TLP172AM → node X (BAV99 to GND and 12V_A; 100 kΩ to VMID) → 47 Ω 1206 → 2 × 4.7 µF 100 V X7S → node Y (22 kΩ to GND) → 600 Ω ferrite → node O (1 nF 100 V to GND) → XH header → XLR on the panel. The XLR shield is bonded at the panel only [D, AOUT-NET].

**Filter and gain.** The MFB stage converts the converter's differential output to single-ended with gain R2/R1 = 0.8, f0 51.0 kHz, Q 0.70; the response at 20 kHz is −0.12 dB [C, DR2; AOUT-CALC]. The converter's own filter adds −0.04 dB at 20 kHz [D, SBAS448B §6.6]. For a DC-coupled load TI asks for R1 ≥ (1 + 0.9 G)/(1 + G) × 15 kΩ = 14.3 kΩ; R1 is 15 kΩ [C, DR3]. Because the input network is referred to VMID (6 V) and the converter outputs sit at VCOM (2.5 V), each converter output sinks about 130 µA DC [C, this report]; the datasheet specifies only loads to ground (review C6, PLAUSIBLE). Bench rows 10 and 23 look for any distortion from it. The op-amp input common mode sits at about 4.4 V, inside the OPA1612's (V−) + 2 V to (V+) − 2 V range [C; D, SBOS450C].

**Level.** The converter's full scale is 1.6 × VCC Vpp differential [D, SBAS448B §7.3.1]. Hot is 0.8 × the differential signal and cold its inverse, so the balanced output is 1.6 × the differential signal: +15.39 dBu at VCC_A 5.04 V [C, this report] (+15.33 dBu at 5.00 V [C, DR1]). @tab-level gives the window.

Table: Output level at 0 dBFS {#tab-level}

| Case | Level | Marker |
|---|---|---|
| Nominal, balanced, unloaded (VCC_A 5.04 V) | +15.39 dBu | [C] this report |
| VCC_A 4.92–5.23 V, R2/R1 ± 2 % | +15.02 to +15.90 dBu | [C] this report |
| Plus the converter gain error, ± 2 % typical, ± 6 % maximum | +14.5 to +16.4 dBu at the maximum | [D] SBAS448B §6.6; [C] |
| Into 10 kΩ balanced (build-out 22 + 47 Ω and up to 2 Ω photorelay per leg, 22 kΩ bleeders) | −0.15 dB | [C] this report |
| Into 600 Ω balanced | −1.87 dB: about +13.5 dBu | [C] this report; [D] AOUT-DEC |
| Channel-to-channel gain mismatch of the converter | ± 2 % typical, ± 6 % maximum (about ± 0.5 dB) | [D] SBAS448B §6.6 |

The target +15 dBu holds into 10 kΩ; into 600 Ω the level is 1.8 dB lower because of the build-out and surge resistors added for protection in review B2 [D, AOUT-DEC]. The bench limit of row 10 (+14.9 to +15.7 dBu, channels within 0.3 dB) is slightly narrower than the design window into 10 kΩ and leaves out the converter's gain error and channel mismatch; a card at the datasheet maximum would fail it (OPEN, a test-limit point for INC-AOUT-TP).

**Headroom.** At 0 dBFS a leg peaks at about 3.41 V around VMID in the worst case [C, this report]. The OPA1612 swings to within 0.2 V of its rails into 10 kΩ and 0.6 V into 2 kΩ [D, SBOS450C §6.5]. With 12V_A at 11.4 V the margin is about 1.3 V to the 1 V estimate used in the sheet [E, AOUT-CALC]. The peak leg current into 600 Ω is about 9.2 mA, far below the op amp's short-circuit current (55 mA typical; no minimum is published) [C; D].

**Noise.** No noise target is set (OPEN). The converter's dynamic range and signal-to-noise ratio are 113 dB typical, 106 dB minimum, A-weighted [D, SBAS448B §6.6]. This report estimates the output stage's own noise from resistor thermal noise and the OPA1612's 1.1 nV/√Hz and 1.7 pA/√Hz [D, SBOS450C]: about 84 nV/√Hz balanced at 50 °C, 11.9 µVrms over 20 kHz (−96.3 dBu); with the converter's typical noise referred to the output (10.2 µVrms) the total is about 15.7 µVrms, −93.9 dBu, a dynamic range of about 109 dB [E, this report: unweighted stage noise added to the A-weighted converter figure]. With the converter at its 106 dB minimum the total is about 25.8 µVrms, −89.6 dBu [E, this report]. VMID noise is common mode on the line outputs (@sec-supplies). The 12V_A ripple reaches the outputs only through the op amps' supply rejection and VMID's 0.07 Hz filter [E]. Bench: noise at every output with the converter at digital zero (OPEN limit).

**Low-frequency response.** The DC block is 2 × 4.7 µF per leg. The −3 dB point is 4.1 Hz into 10 kΩ and 46 Hz into 600 Ω (300 Ω per leg) at nominal capacitance; with −10 % capacitance and −5 % DC bias at 6 V it is 4.8 Hz and 54 Hz [C, this report]. Each figure includes the 71 Ω of build-out, surge resistor and photorelay in series and the 22 kΩ bleeder in parallel; the earlier calculation sheet gave about 58 Hz for 600 Ω without them. Into 600 Ω the 20 Hz–20 kHz flatness target does not hold; this is a stated limit for 600 Ω loads (review C11). With phantom fed in, the X7S capacitors carry about 34–40 V of DC bias; their capacitance then falls (maker's DC-bias curve OPEN) and the corner moves up [E].

### Output protection, phantom fed back into an output, ESD {#sec-protection}

**Phantom fed into an output.** A desk or recorder input with 48 V phantom switched on, patched to an output, feeds each leg through 6.81 kΩ [D, IEC 61938]. With 52 V (the top of P48) and the 22 kΩ bleeder at node Y, Y sits at 39.8 V; the DC block holds it off the op-amp side [C, AOUT-CALC]. The bleeder dissipates 72 mW, 77 % of its rating derated to 94 mW at 75 °C [C, DR8]; this is a fault case of indefinite length, so it is above the 60 % normal-operation power rule but inside the rating (@sec-stress). At the plug-in moment the step current into the clamp diodes at X is 7.7 mA, against the BAV99's 125 mA continuous rating per diode with both loaded [C; D, Nexperia BAV99 data sheet].

**A short with the DC block charged.** Review B2 found that a phantom-powered cable whose hot or cold pin touches pin 1 would discharge the charged DC block straight into the clamp diodes: 17–67 A peak in the first design [C, AOUT-REV B2]. The 47 Ω 1206 resistor added between X and the DC block limits the dump to (39.8 V − 0.7 V) ÷ 47 Ω ≈ 0.83 A with a time constant of 47 Ω × 9.4 µF ≈ 0.44 ms; the energy is about 7.4 mJ per leg, almost all of it in the resistor, with a 33 W peak [C, this report; DR13]. The BAV99's surge rating is 1 A for a 1 ms square pulse and 4 A for 1 µs [D, Nexperia BAV99]; the exponential pulse is inside it. The 1206 resistor's pulse rating was not checked against the maker's curve (OPEN, second-model review A9); bench row 20 shorts each leg 20 times with phantom applied and checks for drift.

**An output short while playing.** A short from hot to cold at 0 dBFS (bench row 20) drives both halves of one OPA1612 through 2 × 71 Ω: about 48 mA peak, close to the op amp's typical 55 mA limit. The package then dissipates about 0.35 W: a junction of about 87 °C at 35 °C room, or 122 °C at 70 °C local air, above the 115 °C rule but inside the 125 °C operating limit and only for the fault's duration. A short from hot to pin 1 loads one half: about 0.24 W, 71 °C or 106 °C. The 47 Ω and 22 Ω resistors carry 54 mW and 25 mW. All [C/E, this report], resistive path only (the DC block adds reactance and lowers the current).

**The photorelay and phantom.** The switch sits on the op-amp side of the DC block, so it never sees phantom DC; its worst off-state voltage is X at the upper clamp (12V_A + 0.7 V) against the op-amp side at ground: at most about 17 V at the 15.7 V cut-off, against the TLP172AM's 60 V rating [C; D].

**Phantom into an unpowered card.** The upper clamp diodes then conduct into 12V_A: up to 16 × 7.6 mA ≈ 122 mA with phantom on every leg [C, AOUT-REV C9], which can lift 12V_A and the motherboard's slot 12 V node behind it. Whether that is harmless for the motherboard is OPEN (review C9).

**ESD.** The XLR side has a 600 Ω ferrite and 1 nF 100 V X7R at the pin, then the DC block and the BAV99 at X; the TVS of the first plan was removed [D, AOUT-CALC]. A charged-pin discharge lands first on the 0603 1 nF capacitor (review C8, PLAUSIBLE). No ESD target, calculation or test exists (OPEN). The XLR shield is bonded at the panel only; the card's RF capacitors return to card ground, which reaches the chassis only through the slot and motherboard (review C7, PLAUSIBLE).

### photorelay mute and pop behaviour {#sec-pop}

**The switch.** TLP172AM: on-resistance 2 Ω maximum, turn-on 2 ms and turn-off 0.5 ms maximum at 5 mA LED current, off-state capacitance 20 pF typical, 60 V off-state rating, two back-to-back MOSFETs (not polarised) [D, TLP172AM data sheet §6, §10, §11, §13]. Its 2 Ω adds to the 69 Ω of build-out and surge resistance per leg [C]. Off-isolation is set by the 20 pF into node X, which only has 100 kΩ to VMID and the DC block and 22 kΩ to ground: about −40 dB at 20 kHz into 10 kΩ, −60 dB at 2 kHz [C, AOUT-REV C1]. A muted channel is therefore not silent at high frequencies if the converter keeps playing; the firmware puts the converter in soft mute first (@sec-tdm). This is an accepted limit (review C1).

**Power-up.** Every photorelay stays open until the Hub's go. VMID rises with a 2.2 s time constant, and each node X follows it through 100 kΩ; the DC block charges through 100 kΩ + 22 kΩ. The resulting bump at the XLR pin is about 0.28 V peak and subsonic [C, this report; AOUT-CALC gives 0.29 V for 2 s]. The VMID capacitors are 22 µF X5R parts: 20 % below nominal, the time constant is 1.76 s and the bump 0.32 V; with their DC-bias loss at 6 V as well (time constant 1.32–1.10 s) it is 0.37–0.41 V [C/E, this report]. A bench limit for this bump should allow for that window. The firmware unmutes at least 16 s after the 12 V came up [D, AOUT-FW]; by then the DC block lags VMID by less than 10 mV, so unmuting gives no audible step [C, this report]. Bench row 12 records the bump; its 0.3 V limit sits inside the window above (OPEN, test-plan limit).

**Converter power-down.** With PSMDA = 1 in register 0x41, a powered-down converter output goes to VCOM, the level it already sits at; with PSMDA = 0 the output would drop to analogue ground: a step of about 2.5 V at each converter output, which the filter stage rejects only as far as its two resistor networks match, so the rest would reach the DC block and the XLR pins as a thump [D, SBAS448B; AOUT-DEC; E]. **Power-warning mute:** when a slot power warning gives at least 25 ms of lead time, the Hub uses the converter's soft mute (MUTDA, a ramp of about 21 ms); otherwise it also sets the fast output power-down (OPEDA = 1111 in register 0x42), which goes straight to VCOM only because PSMDA = 1 [D, AOUT-DEC].

**Unmute and mute order.** Unmute: MUTE_ALL_N = 1, then the channel bits, then converter soft mute off. Mute: converter soft mute on, channel bits off, then optionally MUTE_ALL_N = 0 [D, AOUT-FW]. Node X sits at VMID while muted, and the op-amp output sits at VMID, so closing the switch makes no DC step [C].

**12 V loss while playing.** The supervisor mutes at 9.80–10.60 V; the switch opens within 0.5 ms [C; D]. Clipping first depends on how fast the 12 V falls. If it falls slowly, VMID follows and the op amps keep headroom down to well below the trip [C]. The Hub's firmware soft-mutes the card on any slot power warning (12 V under- or over-voltage, power-good drop) before the hardware mute trips [D, AOUT-DEC]; the analysis below is the hardware fallback. If the 12 V falls fast, VMID is held at up to 6.21 V by its 44 µF, and at full scale (3.41 V peak) the positive swing runs out when 12V_A drops below about 9.8 V into 10 kΩ or 10.2 V into 600 Ω [C, this report]. These levels overlap the trip window, so a short clipped burst before the mute is possible at full scale; at −6 dBFS the op amps need only about 8.1 V, well below the trip [C]. Balanced inputs reject most of the common-mode part (review C2, PLAUSIBLE). Bench rows 14 and 21.

**Power-off.** When VMID collapses, the muted X nodes follow through 100 kΩ, about −1.1 V common mode per leg with a 1.15 s time constant (review C2) [C, AOUT-REV]. D203 and D204 keep the VMID capacitors from discharging through the op-amp inputs (review B3). Bench row 21: ≤ 0.3 V at the outputs.

**Partial 3V3 sag.** In a slow 5 V brown-out the supervisor (VDD ≥ 1.7 V) and the expander (VCC ≥ 1.65 V) can keep running while the converter (VDD ≥ 3.0 V) is out of specification, so noise could reach unmuted outputs (review C10, PLAUSIBLE, OPEN). Bench: ramp 5 V slowly from 5.0 V to 3.0 V with audio playing.

### Headphone amplifier {#sec-hp}

**Circuit.** The NJM4556A (U1201, both halves) runs from 12V_A with its inputs at VMID. Each side is an inverting stage from CH7_HOT (left) or CH8_HOT (right): 39 kΩ in, 20 kΩ feedback, 47 pF across it, then 47 Ω build-out, a photorelay (K1201, K1202) on HP_ON, the 220 µF electrolytic (+ on the amplifier side) and a 10 kΩ bleeder at the jack side; a BAV99 clamps the amplifier side to ground and 12V_A, and R1211/R1212 bias the amplifier side to VMID while muted [D, AOUT-NET]. The headphone mute was added in review B4: before it, a power-off would have put a step of about 3.6 V into 32 Ω [C, AOUT-REV B4].

**Value changes before manufacture.** Two pairs of resistor values were changed on the second-model review (A1, A4) and the design team's ruling [D, AOUT-DEC]:

Table: Headphone value changes {#tab-hpchange}

| Parts | Was | Now | Effect | Marker |
|---|---|---|---|---|
| R1211, R1212 (amplifier-side pre-charge to VMID) | 100 kΩ | 10 kΩ | each 220 µF capacitor charges through 10 kΩ + 10 kΩ in series (left R1211 + R1204, right R1212 + R1208): time constant 24.2 s → 4.4 s | [C] |
| R1202, R1206 (feedback) | 10 kΩ | 20 kΩ | gain −0.256 → −0.513 | [C] |

With 100 kΩ the capacitor was only about half charged at the 16 s unmute and would have lagged VMID by about 3.4 V: a thump of about 1.2 V peak into 32 Ω [C, AOUT-REV; this report]. With 10 kΩ and the firmware's headphone timer of 20 s after 12V_A comes up, the lag is about 0.13 V, a step of about 0.06 V on the amplifier side and about 0.03 V across 32 Ω [C, this report]; the review gave 0.03–0.08 V [C, AOUT-DEC]. The muted DC load on VMID is 0.3 mA per side at the start, falling to zero [C]. The firmware restarts the 20 s timer after any 12V_A dip [D, AOUT-FW]. Bench row 24 (unmute step < 0.1 V).

The gain change raises the full-scale level at the headphones. At 0 dBFS the amplifier gives about 1.16 V rms open circuit, about 0.46 V rms and 6.6 mW into 32 Ω through the 47 Ω build-out [C, AOUT-DEC; this report gives 0.47 V and 7.0 mW at VCC_A 5.04 V]. The firmware starts the headphones at −12 dB with a user-settable maximum, for hearing safety [D, AOUT-FW]. On top of the user maximum, the Hub caps the headphone channels at −12 dB digital (PCM1690 attenuation registers of channels 7 and 8) until bench row 22 shows whether more can be allowed, because U1201 is close to its 300 mW package rating at full scale (calculated 277 mW) [D, AOUT-DEC]. Until then the user can only turn the volume down from the start level. Peak output current is about 21 mA into 32 Ω, 35 mA into a shorted plug, against the NJM4556A's ±70 mA [C; D]. The design-rule test DR14 still checks the old gain window 0.20–0.30 and therefore fails on the specified values; the rule needs updating to the decided gain (OPEN, tooling).

**Dissipation.** @tab-hpheat gives the amplifier's dissipation at 12.3 V.

Table: NJM4556A dissipation {#tab-hpheat}

| Case | Dissipation | Marker |
|---|---|---|
| Quiescent, both halves | 96 mW typical, 148 mW maximum (8 / 12 mA) | [D] NJM4556A data sheet; [C] |
| 0 dBFS sine on both sides into 32 Ω (gain 0.513) | about 277 mW | [C] this report |
| Same at the firmware cap of −12 dB, which is also the default volume | about 187 mW (shorted plug 213 mW) | [C] this report |
| 0 dBFS into a shorted plug on both sides | about 365 mW | [C] this report |
| Package rating (DMP-8) | 300 mW at 25 °C; derating curve and junction limit not published | [D] AOUT-DSR |

At the old gain the full-scale figure was about 220 mW; the change adds about 0.05 W [C, AOUT-CALC]. The maker gives no thermal resistance for the DMP-8; estimates from 120–160 K/W (a multilayer board) give a junction of about 103–114 °C at 70 °C local, and the JEDEC-style 333 K/W implied by the 300 mW rating gives about 162 °C [E, this report]. **The headphone amplifier's temperature cannot be shown to meet the 10 K rule by calculation** (review B5, OPEN); programme material has a crest factor well above a sine's, the default volume and the firmware cap are −12 dB, so real use is at or below the 187 mW row (junction about 92–100 °C at 120–160 K/W) [E]. Bench row 22 measures the case temperature with full-scale sine for 10 minutes; the routing plan's thermal condition (copper and vias at U1201) was applied in the layout [D, AOUT-LAY].

**Other headphone points (second-model review).** A2: at power-off the clamp D1201/D1202 drags the amplifier side down with 12V_A, and the step couples through the 220 µF to the jack (PARTLY; not computed; bench rows 21 and 24; next board version: series resistance before the clamp or the clamp on the jack side). A3: the build-out R217 of VMID sits outside the buffer loop, so the eight converter outputs inject into VMID through their 12 kΩ reference resistors, and the headphones follow VMID at unity: low-frequency crosstalk of about −47 dB per channel was estimated (PARTLY, [E]; balanced outputs cancel it; next board version) [D, AOUT-REV].

### I²C, ID record and back-feed {#sec-i2c}

- **Buses.** The slot I²C passes the TCA9517A buffer U102: side A on 3V3_SLOT (slot pull-ups on the motherboard), side B on the card 3V3 with 4.7 kΩ pull-ups [D, AOUT-NET]. Side B carries the converter (0x4E) and the expander (0x24); neither is in the slot standard's reserved list [D, AOUT-FW]. The buffer's side-B low level (0.45–0.6 V) is below the input-low limits of both [D, TI TCA9517A data sheet; AOUT-REV]. The ID record flags the slot I²C as 100 kHz maximum because of this buffer path [D, AOUT-FW].
- **Interrupt.** The expander's INT goes to the slot INT_N through an SN74LVC1G07 open-drain buffer with partial power-down (Ioff) [D, AOUT-NET].
- **ID record.** The AT24CS02 (U101) on the ID bus at 0x50 (serial number at 0x58) runs from 3V3_SLOT. R101 holds its write-protect pin high to 3V3_SLOT, its own supply, so it cannot back-feed [D, AOUT-NET]. R102 (0 Ω to ground) is DNP: **writing the ID record needs R102 fitted or its pads bridged during the write**. For v1.0.0-rc.1 no soldering is needed: at bench bring-up a temporary short across the R102 pads (a two-pin spring probe or tweezers) is held while the Hub's ID-write command runs (under 1 s, with CRC and read-back), once per card. A bench-only service command can let a card with a blank ID record work as an Audio OUT Card v1.0.0-rc.1 in its slot: it is run only by the project lead from the USB console, held in RAM only, refused while on air and logged; the touchscreen shows the slot as unidentified, and the override ends after the ID write, the read-back and the re-admission [D, AOUT-DEC]. Next board version: write-protect release through the slot expander.
- **Back-feed into an unpowered card.** TDM C: per-slot buffer on the motherboard (@sec-tdm). Slot I²C: buffer side A is powered whenever the slot 5 V is on [D, slot standard]. INT_N: Ioff buffer. 12V_SENSE into P1.1 with 3V3 off: R218 limits the current to about 0.12 mA, inside the expander's ±20 mA clamp-current rating (second-model review A8: harmless) [C; D, TI TCA9535 data sheet]. The slot standard switches 12 V only after 5 V [D].

### Thermal {#sec-thermal}

Table: Estimated junction temperatures at 70 °C local ambient {#tab-thermal}

| Part | Dissipation | Thermal resistance | Junction | Limit | Marker |
|---|---|---|---|---|---|
| TPS7A4901 (U202) | 0.41 W at 12.3 V and 110 mA | 63.4 K/W [D] | 96 °C | 115 °C (125 °C − 10 K) | [C] this report |
| TPS7A4901 at the 15.7 V cut-off (fault) | 0.79 W | 63.4 K/W | 120 °C | 115 °C | [C]; review C3: a fault-only state, accepted |
| PCM1690 (U301) | 0.847 W maximum (558 mW typical) [D] | 29.2 K/W [D] | 95 °C | ambient rating 85 °C; local below 75 °C asked [D, AOUT-CALC] | [C] |
| OPA1612, 600 Ω loads at full scale | about 176 mW per package | 150 K/W (SOIC-8) [D] | 96 °C | 115 °C (operating range to 125 °C) | [C/E] |
| OPA1612, 10 kΩ loads | about 135 mW | 150 K/W | 90 °C | 115 °C | [C/E] |
| AMS1117-3.3 (U201) | 0.18 W; 0.27 W in a 5 V converter failure | 90 K/W (SOT-223 on copper) [D] | 86 °C; 94 °C | 115 °C | [C] |
| NJM4556A (U1201) | 187–277 mW (@tab-hpheat) | not published | 103–114 °C [E] at 120–160 K/W | not published | OPEN, bench row 22 |
| 1206 pre-drop resistors R203–R205 | 134 mW each | — | — | 54 % of 0.25 W | [C, AOUT-CALC] |
| 220 µF electrolytics C1204, C1205 | negligible ripple | — | body about 70 °C [E] | rating 105 °C | [D] AOUT-DSR |

**Criterion.** The 10 K rule is applied to the junction, against the junction or operating limit of each part: 115 °C for parts rated to 125 °C, and the photorelay at 100 °C (110 °C rating). The 85 °C figures of the PCM1690 and the OPA1612 are their specified ambient ranges, not junction limits. The bench reads the package top temperature, which for these small packages lies a few kelvin below the junction [E]; the predicted values for the bench are the junction estimates of @tab-thermal, not the local air temperature. A bench soak at 35 °C room inside the Hub represents the 70 °C local case only if the card's local air is measured beside it.

The thermal layout rules were applied: the regulator, its pre-drop resistors and the op-amp row sit low at the front guide contact zone with stitched ground pours into both guide strips, and the converter sits away from the regulator [D, AOUT-LAY]. The rc1 board has 0.5 oz inner copper (two inner ground planes) where the 4-layer plan asked for 1 oz inner copper “for the OUT card”; the 70 °C local figure was not re-estimated for the 6-layer build (OPEN). Bench row 16 runs one hour at 35 °C room with all channels at −10 dBFS and checks every case temperature against the 10 K rule.

**X5R capacitors near the front edge.** Ten X5R capacitors sit near the warm front edge. They are rated 85 °C, so the 10 K rule asks for 75 °C. @tab-x5r gives the calculated temperature of the board under them, with each part's heat at its real place, a 35 °C room and the fan on.

Table: Board temperature under the X5R capacitors, by mounting (calculated, not measured) {#tab-x5r}

| Mounting | Parts | Usual load | Heavy load | Marker |
|---|---|---|---|---|
| Card not pressed to the guide | C205, C207, C208, C209 | 75–88 °C | 82–97 °C | [C] this report |
| Card not pressed to the guide | C212, C301, C304, C305, C307, C310 | 70–84 °C | 77–93 °C | [C] this report |
| Card pressed with pad and spring strip | C205, C207, C208, C209 | 71 °C | 78 °C | [C] this report |
| Card pressed with pad and spring strip | C212 | 67 °C | 74 °C | [C] this report |

Without the strip the parts can pass their rating, where they lose capacitance and age faster. With it they stay below the rating; at heavy load C205 and C207 to C209 are still 3 K over the 75 °C target. The pressed case was not calculated for the other five parts. Condition for use: the card is pressed to the front guide with the pad and the spring strip, never with the pad alone [D, AOUT-DEC]. **Never run the card at heavy load without the pad and the spring strip.** INC-AOUT-TP step 10.8 measures the body of C205 and C208 (OPEN, bench).

### Reliability estimates {#sec-reliability}

The parts that wear out are the two 220 µF electrolytic capacitors (C1204, C1205). Method: life = rated life × 2^((rated temperature − operating temperature) ÷ 10), with the temperature at the capacitor body.

Table: Life estimates {#tab-life}

| Part | Rated life | Operating temperature | Estimated life | Verdict |
|---|---|---|---|---|
| C1204, C1205, 220 µF 16 V | 2000 h at 105 °C [D, DMBJ RVT series specification] | 70 °C body [E] | about 22,600 h: 5.2 years at 12 hours a day [C] | no lifetime target in AOUT-REQ; recorded |
| Same | as above | 60 °C body [E] | about 45,300 h: 10.3 years at 12 hours a day [C] | recorded |
| TLP172AM LEDs | maker's LED life not checked | 5.3–6.6 mA, far below the 30 mA rating | OPEN | OPEN |

The capacitors sit at the rear of the board near the headphone header [D, CPL]; their ripple current is the headphone signal only, far below the 110 mA rating [D; E].

## Component stress and derating {#sec-stress}

@tab-stress lists the tightest rows. Every other active part sits at or below 63 % of its voltage rating at the 15.7 V cut-off [C, AOUT-CALC].

Table: Tightest stress rows {#tab-stress}

| Part | Case | Stress / rating | Use | Limit | Result |
|---|---|---|---|---|---|
| 1.5 kΩ 0603 LED-string resistors (R415–R1115, R1213) | 12V_A 12.3 V, LED forward voltage at its minimum | 65 mW / 100 mW [D, 0603 thick-film series rating] | 65 % | 60 % | **above the power rule (NOTE)**; 117 mW, above the rating, only at the 15.7 V cut-off [C, this report]; accepted for v1.0.0-rc.1 [D, AOUT-DEC] |
| 22 kΩ 0603 bleeders at node Y | phantom fed into an output | 72 mW / 94 mW derated | 77 % | 80 % of derated (DR8) | PASS by the design rule; fault case [C] |
| NJM4556A | 0 dBFS sine, both sides | about 277 mW / 300 mW package rating | 92 % at 25 °C rating | — | OPEN; firmware cap −12 dB: 187 mW (@sec-hp) |
| TPS7A4901 | 15.7 V cut-off | Tj 120 °C / 125 °C | — | 115 °C | fault only, accepted (review C3) |
| SS8550 (Q202) | 15.7 V cut-off | 15.7 V / 25 V | 63 % | 80 % | PASS [C] |
| BAV99 | short with phantom charge | 0.83 A, 0.44 ms / 1 A at 1 ms square | about 83 % of a square pulse | — | PASS [C/D] |
| 47 Ω 1206 surge resistors | same short | 7.4 mJ, 33 W peak / maker's pulse curve not checked | — | — | OPEN (A9), bench row 20 |
| 4.7 µF 100 V DC block | phantom, op-amp side clamped below ground | 40.5 V / 100 V | 41 % | 80 % | PASS (Annex B) |
| 220 µF 16 V (C1204, C1205) | VMID at the 15.7 V cut-off | 7.93 V / 16 V | 50 % | 80 % | PASS; 98 % if the amplifier output sticks high at the cut-off (Annex B) |
| R213 4.7 kΩ 0402 | 15.7 V cut-off | 47 mW / 62.5 mW | 75 % | 60 % | fault only (second-model review A12: LOW) [C] |
| TCA9535 P1.1 | 15.7 V cut-off | 3.95 V / 5.5 V recommended (6 V absolute) | 72 % | 80 % | PASS [C, DR11] |
| PCM1690 VCC | VCC_A maximum | 5.23 V / 5.5 V recommended, 6.5 V absolute | 95 % / 80 % | — | PASS [C; D] |
| Pre-drop 1206 | 110 mA | 134 mW / 250 mW | 54 % | 60 % | PASS [C] |

**Fault cases outside the table.** A shorted AMS1117 would put up to 5.96 V on 3V3, above the converter's 4 V digital absolute maximum; a shorted TPS7A4901 would put up to 15.7 V on VCC_A, above the converter's 6.5 V absolute maximum [D, SBAS448B §6.1]. Neither case is protected; the capacitors on these rails survive both (Annex B). These are single faults of a regulator, not cases v1.0.0-rc.1 must survive [E].

## Schematic review results {#sec-review}

### Phase-4 independent review

The independent review (AI-assisted) ranked its findings A (will not work), B (robustness and faults), C (production and reliability) and D (tidiness). The fixes were decided by the design team under the project lead's delegation and re-checked by the design-rule tests [D, AOUT-REV; AOUT-DEC].

Table: Phase-4 findings and outcomes {#tab-review}

| ID | Rank | Finding | Outcome |
|---|---|---|---|
| A1 | A | “12 V present” bit stuck at about 1.5 V, never reads 1 | own divider R218/R219 on 12V_A; DR11 (@sec-mute) |
| A2 | A | firmware read the bit while the global mute held the supervisor in reset | the bit is now independent of the global mute; firmware brief updated |
| A3 | A | converter “Auto” mode picks dual rate at 256 fs | firmware sets single rate (0x40 = 0xED); bench row 9 |
| B1 | B | global mute not held at reset (supervisor MR pull-up) | R211 10 kΩ; DR12 |
| B2 | B | a short with phantom charge dumps the DC block into the clamps (17–67 A) | 47 Ω 1206 per leg; build-out 47 → 22 Ω; DR13 (@sec-protection) |
| B3 | B | VMID capacitors back-feed the op-amp inputs at power-off | D203, D204 to 12V_A |
| B4 | B | no headphone mute (about 3.6 V power-off step) | Photorelay pair K1201/K1202 on HP_ON |
| B5 | B | NJM4556A over its package rating | gain lowered and build-out 47 Ω at the time; OPEN after the later gain change (@sec-hp) |
| B6 | B | declared 12 V peak too low | 380 mA in the ID record |
| B7 | B | TDM back-feed into an unpowered converter | closed by the motherboard's per-slot buffers |
| B8 | B | AMS1117 output capacitor below the maker's 22 µF tantalum | 2 × 10 µF tantalum; bench load step |
| C1 | C | muted channel not silent at high frequencies (−40 dB at 20 kHz) | accepted limit; converter soft mute first |
| C2 | C | power-down transient at the outputs | bench rows 14, 21 |
| C3 | C | TPS7A4901 near the 12 V cut-off: Tj up to 119 °C | accepted as a fault-only state |
| C4 | C | AMS1117 minimum load | OPEN, bench row 3 |
| C5 | C | J101 is through-hole | fitted by JLCPCB (@sec-assembly) |
| C6 | C | converter outputs sink DC | PLAUSIBLE; bench THD |
| C7 | C | shield and RF capacitors return to card ground | PLAUSIBLE; spot check |
| C8 | C | ESD lands first on the 1 nF 0603 | OPEN; no ESD test yet |
| C9 | C | phantom into an unpowered card lifts 12V_A | OPEN |
| C10 | C | no 3V3 brown-out supervisor | OPEN; bench ramp |
| C11 | C | X7S DC block: distortion and corner shift into 600 Ω with phantom | stated limit for 600 Ω loads |
| C12 | C | 32 × 1210 MLCC near the rear edge (flex cracking) | layout rule: ≥ 5 mm from the rear edge, long side parallel |
| D1–D6 | D | stale text, test-plan limits, test points, the slot standard's 12 V row | fixed in the design files, except D5 (still differs, @sec-open) |

### Second-model review

The second-model review (AI-assisted) read the design text, the BOM and the netlist with names removed. Each claim was checked against the netlist, BOM or datasheet before it was listed: 2 of the 15 board claims were false and 1 low [D, AOUT-REV].

Table: Second-model review, board points {#tab-secondmodel}

| ID | Claim | Verdict | Outcome |
|---|---|---|---|
| A1 | headphone unmute thump (pre-charge time constant 24 s against the 16 s unmute) | REAL | R1211/R1212 10 kΩ; headphone timer 20 s |
| A2 | headphone power-off thump through D1201/D1202 | PARTLY | bench rows 21, 24; next board version |
| A3 | VMID low-frequency crosstalk into the headphones | PARTLY | Next board version; bench |
| A4 | headphone level only about 0.23 V rms into 32 Ω | REAL (level) | R1202/R1206 20 kΩ, gain −0.513; default −12 dB |
| A5 | 600 Ω level 1.8 dB below +15 dBu | REAL (documentation) | stated as +13.5 dBu into 600 Ω |
| A6 | VMID capacitors rated 6.3 V | FALSE | 25 V by the Samsung part code |
| A7 | X5R DC bias shortens the VMID time constant | PARTLY | bench row 12; next-version note |
| A8 | 12V_SENSE back-feed into P1.1 | FALSE (harmless) | — |
| A9 | 47 Ω 1206 and ferrite pulse rating | OPEN | bench row 20 |
| A10 | NJM4556A temperature | COVERED | review B5, bench row 22 |
| A11 | pin 1 of the polarised parts | REAL (checklist) | checked in JLCPCB's viewer (@sec-jlc) |
| A12 | Q201 forced gain; R213 at the cut-off | LOW | — |
| A13 | X5R temperature near the regulator | COVERED | bench row 16 |
| A14 | BOM line count | PARTLY | 59 lines, 422 parts in the BOM of this release [C, this report] |
| A15 | test pads not in the DNP list | REAL (documentation) | DNP list = R102 + 11 test pads |

## Layout checks {#sec-layout}

### Stack-up and layer use

Table: Layer use, JLC06161H-3313 {#tab-stack}

| Layer | Gerber | Use | Marker |
|---|---|---|---|
| L1 top, 1 oz | GTL | parts and signals | [D] AOUT-LAY |
| L2, 0.5 oz | G1 | solid ground plane, no splits, no tracks | [D] AOUT-LAY |
| L3, 0.5 oz | G2 | signals: converter output bus, TDM, control | [D] AOUT-LAY |
| L4, 0.5 oz | G3 | ground plane | [D] AOUT-LAY |
| L5, 0.5 oz | G4 | power: 12V_A strips, VMID pieces, a 3V3 island, ground fill (poured last) | [D] AOUT-LAY, AOUT-ORD |
| L6 bottom, 1 oz | GBL | channel analogue only over L5 ground; slow control | [D] AOUT-LAY |

The card went from the 4-layer plan to 6 layers during routing, because the eight channels and the converter's 16 output pins could not be routed on four layers in 65 × 100 mm [D, AOUT-DEC]. No impedance control is ordered: the nets are audio and slow digital, and the TDM lines are about 10 mm long [D, AOUT-LAY]. G1 and G3 have the same item count, as expected for two ground planes [C].

### Return paths and crosstalk

- L1 and L3 signals reference the L2 ground; L3 also references L4; L6 analogue runs only over the L5 ground fill, with a 1 mm keep-out from every 12V_A strip [D, AOUT-LAY].
- Where L6 analogue must cross a 12V_A strip, it crosses at right angles, short, both legs of a pair alike: the converter outputs 2–6 cross the 1.2 mm strip at one place, with C401 (100 nF, 12V_A to ground) 0.6 mm from the first crossing and about 7 mm from the last; one leg (DAC_OUT7P) crosses a strip edge with no stitching capacitor within 3 mm. Both accepted for audio frequencies; the second is on the next-version list [D, AOUT-DEC sections C, C2].
- Ground vias beside layer changes: the rule is a ground via within 1 mm of a converter-output via that changes to or from L6 and within 2.5 mm for channel nets. 13 converter-output vias (1.00–2.96 mm, the converter fan-out) and 14 channel-net vias (2.53–4.75 mm) miss it, with no legal spot for a via; accepted because none is a clock net and each sits over ground on L2 and L5 [D, AOUT-DEC sections B, K].
- Crosstalk between routed nets, by the formula X = 2πf·Cm·L·Zv at 10 kHz: 28 couplings, none above −80 dB; the worst are −81 dB [C, AOUT-DEC section D]. Control lines running parallel to high-impedance nodes for more than 10 mm within 0.5 mm: none [C].
- 12V_A carries at most 380 mA [D]; the narrowest L5 strip (1.2 mm, 0.5 oz) carries about 0.8 A at 10 K rise [E, IPC-2221 chart]; one 0.20 mm via about 0.5 A [E]. The vertical 12V_A strip near the clamp column is cut into three islands by via antipads; they are joined by 8 and 11 vias and outer-layer tracks, and the Gerber net check shows no open [D, AOUT-DEC section M].

### Vias and via-in-pad

- 1398 vias of 0.2032 mm drill and 0.457 mm pad, all epoxy-filled and capped (POFV) [C; D, AOUT-JLC].
- Via-in-pad was allowed because every via is filled and capped. The inspector ruled on three lists, all severity 3, all accepted with POFV [D, AOUT-INS; AOUT-DEC section J]:
  - J1: TSSOP and WSON pads narrower than the via ring (U102 pins 1, 5, 6, 8; U202 pins 4, 5, 6, 8; U1301 nine pins; U203 pins 1, 5 and the exposed pad); ring-to-neighbour copper, measured in the layout files, 0.178–0.387 mm, at least the 0.10 mm asked.
  - J2: 0402 parts with a plane via in one pad: 12 fully in a pad, C401 with the drill fully in its pad, and 15 partly in a pad; tombstones are checked at incoming inspection. The design team counts 28 (13 with the drill fully in one pad, 12 plus C401, and 15 partly in a pad), confirmed by the hardware inspector's order-gate count (27 + R101 = 28); INC-AOUT-BG lists the parts, and the first-article check inspects all of them.
  - J3: vias overlapping U301 pads: the drill lies 25–47 % inside pins 1, 9, 24, 28, 46 and 48.

### Design rules and the EasyEDA check {#sec-drc}

Table: EasyEDA DRC after save and reload (3080 items) {#tab-drc}

| Rule or class | Items | Range | Status |
|---|---|---|---|
| Connection | 0 | — | no opens |
| PHANTOM48 0.5 mm class (XLR-side nets) | 2936 | 0.196–0.50 mm | accepted: 0.20–0.5 mm under mask; 4 items at 0.196–0.198 mm accepted as listed exceptions |
| Hole to copper (rule 0.30 mm) | 102 | 0.259–0.298 mm | accepted class (≥ 0.25 mm) |
| Pad to via | 6 | 0.132–0.148 mm | TP1511 (DNP pad) to a ground via 0.132 mm; others listed |
| Via to via, track to track, track to via | 14 | 0.142–0.148 mm | listed exceptions (0.6 mm pitch via pairs) |
| Part outline boxes | 10 | 0.00–0.046 mm | boxes only, not copper; no pad gap below 0.142 mm |
| Differential pair | 12 | — | rule artefact on the converter output pairs (no pair rule needed for audio) |

All values come from the design tools' check of the layout files [C, AOUT-ORD]. JLCPCB's minimum for this build is 0.09–0.10 mm [D, AOUT-JLC]. The base rule is 0.15 mm track and gap; 0.127 mm is allowed on digital nets only [D, AOUT-LAY]. The listed exceptions are sections A–O of the design team's DRC exception record [D, AOUT-DEC], summarised in @tab-drcex.

Table: DRC exception record, sections A–O {#tab-drcex}

| Section | Content | Ruling |
|---|---|---|
| A | 8 gaps below 0.15 mm (0.119–0.140 mm) in an early routing | all resolved before this release |
| B, K | ground-via distance at layer changes | accepted (above) |
| C, C2 | L6 crossings of the 12V_A strips | accepted; one without a capacitor on the next-version list |
| D | crosstalk | 0 of 28 above −80 dB |
| E | no length match on the converter output pairs; a 0.2 mm neck at U301 pin 47 (0.4 mm exposed); 1.10 mm test pads | accepted |
| F | via-to-copper 0.142–0.149 mm (30 items), TP1511 0.132 mm, four PHANTOM48 items 0.196–0.198 mm | accepted (JLCPCB 0.10 mm) |
| G, J | via-in-pad rulings | accepted with POFV |
| H | 39 ground vias in the guide strips | intended |
| I | a planned extra 100 nF at a 12V_A crossing | dropped: no legal via spot; C401 serves |
| L | push of the routing to EasyEDA: L5 pours corrected to the routing planes, zero-length dots removed; inspector severity-3 items left as checked (acid traps, a via ring overlapping a pad by 0.04 mm, narrow segments) | accepted |
| M | order-gate rulings: L5 12V_A islands (G1b), an unpowered VMID island deleted (G1a), U301 mask dam 0.092 mm (G2, gang relief), a via in a fiducial ring (G3), small items (G5–G7) | accepted |
| N | BOM value changes R1202/R1206, R1211/R1212 | @sec-hp |
| O | silkscreen-only revisions apO9d and apO9e | inspector PASS |

### Edge and guide zones

The slot uses the right-angle header J101 on the bottom edge; the card has no edge fingers [D]. Ground pours on L1 and L6 run in the front and rear guide strips (front 0.43–3.0 mm × 0.43–84 mm, rear 62–64.57 mm × 0.43–26 mm), stitched by 39 vias at a pitch of 2.8 mm or less, with nothing else in the strips [D, AOUT-DEC section H]. The five XH headers stand on the rear edge above the rear guide; the 1210 DC-block capacitors keep at least 5 mm from the rear edge with their long side parallel to it (review C12) [D, AOUT-LAY].

## Gerber and silkscreen checks {#sec-gerber}

- **Archive content:** six copper layers (GTL, G1–G4, GBL), two masks, top paste, two silkscreens, outline, document and drill-drawing layers, a plated drill file and a via drill file, and a flying-probe file [C, this report]. The bottom mask opens only the 60 through-hole pads [C, AOUT-GBR].
- **Outline:** 65.000 × 100.000 mm rectangle at the origin; no non-plated holes [C].
- **U301 solder mask:** the dam between the 0.5 mm-pitch pads is 0.092 mm, below JLCPCB's 0.10 mm green-mask minimum; gang relief (one opening per pin row) was accepted, stated in the assembly remark, and is checked at first article for bridges (bench row 0) [D, AOUT-DEC section M].
- **Top silkscreen:** 92 of 434 designators fit on the board; the rest are hidden and shown in the assembly drawing `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf` [D, AOUT-GBR]. The inspector passed the revised top silk (apO9d) [D, AOUT-INS].
- **Back silkscreen:** logo, QR code (to the project's video channel), board information and a test-point table with a label at every test pad except TP1507 (no free spot) (37 strings added in apO9e, none of the earlier ink lost, at least 2.0 mm from mask openings) [D, AOUT-GBR]. Inspector PASS [D, AOUT-INS]. JLCPCB's bottom preview shows the back seen through the board, so the text looks mirrored there; that is normal [D, AOUT-JLC].

## BOM, CPL and JLCPCB checks {#sec-jlc}

- **BOM and CPL:** 59 lines, 422 parts; the CPL “Device” column still names the old-value parts for R1202, R1206, R1211 and R1212 (positions and rotations are unaffected; JLCPCB places from the BOM’s LCSC codes), so the BOM is the source for those values; CPL 434 rows, all top side; the 12 rows not in the BOM are R102 and TP1501, TP1505–TP1514 [C, this report]. JLCPCB's “not assembled” list showed exactly these 12 [D, AOUT-JLC].
- **JLCPCB BOM match:** 59 of 59 lines found and confirmed, all with our LCSC codes, no stock warning [D, AOUT-JLC]. The BOM lists C6186 (LCSC) for U201 (AMS1117-3.3).
- **Pin 1 in the 2D placement viewer:** checked against the expected corner from the CPL for U301, U1301, U102, U103, U204, U101, U201, U202, U401–U1101, U1201, the LEDs, the transistor groups, the TLP172AM groups, K1201/K1202, Q1201 and the XH headers and J101; Q202, C203 and U203 in the earlier quote with the same CPL; all matched [D, AOUT-JLC]. The complete list of all 79 polarised parts (including the 18 BAV99, D203/D204, C220 and C1204/C1205), with pad 1, net and the preview result, is INC-AOUT-BG Annex A: 79 of 79 as expected. Nothing was moved or rotated in the viewer.
- **Limits of the preview:** the preview is not the final placement; JLCPCB checks that itself. Non-polarised resistors and capacitors were not checked for rotation, as it does not matter for them.
- **Order settings**: 6 layers, 65 × 100 mm, 1.6 mm, JLC06161H-3313, 1 oz outer and 0.5 oz inner, FR-4, ENIG 1 µ", green mask, white silk, epoxy filled and capped vias, minimum via 0.2 mm (which forces TG155 and the 4-wire Kelvin test), ± 0.2 mm outline, no order mark, IPC Class 2; Economic assembly, top side, assembly for 2 of the 5 boards, parts placement confirmation on [D, AOUT-JLC].
- **PCB remark:** “Epoxy filled & capped (POFV) for all 0.20 mm drill vias, including via-in-pad; no component holes filled.” [D, AOUT-ORD].

## Assembly and reflow {#sec-assembly}

JLCPCB Economic assembly uses a fixed reflow profile of 255 ± 5 °C. The project rule asks that every reflowed part is rated for at least 260 °C; otherwise it is hand-fitted or goes on the question list for JLCPCB [D, project rules].

- **Assembly remark** (three points) [D, AOUT-ORD]: (1) U301 HTSSOP-48, 0.5 mm pitch: gang relief is acceptable; (2) J101, J1201 and J1401–J1404 are through-hole: hand solder, not reflow; (3) please confirm reflow at 255 ± 5 °C for the parts with no published ≥ 260 °C rating, and contact us before production if it is not possible.
- **Parts on the confirmation list** (19 LCSC codes): TLP172AM (C2152276, 260 °C but no moisture-sensitivity level published), the 220 µF electrolytic (C970695, rated 260 °C for 5 s and one reflow only: no margin), and C7171, C8598, C2500, C20526, C8542, C2060969, C1002, C1015, C2286, C385986, C1555, C1567, C43847, C107039, C6186, C94590, C181276 [D, AOUT-DSR; AOUT-ORD]. **OPEN: the documents on file do not fully cover this profile for these parts; ask JLCPCB to confirm each of them before assembly.** Two of the 19 do have a 260 °C peak in TI's package data and were listed only to be safe: the OPA1612 (C94590, MSL 2) and the PCM1690 (C181276, MSL 3, 168 h floor life) [D, TI package addenda]. The PCM1690's MSL 3 is worth a question to JLCPCB on baking and floor life (OPEN).
- **Rated parts:** NJM4556A (260 °C, MSL 1), TPS7A4901 (260 °C, MSL 2), TPS3808 (the fitted DRV version TPS3808G01DRVR: Level-1-260C-UNLIM, i.e. 260 °C, MSL 1) [D, AOUT-DSR; TI Package Option Addendum].
- **Through-hole parts:** J101 and the five S4B-XH-A headers are fitted by JLCPCB by hand; the XH headers are rated for wave or dip soldering at 260 ± 5 °C for 5 s and have no reflow rating [D, AOUT-DSR]. The project lead fits nothing by hand.
- **Programming:** no part needs programming before assembly. The ID memory is written on the board, with R102 fitted or bridged (@sec-i2c).

## Hardware inspector results {#sec-inspector}

The hardware inspector (AI-assisted) read only the exported files [D, AOUT-INS].

- **Routing (inspector report, rc1 routing):** full check of the rc1 routing; rulings J1–J3 on via-in-pad (all severity 3, accepted with POFV), findings F1 (import routes only) and F3 (vias measured at 0.457 mm) applied before the push.
- **Order gate (inspector report): PASS, no severity-1 item.** Items G1–G7 were ruled (@tab-drcex, section M); the re-run after G1 (the deleted VMID island) passed.
- **BOM rows of the value change (apO9c): PASS.** Gerber of apO9c identical to apO9b, 0 pixels different.
- **Top silk (apO9d) and back silk (apO9e): PASS** (inspector reports).
- **JLCPCB form and order set (inspector report): SUBMIT-OK.**

## Results against requirements {#sec-results}

Table: Results against requirements {#tab-results}

| Requirement | Target | Design result | Status |
|---|---|---|---|
| Level | 0 dBFS = +15 dBu [D] | +15.39 dBu nominal into no load, −0.15 dB into 10 kΩ; +13.5 dBu into 600 Ω [C] | PASS on paper; bench OPEN (row 10); 600 Ω level stated |
| Frequency response | −0.5 to +0.1 dB, 20 Hz–20 kHz, 10 kΩ [T] | −0.12 dB (filter) −0.04 dB (converter) at 20 kHz; 4.8 Hz corner [C; D] | PASS on paper; bench OPEN (row 11) |
| Muted when unpowered and after reset | [D] | normally open photorelay, pull-downs, supervisor gate [D] | PASS on paper; bench OPEN (rows 5, 19) |
| Mute on a missing 12 V | [D] | 9.80–10.60 V trip [C] | PASS on paper; bench OPEN (rows 8, 14); full-scale clipping overlap noted, firmware soft-mute first (@sec-pop) |
| 12 V missing reported | [D] | P1.1, own divider, about 9.3 V [C] | PASS on paper; bench OPEN (row 18) |
| Phantom fed into an output | no damage [D] | 39.8 V on 100 V parts; short dump 0.83 A, 0.44 ms [C] | CONDITIONAL: 47 Ω pulse rating OPEN; bench rows 13, 20 |
| TDM C 8 × 32 at 12.288 MHz, SCKI = BCLK | [D] | timing margin about 27 ns [E]; duty cycle of the motherboard clock OPEN | CONDITIONAL: clock duty cycle OPEN; bench rows 9, 23 |
| 5 V before the go | ≤ 0.35 A [D] | 0.232 A [C] | PASS on paper; bench OPEN (row 3) |
| 5 V input capacitance | ≤ 47 µF [D] | 42.7 µF nominal, 47.0 µF at +10 % [C] | PASS, at the limit with tolerance; accepted [D, AOUT-DEC] |
| 12 V input capacitance and ramp | ≤ 120 µF [D] | 73.4 µF [C] | PASS |
| 12 V budget | ID record 380 / 250 mA [D] | about 343 / 212 mA [C] | PASS on paper, 10 % margin on the peak; bench OPEN (row 6) |
| 3V3_SLOT | ≤ 5 mA [D] | ID memory and buffer side A only [D] | PASS on paper; bench OPEN (row 3) |
| Back-feed | none [D] | buffers on the motherboard and Ioff parts on the card [D] | CONDITIONAL: phantom into an unpowered card OPEN |
| Thermal | ≥ 10 K below every rating [D] | regulator, converter, op amps PASS [C/E]; headphone amplifier OPEN (firmware cap −12 dB) | OPEN for U1201; bench rows 16, 22 |
| Electrolytics | 105 °C [D] | 105 °C part [D] | PASS |
| Capacitor voltage | 80 % rule [D] | all 130 pass; lowest 2.02 [C] | PASS |
| Crosstalk (layout) | ≤ −80 dB at 10 kHz [T] | worst −81 dB [C] | PASS |
| Noise, distortion, ESD | no target set | estimates only | OPEN |
| Build | top-side, 260 °C or listed [D] | 19 parts listed for JLCPCB [D] | OPEN: the documents on file do not fully cover the profile for these parts |

## Open items and bench gates {#sec-open}

**Questions to suppliers**

- JLCPCB: reflow confirmation for the 19 listed parts, the through-hole hand soldering, gang relief at U301, POFV in 0402 pads (@sec-assembly).
- JLCPCB: the PCM1690 floor life (MSL 3).
- Maker data: the NJM4556A thermal resistance and junction limit; the 47 Ω 1206 pulse curve; the DC-bias curve of the 4.7 µF 100 V X7S DC block; the TPS7A4901 soft-start time with 10 nF.

**Points to watch, found or confirmed in this report, with the design team's ruling** (none changes this board version) [D, AOUT-DEC]:

- The nine 1.5 kΩ 0603 LED-string resistors use about 65 % of their 0.1 W rating at 12.3 V, above the 60 % power rule, and about 117 % at the 15.7 V cut-off (@sec-stress). **Accepted for v1.0.0-rc.1**; the bench measures the string current (row 6 area, TP 3.10). Next board version: 1206 parts or 2 × 3.0 kΩ.
- NJM4556A: about 277 mW at full-scale sine on both sides and 365 mW into a shorted plug, against a 300 mW package rating with no published derating; the gain change added about 0.05 W (@sec-hp). **Firmware cap at −12 dB digital** on channels 7 and 8 (about 187 mW), on top of the user maximum; a ruling after bench row 22 decides whether more can be allowed. Next board version: lower gain or a larger package.
- 5 V input capacitance 42.7 µF nominal, 47.0 µF at +10 % tolerance, against the 47 µF limit (@sec-power). **Accepted**: 47.0 µF is the +10 % worst case and equals the limit. The next board version removes one capacitor.
- Fast 12 V loss at full scale: op-amp clipping and the supervisor trip overlap (@sec-pop). **Firmware rule:** the Hub soft-mutes the card on any slot power warning before the hardware mute trips. The bench tests at −6 dBFS and records the full-scale result (rows 14, 21).
- 220 µF headphone capacitors at 98 % of their rating if the amplifier output sticks high at the 15.7 V cut-off (Annex B). **Agreed:** 25 V parts in the next board version.
- Writing the ID record needs the R102 pads shorted. **Decided:** a temporary short across the pads (spring probe or tweezers) during the Hub's ID-write command at bench bring-up, once per card; no soldering (@sec-i2c). Next board version: write-protect release through the slot expander.
- Ten X5R capacitors near the front edge can pass their 85 °C rating by calculation if the card is not pressed to the guide (@tab-x5r). **Condition:** the card is pressed to the front guide with the pad and the spring strip, never with the pad alone; INC-AOUT-TP step 10.8 measures C205 and C208.
- The motherboard BCLK must have a 40–60 % duty cycle, because it is also the converter's system clock (@sec-tdm). **OPEN (bench):** the motherboard guarantees 40–60 % by a firmware rule (even clock divider, about 47.5–52.5 % [E]); verified at the bench, row 9 and the motherboard bring-up.
- TDM back-feed on the bench: the clocks stop before the card's 5 V goes off (@sec-tdm). **Agreed** as a bench rule.

**Open from the reviews:** B5 (headphone amplifier heat), B8 and C4 (AMS1117 stability and minimum load), C2, C9, C10 (power-down, phantom into an unpowered card, brown-out), C6 (converter DC sink), C7 and C8 (RF return and ESD), A2, A3, A7, A9 of the second-model review.

**Sources that disagree** (documentation; the order files win):

- The design-rule test DR14 still checks the old headphone gain window (fails on the released 0.513).
- The bench limit of row 10 (+14.9 to +15.7 dBu, channels within 0.3 dB) is narrower than the design window into 10 kΩ (+14.87 to +15.75 dBu) and leaves out the converter's gain error and channel mismatch (± 6 % maximum).
- The slot standard's Audio OUT row gives 12 V 0.27 A typical and 0.45 A worst; the ID record gives 380 mA peak and 250 mA busy (review D5).
- The requirement text gives +15 dBu “into 600 Ω / 10 kΩ”; as designed it is +13.5 dBu into 600 Ω.
- The 4-layer layout notes asked for 1 oz inner copper for heat; the 6-layer order has 0.5 oz inner copper, and the thermal estimate was not redone.
- The design model file still carries the old headphone resistor values, and the CPL “Device” column still names the old-value parts for R1202, R1206, R1211 and R1212; the netlist of the order set was exported before the value change (connectivity unchanged). The BOM and the schematic PDF of this release carry the specified values (20 kΩ, 10 kΩ) and are the source for those four parts.

**Next-version list** [D, AOUT-DEC]: a stitching capacitor at the DAC_OUT7P strip crossing; U301 mask expansion 0.03 mm (dam about 0.13 mm); a proper VMID via pattern for the remaining small VMID island or none; a ≥ 0.5 mm neck on the L5 12V_A strip; 1.0 mm test pads with TP1511 at least 0.15 mm from its ground via; vias out of the fiducial ring; headphone power-off thump (series resistance before the clamp or the clamp on the jack side); VMID buffer feedback from the VMID side or a larger C218; C0G or film VMID capacitors if bench row 12 fails; pulse-rated surge resistors if needed; room for designators at placement.

**Bench gates.** The bring-up order and limits are in INC-AOUT-TP: first-article inspection (row 0: U301 bridges, tombstones), unpowered checks (1, 2), 5 V only (3–5), 12 V on (6–8), converter and TDM (9), audio (10–12), faults (13, 14, 20, 21), headphones (15, 24), heat (16, 22), review checks (18, 19), the clock check (23) and the production test (17).

## Limits of this evidence {#sec-limits}

- The card is under development; no value is measured yet. Every result is a calculation, an estimate, a datasheet figure or a file check.
- Calculations use datasheet limits where they exist and typical values where they do not; each typical value is marked. Several key figures exist only as typicals (converter noise, op-amp current at 25 °C, LED forward voltage at low current).
- No circuit simulation was made of the output stage, the mute transients, the phantom short or ESD.
- The 70 °C local ambient is an estimate from the 4-layer planning stage; no whole-box thermal run exists yet.
- The design-rule tests were re-run on the BOM of this release; the calculation sheet was not changed after capture, and its stale inputs are named in @tab-sims.
- These documents were written from the design records by the design team with AI assistance; the independent review, the second-model review and the hardware inspector (all AI-assisted) checked the design files, not these documents.

## Files and reproduction {#sec-files}

The scripts behind this report are internal design records under the project's MIT licence; they are not part of this release, and they are not published. @tab-files lists them with the first 16 hexadecimal digits of their SHA-256, so the files can be checked against this report.

Table: Files behind this report {#tab-files}

| File | Purpose | SHA-256 (first 16 digits) |
|---|---|---|
| calcs.py | calculation sheet | b52675c875067303 |
| design_rules_out.py | design-rule tests DR1–DR14 | d0ae100a4b640751 |
| ar_checks.py | checks of this report and Annex B | 01389e4dc7e1c16a |
| INC-AOUT-AR_annexB_capacitor_voltage.csv | Annex B, published with this report | — |

Each script runs with Python 3, for example `py -3 ar_checks.py`; the design-rule tests read the BOM, ar_checks reads the netlist of the order set.

## Annex A: Evidence register {-}

The evidence files are the design repository's internal records and are not part of the public release. The public release carries these documents, the schematic `schematic/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_SCH.pdf` (with the specified headphone values), the 3D model in `3d/`, the order files (`order_files/`: Gerber archive, BOM, CPL), the full placement list `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv`, the assembly drawing `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf` and `data/INC-AOUT-AR_annexB_capacitor_voltage.csv`. @tab-register defines every evidence ID used in the Audio OUT Card documents.

Table: Evidence IDs and their content {#tab-register}

| ID | Title and date | Content | Revision or hash |
|---|---|---|---|
| AOUT-REQ | Audio OUT Card requirements: the project lead's decisions, with a later note on levels | slot pins, slots S1–S4, TDM C format, op amps, photorelay mute, DC block, headers, headphone amplifier, 12 V budget, heat rule, start-up and “12 V missing” rules, I²C addresses | phase 1, revision 2 |
| AOUT-DEC | Decision log of the design team under the project lead's delegation | phase-4 fixes, the 6-layer change, via-in-pad and POFV, DRC exception record sections A–O, order-gate rulings, the headphone value changes, next-version list; the design team's ruling on the design points P1–P9 of this report (LED resistors, headphone cap, now −12 dB, 5 V capacitance, soft-mute rule, C1204/C1205, bench clock rule, BCLK duty cycle, ID write path) and on the PCM1690 initialisation (0x40 = 0xED, 0x41 = 0x80 + format, power-warning mute path, clock rule) | DRC exception record |
| AOUT-CALC | Calculations and pre-layout checks | calculation sheet and its output, design-rule tests DR1–DR14, pre-layout report (ERC, netlist against the model, pin rules, BOM), pin-rule check, TDM check of the converter | calculation output “PASS, 0 fail”; scripts in @tab-files |
| AOUT-DSR | Datasheet reviews, corrected | reflow rating, moisture level and key values of TLP172AM, the 220 µF capacitor, S4B-XH-A, NJM4556A, TPS7A4901, TPS3808 (package correction to DRV); PCM1690 TDM and clock check | with the correction |
| AOUT-NET | Netlist of the order set, exported (EasyEDA Pro 4.1, JSON), and IPC-D-356A netlist | 434 parts, 282 nets, 1125 pins | SHA-256 `a4458c88c17b1f4d88cf9837379ae7d685cb79b503096960c6530cde39a71ff9` |
| AOUT-LAY | Layout notes, routing plan and placement notes | stack-up use, net classes, thermal placement, guide zones, rear connectors, L5 strips and L6 rules | revision 0.1 with the 6-layer decisions |
| AOUT-GBR | Gerber archive of the order set and its checks | outline, drills, layer content; the apO9d/apO9e silk differences; back silk image | SHA-256 `e23468e6fc848c3b074dbeec8c5c5db99f122e33a65fba550458324e5b34b116` (996,434 bytes) |
| AOUT-INS | Hardware inspector (AI-assisted) reports | rc1 routing, order gate and G1 re-run, BOM rows and Gerber identity of apO9c, top silk apO9d, back silk apO9e, SUBMIT-OK apO9e | one report each |
| AOUT-ORD | Order notes and order-set record | order settings, PCB and assembly remarks, parts not assembled, JLCPCB question list, EasyEDA push record and DRC triage | BOM SHA-256 `31906bd62643c5804448372600c63bf68c82a1fb3d13d20bf42167bfd9694355`; CPL SHA-256 `206a7b0f8a71317abe629cb62c864a9d0b9aff75e1411298c74d169c1337e85f` |
| AOUT-JLC | JLCPCB order-page checks | form settings as filled, BOM match 59 of 59, not-assembled list, pin 1 in the 2D viewer, back preview | with the BOM, CPL and Gerber above |
| AOUT-TST | Audio OUT Card bench test plan | rows 0–24 with limits and sources, test-point map | revision 0.1 with its updates |
| AOUT-FW | Audio OUT Card firmware brief, revision 0.2 | ID record values, I²C devices and addresses, expander pin map, start, mute and reset sequences, headphone timer and default volume | revision 0.2 |
| AOUT-REV | Phase-4 independent schematic review and second-model review with triage | findings A1–A3, B1–B8, C1–C12, D1–D6; second-model claims A1–A15 with verdicts | one issue each |

Third-party datasheets used (cited by maker and part number, not attached): TI PCM1690 (SBAS448B), OPA1612 (SBOS450C), TPS7A4901 (SBVS121E), TPS3808 (SBVS050N), TCA9535, TCA9517A, SN74LVC1G07; Advanced Monolithic Systems AMS1117; Nisshinbo (formerly JRC) NJM4556AM; Toshiba TLP172AM (Rev. 11.0.A); Nexperia BAV99; CJ B5819W, MMBT3904, SS8550; DMBJ RVT series (RVT1C221M0607); JST XH (T-1-2187); Microchip AT24CS02; Taiyo Yuden HMK325C7475KMHPE; Kyocera AVX TAJ; Samsung, Yageo and FH capacitors; UNI-ROYAL resistors; Sunlord ferrites. Standards: IEC 61938 (phantom power), IPC-2221 (current capacity, estimate only).

## Annex B: Capacitor voltage check {-}

The full table, one row per capacitor group with its nets, is `data/INC-AOUT-AR_annexB_capacitor_voltage.csv`. Nets come from the netlist of the order set; parts and ratings from the BOM and the maker part numbers. Rule: rating ÷ worst voltage ≥ 1.25 (80 % derating); 5 V capacitors rated at least 10 V.

- **Worst case** = the highest voltage in normal operation at tolerance limits, plus the supply limits named by the slot standard and the Power Board: the slot 5 V at 5.96 V in a converter failure and the 12 V at its 15.7 V cut-off. Capacitors between two op-amp nodes are bounded by the 12V_A rail. On the XLR side the worst case is IEC 61938 phantom at 52 V fed back into an output.
- **Fault bound** (a separate column) = one regulator pass element or one amplifier output failed: the AMS1117 or the motherboard 3.3 V buck shorted (5.96 V), the TPS7A4901 shorted (VCC_A = 15.7 V), a VMID divider resistor open or the VMID buffer stuck high (15.7 V), the headphone amplifier stuck high (15.7 V), or a stiff 52 V on an XLR pin with no feed resistor.

Table: Capacitor voltage summary (130 fitted capacitors) {#tab-capv}

| Capacitors | Rating | Net | Worst voltage | Ratio | Result |
|---|---|---|---|---|---|
| C406–C409 and the same four in each channel (32 × 4.7 µF X7S 1210) | 100 V | DC block, Z to Y | 40.5 V [C]; fault bound 52.7 V | 2.47; fault 1.90 | PASS |
| C410, C411 and the same pair in each channel (16 × 1 nF X7R 0603) | 100 V | XLR pins to ground | 39.8 V [C]; fault bound 52 V | 2.51; fault 1.92 | PASS; ESD not computed (OPEN) |
| C1204, C1205 (220 µF electrolytic) | 16 V | HP_LB (+) to HP_L | 7.93 V (VMID at the cut-off) [C]; fault bound 15.7 V | 2.02; fault 1.02 | PASS; fault bound below the rule, inside the rating (NOTE) |
| C216, C217, C218 (22 µF X5R) | 25 V | VMID_RAW, VMID | 7.93 V [C]; fault bound 15.7 V | 3.15; fault 1.59 | PASS |
| C212, C301, C304 (10 µF X5R); C302, C305 (1 µF) | 25 V | VCC_A | 5.23 V [C]; fault bound 15.7 V | 4.78; fault 1.59 | PASS |
| C213, C303, C306 (100 nF); C210 (10 nF, VCC_A to LDO_FB) | 50 V | VCC_A; feed-forward | 5.23 V; 4.05 V [C] | 9.56; 12.3 | PASS |
| C205, C206; C207, C208; C209 (10 µF X5R 1206, 100 nF) | 50 V | 12V_SLOT, 12V_A, 12V_PRE | 15.7 V cut-off [D] | 3.18 | PASS |
| C219, C401, C501 … C1101, C1201 (10 × 100 nF) | 50 V | 12V_A | 15.7 V [D] | 3.18 | PASS |
| 16 × 330 pF, 8 × 1.5 nF C0G, 8 × 22 pF C0G, C1202, C1203 (47 pF) | 50 V | filter, inverter and headphone feedback nodes | bounded by 12V_A, 15.7 V [C] | 3.18 | PASS |
| C201 (10 µF X5R); C202 (100 nF) | 25 V; 50 V | 5V_SLOT | 5.96 V converter failure [D] | 4.19; 8.39 | PASS |
| C203, C220 (10 µF tantalum) | 16 V | 3V3 | 3.399 V [D]; fault bound 5.96 V | 4.71; fault 2.68 | PASS; also inside the usual 50 % tantalum derating in the fault |
| C307 (10 µF), C308, C1302 (1 µF) | 25 V | 3V3 | 3.399 V [D]; fault bound 5.96 V | 7.36; fault 4.19 | PASS |
| C104, C105, C204, C215, C309, C1301 (100 nF) | 50 V | 3V3 | 3.399 V; fault bound 5.96 V | 14.7; fault 8.39 | PASS |
| C101 (1 µF), C102, C103 (100 nF) | 25 V; 50 V | 3V3_SLOT | 3.3 V nominal [D] (tolerance not stated in the slot standard); fault bound 5.96 V | 7.58 / 15.2; fault 4.19 / 8.39 | PASS |
| C310 (10 µF) | 25 V | DAC_VCOM | 2.62 V [D/C] | 9.54 | PASS |
| C211 (10 nF), C214 (1 nF) | 50 V | LDO_NR; SUP_SENSE | 1.21 V; 0.63 V [D/C] | 41; 79 | PASS |

**Summary:** 130 fitted capacitors in 29 groups; all pass the derating rule in the worst case, with a lowest ratio of 2.02 (C1204, C1205) [C]. In the fault bound only C1204 and C1205 fall below the rule (ratio 1.02, 98 % of the rating), still inside their rating. The 100 V X7S DC-block capacitors lose capacitance under phantom bias; that moves the low-frequency corner (@sec-output), not the voltage stress. The netlist's own rating field is empty for the DC-block part; its 100 V rating comes from the maker part number (Taiyo Yuden HMK series) [D].

## Colophon {-}

- **Document**: INC-AOUT-AR revision 1.5, Preliminary, 2026-12-28.
- **Source**: `docs_oshwlab/src/INC-AOUT-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-AOUT-AR, revision 1.5). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. No EMC, ESD or safety test has been made.
