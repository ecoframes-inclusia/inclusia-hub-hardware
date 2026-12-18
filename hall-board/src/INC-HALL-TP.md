---
doc_id: INC-HALL-TP
title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages, pass limits traced to their source, bench gates and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
board: "HALL Board"
board_version: "v1.0.0-rc.1"
applies_to: "HALL Board v1.0.0-rc.1 (order files rev2b, 11 Dec 2026)"
revision: "1.9"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (bench bring-up guide of 11 Dec 2026, quoted here)", "Independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md)", "Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md); every point checked against the design files, no number taken from a reviewer"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “HALL Board v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  How to power and test the first HALL Boards, one step at a time: unpowered checks, the USB-C start test that
  decides whether more boards may be ordered, the barrel input, then the hall-control functions on the motherboard
  and the power-input gates on the complete box. Every expected value is a prediction with its source; nothing is
  measured yet.
keywords: [test plan, bring-up, bench test, USB-C PD, DMX512, RS-232, relay, HALL Board, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: 12 V limit on every input until the Power Board rework, stage 0/2 expected values for the barrel sense divider and the GND_IN2 link, J611/J610 continuity before power, jumper-swap and bench-supply steps, gate set-ups", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: wider safety list, USB-C exception to the bench-supply rule, stage 3 current limit, input 2 in EXT mode, relay contact check after the unbaked reflow, stage 8 prerequisite, T-PD-START probe points in two captures, gate list aligned with INC-HALL-AR, complete measurement log", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); stage 0 step 7 (Phoenix plug seating, continuity under tug, edge face) and a rear-panel plug check before stage 8", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: Power Board 12 V limit: wording aligned with INC-PWR-TP; withdrawn before release, because the parts change was not yet proven", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Power Board 12 V limit: it ends when C139 and C140 are confirmed as the 50 V parts in the final parts list of the order, or replaced. The parts list shows the 50 V parts (checked on 15 Dec 2026); the check on delivery stays. The limit itself is unchanged. INC-PWR-TP carries this step (revision 1.4 of this document said it did not)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet", rev: "1.9"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-PWR-TP, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.8"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **No measurements exist yet.** Every “expected” value in this plan is a prediction: [C] calculated, [E] estimated, [D] datasheet or design document, or [T] target. Results go into a separate test report (INC-HALL-TR-001), never into this plan.

### Scope and objectives

This plan covers the first two assembled boards of v1.0.0-rc.1 (JLCPCB Standard assembly, all 113 parts fitted). It answers three questions:

1. Does a USB-C charger alone start the HALL Board (test T-PD-DB)? **Until it passes, no more HALL Boards are ordered** [D, ORDER_NOTES, inspector H-01].
2. Does each board work as designed (stages 0–8)?
3. Do the bench gates settle the points the design files could not (@sec-tp-gates), so the design can be called v1.0.0?

This plan collects the HALL Board part of the inspector's bench bring-up guide (11 Dec 2026), the bench tests named in the design decision log and the checks of the order on 13 Dec 2026. @sec-tp-diffs lists where it differs from the guide.

### Order of work in the box

Power Board first (INC-PWR-TP), then the motherboard on the Power Board, then the HALL Board. Stages 0–2 of this plan need only the HALL Board; stages 3–7 need the motherboard with a test firmware; stage 8 needs the complete box.

### Rules for every stage

- Work through the stages in order. A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.
- Use a current-limited bench supply for every first power-up. The one exception is stage 1, which needs a USB-C PD charger because only a PD source can give 20 V; run it only after stage 0 has passed and with nothing connected to J606, J608 or J611.
- Record the board serial number, date, room temperature, instrument and settings for every reading.

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supply | 0–30 V with a current limit. Set its voltage limit to 24 V or less (the barrel jack and the box input range stop at 24 V), and to 12 V until C139 and C140 on the Power Board are confirmed as the 50 V parts or replaced (@sec-tp-safety) |
| USB-C chargers | One USB-C PD charger of 60 W or more (20 V, 3 A); one PD charger below 60 W (for example 45 W); one 5 V-only USB-C charger |
| Meters and scope | Digital multimeter; 2-channel scope with short ground springs |
| DMX | A DMX tester, or a 120 Ω resistor across A–B and the scope |
| RS-232 | A loop-back plug (DE-9 pins 2–3 joined), or a USB-to-RS-232 adapter on a PC |
| Temperature | Infrared camera or thermocouples |
| Box parts | Power Board and motherboard that passed their own bring-up; the motherboard test firmware; the two input leads (Micro-Fit 3.0, 2-way) |

