---
doc_id: INC-MB-AR
title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked before the first order of v1.0.0-rc.1, with every result traced to its source file"
doc_type: Design analysis report
board: "Motherboard"
board_version: "v1.0.0-rc.1"
applies_to: "Motherboard v1.0.0-rc.1 (design state SL8D, import package SL8D_R6, imported into the original project 19 Dec 2026)"
revision: "1.4"
status: Preliminary
date: 2026-12-19
lang: en-GB
language_name: English
authors: ["Motherboard documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (AI-assisted design-file checks of 17–18 Dec 2026, quoted here)"]
approver: "Kyriakos Liarakos (approved 2026-12-19)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Motherboard v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  What was checked on the Motherboard design before its first order: the design files against each other, the
  copper of the test-import export against the import package, the circuits against the part datasheets, and the
  timing, power, spacing, grounding and capacitor-voltage analyses. Every result names its source file and the design
  state it was made on. Nothing is measured yet; the questions only hardware can answer are listed as bench gates.
keywords: [design analysis, verification, evidence register, Motherboard, ESP32-P4, TDM timing, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-19, status: Preliminary, change: "First issue", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-19, status: Preliminary, change: "OPEN-07 closed (slot lines low while a slot is off); no live card insertion in v1.0; related documents updated", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-19, status: Preliminary, change: "Design state SL8D (package SL8D_R6): states, design state, protection, vias in pads and Annex B updated; evidence EV-41 to EV-49 for the SL8D checks and the export after the import into the original project; open item A-23", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-19, status: Preliminary, change: "Release set of 19 Dec 2026: the inspector's compare of the order files exported after the real import added (EV-50, PASS, no must); open item A-23 closed; related revisions updated", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-19, status: Preliminary, change: "Release revision: public source location set (OSHWLab project of the Inclusia Hub, board Motherboard v1.0.0-rc.1); approved for publication by the project lead on 2026-12-19; impedance control shown as not ordered for this build (decision of 19 Dec 2026; inspector quick view added as EV-51)", by: Motherboard documentation session, ecn: "–"}
related:
  - {id: INC-MB-DS, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Datasheet (document-level evidence IDs in its Annex A)", rev: "1.4"}
  - {id: INC-MB-TP, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.4"}
  - {id: INC-MB-BG, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
  - {id: INC-MB-PB, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Product Brief", rev: "1.4"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

**Result.** The design state of this release is SL8D (import package SL8D_R6, 19 Dec 2026): SL8B r4 with new slot switches (TPS22953 in the DQC package), six 74LVC1G125 open-drain buffers in place of 74LVC1G07, C901 back to a 2 kV part, F802 0.35 A and a new part number for J801. Its test-import export carries the package exactly: 652 parts, 647 nets, 3,106 vias; the netlist differs from SL8B r4 only by the 12 planned pin changes, the copper only inside the areas of the changed parts, and the Inspector passed the export and the names-only re-export [C, EV-41 to EV-48]. The package was imported into the original project on 19 Dec 2026; the order files exported after that import match the test export [C, EV-49]. The SL8B r4 results below hold for SL8D outside those areas. For SL8B r4, the export of its test import (19 Dec 2026) carried the package exactly: 652 parts, 647 nets and 3,106 vias, with 0 netlist differences, 0 missing copper on all 8 layers and 0 part-position errors. The only open nets are the two left open on purpose in slot S2 and the chassis net, which is split into two islands by design. The inspector's checks of the same copper found no must-fix item after the fixes of 18 Dec 2026. Every fitted capacitor has at least 1.8× margin to the worst voltage of its net (Annex B).

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. There are no measured values yet. The evidence has three kinds:

1. **Checks of the design files**: netlist, BOM, CPL, Gerber and drill files of the test-import export, compared with the import package, with each other and with the part datasheets. These are exact.
2. **Calculations and models** with part tolerances: rail set points, timing budgets, plane drops, current-sense errors, clock waveforms. Each names its inputs; the clock and ringing models are linear estimates [E].
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and in the test plan INC-MB-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Test-import board against the import package | 652 parts + 3 fiducials + 13 probe pads; 647 nets; 0 netlist differences; 0 positions wrong; vias 3,106 = 3,106; tracks: 187 tiny pieces (under 0.0025 mm) dropped by EasyEDA, none really missing | [C] EV-29, EV-30 |
| Export files against the package | SL8D export after the import: netlist 652 parts / 2,606 pins, 0 differences; CPL 652 rows, 0 differences; BOM 104 lines, 629 parts; the 23 board parts not in the BOM are the 22 not-fitted parts and U201 (SL8B r4: 2,600 pins, 108 lines) | [C] EV-31, EV-49 |
| Gerber copper against the package | Missing copper 0 on all 8 layers; ground layers L2, L4, L7 each one piece with all 1,004 ground vias; V3V3 plane L5 one piece; 3,106 via holes matched | [C] EV-28 |
| Opens and floating copper | Open nets only CB_WS_S2 and SYNC_S2 (on purpose) and CHASSIS (two islands on purpose); floating copper 0 | [C] EV-22, EV-34 |
| Schematic against board | 652 = 652 parts, 0 designator differences; 44 parts placed by script, 180 pins compared, 0 wrong | [C] EV-35 |
| Inspector check of the test-import export | PASS; no net pair closer than 0.0995 mm on any layer | [C] EV-20, EV-27 (same copper as r4) |
| Inspector check of the SL8D test export | PASS: netlist (12 planned changes), BOM, CPL pin-1 corners, Gerber differences only in the changed areas, slot-switch pads, mask and paste; the SL8D_R6 re-export differs from it only in the top-silkscreen text of 13 moved names, all clear of openings and other print | [C] EV-44, EV-48 |
| Spacing near 5 V and 12 V | 0.10–0.16 mm at a few hundred places; accepted with the factory electrical test on the order | [C] EV-10, EV-16 |
| Capacitor voltage | 217 capacitors, 202 fitted; smallest margin 1.82× (C119, 47 µF 10 V on the 5 V rail) | [C] Annex B |
| Rail set points | VMOD 3.39 V, V3V3 3.33 V (TPS62825 feedback 0.600 V) | [C/D] MB-DS-001; INC-MB-DS |
| TDM timing at 12.288 MHz | Motherboard round trip about 47 ns of an 81.4 ns bit; how the card limit fits is OPEN-08 | [C/E] EV-05 |
| TDM A bit clock with real tracks | PASS with 10 Ω for up to 0.5 ns between the three driver outputs | [E] EV-03 |
| Outside review (Google Gemini 4 Argon and Gemini 4 Carbon) | No must-fix item; KSZ8863 termination PASS against the maker's checklist | [D/C] EV-19 |

## Scope and method {#sec-scope}

### Design state

- Design state **SL8D, import package SL8D_R6**, 19 Dec 2026. Copper file SHA-256 starts `0e169b596c451091`; netlist SHA-256 starts `637fb89cad1a1d82` [D, EV-41, MB-PKG-001]. Changes from SL8B r4 in @tab-states.
- The test import of SL8D (package SL8D_R4) was exported on 19 Dec 2026 (BOM SHA-256 starts `a1319df2`, CPL `a2cc51cb`, netlist `5b4c95ea`). SL8D_R5 and R6 changed only the print list, the vias-in-pads list and the counts; the names-only re-export of R6 (Gerber `ae70396c`) has the same BOM and CPL and differs only in the top silkscreen at 13 names [C, EV-43, EV-45].
- SL8D_R6 was imported into the original design project on 19 Dec 2026. The export after the import (Gerber SHA-256 starts `ac730d2d`, netlist `cb45a93c`) has byte-identical BOM and CPL files, the same parts, pins and nets, and the same Gerber objects on every layer as the R6 test export, apart from one plane fill stroke on four inner layers that the R6 re-pour had lost; the drill files differ only in their date lines. The board in the design project again passed the copper, netlist, open-net, floating-copper and print checks [C, EV-49]. The inspector compared this export object by object with the files checked before and found no must [EV-50].
- Earlier state: **SL8B, import package r4**, frozen on 18 Dec 2026. Copper file SHA-256 starts `0f2ee5f43d761dac`; netlist SHA-256 starts `069c4af4f15f1baa` [D, EV-26].
- r4 differs from r3 only in the print list (`PRINT.csv`). Copper, parts, nets, values and footprints are byte-identical [D, MB-PKG-001; confirmed by EV-21].
- The test import of r4 into an EasyEDA Pro copy was exported on 19 Dec 2026 (Gerber SHA-256 starts `72402b42`, BOM `032eb5fd`, CPL `ef977669`, netlist `dcfc064c`). This export is identical to the r3 export except the top silkscreen [C, EV-27, EV-37]. The order files will be exported again after the import into the design project (INC-MB-BG).
- Board: 8 layers (stack-up JLC08161H-3313: L1 signal, L2 ground, L3 signal, L4 ground, L5 V3V3, L6 signal, L7 ground, L8 signal); 185.2 × 125.3 mm; all parts on the top side [D, MB-PKG-001].

Table: How earlier design states relate to SL8D_R6 (so older checks can be judged) {#tab-states}

| Step | Copper that changed | Source |
|---|---|---|
| SL7 → SL7a | none (lists only) | [D] EV-05 |
| SL7a → SL8 | 25 nets: slot 1/2 reset, boot and AUX1 lines, the sensor-plug group, branches on the second I²C bus. USB, Ethernet, microSD, ports P1–P9, P1_MB, clocks, TDM and SPI copper identical to SL7 | [D] EV-09 |
| SL8 → SL8A | 26 nets: sensor-plug group, 12 V spacing moves, SD_D3 stub removed, J405 lines, small moves | [D] EV-13 |
| SL8A → SL8B | 22 nets: CHASSIS, Ethernet port 1 (J501 moved +3.09 mm), FAN12V, LED lines, sensor-plug lines, the new USB-C J403 and its lines, SYNC_400K, V3V3. No TDM, SPI, microSD, RMII or USB high-speed net | [D] MB-PKG-001 |
| SL8B candidate → SL8B r4 | Chassis link restored; mask row; “K” mark; LED lines at least 0.3 mm from the J501 shield; J403 pad order fixed and its USB escapes re-laid | [D] MB-PKG-001 (fixes for EV-16, EV-17) |
| SL8B r4 → SL8C | The seven slot switches on TI’s DQC land (the DSQ part was out of stock): 108 track ends moved by at most 0.30 mm, 7 vias moved, 0 objects outside the seven switch areas; only the switches’ own nets and GND | [D] EV-42 |
| SL8C → SL8D_R6 | C901 as a 1206 part (moved 0.2 mm); U104 and U1311–U1711 as 74LVC1G125 turned +90° with pin 1 in place (12 pin changes); F802 and J801 value rows only; 155 objects changed, 0 outside these parts’ areas; nets: their own nets, GND, VMOD, CHASSIS and one microSD line (SD_D2) that passes U104, now 0.109 mm from its pin 4 (0.182 mm before; at least 0.10 mm); print list; 5 partial vias in the switch thermal pads added to the vias-in-pads list | [D] EV-42, EV-46 |

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated or modelled, [D] from a part datasheet or a design document, [T] a target. A number without a marker is a count or a file fact. OPEN marks a point where sources disagree or nothing settles it.

### How the checks were made

- **Inspector session**: a separate AI session that only reads the design files and writes reports. Its scripts compare netlists, measure gaps and pair lengths, and model clock lines with a linear model (no maker IBIS models).
- **Motherboard design session**: its own gate scripts on every design state (opens, design rules, holes, joints, planes, chassis islands, part bodies, floating inputs) and a plane model of the supply and ground layers [D, EV-22, EV-23].
- **Test-import scripts**: scripts that compare the test-import board and its export with the package, layer by layer and part by part [D, EV-27 to EV-37].
- Only the inspector's check of the r3 test-import export (EV-20), the r4 print check (EV-21) and the outside-review rulings (EV-19) ran on the SL8B r4 copper. For SL8D, the inspector checked the SL8D test export (EV-44); and the names-only re-export of SL8D_R6 (EV-48). Earlier findings were fixed afterwards; @sec-limits lists what was not re-checked after those fixes.

## Design-file checks {#sec-filechecks}

Table: Checks of the design state of 19 Dec 2026 and its export (full register: Annex A) {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| EV-20 | Inspector: test-import export of r3, checked as if it were the order (copper, planes, holes, mask, paste, BOM, CPL) | PASS; two notes (stacked names, fixed in r4; 8 coil keep-out items, accepted) |
| EV-21 | Inspector: r4 print list | PASS; three minor notes, two handled as hand edits in the test import |
| EV-22 | Design gate on SL8B: opens, design rules, holes, joints, planes, islands, bodies, floating inputs | Opens only CB_WS_S2 and SYNC_S2; 33 known land items at U201; hole-to-hole 0 of 3,508; weak joints 0; floating inputs 0 of 39 logic parts |
| EV-23 | Plane model | Ground one piece per layer; V3V3 one piece, narrowest neck 0.9 mm, drop at most 7.0 mV |
| EV-26 | Rebuild from the original EasyEDA base | Netlist, parts and copper: 0 differences |
| EV-27 | r4 export against r3 export | Same drawing on every copper, mask, paste, drill and outline layer; only the top silkscreen differs |
| EV-28 | r4 export Gerber against the package, per layer | Missing copper 0 on all 8 layers; planes as in EV-23 |
| EV-29 | Test-import board against the package | 0 netlist differences; 0 positions wrong; 3,106 vias |
| EV-31 | Export files (netlist, CPL, BOM) | 0 differences; supplier part of the 101 changed or new parts: 0 wrong |
| EV-32 | Order-sheet items: paste, mask, holes, print marks | 150 items ok; 3 to look at, explained (J403 leg paste; a check script with an old J501 place, OPEN-12) |
| EV-33 | EasyEDA design-rule check, sorted | No stop item; known classes only (coil keep-outs, part courtyards, same-net via pairs, pair gaps, chassis connection items) |
| EV-34 | Open nets and floating copper | Open exactly CB_WS_S2, CHASSIS, SYNC_S2; floating 0 |
| EV-35 | Schematic against board | 0 designator differences; 44 script-placed devices, 0 wrong pins |
| EV-36 | Footprints, pads, pair rules, coil keep-outs, print | 2,805 pads, 0 off by more than 0.01 mm; all pair classes PASS; “K” marks at pin 9 of all seven sockets |

## Analysis by topic {#sec-analysis}

### TDM timing {#sec-tdm}

- Release 1 runs TDM A and B at 8 × 16 bit and 6.144 MHz; the analysis takes the worst case of 12.288 MHz, one bit = 81.4 ns [D/C, MB-FWN-001, EV-05].
- The card sends its data on the same clock edge on which the processor samples, so the budget is one whole bit [D, MB-FWN-001].
- Motherboard round trip on SL7a copper (unchanged since): about 47 ns worst case (S1 46.0, S6 44.9, S4 about 45.3 ns, plus about 1 ns for R232 = 220 Ω). TDM A data in at most about 47.2 ns, TDM C at most about 41.4 ns [C/E, EV-05].
- The OR gate U322 that joins the TDM A data returns adds 1.4–4.8 ns at 3.3 V [D/C, EV-04].
- Decision: every new card must answer within 33 ns of the clock; the Audio IN card in S1 keeps 39 ns [D, MB-FWN-001].
- **OPEN-08:** the sources do not show how round trip, card limit and the processor's setup time add up within 81.4 ns (46–47 ns + 39 ns is more than 81.4 ns). At 6.144 MHz the bit is twice as long.
- Hold time on the shortest path (slot 6): 7.3 ns [C]; the processor's input delay setting is the cure if it is short; bench gate G-HOLD [C, MB-FWN-001].

### Clocks {#sec-clocks}

Table: Clock paths and results (netlist MB-NET-001) {#tab-clocks}

| Clock | Path | Result |
|---|---|---|
| TDM A bit clock | U201 → U220 (three outputs) → 3 × 10 Ω → one bus to the S1, S4, S5, S7 buffers; end part 100 Ω + 270 pF; slot 6 through U224 and 22 Ω | PASS with up to 0.5 ns between the three outputs; smallest margin 0.06 / 0.14 V at slots 7 / 5 with the weakest chip; peaks 4.33 / −0.95 V, inside the inputs' 50 mA clamp limit [E, EV-02, EV-03]. Bench gate G-TDMA |
| TDM B bit clock | one processor pin through 33 Ω to S4 and to S6 | strongest drive setting [D, EV-01] |
| TDM C bit clock | to S2 direct (33 Ω); to S4 and S6 through U221 | clean at both slots, weak and strong chips [E, EV-04] |
| SPI clock | to S4 through R330; to S6 through U222 and 22 Ω | S4 clean; S6 swing up to 4.84 / −1.44 V inside the clamp rule [E]; R330 analysed at 47 Ω, fitted 49.9 Ω (OPEN-15). Bench gate G-SPI6 |
| SYNC 400 kHz | Power Board → U1119, U1419, U1619; 339.9 mm | slow edge (about 0.5–0.6 µs) [E, EV-01]. Bench gate G-SYNC |
| Hub crystal Y402, 12 MHz | no load capacitors, as the hub maker advises | pull about 85 ppm with 10 pF mismatch, inside USB's ±500 ppm [C, EV-11] |
| Ethernet crystal Y501, 25 MHz; RMII clock 50 MHz | 12 pF load capacitors; RMII clock through 33 Ω | accepted (SL4); bench cold and warm starts [D, EV-12] |

### Impedance and pair lengths {#sec-pairs}

Track widths are the JLCPCB calculator values for the 8-layer stack-up (50 Ω single, 90 Ω USB, 100 Ω Ethernet), ±10 %. Impedance control is not ordered for this build (decision of 19 Dec 2026). The inspector's quick view before that decision found no risk: the USB high-speed path (at most 47.6 + 14.8 mm) stays within the ±15 % USB tolerance, the Ethernet pairs are short against the 100BASE-TX edges, the RMII lines change by a few per cent, and the TDM audio and SPI lines do not depend on the track impedance [EV-51; MB-DEC-001, entry of 19 Dec 2026 05:00]. No impedance was measured [D, EV-12].

Table: Pairs and lengths {#tab-pairs}

| Pair | Length, skew | Rule | Result |
|---|---|---|---|
| USB service port J403 → hub (SVC) | 46.7 / 47.6 mm, 2 vias each, 0.90 mm difference | 90 Ω, at most 4 vias | Design-session numbers on the current copper; the inspector's analysis was on the copper before the J403 fix [D, EV-16, MB-PKG-001] |
| USB high speed, processor → hub | 17.5 / 17.6 mm, 2 vias per leg | as above | OK; nearest ground via 2.4 / 2.7 mm (not improved) [C, EV-12] |
| USB full speed, processor → J405 | 52.3 / 52.7 mm (design session) or 55.2 / 55.5 mm (inspector) | full speed, not critical | OK; lengths disagree (OPEN-09) |
| Ethernet port 1 TX | 40.1 / 40.9 mm, skew 0.8 mm | 100 Ω, at most 50.8 mm, skew at most 1.27 mm | PASS [C, EV-16] |
| Ethernet port 1 RX | 50.5 / 51.4 mm, skew 0.9 mm | as above | skew PASS; RX− 0.6 mm over the length guideline (OPEN-10) |
| ETH1_TX_N on layer L6 | 9.7 mm | – | accepted as a known difference; the L6 row goes to the next revision [D, MB-DEC-001] |
| Ethernet port 2, line side → J502 | 77.9–88.4 mm | at most 50.8 mm | over the guideline; internal lead only; accepted [D, EV-12] |
| RMII | 20.4–36.6 mm | at most 25 mm | accepted (margin only) [D, EV-12] |
| microSD | 48.3–66.5 mm, 3–6 vias | at most 50.8 mm, no vias | accepted (about 80 ps against a 20 ns period) [C, EV-12] |

### Power budgets {#sec-power}

Table: Ports, loads and limits {#tab-power}

| Item | Value | Source |
|---|---|---|
| Port limits (Power Board) | P1 and P6 1.59–2.15 A; P2–P5 0.85–1.17 A; P7 1.91–2.58 A; P8 1.30–1.76 A; P9 about 1.05–1.39 A | [C] MB-BENCH-001 |
| Power Board 5 V converter total | 6.55 A; last summed before layout at about 5.3–5.5 A peak with slots 4 and 6 universal; not summed again (@sec-limits) | [C/E] EV-01, EV-04 |
| Slot 4 on P5 | encoder card 0.70 A of 0.85 A; about 4.7 V at the card at 0.85 A | [C/E] EV-04 |
| Slot 6 on P8 | at least 1.30 A; about 4.72 V at the card at 1.0 A | [C/E] EV-01 |
| Slot 3.3 V | XC6206 slots about 100 mA (card rule 50 mA); 1 A at 3.3 V takes about 0.75 A of 5 V on S4/S6 | [C/D] EV-19, EV-01, MB-ON-001 |
| 12 V | about 0.18 A left for all slots with both audio cards fitted; slots 1 and 2 at 11.5–11.6 V | [C/E] EV-01 |
| V3V3 plane | 4.0 mV drop at 0.98 A shared; 7.0 mV at the worst place | [C] EV-23 |
| Ground return at J101 | at most about 10 A through 18 pins (about 0.6 A each if shared); a slot at most about 1.2 A through its 7 ground pins | [E] MB-PKG-001 |
| Current-sense errors | slot 5 V readings high by 1–19 % (shared copper); slot 6 12 V about 4.5 % high; calibration on the bench (G-CAL) | [C] MB-BENCH-001 |

### Protection {#sec-protect}

- Slot 5 V switches TPS22953 have no current limit; the Power Board's port switches limit each port. They block reverse current [D, EV-15].
- Slot 12 V: a hard card short trips the shared port P9 first (ruling C9, accepted). The fan's 12 V has no fuse; a fan-cable short heats its 0.127 mm track until P9 trips (ruling C5, next revision) [D, EV-19].
- Front panel: F801 0.35 A hold (0.24 A at 60 °C, 0.15 A at 85 °C), pads narrower than recommended (accepted, inspect the fillets); F802 the same part since SL8D (0.35 A hold, 0.75 A trip). A front-panel fault just below the trip raises the 3.3 V converter U102 to about 1.3 A (1.5 A with a 0.4 A microSD card), inside its 2 A rating; a front-panel fault between about 0.46 and 0.75 A is no longer cut off [C/D, EV-47, MB-PKG-001].
- Sensor plug: TPS2553 limit 234 / 266 / 303 mA; in a short it stays at about 0.27 A and may dissipate up to 1 W until it cycles thermally; the fault flag goes to U313 [C/D, EV-06].

### Spacing near 5 V and 12 V {#sec-spacing}

- Design rules: 0.10 mm on 384 dense nets, 0.127 mm on 5 slow nets, 0.16 mm on all others; JLCPCB's limit is 0.09 mm [D, MB-PKG-001]. The gate prints “dense nets 430” (OPEN-14).
- SL8 count: 441 places under 0.16 mm (356 at 5 V, smallest 0.110 mm; 85 at 12 V, smallest 0.12 mm) plus 100 at 12 V sense lines. SL8A cut the outer-layer 12 V pad places from 31 to 13 [C, EV-10, EV-13]. No full recount on the current copper (@sec-limits).
- Ruling: the 5 V places stay (the factory electrical test finds shorts; the mask covers pad neighbours); no inner 12 V place must move. **The order must include the factory electrical test.** The next revision keeps 0.16 mm around all 5 V and 12 V nets [D, EV-10, MB-NEXT-001].

### Decoupling and capacitor voltage {#sec-decoupling}

- Method: 136 supply pins found automatically; for each, the nearest capacitor to ground on the same net, pad edge to pad edge [C, EV-11].
- Converters U101/U102: 100 nF at 0.40 mm and 10 µF at about 1.5 mm from VIN; slot converters U1403/U1603 and the XC6206 regulators decoupled as their datasheets ask; slot S7 regulator has 1 µF output only (accepted; cards carry their own bulk) [C, EV-11].
- Expanders, buffers and single gates: own 100 nF at 0.18–2.49 mm, except buffer U1606 at 3.28 mm (borderline, accepted); U1604's capacitor was moved closer in SL8B (now 1.43 mm) [C, EV-11, EV-16].
- Floating inputs: every processor-driven TDM, UART and SPI line has a 100 kΩ resistor, except UART4_TX and SPI_MOSI (firmware rule) [D, EV-11]; the gate finds 0 floating inputs on 39 logic parts [C, EV-22].
- Capacitor voltage: per-capacitor table in Annex B. It answers the inspector's request to re-check the slot 12 V capacitor ratings in an export (EV-11), which had not been done. Smallest margin 1.82× (C119, 10 V part on the 5 V rail at 5.5 V); the 12 V capacitors are 25 V parts (2.03×); the CT capacitors of the slot switches are 50 V parts, as the TPS22953 datasheet asks (25 V or more) [C, this report].

### Grounding, planes and chassis {#sec-ground}

- Plane rules: ground on L2, L4, L7 and V3V3 on L5, outline − 0.4 mm, clearance 0.25 mm; no plane copper within 3.0 mm of a mounting-hole centre; L1 has no pour; L8 has one ground area under U201 [D, MB-PKG-001].
- Export: L2, L4 and L7 each one piece of 19,009.5 mm² with all 1,004 ground vias and 80 pins; L5 one piece of 18,018.1 mm²; at least 2.997 mm from the hole centres [C, EV-28].
- Return vias at layer changes on fast nets: 41 within 1 mm, 32 at 1–2 mm, 42 at 2–5 mm, 2 above 5 mm; 22 signal vias in 3 clusters with no ground via within 5 mm, U201 ground pads with one via each, USB high-speed vias 2.4–2.7 mm from ground: not improved, next revision [C, EV-12, MB-NEXT-001].
- Chassis: two islands, {J403, J501, C901, R901, R951, MH15} and {MH4, C904, R904, R954}, each tied to ground by 1 nF ∥ 1 MΩ; the hard chassis-to-ground tie of the box is at the Power Board. EasyEDA shows 18 chassis connection items, expected [D, MB-PKG-001, EV-33].

### ESD {#sec-esd}

USB-C service port: TPD4E05U06 on D+/D− and diodes on CC1, CC2 and VBUS. Sensor plug: TPD4E05U06 in line. Front panel: three TPD4E05U06 on all 11 signal lines. RJ45: magnetics and chassis island, no extra part (accepted). microSD, slot lines, J610, J703: none; for the next revision (ruling C14). J405: none; ESD goes on the next HALL Board (ruling C13). No ESD or EMC test exists yet [D, EV-12, EV-19].

### I²C buses {#sec-i2c}

Table: Buses, pull-ups and speed {#tab-i2c}

| Bus | Pull-ups | Load and speed |
|---|---|---|
| Main (processor pins 9/10): Power Board, HALL Board, slot expanders, three monitors, Ethernet switch | 1.3 kΩ to VMOD (2.5 mA of the 3 mA limit) | 367 / 387 mm, about 150–250 pF [E]: start at 100 kHz, 400 kHz only after gate G-I2C; combined pull-up with the Power Board and HALL Board at least 1.0 kΩ |
| Second bus (pins 11/12): the two multiplexers | 2.2 kΩ to VMOD | 130–186 ns rise: 400 kHz fine, 1 MHz not |
| Branch 8: monitors, sensors, fan, expanders | 2.2 kΩ to V3V3 | about 100 pF, about 0.19 µs: 400 kHz |
| Slot branches | 4.7 kΩ to the slot 3.3 V | OK |
| Sensor plug | 4.7 kΩ to QWIIC_3V3 | about 130 pF left for cable and sensors: 400 kHz with a short cable |

[C/E, EV-09, EV-11]. Addresses: INC-MB-DS. Firmware rules for one open channel at a time and stuck-bus recovery: MB-FWN-001.

### Assembly risks {#sec-assembly}

- **Vias in pads:** 194 in soldered pads (150 full, 44 partial, among them the ground vias in five slot-switch thermal pads; drills 0.2 and 0.3 mm). They need epoxy filling and capping with ENIG, which the order notes ask for; the owner confirms it on order day [D, MB-PKG-001].
- **U201:** fitted by hand, no paste on its 76 lands; one filled via per land on 11 lands; the 33 known design-rule items at its lands are these vias [D, EV-22].
- **Slot sockets:** no key; a key pin goes into hole 9 after assembly, and “1” and “K” are printed at every socket [D, MB-PKG-001, EV-36].
- **J403:** body 3.0 mm past the rear edge, legs on the board with paste; the legs are through-hole joints in effect [D, EV-17, EV-20].
- **J101:** pin tails 1.4 mm (worst 1.75 mm) under the board [D, MB-ONE-001].
- **Tight bodies:** smallest body gap 0.27 mm (Q1202–RN1205); 259 courtyard items in EasyEDA, no body overlap [C, EV-20, EV-33].
- **Reflow:** JLCPCB Standard process; T501 allows 245 °C and stays on the order as a known limit [D, MB-DEC-001].

### Thermal {#sec-thermal}

No board-level thermal model exists. Known items: F801 target at most 60 °C in the closed box; TPS2553 up to 1 W in a plug short until it cycles; the fan track heats in a fan-cable short; current-sense copper drifts about 0.4 %/°C [D/E, MB-BENCH-001, EV-06, EV-19]. The box model gives about 55 °C at the processor in a 35 °C room [E, MB-STD-001]; the slot standard asks for that model to be run again after the Motherboard layout, which was not found done.

## Review findings and decisions {#sec-decisions}

Table: Main findings and decisions (technical decisions by the Motherboard supervisor session as the owner's delegate; decision log MB-DEC-001) {#tab-decisions}

| # | Finding | Decision | Re-check |
|---|---|---|---|
| EV-16 M1 | Chassis link between J403 and J501 missing on the SL8B candidate | Link restored | EV-28, EV-34 |
| EV-17 F1 | J403 pad order mirrored against the maker drawing | Pad order fixed, USB escapes re-laid | footprint 0 off (EV-36); inspector re-check of the pin map not found (OPEN-16) |
| EV-15 | A card turned by 180° can be damaged | Key pin in hole 9; firmware guard on INT_N; no 12 V without a valid ID | EV-18: safe for the four Inclusia cards |
| EV-11 S1/S4 | Decoupling at U1604 and a ground via at U413 | Fixed in SL8B | EV-16 |
| EV-11 S2 | No pull-downs on UART4_TX and SPI_MOSI | Firmware sets the pins early | next revision |
| EV-12 G1 | microSD D3 stub next to a converter switch node | Fixed in SL8A | D2 still 1.3 mm: gate G-SD |
| C2/C3 | Unused buffer inputs to ground drive some card pins low; some pins float | Accepted; firmware rule for a processor card in S3 | – |
| C9 | A 12 V card short trips the shared port P9 | Accepted | – |
| C15 | Card insertion | Cold-plug only; PRES_N read after 300 ms | – |
| U1 | CHIP_PU leakage budget (680 kΩ) | Bench gate at least 3.0 V hot | G-CHIPPU |
| O1/U2/U4 | Ethernet termination, links and boot strap | Closed against the maker's checklist and the ESP32-P4 datasheet | EV-19 |
| 19 Dec | Sockets and J801 fitted by JLCPCB; outline from the outline Gerber only; J403/J501 3.0 mm overhang; T501 stays, no questions to JLCPCB; ETH1_TX_N on L6 accepted | Applied in INC-MB-BG | – |

Table: Accepted exceptions in the design files {#tab-exceptions}

| # | What | Impact |
|---|---|---|
| X-01 | 33 design-rule items at the U201 lands: the 11 filled pad vias | none, intended |
| X-02 | Open nets SYNC_S2 and CB_WS_S2 | slot S2 has no SYNC and no TDM B word clock |
| X-03 | Chassis in two islands; 18 connection items in EasyEDA | none; one hard tie at the Power Board |
| X-04 | 8 coil keep-out items (each converter's own switch node) | none |
| X-05 | 259 courtyard items | none; no body overlap |
| X-06 | 56 hole-to-hole items: same-net via pairs on ports P6/P8 | none stated |
| X-07 | 6 pair-gap items; USB full-speed pair at 0.10 mm under its own rule | full speed only |
| X-08 | 187 tiny tracks dropped on import | none; each place keeps its copper |
| X-09 | Design gate summary “ok: false” with known causes | same as SL7–SL8A; “known joints bad 3 of 6” not explained (OPEN-18) |
| X-10 | Enclosure gate notes on J403, J501, J405 | the gate uses a default 8.5 mm height for every connector; for the Enclosure team |
| X-13 | Single-pin nets on unused expander and buffer pins | harmless (ruling C19) |
| X-15/16 | Stacked part names, text over print, names turned four ways | silk only; assembly drawing for the bench |
| X-17 | 0.10–0.16 mm spacing to 5 V / 12 V | factory electrical test |
| X-18 | Over-guideline lengths (Ethernet port 2 line side, RMII, microSD) | margin only |

## Open items and bench gates {#sec-open}

Table: Points still open in the design files (who decides in brackets) {#tab-openitems}

| ID | Topic | Source A | Source B |
|---|---|---|---|
| OPEN-02 | TDM A clock pin drive | strongest level, bench decides (firmware notes) | middle level (firmware notes, later line) [Design team; gate G-TDMA] |
| OPEN-08 | TDM budget arithmetic | round trip 46–47 ns of 81.4 ns | card limit 39 / 33 ns [Design team] |
| OPEN-09 | USB full-speed length | 52.3 / 52.7 mm | 55.2 / 55.5 mm (both fine for full speed) |
| OPEN-10 | Ethernet port 1 RX− length | 51.4 mm | guideline 50.8 mm; skew passes [Design team] |
| OPEN-11 | Monitor channels to disable | firmware notes | import notes and ruling C6 use other numbering [Firmware owner] |
| OPEN-12 | A test-import check script expects the J501 holes at the old y 114.295 | Gerber and package: y 117.385 | (script only) |
| OPEN-14 | Dense-net count | gate: 430 | rule file: 384 nets |
| OPEN-15 | R330 in the slot 4 SPI clock | analysed with 47 Ω | fitted 49.9 Ω |
| OPEN-16 | J403 pin map after the fix | footprint 0.000 mm against the library file | no inspector re-check against the maker drawing found [Inspector] |
| OPEN-17 | J501 drill sizes and inner shield rings | requested checks | outcome not found [Inspector] |
| OPEN-18 | Gate line “known joints bad 3 of 6” | gate output | contact gate ok, real gaps 0 |
| A-02 | Ethernet switch management address | not in the firmware notes | 0x5F from its straps [Firmware owner] |
| A-03 | Monitor U308 at 0x42 | not in the firmware notes | netlist strap [Firmware owner] |
| A-07 | Slot standard v0.8.1 against this board | seven equal slots | per-slot bus sets, XC6206, S6 on P8 [Design team] |
| A-14 | J501 maker number spelling | netlist “HY911105AE” | footprint “HR911105A” (check on order day) |
| A-18 | 3.3 V budget of slot S4 | not stated | S4 has a TPS62825 like S6 [Design team] |
| A-19 | Purpose of the three TMP112 sensors | not found | – |
| A-20 | Processor GPIO numbers of pins 7, 9, 10 | open with the firmware owner | – |
| A-21 | EXP_INT_N pull-up domain | 47 kΩ to V3V3 on the Motherboard | Power Board pull-up on 3V3_HUB; leakage not ruled on [Design team] |

Closed in this document set: who fits U201 (the owner, INC-MB-BG); the stale bench-guide lines on the port map, jumpers, I²C scan list, chassis reading and TDM chain (INC-MB-TP @sec-tp-diffs); the VMOD and V3V3 set points (TPS62825 datasheet, INC-MB-DS); card insertion (cold-plug only, ruling C15; v1.0 supports no live insertion, design-team decision of 19 Dec); RESET_N, BOOT_N and AUX1 while a slot is off or empty (outputs low through 100 Ω, never driven high; test limit 0.4 V in INC-MB-TP; the turned-card report's “inputs” is the released state); the inspector’s names check of the SL8D_R6 re-export (PASS, EV-48); the inspector’s compare of the order files exported after the real import (A-23; PASS, no must, EV-50).

Table: What only hardware can settle (set-ups and pass limits in INC-MB-TP) {#tab-gates}

| Gate | Question | Why the files cannot settle it |
|---|---|---|
| G-TDMA, G-SPI6 | Clean clock edges at the far slots | linear models without maker IBIS data [E] |
| G-HOLD | TDM data hold time on the shortest path | calculated 7.3 ns |
| G-SYNC | Clean 400 kHz edges at the three gates | slow edge, three loads |
| G-CS | SPI chip select settled before the first clock | 166 mm branch |
| G-I2C | Main bus rise time with all boards and cards | pull-ups on other boards; capacitance [E] |
| G-ETH, G-KSZ, G-XTAL | Ethernet errors, analogue supply ripple, crystal starts | over-guideline lengths, accepted layouts |
| G-CAL | Current-sense factors per slot | shared copper in series with the shunts |
| G-SD | microSD at 50 MHz | D2 1.3 mm from a switch node |
| G-PTC, G-CHIPPU | PTC temperature; CHIP_PU level when hot | box temperature, leakage |
| Stage 6 | Card sequence and the turned-card guard | needs firmware and cards |

## Limits of this evidence {#sec-limits}

- No measurement exists. Every bench value is a prediction.
- Clock and ringing numbers are linear-model estimates without clamp diodes or maker IBIS models. The inspector's real-track clock check ran on an earlier candidate (U4); the TDM and clock copper has not changed since SL7, but no inspector re-run on SL8B was found.
- The current J403 copper (after its pad-order fix) has the design session's own pair numbers only; the inspector did not re-check its signal quality or its pin map against the maker drawing (OPEN-16).
- J301 and J405 footprints were not compared with the JST drawings; mated plug heights are unknown.
- No stack-up dielectric data is in the export; impedance is from the JLCPCB calculator and is not measured, and with impedance control not ordered the board maker does not measure it either.
- The 5 V converter total was last summed before layout (5.31 A / 5.46 A of 6.55 A) and not again for the sensor plug and later changes; the slot 6 copper target (at most 60 mΩ) was not confirmed; whether the Power Board's port switches latch or retry at their limit was not checked in the Motherboard reports.
- No full 5 V / 12 V spacing recount was made on the current copper.
- The timing, clock, plane and spacing analyses were not re-run on SL8D. The SL8D changes touch no TDM, clock, SPI, Ethernet or USB copper (EV-42); the changed areas passed the design gate (EV-41), and the smallest new gap is 0.109 mm (EV-46).
- No board-level thermal model exists; the box model predates the layout.
- Datasheets the inspector did not have: SN74LVC3G34 (read on the maker's web page), SN74LVC1G332, TPS2553, the JST connectors; CH334F pins 21–24 and the unused CH342F pins are [E]; the layout advice of the HX1188 and of the ESP32-P4 core board was not compared.
- The test-import checks were made by scripts whose author is not named in the files; their “look” items are explained above, not ruled on in a separate document.
- The order files were exported from the design project after the import; the scripts found them equal to the test export (EV-49), and the inspector’s compare of them found no must (EV-50). Neither check covers the schematic PDF; for it, the netlist, BOM and electrical rule check of the design project were compared by script before and after the schematic look pass, with no difference [C].
- No EMC, ESD or safety test exists; these are done on the complete box.
- The capacitor voltage check (Annex B) decodes the rated voltage from each maker's part number; it does not cover the capacitance loss of X5R/X7R parts under DC bias.
- The outside review of 18 Dec 2026 was sent to four Google Gemini 4 models; two answered (Gemini 4 Carbon in full, Gemini 4 Argon cut off before its verdict), two returned nothing. Every point was checked against the design files and datasheets before a ruling, and no number was taken from a reviewer [D, EV-19; triage `motherboard/gemini_review_2026-12-18/TRIAGE.md`].

## Annex A: Evidence register {-}

These evidence files are the design repository's internal records and are not part of the public release; the public release carries these documents, the schematic PDF, the order files (Gerber, BOM, CPL), the STEP model and `data/INC-MB-AR_annexB_capacitor_voltage.csv`. Paths are relative to `box/`; “test-import folder” is `SL8B_R3/` on the work drive, and “SL8D test-import folder” is `SL8D/`, and “real-import folder” is `MB_import_real/SL8D_REAL/`. Document-level IDs (MB-…) are in INC-MB-DS Annex A.

Table: Evidence register (one row per check; “Valid for r4” says whether the result still holds for the copper and netlist of SL8B r4; SL8D_R6 changes only the areas covered by EV-41 to EV-49, so every “yes” also holds for SL8D outside those areas) {#tab-register}

| ID | Check | State | Result | Valid for r4 | File |
|---|---|---|---|---|---|
| EV-01 | Slot 6 circuit before layout | SL4 + slot 6 lists | right, 2 changes | circuit yes; numbers before layout | `inspector/MB_slot6-circuit-check_20261217-0636.md` |
| EV-02 | TDM A clock driver choice | SL4 tracks | one 3G34 with 3 × 10 Ω | choice yes | `inspector/MB_slot6-clock-driver_20261217-0737.md` |
| EV-03 | TDM A clock with real tracks | candidate U4 | PASS with 10 Ω for ≤ 0.5 ns [E] | partly (copper unchanged since SL7) | `inspector/MB_slot6-clock-real-tracks_20261217-1006.md` |
| EV-04 | Slot 4 as universal slot | SL5 | right; firmware rule | yes | `inspector/MB_slot4-circuit-check_20261217-1019.md` |
| EV-05 | Lists and TDM timing with 220 Ω | SL7a | PASS; ≤ 47.2 / 41.4 ns of 81.4 ns | yes for the trunks | `inspector/MB_SL7A-list-check_20261217-1416.md` |
| EV-06 | Slot 1/2 reset lines, sensor plug | SL7a | PASS | yes | `inspector/MB_small-circuit-check_20261217-1900.md` |
| EV-07 | Slot 5 with all signals | SL7a + stage 1 | – | no (stopped plan) | `inspector/MB_slot5-circuit-check_20261217-1900.md` |
| EV-08 | SL7a test-import export | SL7a | PASS | replaced by EV-20 | `inspector/MB_SL7A-rehearsal-export-check_20261217-1922.md` |
| EV-09 | SL8 difference check, second-bus rise time | SL8 | PASS | yes where copper unchanged | `inspector/MB_SL8-diff-check_20261217-2022.md` |
| EV-10 | Spacing to 5 V / 12 V | SL8 | no must | partly (SL8A reduced the 12 V places) | `inspector/MB_SL8-spacing-5V-12V_20261217-2033.md` |
| EV-11 | Decoupling and termination | SL8 | no must; S1–S5 | S1, S4 fixed; S2 firmware; S5 100 kHz | `inspector/MB_SL8-decoupling-termination_20261218-0150.md` |
| EV-12 | Grounding, noise, fast signals | SL8 | no must; G1–G5 | G1 fixed; G2–G4 next revision | `inspector/MB_SL8-grounding-noise-fast-signals_20261218-0252.md` |
| EV-13 | SL8A difference check | SL8A | PASS | yes for nets not changed in SL8B | `inspector/MB_SL8A-diff-check_20261218-0442.md` |
| EV-14 | Silkscreen review | SL7a + SL8A print | no polarity or pin-1 error | partly | `inspector/MB_SL8A-silkscreen-review_20261218-0530.md` |
| EV-15 | Card turned by 180° | SL8A | 3 firmware musts; key pin | yes | `inspector/MB_SL8A-turned-card_20261218-0545.md` |
| EV-16 | SL8B difference check | SL8B candidate | M1 found; fixed | fixes applied | `inspector/MB_SL8B-diff-check_20261218-0700.md` |
| EV-17 | J403, J501 against the maker drawings | SL8B candidate | F1 found; fixed; J501 PASS | fixes applied; no re-check found | `inspector/MB_SL8B-socket-drawings_20261218-1546.md` |
| EV-18 | INT_N / PRES_N on an unpowered card | SL8B r3 netlist (= r4) | safe for the 4 Inclusia cards | yes | `motherboard/INT_N_unpowered_check_2026-12-18.md` |
| EV-19 | Outside-review rulings; maker checklists | SL8B r3 (= r4 copper) | no must; O1 PASS | yes | `inspector/MB_SL8B-outside-review-rulings_20261218-2130.md` |
| EV-20 | r3 test-import export as the order | r3 export | PASS | yes (same copper) | `inspector/MB_SL8B-R3-rehearsal-export-check_20261218-2025.md` |
| EV-21 | r4 print list | r4 | PASS | yes | `inspector/MB_SL8B-R4-print-check_20261218-2222.md` |
| EV-22 | Design gate | SL8B | as @tab-filechecks | yes | `motherboard/import_replace/PACKAGE_SL8B_R4/gate/fullgate_SL8B.txt` |
| EV-23 | Plane model | SL8B | as @tab-filechecks | yes | `motherboard/import_replace/PACKAGE_SL8B_R4/gate/plane_model_SL8B.txt` |
| EV-24 | Lists gate | SL8B r3 | 9 changed parts, 9 listed | yes | `motherboard/import_replace/PACKAGE_SL8B_R4/gate/lists_gate.txt` |
| EV-25 | Print gate | r4 | ok | yes | `motherboard/import_replace/PACKAGE_SL8B_R4/gate/print_gate.txt` |
| EV-26 | Rebuild from the original base | SL8B | 0 differences | yes | `motherboard/import_replace/PACKAGE_SL8B_R4/README.md` |
| EV-27 | r4 export against r3 export | export | only top silk differs | yes | test-import folder, `checks2/r5_gerber_vs_r3.txt` |
| EV-28 | r4 export Gerber against the package | export | missing copper 0 | yes | test-import folder, `checks2/r5_gerber_check.txt` |
| EV-29 | Test-import board against the package | r4 test import | PASS | yes | test-import folder, `checks2/r5_check_pcb_final.txt` |
| EV-30 | Dropped tiny tracks | r4 test import | 187, PASS | yes | test-import folder, `checks2/r5_tiny.txt` |
| EV-31 | Export files | export | 0 differences | yes | test-import folder, `checks2/r5_exports_check.txt` |
| EV-32 | Order-sheet items | export | 150 ok, 3 explained | yes | test-import folder, `checks2/r5_order_check.txt` |
| EV-33 | EasyEDA design-rule check, sorted | r4 test import | no stop item | yes | test-import folder, `checks2/r5_drc_sort_5.txt` |
| EV-34 | Open nets, floating copper | r4 test import | PASS | yes | test-import folder, `checks2/r5_floating.txt` |
| EV-35 | Schematic against board | r4 test import | PASS | yes | test-import folder, `checks2/r5_ids_check.txt` |
| EV-36 | Footprints, pads, pair rules, print | r4 test import | PASS | yes | test-import folder, `checks2/r5_pads_live.txt` and others |
| EV-37 | Export file hashes | export | listed | yes | test-import folder, `export2/sha256_export2.txt` |
| EV-38 | Bench bring-up guide, draft 2 (plan) | draft 1 text | – | partly; corrected in INC-MB-TP | `inspector/BENCH_BRINGUP_GUIDE_2026-12-16.md` |
| EV-39 | Firmware notes for SL8B r4 (rules) | SL8B r4 | – | yes, except lines marked for a later state | `motherboard/FIRMWARE_NOTES_MB_FINAL_20261218.md` |
| EV-40 | Next-revision list (decisions) | – | 11 items + 9 review items | yes | `motherboard/NEXT_MB_REVISION.md` |
| EV-41 | Design gate on SL8D: design rules (33 known land items at U201), opens 2, contacts, chassis islands 2, plane pins, rings, bodies, enclosure 3, floating 0 | SL8D | every line equal to SL8B | yes (SL8D) | `motherboard/import_replace/PACKAGE_SL8D_R6/gate/fullgate_SL8D.txt` |
| EV-42 | Copper differences: SL8C against r4, SL8D against SL8C_R2 | SL8C, SL8D | 384 and 155 changed objects, 0 outside the changed parts' areas | yes (SL8D) | `motherboard/import_replace/PACKAGE_SL8D_R6/gate/copper_diff_vs_R4.txt`, `copper_diff_vs_SL8C_R2.txt` |
| EV-43 | Test-import checks of the SL8D export: board against package, open nets and floating copper, export files, holes | SL8D_R4 test import | netlist and copper PASS; floating 0; 3,106 vias matched; silkscreen differences at moved names only | yes (SL8D) | SL8D test-import folder, `checks/export/` |
| EV-44 | Inspector: SL8D_R4 export check | SL8D_R4 export | PASS (netlist, BOM, CPL pin-1 corners, Gerber, switch pads, mask, paste); name items fixed in SL8D_R6 | yes (SL8D) | `motherboard/reviews_inspector/MB_SL8D-R4-export-check_20261219-1025.md` |
| EV-45 | SL8D_R6 names-only re-export | SL8D_R6 | BOM and CPL byte-equal; top silkscreen differs at 13 names only; one fill stroke (0.2 mm round) missing on four inner plane layers after the re-pour, plane copper unchanged (EV-48), accepted | yes (SL8D) | SL8D test-import folder, `export_r6/`; decision log 19 Dec 10:39 |
| EV-46 | Inspector: SL8D difference check against SL8C_R2 (C901, six 74LVC1G125, F802, J801): pins, pads, connectivity, gaps, C901 creepage and chassis spacing, U1311 via | SL8D candidate | PASS, no must; smallest new gap 0.109 mm | yes (SL8D) | `motherboard/reviews_inspector/MB_SL8D-diff-check_20261219-0511.md` |
| EV-47 | Inspector: electrical check of the SL8D part changes (74LVC1G125 logic, power-up and leakage; F802 fault current; C901) | SL8C_R2 netlist, datasheets | PASS, no must | yes (SL8D; its items B2 and B4 are not in SL8D) | `motherboard/reviews_inspector/MB_SL8D-rev2-items-electrical_20261219-0441.md` |
| EV-48 | Inspector: SL8D_R6 names-only re-export against the SL8D_R4 export, and verdict on the package for the real import | SL8D_R6 export | PASS, no must: copper, mask, paste, drills, outline and bottom print identical; top print differs only in the text of the 13 moved names, all clear (openings ≥ 0.224 mm, other print ≥ 0.101 mm); plane copper unchanged (difference 0.000000 mm²); the 5 switch-pad vias are in the vias-in-pads list; package fine for the real import | yes (SL8D) | `motherboard/reviews_inspector/MB_SL8D-R6-names-check_20261219-1112.md` |
| EV-49 | Checks of the export after the real import into the original project: board against package, open nets and floating copper, Gerber objects against the R6 test export, export files, print inside the outline, names on pads, order-sheet items | SL8D_R6 in the original project | netlist and copper PASS; vias 3,106; floating 0; Gerber objects equal to R6 apart from one plane fill stroke on four inner layers (back, as in R4); BOM and CPL byte-identical to the test export; order-sheet items LOOK, the same three as before | yes (SL8D) | real-import folder, `checks/export/` |
| EV-50 | Inspector (record HUB-INS-012): order files exported after the real import against the SL8D_R6 test export and the SL8D_R4 netlist | real-import export | PASS, no must: Gerber objects identical on every layer apart from the known plane fill stroke on four inner layers (copper union unchanged); drill holes and tools identical; BOM, order BOM and both CPL files byte-identical; netlist 652 designators and 2,801 pins (2,606 on nets) with 0 pin-net differences | yes (SL8D) | `motherboard/reviews_inspector/MB_SL8D-R6-REAL-order-check_20261219-1905.md` (SHA-256 starts `d4d8a03f`) |
| EV-51 | Inspector quick view: order without impedance control (stack-up kept, track widths as drawn) | SL8C track list | no net is a real risk at ±10–15 % impedance: USB high speed within USB 2.0’s own 90 Ω ±15 %; Ethernet and RMII lines short against their edges; the TDM and SPI results did not depend on the line impedance | yes (an order option; widths and stack-up as drawn) | `inspector/MB_impedance-control-off_20261219-0508.md` |

## Annex B: Capacitor voltage check {-}

Method: each capacitor's two nets from the netlist of the export; the worst voltage of each net (12 V nets 12.34 V, the Power Board's high corner; 5 V nets and USB VBUS 5.5 V, an assumed value above the Power Board's 5.025 V corner and USB's 5.25 V; all other positive nets 3.5 V, above the 3.431 V VMOD corner); the higher of the two nets as the voltage across the part, except the slot 12 V gate-source capacitors, which see half of 12.34 V through the 100 kΩ / 100 kΩ gate divider; the rated voltage decoded from the maker's part number. The full table, one row per capacitor, is `data/INC-MB-AR_annexB_capacitor_voltage.csv` (217 rows: 202 fitted, 15 not fitted) [C, this report; Power Board 12 V corner from INC-PWR-DS]. No capacitor changed nets in SL8D; C901 is the 2 kV part again (SL8D).

Table: Capacitor voltage margin by group (fitted parts) {#tab-annexb}

| Group | Parts | Rated | Worst voltage | Margin |
|---|---|---|---|---|
| 47 µF 1206 on P1_MB (C119) | 1 | 10 V | 5.5 V | 1.82× |
| 22 µF 1206 on 12 V (C105, C703, C704) | 3 | 25 V | 12.34 V | 2.03× |
| CT capacitors of the slot switches (C1102 … C1702) | 7 | 50 V | 25 V (datasheet rule: rated 25 V or more) | 2.0× against the rule |
| Gate-source of the slot 12 V switches (C1117, C1217, C1417, C1617) | 4 | 16 V | 6.17 V | 2.59× |
| 22 µF 0603 on 3.3 V (C109, C1423, C1623) | 3 | 10 V | 3.5 V | 2.86× |
| 100 nF on the slot 12 V switches, gate-drain and output (C1106, C1107 … C1606, C1607) | 8 | 50 V | 12.34 V | 4.05× |
| 5 V nets, other parts | 33 | 16–25 V | 5.5 V | 2.91× or more |
| 3.3 V nets, other parts | 141 | 16–2,000 V | 3.5 V | 4.57× or more |
| Chassis bonds C901, C904 | 2 | 2 kV | no DC voltage | for surge and ESD |

## Colophon {-}

- **Document**: INC-MB-AR revision 1.4, Preliminary, 2026-12-19.
- **Source**: `docs_oshwlab/src/INC-MB-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2. Annex B table made by a script from the export netlist (`cap_voltage.py` in the documentation session's working folder).
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Motherboard v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-MB-AR, revision 1.4). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Argon and Gemini 4 Carbon reviewed the design from outside; their points were checked against the design files before any ruling. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 19 Dec 2026. No measurements exist yet.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
