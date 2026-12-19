---
doc_id: INC-MB-TP
title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages, pass limits traced to their source, bench gates and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
board: "Motherboard"
board_version: "v1.0.0-rc.1"
applies_to: "Motherboard v1.0.0-rc.1 (design state SL8D, import package SL8D_R6, imported into the original project 19 Dec 2026)"
revision: "1.4"
status: Preliminary
date: 2026-12-19
lang: en-GB
language_name: English
authors: ["Motherboard documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (bench bring-up guide, draft 2, and review rulings of 18 Dec 2026, quoted here)"]
approver: "Kyriakos Liarakos (approved 2026-12-19)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Motherboard v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  How to power and test the first Motherboards, one step at a time: unpowered checks, first power without the
  processor module, fitting the module, flashing over the USB-C service port, the on-board interfaces, the HALL
  Board, the cards one at a time, and the bench gates that settle what the design files could not. Every expected
  value is a prediction with its source; nothing is measured yet.
keywords: [test plan, bring-up, bench test, Motherboard, ESP32-P4, TDM, I2C, Ethernet, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-19, status: Preliminary, change: "First issue", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-19, status: Preliminary, change: "No live card insertion (design-team decision); slot lines RESET_N, BOOT_N and AUX1 low while a slot is off, with a test limit; default jumper fitting; related documents updated", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-19, status: Preliminary, change: "Design state SL8D (package SL8D_R6); no test row changes, because the SL8D part changes keep the same functions and nets; design imported into the original project; related documents updated", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-19, status: Preliminary, change: "Release set of 19 Dec 2026: related revisions updated; no technical change", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-19, status: Preliminary, change: "Release revision: public source location set (OSHWLab project of the Inclusia Hub, board Motherboard v1.0.0-rc.1); approved for publication by the project lead on 2026-12-19", by: Motherboard documentation session, ecn: "–"}
related:
  - {id: INC-MB-DS, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Datasheet (evidence IDs in its Annex A)", rev: "1.4"}
  - {id: INC-MB-BG, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
  - {id: INC-MB-AR, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.4"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **No measurements exist yet.** Every “expected” value in this plan is a prediction: [C] calculated, [E] estimated, [D] datasheet or design document, or [T] target. Evidence IDs (for example MB-BENCH-001) are listed in Annex A of INC-MB-DS. Results go into a separate test report (INC-MB-TR-001), never into this plan.

### Scope and objectives

This plan covers the first assembled Motherboards of v1.0.0-rc.1 (JLCPCB Standard assembly, 629 parts placed; the processor module U201 and the seven key pins fitted by hand, INC-MB-BG). It answers three questions:

1. Is each board safe to power, and do its rails come up right (stages 0–2)?
2. Does each board work as designed: flashing, interfaces, HALL Board, cards (stages 3–7)?
3. Do the bench gates settle the points the design files could not (@sec-tp-gates), so the design can be called v1.0.0?

This plan takes the Motherboard part of the inspector's bench bring-up guide, draft 2 (16 Dec 2026, MB-BENCH-001), corrects its lines that are older than the design state SL8B (and so older than SL8D) (@sec-tp-diffs), and adds the bench checks asked for by the design reviews of 17–18 Dec 2026.

### Order of work in the box

Power Board first (INC-PWR-TP), then the Motherboard on the Power Board, then flashing, then the HALL Board, then the cards one at a time [D, MB-BENCH-001]. Stages 0–6 can run on the bench with the Motherboard plugged into the Power Board; stage 7 is done when the boards go into the case, before any power in the case.

The Motherboard firmware does not exist yet. Without it, the board powers up and can be flashed, but every slot stays off by design. Stages 4–6 and the gates need a test firmware that follows the firmware notes (MB-FWN-001) [D, MB-BENCH-001].

### Rules for every stage

- Work through the stages in order. A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on [D, MB-BENCH-001].
- Use a current-limited bench supply for every first power-up.
- Record the board serial number, date, room temperature, supply voltage and current at each step, every voltage, and anything warm or odd [D, MB-BENCH-001].

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supply | 0–30 V with a current limit, for the Power Board input |
| Meters | Digital multimeter with a low-ohm range; a 10 MΩ input meter for the CHIP_PU gate |
| Scope | 200 MHz or more, 10:1 probe with a short ground spring |
| Load | Electronic load or power resistors for the slot current calibration (0.2–0.6 A at 5 V) |
| Laptop | USB-C cable, ESP-IDF tools; run it on battery or through a USB isolator for audio work |
| microSD | Two cards, one branded, one cheap (gate G-SD) |
| Temperature | Infrared camera or thermocouples |
| Drawing | An assembly drawing of the top side with all part names (the silkscreen has some stacked names) [D, MB-CHK-009] |
| Boards | A Power Board that passed INC-PWR-TP; a HALL Board that passed INC-HALL-TP stages 0–2; one card of each type for stage 6 |

There are no test points on the main rails. Measure the rails at capacitor pads: P1_MB at C119, VMOD at C109 or C110, V3V3 at C115 or C116, and the slot supplies at the 13 probe pads (INC-MB-DS) [D, MB-NET-001, MB-CHK-004].

## Safety during tests {#sec-tp-safety}

- Every voltage on the Motherboard is 12 V or less. The hazards are a short, a connector plugged in one row off, and hot parts.
- **Never plug or unplug the Motherboard on the Power Board (J101) with power on.** The connector has no key: one column off puts 12 V or 5 V on a signal pin. Check both ends by eye [D, MB-BENCH-001].
- **Cards are cold-plug only.** Never plug or pull a card with its slot powered, and check the card's pin 1 against the “1” mark [D, MB-CHK-004, MB-BENCH-001].
- **v1.0 supports no live card insertion.** Fit and remove cards only with the box off and the power plug out. The firmware guards (presence check, the turned-card signature on INT_N, the 300 ms wait for each card found, the last line check before slot 5 V) protect a start-up with cards fitted; they are not a hot-plug feature [D, MB-DEC-001].
- **HALL Board:** turned by 180° it still plugs in and shorts the 12 V port to ground. Start all four standoff screws before any power [D, MB-BENCH-001].
- The Power Board's bank capacitors stay charged for minutes (about 12 minutes to 1 %) [C]. Measure its TP3 before touching, discharge through 100 Ω–1 kΩ, and plug the Motherboard only with TP3 below 1 V [D, MB-BENCH-001].
- Never hard-short port P9 (12 V) [D, MB-BENCH-001].
- Do not plug anything into J405 while the current HALL Board is fitted [D, MB-NEXT-001].
- ESD: wrist strap and grounded mat. No ESD test before the case-bonding check of stage 7 has passed [D, MB-BENCH-001].

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks

The board arrives without U201 (INC-MB-BG, checks on arrival). Do these checks before the module is fitted.

1. **Look.** Bottom silkscreen “INCLUSIA HUB MOTHERBOARD v1.0.0-rc.1”. Polarity of the diodes, transistors, ICs and connectors against the polarity annex of INC-MB-BG. No solder bridges at the fine-pitch parts. U201 lands clean, with no solder. Seven key pins in hole 9 of the slot sockets, none in J801 [D, MB-PKG-001].
2. **Resistances** (@tab-s0), with the meter on the ohm range, board alone.

Table: Stage 0 resistance checks (MB-NET-001, MB-BENCH-001) {#tab-s0}

| Between | Expect | Source |
|---|---|---|
| P1_MB, every PORT pin of J101, every slot 5 V, 12 V and 3.3 V pin, and GND | above 1 kΩ each | [D, MB-BENCH-001] |
| VMOD and GND; V3V3 and GND (both polarities) | at least 100 Ω | [D, MB-BENCH-001] |
| Any J101 ground pin and GND | below 1 Ω | [D, MB-NET-001] |
| J403 shell and GND | about 1 MΩ (R901) | [C, MB-NET-001] |
| J501 shield and J403 shell; MH15 ring and J403 shell | below 1 Ω (same chassis island) | [C, MB-PKG-001] |
| MH4 ring and GND | about 1 MΩ (R904) | [C, MB-NET-001] |
| Any other mounting-hole ring and GND | open (above 10 MΩ) | [C, MB-PKG-001] |
| Near 0 Ω between a chassis part and GND | means R951 or R954 fitted, or a short: stop | [C] |

### Stage 1: first power, without the processor module

The guide's advice for a module fitted after delivery: check the rails first, then fit the module and repeat [D, MB-BENCH-001, MB-CHK-004].

1. Power Board off, TP3 below 1 V. Plug the Motherboard into the Power Board; no free pin on either side [D, MB-BENCH-001].
2. Bench supply 12 V, current limit 1 A, into the Power Board.

Table: Stage 1 (Power Board on, no module) {#tab-s1}

| Quantity | Expect | Limit | Source |
|---|---|---|---|
| Bench supply current | below the stage 2 value | switch off above 0.5 A | [D, MB-BENCH-001] |
| P1_MB at C119 | 5 V | record | [D] |
| VMOD at C109 or C110 | 3.39 V | 3.352–3.431 V | [C, MB-BENCH-001; INC-MB-DS] |
| V3V3 at C115 or C116 | 3.33 V | 3.24–3.42 V | [C, MB-BENCH-001] |
| 3V3_HUB at J101 pin 5 | about VMOD (through 100 Ω) | record | [D, MB-BENCH-001] |
| 5V_SB_MB at J101 pin 10 | 4.5–4.85 V (from the Power Board) | 4.5–4.85 V | [D, MB-BENCH-001] |
| Every slot 5 V, 12 V and 3.3 V (probe pads; S3 5 V at R1305) | about 0 V (slots off) | below 0.2 V | [D, MB-BENCH-001] |
| Fan on J703 (if fitted) | full speed (no firmware yet) | runs | [D, MB-BENCH-001] |
| Any part warm to the touch | none | none | – |

If VMOD or V3V3 is out of range: stop; do not fit the module [D, MB-BENCH-001].

### Stage 2: fit the processor module, power again

1. Box off, Motherboard unplugged. Fit U201 by the four steps of INC-MB-BG (white dot to the “PIN 1 / WHITE DOT” mark, beep test, Kapton tape, loupe check). The module is soldered once only [D, MB-PKG-001, MB-BENCH-001].
2. Repeat stage 1, then the rows of @tab-s2.

Table: Stage 2 (blank module fitted) {#tab-s2}

| Quantity | Expect | Limit | Source |
|---|---|---|---|
| Bench supply current at 12 V | 0.1–0.25 A | switch off above 0.5 A | [E, MB-BENCH-001] |
| P1 current (port P1) | – | below 0.25 A at 5 V | [D, MB-BENCH-001] |
| VMOD, V3V3 | as stage 1 | as stage 1 | – |
| CHIP_PU at R109 / C118, 10 MΩ meter | close to VMOD | at least 3.0 V (gate G-CHIPPU repeats it hot) | [D, MB-CHK-004] |
| SPI_CS1_N_P4 idle, at the R336 pad on the U201 side | about VMOD (10 kΩ pull-up) | near 0 V or a middle level: stop | [D, MB-BENCH-001] |

### Stage 3: USB service port and flashing

1. Box powered (the laptop's 5 V feeds only the USB hub). USB-C cable from the laptop to J403 [D, MB-BENCH-001].
2. The laptop must show three devices: the USB hub (U408), a CH342F serial port (the processor's console) and the Espressif USB serial/JTAG device [D, MB-BENCH-001].
3. A blank module starts in download mode by itself; flash the test firmware with `idf.py flash`, no buttons [D, MB-BENCH-001].
4. Recovery: hold BOOT (SW201), tap RESET (SW101), release BOOT [D, MB-BENCH-001].
5. Boot from flash twice: once with the Ethernet switch held in reset and once with it running (the GPIO35 strap is shared with the BOOT button and RMII) [D, MB-CHK-004].
6. Flash once more over the high-speed path: this checks the service-port pair [D, MB-BENCH-001].

Table: Stage 3 {#tab-s3}

| Check | Pass | Source |
|---|---|---|
| Laptop sees hub, CH342F port, Espressif USB serial/JTAG | all three | [D, MB-BENCH-001] |
| Flash and boot | firmware starts, console output on the CH342F port | [D, MB-BENCH-001] |
| Boot with the Ethernet switch in reset / running | starts from flash both times | [D, MB-CHK-004] |
| Hub crystal Y402 | 12 MHz within ± 500 ppm | [D, MB-CHK-004] |
| SVC_3V3 after unplugging the laptop | below 0.5 V; above: note it for the next revision (100 kΩ bleed) | [D, MB-CHK-004] |

If the laptop sees only the hub: box off and check U201. If it sees the console port but no Espressif device: BOOT + RESET [D, MB-BENCH-001].

### Stage 4: interfaces on the board (test firmware)

Both I²C buses at 100 kHz; all slots stay off [D, MB-BENCH-001]. The multiplexers start with every channel off, so branch devices answer only after their channel is opened.

Table: Stage 4 (MB-NET-001, INC-MB-DS) {#tab-s4}

| Check | Pass | Source |
|---|---|---|
| Main bus scan, HALL Board not fitted | 0x20, 0x21, 0x22, 0x24, 0x25, 0x26, 0x27 (slot expanders), 0x23 (Power Board), 0x40, 0x41, 0x42 (monitors), 0x5F (Ethernet switch, if it answers in this mode: record) | [D, MB-NET-001; OPEN 0x5F] |
| Second bus scan | 0x70, 0x71 | [D, MB-NET-001] |
| Behind U301 channel 7 | 0x20, 0x21, 0x40, 0x41, 0x42, 0x48, 0x49, 0x4A, 0x4C | [D, MB-NET-001] |
| Monitors | P1 current (U307), VMOD, V3V3 and port P9 voltages (U308) read sensible values | record |
| Temperature sensors | U309–U311 and the EMC2101 remote diode read room temperature | record |
| Fan | follows the firmware setting (POLARITY = 1, ALT_TCH = 1); tachometer reads | [D, MB-FWN-001] |
| Ethernet | 100 Mbit/s link on the RJ45 (port 1) and on J502 (port 2) | [D, MB-CHK-004] |
| microSD | card detect reads; a card mounts | [D, MB-BENCH-001] |
| Sensor plug J301 | supply on (U313 pin 20); a sensor answers on U312 channel 0; fault flag high | [D, MB-FWN-001] |
| Front panel J801 (panel fitted) | buttons, knob and lights work through U1204 / U1304 | record |

### Stage 5: HALL Board

Box off. Fit the HALL Board on its four standoffs (all four screws started), then power [D, MB-BENCH-001].

Table: Stage 5 {#tab-s5}

| Check | Pass | Source |
|---|---|---|
| I²C 0x76 and 0x4D on the main bus | answer | [D, MB-BENCH-001] |
| HALL present (U1104, HALL_PRES_N) | reads low | [D, MB-BENCH-001] |
| HALL Board's own stages 3–7 | INC-HALL-TP | – |

### Stage 6: cards, one at a time

The test firmware must follow the card rules of the firmware notes before any card is fitted [D, MB-FWN-001]:

- Card present (PRES_N low, after 300 ms) → turned-card guard: with the slot off, INT_N must read high; low means “card turned round or faulty”, and the slot stays off.
- Slot 5 V on → power good within about 5 ms, or the slot goes off with no automatic retry.
- Read the ID memory (0x50) through the slot's branch → only then CARD_DIS low → 12 V last, and only if the card asks and the jumper is fitted.
- Without a valid ID, CARD_DIS and 12 V stay off, even if the operator confirms.
- RESET_N, BOOT_N and AUX1 are outputs, driven low through the 100 Ω network RN1k05, while a slot is off or empty. “Released” means input (high impedance); the Motherboard never drives these lines high [D, MB-FWN-001, MB-DEC-001].
- Slot switch-on order: RESET_N, BOOT_N, AUX1 low; read INT_N while they are still low (turned-card check); slot on; power good; release BOOT_N and AUX1; then release RESET_N.
- Slot 5 V one slot at a time, at least 50 ms apart; no slot 12 V in the first 2 s.

Table: Stage 6 (per card) {#tab-s6}

| Check | Pass | Source |
|---|---|---|
| Each empty slot, slot 5 V off, test firmware running: RESET_N, BOOT_N, AUX1 at the socket (pins 11, 13, 37) | each at most 0.4 V to GND | [C, MB-FWN-001: TCA9535 output low at low current] |
| Turned-card test first: an Audio IN or Audio OUT card turned in S1, slot off; read PRES_N and INT_N | the firmware refuses the card and the slot stays off | [D, MB-CHK-007] |
| Card in its planned slot: present, power good, ID read, signals enabled | each step in order, message shown | [D, MB-FWN-001] |
| Slot 5 V current | within the port limit: S1–S4 0.85–1.17 A each; S5 + S7 together 1.59–2.15 A; S6 1.30–1.76 A; at most 0.35 A before the ID is read | [C, MB-BENCH-001; port map MB-NET-001] |
| Slot 3.3 V | XC6206 slots 3.3 V ± 2 % at the card's load (at most 50 mA by rule) | [D, MB-DS-003, MB-ON-001] |
| 12 V (S1, S2, S4, S6, jumper fitted) | on only after the ID allows it; port P9 total within its budget | [D, MB-FWN-001] |
| Audio cards in S1 and S4 running | no clicks, steady sample-rate counter | [D, MB-BENCH-001] |

### Stage 7: in the case (no power until it passes)

Screw the Motherboard in with all case screws (go by position, not by hole number; at (176, 4) a head of at most 4.5 mm and no washer) [D, MB-BENCH-001, MB-ON-001].

Table: Stage 7 case bonding (MB-BENCH-001) {#tab-s7}

| Between | Expect | Source |
|---|---|---|
| Case floor and every metal part, the J403 shell, the J501 shield, the MH4 ring | below 1 Ω each (below 0.1 Ω normal); a wiggle test stays below 1 Ω | [D, MB-BENCH-001] |
| Case floor and Motherboard GND, Power Board not plugged, antenna cables unplugged | about 0.5 MΩ (R901 ∥ R904), not below 1 Ω | [C, MB-BENCH-001] |
| Case floor and Motherboard GND, finished box (J101 plugged) | below 1 Ω (the one intended tie, at the Power Board) | [D, MB-BENCH-001] |
| R951, R954 and the card shield links | not fitted (by eye) | [D, MB-BENCH-001] |

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not (INC-MB-AR, planned). Each has a fallback.

Table: Bench gates {#tab-gates}

| Gate | Set-up | Pass | Fallback |
|---|---|---|---|
| G-TDMA (E6) | TDM A bit clock at 12.288 MHz; probe U1705, U1505, U1405 pin 2 (GND at pin 10), then the buffer output U1705 pin 18 | At U1705 pin 18: exactly one clean edge per clock edge (this decides). At the inputs: a short flat step is allowed, but no dip back and no level sitting between 1.2 and 1.8 V. At U1105 pin 2 ringing stays above 2.0 V high and below 0.8 V low; overshoot up to about 4.6 V is fine [D/E, MB-BENCH-001] | Firmware pin drive strength (the starting level is OPEN) [D, MB-FWN-001] |
| G-SPI6 (E6 step 6) | Slot 6 SPI clock: U1606 pin 11, then pin 9 | Pin 9: one clean edge per clock edge (this decides). Pin 11: short spikes (about +4.8 / −1.4 V [E]) but no dip back through 0.8–2.0 V | Firmware drive strength |
| G-CS (E7a) | SPI transfers to slot 4; probe R333 pad 2 | CS below 0.8 V and steady before the first clock edge; ringing within −0.3 V to VMOD + 0.3 V; processor in reset: CS above 2.0 V [D, MB-BENCH-001] | Firmware timing |
| G-HOLD | TDM data in from slot 6 (shortest path) | no data errors; hold time 7.3 ns calculated [C, MB-FWN-001] | Processor input delay setting `rx_sd_in_dm` |
| G-SYNC | 400 kHz sync at the gate outputs U1119 pin 4, U1419 pin 4, U1619 pin 4 | one clean edge per period (slow edge expected) [E, MB-CHK-005] | Design team |
| G-ETH (E7b) | 10 min full-speed traffic both ways on each port | error counters 0, link never drops; RMII clock 50 MHz ± 50 ppm (do not probe the crystal) [D, MB-BENCH-001] | Design team |
| G-CAL (E7c) | 5 V load on pins 2 + 4 of each slot, meter in series, at 0.2 A and 0.6 A | The measured factor replaces the calculated one (0.850 S1, 0.913 S2, 0.946 S3, 0.839 S4, 0.975 S5, 0.983 S6, 0.989 S7 [C]); check at 0.4 A within ± 3 %; never apply both factors [D, MB-BENCH-001] | – (calibration) |
| G-KSZ (E7d) | Ripple on KSZ_AVDD33 across C510, 20 MHz bandwidth, with traffic | at most 50 mV peak to peak; level 3.13–3.47 V [E, MB-BENCH-001] | Design team |
| G-PTC (E7e) | F801: closed box, full front-panel load, warm | both solder fillets clean (first board); at most 60 °C [D/E, MB-BENCH-001] | Design team |
| G-I2C (E7f) | Main bus with the Power Board, HALL Board and all cards; probe U304 pins 6/7 and J610 pins 11/9 | Combined pull-up at least 1.0 kΩ per line (check before power). Rise 30–70 % at most 300 ns: 400 kHz allowed; at most 1000 ns: 100 kHz only. Low level at most 0.4 V; no ringing back through 1.0 V or 2.3 V. Never lower R304/R305 below 1.3 kΩ [D, MB-BENCH-001] | Stay at 100 kHz |
| G-SD (E7g step 1) | microSD at 50 MHz, 10 × 1 GB compare, branded and cheap card (one round, because SD_D2 runs 1.3 mm from a converter switch node) | 0 compare or CRC errors; spikes below 0.8 V low and above 2.1 V high [D, MB-BENCH-001, MB-CHK-003] | 20 MHz |
| G-CHIPPU | Box hot; CHIP_PU with a 10 MΩ meter | at least 3.0 V [D, MB-CHK-004] | Design team (do not just lower R109) |
| G-XTAL | Cold and warm starts, 10 each | Ethernet and USB come up every time (Y501, Y402) [D, MB-CHK-003] | Design team |

### Review checks (planned)

Table: Review checks from the design reviews {#tab-review}

| ID | Test | Pass |
|---|---|---|
| R-EDGE | After JLCPCB's assembly: the board edges where the rails were broken off | no stub at J101, J702, J403 or J501; the USB-C plug and RJ45 plug seat fully |
| R-U201 | After fitting U201: loupe check between R250 and module hole 3, and around R255, R248, U220 | no bridge, no moved or tombstoned part |
| R-J405 | With the HALL Board fitted | nothing plugged into J405 |

## Record per board and pass decision {#sec-tp-record}

A board passes when every row of stages 0–7 is inside its limit; rows marked “record” are kept for the test report and do not decide a pass. Gates are recorded per design, on at least one board. Keep scope screenshots for every G-TDMA, G-SPI6, G-CS, G-SYNC and G-I2C capture. Name raw files `MB-<serial>-<stage or gate>-<date>`.

## Differences from the bench bring-up guide {#sec-tp-diffs}

Table: Corrections against the inspector's bench bring-up guide, draft 2 of 16 Dec 2026 (part B, C and E, the Motherboard) {#tab-diffs}

| Item in the guide | Value used here | Why |
|---|---|---|
| B0: who fits U201 is OPEN | The owner fits it after delivery; stage 1 runs without it, stage 2 with it | INC-MB-BG; design files have no paste on its lands [D, MB-PKG-001] |
| B0: 12 V jumpers JP1101 … JP1701; later only S1 and S2 get one | Only JP1101, JP1201, JP1401, JP1601 exist (12 V on S1, S2, S4, S6); JP1101 and JP1201 get a cap by default, JP1401 and JP1601 stay open | [D, MB-NET-001, MB-DEC-001]; INC-MB-BG |
| B1: GND to CHASSIS about 0.5 MΩ (R901 ∥ R904) on the bare board | On the bare board the two chassis islands are separate: J403 shell and MH4 ring each about 1 MΩ to GND, other rings open (@tab-s0). The 0.5 MΩ reading belongs to the case check (@tab-s7) | [C, MB-PKG-001] |
| B3: USB-A socket VBUS 0 V; C5: USB-A gets 5 V | Removed | USB-A socket removed on 14 Dec [D, MB-FWN-001] |
| C5: main-bus scan list with 0x38 and 0x40–0x43 | 0x38 and 0x43 removed (@tab-s4) | U410 and U305 removed [D, MB-FWN-001] |
| C5: “channel 8” of U301 | Channel 7 (the eighth channel, numbered from 0) | TCA9548A numbering |
| E0: port map (S5 + S6 + S7 on P6; S5 and S6 never together; P8 “USB-A”) | S5 + S7 on P6; S6 on P8 | [D, MB-NET-001, MB-FWN-001] |
| E6: chain description (R221, ends at U1105, no end part) | U220 drives the bus from three outputs through R221/R248/R255 10 Ω; end part R253 100 Ω + C223 270 pF; slot 6 through U224 and R249. The probe points are unchanged | [D, MB-NET-001] |
| E6: R221 10 Ω or 22 Ω, check the BOM | 10 Ω | [D, MB-PKG-001] |
| E7g: skip, because the SD_D3 fix was done | Run one round of step 1 | SD_D2 still 1.3 mm from the converter switch node [D, MB-CHK-003] |
| Slot lines RESET_N, BOOT_N, AUX1 while a slot is off | Outputs, low through 100 Ω; at most 0.4 V (@tab-s6). The turned-card report's “inputs” describes the released state and the card side | [D, MB-FWN-001, MB-DEC-001; MB-CHK-007] |
| Draft 1 text “not re-checked against the board” | This plan re-checks every Motherboard row against the SL8B netlist; the SL8D netlist differs only at U104 and U1311–U1711, which no row tests directly | [D, MB-NET-001] |

## Annex A: Blank measurement log {-}

Copy one log per board. Write the board serial number, date, room temperature and operator above the table. “Measured”, “Pass” and “Instrument / file” say “pending” until the test is done.

Table: Measurement log template {#tab-log}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| S0 | P1_MB, PORT pins, slot supplies to GND | above 1 kΩ | above 1 kΩ | pending | pending | pending |
| S0 | VMOD, V3V3 to GND, both polarities | at least 100 Ω | at least 100 Ω | pending | pending | pending |
| S0 | J403 shell to GND | about 1 MΩ | 0.5–2 MΩ | pending | pending | pending |
| S0 | MH4 ring to GND | about 1 MΩ | 0.5–2 MΩ | pending | pending | pending |
| S0 | Other rings to GND | open | above 10 MΩ | pending | pending | pending |
| S1 | Supply current at 12 V, no module | below stage 2 | below 0.5 A | pending | pending | pending |
| S1 | VMOD | 3.39 V | 3.352–3.431 V | pending | pending | pending |
| S1 | V3V3 | 3.33 V | 3.24–3.42 V | pending | pending | pending |
| S1 | 5V_SB_MB | 4.5–4.85 V | 4.5–4.85 V | pending | pending | pending |
| S1 | Slot supplies, all slots | about 0 V | below 0.2 V | pending | pending | pending |
| S2 | Supply current at 12 V, blank module | 0.1–0.25 A | below 0.5 A | pending | pending | pending |
| S2 | P1 current | below 0.25 A | below 0.25 A | pending | pending | pending |
| S2 | CHIP_PU (10 MΩ meter) | about VMOD | at least 3.0 V | pending | pending | pending |
| S2 | SPI_CS1_N_P4 idle | about VMOD | not near 0 V or middle | pending | pending | pending |
| S3 | USB devices seen | hub, CH342F, Espressif | all three | pending | pending | pending |
| S3 | Flash and boot (switch in reset / running) | starts | starts both times | pending | pending | pending |
| S3 | Y402 frequency | 12 MHz | ± 500 ppm | pending | pending | pending |
| S3 | SVC_3V3 after unplugging | about 0 V | below 0.5 V | pending | pending | pending |
| S4 | Main bus scan | as @tab-s4 | as @tab-s4 | pending | pending | pending |
| S4 | Second bus and branch 8 scan | as @tab-s4 | as @tab-s4 | pending | pending | pending |
| S4 | Ethernet link, port 1 / port 2 | 100 Mbit/s | 100 Mbit/s | pending | pending | pending |
| S4 | microSD mounts | yes | yes | pending | pending | pending |
| S4 | Fan follows setting; tachometer | yes | yes | pending | pending | pending |
| S5 | 0x76, 0x4D; HALL present low | answer; low | answer; low | pending | pending | pending |
| S6 | Turned card in S1 refused | refused, slot off | refused | pending | pending | pending |
| S6 | Each card: present, power good, ID, enable | in order | in order | pending | pending | pending |
| S6 | Slot 5 V current per card | per card document | port limit | pending | pending | pending |
| S7 | Case floor to metal parts, shells, MH4 ring | below 0.1 Ω | below 1 Ω | pending | pending | pending |
| S7 | Floor to GND, Power Board not plugged | about 0.5 MΩ | not below 1 Ω | pending | pending | pending |
| S7 | Floor to GND, finished box | below 1 Ω | below 1 Ω | pending | pending | pending |
| G | G-TDMA, G-SPI6, G-CS, G-SYNC | as @tab-gates | as @tab-gates | pending | pending | pending |
| G | G-HOLD, G-ETH, G-KSZ, G-I2C, G-SD | as @tab-gates | as @tab-gates | pending | pending | pending |
| G | G-CAL factors S1–S7 | as @tab-gates | ± 3 % at 0.4 A | pending | pending | pending |
| G | G-PTC, G-CHIPPU, G-XTAL | as @tab-gates | as @tab-gates | pending | pending | pending |
| R | R-EDGE, R-U201, R-J405 | as @tab-review | as @tab-review | pending | pending | pending |

## Colophon {-}

- **Document**: INC-MB-TP revision 1.4, Preliminary, 2026-12-19.
- **Source**: `docs_oshwlab/src/INC-MB-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Motherboard v1.0.0-rc.1 - Bring-up and Test Plan* (INC-MB-TP, revision 1.4). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 19 Dec 2026. No measurements exist yet; every expected value is a prediction, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