Measure every net against the ground of its own domain: GND (motherboard), GND_IN1 (barrel), GND_IN2 (USB-C) or GNDISO (DMX). The test pads TP601–TP615 are listed in INC-HALL-DS.

## Safety during tests {#sec-tp-safety}

- Every voltage on the HALL Board is 24 V or less (USB-C 20 V), so there is no shock hazard. The hazards are a short or a reversed lead, hot parts (the eFuse U606, the relay coil resistors and any part in a fault can burn a finger), and a stressed electrolytic capacitor: C627 can vent if it is reversed or over-stressed, so keep your face away from it at the first USB-C power-up.
- **Never plug or unplug J611 with power on.** J611 has no key: turned by 180° it still plugs in and puts the 12 V line on ground. Screw all four standoff screws in before any power; the HALL Board connectors face the rear panel [D, inspector HP-02].
- **Never apply an outside voltage to a contact input that is in INT mode** (internal 12 V wetting fitted): −24 V from outside overloads its two 1 kΩ resistors (about 0.32 W in each 0.25 W part) [C, inspector H-07].
- **No input above 12 V may reach the Power Board until C139 and C140 on it are confirmed as the 50 V parts in the final parts list of its order, or replaced.** This covers every source: a 24 V barrel adapter, a bench supply set above 12 V, and USB-C (20 V through J608). C139 sits on the input rail of the Power Board. The order files list a 16 V capacitor there (LCSC C1525), but the boards were ordered with the 50 V part: the manufacturer's order parts list of 15 Dec 2026 shows LCSC C307331 for C139 and C140. The assembled boards are not checked yet. The check on delivery is still needed: confirm that the final parts list still shows C307331 for both, check that both are fitted and that neither has a short to GND, and record it for each board. The parts carry no marking, so looking at the board does not show which part is fitted. If the list does not show C307331 for both, or if one of them was replaced by hand with an unknown part, treat them as 16 V parts and replace both (INC-PWR-TP, stage 0 step 0). Until one of the two is done and recorded, power the box at 12 V only. HALL-alone tests (stages 0–2) do not involve the Power Board. Source: Power Board design record, inspector finding PWR-V1 of 11 Dec 2026, which the Power Board test plan carries as its stage 0 step 0 (INC-PWR-TP r1.8) [D, bench guide A0].
- Relay contacts and inputs are for safety extra-low voltage only. Never connect mains.
- ESD: wrist strap and grounded mat.

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks

