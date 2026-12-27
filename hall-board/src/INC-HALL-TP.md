---
doc_id: INC-HALL-TP
title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Bring-up and Test Plan"
subtitle: "Bench stages, pass limits traced to their source, bench gates and a blank log for v1.0.0-rc.2"
doc_type: Test plan
board: "HALL Board"
board_version: "v1.0.0-rc.2"
applies_to: "HALL Board v1.0.0-rc.2 (layout of 24 Dec 2026, Gerber sha256 d07187e4…; not yet ordered)"
revision: "3.0"
status: Preliminary
date: 2026-12-27
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["rc.2 text: independent review by a separate Claude session, 23 Dec 2026 (REVIEW_r2.0.md, 42 findings); fixes in revision 2.1", "Revisions 1.0–1.9 (rc.1): Hardware inspector session (bench bring-up guide of 11 Dec 2026); independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md); Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md)"]
approver: Kyriakos Liarakos (revision 3.0 approved 2026-12-27; revision 2.1 approved 2026-12-24; revision 2.0 approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "GitHub release hall-board-v1.0.0-rc.2 of https://github.com/ecoframes-inclusia/inclusia-hub-hardware (folder hall-board). The OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk, holds the board “HALL Board v1.0.0-rc.2” and follows when its page is published (OPEN). rc.1: release v1.0.0-rc.1 of the same repository"
summary: >-
  How to power and test the first HALL Boards of v1.0.0-rc.2, one step at a time: unpowered checks including the
  owner-fitted J611, a first power-up on bench supplies through J611, the hall-control functions on the Motherboard v1.0.0-rc.2,
  a warm pick-up test of the new relays, and the fit in the complete box. rc.2 has no power input of its own. Every
  expected value is a prediction with its source; rc.2 is not yet ordered.
keywords: [test plan, bring-up, bench test, DMX512, RS-232, DE-9, relay, HALL Board, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: 12 V limit on every input until the Power Board rework, stage 0/2 expected values for the barrel sense divider and the GND_IN2 link, J611/J610 continuity before power, jumper-swap and bench-supply steps, gate set-ups", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: wider safety list, USB-C exception to the bench-supply rule, stage 3 current limit, input 2 in EXT mode, relay contact check after the unbaked reflow, stage 8 prerequisite, T-PD-START probe points in two captures, gate list aligned with INC-HALL-AR, complete measurement log", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); stage 0 step 7 (Phoenix plug seating, continuity under tug, edge face) and a rear-panel plug check before stage 8", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: Power Board 12 V limit: wording aligned with INC-PWR-TP; withdrawn before release, because the parts change was not yet proven", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Power Board 12 V limit: it ends when C139 and C140 are confirmed as the 50 V parts in the parts list sent with the order, or replaced. The parts list shows the 50 V parts (checked on 15 Dec 2026); the check on delivery stays. The limit itself is unchanged. INC-PWR-TP carries this step (revision 1.4 of this document said it did not)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-21, status: Preliminary, change: "Rewritten for v1.0.0-rc.2 (revision 1.9 stays valid for the rc.1 boards). Removed with the power input: USB-C PD, barrel, eFuse and barrel-flag tests, TP609–TP613, the Power Board leads, gates T-PD-*, G-CAPMIS and the Power Board 12 V limit. New: power from the Motherboard v1.0.0-rc.2 or from bench supplies through J611; owner-fitted J611 check; TX2-5V relays with a warm pick-up test at 4.5 V (gate G-RELAY-HOT); RS-232 loop-back on the on-board DE-9; U601 spare pins and Port 1 = 0xFF; the four extra checks (diode test at D630/D640, drain voltage of Q670/Q680 at release, resistor and coil values)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "2.1", date: 2026-12-24, status: Preliminary, change: "Fixes from the independent review of revision 2.0 (REVIEW_r2.0.md, 23 Dec 2026): R-ALARM pass without a time figure; stage 7 numbering (7.6 repeats 7.1–7.5 for K680, including the 4.60 V soak); new step 1.7 switches each relay once on the bench before stage 2 (D670/D680 polarity); citations of INC-HALL-DS r2.1 (limitation 11); expected VISO 4.75–5.25 V from the CA-IS3092VW datasheet; stage 3.4 expected 5.8–5.9 V and limit PORT7 + 1.2 V; direct coil-resistance reading in stage 7.2; contact resistance at most 0.2 Ω with nulled leads; J611 fitting as in INC-HALL-BG; opto margin at 5 V from the LTV-357T-C datasheet; USB-A plugs of the Motherboard rc.2 in stage 8 and G-PANEL; the DE-9 tails as the exception to the 2.5 mm lead length; Motherboard sockets of 24 Dec (6.9 mm high): polyimide tape on J1906/J1907 before the HALL Board goes on, DE-9 pins and board locks not cut; related documents at revision 2.1. No change to the board", by: HALL Board documentation session, ecn: "–"}
  - {rev: "3.0", date: 2026-12-27, status: Preliminary, change: "Layout of 24 Dec 2026 (owner decisions of 24 Dec 2026): J602 moved to x 103.00, centred between the terminal blocks, DE-9 tab x 85-119; shell and board locks on their own nets CHASSIS_DE9_A and CHASSIS_DE9_B, joined by the shell and the case (screw posts hold the rear plate); revision strap U601 P17 = 1; Motherboard v1.0.0-rc.2 socket positions; file names and hashes of the new export; 27 Dec 2026: also designed for the Motherboard v1.0.0-rc.3 (checked on the design files of both boards); 5 V supply named PORT7, as on the Motherboard; circuit unchanged; schematic PDF of 27 Dec 2026 (4 pages)", by: HALL Board documentation session, ecn: "–"}
related:
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan (for the rc.1 boards)", rev: "1.9"}
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet", rev: "3.0"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "3.0"}
  - {id: CHANGELOG-HALL-rc.2, title: "Inclusia Hub HALL Board: changes from v1.0.0-rc.1 to v1.0.0-rc.2", rev: "2026-12-21"}
  - {id: OPEN, title: "Motherboard v1.0.0-rc.2 bring-up and test plan", rev: "OPEN"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

Table: Which HALL Board goes with which Motherboard {#tab-pairing}

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this document) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (under development; rc.2 was ordered on 27 December 2026, rc.3 is for review and not ordered) | on the Motherboard; the HALL Board has none |
| v1.0.0-rc.1 | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2 (J201/J202)); its documents stay in release v1.0.0-rc.1 |

- **Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects the power to come in through the HALL Board.
- **HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches; the Power Board is then fed from the Motherboard v1.0.0-rc.2, and the firmware is planned to get a setting for this case.


> [!IMPORTANT] **No readings exist yet, and rc.2 is not yet ordered.** Every “expected” value in this plan is a prediction: [C] calculated, [E] estimated, [D] datasheet or design document, or [T] target. OPEN marks a value that no source in this document set gives. Results go into a separate test report (INC-HALL-TR-002), never into this plan.

### What changed from rc.1

rc.2 has no power input. The barrel jack, the USB-C Power Delivery sink, the eFuse and the barrel flag moved to the Motherboard v1.0.0-rc.2, and the Power Board leads now go to the motherboard. **rc.2 is designed only for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** [D, CHANGELOG rc.2; HALL-RC3-PAIR]. The HALL Board takes 5 V, 3.3 V and 12 V from the motherboard through J611, as rc.1 did. Other changes that this plan tests: through-hole Panasonic TX2-5V relays (5 V coil, no dropping resistor), a DE-9 male connector on the board, freed spare pins on the expander U601, and J611 fitted by the owner, not by JLC. @sec-tp-diffs lists every change against revision 1.9.

### Scope and objectives

This plan covers the first two assembled boards of v1.0.0-rc.2 (JLC Economic assembly, top side only, 67 fitted parts; J611 and the six jumper shunts are fitted by the owner) [D, CHANGELOG rc.2; BOM check copy]. It answers three questions:

1. Is J611 fitted square, so that the HALL Board sits flat on the Motherboard v1.0.0-rc.2 (gate G-J611)?
2. Does each board work as designed (stages 0–7)?
3. Do the TX2-5V relays still pull in at 4.50 V when warm, and at 4.60 V after a 1 h hot soak (gate G-RELAY-HOT)?

The plan keeps the unchanged parts of revision 1.9 (contact inputs, DMX512, I²C) and adds the checks named for rc.2 in the change list (section 6, “4 extra checks”), the copy record and the supervisor's rulings of 21 Dec 2026.

### Order of work

Motherboard v1.0.0-rc.2 first, with the Power Board, through its own test plan (OPEN: its document ID). Then the HALL Board:

- Stage 0: unpowered, HALL Board alone (J611 is fitted in this stage).
- Stage 1: first power, HALL Board alone on bench supplies through J611.
- Stages 2–6: HALL Board on the Motherboard v1.0.0-rc.2, test firmware with the HALL revision setting at rc.2.
- Stage 7: warm relay pick-up, HALL Board alone on bench supplies again.
- Stage 8: complete box with the rear panel.

### Rules for every stage

- Work through the stages in order. A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.
- Use current-limited supplies for every first power-up: the bench supplies of stage 1, and the Motherboard v1.0.0-rc.2 first power-up settings of its own test plan for stage 2 (OPEN: values in that plan).
- Record the board serial number, date, room temperature, instrument and settings for every reading.

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supplies | Three current-limited outputs: 3.3 V (V3V3), 0–6 V adjustable in 10 mV steps (PORT7, for stage 7), 12 V (PORT9). Set no output above 12 V; set the PORT7 output never above 5.25 V (@sec-tp-safety). A second supply up to 24 V, limit 50 mA, for the EXT input test (stage 4) |
| J611 leads | 2.54 mm male jumper leads for the J611 socket (2 × 8, 2.54 mm [D, INC-HALL-DS r3.0]), labelled with the J611 pin number |
| Meters and scope | Digital multimeter with diode test and min/max; 2-channel scope with short ground springs |
| I²C (stage 7, option a) | An I²C adapter at 3.3 V with its own pull-up resistors. The HALL Board has no I²C pull-ups [D, netlist] |
| DMX | A DMX tester, or a 120 Ω resistor across A–B and the scope |
| RS-232 | A female DE-9 loop-back plug (pins 2–3 joined; a full plug also joins 7–8 and 1–4–6), or a USB-to-RS-232 adapter on a PC with a female–female null-modem cable |
| Temperature | Thermocouple or infrared camera; a warm space for stage 7 (heat chamber or a closed box), able to hold about 60 °C |
| Plugs and shunts | Phoenix MC 1,5/4-ST-3,5 (J603) and MC 1,5/6-ST-3,5 (J604), not -STF [D, rc.1 ORDER_NOTES]; six 2.54 mm jumper shunts |
| Box parts | Motherboard v1.0.0-rc.2 and Power Board that passed their own bring-up; the motherboard test firmware; four 11 mm standoffs and their screws |

### Test points

The rc.2 board has ten test points: round 1.0 mm copper pads with a 1.2 mm solder-mask opening and no paste, so no pin is fitted [D, Gerber check in RC2_COPY_RECORD step 4]. TP609–TP613 of rc.1 are gone with the power input. Positions are design coordinates in mm from the pick-and-place file (top view; the board outline runs from (62, 69) to (141.4, 120), rear edge at y 120) [D, PnP rc.2].

Table: Test points of rc.2 (nets from the rc.2 netlist) {#tab-tp}

| Test point | Net | Measure against | Position x, y (mm) |
|---|---|---|---|
| TP601 | PORT7 (5 V from J611 pins 13, 14) | TP603 (GND) | 86.25, 99.25 |
| TP602 | V3V3 (3.3 V from J611 pin 9) | TP603 (GND) | 132.0, 92.25 |
| TP603 | GND | – | 138.9, 107.3 |
| TP604 | VISO (isolated DMX supply) | TP605 (GNDISO) | 69.75, 72.0 |
| TP605 | GNDISO (isolated DMX ground) | – | 69.75, 76.25 |
| TP606 | WET12V (PORT9 through R650, 0 Ω) | TP603 (GND) | 105.0, 97.0 |
| TP607 | DMX_TX (from J611 pin 6) | TP603 (GND) | 133.5, 75.25 |
| TP608 | RS232_TX (U604 to U603, logic side) | TP603 (GND) | 120.5, 87.5 |
| TP614 | UARTB_TX (spare UART channel B of U604) | TP603 (GND) | 128.0, 88.75 |
| TP615 | UARTB_RX (spare channel B, 10 kΩ R664 to V3V3) | TP603 (GND) | 123.75, 88.25 |

Measure every net against the ground of its own domain: GND (motherboard ground) or GNDISO (DMX side). rc.2 has no GND_IN1 or GND_IN2.

## Safety during tests {#sec-tp-safety}

- The highest voltage made on the HALL Board is 12 V (PORT9 / WET12V). Outside voltages are 24 V at most on an EXT contact input and the relay contact loads, all safety extra-low voltage. There is no shock hazard. The hazards are a short, a wrong J611 lead, and hot parts in a fault.
- **Never plug or unplug J611 with power on.** J611 has no key: turned by 180° it still plugs in and puts the 12 V line on ground. Screw all four standoff screws in before any power [D, INC-HALL-DS r3.0].
- **Bench leads on J611 go by J611 pin number** (@tab-j611pins). Never wire by J610 numbering: J610 pin 1 is the 12 V line, J611 pin 1 is ground [D, INC-HALL-DS r3.0]. Never connect bench supplies to J611 while the HALL Board is fitted on the motherboard.
- **PORT7 from a bench supply: never above 5.25 V.** Panasonic asks for the TX2 coil to be used within ±5 % of its rated 5 V [D, TX catalogue ASCTB18E]; the coil's maximum allowable voltage is 150 % of rated at 20 °C [D]. Stage 7 goes down to 4.5 V on purpose, as a margin check.
- **Never apply an outside voltage to a contact input that is in INT mode** (internal 12 V wetting fitted): −24 V from outside overloads its two 1 kΩ resistors (about 0.32 W in each 0.25 W part) [C, inspector H-07].
- **The DE-9 shell floats on the bench.** Without the case, the shell and screw posts of J602 (CHASSIS_DE9_A/_B) are not grounded: wear the wrist strap and do not touch them with a charged hand [D, HALL-RC2-OWN24]. Their only path to ground is the metal case, so the shell's ground (shell to case, shell to GND) is checked only with the case and its rear plate screwed to the posts (stage 8, gate G-PANEL). On the bench alone the shell reads open to GND, as planned (stage 0) [D, HALL-RC2-CHK-005].
- Relay contacts and inputs are for safety extra-low voltage only. Never connect mains. Keep test loads on J604 at or below 1 A, 30 V DC (the HALL Board rating, INC-HALL-DS r3.0); the TX2 contact rating is 2 A 30 V DC [D, TX2].
- Stage 7 warms the board: keep it below 85 °C, the top of the relay's ambient range [D, TX2], and let it cool before handling.
- The box power input (barrel, USB-C) and the Power Board 12 V limit of rc.1 are now matters of the Motherboard v1.0.0-rc.2 and Power Board test plans. Follow them before the HALL Board is fitted.
- ESD: wrist strap and grounded mat.

Table: J611 pins used by the bench supplies (rc.2 netlist; pin map unchanged from rc.1) {#tab-j611pins}

| J611 pin | Net | Bench use |
|---|---|---|
| 1, 2, 3, 4, 8, 11, 12, 16 | GND | supply return (use pin 1, and pin 16 for the 5 V return) |
| 9 | V3V3 | 3.3 V output |
| 13, 14 | PORT7 | 5 V output (both pins) |
| 15 | PORT9 | 12 V output (to WET12V through R650) |
| 5, 7 | I2C_SCL, I2C_SDA | I²C adapter only (stage 7, option a) |
| 6, 10 | DMX_TX, EXP_INT_N | not connected on the bench |

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks

1. **Look.** The back silkscreen reads “INCLUSIA HUB HALL v1.0.0-rc.2” [D]. Relays K670/K680: pin 1 (coil +) as drawn on the silk; the body marking shows the 5 V type (the footprint name in the design files reads “TX2-3V”; it is the same TX2 footprint for every coil, the part is TX2-5V C192257) [D, RC2_COPY_RECORD]. Diodes D630/D640/D670/D680: band (cathode) on pad 1 as drawn [D, copy record; inspector pre-order check C]. J602 DE-9 square to the tab edge and in the middle between J604 and J603 (layout of 24 Dec 2026). No solder bridges at U601, U603 and U604 (TSSOP, 0.65 mm pitch) or at the resistor arrays RN601–RN605 (0.5 mm pitch) [D, BOM]. This look is the only unpowered check of the D670/D680 polarity: a diode test across the 178 Ω coil cannot show it [C]. Step 1.7 checks it with power.
2. **J611, fitted by the owner on the underside.** J611 is the 2 × 8 female socket, 2.54 mm (rc.1 part C30734 [D, INC-HALL-DS r3.0]; record the part used). It is not in the JLC order [D, CHANGELOG rc.2]. Fit it exactly as INC-HALL-BG r3.0 describes (section “Parts the owner fits”, J611): box off and unpowered; the QWIIC lead (J301) plugged first if it will be used; the Motherboard's USB-A probe pads D+ and D− measured and polyimide tape put on the tops of J1906/J1907 (must); J611 into the HALL holes from the underside; the HALL Board plugged onto J610 and screwed down on the four 11 mm standoffs; two opposite corner pins soldered first, the seating checked, then the other 14 pins. Then remove the screws and lift the HALL Board off. Check: the socket body sits flat on the HALL underside with no gap or tilt; all 16 joints have full fillets on the top side; no bridges.
3. **Through-hole joints** (soldered by JLC: K670/K680, J601, J602 with its board locks and shell tabs, J603, J604, the jumper headers): full fillets, no bridges. **Lead length on the underside at most 2.5 mm** [E, plan of the Motherboard v1.0.0-rc.2 fit gate, which leaves at least 5.8 mm free under the HALL Board [C]]. Exception: the DE-9 J602 pin and board-lock tails, at most 3.2 mm below the board as the connector is made; they sit over the Motherboard USB-A sockets J1906/J1907 with 2.54 mm free under the pins and 1.34 mm under the board locks (worst case 1.30 mm and 0.10 mm), so the socket tops get polyimide tape in two layers, at most 0.15 mm in total [D, CONNFLY drawing; C, HALL-DEC-001, 24 Dec 2026]. A board lock touching a USB-A shell does no harm, as both are chassis; the signal pins must not touch. Do not cut the J602 pins or board locks; only a tail more than 3.2 mm below the board is cut back to 3.2 mm (check on the first unit). Record any other longer lead and ask before trimming. Every reflowed part is rated for at least 260 °C, so no reflow-damage check is needed beyond a normal look [D, inspector pre-order check B].
4. **Resistance, meter both polarities unless a polarity is given**, HALL Board not fitted to anything, jumpers out:

Table: Stage 0 resistance checks {#tab-s0}

| Between | Expected | Source |
|---|---|---|
| J611 pin 15 (PORT9), pins 13/14 (PORT7), pin 9 (V3V3), each to J611 pin 1 (GND) | not a short. A limit is OPEN: record the first board's values as the reference | [D, bench guide D0] |
| J611 pins 13 and 14 to TP601; pin 9 to TP602; pin 15 to TP606 (through R650, 0 Ω); pin 6 to TP607; pins 1, 2, 3, 4, 8, 11, 12, 16 to TP603 | below 1 Ω each: proves every J611 joint | [D, netlist] |
| J611 pin 5 to U601 pin 22 (SCL); pin 7 to U601 pin 23 (SDA); pin 10 to U601 pin 1 (EXP_INT_N) | below 1 Ω each | [D, netlist] |
| J601 pins 1, 2, 3 (DMX side) to GND | open: isolated side | [D, netlist] |
| J602 pin 5 (GND) to GND | below 1 Ω | [D, netlist] |
| J602 shell (pad 10 or 11) to GND | open, above 10 MΩ: the shell is on CHASSIS_DE9_A/_B, which have no part to GND on the HALL Board | [D, netlist of 24 Dec 2026; HALL-RC2-OWN24] |
| Board alone, socket fitted: J602 pad 10 (CHASSIS_DE9_A) to pad 11 (CHASSIS_DE9_B), and each screw post to pad 10 or 11 | below 1 Ω each: no copper joins the pads, the metal shell does. Whether the locks are joined to the shell inside the part is not in the drawing (OPEN): this reading settles it | [D, HALL-RC2-OWN24] |
| J602 pins 1, 4, 6, 7, 8 to GND and to each other | open: the hand-shake links R604, R605, R606, R608, R609 are not fitted. Pin 9 is not connected | [D, netlist; BOM check copy] |
| J604 NO–COM of each relay (pins 1–2, 4–5) | open (relay off) | [D, netlist] |
| J604 NC–COM of each relay (pins 2–3, 5–6) | null the meter leads first; at most 0.2 Ω, record the value (contact resistance 100 mΩ maximum per contact; two poles in parallel) | [D] TX2; [E] 0.2 Ω |
| Relay coil: K670 pin 1 to pin 12, K680 pin 1 to pin 12, red lead on pin 1 | 160–196 Ω (178 Ω ±10 % at 20 °C). About 64 Ω means a 3 V type is fitted: stop. **Record each value and the room temperature** as R_cold for stage 7 | [D] TX2-5V coil data; [C] limits |
| R671/R681: TP601 (PORT7) to K670 pin 1 and to K680 pin 1 | below 1 Ω (0 Ω link). About 43 Ω means the rc.1 part: stop | [D, BOM: C17888 0 Ω] |
| RN601: U601 pins 9, 10, 11, 13 (P05, P06, P07, P10) each to GND | 9.5–10.5 kΩ (4 × 10 kΩ, ±5 %). About 47 kΩ, or an open reading to GND, means the rc.1 array: stop | [D, BOM C25725; 4D02WGJ: J = ±5 %]; [C] limits |
| RN602: U601 pin 14 (P11) to GND; U601 pin 15 (P12) to TP602 (V3V3) | 9.5–10.5 kΩ each | [D, netlist; 4D02WGJ ±5 %] |
| RN603: U601 pin 20 (P17, revision strap) to TP602 (V3V3) | 9.5–10.5 kΩ. An open reading means RN603 is missing or not soldered | [D, netlist of 24 Dec 2026; 4D02WGJ ±5 %] |
| R670/R680 gate pull-downs: Q670 pin 1 to pin 2, Q680 pin 1 to pin 2 | about 100 kΩ (100 kΩ ±1 %); record. Below 90 kΩ is a finding | [D, BOM C25741; 0402WGF: F = ±1 %]; [E] 90 kΩ |

Readings on U601 pins go through the unpowered chip; use a meter range with a low test voltage. A small deviation there is recorded, not a fail.

5. **Diode test at the opto inputs (D630, D640).** D630 sits across the LED of opto U630, the other way round (cathode on the LED anode), and D640 across U640 [D, netlist: D630 pin 1 and U630 pin 1 on OPT1_A, D630 pin 2 and U630 pin 2 on OPT1_K; pin 1 = cathode]. Meter in diode-test mode, on U630 pins 1–2 and U640 pins 1–2 (or on the diode pads). Jumpers in or out make no difference to this reading [C, netlist].

Table: Stage 0 diode test {#tab-s0diode}

| Probes | Expected | Meaning of a wrong reading | Source |
|---|---|---|---|
| Red on pin 2 (OPT_K), black on pin 1 (OPT_A) | 0.40–0.72 V (D630 / D640 forward) | “OL”: diode missing or fitted the wrong way | [D] 1N4148W-7-F: 0.715 V maximum at 1 mA; [E] lower limit and meter current about 1 mA |
| Red on pin 1, black on pin 2 | higher than the first reading: the opto LED forward voltage, about 1 V at the meter current | about 0.6 V here with “OL” the other way: diode reversed (the input would never switch). LTV-357T-C: 1.2 V typical, 1.4 V maximum at 20 mA [D]; lower at a meter current of about 1 mA [E] | [D] LTV-357T-C; [E] |

6. **Jumpers** (shunts fitted by the owner) in the default INT position: JP630 and JP640 on 2–3, JP631 and JP641 on 2–3, JP632 and JP642 fitted [D, INC-HALL-DS r3.0].
7. **DE-9 (J602).** The flange sits flat against the board and its front is on the tab edge (design line y 125.78, the motherboard rear line) [D, CHANGELOG rc.2]. Both board locks and the shell tabs are soldered. The two 4-40 screw posts are present [D, CONNFLY drawing]. Record whether they unscrew and the length of their studs (not in the drawing, OPEN): in the box, they go through the rear plate into the socket and must span 1.30 mm [D, HALL-RC2-OWN24]. The panel fit is checked in stage 8.
8. **DMX lead**, buzz before first use: J601 pin 1 to XLR pin 3, pin 2 to XLR pin 2, pin 3 to XLR pin 1 [D, ORDER_NOTES]. There is no RS-232 lead on rc.2.
9. **Phoenix plugs and the rear edge** (J603, J604). On rc.2 both pin rows sit exactly 8.00 mm from the rear edge (y 120), so the header fronts are flush with the edge and a plug should seat fully [D, change list N1]. Before fitting plugs: the board edge face under J603/J604 is free of break-off-tab residue or burr; file it flush if needed. Push each plug (MC 1,5/x-ST-3,5, not -STF) fully home and check continuity from each screw terminal to the matching board net on every pin. With a wired, tightened plug, give a light tug along the cable and a side wiggle: continuity must hold on every pin throughout (beep or DMM min/max) [D, inspector phoenix-seat check, rc.1].

### Stage 1: first power, HALL Board alone on bench supplies

HALL Board on the bench, not on the motherboard. Jumpers in INT. Nothing on J601, J602, J603, J604. Supplies off; then set V3V3 to 3.30 V with a 30 mA limit, PORT7 to 5.00 V with a 150 mA limit, PORT9 to 12.0 V with a 20 mA limit [E, limits]. Connect the leads by @tab-j611pins and buzz each lead end to its test point (TP602, TP601, TP606, TP603) before switching on. Switch on V3V3 and PORT7 together; PORT9 last. Switch off in the reverse order.

Table: Stage 1 {#tab-s1}

| Step | Do | Expected | Source |
|---|---|---|---|
| 1.1 | V3V3 and PORT7 on | TP602 = 3.30 V, TP601 = 5.00 V (the supply values, within 50 mV); neither supply in current limit. Record both supply currents as this board's idle draw (no figure in this set: OPEN) | [E] 50 mV; OPEN |
| 1.2 | Listen and check J604 | no relay click; NC–COM closed on both relays (U601 pins are inputs after power-up, the gates are held low by 100 kΩ) | [D, INC-HALL-DS r3.0 timing] |
| 1.3 | TP604 (VISO) to TP605 (GNDISO) | 4.75–5.25 V (U602 from 5 V, SEL tied to VISO) | [D] CA-IS3092VW datasheet v1.10, section 7.8: 4.75 / 5 / 5.25 V at 0–130 mA |
| 1.4 | PORT9 on, J603 open | TP606 = 12.0 V; PORT9 current about 0 (leakage only): WET12V reaches only the open inputs | [D, netlist] |
| 1.5 | Short J603 pins 1–2 (INT mode) | PORT9 current about 5.4 mA; remove the short | [C, INC-HALL-DS r3.0] |
| 1.6 | All on, 1 minute | no part warm | [E] |
| 1.7 | **Each relay once, on the bench, before stage 2.** PORT7 limit stays at 150 mA. Connect the 1 kΩ gate resistor of stage 7 (b) from TP602 (V3V3) to the Q670 gate (Q670 pin 1); then remove it. Repeat with Q680 | K670 clicks and the PORT7 supply current rises by about 28 mA (25.5–31.2 mA); same for K680. A much larger rise, or the supply in current limit, means D670/D680 fitted the wrong way (it would sit straight across PORT7 with the relay on) or a short: stop | [D] TX2-5V 28.1 mA; [C] spread and diode case |

### Stage 2: on the Motherboard v1.0.0-rc.2, logic and I²C

Box off, motherboard unpowered as its test plan says. Fit the HALL Board on its four standoffs, connectors to the rear, all four screws in before power (gate G-J611).

**Before power, box unpowered, HALL Board fitted:** measure PORT9 (at TP606, through the 0 Ω link R650), PORT7 (TP601) and V3V3 (TP602) each to GND (TP603): no short through the mated J611/J610 pair. This catches a J611 fault after fitting [D, bench guide D0 step 3].

Then power the box as the Motherboard v1.0.0-rc.2 test plan sets for a first power-up, with its current limit (OPEN: values in that plan). Motherboard test firmware running, HALL revision setting at rc.2 (the firmware default) [D, supervisor ruling 21 Dec 2026].

Table: Stage 2 {#tab-s2}

| Check | Expected | Source |
|---|---|---|
| Box supply current with the HALL Board fitted, against the same box without it | rises by no more than the idle draw of stage 1; a large rise is a short: stop | [T] |
| TP601 (PORT7) to TP603 (GND) | 4.9–5.05 V | [D, bench guide A6, rc.1 box]; check against the Motherboard v1.0.0-rc.2 plan: OPEN |
| TP602 (V3V3) | 3.24–3.42 V | [D, bench guide B3, rc.1 box]; as above |
| TP606 (WET12V) | 12.0–12.34 V | [D, bench guide A6, rc.1 box]; as above |
| I²C scan of the main bus | 0x76 (U601) and 0x4D (U604) now answer, in addition to the motherboard's own devices | [D, CHANGELOG rc.2] |
| “HALL present” input on the motherboard (J610 pin 14, meets J611 pin 4 = GND) | low | [D, INC-HALL-DS r3.0] |
| Relays at power-up | off (no click) | [D, HALL-CHK-001 A4] |

Then write the U601 output registers to 0, and the configuration registers: **port 0 = 0xEC, port 1 = 0xFF** (1 = input) [D, CHANGELOG rc.2; firmware check 21 Dec 2026]. Port 1 is all inputs on rc.2. **Never set P11 as an output on rc.2.** On rc.1 it drove the eFuse; firmware drives it only when its HALL revision setting is rc.1 [D, supervisor ruling 21 Dec 2026].

Table: Stage 2, U601 input registers (contacts open, INT mode, outputs at 0) {#tab-s2regs}

| Pin | Use on rc.2 | Reads | Source |
|---|---|---|---|
| P00, P01 | relay drive outputs, at 0 | 0 | [C] |
| P02, P03 | contact inputs IN1_N, IN2_N (10 kΩ pull-up, contact open) | 1 | [C, netlist] |
| P04 | DMX_DE output, at 0 | 0 | [C] |
| P05, P06, P07, P10 | spare, 10 kΩ to GND (RN601) | 0 | [D, CHANGELOG rc.2]; [C, netlist] |
| P11 | spare input, 10 kΩ to GND (RN602) | 0 | [D, CHANGELOG rc.2] |
| P12 | spare input, 10 kΩ to V3V3 (RN602) | 1 | [D, CHANGELOG rc.2] |
| P13–P16 | spare, 10 kΩ to GND (RN602, RN603) | 0 | [C, netlist] |
| P17 | revision strap, 10 kΩ to V3V3 (RN603) | 1 | [D, netlist of 24 Dec 2026] |
| Whole ports | port 0 = 0x0C, port 1 = 0x84 | as listed | [C] |

A 1 on P05, P06, P07, P10 or P11, or a 0 on P12 or P17, is a fail: check RN601–RN603 (stage 0). Record TP615 (UARTB_RX, pulled up by R664) and TP614 (UARTB_TX, idle) against GND: both about the V3V3 level, record only [C, netlist; E, UART idle level].

### Stage 3: relays (TX2-5V)

Table: Stage 3 {#tab-s3}

| Step | Do | Expected | Source |
|---|---|---|---|
| 3.1 | P00 = 1 | K670 clicks; J604 pins 1–2 (NO1–COM1) closed, pins 2–3 (COM1–NC1) open | [D, netlist] |
| 3.2 | 5 V current rise with one relay on | about 28 mA (25.5–31.2 mA with the ±10 % coil spread at 20 °C); above 35 mA: stop (a short, or D670 fitted the wrong way) | [D] TX2-5V 28.1 mA, 178 Ω; [C] spread; [E] 35 mA |
| 3.3 | P00 = 0 | released; NC1–COM1 closed again | [D] |
| 3.4 | **Drain at release.** Scope on Q670 pin 3 (drain), ground spring on Q670 pin 2 (source, GND); DC coupled, 0.5 V/div with a DC offset of about −5 V (or 1 V/div), 1 ms/div, trigger on the rising edge. Switch P00 from 1 to 0 | the drain rises to the PORT7 level plus the forward drop of D670, about 5.8–5.9 V, then settles at PORT7. Pass: the peak is at most 1.2 V above the PORT7 level on the same capture. A peak of tens of volts means D670 is missing or open: stop. Keep the screenshot | [D] 1N4148W-7-F (the rc.2 diode): 0.855 V max at 10 mA, 1.0 V max at 50 mA, so about 0.93 V max at 28 mA [C]; [C] limit |
| 3.5 | Same with P01 for K680 (J604 pins 4–5–6; scope on Q680 pin 3, ground on Q680 pin 2) | as 3.1–3.4 | [D] |
| 3.6 | Both on, then switch the box off | both relays drop out | [D, HALL-DEC-001] |
| 3.7 | Box on again. Switch each relay on and off 10 times, then measure NO–COM (relay on) and NC–COM (relay off) of each, meter leads nulled | at most 0.2 Ω each time, and no change between the first and the last reading; record the values | [D] TX2 (100 mΩ maximum contact resistance); [E] 0.2 Ω |

### Stage 4: contact inputs

Unchanged from rc.1 (U630/U640, D630/D640, D631/D641, JP630–JP642 and J603 are the same parts and nets) [D, CHANGELOG rc.2].

Table: Stage 4 {#tab-s4}

| Step | Do | Expected | Source |
|---|---|---|---|
| 4.1 | INT mode (default jumpers): short J603 pins 1–2 | IN1_N (P02) reads 0; about 5.4 mA through the short | [C] |
| 4.2 | Open the short | P02 reads 1 | [C] |
| 4.3 | Same on J603 pins 3–4 for input 2 (P03) | as 4.1–4.2 | [C] |
| 4.4 | Box off. Move input 1 to EXT (JP630 1–2, JP631 1–2) and **remove JP632**; check that JP632 is out. Then connect the second bench supply at 24 V, limit 50 mA: + on J603 pin 1, − on pin 2. Box on | P02 reads 0; supply current about 11.4 mA | [C, HALL-CALC-002] |
| 4.5 | EXT mode, 5 V | P02 reads 0 (venue range 5–24 V). On paper the margin is large: about 1.9 mA into the LED needs a transfer ratio of about 17 %, and the LTV-357T-C gives about 150 % or more (INC-HALL-DS r3.0, limitation 11). A 1 at 5 V is a finding: stop and report | [T, ORDER_NOTES]; [C]; [D] LTV-357T-C |
| 4.6 | Disconnect the outside supply first; box off; then restore the INT jumpers (JP630/JP631 on 2–3, JP632 fitted) | never an outside voltage on an input in INT mode | [C, HALL-CHK-001 H-07] |
| 4.7 | Repeat 4.4–4.6 for input 2: JP640 1–2, JP641 1–2, JP642 removed; supply on J603 pin 3 (+) and pin 4 (−); restore JP640/JP641 on 2–3 and JP642 fitted afterwards | P03 reads 0; supply current about 11.4 mA at 24 V | [C, HALL-CALC-002] |

### Stage 5: RS-232 on the DE-9 (J602)

rc.2 has the DE-9 male (DTE) on the board. Only RXD (pin 2), TXD (pin 3) and GND (pin 5) are wired (the shell is on CHASSIS_DE9_A/_B, not GND); DCD (1), DTR (4), DSR (6), RTS (7) and CTS (8) end on 0 Ω options that are not fitted, and pin 9 is not connected [D, netlist; BOM check copy]. The firmware must therefore run channel A without hardware flow control. The path is SC16IS752 (U604, 0x4D) channel A, then SP3232E (U603), then J602 [D, CHANGELOG rc.2].

Table: Stage 5 {#tab-s5}

| Step | Do | Expected | Source |
|---|---|---|---|
| 5.1 | No plug on J602, channel A idle. J602 pin 3 (TXD) to pin 5 (GND) | negative (RS-232 mark level); record. Limit OPEN (SP3232E data not in this set) | [E]; OPEN |
| 5.2 | TP608 (RS232_TX, logic side) to GND, idle | about the V3V3 level (UART idle high); record | [E] |
| 5.3 | Fit the female loop-back plug (pins 2–3 joined; joins of 7–8 and 1–4–6 do no harm, those pins are open on the board). Firmware sends 100 bytes on channel A at 9600 baud 8N1 | the bytes come back unchanged, 100 of 100 | [T, HALL-REQ-001]; [D, netlist] |
| 5.4 | Remove the plug and send again | no bytes come back (proves the loop runs through the plug, not through a firmware echo) | [C] |
| 5.5 | Instead of the plug: a USB-to-RS-232 adapter on a PC, through a female–female null-modem cable (both ends are DTE) | text in both directions at 9600 8N1 | [T, HALL-REQ-001]; [C, both DTE] |

### Stage 6: DMX512

Unchanged from rc.1 (U602, J601, D601 and the isolation slots are the same) [D, CHANGELOG rc.2].

Table: Stage 6 {#tab-s6}

| Step | Do | Expected | Source |
|---|---|---|---|
| 6.1 | DMX_DE = 0 (default) | J601 A–B: driver off (high impedance) | [D, HALL-CHK-001] |
| 6.2 | DMX_DE = 1, no frames | idle “mark”: A above B | [D, bench guide D2] |
| 6.3 | Firmware sends DMX frames, 250 kbit/s 8N2, into a DMX tester or 120 Ω | the tester shows the channel values that were sent | [T, HALL-REQ-001] |
| 6.4 | DC voltage between J601 pin 3 (GNDISO) and GND while running (the resistance check is in stage 0, with power off) | floating: no fixed DC voltage, reading drifts with the meter | [D] |
| 6.5 | TP604 (VISO) to TP605 (GNDISO) | 4.75–5.25 V, close to the stage 1.3 value | [D] CA-IS3092VW datasheet v1.10 |

### Stage 7: relay pick-up when warm (gate G-RELAY-HOT)

**Why.** The TX2-5V picks up at 75 % of its rated voltage or less, 3.75 V, at 20 °C [D, TX2 coil data]. The coil is copper: its resistance rises by about 0.4 % per °C, and the pick-up voltage rises with it [D, Panasonic relay usage guidelines]. With the coil at 60 °C this gives about 3.75 V × 1.16 = 4.35 V [C]. The relay must still pull in at 4.50 V when warm, and at 4.60 V after a 1 h hot soak [D, supervisor rulings 21 Dec 2026, 18:09 and 18:11; CHANGELOG rc.2]. This is a margin check below Panasonic's ±5 % operating band, not an operating point.

**Set-up.** HALL Board off the motherboard, on the bench supplies of stage 1 (V3V3 3.30 V; PORT7 adjustable, limit 150 mA; PORT9 not needed). Nothing on J603. A meter on beep between J604 pins 1–2 (K670) or 4–5 (K680) shows pull-in. Switch the relay gate in one of two ways:

- (a) an I²C adapter on J611 pins 5 (SCL), 7 (SDA) and 1 (GND): write the U601 registers as in stage 2, then P00 or P01; or
- (b) leave U601 unconfigured (its pins are inputs after power-up [D, INC-HALL-DS r3.0]) and connect a 1 kΩ resistor [E] from TP602 (V3V3) to the Q670 gate (Q670 pin 1) or the Q680 gate (Q680 pin 1); remove it to switch off.

Table: Stage 7 {#tab-s7}

| Step | Do | Expected | Source |
|---|---|---|---|
| 7.1 | **Cold pick-up.** Board at room temperature (record it). PORT7 at 3.00 V, gate on. Raise PORT7 in 0.05 V steps until the relay pulls in (beep); record the voltage. Then lower it until the relay drops out; record | pull-in at 3.75 V or below. Drop-out 0.5 V or above (record only) | [D] TX2: pick-up ≤ 75 %, drop-out ≥ 10 % of 5 V at 20 °C; [E] step size |
| 7.2 | **Warm up.** PORT7 at 5.00 V, relay on. Warm the board in the warm space (board air at most 60 °C) until the coil resistance is at least 1.16 × R_cold of stage 0. Read it directly: switch PORT7 off and, within 5 s, measure K670 pin 1 to pin 12 with the red lead on pin 1, as in stage 0. The supply current alone (5.00 V divided by the supply current minus the idle draw of stage 1) is only a guide: the idle draw includes U602's isolated supply, which changes with temperature, and 1 mA of error is about 3.6 %, or about 9 °C [C] | coil at about 60 °C or more; record the time, air temperature and coil resistance. If 1.16 × R_cold is not reached, record the coil temperature reached [C: (R/R_cold − 1)/0.004 + room temperature]; how to judge a lower temperature is OPEN | [D] 0.4 %/°C; [C] |
| 7.3 | **Hot start at 4.5 V.** Gate off; set PORT7 to 4.50 V (at TP601); gate on within 2 s. Repeat 10 times; between tries, re-warm at 5.00 V for 1 minute if the coil resistance falls below 1.16 × R_cold | the relay pulls in every time: 10 of 10 | [D, ruling 21 Dec 2026]; [E] timing |
| 7.4 | **Hot pick-up voltage.** Right after 7.3, coil still warm: gate on at 3.50 V and raise in 0.05 V steps as in 7.1 | pull-in at 4.50 V or below; about 4.35 V expected at a 60 °C coil | [C] |
| 7.5 | **Hot soak at 4.6 V.** Relay on at 5.00 V for 1 hour in the warm space (coil hot); then gate off, set PORT7 to 4.60 V, gate on within 2 s; repeat 10 times | the relay pulls in every time: 10 of 10 | [D, supervisor ruling 21 Dec 2026: TX2-4.5V C3024411 out of stock at JLC and LCSC, so TX2-5V stays] |
| 7.6 | Repeat 7.1–7.5 for K680 | as above | [D] |

If a relay fails 7.3, 7.4 or 7.5: stop and report to the supervisor with the readings. Panasonic's own note for a 5 V transistor drive is to use the 4.5 V coil type [D, TX-TH sheet, note 2]; any change is a design decision, not a bench step (OPEN).

### Stage 8: complete box

HALL Board on the Motherboard v1.0.0-rc.2 in the box, rear panel fitted. The rear panel for rc.2 needs a DE-9 opening, no barrel or USB-C opening, and Phoenix openings moved by about 0.1–0.2 mm (N1); the panel revision is on the Enclosure to-do list (OPEN) [D, CHANGELOG rc.2]. Since 24 Dec 2026 the two J602 screw posts hold the rear plate. Order of assembly: HALL Board on its four standoffs with the screws loose; rear plate on; the two posts out of J602, through the plate and back into the socket, finger-tight, with the gap between plate and flange filled by shims; then the four HALL screws; the XLR sockets last [D, HALL-RC2-OWN24].

Once, with the rear panel fitted:

- Plug and unplug each Phoenix plug. The panel opening must not push a plug off-axis or hold it short.
- Measure with the Motherboard connected and no cable plugged in: a J602 screw post to the case below 1 Ω; J602 shell to GND (TP603) about 0.5 MΩ (the two 1 MΩ resistors of the Motherboard v1.0.0-rc.2 in parallel) [D, HALL-RC2-OWN24]. A reading below 1 kΩ means that the shell touches GND somewhere: stop [E].
- Fit a DE-9 cable plug and turn its jack screws finger-tight into the posts. The plug must seat fully home through the panel opening.
- With the DE-9 plug in place, plug two USB-A plugs into the Motherboard rc.2 sockets J1906/J1907 under the DE-9 tab. All three plugs must seat fully at the same time. The rear-panel openings take plug bodies up to about 16 × 8 mm; the sockets are 18 mm apart, so two such plugs fit side by side on paper [C, HALL-DEC-001]. Before the panel is fitted, look from the side: the DE-9 pin tails and board-lock rivets on the HALL underside do not touch the taped USB-A socket bodies (on paper 2.54 mm under the pins and 1.34 mm under the board locks; worst case 1.30 mm and 0.10 mm) [C, HALL-DEC-001, 24 Dec 2026]. The signal pins must not touch; a board lock touching a shell does no harm (both chassis).
- Run gate G-THERM.

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not. Each has a fallback.

Table: Bench gates {#tab-gates}

| Gate | Set-up | Pass | Fallback |
|---|---|---|---|
| G-J611 | Stage 0 step 2 and stage 2: HALL Board fitted on the Motherboard v1.0.0-rc.2 | J611 square on the underside; the HALL Board seats flat on all four standoffs; J611 does not bind; no gap at any standoff; all 16 J611 continuity checks pass | Re-seat J611: reflow its pins with the HALL Board mated and screwed down |
| G-RELAY-HOT | Stage 7, both relays, both boards | 10 of 10 pull-ins at 4.50 V with the coil at about 60 °C (resistance ≥ 1.16 × R_cold); hot pick-up ≤ 4.50 V; 10 of 10 pull-ins at 4.60 V after a 1 h hot soak | Supervisor decision (for example the 4.5 V coil type, Panasonic note [D]); none defined yet |
| G-THERM | Closed box, 1 h, both relays on; then a temperature reading on both relay bodies (infrared camera or thermocouple) and a relay off/on at the box's own PORT7 | both relays pull in again at once; record the relay body temperature. If it is above the coil temperature reached in stage 7, repeat stage 7 at that temperature. No HALL Board part hot to the touch. No thermal model exists for rc.2 (OPEN) | Owner decision (none defined yet) |
| G-PANEL | Stage 8 with the rc.2 rear panel, J602 posts through the plate | Phoenix plugs, the DE-9 plug and two USB-A plugs in J1906/J1907 seat fully together; the posts hold the plate finger-tight and the cable's jack screws reach into them; shell to case below 1 Ω, shell to GND about 0.5 MΩ; polyimide tape on J1906/J1907 and no HALL metal touches them | Enclosure change, or a Motherboard rc.2 layout change (supervisor) |

### Review checks (planned)

Table: Review checks from the design and order reviews {#tab-review}

| ID | Test | Pass |
|---|---|---|
| R-RAILS | After JLC assembly: look at the board edges where the rails were broken off | no stub at the DE-9 tab or at the J603/J604 faces; the plugs seat fully |
| R-LEADS | Before the first fit on the motherboard: lead length of every through-hole part on the underside | at most 2.5 mm [E, fit-gate plan]; J602 (DE-9) tails at most 3.2 mm [D; C] |
| R-ALARM | Fire-alarm input (input 1 or 2 as chosen): open the contact | the firmware enters the alarm state and latches until staff reset it [T, owner 7 Dec 2026] |

## Record per board and pass decision {#sec-tp-record}

A board passes when every row of stages 0–7 is inside its limit; rows marked “record only” are kept for the test report and do not decide a pass. Gates are recorded per design, on at least one board; G-J611 and G-RELAY-HOT on both boards. Keep scope screenshots of stage 3.4 (both relays). Name raw files `HALL-<serial>-<stage or gate>-<yyyymmdd>-<n>` and keep them with the test report.

## Differences from revision 1.9 (rc.1) {#sec-tp-diffs}

Table: What changed against INC-HALL-TP revision 1.9, and why {#tab-diffs}

| Item in revision 1.9 | Revision 2.0 (rc.2) | Why |
|---|---|---|
| Stage 1 USB-C start (gate T-PD-DB), stage 2 barrel input | Removed. New stage 1: first power on bench supplies through J611 | Power input moved to the Motherboard v1.0.0-rc.2 [D, CHANGELOG rc.2] |
| Gates T-PD-START, T-PD-EFOFF, T-PD-HANDOVER, T-PD-HOT24, G-CAPMIS; review check R-CROSS | Removed | U605, U606, U690 and the Power Board leads are gone |
| Power Board 12 V limit (C139/C140) and stage 8 row S8-0 | Removed from this plan | No input on the HALL Board reaches the Power Board now; the limit lives in the Motherboard v1.0.0-rc.2 and Power Board plans |
| Test points TP601–TP615 | TP601–TP608, TP614, TP615 (@tab-tp) | TP609–TP613 were on removed nets [D, netlist] |
| Stage 0: VIN1, GND_IN1, GND_IN2 resistance rows; Micro-Fit and RS-232 lead buzz | Removed. Added: J611 continuity per pin, DE-9 pins, coil resistance, R671/R681, RN601, RN602, R670/R680, diode test at D630/D640 | Parts removed; the four extra checks of the decision log (17 Dec 2026) adapted to rc.2 (change list section 6) |
| Stage 0 step 3: parts without a published reflow rating, unbaked relays | Normal look only; lead length on the underside | Every reflowed part rated ≥ 260 °C; relays are through-hole now [D, inspector pre-order check] |
| J611 fitted by JLC | J611 fitted by the owner, mated to J610 (stage 0 step 2) | Owner, 21 Dec 2026; JLC Economic is top side only |
| Relay current about 47 mA (3 V coil + 43 Ω) | about 28 mA (5 V coil, 0 Ω) | TX2-5V [D] |
| — | Stage 3.4: drain voltage at release; stage 7 and gate G-RELAY-HOT | Decision log 17 Dec 2026; supervisor ruling 21 Dec 2026 |
| U601 configuration port 1 = 0xFD; P05, P11, P12 as PD/eFuse/barrel lines | Port 1 = 0xFF; spare pins read P05/P06/P07/P10/P11 = 0, P12 = 1; P11 never driven | CHANGELOG rc.2; firmware check 21 Dec 2026 |
| Stage 6 RS-232 through the J602 lead to a panel DE-9 | Stage 5 on the on-board DE-9, with a no-plug check | J602 is a DE-9 on the board [D, CHANGELOG rc.2] |
| G-THERM on U606 (model 65.7 °C) | G-THERM on the relays; no model (OPEN) | U606 removed |
| Rear-panel check: barrel adapter type | Rear-panel check: DE-9 and Phoenix plugs (gate G-PANEL) | Barrel removed; new DE-9 opening |

Revision 3.0 (layout of 24 Dec 2026): stage 0 checks the shell on CHASSIS_DE9_A/_B (open to GND; board alone with the socket fitted, pad 10 to pad 11 below 1 Ω through the shell; posts to the pads) and RN603 to V3V3; stage 2 reads P17 = 1 (port 1 = 0x84); stage 5 counts pin 5 alone as ground; stage 8 and gate G-PANEL follow the panel mount with the posts through the plate, with shell-to-case and shell-to-GND readings; a safety note for the floating shell on the bench [D, HALL-RC2-OWN24].

## Annex A: Blank log {-}

Copy one log per board. Write the board serial number, date, room temperature and operator above the table. “Reading”, “Pass” and “Instrument / file” say “pending” until the step is done.

Table: Log template {#tab-log}

| Step | Quantity | Predicted | Limit | Reading | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| S0 | J611 square, 16 joints (owner-fitted) | flat, full fillets | flat, no bridges | pending | pending | pending |
| S0 | Underside lead length, maximum (J602 tails apart) | ≤ 2.5 mm | ≤ 2.5 mm; J602 ≤ 3.2 mm | pending | pending | pending |
| S0 | J611 PORT9 / PORT7 / V3V3 to GND | not a short | OPEN: record as reference | pending | pending | pending |
| S0 | J611 continuity, 16 pins to their nets | below 1 Ω | below 1 Ω | pending | pending | pending |
| S0 | J601 to GND | open | open | pending | pending | pending |
| S0 | J602 pin 5 to GND; shell to GND; pad 10 to pad 11 and posts to pads; pins 1, 4, 6, 7, 8 open | < 1 Ω / open / < 1 Ω / open | < 1 Ω / > 10 MΩ / < 1 Ω / open | pending | pending | pending |
| S0 | Relay NC–COM, both relays (leads nulled) | about 0.05 Ω | at most 0.2 Ω; record | pending | pending | pending |
| S0 | Coil resistance K670 / K680 (R_cold) and room temperature | 178 Ω | 160–196 Ω | pending | pending | pending |
| S0 | TP601 to K670 / K680 pin 1 (R671/R681) | 0 Ω | below 1 Ω | pending | pending | pending |
| S0 | RN601: U601 pins 9, 10, 11, 13 to GND | 10 kΩ | 9.5–10.5 kΩ | pending | pending | pending |
| S0 | RN602: U601 pin 14 to GND; pin 15 to V3V3 | 10 kΩ | 9.5–10.5 kΩ | pending | pending | pending |
| S0 | RN603: U601 pin 20 (P17) to V3V3 | 10 kΩ | 9.5–10.5 kΩ | pending | pending | pending |
| S0 | R670 / R680, gate to source | 100 kΩ | record; below 90 kΩ is a finding | pending | pending | pending |
| S0 | Diode test D630 / D640, red on pin 2 | 0.6 V | 0.40–0.72 V | pending | pending | pending |
| S0 | Diode test D630 / D640, red on pin 1 | about 1 V | higher than the reading above | pending | pending | pending |
| S0 | DMX lead buzzed | as listed | as listed | pending | pending | pending |
| S0 | Phoenix plugs: continuity under tug | holds | holds on every pin | pending | pending | pending |
| S1 | Idle current, V3V3 / PORT7 (bench) | OPEN | record as reference | pending | pending | pending |
| S1 | TP601 / TP602 / TP606 on bench supplies | 5.00 / 3.30 / 12.0 V | within 50 mV of the supply | pending | pending | pending |
| S1 | TP604 VISO to TP605 | 5.0 V | 4.75–5.25 V | pending | pending | pending |
| S1 | Each relay once on the bench (step 1.7), PORT7 current rise | 28 mA | 25.5–31.2 mA, no current limit | pending | pending | pending |
| S2 | No short through the mated J611/J610 (box off) | no short | no short | pending | pending | pending |
| S2 | PORT7 (TP601) | 5.0 V | 4.9–5.05 V | pending | pending | pending |
| S2 | V3V3 (TP602) | 3.3 V | 3.24–3.42 V | pending | pending | pending |
| S2 | WET12V (TP606) | 12.0 V | 12.0–12.34 V | pending | pending | pending |
| S2 | I²C 0x76, 0x4D | answer | answer | pending | pending | pending |
| S2 | U601 port 0 / port 1 inputs | 0x0C / 0x84 | P05, P06, P07, P10, P11 = 0; P12 = 1; P17 = 1 | pending | pending | pending |
| S3 | Relay 1 / relay 2 switch | NO closed | NO closed | pending | pending | pending |
| S3 | 5 V current per relay | 28 mA | below 35 mA | pending | pending | pending |
| S3 | Drain peak at release, Q670 / Q680 | about 5.8–5.9 V | at most PORT7 + 1.2 V | pending | pending | pending |
| S3 | Contact resistance after 10 cycles (leads nulled) | about 0.05 Ω | at most 0.2 Ω, stable | pending | pending | pending |
| S4 | Input 1 / input 2, INT short | reads 0 | reads 0 | pending | pending | pending |
| S4 | Input 1 / input 2, EXT 24 V current | 11.4 mA | record only | pending | pending | pending |
| S4 | Input 1, EXT 5 V | reads 0 | reads 0 | pending | pending | pending |
| S5 | J602 pin 3 idle level | negative | record (OPEN limit) | pending | pending | pending |
| S5 | RS-232 loop-back with plug / without plug | 100/100 / none | 100/100 / none | pending | pending | pending |
| S6 | DMX frames on the tester | as sent | as sent | pending | pending | pending |
| S7 | Cold pick-up K670 / K680 | ≤ 3.75 V | ≤ 3.75 V | pending | pending | pending |
| S7 | Coil resistance when warm, and coil temperature | ≥ 1.16 × R_cold | ≥ 1.16 × R_cold | pending | pending | pending |
| S7 | Hot start at 4.50 V, K670 / K680 | 10 of 10 | 10 of 10 | pending | pending | pending |
| S7 | Hot pick-up K670 / K680 | about 4.35 V | ≤ 4.50 V | pending | pending | pending |
| S7 | Pull-in at 4.60 V after 1 h hot soak, K670 / K680 | 10 of 10 | 10 of 10 | pending | pending | pending |
| G | G-J611: seating on the standoffs | flat, no gap | flat, no gap | pending | pending | pending |
| G | G-THERM: relay body temperature after 1 h, re-pull-in | record | pulls in; record | pending | pending | pending |
| G | G-PANEL: Phoenix, DE-9 and two USB-A plugs together; HALL underside over the taped USB-A sockets | seat fully; no contact | seat fully; tape in place, no metal contact | pending | pending | pending |
| R | R-RAILS, R-LEADS, R-ALARM | as @tab-review | as @tab-review | pending | pending | pending |

## Colophon {-}

- **Document**: INC-HALL-TP revision 3.0, Preliminary, 2026-12-27, for HALL Board v1.0.0-rc.2. Revision 1.9 stays the plan for the rc.1 boards.
- **Source**: `docs_rc2/src/INC-HALL-TP.md`, made into HTML and PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Design sources**: CHANGELOG_HALL_v1.0.0-rc.2.md, RC2_CHANGE_LIST_2026-12-21.md, RC2_COPY_RECORD_2026-12-21.md, NEXT_REV_HALL.md, the rc.2 check package `rc2_check_2026-12-21` (netlist, pick-and-place, BOM check copy) and the datasheet extracts of `datasheets/hall_rc2_20261221` (Panasonic TX2-5V and TX catalogue ASCTB18E, Diodes Inc 1N4148W-7-F, UNI-ROYAL 4D02WGJ and 0402WGF, CONNFLY DS1037-09M), the Lite-On LTV-357T-C datasheet and the Chipanalog CA-IS3092VW datasheet version 1.10 (`datasheets/hall_r21_20261223`).
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Bring-up and Test Plan* (INC-HALL-TP, revision 3.0). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed the rc.1 revisions of these documents on 13 Dec 2026; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published. Revision 3.0 was approved on 27 Dec 2026; revision 2.1 was approved on 24 Dec 2026 and revision 2.0 on 21 Dec 2026. rc.2 is not yet ordered; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
