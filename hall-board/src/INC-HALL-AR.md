---
doc_id: INC-HALL-AR
title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked before the first order of v1.0.0-rc.1, with every result traced to its source file"
doc_type: Design analysis report
board: "HALL Board"
board_version: "v1.0.0-rc.1"
applies_to: "HALL Board v1.0.0-rc.1 (order files rev2b, 11 Dec 2026)"
revision: "1.7"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (AI-assisted design-file checks quoted here)", "Independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md)", "Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md); every point checked against the design files, no number taken from a reviewer"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “HALL Board v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Before ordering, the HALL Board was checked file by file: the schematic against the part datasheets pin by pin,
  the Gerber copper against the schematic netlist, the part list against the placement file, the board against the
  motherboard it sits on, and every capacitor against the worst voltage it can see. The file checks found no open,
  no short and no wrong pin in the order files; two pin maps rest on the standard pinout only, and two severity-2
  questions stay open for the bench. This report lists each check, its result and the file that holds it. Nothing is measured yet; the
  bench gates are in INC-HALL-TP.
keywords: [verification, design review, USB-C PD, eFuse, isolation, creepage, derating, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: U605 over-voltage basis and C627 margin, plated-hole count, pin-check sources, J611/J610 numbering, reflow wording, edge rails, ground reference of the barrel flag, limits of the evidence", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: summary wording, net-count note, live-backup physics, input-trace basis, gate list aligned with the test plan, unpowered-pin and opto-margin items (OPEN), public and internal sources, approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); C422 not fitted on the first motherboard (new free height OPEN); C627 margin accepted (review B4) with a bench VBUS check; schematic errata note removed (notes corrected)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet", rev: "1.9"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
  - {id: INC-HALL-BG, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Build and Ordering Note", rev: "1.9"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

**Result.** The order files (rev2b) match the schematic copper for copper: 131 nets, 562 pads, no open and no short. Every IC, relay, diode, transistor and connector has the right pin on the right net (SC16IS752 and 1N4148W checked against their standard pinout only, @sec-limits). Every capacitor has at least 1.5× margin to the worst voltage of its net, except one open case: C627 on PPHV has 1.67× at the normal 21 V, but U605's over-voltage threshold in this mode is not stated by TI, so its bound is U605's 28 V absolute maximum (1.25×) until the bench shows otherwise (@sec-stress). The board fits the motherboard and clears its network jack. The inspector's reviews found no severity-1 defect in the HALL Board files (two severity-2 questions, H-01 and H-02, stay open for the bench and the assembly); the one severity-1 for the pair (the HALL Board edge hit the motherboard's RJ45 jack) was fixed by a new outline before the order (@sec-decisions).

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. The board is under development, with no measured values yet. The evidence has three kinds:

1. **Checks of the design files**: schematic netlist, bill of materials (BOM), placement file (CPL), Gerber and drill files, compared with each other, with the part datasheets and with the motherboard's files. These are exact.
2. **Calculations** with part tolerances (voltage windows, stress, currents). Each names its inputs.
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and in the test plan INC-HALL-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist re-extracted from the Gerber copper, 4 layers and 454 plated holes (388 vias; the inspector report counts 842 because the via drill file repeats the vias) | 131 nets, 562 pads: 0 opens, 0 shorts | [C] HALL-CHK-003, HALL-CHK-004 |
| Board netlist against the schematic netlist | 109 multi-pin nets on both, identical pin groups. The 131 copper nets above also count copper with a single pad (unconnected pins and pads), which the multi-pin comparison leaves out [E] | [C] HALL-CHK-003 |
| Pin-by-pin datasheet check | 16 part types against their datasheets (LTV-357T, SM712 and AO3400A re-read on 11 Dec 2026), 2 from the standard pinout (SC16IS752, 1N4148W): all PASS | [D/E] HALL-CHK-002 |
| Smallest gap between two nets | top 0.169, inner 0.200, bottom 0.175 mm (rule 0.152 mm) | [C] HALL-CHK-004 |
| Copper to the board edge | 0.25 mm ± 0.04 (JLCPCB needs 0.2 mm) | [C] HALL-CHK-004 |
| Capacitor voltage, worst case | every part ≥ 1.5× its worst voltage, except C627: 1.67× at the normal 21 V, 1.25× against U605's 28 V absolute maximum (OPEN, see @sec-stress) | [C] HALL-CALC-001 |
| DMX isolation creepage on the board | 9.53 mm and 12.19 mm (rule 8 mm) | [C] HALL-LAY-001 |
| J611 mated with motherboard J610 | 16/16 by net and by pad position; numbering reversed across the pair (J611 pin p mates with J610 pin 16 − p for odd p, 18 − p for even p) | [C] HALL-CHK-001, HALL-CHK-003 |
| Clearance to the motherboard RJ45 jack | smallest gap 0.83 mm (jack body at its largest size); rear face 1.29 mm nominal, 1.04 mm at the jack's ±0.25 mm limit | [C] HALL-CHK-004 |
| Placement and rotation of every part in JLCPCB's own preview | 0 turned or shifted; relays and J611 confirmed on the Standard assembly | [C] HALL-CHK-006, HALL-CHK-007 |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project “EcoFrames Inclusia Hub — One Screening for Everyone”, HALL Board schematic (netlist export of 10 Dec 2026, 03:42) and HALL Board PCB.
- Order package rev2b of 11 Dec 2026 (SHA-256 starts `cadc7d6078cf6f57`): `HALL_gerber.zip`, `HALL_BOM_JLC.csv` (55 lines, 113 parts), `HALL_CPL_JLC.csv` (113 rows: 112 top, 1 bottom).
- rev2b differs from the first gate-5 set (9 Dec 2026) only by the outline notch at the RJ45 jack, J608 moved by 1 mm, five stitching vias moved and the back-silk “+/−” marks at J606/J608 corrected. 0 net changes, 0 pad changes; BOM unchanged [C, HALL-CHK-004].

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target. A number without a marker is a count or a file fact.

### How the checks were made

- The checks were run by a separate inspector session that only reads the files. Its scripts render the Gerber copper of all four layers at 20–25 µm per pixel, join the layers at the plated holes and compare the result with the board's own net list (`gerber_netcheck.py`); compare part positions and rotations with the footprint pad 1 (`cpl_rot_check.py`); overlay the HALL Board pads on the motherboard pads in the shared coordinate frame (`link_check.py`, `mb_hall_3d.py`).
- The pixel render has a tolerance of about ±0.03–0.04 mm on gaps and edge distances; it confirms the EasyEDA design-rule check (0 clearance errors), it does not replace it [D, HALL-CHK-003].
- Unlike on the Power Board, no deliberate faults were planted in the HALL Board files to check these tools.

## Design-file checks {#sec-filechecks}

Table: Checks of the schematic, BOM, CPL, Gerber and drill files {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| HALL-CHK-001 | Schematic review: datasheet pin maps of U605 (38 pins + 2 pads), U606, U602, K670/K680, configuration straps, I²C addresses, power-up defaults | PASS, no severity-1; 2 severity-2 items (H-01 USB-C-only start, H-02 reflow ratings), 7 severity-3 (@tab-decisions) |
| HALL-CHK-002 | Part values against the calculations, and every pin of every IC, relay, diode, transistor and connector | PASS, no severity-1 or 2; 3 notes (HP-1 … HP-3). 136 references = 113 BOM parts + 8 not fitted + 15 test pads; no BOM reference missing on the board |
| HALL-CHK-003 | Gerber set complete; Gerber equal to the last export; opens/shorts; net-to-net gaps; copper to edge; drills; BOM against CPL against board; rotations; polarity; J611 against J610; standoff asymmetry | All PASS |
| HALL-CHK-004 | rev2 and rev2b re-check: only the intended changes; opens/shorts again; notch geometry; 3D fit over the motherboard; J608 after the move; back silk | All PASS |
| HALL-CHK-005 | Package check on 12 Dec 2026: all 14 files against the SHA-256 list, Gerber set, BOM against CPL, branding | PASS |
| HALL-CHK-006 | JLCPCB placement preview (Economic form), 13 Dec 2026: every placed part, position and rotation | PASS, 0 turned or shifted |
| HALL-CHK-007 | JLCPCB Standard assembly preview, 13 Dec 2026: relay pin 1, J611 on the underside, edge rails, reflow peak | PASS for placement; three order remarks (J1, E1, T1) |
| HALL-LAY-001 | EasyEDA design-rule check after routing; creepage across the DMX barrier; J611 link check; save/reopen persistence | DRC 0 unrouted, 0 clearance (3 by-design items); creepage 9.53 / 12.19 mm; link 16/16 |
| HALL-CALC-001 | Capacitor voltage, worst case per net | PASS for all fitted capacitors (Annex B) |
| HALL-CALC-003 | Reflow ratings of every reflowed part against the assembly profile | 2 part types below 260 °C were resolved (diodes replaced, relays at ≤ 245 °C); 7 types without a published rating stay on the order-day question list |

## Analysis by topic {#sec-analysis}

### USB-C power input {#sec-usbc}

**Contract.** U605 (TPS25730D) is set from its 3.3 V regulator by three resistor dividers and one direct tie: ADCIN1 = 0.3125 (index 4, 20 V minimum), ADCIN2 tied to the regulator (index 7, 20 V maximum), ADCIN3 = 0.175 (index 3) and ADCIN4 = 0.045 (index 1), which give 3 A operating and 3 A maximum current. Each ratio sits well inside its window of the datasheet tables 8-1 and 8-4 to 8-6 [D/C, HALL-CHK-001 B1]. The board asks only for 20 V at 3 A, that is a 60 W charger.

**Start from USB-C alone (H-01, severity 2).** U605's VIN_3V3 pin is tied to its own ground (decision S-69j), so the part always starts in “dead-battery” mode from VBUS. The datasheet says that in this mode “USB PD is disabled until configuration is loaded” and does not say plainly that the resistor straps are that configuration [D, SLVSGP9 table 8-3]. The TI application section on stand-alone operation from USB-C was read as supporting it [D, HALL-DEC-001 S-69d..g]. It stays a bench question: test T-PD-DB is the first power test of the HALL Board, and the board stays at prototype quantity until it passes. Fallback: a rework that feeds VIN_3V3.

**eFuse.** U606 (TPS259470A) after the sink switch: EN/UVLO divider 680 kΩ / 48.7 kΩ = 18.0 V, OVLO divider 680 kΩ / 39.2 kΩ = 22.0 V, current limit 825 Ω = 4.04 A [C, HALL-CALC-002]. A 5 V or 9 V USB-C source therefore never reaches the Power Board. The dV/dt capacitor was changed from 2.2 nF to 10 nF (decision S-69j, review point F-04): 0 to 20 V in about 100 ms [C]. ITIMER open gives the fastest over-current response and AUXOFF is left open; both are allowed [D, HALL-CHK-001 B1]. U605 has an internal over-voltage protection that opens its sink switch within 2–4 µs [D]. TI gives that time for a test step from 20 V to 23 V, but no trip threshold for this resistor-configured mode, so the level at which PPHV is cut is OPEN. The firm bounds are U605's 28 V absolute maximum on VBUS, the TVS2200 on VBUS, and U606, which opens above 22.0 V (OVLO) so that VIN2 and the Power Board do not see more [D; C, HALL-CALC-002]. Whether PPHV can exceed U606's 23 V operating limit in a fault is a bench question (T-PD-START).

**USB-C as a live backup (review point F-04).** The Power Board takes the higher of its two inputs [D, HALL-DEC-001, Power Board input facts of 8 Dec 2026]. With a barrel below 20 V and USB-C live, the 20 V USB-C input, not the barrel, carries the box. The decision log's check of a live USB-C backup with a barrel below 20 V found the eFuse at its current limit in the 50 W case at 12 V, with thermal shut-down in under 1 ms [C, HALL-DEC-001 S-69k/l]; the bench gates T-PD-HOT24 and T-PD-HANDOVER confirm the behaviour. The owner wanted a live backup where possible, so a TPS3700 comparator (U690) was added on the barrel: it flags VIN1_HI when the barrel is at or above 21.26–22.31 V and clears at 19.54 V or above [C, S-69n]. With such a barrel the barrel is the higher input and carries the box, and USB-C stands by. Firmware rule 47: barrel usable and VIN1_HI = 1: USB-C stays live; barrel usable without VIN1_HI: firmware switches the USB-C eFuse off (PD_EF_OFF, through Q605 on the eFuse enable, so the dV/dt ramp still applies on re-enable) [D, S-69c]. The change-over from USB-C to the barrel leans on the Power Board's bank for about 3.6 ms at 50 W [C, S-69c].

**Low-power chargers.** A charger that offers 20 V below 3 A still gets the sink path closed; U605 then toggles CAP_MIS (about 0.5 Hz). Firmware watches CAP_MIS for 3 s, keeps the cards off and reports “charger under 60 W” (owner decision, firmware 3 A gate) [D, HALL-DEC-001 S-69].

**Layout of the VBUS input.** U605 pins 32/33 tie through a neck of at most 1 mm and 2 vias into a solid VBUS pour on layer 4 with at least 9 vias; C621 stays 4.8 mm from those pins (owner decision S-69v), with a scope check in bench test T-PD-START. U605's exposed pad carries 5 vias to ground and 3 to a floating drain island, with windowed paste of 77 % and 79 % [D, HALL-DEC-001 gate 4; ORDER_NOTES].

### Barrel input and ground paths {#sec-grounds}

The barrel (J605, rated 5 A at 24 V) passes straight to J606 and the Power Board's J1. In an earlier schematic both input returns joined the motherboard ground, so up to 2 A could have returned through the J611 ground pins. Since decision S-69b each input returns only through its own lead: GND_IN1 has no link to GND on the HALL Board, and GND_IN2 is held to GND only through 10 kΩ, 100 nF + 1 nF and two anti-parallel MBRA340 Schottky diodes (about ±0.55 V) [D/C, HALL-DEC-001 S-69b, S-69o]. The five USB-C status and control lines cross from GND_IN2 to GND through 1 kΩ resistors [C, HALL-CALC-002]. The barrel flag VIN1_HI is referred to GND, not to GND_IN1: its 1 MΩ / 19.6 kΩ divider returns to the motherboard ground, so the flag is valid only when the Power Board joins GND_IN1 and GND (box assembled, J606 lead fitted) [D, netlist]. The USB-C status lines are referred to GND_IN2 on U605's side; Q605, which switches the eFuse enable, takes its gate from U601 (GND side) through R669 with its source on GND_IN2, so the ground offset of up to about ±0.55 V reduces its gate drive; bench gate T-PD-EFOFF covers it [D, netlist; E]. The optional SMAJ36CA on the barrel (D605) is not fitted (review point F-03): the Power Board has its own input TVS and fuse.

### Component stress {#sec-stress}

Table: Selected stress checks (all capacitors: Annex B) {#tab-stress}

| Part | Condition | Stress | Source |
|---|---|---|---|
| C627 47 µF 35 V aluminium (PPHV) | normal 21 V; worst case bounded by U605's 28 V absolute maximum (U605 over-voltage threshold not stated; margin accepted in review B4, bench check: measure the highest VBUS of the PD sources used) | 1.67× at 21 V; 1.52× if U605 cuts at about 23 V [E]; 1.25× at 28 V | [C, HALL-CALC-001] |
| C621 4.7 µF 50 V (VBUS) | 28 V absolute maximum of U605 | 1.8× | [C, HALL-CALC-001] |
| C625/C626 330 pF 50 V (CC lines) | cable short of CC to VBUS, 26 V | 1.9× | [C, HALL-CALC-001] |
| 16 V 100 nF capacitors (the part that failed on the Power Board) | only on nets of 6.6 V or less | ≥ 2.4× | [C, HALL-CALC-001] |
| Opto series resistors R630/R631, R640/R641 (1 kΩ 1206) | 24 V external | 0.13 W each, 52 % of 0.25 W | [C, HALL-CALC-002] |
| Same resistors, misuse: INT mode with −24 V applied | 36 V across the pair | about 0.32 W each (over rating); hence a rule in the user documents | [C, HALL-CHK-001 H-07] |
| Relay coil resistor R671/R681 (43 Ω 1206) | 46.6 mA | 0.09 W | [C, HALL-CALC-002] |
| Relay coil, hot | 3.11 V against 2.80 V hot pick-up | +11 % | [C, HALL-DEC-001 S-68] |
| D691/D692 MBRA340 | ground offset between GND_IN2 and GND | 3 A, 40 V Schottky | [D] part |

### Isolation and creepage {#sec-isolation}

The DMX line side (VISO, GNDISO, J601, D601) is separated from the rest of the board by the CA-IS3092VW (5 kVrms for 1 min to UL 1577, 8 mm package creepage and clearance [D]). The board rule is 8 mm between the isolated and non-isolated copper, with nothing crossing under the isolator. After routing, the two creepage paths measure 9.53 mm and 12.19 mm [C, HALL-LAY-001]; a creepage check ran after every router pass, and two router intrusions into the barrier (VISO 6.9 mm, V3V3 6.6 mm) were found and fixed this way [D, HALL-DEC-001 gate 4]. A milled cut-out of 1.0 × 13.0 mm lies under U602, and two 7.5 × 1.0 mm cut-outs near the DMX zone [C, outline Gerber]. The optional 2 kV stitch capacitors C618/C619 across the barrier are not fitted. The 5 kVrms rating belongs to the isolator chip, not to the board, and no hi-pot test is planned.

### Copper, drills and Gerber geometry {#sec-copper}

- Opens and shorts from the Gerber copper itself: 131 nets, 562 pads, 0 opens, 0 shorts, after both the rev2 and the rev2b outline changes [C, HALL-CHK-003, HALL-CHK-004].
- Smallest gaps: top 0.169 mm, inner 0.200 mm, bottom 0.175 mm against the 0.152 mm rule; JLCPCB's minimum is 0.09 mm [C].
- Copper to the edge: 0.25 mm ± 0.04 on all 4 layers, smallest at the notch corners on GND_IN2 [C].
- Drills: vias 0.30 mm; component holes 0.6–1.4 mm; 7 plated slots (J607 shell 4, J605 barrel 3, the barrel slots as the jack datasheet asks: 1.0 mm wide, 3.3–3.5 mm long); non-plated: 2 × 0.60 mm (J607 pegs), 4 × 1.27 mm (Micro-Fit pegs), 4 × 2.70 mm (mounting) [C, HALL-CHK-003; D, HALL-CHK-002].
- No copper on any layer within 3.0 mm of a mounting-hole centre [C].
- Four vias sit 0.044–0.063 mm from their own pads; they are tented and the mask opening does not reach the via ring (accepted at gate 5) [D, ORDER_NOTES].
- The input traces are sized for 3.47 A continuous and 7 A fault current (2.5 mm on layers 1 and 4, 6 vias), with 2 mm between IN1 and IN2 nets [D, HALL-DEC-001 S-68, gates 1–2]. 3.47 A is the Power Board's design maximum input current at 12 V, about 42 W [D, HALL-DEC-001 Power Board input facts; C]; 7 A is the rating of the Power Board's input fuses. The 5 A in INC-HALL-DS is the rating of the barrel jack and the limit of the adapter, not the box's draw. The eFuse limit (up to about 4.4 A) is a fault condition within the 7 A sizing. The 50 W cases of the decision log lie above the 42 W design maximum and are conservative. Copper temperature is checked in bench gate G-THERM.

### Fit with the motherboard {#sec-fit}

- J611 lies exactly over the motherboard's J610 (centre (112, 74), pin 1 at (103.11, 72.73)); 16/16 pins meet the same net. The pin numbering is reversed across the pair (J611 pin p meets J610 pin 16 − p for odd p, 18 − p for even p) [C, HALL-CHK-001, HALL-CHK-003]. An early pin map that would have put the 12 V line on ground when mated (review point A-1) was remapped before layout and is checked by an automatic rule since [D, HALL-DEC-001 S-69d..g].
- The four standoff holes are not symmetric: turned 180°, two holes miss their standoffs by 2.2 mm and the other two standoffs are 26 mm and 39 mm from any hole [C, HALL-CHK-003].
- Over the motherboard (3D check of 308 parts under the HALL Board): smallest free height 4.84 mm (C422; C422 is not fitted on the first motherboard, so the new smallest free height is OPEN until this check is re-run), pin tails at least 2.84 mm from any part, RJ45 jack body 0.83 mm from the HALL Board edge [C, HALL-CHK-004].
- The motherboard keeps J610, the four holes, the RJ45 jack, the fan header and the height under the HALL Board frozen for this order (decision of 12 Dec 2026, when the owner chose to order the HALL Board before the motherboard) [D, HALL-DEC-001].

### Assembly and reflow {#sec-assembly}

The board was first planned for JLCPCB's Economic assembly (top side only, fixed reflow peak 255 ± 5 °C), with J611 and the relays fitted by hand. On 13 Dec 2026 the owner chose Standard assembly on both sides instead, so that JLCPCB fits all 113 parts [D, HALL-DEC-001].

- **Relays K670/K680.** Hongfa gives a reflow peak of at most 245 °C on the board [D]. No SMD signal relay with a published rating of 260 °C or more was found (decision S-69z13). The Standard order asks for a peak of 245 °C or less, with normal time above liquidus (60–90 s) for the exposed pads of U605 and U606, and hand-soldering of the relays if that is not possible [D, HALL-CHK-007 T1]. Every other reflowed part with a published rating is rated for 260 °C or more, so a 245 °C peak is within all published ratings; seven part types have no published rating (next bullets).
- **D691/D692** were changed from SS34 (250 °C) to onsemi MBRA340T3G (260 °C) [D, S-69z13].
- **No published rating** (ORDER_NOTES group b): 1N4148W ×5, 2N7002, three 0402 capacitors, five resistor arrays and R662. The passives pass a 260–265 °C solder-heat dip test for 10 s [D]; the two discretes have no data. Inspected after assembly (INC-HALL-TP stage 0).
- **C627** allows one reflow pass. J611 is a through-hole part on the underside, soldered by hand or selectively after the top reflow, so no board sees a second reflow [D, HALL-CHK-007].
- **Placement.** Relay pin 1 (coil +) is bottom-left at rotation 0, confirmed against the datasheet and JLCPCB's pin-1 mark; J611 sits on its 16 holes [C, HALL-CHK-007]. The 19-row polarity table of ORDER_NOTES agrees with the real pad-1 positions [C, HALL-CHK-003].
- **Edge rails.** Standard assembly needs a panel of at least 70 mm, so JLCPCB adds rails (panel 104.6 × 70.3 mm). The order asks for a rail on the bottom long edge (y 69) or the short sides, none along the rear edge with the USB-C tab and the connector faces, and no V-cut; the rail positions are checked in JLCPCB's production file before production [D, HALL-CHK-007 E1].
- **Surface finish.** ENIG, for flat pads under the 0.4 mm-pitch QFN U605 and the VQFN U606; lead-free HASL was rejected as a yield risk on those two parts (owner, with the inspector's agreement) [D].

### Thermal {#sec-thermal}

The HALL Board is part of the whole-box thermal model v5 (enclosure Rev N, 9 Dec 2026) [E, HALL-SIM-001]: HALL Board load about 1.2 W with both relays on, eFuse 0.18–0.25 W. Results: eFuse 65.7 °C in the design case (35 °C room, fan on); 77.6–78.7 °C with the fan off in a 40 °C room, hottest HALL Board part 79.5 °C. No HALL Board part comes near its limit; no separate board-level thermal model was made.

### Interfaces {#sec-interfaces}

- **I²C.** 0x76 (TCA9539, A1 high, A0 low) and 0x4D (SC16IS752, I²C mode) are free on the motherboard's main bus; U605's own address is not on any bus [D, HALL-CHK-001 B5]. The UART bridge was changed from SC16IS740 to SC16IS752 because of stock (decision S-69h); channel B is spare, on test pads [D].
- **DMX.** CA-IS3092VW pin map checked for the VW variant: VCC 5 V, VCCL 3.3 V (so 3.3 V logic levels are valid), receiver off (RE high), SEL to VISO (5 V line side) [D, HALL-CHK-001 B1].
- **Relays.** Pin 1 = coil + (from 5 V through 43 Ω), pin 8 = coil − (to the transistor). The relay is polarised, so this matters. Both poles are in parallel [D, HALL-CHK-001 B1].
- **Defaults.** Relays off, DMX driver off and USB-C eFuse on at power-up, without any reset line from the motherboard [D, HALL-CHK-001 A4].

## Review findings and owner decisions {#sec-decisions}

Table: Findings and decisions (owner decisions by decision card; technical decisions by the motherboard design session as the owner's delegate) {#tab-decisions}

| # | Finding | Decision | Re-check |
|---|---|---|---|
| A-1 | Mirrored J610/J611 map would put the 12 V line on ground | J611 remapped; automatic link check | 16/16 [C] |
| S-69b | Input returns through the J611 ground pins (about 2 A) | Separate GND_IN1 / GND_IN2, returns only on their own leads | netlist |
| F-04 | USB-C live backup fails with a barrel below 20 V | Barrel flag VIN1_HI (TPS3700); firmware rule 47 | bench T-PD-HOT24 |
| S-69h | SC16IS740: only 18 in stock | SC16IS752 at the same address 0x4D | pin check [D/E] |
| S-69z13 | D691/D692 SS34 rated 250 °C | MBRA340T3G (260 °C) | reflow list |
| MBP-01 (severity 1 for the pair) | HALL Board edge 0.7 mm into the motherboard RJ45 jack | Notch to y 102.6 with R 0.5 mm corners; J608 moved 1 mm (rev2, rev2b) | 0.83 mm gap; 0 opens/shorts [C] |
| H-01 (sev 2) | USB-C-only start not proven on paper | No board change; T-PD-DB first; prototype quantity only | bench |
| H-02 (sev 2) | 7 part types without a published reflow rating | Asked of JLCPCB on order day; Standard order with ≤ 245 °C peak | after assembly |
| H-03, H-04, H-07 | Jumper text and defaults, DMX lead pin map, INT-mode misuse | Written into ORDER_NOTES and these documents | not needed |
| H-06 | Paste on the relay lands for hand-fitting | No longer applies: JLCPCB fits the relays | not needed |
| HP-1 (part check, HALL-CHK-002) | Micro-Fit holes 1.20 mm (Power Board 1.02 mm) | Accepted for this order | bench fit |
| HP-02 (pre-order inspection, HALL-CHK-003) | J611 alone could be plugged turned by 180° | Rule: all four screws in before power; continuity check through the mated pair before power (INC-HALL-TP stage 3) | bench, stage 3 |
| J1 | JLCPCB solders J611 without the motherboard | JLCPCB fits it; order remark “seat flat and perpendicular” | arrival check |
| V1 | Vias in U605's pad cannot be ink-plugged | Left open as in the Gerber (windowed paste) | after assembly (stage 0) |
| Finish | Surface finish | ENIG (not lead-free HASL) | not needed |

The four remaining severity-3 notes (H-05 datasheet stubs, H-08 and HP-3 crystal load, H-09 a chip name in another board's file, HP-2 drawn holes in pads) needed no change to the HALL Board files. The HP-n notes are from the part check (HALL-CHK-002); the HP-0n notes from the pre-order inspection (HALL-CHK-003).

## Open items and bench gates {#sec-open}

Table: What only hardware can settle (set-ups and pass limits in INC-HALL-TP) {#tab-open}

| Gate | Question | Why the files cannot settle it |
|---|---|---|
| T-PD-DB | Does a 60 W USB-C charger alone give 20 V on J608? | Datasheet wording (H-01) |
| T-PD-START | VBUS and PPHV at the start; ringing at U605's VBUS pins | C621 sits 4.8 mm from pins 32/33 (S-69v) |
| T-PD-EFOFF | Does PD_EF_OFF switch VIN2 off and back on with the ramp? | Needs firmware and the motherboard |
| T-PD-HANDOVER | Change-over between USB-C and barrel at 50 W without a reset | Power Board bank, adapter and cable behaviour |
| T-PD-HOT24 | 24 V barrel and USB-C both live: VIN1_HI high, no eFuse trip | Comparator and divider tolerances combined |
| G-CAPMIS | A charger below 60 W: CAP_MIS toggles, firmware keeps the cards off | Charger behaviour varies |
| G-J611 | HALL Board seats flat on its standoffs; J611 square to J610 | Assembly without the motherboard (J1) |
| G-THERM | Closed box, 1 h, both relays on, USB-C at full load | Whole-box model only; no board-level model |
| Stages 4–7 | Relays, contact inputs in INT and EXT modes, RS-232 loop-back, DMX frames (test plan stages 4–7) | Need the motherboard firmware |

## Limits of this evidence {#sec-limits}

- No measurement exists. The USB-C start, the PD contract, the change-over behaviour and the isolation are design assumptions until the bench gates pass.
- The SC16IS752 and 1N4148W pin maps were checked from the standard pinout, not re-read against the manufacturer datasheets [E, HALL-CHK-002]. The LTV-357T, SM712 and AO3400A pin maps were re-read against their downloaded datasheets on 11 Dec 2026 [D, HALL-CHK-002 update].
- U605's over-voltage threshold in this resistor-configured mode and the TVS2200 clamp voltage are not in the evidence set (OPEN); the C627 margin rests on them.
- Gaps and edge distances come from a pixel render with about ±0.03–0.04 mm tolerance; they confirm the EasyEDA design-rule check.
- Thermal results come from the whole-box model, not from a board-level model.
- No EMC, ESD or hi-pot test exists; they are done on the complete box.
- With no USB-C source, U605 and U606 are unpowered, but the 47 kΩ pull-ups (RN601) to 3.3 V still feed up to about 70 µA each through the 1 kΩ crossing resistors into their status pins [C, HALL-NET-001]. Whether those pins allow this current while unpowered is not checked (OPEN).
- The opto margin at the 5 V minimum of EXT mode is not checked (OPEN, INC-HALL-DS limitation 13).
- These documents had an independent review by a separate Claude session (13 Dec 2026, 49 findings; `REVIEW_r1.1.md`) and reviews of revision 1.1 by Google Gemini 4 Neon and Gemini 4 Carbon (13 Dec 2026; `REVIEW_r1.2.md`). Each point was checked against the design files; no number was taken from a reviewer. Google Gemini 4 Argon reviewed the schematic twice before layout (no severity-1; its points were verified against the datasheets before any change) [D, HALL-REV-001].

## Annex A: Evidence register {-}

These evidence files are the design repository's internal records and are not part of the public release; the public release carries these documents, the schematic PDF, the order files (Gerber, BOM, CPL), the STEP model and `data/INC-HALL-AR_annexB_capacitor_voltage.csv`.

Table: Evidence IDs and files (paths relative to `box/` in the design repository) {#tab-register}

| ID | Content | File |
|---|---|---|
| HALL-NET-001 | Schematic netlist export, 10 Dec 2026 | `motherboard/schematic/gen/inbox/netlist_pads_hall.txt` (copy `inspector/evidence/HALL_netlist_2026-12-10.txt`) |
| HALL-CHK-001 | Inspection report, 10 Dec 2026 | `inspector/HALL_INSPECTION_2026-12-10.md` |
| HALL-CHK-002 | Part values and pin-by-pin check, 11 Dec 2026 | `inspector/HALL_PARTS_PINS_CHECK_2026-12-11.md`; pad tables `inspector/evidence/HALL_pin_tables.txt` |
| HALL-CHK-003 | Pre-order inspection of the order zip, 11 Dec 2026 | `inspector/HALL_PREORDER_INSPECTION_2026-12-11.md` |
| HALL-CHK-004 | rev2 / rev2b re-check, 11 Dec 2026 | `inspector/HALL_REV2_RECHECK_2026-12-11.md`; `inspector/evidence/HALL_rev2b_netcheck_gaps_2026-12-11.txt`, `HALL_rev2b_mb_hall_3d_2026-12-11.txt` |
| HALL-CHK-005 | Package check, 12 Dec 2026 | `motherboard/layout/pcb/hall_live/order/JLC_ORDER_SHEET_HALL.md`, section 7; `inspector/hall_rev2b_set.sha256` |
| HALL-CHK-006 | JLCPCB placement preview, 13 Dec 2026 | `inspector/evidence/HALL_jlc_preview_2026-12-13/` (screenshots); summary in the order sheet, section 8 |
| HALL-CHK-007 | JLCPCB Standard assembly check (check 4), 13 Dec 2026 | `inspector/evidence/HALL_jlc_standard_2026-12-13/REPORT_0152.md` and captures |
| HALL-CALC-001 | Capacitor voltage check, 13 Dec 2026 | `inspector/evidence/HALL_jlc_standard_2026-12-13/CAP_VOLTAGE_CHECK_2026-12-13.md`; Annex B |
| HALL-CALC-002 | Resistor calculations | `inspector/HALL_PARTS_PINS_CHECK_2026-12-11.md`, section A; decision log S-68, S-69b, S-69n |
| HALL-CALC-003 | Reflow check | `motherboard/layout/pcb/hall_live/order/ORDER_NOTES.md`, “Reflow check” |
| HALL-DEC-001 | Design decision log | `motherboard/firmware_answers_2026-12-08_pi_slots.md` (S-58 … S-69z13 and later entries) |
| HALL-LAY-001 | Layout gates 1–5 | decision log, entries “HALL PCB gates 1+2”, “HALL gate 3/4/5”, 9 Dec 2026 |
| HALL-SIM-001 | Box thermal model v5 | decision log, entries “Thermal v5”, 9 Dec 2026 |
| HALL-REQ-001 | Hall-control requirements and owner decisions | `motherboard/slot-standard/hall_control_io_v0.1.md` |
| HALL-REV-001 | Gemini 4 Argon schematic reviews, 8 Dec 2026 | schematic review folder: `GEMINI_ARGON_VERDICTS_2026-12-08.md`, `gemini_gemini-4-argon_full3_final_review_2026-12-08.md` (named in the decision log) |
| Datasheets | TPS25730, TPS25947 family, CA-IS309x, TPS3700, Hongfa HFD4 | text copies in `inspector/evidence/txt/`; relay drawing `inspector/evidence/hfd4_wiring_p5.png` |

## Annex B: Capacitor voltage check {-}

The full table (references, part, rating, net, normal and worst-case voltage, basis, ratio, result) is in `data/INC-HALL-AR_annexB_capacitor_voltage.csv`, made from HALL-CALC-001. Rule: rated voltage at least about 1.5× the worst voltage the net can see (normal, cut-off, surge, one part failing). All fitted capacitors pass except one open case: C627 (35 V, PPHV) has 1.67× at 21 V, 1.52× if U605 cuts at about 23 V [E], and 1.25× against U605's 28 V absolute maximum; U605's over-voltage threshold in this mode is not stated (OPEN, bench gate T-PD-START). TI asks for 25 V-rated capacitors on VBUS/PPHV and 6.3 V on CC [D]; all exceed it. No HALL Board capacitor sits on the 24 V barrel line itself.

## Colophon {-}

- **Document**: INC-HALL-AR revision 1.7, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-HALL-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-HALL-AR, revision 1.7). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Argon reviewed the schematic before layout; its points were checked against the datasheets before any change, and no number was taken from it. Google Gemini 4 Neon and Gemini 4 Carbon reviewed these documents on 13 Dec 2026; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