1. **Look.** The back silkscreen reads “INCLUSIA HUB HALL v1.0.0-rc.1”. C627 (47 µF can): “+” on the silk side marked “+”. K670/K680: pin-1 mark bottom-left (coil side, rotation 0). Diode bands and IC pin-1 dots as in the polarity table of ORDER_NOTES (“Check in JLC's assembly preview”). No solder bridges at U605 (0.4 mm-pitch QFN) and U606 [D, ORDER_NOTES; HALL-CHK-007].
2. **J611 on the underside**: seated flat and perpendicular to the board, all 16 pins soldered from the top, no tilt [D, order remark J1].
3. **Parts without a published reflow rating** and the relays (245 °C limit): under a magnifier, no discoloured or cracked body, no lifted lead, full fillets: 1N4148W D630/D640/D670/D680/D690, 2N7002 Q605, C615/C616/C645, RN601–RN605, R662, K670/K680 [D, ORDER_NOTES reflow check]. The relays (MSL 3) and the 1N4148W diodes (listed by JLCPCB as MSL 3) were assembled without a bake: look in particular for cracked or bulged relay bodies [D, HALL-CHK-007].
4. **Resistance, meter both polarities**, with the HALL Board not fitted to anything:

Table: Stage 0 resistance checks {#tab-s0}

| Between | Expected | Source |
|---|---|---|
| J611 pin 15 (PORT9), pins 13/14 (P1_MB), pin 9 (V3V3), each to J611 pin 1 (GND) | not a short. A limit is OPEN: record the first board's values as the reference | [D, bench guide D0] |
| J605 pin 1 (VIN1) to pins 2/3 (GND_IN1) | open (above 10 MΩ): the only part between them, D605, is not fitted. The 1 MΩ + 19.6 kΩ sense divider returns to GND (the motherboard ground), not to GND_IN1 | [D, netlist] |
| J605 pin 1 (VIN1) to J611 pin 1 (GND) | about 1.02 MΩ through D690, in one meter polarity only (the sense divider) | [D, netlist]; [C] |
| GND_IN1 (J606 pin 2) to GND (J611 pin 1) | open: no link on the board | [D, netlist] |
| GND_IN2 (J608 pin 2) to GND | below 10 kΩ in both meter polarities, but not 0 Ω: R663 (10 kΩ) in parallel with an anti-parallel Schottky pair (D691/D692), so one diode conducts either way; in diode-test mode a forward drop shows in both directions. C644 makes the reading drift at first | [D, netlist]; [E] |
| J601 pins 1, 2, 3 (DMX side) to GND | open: isolated side | [D, netlist] |
| J604 NO–COM of each relay | open (relay off) | [D] |
| J604 NC–COM of each relay | below 1 Ω (contact resistance 100 mΩ maximum) | [D] HFD4 |

5. **Jumpers** in the default INT position: JP630 and JP640 on 2–3, JP631 and JP641 on 2–3, JP632 and JP642 fitted [D, ORDER_NOTES].
6. **Leads**, buzz each before first use: HALL Board J606 to Power Board J1 and HALL Board J608 to Power Board J2, pin 1 to pin 1 (+), pin 2 to pin 2, no continuity between the two wires. A crossed J608 lead shorts the USB-C source through D691/D692 and the J611 ground pins [D, INC-PWR-TP stage 0]. DMX lead: J601 pin 1 to XLR pin 3, pin 2 to XLR pin 2, pin 3 to XLR pin 1 [D, ORDER_NOTES]. RS-232 lead: J602 pin 3 to DE-9 pin 2, pin 5 to pin 3, pin 9 to pin 5 (INC-HALL-DS).
7. **Phoenix plugs and the rear edge** (J603, J604). Before fitting plugs: the board edge face under J603/J604/J605 is free of break-off-tab residue or burr; file it flush if needed. Push each plug (MC 1,5/x-ST-3,5, not -STF) fully home and check continuity from each screw terminal to the matching board net on every pin. With a wired, tightened plug, give a light tug along the cable and a side wiggle: continuity must hold on every pin throughout (beep or DMM min/max). The headers sit 0.13–0.19 mm inboard of the edge, so a plug seats slightly short; contact and grip are not affected [C, inspector phoenix-seat check].

### Stage 1: USB-C start, HALL Board alone (gate T-PD-DB)

HALL Board on the bench, not on the motherboard, nothing on J606/J608, barrel jack empty. This is the first power test of the HALL Board [D, ORDER_NOTES item 3].

Table: Stage 1 {#tab-s1}

| Step | Do | Expected | Source |
|---|---|---|---|
| 1.1 | Plug the 60 W (or larger) USB-C PD charger into J607 | J608 pin 1 to pin 2: 20 V, within 19.0–21.0 V (USB PD fixed supply ±5 %), reached within about 0.1 s of the contract | [D, bench guide D1; HALL-CALC-001]; [C] ramp |
| 1.2 | Same, TP611 (VBUS_PD) to TP613 (GND_IN2) | 20 V | [D] |
| 1.3 | **If J608 stays at 0 V or 5 V** | STOP: the USB-C-only start does not work. Record, keep the board, report. The barrel input still works on its own; the fallback is a rework that feeds U605's VIN_3V3 | [D, inspector H-01] |
| 1.4 | 5 V-only USB-C charger instead | J608 stays at 0 V (eFuse off below 18.0 V) | [C, HALL-CALC-002] |
| 1.5 | Charger below 60 W (if it offers 20 V) | J608 may show 20 V: the sink closes and CAP_MIS toggles; the box decides in stage 8 | [D, TPS25730; HALL-DEC-001] |
| 1.6 | 60 W charger, 1 minute, no load | U605, U606 and C627 not warm | [E] |

### Stage 2: barrel input, HALL Board alone

Bench supply on J605 (centre +, 5.5 × 2.5 mm plug), limit 100 mA, USB-C empty.

Table: Stage 2 {#tab-s2}

| Step | Do | Expected | Source |
|---|---|---|---|
| 2.1 | 12 V on J605 | J606 pin 1 to pin 2 = the supply voltage; supply current about 0 (leakage only): the barrel sense divider returns to the motherboard ground, which is not connected in this stage | [D, bench guide D1]; [D, netlist] |
| 2.2 | 24 V on J605 | same, J606 = 24 V; supply current about 0 | [D, netlist] |
| 2.3 | J608 during 2.1/2.2 | 0 V (the inputs are not joined on the HALL Board) | [D, netlist] |

### Stage 3: on the motherboard, logic and I²C

Box off, Power Board bank discharged (INC-PWR-TP). Fit the HALL Board on its four standoffs, connectors to the rear, all four screws in before power.

**Before power, box unpowered, HALL Board fitted:** measure PORT9 (at TP606, through the 0 Ω link R650), P1_MB (TP601) and V3V3 (TP602) each to GND (TP603): no short through the mated J611/J610 pair. This is the check that catches a J611 fitted turned by 180° [D, bench guide D0 step 3].

Then power the box from the bench at **12 V into the barrel jack J605** (with the J606 lead fitted to the Power Board J1), with a current limit of 1 A (as for the first motherboard power-up, bench guide B3), USB-C empty, motherboard test firmware running. 12 V keeps the box within the Power Board 12 V limit (@sec-tp-safety) and below the VIN1_HI threshold.

Table: Stage 3 {#tab-s3}

| Check | Expected | Source |
|---|---|---|
| Box supply current with the HALL Board fitted, against the same box without it | rises by no more than the HALL Board's idle draw; a large rise is a short: stop | [T] |
| TP601 (P1_MB) to TP603 (GND) | 4.9–5.05 V (Power Board port P1) | [D, bench guide A6] |
| TP602 (V3V3) | 3.24–3.42 V (motherboard 3.3 V) | [D, bench guide B3] |
| TP606 (WET12V) | 12.0–12.34 V (Power Board port P9) | [D, bench guide A6] |
| I²C scan of the main bus | 0x76 and 0x4D now answer, in addition to the motherboard's own devices | [D, bench guide C5, D2] |
| “HALL present” input on the motherboard | low | [D, bench guide D2] |
| Relays at power-up | off (no click) | [D, HALL-CHK-001 A4] |
| U601 input port 0, contacts open, INT mode | P02 and P03 read 1 | [C, netlist] |
| U601 P12 (VIN1_HI), bench at 12 V on J605 | 0 (12 V is below the 19.54 V lower threshold) | [C, HALL-DEC-001 S-69n] |

Write the U601 output registers to 0, then configuration port 0 = 0xEC and port 1 = 0xFD (INC-HALL-DS).

### Stage 4: relays

Table: Stage 4 {#tab-s4}

| Step | Do | Expected | Source |
|---|---|---|---|
| 4.1 | P00 = 1 | K670 clicks; J604 pins 1–2 (NO1–COM1) closed, pins 2–3 (COM1–NC1) open | [D, netlist] |
| 4.2 | 5 V current rise with one relay on | about 47 mA | [C, HALL-CALC-002] |
| 4.3 | P00 = 0 | released; NC1–COM1 closed again | [D] |
| 4.4 | Same with P01 for K680 (J604 pins 4–5–6) | as 4.1–4.3 | [D] |
| 4.5 | Both on, then switch the box off | both relays drop out | [D, HALL-DEC-001] |
| 4.6 | Box on again. Switch each relay on and off 10 times, then measure NO–COM (relay on) and NC–COM (relay off) of each | below 1 Ω each time, and no change between the first and the last reading (the relays were reflowed without a bake, stage 0 step 3) | [D] HFD4 (100 mΩ maximum contact resistance); record |

### Stage 5: contact inputs

Table: Stage 5 {#tab-s5}

| Step | Do | Expected | Source |
|---|---|---|---|
| 5.1 | INT mode (default jumpers): short J603 pins 1–2 | IN1_N (P02) reads 0; about 5.4 mA through the short | [C] |
| 5.2 | Open the short | P02 reads 1 | [C] |
| 5.3 | Same on J603 pins 3–4 for input 2 (P03) | as 5.1–5.2 | [C] |
| 5.4 | Box off. Move input 1 to EXT (JP630 1–2, JP631 1–2) and **remove JP632**; check that JP632 is out. Then connect a second bench supply at 24 V, limit 50 mA: + on J603 pin 1, − on pin 2. Box on | P02 reads 0; supply current about 11.4 mA | [C, HALL-CALC-002] |
| 5.5 | EXT mode, 5 V | P02 reads 0 (venue range 5–24 V). The opto margin at 5 V is not checked on paper (INC-HALL-DS limitation 13): a 1 at 5 V is a finding, not a board fault | [T, ORDER_NOTES]; OPEN |
| 5.6 | Disconnect the outside supply first; box off; then restore the INT jumpers (JP630/JP631 on 2–3, JP632 fitted) | never an outside voltage on an input in INT mode | [C, HALL-CHK-001 H-07] |
| 5.7 | Repeat 5.4–5.6 for input 2: JP640 1–2, JP641 1–2, JP642 removed; supply on J603 pin 3 (+) and pin 4 (−); restore JP640/JP641 on 2–3 and JP642 fitted afterwards | P03 reads 0; supply current about 11.4 mA at 24 V | [C, HALL-CALC-002] |

### Stage 6: RS-232

Loop-back plug on the DE-9 at the end of the J602 lead. Firmware sends through SC16IS752 channel A at 9600 baud 8N1 [T, HALL-REQ-001].

Table: Stage 6 {#tab-s6}

| Check | Expected |
|---|---|
| Bytes sent | come back unchanged, 100 of 100 |
| With a USB-to-RS-232 adapter on a PC instead | text in both directions at 9600 8N1 |

### Stage 7: DMX512

Table: Stage 7 {#tab-s7}

| Step | Do | Expected | Source |
|---|---|---|---|
| 7.1 | DMX_DE = 0 (default) | J601 A–B: driver off (high impedance) | [D, HALL-CHK-001] |
| 7.2 | DMX_DE = 1, no frames | idle “mark”: A above B | [D, bench guide D2] |
| 7.3 | Firmware sends DMX frames, 250 kbit/s 8N2, into a DMX tester or 120 Ω | the tester shows the channel values that were sent | [T, HALL-REQ-001] |
| 7.4 | DC voltage between J601 pin 3 (GNDISO) and GND while running (the resistance check is in stage 0, with power off) | floating: no fixed DC voltage, reading drifts with the meter | [D] |

### Stage 8: power inputs in the complete box

> [!WARNING] **Stop before stage 8.** Check, and write in the log (row S8-0), that C139 and C140 on the Power Board are confirmed as the 50 V parts in the final parts list of its order, or replaced. Without this, do not plug USB-C, do not raise the barrel above 12 V and do not set a bench supply above 12 V (@sec-tp-safety).

The HALL Board on the motherboard, both leads to the Power Board, the Power Board's C139 and C140 confirmed as the 50 V parts in the parts list, or replaced. These are the bench gates of @tab-gates.

Once, with the enclosure rear panel fitted: plug and unplug the barrel adapter and each Phoenix plug. The panel opening must not push a plug off-axis or hold it short. The barrel adapter must be the supplied straight type (INC-HALL-DS, limitation 12).

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not (INC-HALL-AR, “Open items and bench gates”). Each has a fallback.

Table: Bench gates {#tab-gates}

| Gate | Set-up | Pass | Fallback |
|---|---|---|---|
| T-PD-DB | Stage 1: HALL Board alone, 60 W USB-C charger, barrel empty | J608 = 19.0–21.0 V | Barrel only; rework to feed VIN_3V3; no further HALL Board order until solved |
| T-PD-START | Complete box on USB-C only (Power Board C139 and C140 confirmed in the parts list, or replaced). Two captures with the 2-channel scope, both probes referred to GND_IN2 at TP613 (never to GND): first VBUS (TP611) and PPHV (the + terminal of C627, marked “+” on the silk), then PPHV and VIN2 (TP612), each at plug-in | the box starts; VBUS ringing stays below 22 V (U606 OVLO level); 28 V is U605's absolute maximum and has no margin, so any peak above 22 V is recorded as a finding | Owner decision with the design session (none defined yet) |
| T-PD-EFOFF | Box running on a 24 V barrel with USB-C plugged; firmware sets P11 = 1, then 0 | VIN2 falls towards 0 V (it may decay slowly, because the Power Board's input diode blocks back-feed: record the time); on P11 = 0 it ramps back in about 0.1 s; no reset | Owner decision (none defined yet) |
| T-PD-HANDOVER | Box at about 50 W with a **24 V** barrel (VIN1_HI = 1) and USB-C both plugged; pull and re-plug the barrel, then the USB-C. Do not run it with a 12 V barrel: there firmware switches USB-C off by rule 47, and a live change-over from a 12 V barrel is the known eFuse-limit case (INC-HALL-DS, limitation 3) | no reset, no card restart; the change-over rides on the Power Board bank (about 3.6 ms at 50 W [C]) | Firmware keeps USB-C cold (rule 47) |
| T-PD-HOT24 | 24 V barrel and USB-C both live; then a 12 V barrel | 24 V: P12 (VIN1_HI) = 1, USB-C stays live. 12 V: P12 = 0, firmware switches USB-C off. Flag rises at 21.26–22.31 V, falls at ≥ 19.54 V [C] | USB-C as a cold backup only |
| G-CAPMIS | Box on a USB-C charger below 60 W | CAP_MIS (P05) toggles; firmware keeps the cards off and shows “charger under 60 W” within the 3 s watch | Firmware fix |
| G-J611 | HALL Board fitted on the motherboard | seats flat on all four standoffs; J611 does not bind; no gap at any standoff | Re-seat J611 (reflow its pins with the HALL Board mated) |
| G-THERM | Closed box, 1 h, both relays on, USB-C at full load; infrared camera at the end | U606 and every HALL Board part well below their limits; model 65.7 °C at U606 in a 35 °C room with the fan on [E, HALL-SIM-001] | Owner decision (none defined yet) |

### Review checks (planned)

Table: Review checks from the design and order reviews {#tab-review}

| ID | Test | Pass |
|---|---|---|
| R-CROSS | Before stage 8: buzz both input leads again after they are fitted in the box | pin 1 to pin 1 on both; no crossed leads |
| R-RAILS | After JLCPCB's assembly: look at the board edges where the rails were broken off | no stub at the USB-C tab or the rear connector faces; the USB-C plug seats fully |
| R-ALARM | Fire-alarm input (input 1 or 2 as chosen): open the contact | firmware enters the alarm state within about 0.5 s, latched until staff reset it [T, owner 7 Dec 2026] |

## Record per board and pass decision {#sec-tp-record}

A board passes when every row of stages 0–7 is inside its limit; rows marked “record only” are kept for the test report and do not decide a pass. Gates are recorded per design, on at least one board; T-PD-DB on both boards. Keep scope screenshots for T-PD-START, T-PD-EFOFF and T-PD-HANDOVER. Name raw files `HALL-<serial>-<stage or gate>-<yyyymmdd>-<n>` and keep them with the test report.

## Differences from the bench bring-up guide {#sec-tp-diffs}

Table: Corrections against the inspector's bench bring-up guide of 11 Dec 2026 (part D, the HALL Board) {#tab-diffs}

| Item in the guide | Value used here | Why |
|---|---|---|
| “JLC does not fit J611 or the two relays”: solder J611 on the motherboard, wick the relay pads | JLCPCB fits all 113 parts; check J611 squareness (stage 0, gate G-J611) | Standard assembly chosen on 13 Dec 2026 |
| D1 USB-C test: expect 20 V | 19.0–21.0 V | USB PD ±5 %, as used in the capacitor check |
| No resistance table | @tab-s0 | Netlist-based checks added; limits for the J611 rails stay OPEN |
| D0 step 3: J611 to J610 continuity and no short through the mated pair | Kept, in stage 3 before power | no change |
| A0: no Power Board input above 12 V before the C139/C140 rework | Applied to every HALL Board test that reaches the Power Board, until C139 and C140 are confirmed as the 50 V parts or replaced (@sec-tp-safety) | The limit is unchanged. The parts list is checked first; the rework follows if the 50 V parts are not confirmed |

## Annex A: Blank measurement log {-}

Copy one log per board. Write the board serial number, date, room temperature and operator above the table. “Measured”, “Pass” and “Instrument / file” say “pending” until the test is done.

Table: Measurement log template {#tab-log}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| S0 | J611 PORT9 to GND | not a short | OPEN: record as reference | pending | pending | pending |
| S0 | J611 P1_MB to GND | not a short | OPEN: record as reference | pending | pending | pending |
| S0 | J611 V3V3 to GND | not a short | OPEN: record as reference | pending | pending | pending |
| S0 | GND_IN2 to GND | below 10 kΩ, both polarities | not 0 Ω | pending | pending | pending |
| S0 | VIN1 (J605 pin 1) to GND_IN1 | open | > 10 MΩ | pending | pending | pending |
| S0 | VIN1 to GND (J611 pin 1) | about 1.02 MΩ, one polarity | record | pending | pending | pending |
| S0 | GND_IN1 to GND | open | open | pending | pending | pending |
| S0 | J601 to GND | open | open | pending | pending | pending |
| S0 | Relay NC–COM, both relays | below 1 Ω | below 1 Ω | pending | pending | pending |
| S0 | Input leads J606/J608 buzzed, pin 1 to pin 1 | no crossing | no crossing | pending | pending | pending |
| S1 | J608, 60 W USB-C charger (T-PD-DB) | 20 V | 19.0–21.0 V | pending | pending | pending |
| S1 | J608, 5 V-only charger | 0 V | < 1 V | pending | pending | pending |
| S2 | J606 at 12 V / 24 V barrel | 12 V / 24 V | = supply | pending | pending | pending |
| S3 | No short through the mated J611/J610 (box off) | no short | no short | pending | pending | pending |
| S3 | P1_MB (TP601) | 5.0 V | 4.9–5.05 V | pending | pending | pending |
| S3 | V3V3 (TP602) | 3.3 V | 3.24–3.42 V | pending | pending | pending |
| S3 | WET12V (TP606) | 12.0 V | 12.0–12.34 V | pending | pending | pending |
| S3 | I²C 0x76, 0x4D | answer | answer | pending | pending | pending |
| S4 | Relay 1 / relay 2 switch | NO closed | NO closed | pending | pending | pending |
| S4 | 5 V current per relay | 47 mA | record only | pending | pending | pending |
| S4 | Contact resistance after 10 cycles | below 1 Ω | below 1 Ω, stable | pending | pending | pending |
| S5 | Input 1 / input 2, INT short | reads 0 | reads 0 | pending | pending | pending |
| S5 | Input 1 / input 2, EXT 24 V current | 11.4 mA | record only | pending | pending | pending |
| S5 | Input 1, EXT 5 V | reads 0 | record (OPEN margin) | pending | pending | pending |
| S6 | RS-232 loop-back | 100/100 | 100/100 | pending | pending | pending |
| S7 | DMX frames on the tester | as sent | as sent | pending | pending | pending |
| S8-0 | Power Board C139 and C140: 50 V parts confirmed in the parts list, or replaced | yes | yes, before any input above 12 V | pending | pending | pending |
| G | T-PD-START: VBUS, PPHV, VIN2 peaks | below 22 V | below 22 V; any peak above is a finding | pending | pending | pending |
| G | T-PD-EFOFF: VIN2 off and back on | ramp about 0.1 s, no reset | no reset | pending | pending | pending |
| G | T-PD-HANDOVER: pull and re-plug each input | no reset | no reset, no card restart | pending | pending | pending |
| G | T-PD-HOT24 flag rise / fall | 21.26–22.31 V / ≥ 19.54 V | 21.26–22.31 V / ≥ 19.54 V | pending | pending | pending |
| G | G-CAPMIS: charger below 60 W | cards off, message shown | within the 3 s watch | pending | pending | pending |
| G | G-J611: seating on the standoffs | flat, no gap | flat, no gap | pending | pending | pending |
| G | U606 temperature, closed box (G-THERM) | 65.7 °C (model) | record only | pending | pending | pending |
| R | R-CROSS, R-RAILS, R-ALARM | as @tab-review | as @tab-review | pending | pending | pending |

## Colophon {-}

- **Document**: INC-HALL-TP revision 1.9, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-HALL-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan* (INC-HALL-TP, revision 1.9). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed these documents on 13 Dec 2026; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
