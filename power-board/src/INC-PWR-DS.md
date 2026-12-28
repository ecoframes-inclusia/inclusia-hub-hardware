---
doc_id: INC-PWR-DS
title: "Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet"
subtitle: "Ratings, connectors, protections, thermal and mechanical data of the Inclusia Hub Power Board v1.0.0-rc.1"
doc_type: Board datasheet
board: "Power Board"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Power Board v1.0.0-rc.1 (order files final7, 7 Dec 2026)"
revision: "1.7"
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
  The Power Board is the only board of the Inclusia Hub that touches the mains adapter. It turns 12–24 V into a
  protected 5 V bus and a 12 V rail and switches them to nine ports. This is a pre-production design: every
  number here is calculated, simulated or taken from a datasheet. Nothing is measured yet.
keywords: [datasheet, Power Board, eFuse, buck converter, ride-through, open hardware, accessibility, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-06, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Power Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-07, status: Preliminary, change: "Order files final7; port clamps D28–D35 now B5819W SL (C8598)", by: Power Board design session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-09, status: Preliminary, change: "Thermal cross-check and heat-sink figures updated to the thermal report rev 1.1 (box CFD vents corrected for entry loss; enclosure Rev N as drawn): U1 design case 75.3 °C (71.0–94.7), five-sink set 75.3 → 73.7 °C; verdicts unchanged", by: Power Board design session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-10, status: Preliminary, change: "Adapter limit written down: at most 5 A per input, limited power source (inspector finding P-06)", by: Power Board design session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: Power board, PWR Power Board; files Power_Board_v1.0.0-rc.1_schematic_A3.pdf, power_board_v1.0.0-rc.1_20261206_final6.step, Power_board_v1.0.0-rc.1_STEP.zip); official titles; company name EcoFrames non-profit organisation; related documents at their current revisions. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: I²C pull-ups on the motherboard corrected from 2.2 kΩ to 1.3 kΩ (R304 and R305 of the motherboard)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README; port table: P4 supplies slot S3 (P4 Card, screen variant), P7 supplies the 8-inch screen panel; 3D model row: 18 positions in the model are not fitted; parts list as specified; new pictures of the board as the factory delivers it; wording of the release changed to rc1; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order events, promises and the dates of orders, checks, reviews and approvals removed; related documents at their new revisions. Technical text change: P8 supplies slot S6; power-on reset 0.17–0.39 s and the known limit of the over-voltage trip (limitation 9); corrected block diagram; the power button is on the lid; operating rule for slot S6 until gate G-PEAKS", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-PWR-AR, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.5"}
  - {id: INC-PWR-TP, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
  - {id: INC-PWR-BG, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Build and Ordering Note", rev: "1.6"}
  - {id: INC-PWR-PB, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Product Brief", rev: "1.4"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

> [!IMPORTANT] **Status: design frozen; under development; no measured values.** Values carry a source marker: [C] calculated, [E] estimated or simulated, [D] from a part datasheet, [T] target. There are no [M] measured values yet. Each marker names an evidence ID (for example PWR-CALC-001); Annex A lists them, and the analysis report INC-PWR-AR gives the details.

### Description

The Inclusia Hub is an open-source box for cinemas. It lets each person in the audience choose their own sound, audio description, subtitles or language on their own smartphone, earbuds or hearing aids. The Power Board is the one board in the box that is connected to the power adapter. It takes 12–24 V from one or two adapters, makes a regulated 5 V bus and a 12 V rail, and feeds every other board through nine protected ports. It keeps the box running through short power drops, switches the box on and off with the touch button on the lid, and reports its state to the hub processor over I²C. All outputs, the I²C link and a presence signal go to the motherboard through one 2 × 20 socket.

![The Power Board seen from above at an angle. A 40-pin black socket runs along the front edge. Two small vertical input connectors stand on the neighbouring left edge, next to the 8-pin button connector. In the middle, a band of eight identical port circuits; behind them the large 5 V inductor, the bank capacitors and the converter area.](figures/board_picture_hero.jpg)

Figure: v1.0.0-rc.1 as the factory delivers it, shown from its order files (December 2026). Part models from the EasyEDA Pro design; the round capacitors are drawn from their footprint sizes; part markings are generated, and not-fitted parts are left out. The fan, its standoffs and the heat sinks are fitted later and are not shown {#fig-hero}

### Features

- Two 12–24 V inputs with 7 A fuses, TVS diodes and LM74800 ideal-diode switches: the higher input supplies the board and neither input can feed the other.
- Input over-voltage cut-off at 30.1 V nominal [C, PWR-CALC-001 #14] and a controlled in-rush ramp of 6.7–15.6 ms [C, PWR-CALC-003].
- 5.00 V bus, 5 A continuous, from an LM61460 buck at 402.5 kHz with spread spectrum [C, PWR-CALC-001 #1, #6].
- 12.0 V rail, 1 A, from a TPS552872 buck-boost synchronised to the 5 V converter [C, PWR-CALC-001 #236, #238].
- Nine TPS259470A eFuse ports with set current limits, soft start, a shared 5.73 V over-voltage lock-out, staggered start-up, a kill line and a fault flag each [C, PWR-CALC-001].
- Bus over-voltage trip at 5.61 V that latches both inputs off within about 30–105 µs [C, PWR-CALC-004].
- Ride-through bank (3 × 470 µF): about 16 ms at 24 V, about 11 ms at busy load [E, PWR-SIM-007].
- Touch button on the lid, with RGB ring: on, off (2 s hold), fault and standby colours; auto-on after a power cut.
- I²C status and control (TCA6424A) and four TMP112 temperature sensors.
- 100 × 100 mm, 4 layers, all parts on the top side; open hardware under CERN-OHL-S-2.0.

### Roles in the box

Port P8 supplies slot S6.

Table: What each port supplies in the 7-slot box (port names from the schematic, 6 Dec 2026) {#tab-roles}

| Port | Rail | Supplies | Typical current limit |
|---|---|---|---|
| P1 | 5 V | Slot S0: P4 A hub processor, logic, Ethernet, hall control | 1.85 A [C, PWR-CALC-001 #19] |
| P2 | 5 V | Slot S1: audio input card | 1.01 A [C, PWR-CALC-001 #25] |
| P3 | 5 V | Slot S2: audio output card | 1.01 A [C, PWR-CALC-001 #31] |
| P4 | 5 V | Slot S3: P4 Card, screen variant | 1.01 A [C, PWR-CALC-001 #37] |
| P5 | 5 V | Slot S4: P4 Card, encoder variant | 1.01 A [C, PWR-CALC-001 #43] |
| P6 | 5 V | Slots S5 + S7: two S31 Cards | 1.85 A [C, PWR-CALC-001 #49] |
| P7 | 5 V | 8-inch screen panel | 2.22 A [C, PWR-CALC-001 #55] |
| P8 | 5 V | Slot S6 | 1.52 A [C, PWR-CALC-001 #61] |
| P9 | 12 V | 12 V to the cards (audio, fan) | 1.23 A [C, PWR-CALC-001 #265] |

### Block diagram

![Block diagram. Inputs J1 and J2 (12–24 V, fuse and TVS) go to two LM74800 ideal-diode switches, then to the protected rail VIN_PROT with its ride-through bank and pi filter. VIN_BUCK feeds the LM61460 5 V buck and the TPS552872 12 V buck-boost, which is synchronised to the buck. The 5 V bus feeds eight eFuses P1 to P8 and the 12 V rail feeds eFuse P9; all nine go to the J4 socket. Either input also feeds the LM2936 standby regulator, which powers the button and fault logic, the J3 lid button and the hub link (I/O expander and four temperature sensors, I²C through J4). Solid arrows show power flow, dashed lines control signals: the logic and the J3 lid button signal each other in both directions, the logic switches the inputs and the bank (RUN_OFF, RUN), and the hub link talks to J4 over I²C.](figures/block_diagram.svg)

Figure: Block diagram of the Power Board {#fig-block}

**Text version of @fig-block.** Power flows from J1 or J2 (each with a 7 A fuse and a TVS) through two LM74800 ideal-diode switches to VIN_PROT. VIN_PROT holds the switched ride-through bank and a second TVS (SMAJ28A), and a pi filter makes VIN_BUCK. VIN_BUCK feeds two converters: the LM61460 buck (+5V bus, 5 A) and the TPS552872 buck-boost (+12 V, 1 A), which a TLC555 one-shot synchronises to the buck. The +5V bus feeds eFuses P1–P8; the 12 V rail feeds eFuse P9; all ports go to the J4 socket. Separately, whichever input is live feeds the LM2936 standby regulator (5V_SB). 5V_SB powers the button and fault logic, the J3 lid button and the TLV803 supervisor. The logic drives RUN_OFF (input switches) and RUN (bank switch). The J3 lid button and the logic signal each other in both directions: the touch goes in, the ring colours come out. The hub link (TCA6424A and four TMP112 sensors) talks to the hub over I²C through J4. In the figure, solid arrows are power flow and dashed lines are control signals.

### Compatibility

Table: What this datasheet revision fits {#tab-compat}

| Item | Value |
|---|---|
| Board version | v1.0.0-rc.1 (silkscreen “POWER BOARD v1.0.0-rc.1”, back “INCLUSIA POWER BOARD v1.0.0-rc.1”) |
| Order files | `gerber_20261207_final7.zip`, `Inclusia_Power_Board_v1.0.0-rc.1_BOM.csv`, `cpl_20261207_final7.csv` |
| Motherboard interface | 2 × 20 pin map of `pcb/MB_CONNECTOR.md`, confirmed by the motherboard design |
| Firmware interface | Port-0 configuration 0xEF (see @sec-firmware) |
| Slot loads assumed | 7-slot box, slot standard v0.7 (motherboard estimates [E]) |

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors {#tab-conn}

| Ref | Part | Use |
|---|---|---|
| J1, J2 | Molex Micro-Fit 3.0, 2 pins, vertical (436500215, LCSC C293740) | Inputs 1 and 2, 12–24 V. Pin 1 +, pin 2 GND |
| J3 | JST PH 8 pins (B8B-PH-K-S, C157974) | Lid button Schurter CPS22 3-101-404: 1 5V_SB, 2 GND, 3 OUT1, 4 OUT2, 5 red, 6 green, 7 blue, 8 GND. LED inputs are active low |
| J4 | 2 × 20 female socket, 2.54 mm, 8.5 mm, gold (C5124634) | Motherboard socket, all outputs and signals (@tab-j4). Contacts rated 2.5 A each [D, BOOMELE listing] |

> [!WARNING] J4 has no latch and no keying. Mate and unmate it only with the box off. In the box, the Power Board and the motherboard sit on fixed standoffs, so the mounting holes set the mating position. Extra keying (a polarising plug or a guide) would belong on the motherboard side: an open question for the motherboard design.

### J4 motherboard socket {#sec-j4}

Pin 1 is at the 12 V end of the socket. Odd pins are row A, even pins row B.

Table: J4 pin map (verified against the netlist by PWR-CALC-001 #277) {#tab-j4}

| Pins | Signal |
|---|---|
| 1, 2 | GND |
| 3, 4 | +12 V port P9 |
| 5 | GND |
| 6 | SYNC_400K clock, 0/5 V |
| 7 | +5 V port P8 |
| 8 | GND |
| 9, 10, 11 | +5 V port P7 |
| 12 | GND |
| 13 | +5 V port P5 |
| 14 | GND |
| 15, 16, 17 | +5 V port P6 |
| 18 | GND |
| 19 | +5 V port P3 |
| 20 | GND |
| 21 | +5 V port P4 |
| 22 | GND |
| 23, 24, 25 | +5 V port P1 |
| 26 | GND |
| 27 | +5 V port P2 |
| 28 | GND |
| 29 | MB_PRES_N (motherboard ties it to GND) |
| 30 | GND |
| 31 | EXP_INT_N, open drain, 10 kΩ pull-up to 3V3_HUB |
| 32 | 5V_SB to the motherboard, about 20 mA maximum, through a Schottky diode |
| 33, 34 | GND |
| 35 | 3V3_HUB (from the hub) |
| 36 | GND |
| 37 | SDA (hub GPIO 7) |
| 38 | GND |
| 39 | SCL (hub GPIO 8) |
| 40 | GND |

Current per J4 contact at each eFuse's highest limit: 0.68–1.62 A against the 2.5 A rating; the highest is P8 on one pin, 65 % of the rating, reached only in an overload [C, PWR-CALC-001 #278–#286]. The I²C pull-ups (1.3 kΩ) are on the motherboard, not here.

### Test points

Table: Test pads (bare top-side pads, not assembled; measure to any mounting hole, which is GND) {#tab-tp}

| Pad | Net | Position (mm, bottom-left origin) | Use |
|---|---|---|---|
| TP2 / TP1 | VIN_A1 / VIN_A2 | (16.45, 91.24) / (9.80, 78.99) | Each input after its fuse |
| TP4 | +5V | (73.2, 72.95) | 5 V bus |
| TP6 / TP5 | VFB_TOP / +5V sense | (62.4, 62.55) / (58.4, 62.55) | Loop injection across R52 (49.9 Ω) |
| TP3 | VBANK | (73.2, 77.5) | Ride-through bank |
| TP9 | OVLO | (57.0, 25.6) | Shared eFuse lock-out node |
| TP8 | TRIP_SENSE | (42.6, 57.55) | Bus over-voltage trip node |
| TP7 | RUN | (66.4, 62.55) | Converter enable / box on |
| TP11 / TP10 | PG12 / VOUT12 | (9.97, 5.61) / (25.85, 2.15) | 12 V power-good and output |

Positions of TP1, TP2, TP10 and TP11 are from the rc1 layout (Power Board design session, 6 Dec 2026); the others are from `pcb/TEST_PLAN.md` and did not move in the fan re-layout.

### Indicators and controls

- Lid button ring (through J3): green = on, blue = standby, red = fault. A fault shows pure red (blue is switched off) [C, PWR-CALC-001 #106].
- Green LED per port: lit while the port is on.
- Power-up choice by resistor: R62 AUTO-ON fitted (the box starts when power is applied); fit R63 MANUAL instead to stay off until touched.

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded (stress beyond these can damage the board) {#tab-absmax}

| Parameter | Value | Source |
|---|---|---|
| Input voltage, continuous, either input | 30 V: inputs switch off at 29.0–31.5 V | [C, PWR-CALC-001 #14, #15] |
| Converter input pin (LM61460 VIN) | 42 V; reached only if the VIN_PROT TVS carries ≥ 6.08 A | [D] LM61460; [C, PWR-CALC-001 #115] |
| eFuse input pin (TPS259470A IN) | 28 V; the 5 V bus peaks at 10.44 V in the worst converter fault | [D] TPS25947; [C, PWR-CALC-005] |
| Reverse input voltage | Blocked by the LM74800 ideal diode; checked on the bench at 24 V (INC-PWR-TP stage 1) | [D] LM74800; [T] |
| Hot-plugging J4 | Not allowed | design rule |

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Min | Typ | Max | Source |
|---|---|---|---|---|
| Input voltage | 12 V | 24 V | 24 V | [T] design input range; a 24 V / 60 W adapter is recommended |
| 5 V bus load, continuous | 0 A | 4.0–4.5 A busy | 5 A | [T]; busy totals [E, PWR-CALC-001 #161–#216] |
| 5 V bus, short peaks | — | — | 6.55 A (converter's lowest current capability) | [C/D, PWR-CALC-001] |
| 12 V rail load | 0 A | 0.67–0.81 A busy | 1 A | [T]; [E, PWR-SIM-007] |
| Room around the box | — | 35 °C (design assumption: box air 50 °C, wall 53 °C, fan on; from the box simulation of 28 Oct 2026) | 40 °C (checked with the fan failed: box air 66 °C, wall 59 °C) | [E, PWR-SIM-011] |

### Characteristics by design

All values come from the drawn part values and their tolerances, or from simulation. None are measured.

Table: Main electrical characteristics {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| 5 V output setpoint | 5.000 V; 4.975–5.025 V with 0.1 % divider and reference tolerance | [C, PWR-CALC-001 #1] |
| 5 V converter starts / stops at input | 9.85 V / 7.10 V | [C, PWR-CALC-001 #7, #8] |
| 5 V converter switching frequency | 402.5 kHz, spread spectrum, forced PWM | [C, PWR-CALC-001 #6] |
| 5 V loop, worst case of 7-slot loads | phase margin 41.8–42.4°, gain margin 10.2–11.3 dB | [E, PWR-SIM-002] |
| 12 V output setpoint | 12.0 V; up to 12.34 V at the high tolerance corner | [C, PWR-CALC-001 #236, #237] |
| 12 V converter starts / stops at input | 9.73 V / 7.38 V | [C, PWR-CALC-001 #240, #241] |
| 12 V converter frequency | 395.3 kHz, locked to the 5 V converter when the sync is fitted | [C, PWR-CALC-001 #238] |
| 12 V loop | phase margin ≥ 68.9°, gain margin ≥ 13.3 dB over all corners | [E, PWR-SIM-001, PWR-SIM-003] |
| Input filter stability (Middlebrook), both converters at full load | 16.1 dB (≥ 6 dB required) | [E, PWR-SIM-001] |
| Ride-through, 24 V adapter | about 16 ms typical (13 ms end of life); 10.6–11.5 ms at busy load (8.7–9.4 ms end of life) | [E, PWR-SIM-007] |
| Ride-through, 12 V adapter | 1.2–2.1 ms | [E, PWR-SIM-007] |
| Bank charge | 0.13 A maximum, full in about 0.7 s | [C, schematic page 4] |
| Standby current (board only, box off) | 8–13 mA, plus up to 20 mA to the motherboard | [E, schematic page 9 note] |
| Power loss at 5 A out, 24 V in | about 2.7 W | [E, PWR-SIM-006] |
| Whole-board loss at busy load | 2.43 W at 12 V in, 2.82 W at 24 V in | [E, PWR-SIM-011] |
| 5 V output ripple | about 5–8 mV peak to peak (L2 ripple current 2.09 A p-p at 24 V in, 1.54 A p-p at 12 V; 4 × 47 µF with 105–158 µF effective at 5 V; switching spikes not modelled) | [C] Power Board design session, 6 Dec 2026; bench to confirm |

### Port characteristics

Table: eFuse ports (TPS259470A). Limits: datasheet ±15 % spread and 1 % resistor {#tab-ports}

| Port | RILM | Current limit, typical | Current limit, range | Start delay after RUN |
|---|---|---|---|---|
| P1 | 1.8 kΩ | 1.85 A | 1.59–2.15 A | 0 ms |
| P2–P5 | 3.3 kΩ | 1.01 A | 0.85–1.17 A | 16 / 35 / 75 / 160 ms |
| P6 | 1.8 kΩ | 1.85 A | 1.59–2.15 A | 350 ms |
| P7 | 1.5 kΩ | 2.22 A | 1.91–2.58 A | 7.5 ms |
| P8 | 2.2 kΩ | 1.52 A | 1.30–1.76 A | 0 ms |
| P9 (12 V) | 2.7 kΩ | 1.23 A | about 1.05–1.39 A | after +12 V is above 9.36 V |

Sources: typical limits and delays [C, PWR-CALC-001 #19–#73, #265]; ranges [C, `validation/SIM_RESULTS_2026-10-21.md` and PWR-CALC-001 #140, #144; P9 interpolated from the datasheet table, `pcb/MB_CONNECTOR.md`]. All 5 V ports: soft start 1.2 ms, overload blanking (ITIMER) 1.02–3.51 ms before limiting, auto-retry after thermal shutdown [D, TPS25947 §7.3.5.3]. A port turns on 73–193 ms after the motherboard grounds MB_PRES_N [C, PWR-CALC-001 #22, #23].

### Timing of the controls

- Hold the button: off after 1.93 s typical, 1.36–3.36 s worst case [C, PWR-CALC-001 #87–#89].
- Debounce 1 ms; power-on reset 0.17–0.39 s in all: 130–270 ms in the TLV803 supervisor [D], then 42–120 ms in the RC part [C, PWR-CALC-001 #84, #90, #91].
- Normal cold plug: the box is on after about 34.5 ms [E, PWR-SIM-008].

## Power {#sec-power}

### Rails

Table: Rails and nets {#tab-rails}

| Net | What it is |
|---|---|
| VIN_A1, VIN_A2 | Each adapter after its fuse |
| VIN_PROT | After the input switches; ride-through bank and TVS here |
| VIN_BUCK | Converter input, after the pi (π) filter |
| +5V | 5 V bus (converter output), feeds P1–P8 |
| +12V | 12 V rail after the ferrite, feeds P9 |
| 5V_SB | Standby 5 V, on whenever an adapter is connected |
| 3V3_HUB | 3.3 V from the hub (J4 pin 35), for the I²C side of the expander |
| PORT1–PORT9 | Port outputs to J4 |

### Power-up and power-down

1. An adapter is plugged in. 5V_SB comes up; the power-on reset runs (0.17–0.39 s; the over-voltage trip does not act during this time, see @sec-limitations); with AUTO-ON fitted, RUN is set.
2. The LM74800 switches ramp VIN_PROT slowly (6.7–15.6 ms) to limit the in-rush current [C, PWR-CALC-003].
3. The 5 V converter starts above 9.85 V; when PGOOD is high, the bank switch closes and the TLC555 sync starts.
4. The ports wait for MB_PRES_N and then start one after another over 0–0.4 s (@tab-ports).
5. Off (2 s hold, hub OFF_REQ or a fault): RUN clears, RUN_OFF opens both input switches, the bank switch opens, the converters stop.

### Protection {#sec-protect}

Table: Protections and their thresholds {#tab-prot}

| Fault | Protection | Threshold or behaviour | Source |
|---|---|---|---|
| Input over-voltage | LM74800 OV cut-off per input | 30.1 V nominal (29.0–31.5 V) | [C, PWR-CALC-001 #14] |
| Input surge | SMAJ36CA per input, SMAJ28A on VIN_PROT | FET VDS margin 41.9 V over the clamp | [C, PWR-CALC-001 #110] |
| Reverse polarity, back-feed | LM74800 ideal diode | No reverse current between inputs | [D] LM74800 |
| In-rush, start-up FET stress | dV/dt ramp, 22 nF | SOA margin 1.49–1.62× at the 24 V worst corner, 2.7–4.0× typical | [C, PWR-CALC-003] |
| 5 V converter failure (output high) | Bus trip 5.61 V → both inputs latched off | Latched off in about 30–105 µs; boards see at most 5.84 V. Not during the first 0.17–0.39 s after plug-in, see @sec-limitations | [C, PWR-CALC-004] |
| 5 V too high at the ports | Shared eFuse OVLO | Ports open at 5.73 V, close again below 5.13 V | [C, PWR-CALC-001 #16, #17] |
| Port overload or short | eFuse current limit, fault flag, auto-retry | @tab-ports | [C, PWR-CALC-001] |
| Negative swing at a port output after a short | B5819W SL Schottky clamp (C8598) on P1–P8 | about −1.1 to −1.3 V instead of −1.6 to −7.6 V | [E, PWR-REV-001 follow-up] |
| 12 V too high | P9 OVLO | 15.66 V | [C, PWR-CALC-001 #267] |
| Slow brown-out of the adapter | TLV803 supervisor resets the logic | All 180 simulated brown-outs end running, no false fault | [E, PWR-SIM-008] |
| Over-temperature | 4 × TMP112 alerts on THERM_N, read by the hub | Firmware thresholds | firmware |

## Thermal {#sec-thermal}

The board is mounted on the aluminium wall of the box with a gap pad, and a 92 mm fan (Noctua NF-A9x14 PWM) sits on four corner standoffs, blowing onto the board. Hand-fitted aluminium heat sinks are glued with electrically insulating thermal epoxy onto five parts: LCSC C4660 (6.8 × 12 × 6 mm) on the 5 V converter U1, on L4 and on U7; LCSC C4658 (11 × 7 × 5 mm) on the 12 V converter U24 and two side by side on L2 (owner decision, 7 Dec 2026; no Gerber change).

Table: Simulated temperatures, design case: busy load (4.43 A at 5 V, 0.45 A at 12 V), 24 V input, 35 °C room, fan on (box air 50 °C, wall 53 °C) {#tab-thermal}

| Part | Simulated, nominal (best–worst corner) | Limit | Source |
|---|---|---|---|
| U1 LM61460 junction, with heatsink | 77.8 °C (73.2–97.4 °C) | 125 °C target; shutdown ≥ 158 °C [D] | [E, PWR-SIM-011] |
| U1 LM61460 junction, without heatsink | 85.4 °C | 125 °C target | [E, PWR-SIM-011] |
| U24 TPS552872 junction | 62.1 °C | 125 °C | [E, PWR-SIM-011] |
| L2 5 V inductor / L4 12 V inductor | 59.5 °C / 61.3 °C | — | [E, PWR-SIM-011] |
| Hottest eFuse / U7 standby regulator | 55.5 °C / 60.9 °C | 125 °C | [E, PWR-SIM-011] |
| Bank capacitors (EMZS, 2000 h at 105 °C) | 52.4 °C: about 77,000 h life; at least 42,000 h in the worst operating corner | 24,000 h target (10 years) | [E, PWR-SIM-011] |

The board loses 2.82 W in the design case; about two thirds goes through the gap pad into the wall and the rest into the box air [E, PWR-SIM-011]. With the fan failed, U1 rises to 85.0 °C in a 35 °C room (box air 61 °C) and 90.4 °C in a 40 °C room (box air 66 °C); the bank life is then 59,000 h and 42,000 h. Over every operating case, U1 stays at or below 113.5 °C in the pessimistic corner and every other part at or below 77.8 °C. On a 12 V adapter U1 runs cooler (73.9 °C in the design case). The fan is worth about 5 K at U1 at equal box air; the U1 heat sink of the model 7.6 K at busy load and 12.5 K at 6 A. The 50 °C part-case target set on 26 Oct 2026 is not met, because the wall itself is at 53 °C: that is a question for the box, not a board change. The closed-box run at 5 A and then 6 A is a must-pass bench test (INC-PWR-TP, gate G-THERM).

The figures in this section were simulated with the earlier single heat sink on U1 (8.8 × 8.8 × 5 mm, LCSC C5250879). With the five-sink set the board model gives 1.6–2.2 K lower temperatures: in the design case with the box CFD of the enclosure as drawn (Rev N, vents with entry loss), U1 75.3 → 73.7 °C (range 69.7–92.2 °C), and in the worst operating corner 109.6 → 107.9 °C [E, thermal report rev 1.1; `board_rc1/results/heatsinks_rc1_r2.json`]. LCSC gives no thermal resistance for these sinks, so the gain is a model estimate. Every part passes without the extra sinks: they add margin, they are not a fix, and the published figures are kept as the conservative side.

## Mechanical {#sec-mechanical}

![Top view of the Power Board in the orientation of the board coordinates: the J4 socket runs along the bottom edge, with the board name, the EcoFrames logo, the open-hardware logo and “CERN-OHL-S-2.0” just above it. The inputs J1 and J2 are at the upper left edge and the button connector J3 lower on the left edge. The 5 V converter with its large square inductor and the bank capacitors fill the upper half; the eight port circuits form a band across the middle; the 12 V converter sits in the lower left corner.](figures/board_picture_top.jpg)

Figure: Top view, same orientation as the coordinates in the tables (origin at the bottom-left corner); shown from its order files (December 2026), with not-fitted parts left out {#fig-top}

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 100 × 100 mm, 1.6 mm FR-4, 4 layers (JLC04161H-7628: outer 1 oz, inner 0.5 oz) | Gerber outline; `pcb/LAYOUT_CHECKLIST.md` |
| Plated mounting holes, 2.7 mm (M2.5) | (4, 4), (37, 4), (96, 4), (4, 96), (49, 96), (96, 96); MH1–MH6 in this order. All six plated holes bond GND to the chassis (brass washer at MH6 = (96, 96) under the fan standoff; the other fan standoffs use nylon washers; owner decision) | final6 drill file; Power Board design session |
| Fan holes, non-plated 2.7 mm | (13.5, 13.5), (96, 13.5), (13.5, 96); the fourth fan corner uses (96, 96) | final6 drill file |
| Parts | All on the top side; 421 assembled parts; 993 vias covered by solder mask (plugged at JLC), all with a 0.3 mm hole | final7 BOM and drill file (drill unchanged since final6); VERIFICATION_REPORT |
| 3D model | STEP export of final6 (`Inclusia_Power_Board_v1.0.0-rc.1_STEP.zip`, 55.5 MB unzipped; holes not modelled). The model also shows 18 positions that are not fitted on this version: 7 parts and the 11 test pads | Power Board design session |

## Firmware interface {#sec-firmware}

Table: I²C devices on the hub bus (through J4, 3.3 V side) {#tab-i2c}

| Address | Part | Use |
|---|---|---|
| 0x23 | TCA6424A I/O expander | Faults, kill lines, PGOOD, button, adapters present, off request |
| 0x48 / 0x49 / 0x4A / 0x4B | TMP112A | Converter / eFuse row / bank / inside air temperature |

Expander ports:

- **Port 0** (all inputs except P0.4): P0.7 FLT1, P0.6 FLT2, P0.5 FLT3, P0.4 KILL9, P0.3 FLT9, P0.2 FLT6, P0.1 FLT7, P0.0 FLT8. Configuration value **0xEF**.
- **Port 1** (outputs): bit n switches off port P(8 − n): P1.7 = KILL1 … P1.0 = KILL8.
- **Port 2**: P2.0 PGOOD, P2.1 BTN_N, P2.2 IN1_N, P2.3 IN2_N, P2.4 OFF_REQ (the only output), P2.5 THERM_N, P2.6 FLT4, P2.7 FLT5.
- Write the output registers (all 0) before the configuration registers; then configuration port 0 = 0xEF, port 1 = 0x00, port 2 = 0xEF. Fault and status inputs are active low.

Source: `p4-hub-firmware-prompt.md` (corrected to 0xEF on 6 Dec 2026) and the schematic page 11. Older copies that say 0xE7 are wrong: 0xE7 hides FLT9.

## Compliance and environment {#sec-compliance}

- Lead-free assembly (LF-HASL finish) at JLCPCB; RoHS status per part is on the LCSC part pages.
- The board is a component of the Hub. EMC and safety tests are done on the complete box; a near-field pre-scan is planned (INC-PWR-TP stage 9).
- The adapters are assumed to be safety extra-low voltage (SELV) supplies with their own certification. This is an assumption of the design, not yet written into a requirement. Use one adapter of at most 5 A per input, a limited power source (LPS) to IEC 62368-1: the input fuses F1/F2 are 7 A and protect the board wiring, while the HALL barrel jack J605 is rated 5 A, so the adapter itself must stay at or below 5 A.

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is [C], [E], [D] or [T].
2. **5 V loop phase margin** is 41.8–42.4° in the worst simulated load case (USB drive on P8, card capacitance × 0.5) (load case from when P8 supplied a USB port; the slot S6 card is not simulated separately), below the common 45° guide. Accepted; the bench Bode test decides (fallback: change the fitted feed-forward capacitor C1 from 18 pF to 15 or 22 pF).
3. **Sync one-shot pulse** (0.90 µs by RC) is below the TLC555's 1 µs storage-time note. Bench gate; fallback: leave U8 unfitted and let the 12 V converter free-run at 395 kHz.
4. **Tight 5 V budgets.** The smallest margin in the 305 checks is 0.05 A: port P6 shorted while every other port is busy, with the Wi-Fi card, capped radio power and a USB drive (load case from when P8 supplied a USB port; the slot S6 card is not simulated separately), against the converter's 6.55 A [C, PWR-CALC-001 #209]. Operating rule: with the Wi-Fi card fitted, no full radio power while a card in slot S6 draws a high current, until gate G-PEAKS has given the measured value.
5. **L1 input vias**: 2 vias carry about 3.4 A at a 20 °C rise against a 3.47 A design maximum by the conservative IPC-2221 rule; the thermal model gives under 1 K local rise [E, PWR-SIM-011]. Infrared-camera check on the bench for the neck trace.
6. **No clamp on P9** (12 V): no free spot on the top side. A bench test checks the negative swing on a far-end short (INC-PWR-TP, gate G-P9NEG); if it fails, the fallback is a clamp on the motherboard side.
7. **Hot-plugging J4 is not allowed.**
8. **Ripple and losses are not measured yet:** the 5 V ripple and the board losses above are calculations and simulations; stage 2 of INC-PWR-TP measures them.
9. **Known limit of v1.0.0-rc.1.** The 5 V over-voltage trip does not act during the first 0.17 to 0.39 s after plug-in [C]. Unplugging the adapter clears a trip. If the 5 V converter has failed, plugging in again at 24 V can put more than 16 V on the 5 V bus for up to about 1.5 s [E]. After a trip (red light) do not plug the adapter in again: check the 5 V converter first. The next revision will let the trip act during the reset too.

## Abbreviations {#sec-abbr}

DRC design-rule check · ERC electrical rule check · eFuse electronic fuse (a switch with a current limit) · ESD electrostatic discharge · ESR equivalent series resistance · FET field-effect transistor · LF-HASL lead-free hot-air solder levelling · OVLO over-voltage lock-out · PCBA assembled printed circuit board · PGOOD power good · PWM pulse-width modulation · SOA safe operating area · SELV safety extra-low voltage · TVS transient voltage suppressor (surge diode) · VDS drain-source voltage.

## Related documents and resources {#sec-related}

- INC-PWR-AR: every check, simulation and decision behind these numbers.
- INC-PWR-TP: bring-up stages, bench gates and the blank measurement log.
- INC-PWR-BG: order files, hand-fitted parts, checks on arrival.
- Schematic print set: `Inclusia_Power_Board_v1.0.0-rc.1_SCH.pdf`.

## Annex A: Value sources {-}

Table: Evidence IDs used in this datasheet (full register in INC-PWR-AR) {#tab-sources}

| ID | What | File (in the design repository) |
|---|---|---|
| PWR-CALC-001 | 305 automated design-rule checks on the drawn values, 305/305 pass | `schematic/test_schematic.py` → `schematic/test_results.json` (#n = check number) |
| PWR-CALC-003 | Input FET start-up SOA (TI FET-INRUSH-SOA-CALC method) | `verification_20261206/soa/SOA_Q3Q5_2026-12-06.md` |
| PWR-CALC-004 | Bus trip timing | `verification_20261206/trip_time_rerun.py`, `.json` |
| PWR-CALC-005 | 5 V bus peak in a converter fault | `verification_20261206/bus_peak_duration.py`, `.json` |
| PWR-SIM-001 | Sync, 12 V loop, Middlebrook | `validation/v2_sync_checks.py` (re-run `validation/rerun_20261206c`) |
| PWR-SIM-002 | 5 V loop with the slot loads and the 16 V output capacitors | `validation/v2_loop5_slots.py`, `v2_loop5_p8usb.py`, `verification_20261206/loop5_16v_out_caps.py` |
| PWR-SIM-003 | 12 V loop | `validation/v2_loop12.py`, `v2_loop12_slots.py` |
| PWR-SIM-006 | Start-up stagger, losses | `validation/validate_round5.py` |
| PWR-SIM-007 | 7-slot loads: ride-through, shorts | `validation/v2_resim_20261021.py`, `SIM_RESULTS_2026-10-21.md` |
| PWR-SIM-008 | Logic and brown-out Monte Carlo | `validation/v2_logic_sim.py`, `v2_brownout.py`, `results_v2_brownout.json` |
| PWR-SIM-011 | Board thermal model of v1.0.0-rc.1 (Thermal session, 6 Dec 2026; 132 cases from the final5 Gerbers) | `0-esp32/thermal/REPORT_power_board_rc1_thermal_2026-12-06.md`; data `0-esp32/thermal/board_rc1/results/cases_rc1.json`, `extras_rc1.json` |
| PWR-REV-001 | Independent adversarial review and follow-ups | `checks_20261205/INDEPENDENT_REVIEW_2026-12-06.md`; `verification_20261206/VERIFICATION_REPORT_2026-12-06.md` |

## Colophon {-}

- **Document**: INC-PWR-DS revision 1.7, Preliminary.
- **Source**: `docs_oshwlab/src/INC-PWR-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet* (INC-PWR-DS, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements exist yet; values are calculated, simulated or from datasheets, as marked.
