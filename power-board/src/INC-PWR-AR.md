---
doc_id: INC-PWR-AR
title: "Inclusia Hub Power Board v1.0.0-rc.1 - Design Analysis and Verification Report"
subtitle: "What was checked and simulated before the first order of v1.0.0-rc.1, with every number traced to its source file"
doc_type: Design analysis report
board: "Power Board"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Power Board v1.0.0-rc.1 (order files final7, 7 Dec 2026)"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Before ordering, the Power Board design was checked file by file and its behaviour was simulated in
  Python models: loop stability, start-up, ride-through, overloads, faults, brown-outs, heat and copper
  current. All 305 automated rule checks pass. This report lists each check, its result and the file that
  holds it. Nothing is measured yet; the bench gates are in INC-PWR-TP.
keywords: [verification, simulation, worst case, derating, loop stability, eFuse, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-06, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Power Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-07, status: Preliminary, change: "final7 addendum: D28–D35 now C8598 B5819W SL, silkscreen labels re-laid out, copper unchanged; related documents at rev 1.1", by: Power Board design session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-09, status: Preliminary, change: "Thermal cross-check and heat-sink figures updated to the thermal report rev 1.1 (box CFD vents corrected for entry loss; enclosure Rev N as drawn): U1 design case 75.3 °C (71.0–94.7), five-sink set 75.3 → 73.7 °C; verdicts unchanged", by: Power Board design session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "r1.3: names aligned to the Inclusia naming standard 2026-12-14 (former names: Power board, PWR Power Board; files Power_Board_v1.0.0-rc.1_schematic_A3.pdf, power_board_v1.0.0-rc.1_20261206_final6.step, Power_board_v1.0.0-rc.1_STEP.zip); official titles; company name EcoFrames non-profit organisation; related documents at their current revisions. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-18, status: Preliminary, change: "Source line with the full project name and web address; wording of the release changed to rc1; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order events, promises and the dates of orders, checks, reviews and approvals removed; related documents at their new revisions. Technical text change: the over-voltage trip during the power-on reset (finding A1); a note on the USB load cases of P8; gate G-P8 (1.10 A test load) instead of G-HDD", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-PWR-DS, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-PWR-TP, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
  - {id: INC-PWR-BG, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Build and Ordering Note", rev: "1.6"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

**Result.** The board as specified (files final7; final6 with the same copper) matches its schematic copper for copper, and every simulation and rule check passes. An independent adversarial review found no defect that would stop the board working. It found one wrong part code, one weak via spot and nine robustness items; all were decided and, where changed, re-checked (@sec-decisions).

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. The board is under development, with no measured values yet. The evidence has three kinds:

1. **Checks of the design files**: the schematic, the netlist, the bill of materials (BOM), the PCB and the Gerber files compared with each other and with design rules. These are exact.
2. **Calculations and simulations** with part tolerances and real load data. These are only as good as their models, so each one names its inputs.
3. **Bench gates**: the questions that only hardware can answer. They are listed in @sec-open and are part of the test plan INC-PWR-TP.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Rule checks on the drawn values | 305 of 305 pass | [C] PWR-CALC-001 |
| Mutation test: 8 deliberate errors planted | 8 of 8 caught, each naming the part | PWR-CHK-003 |
| Netlist re-extracted from the Gerbers | MATCH: 0 opens, 0 shorts | PWR-CHK-006 |
| PCB design-rule check after save and reopen | 0 errors | PWR-CHK-007 |
| 5 V loop, worst of the 7-slot load cases | phase margin 41.8–42.4°, gain margin 10.2–11.3 dB | [E] PWR-SIM-002 |
| 12 V loop, all corners | phase margin ≥ 68.9°, gain margin ≥ 13.3 dB | [E] PWR-SIM-001, PWR-SIM-003 |
| Input filter stability (Middlebrook) | 16.1 dB (≥ 6 dB) | [E] PWR-SIM-001 |
| Input FET start-up SOA, 24 V worst corner | 1.49–1.62× (TI pass mark 1.3×) | [C] PWR-CALC-003 |
| Ride-through at 24 V | about 16 ms typical, 10.6–11.5 ms busy | [E] PWR-SIM-007 |
| Bus over-voltage latch | inputs cut in about 30–105 µs; boards see ≤ 5.84 V | [C] PWR-CALC-004 |
| Brown-out Monte Carlo, 180 runs | all end running, none with a false fault | [E] PWR-SIM-008 |
| Smallest 5 V budget margin | 0.05 A (P6 short, all others busy) | [C] PWR-CALC-001 #209 |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project “EcoFrames Inclusia Hub — One Screening for Everyone”, Power Board schematic and PCB as saved on 6 Dec 2026.
- Order files `gerber_20261206_final6.zip`, `bom_20261206_final6.csv` (110 lines, 105 LCSC codes, 421 assembled parts), `cpl_20261206_final6.csv` (439 placements including the not-fitted parts and test pads).
- The 6 Dec changes that this report covers: LM2903DR comparator, TLC555IDR one-shot, X7R input capacitors, the C149 filter, re-routing and thermal vias, eight Schottky output clamps (1N5819HW, changed to B5819W SL in final7), the TLV803 standby supervisor, 16 V bus capacitors, and the silkscreen name “v1.0.0-rc.1”.

### Markers

[C] calculated from stated inputs, [E] estimated by simulation or model, [D] from a part datasheet, [T] a target. A number without a marker is a count or a file fact.

### How the tools were checked

- Each check script was itself tested. The mutation test planted 8 wrong values or connections in a copy of the design; the rule checks caught all 8 (`verification_20261206/mutation_test.txt`).
- The Gerber netlist tool was given two broken inputs on purpose: without plated holes it found 93 opens; with the top copper grown by 0.1 mm it found shorts. So a MATCH result is meaningful.
- Simulations were re-run after the last part changes: 13 scripts, exit code 0, no FAIL lines (`validation/rerun_20261206`, `rerun_20261206b`, `rerun_20261206c`).

## Design-file checks {#sec-filechecks}

Table: Checks of the schematic, BOM, PCB and Gerber files {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| PWR-CHK-001 | Schematic electrical rule check (EasyEDA) | 0 errors. 19 “attributes do not match” notes on parts swapped to new codes while keeping their drawn symbol; accepted, because swapping the symbol would disconnect wires |
| PWR-CHK-002 | Netlist check: single-pin nets, doubled pins, rail separation, ground pin count | PASS (`netlist_check.txt`). 207 nets after the last clean-up |
| PWR-CALC-001 | Design-rule tests on the drawn values (`test_schematic.py`) | 305/305 pass. Full list: Annex B and `data/INC-PWR-AR_annexB_design_rule_checks.csv` |
| PWR-CHK-003 | Mutation test of the rule checks | 8/8 planted errors caught |
| PWR-CHK-004 | BOM check: codes, duplicates, units, BOM vs netlist, schematic BOM vs PCB BOM | PASS, 0 failures. The 18 parts left out are the intended not-fitted parts and test pads |
| PWR-CHK-005 | Value vs LCSC code | One error found by the review: R6 was drawn as 10 Ω but its code was a 100 Ω part. Fixed (C22859) |
| PWR-CHK-006 | Schematic to PCB netlist, and netlist re-extracted from the Gerber copper and plated drills | MATCH: 0 opens, 0 shorts, every schematic pin on copper. final5 Gerbers are pixel-identical to the checked final4 on all copper, mask, paste, silk and drill layers; the final6 Gerber netlist was re-extracted and also MATCHes |
| PWR-CHK-007 | PCB design-rule check (EasyEDA), after save, close and reopen | 0 errors |
| PWR-CHK-008 | JLCPCB capability check (`jlc_capability_check.py`), re-run on final6 | 39 pass, 1 accepted: U1 pads 0.249 mm (TI land pattern) |
| PWR-CHK-009 | Gerber review: missing tracks or pads, tenting, silk on copper | 0 missing; 992 vias in final5, all tented (final6: 993 vias, mask unchanged); silk on exposed copper 6.9 mm², all library outlines (JLC clips it) |
| PWR-CHK-010 | Part bodies vs pads and other bodies | 0 overlaps |
| PWR-CHK-011 | Datasheet audit of the new parts; independent adversarial review | Every IC, transistor and polarised part matches its datasheet pin table. No blocking item; 9 robustness items (@sec-decisions) |
| PWR-CALC-006 | JLCPCB stock at the design stage | Every line in stock and ≥ 4× the need. Thinnest: TLC555IDR 269, EMZS 470 µF 386, LM61460 441 pieces. Re-check on order day |

> [!NOTE] **final6 (6 Dec 2026).** The review found 151 vias with a 0.2 mm hole, against the 0.3 mm via class chosen to avoid a JLC surcharge, and port P8 changing layer through a single via. The owner decided both by card. In final6 all 151 vias have a 0.3 mm hole (pads unchanged, 0.457 mm) and P8 has a second via at (16.49, 24.01): 993 vias, none below 0.2997 mm. Re-checks: DRC 0 after reopen; Gerber-derived netlist MATCH; only the intended copper and drill changes against final5 (mask, silk and paste identical); BOM and CPL identical; schematic netlist unchanged (207 nets) (`VERIFICATION_REPORT_2026-12-06.md`, section “final6”).

> [!NOTE] **final7 (7 Dec 2026).** JLC's placement data for the clamp diode C82544 (1N5819HW) put it the wrong way round, which would have shorted every 5 V port to ground. The owner chose to change D28–D35 to C8598 (B5819W SL, 40 V, 1 A, VF ≤ 0.6 V at 1 A, 0.9 V at 3 A, IFSM 9 A [D]; the same part as D25, which JLC places correctly; same SOD-123 footprint). The 424 visible silkscreen labels were also re-laid out (0 labels on pads, outlines or other parts). Copper, drill and outline are unchanged. Re-checks: design-rule tests 323/323 pass; DRC 0 after reopen; Gerber-derived netlist MATCH; every polarised part checked against JLC's 2D placement view.

## Analysis by topic {#sec-analysis}

### Control loop stability {#sec-loops}

The 5 V loop was simulated with the real load network: every card, the screen, the USB port and the bus capacitors, with card capacitance bracketed at 0.5× and 1.5× and the output ceramics derated for DC bias.

Table: Loop results {#tab-loops}

| Loop and case | Phase margin | Gain margin | Source |
|---|---|---|---|
| 5 V, 7-slot loads, 6 card/screen cases | 47.4–54.2° | 7.7–8.1 dB | [E] `v2_loop5_slots.py` |
| 5 V, USB drive on P8, 6 cases | 44.2–49.1° | 7.7–7.8 dB | [E] `v2_loop5_p8usb.py` |
| 5 V, worst case with the 16 V output capacitors (rc1) | 41.8–42.4° | 10.2–11.3 dB | [E] `loop5_16v_out_caps.py` |
| 12 V buck and boost modes, 12–30 V | ≥ 78.5° | ≥ 24.1 dB | [E] `v2_loop12.py` |
| 12 V with 0–2 boards fitted, 25,600 cases | ≥ 68.9° | ≥ 22.4 dB | [E] `v2_loop12_slots.py` |
| 12 V, sync check corners | 69.3° | 13.3 dB (TI target ≥ 10 dB) | [E] `v2_sync_checks.py` |
| Input filter vs both converters (Middlebrook) | — | 16.1 dB (≥ 6 dB) | [E] `v2_sync_checks.py` |

The 12 V converter's right-half-plane zero is at least 14.2 times its crossover frequency (common rule: at least 3 times) [E, `v2_engineer_review.py`].

**Judgement.** The worst 5 V case is below the common 45° phase guide by about 3°. The owner accepted it because the gain margin is ≥ 10 dB and the case needs a USB drive and low card capacitance at once. The cases with a USB drive or stick on P8 were calculated when P8 supplied a USB port. P8 now supplies slot S6; the slot S6 card is not simulated separately. The bench Bode test is a gate (TP gate G-LOOP5), with a feed-forward capacitor change as the fallback.

### Start-up, in-rush and FET safe operating area {#sec-soa}

Each input has two back-to-back FETs (CSD19537Q3) driven by an LM74800. The gate ramp is set by C16/C17. The SOA margin was computed with TI's FET-INRUSH-SOA-CALC method (spreadsheet formulas re-run in Python, `soa/SOA_Q3Q5_2026-12-06.md`), using the FET's datasheet SOA curve, derated with temperature.

Table: Start-up SOA margin of Q3/Q5 (TI marks below 1.1 red, 1.1–1.3 yellow) {#tab-soa}

| C16/C17 | 24 V typical, 55 / 85 °C | 24 V worst corner | 30.2 V worst (outside the 12–24 V range) | Ramp |
|---|---|---|---|---|
| 10 nF (before 6 Dec) | 2.79 / 1.91 | 1.33 / 1.03 | 0.72 | 4.6 ms |
| **22 nF (as specified)** | **3.98 / 2.73** | **1.62 / 1.49** | 0.85 | 10.1 ms (6.7–15.6 ms) |

At 12 V the margin is 6.4×. Without any dV/dt control, a plug-in would reach 33.5 V and 51.3 A at the input [E, `validate_power_board.py`]; that is why the ramp exists. With the drawn stagger, the bus never drops below 5.0 V during start-up and the converter never reaches its current limit [C, PWR-CALC-001 #74–#77].

### Ride-through {#sec-holdup}

The 3 × 470 µF bank is switched onto VIN_PROT only while the box is on and the converter is in regulation. Results with the 7-slot loads [E, `v2_resim_20261021.py`, `SIM_RESULTS_2026-10-21.md`]:

- 24 V adapter: 16 ms typical (13 ms at end of life); busy 10.6–11.5 ms (8.7–9.4 ms at end of life).
- 12 V adapter: 1.2–2.1 ms.
- The standby logic is fed through D27 from VIN_PROT, so it outlives the converters.

### Power budget and port shorts {#sec-budget}

Five load scenarios from the motherboard's estimates [E] were checked against the converter's 5 A continuous rating and its lowest current capability of 6.55 A. For each port, a dead short at its highest limit was added to all other ports at busy load.

Table: Budget scenarios (margins from PWR-CALC-001 #145–#216) {#tab-budget}

| Scenario | Busy total margin to 5 A | All peaks margin to 6.55 A | Smallest short margin |
|---|---|---|---|
| Today's cards, full radio power, USB drive | 0.57 A | 0.13 A | 0.09 A (P7 short, #157) |
| Today's cards, full radio power, USB stick | 0.97 A | 0.73 A | 0.42 A (P8 short, #177) |
| Wi-Fi card, full radio power, USB stick | 0.77 A | 0.38 A | 0.22 A (P8 short, #195) |
| Wi-Fi card, capped radio power, USB drive | 0.55 A | 0.20 A | 0.05 A (P6 short, #209) |
| Wi-Fi card, full radio power, USB drive | not allowed | not allowed | fails by 0.14 A (P7 short) |

The cases with a USB drive or stick on P8 were calculated when P8 supplied a USB port. P8 now supplies slot S6; the slot S6 card is not simulated separately.

The last case is excluded by an operating rule set by the owner. A mutation of the rule checks that allows it fails, as it should.

Copper voltage drop at the limits [C, `ir_drop.py`, `ir_drop_result.json`]: converter to all eFuses 20.2 mV at 6.5 A; input FET to L1 21.5 mV at 3.47 A; L1 to the 12 V converter 161 mV at 1.5 A (225 mV hot).

### Fault behaviour {#sec-faults}

Table: Simulated or calculated faults and what the board does {#tab-faults}

| Fault | What happens | Evidence |
|---|---|---|
| 5 V converter high-side short or open feedback | Bus trip at 5.61 V latches both inputs off in about 30–105 µs; the bus peaks at 10.44 V for about 15 µs above 10 V (24 V input, worst tolerance); boards behind the eFuses see ≤ 5.84 V (OVLO). This holds after the power-on reset has ended. During the first 0.17–0.39 s after plug-in the trip does not act: above 16 V for up to about 1.5 s at 24 V [E], finding A1 | [C] PWR-CALC-004, PWR-CALC-005 |
| Same fault: bus capacitors | C32–C35 and C36 were changed to 16 V parts so the 10.44 V peak stays within their rating (not in the case of finding A1; the 10 V parts would have been at 104 %) | [D] part datasheets; owner decision |
| Dead short at a port, others busy | eFuse fast-trips, then limits; the bus stays up in every allowed scenario (@tab-budget) | [C] PWR-CALC-001 |
| Hard short at the far end of a 5 V port | Without clamps the eFuse output could swing to −1.6…−7.6 V (TI limit −0.8 V); with the 1N5819HW clamps about −1.0…−1.2 V (diode drop at about 10 A plus link inductance; the final7 B5819W SL drops about 0.1 V more at multi-ampere current, so about −1.1…−1.3 V), still slightly beyond TI's limit for under 1 µs, energy-limited | [E] review B6 follow-up; bench gate G-CLAMP |
| Slow, deep adapter brown-out | Without the supervisor, 64 of 180 runs ended off (safe, no fault). With the TLV803, all 180 end running and none shows a false fault or an unwanted on state | [E] PWR-SIM-008 |
| 12 V converter fails high | P9 opens at 15.66 V | [C] PWR-CALC-001 #267 |
| Sync clock missing (U8 not fitted) | The 12 V converter free-runs at 395 kHz, still stable | [C/E] PWR-CALC-001 #260, PWR-SIM-001 |
| Hub unpowered | The button still works: BTN_N idles high through R35 100 kΩ; the expander cannot hold it low | design fix 13 Oct 2026, `SIM_RESULTS_2026-10-13.md` |

### Thresholds and their tolerance windows {#sec-windows}

Each protection threshold must sit between normal operation and the level it protects. The values include part tolerances.

Table: Ordering of the 5 V thresholds {#tab-windows}

| Level | Value | Source |
|---|---|---|
| 5 V setpoint, highest | 5.025 V | [C] #1 |
| Highest normal bus including load transients | 5.201 V | [E] round 5 model, #79 |
| eFuse OVLO release, lowest | 5.133 V (≥ setpoint + 50 mV) | [C] #17 |
| Bus trip, lowest | 5.524 V (0.32 V above normal) | [C] #79 |
| Bus trip, nominal | 5.614 V | [C] #78 |
| eFuse OVLO, nominal (bench window 5.64–5.86 V) | 5.733 V | [C] #16; TEST_PLAN gate 3 |
| Highest voltage at a board in a converter fault | 5.84 V | [C] PWR-CALC-004 |

Other windows: input cut-off 29.0–31.5 V vs the 24 V maximum input; 12 V output up to 12.34 V vs P9 OVLO 15.66 V (2.41 V margin, #268); supervisor threshold 3.08 V ± 2 % is 1.71 V under the lowest 5V_SB and 1.02 V above the 74HC74's 2.0 V minimum (#303, #304).

### Stress and derating {#sec-stress}

Table: Selected stress checks {#tab-stress}

| Part | Stress | Rating or limit | Margin | Source |
|---|---|---|---|---|
| Q2–Q5 input FETs | Positive clamp 58.1 V | 100 V VDS [D] | 41.9 V | [C] #110 |
| Q2/Q4 ideal-diode FETs | Negative surge 58.1 V + 24 V | 100 V VDS [D] | 17.9 V | [C] #109 |
| LM61460 VIN | TVS clamp | 42 V abs. max [D] | reached only at ≥ 6.08 A in the TVS | [C] #115 |
| 5 V bus capacitors C32–C36 | 10.44 V fault peak, 15 µs | 16 V | — | [C] PWR-CALC-005 |
| TPS552872 input ceramics | DC bias at 30 V | TI minimum 4.7 µF effective | 4.8 µF effective | [C] #255 |
| Port ferrite beads | eFuse highest limit | bead rating [D] | 3.44–4.84 A above | [C] #117–#135 |
| P8 0 Ω jumper | HDD spin-up 1.1 A + 20 % | 2 A [D] | 0.68 A | [C] #139 |
| J4 contacts | eFuse highest limit per pin | 2.5 A [D] | worst 1.62 A (65 %) | [C] #278–#286 |
| L4 12 V inductor | 6.5 A peak current limit of the TPS552872 | 9 A saturation [D] | 2.5 A | schematic page 12 note |
| Input FETs, start-up | SOA | TI method | 1.49× worst at 24 V | [C] PWR-CALC-003 |

### Thermal {#sec-thermal}

Two models were used. The earlier network model [E, `v2_resim_20261021.py`] bracketed U1's junction with the board on the wall at 56–107 °C (box air 45–55 °C) and 67–125 °C (box air 60–80 °C, a scaled estimate). The Thermal session rebuilt its finite-difference board model from the final5 Gerbers (all four copper layers; 1,050 plated holes: the 992 vias including the new thermal vias, plus the plated pads and the six mounting holes; gap pad to the 14 mm aluminium wall, 92 mm fan, U1 heatsink) and ran 132 cases: typical, busy, 5 A, 6 A and P9 at its limit, 12 V and 24 V, box air 45–55 °C with the fan on and off, and a failed fan in a 35 °C and a 40 °C room, each with best, nominal and worst corners [E, PWR-SIM-011]. The solver had been checked against a TI evaluation-board thermal image within ±2.5 K. Design case (busy, 24 V, 35 °C room, fan on; box air 50 °C, wall 53 °C):

- Board loss 2.82 W; about 66 % into the wall, the rest into the box air.
- U1 junction 77.8 °C (73.2–97.4 °C); 85.4 °C without its heat sink, so that sink (the earlier 8.8 × 8.8 × 5 mm part, LCSC C5250879) is worth 7.6 K (12.5 K at 6 A).
- U24 62.1 °C, L2 59.5 °C, L4 61.3 °C, hottest eFuse 55.5 °C, U7 60.9 °C, bank capacitors 52.4 °C: about 77,000 h of life, at least 42,000 h in the worst operating corner, against the 24,000 h target.
- Every operating case, pessimistic corner: U1 ≤ 113.5 °C (target 125 °C), all other parts ≤ 77.8 °C. X5R bus ceramics ≤ 64 °C.
- Bench 6 A case: U1 98.3 °C (box air 55 °C, fan on; 129.1 °C worst corner), 108.8 °C (fan failed, 40 °C room; 140.0 °C worst), 120.3 °C in a 70 °C heated box with the fan off (108.1–150.7 °C). The worst corners exceed the 125 °C target but stay below the 158 °C shutdown, so the bench decides.
- The 50 °C part-case target is not met: the wall itself is at 53 °C. This needs a cooler wall or box air, not a board change.

The October models are superseded: a network model that bracketed U1 at 56–125 °C, and the board model behind the earlier figures, whose run files are no longer available.

Cross-check: a box CFD of the enclosure as drawn (Rev N, 35 °C room, fan on; vents modelled with their entry loss, which the first issue of this check left out and which had about doubled the airflow) gives air at the board 51.2 °C and wall 49.5 °C. The board model on them gives U1 75.3 °C (71.0–94.7 °C) in the design case against 77.8 °C, and 97.7 °C in the worst operating case at the pessimistic corner; every part stays at least 31 K below its rating, so every verdict is unchanged. The figures above are kept as the conservative side [E, thermal report rev 1.1, section 12; `0-esp32/thermal/board_rc1/results/cases_rc1_cfd_v5revN.json`].

Heat sinks: the owner chose a five-sink hand-fit set (LCSC C4660 on U1, L4 and U7; C4658 on U24 and two on L2; no Gerber change). The figures above were simulated with the earlier single heat sink on U1 (8.8 × 8.8 × 5 mm, LCSC C5250879). With the five-sink set the board model gives 1.6–2.2 K lower temperatures: in the design case with the box CFD of the enclosure as drawn (Rev N, vents with entry loss), U1 75.3 → 73.7 °C (range 69.7–92.2 °C), and in the worst operating corner 109.6 → 107.9 °C [E, thermal report rev 1.1; `board_rc1/results/heatsinks_rc1_r2.json`]. LCSC gives no thermal resistance for these sinks, so the gain is a model estimate. Every part passes without the extra sinks: they add margin, they are not a fix, and the published figures are kept as the conservative side.

These are models. The closed-box runs at 5 A and 6 A are must-pass bench tests (TP gate G-THERM).

### Copper current capacity {#sec-copper}

A new tool computes the narrowest copper cross-section on every power path (a maximum-flow minimum cut, with vias as barrels) and compares it with IPC-2221 [C, `current_cut.py`]:

- All +5V eFuse inputs land in one +5V plane of 4348 mm², each with 4 vias. The converter output reaches the plane through 7 vias (0.93 A each at the 6.5 A limit).
- Port P8's path to the socket changed layer through a single via at (17.1, 23.4), a waived item until final5. final6 adds a second via at (16.49, 24.01).
- Narrow spots at the converter pins are as wide as the pins (0.25–0.4 mm, under 1.5 mm long, about 3 mΩ); accepted.
- The L1 input joined VIN_PROT through one 0.3 mm via. A second via was added (and 3 vias at the L1 output); the path now carries 3.4 A at a 20 °C rise against a 3.47 A design maximum by the conservative IPC-2221 rule. The Thermal session's board model, with the vias tied to the planes, gives 9 mW and 4 mW per via barrel at 3.47 A and a local rise of under 1 K on a board at about 62 °C [E/C, PWR-SIM-011, `board_rc1/results/check_l1_mount.json`], so no layout change. Bench gate G-VIA (infrared camera) stays for the neck trace, which the model does not cover.
- Mounting: with a nylon washer at MH6, or even with no heat path through the screws, the board temperatures change by under 0.05 K; the gap pad carries the heat into the wall. The MH6 washer is therefore only an electrical bonding decision [E, PWR-SIM-011]; the owner chose brass, so all six plated holes bond GND to the chassis.

### Logic and timing {#sec-logic}

- Hold-to-off: 1.36–3.36 s (typical 1.93 s); power-on reset 0.17–0.39 s in all: 130–270 ms in the TLV803 supervisor [D], then 42–120 ms in the RC part [C, #87–#91].
- Logic Monte Carlo (`v2_logic_sim.py`, comparator offset ±15 mV): cold plug on after 34.5 ms; touch, off request and over-voltage trip behave as specified after the power-on reset; no 10 µs spike trips [E].
- A simulation found a real fault in the first logic: after a 2 s hold, a quick release switched the box back on (87 % of simulated boards). The logic was changed so RUN is clocked at the press [E, `SIM_RESULTS_2026-10-13.md`].

### Clock synchronisation {#sec-sync}

A TLC555 one-shot, triggered by the 5 V converter's switch node, makes the sync pulse for the 12 V converter and the SYNC_400K clock for the audio card [C/E, PWR-SIM-001]:

- 5 V converter 360–440 kHz is within ±30 % of the 12 V converter's free-running 395.3 kHz.
- The trigger reaches below one third of the supply at 7 V input (0.47 V) and recovers in 176 ns, before the shortest pulse ends (914 ns).
- The RC pulse is 0.90 µs, slightly under the TLC555's 1 µs storage-time note, so the real pulse may be longer. The model gives a duty cycle of 34–63 % (TI needs 30–70 %). No resistor value met both the duty window and the note, so the owner kept 8.2 kΩ / 100 pF with a bench gate (G-SYNC) and the fallback “U8 not fitted”.

## Review findings and owner decisions {#sec-decisions}

Table: Decisions (owner, via decision cards) {#tab-decisions}

| # | Finding | Decision | Re-check |
|---|---|---|---|
| D1 | R6 code was a 100 Ω part | Code changed to 10 Ω (C22859) | BOM PASS |
| D2 | L1 input on one via | +1 via at L1.1, +3 vias at L1.2 | DRC 0, MATCH; bench G-VIA |
| D3 | 12 V converter input caps below TI's 4.7 µF at 24 V | 3 × 10 µF X7R 1206 (C89632); VCC cap 22 µF | #253–#255 |
| D4 | Sync one-shot duty and 1 µs note | Keep 8.2 kΩ / 10 kΩ; the proposed values failed the duty model | bench G-SYNC |
| D5 | SYNC_400K could push 9.4 mA into an unpowered card | R32 470 Ω → 4.7 kΩ (≤ 1.06 mA total) | #264 |
| D6 | OVLO re-arm margin 5 mV | R133/R140 0.1 %; C147 4.7 nF | #17, #293 |
| D7 | Input FET SOA about 1–1.5× | TI calculator run; C16/C17 10 → 22 nF | #12, #13 |
| D8 | Negative swing at eFuse outputs | Schottky clamps on P1–P8 (B5819W SL since final7) | #294–#301; bench G-CLAMP |
| D9 | P8 USB drive margin 0.1 A | R99 2.4 kΩ → 2.2 kΩ | #144 |
| B8 | Slow brown-out ends “off, no fault” | TLV803 supervisor on 5V_SB | PWR-SIM-008; bench G-BROWN |
| — | 10.44 V fault peak on 10 V bus capacitors | 16 V ceramics and 16 V polymer | loop re-run: GM 10.2–11.3 dB |
| — | Port loads updated by the motherboard design | P1 1.0/1.4 A, S31 Card 0.44/0.66 A | 305/305 |

The 19 schematic attribute notes and the U1 pad width are accepted waivers. The P8 single via and the 0.2 mm vias were fixed in final6.

## Open items and bench gates {#sec-open}

Table: What only hardware can settle (details and pass limits in INC-PWR-TP) {#tab-open}

| Gate | Question | Why the model cannot settle it |
|---|---|---|
| G-LOOP5 | Real 5 V phase and gain margin | Card capacitance and capacitor ESR are estimates |
| G-SYNC | One-shot pulse width and lock at 7–30 V | TLC555 storage time is not specified as a number |
| G-VIA | L1 via temperature at 4.5 A | Via heating depends on plating and the planes around |
| G-OVLO | Port lock-out window and simultaneous re-close | Comparator and divider tolerances combined |
| G-SYNC400 | Audio board boost locks; current into pin 6 | Audio board input not yet defined (question open) |
| G-P8 | Load on P8 (slot S6): step from 0 to 1.10 A with an electronic load; the port starts and holds 10 of 10; then where the port limits (expected not below 1.30 A [C]) | 1.10 A is a test value, 15 % under the lowest limit of 1.30 A [C #144]; it is not a measured need of a card [E] |
| G-HOTSTART | Input FETs at 85 °C, 25.2 V, 10 plug-ins | SOA curve derating is a datasheet extrapolation |
| G-CLAMP | Negative swing with the clamps | Link inductance of the motherboard copper is a bracket |
| G-BROWN | Slow brown-out with the supervisor | Adapter behaviour during a sag |
| G-THERM | Closed box at 5 A, then 6 A, 1 h each | Airflow and wall contact; the worst model corners at 6 A exceed the 125 °C target |
| G-P9NEG | Negative swing of P9 on a far-end short or hot unplug (P9 has no clamp) | Link inductance of the motherboard copper is a bracket; fallback: a clamp on the motherboard side |


Also open, outside this board: keying of the J4 connection, if wanted, on the motherboard side (the Power Board socket cannot take a shroud; the standoffs set the mating position); the audio board's answer on the sync pin's rise-time limit. (The MH6 washer is decided: brass, so all six plated holes bond GND to the chassis.)

## Limits of this evidence {#sec-limits}

- The load figures come from the other boards' designs, not from measurements. A heavier card changes the budgets in @tab-budget.
- The thermal and loop models use estimated parameters (thermal resistances, capacitor ESR and DC bias).
- No EMC, ESD or safety measurement exists. The input pi filter was designed to 7.2 dB under a strict conducted-emission yardstick, by calculation only [C, schematic page 3 note].
- The 5 V output ripple is a hand calculation, about 5–8 mV peak to peak (L2 ripple current 2.09 A p-p at 24 V in, 1.54 A p-p at 12 V; 4 × 47 µF with 105–158 µF effective at 5 V; switching spikes not modelled) [C]; the whole-board loss at busy load is 2.43 W at 12 V and 2.82 W at 24 V [E, PWR-SIM-011]. Both are measured in stage 2 of INC-PWR-TP.
- An AI model reviewed the drafts of this documentation for gaps and wording. It did not supply any number.

## Annex A: Evidence register {-}

Table: Evidence IDs and files (paths relative to `power-supply-v2/` in the design repository unless stated) {#tab-register}

| ID | Content | File |
|---|---|---|
| PWR-CALC-001 | 305 rule checks on drawn values | `schematic/test_schematic.py` → `schematic/test_results.json` |
| PWR-CALC-002 | Copper current capacity | `verification_20261206/current_cut.py`, `current_cut_0p05.txt`, `via_groups.py` |
| PWR-CALC-003 | Input FET SOA | `verification_20261206/soa/SOA_Q3Q5_2026-12-06.md` |
| PWR-CALC-004 | Bus trip timing | `verification_20261206/trip_time_rerun.py`, `trip_time_rerun.json` |
| PWR-CALC-005 | Bus peak and duration | `verification_20261206/bus_peak_duration.py`, `bus_peak_duration.json` |
| PWR-CALC-006 | Stock check | `bom/stock_check_final4.py`, `bom/stock_check_final4.json` |
| PWR-CALC-007 | Copper voltage drop | `verification_20261206/ir_drop.py`, `ir_drop_result.json` |
| PWR-CHK-001…011 | File checks of @tab-filechecks | `verification_20261206/VERIFICATION_REPORT_2026-12-06.md` and the logs it names |
| PWR-SIM-001 | Sync, 12 V loop, Middlebrook | `validation/v2_sync_checks.py`; re-run `validation/rerun_20261206c/summary.txt` |
| PWR-SIM-002 | 5 V loop | `validation/v2_loop5_slots.py`, `v2_loop5_p8usb.py`, `verification_20261206/loop5_16v_out_caps.py` |
| PWR-SIM-003 | 12 V loop | `validation/v2_loop12.py`, `v2_loop12_slots.py` |
| PWR-SIM-004 | Power-up and in-rush | `validation/validate_power_board.py` |
| PWR-SIM-006 | Start-up stagger and losses | `validation/validate_round5.py`, `validate_round7.py` |
| PWR-SIM-007 | 7-slot loads, ride-through, shorts, thermal network | `validation/v2_resim_20261021.py`, `SIM_RESULTS_2026-10-21.md` |
| PWR-SIM-008 | Logic and brown-out Monte Carlo | `validation/v2_logic_sim.py`, `v2_brownout.py`, `results_v2_brownout.json` |
| PWR-SIM-009 | Engineer review checks | `validation/v2_engineer_review.py` |
| PWR-SIM-011 | Board thermal model of v1.0.0-rc.1 (Thermal session, 6 Dec 2026; 132 cases from the final5 Gerbers) | `0-esp32/thermal/REPORT_power_board_rc1_thermal_2026-12-06.md`; data `0-esp32/thermal/board_rc1/results/cases_rc1.json`, `extras_rc1.json` |
| PWR-REV-001 | Independent review and part audit | `0-esp32-work/power-supply-v2-fanplan-2026-10-26/checks_20261205/INDEPENDENT_REVIEW_2026-12-06.md`, `PART_AUDIT_2026-12-06.md` |

## Annex B: The 305 rule checks {-}

The full table (number, result, check, value, limits, unit, note) is in `data/INC-PWR-AR_annexB_design_rule_checks.csv`, made from `test_results.json` of 6 Dec 2026, 18:08. All 305 pass.

Table: Groups of the rule checks {#tab-groups}

| Numbers | Group |
|---|---|
| 1–17 | 5 V converter, damper, input dV/dt, input cut-off, eFuse lock-out |
| 18–73 | Ports P1–P8: enable, limits, soft start, blanking, presence delay, start delays |
| 74–107 | Start-up, bus trip, bank, standby, button logic and timing, LED drive |
| 108–144 | Input stress, TVS, port parts, P8 jumper and drive spin-up |
| 145–216 | Five load scenarios: each port shorted with the others busy; busy and peak totals |
| 217–235 | Hub link: addresses, pull-ups, fuses, removed connectors |
| 236–264 | 12 V converter, sync stage, clocks |
| 265–276 | Port P9 |
| 277–287 | J4 pin map and contact currents, standby to the motherboard |
| 288–305 | Ride-through diode, enable pull-ups, sync parts, OVLO filter, clamps, supervisor, snubber |

## Colophon {-}

- **Document**: INC-PWR-AR revision 1.5, Preliminary.
- **Source**: `docs_oshwlab/src/INC-PWR-AR.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Power Board v1.0.0-rc.1 - Design Analysis and Verification Report* (INC-PWR-AR, revision 1.5). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements exist yet; values are calculated, simulated or from datasheets, as marked.
