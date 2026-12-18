---
doc_id: INC-HALL-DS
title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet"
subtitle: "Connectors, ratings, power inputs, hall-control interfaces and mechanical data of the Inclusia Hub HALL Board v1.0.0-rc.1"
doc_type: Board datasheet
board: "HALL Board"
board_version: "v1.0.0-rc.1"
applies_to: "HALL Board v1.0.0-rc.1 (order files rev2b, 11 Dec 2026)"
revision: "1.9"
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
  The HALL Board sits on top of the Inclusia Hub motherboard, at the back panel. It brings the two power inputs of
  the box in (a DC barrel jack and a USB-C Power Delivery port) and passes them to the Power Board, and it connects
  the Hub to the cinema hall: DMX512 for the lights, RS-232 for the projector, two contact inputs and two relay
  contacts. This is a pre-production design: every number here is calculated, estimated or taken from a datasheet.
  Nothing is measured yet.
keywords: [datasheet, HALL Board, USB-C PD, DMX512, RS-232, relay, opto input, open hardware, accessibility, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: J611/J610 numbering, J604 part identity, change-over direction, U605 over-voltage wording, contact-input isolation, PD_PLUG meaning, schematic text errata, STEP file", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: UART count on J611, live-backup physics, contact-input wiring and long-run rule, opto margin at 5 V (OPEN), TVS2200 wording, J608 return path, Power Board 12 V limit, XLR isolation note, abbreviation table, figure text versions, public and internal sources, approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); schematic text notes corrected (RN601 47k, eFuse about 100 ms, relay 46.6 mA), so limitation 12 is now the rear-connector limitation (straight barrel plug, Phoenix grip); isolation slots on record [D]; C422 not fitted on the first motherboard (new free height OPEN)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: Power Board 12 V limit: wording aligned with INC-PWR-TP; withdrawn before release, because the parts change was not yet proven", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Power Board 12 V limit: it ends when C139 and C140 are confirmed as the 50 V parts in the final parts list of the order, or replaced. The parts list shows the 50 V parts (checked on 15 Dec 2026); the check on delivery stays. The limit itself is unchanged", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-17, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-18, status: Preliminary, change: "Wording of the note on pictures of the board; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
  - {id: INC-HALL-BG, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Build and Ordering Note", rev: "1.9"}
  - {id: INC-HALL-PB, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-PWR-DS, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet (receives the two inputs on J1 and J2)", rev: "1.6"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

> [!IMPORTANT] **Status: ordered 2026-12-13; under development; no measured values.** Values carry a source marker: [C] calculated, [E] estimated or simulated, [D] from a part datasheet or design document, [T] target. There are no [M] measured values yet. Each marker names an evidence ID (for example HALL-CALC-001); Annex A lists them, and the analysis report INC-HALL-AR gives the details.

### Description

The Inclusia Hub is an open-source box for cinemas. It lets each person in the audience choose their own sound, audio description, subtitles or language on their own phone, earbuds or hearing aids. The HALL Board is the box's link to the cinema hall and its power entry. It is a stacked board: it sits 11.04 mm above the motherboard on four standoffs, behind the back panel, and plugs into the motherboard through one 2 × 8 socket on its underside.

It has two jobs:

1. **Power entry.** A DC barrel jack (input 1, 12–24 V) and a USB-C Power Delivery port (input 2, 20 V from a charger of 60 W or more) are on the HALL Board's rear edge. The HALL Board passes each input, with its own return wire, to the Power Board's two inputs. The USB-C side negotiates 20 V and switches it through a protected electronic fuse.
2. **Hall control.** DMX512 out for the house lights (isolated), RS-232 for the projector, two opto-coupled contact inputs (one is the venue's fire-alarm input; isolated only in EXT mode, see @sec-jumpers) and two relay contacts. The motherboard's processor drives them over I²C, one shared interrupt line and one UART transmit line (DMX_TX); RS-232 runs through the I²C UART bridge on the HALL Board.

The HALL Board has no processor and no firmware of its own: nothing on it needs programming [D, HALL-CHK-001].

> [!NOTE] **No picture of the board in this document.** The 3D model of the board is published as `Inclusia_HALL_Board_v1.0.0-rc.1_STEP.zip` (EasyEDA Pro export; U605 has no 3D model and is missing from it); pictures of the board are on the project page. This document shows the outline drawing (@fig-outline) and the block diagram (@fig-block). The schematic is published as `Inclusia_HALL_Board_v1.0.0-rc.1_SCH.pdf`.

### Features

- Input 1: DC barrel 5.5 × 2.5 mm, centre positive, 12–24 V, jack rated 5 A at 24 V [D, BOM]; passed straight to the Power Board on its own pair of wires.
- Input 2: USB-C sink (TPS25730D) set by resistors to ask for 20 V at 3 A, with a TVS2200 surge clamp and a TPS259470A eFuse: on between 18.0 V and 22.0 V, current limit 4.04 A typical (about 3.6–4.4 A with the datasheet spread) [C, HALL-CALC-002].
- Barrel-voltage flag: a TPS3700 tells the firmware when the barrel is at or above about 21–22 V, so USB-C can stay live as a hot backup [C, HALL-DEC-001 S-69n].
- DMX512 transmitter: CA-IS3092VW isolated RS-485 driver with built-in isolated supply, chip rated 5 kVrms for 1 min (UL 1577) [D] (a rating of the chip, not of the board; no hi-pot test is planned), SM712 surge clamp, 3-pin lead to the panel XLR-5F.
- RS-232 (DTE, TX/RX/GND): SC16IS752 I²C-to-UART bridge at 0x4D and SP3232E driver, 2 × 5 header to the panel DE-9.
- Two opto-coupled contact inputs (LTV-357T), set by jumpers: INT (default) for a floating dry contact with internal 12 V wetting, the − terminal tied to the box ground and the + terminal fed from the box 12 V through two 1 kΩ resistors and the opto LED; or EXT for an external 5–24 V signal, isolated by the opto-coupler. Bidirectional 28 V TVS on each.
- Two relay contacts, change-over (NO/COM/NC), Hongfa HFD4/3-SR, both poles in parallel; for safety extra-low voltage only.
- I²C status and control: TCA9539 I/O expander at 0x76.
- 104.6 × 56.3 mm, 4 layers, ENIG; 113 parts assembled by JLCPCB on both sides; open hardware under CERN-OHL-S-2.0.

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | Connector | What it does |
|---|---|---|
| Barrel input (IN1) | J605 to J606 | The usual 12–24 V adapter of the box |
| USB-C PD input (IN2) | J607 to J608 | Runs the box from a laptop-style USB-C charger of 60 W or more; with a 24 V barrel it is a live backup |
| DMX512 out | J601 | House lights: dim, raise, or full light on a fire alarm |
| RS-232 | J602 | Projector control (protocol chosen per venue) |
| Contact inputs 1 and 2 | J603 | Input from the venue, for example the fire alarm (open contact = alarm, by firmware); a floating contact in INT mode, any 5–24 V signal in EXT mode |
| Relay contacts 1 and 2 | J604 | Switch a venue signal, for example a "show running" lamp; contacts drop out when the box loses power |

The fire-alarm input works alongside the venue's own fire safety and never replaces it. What the Hub does on an alarm (mute programme sound, house lights to full by DMX, relays to their alarm state, a message on the screen and the phones, pause the film) is a firmware function, decided by the owner on 7 Dec 2026 [D, HALL-REQ-001].

### Block diagram

![Block diagram of the HALL Board in two bands, hall control above and power inputs below; the text version below the figure gives the same content](figures/block_diagram.svg)

Figure: Block diagram of the HALL Board {#fig-block}

**Text version of @fig-block.**

- Supplies from the motherboard through J611: 5 V (P1_MB), 3.3 V (V3V3) and 12 V (PORT9).
- Signals from the motherboard through J611: the I²C bus, the shared interrupt EXP_INT_N and the DMX transmit line DMX_TX.
- The I²C bus reaches two chips: U601 (TCA9539 expander, address 0x76) and U604 (SC16IS752 UART bridge, address 0x4D).
- DMX_TX feeds U602 (isolated RS-485 driver); its output, with an SM712 clamp, goes to J601. U601 switches the driver on (DMX_DE).
- UART A of U604 feeds U603 (SP3232E RS-232 driver) and J602.
- U601 drives the relay transistors of K670 and K680 (contacts on J604) and reads the two opto-couplers U630 and U640 (inputs on J603).
- Power input 1: the barrel J605 is wired straight to J606 and the Power Board's J1; a TPS3700 on the barrel line sets the flag VIN1_HI.
- Power input 2: the USB-C port J607 goes through the TVS2200 clamp, the TPS25730D sink and the TPS259470A eFuse to J608 and the Power Board's J2.
- U601 reads the USB-C status lines and the eFuse fault, and can switch the eFuse off.

### Compatibility

Table: What this datasheet revision fits {#tab-compat}

| Item | Value |
|---|---|
| Board version | v1.0.0-rc.1 (back silkscreen “INCLUSIA HUB HALL v1.0.0-rc.1”) |
| Order files | rev2b: `HALL_gerber.zip`, `HALL_BOM_JLC.csv` (55 lines, 113 parts), `HALL_CPL_JLC.csv`, in the order package of 11 Dec 2026 (SHA-256 starts `cadc7d6078cf6f57`) |
| Motherboard interface | J611 mates with motherboard J610 (2 × 8, 2.54 mm), pin map in @tab-j611; four standoff holes at the positions in @tab-mech. The motherboard keeps these items frozen for the HALL Board [D, HALL-DEC-001, 12 Dec 2026] |
| Power Board interface | J606 to Power Board J1, J608 to Power Board J2 (INC-PWR-DS) |
| Firmware interface | I²C map and expander ports in @sec-firmware; firmware rules 47 (USB-C power gate) and 48 (HALL present) of the motherboard firmware brief [D, HALL-DEC-001] |

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (pin numbers and nets from the schematic netlist, HALL-NET-001) {#tab-conn}

| Ref | Part (LCSC) | Use |
|---|---|---|
| J601 | 3-pin 2.5 mm wafer header, XH-compatible (BOM text B3B-XH-A; LCSC C144394) | DMX512 out: 1 DMX_A (Data+), 2 DMX_B (Data−), 3 GNDISO (isolated common) |
| J602 | 2 × 5 box header, 2.54 mm (C5665) | RS-232 to the panel DE-9 (@tab-j602) |
| J603 | Phoenix MC 1,5/4-G-3,5, 4 pins, item 1844236 (C480590) | Contact inputs: 1 IN1+, 2 IN1−, 3 IN2+, 4 IN2− |
| J604 | Phoenix MC 1,5/6-G-3,5, 6 pins, item 1844252 (C3580663; the footprint is named DB2ERC-3.5-6P) | Relay contacts: 1 NO1, 2 COM1, 3 NC1, 4 NO2, 5 COM2, 6 NC2 |
| J605 | DC-005-5A-2.5 barrel jack (C381115) | Input 1: pin 1 centre = VIN1 (+), pins 2/3 sleeve = GND_IN1 |
| J606 | Molex Micro-Fit 3.0 43650-0215, 2 pins, vertical (C293740) | To Power Board J1: pin 1 VIN1 (+), pin 2 GND_IN1 |
| J607 | USB-C receptacle HRO TYPE-C-31-M-12 (C165948) | Input 2: VBUS, CC1 (A5), CC2 (B5), GND; shell on GND_IN2. Power only, no data lines |
| J608 | Molex Micro-Fit 3.0 43650-0215 (C293740) | To Power Board J2: pin 1 VIN2 (+), pin 2 GND_IN2 |
| J611 | 2 × 8 female socket, 2.54 mm (C30734), **on the underside** | To motherboard J610 (@tab-j611) |
| JP630–JP632, JP640–JP642 | 1 × 3 and 1 × 2 pin headers, 2.54 mm | Contact-input mode jumpers (@tab-jumpers) |

> [!WARNING] J611 has no key. Turned by 180°, the 2 × 8 socket still plugs in and puts the 12 V line on ground. Only the four standoffs, which are not placed symmetrically, prevent it [C, HALL-CHK-003]. Screw all four standoff screws in before any power, and never plug or unplug J611 with the box on.

### J611 motherboard socket {#sec-j611}

Table: J611 pin map, with the motherboard pin each one meets. The numbering is reversed across the pair: J611 pin p mates with J610 pin 16 − p (odd p) or 18 − p (even p); every mated pair carries the same net (checked 16/16 by net and pad position, HALL-CHK-001, HALL-CHK-003) {#tab-j611}

| J611 pin | Signal | Mates with J610 pin |
|---|---|---|
| 1 | GND | 15 |
| 2 | GND | 16 |
| 3 | GND | 13 |
| 4 | GND (meets the motherboard's HALL_PRES_N) | 14 |
| 5 | I2C_SCL | 11 |
| 6 | DMX_TX (UART from the motherboard processor, 3.3 V logic) | 12 |
| 7 | I2C_SDA | 9 |
| 8 | GND | 10 |
| 9 | V3V3 (3.3 V from the motherboard) | 7 |
| 10 | EXP_INT_N (open drain, shared interrupt) | 8 |
| 11 | GND | 5 |
| 12 | GND | 6 |
| 13 | P1_MB (5 V from the motherboard) | 3 |
| 14 | P1_MB | 4 |
| 15 | PORT9 (12 V from the motherboard, Power Board port P9) | 1 |
| 16 | GND | 2 |

> [!WARNING] Never wire a test lead or harness between J611 and J610 by matching pin numbers: J610 pin 1 is the 12 V line, J611 pin 1 is ground. Use the third column.

The motherboard reads its J610 pin 14 (HALL_PRES_N), which meets J611 pin 4 (ground on the HALL Board), as “HALL fitted” [D, HALL-CHK-003].

### J602 RS-232 header {#sec-j602}

Table: J602 pins (netlist). Only TXD, RXD and GND are wired; the hand-shake lines end on 0 Ω options that are not fitted (R604–R606, R608, R609) {#tab-j602}

| J602 pin | Signal | DE-9 pin by function (DTE, male) |
|---|---|---|
| 3 | RXD (into the HALL Board) | 2 |
| 5 | TXD (out of the HALL Board) | 3 |
| 9 | GND | 5 |
| 1, 2, 4, 6, 7 | DCD, DSR, RTS, CTS, DTR: open | 1, 6, 7, 8, 4 |
| 8, 10 | not connected | not used |

The ribbon from J602 to the panel DE-9 must take J602 pin 3 to DE-9 pin 2, pin 5 to pin 3 and pin 9 to pin 5. The common IDC-10 to DE-9 adapters wire them in the order 1, 6, 2, 7, 3, 8, 4, 9, 5, which gives this map [E]; buzz the lead before use (INC-HALL-TP stage 0).

### Contact-input jumpers {#sec-jumpers}

Table: Mode jumpers per input (input 1: JP630/JP631/JP632; input 2: JP640/JP641/JP642) {#tab-jumpers}

| Mode | JP630 / JP640 | JP631 / JP641 | JP632 / JP642 |
|---|---|---|---|
| **INT: dry contact, internal 12 V wetting (default)** | 2–3 | 2–3 | fitted |
| EXT: the venue supplies 5–24 V | 1–2 | 1–2 | open |

Source: ORDER_NOTES “Opto-input jumpers” [D]. Six 2.54 mm shunts per board; they are not part of the JLC order (INC-HALL-BG).

> [!CAUTION] Never apply an outside voltage to an input that is in INT mode. With the 12 V wetting fitted and −24 V applied from outside, up to 36 V lies across the two 1 kΩ 1206 resistors of that input: about 0.32 W in each 0.25 W part [C, HALL-CHK-001 H-07].

In INT mode the − terminal (J603 pin 2 or 4) is the box ground itself, through JP632/JP642. The + terminal (pin 1 or 3) reaches the 12 V only through the two 1 kΩ resistors and the opto LED, so a + terminal shorted to earth draws about the same 5.4 mA as a closed contact; the 12 V line itself is never on a terminal [D, HALL-NET-001; C]. Use INT only for a volt-free contact next to the box; bring a long venue run, or any signal referred to another ground, in EXT mode (recommendation from the review; the installation guide is not written yet).

### Test pads

TP601–TP615 are bare pads (no pin fitted). Nets: TP601 P1_MB, TP602 V3V3, TP603 GND, TP604 VISO, TP605 GNDISO, TP606 WET12V, TP607 DMX_TX, TP608 RS232_TX, TP609 VIN1, TP610 GND_IN1, TP611 VBUS_PD, TP612 VIN2, TP613 GND_IN2, TP614 UARTB_TX, TP615 UARTB_RX (the spare UART channel B of U604) [D, HALL-NET-001]. Measure each against the ground of its own domain (@tab-grounds).

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Value | Source |
|---|---|---|
| Barrel input J605 | 24 V, 5 A (jack rating) | [D] DC-005-5A-2.5 (BOM) |
| USB-C VBUS at U605 | 28 V | [D] TPS25730 |
| USB-C CC pins | 26 V (a cable short to VBUS) | [D] TPS25730 |
| eFuse U606 input | 28 V absolute, 23 V operating | [D] TPS25947 family datasheet |
| Contact inputs J603, between + and − of one input | 28 V standoff of the SMBJ28CA clamp; EXT mode only | [D] part name; [C] H-07 |
| Relay contacts J604, per relay | 1 A at 30 V DC resistive (rated); 2 A maximum switching current | [D] Hongfa HFD4 |
| Hot-plugging J611 | Not allowed | design rule |

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Min | Typ | Max | Source |
|---|---|---|---|---|
| Barrel input voltage | 12 V | 24 V | 24 V | [T] box input range; adapter at most 5 A, a limited power source (INC-PWR-DS) |
| USB-C charger | 20 V, 3 A (60 W) | not specified | not specified | [T] firmware rule 47; [C] PD settings HALL-CALC-002 |
| Relay contact load | not specified | not specified | 1 A at 30 V DC, safety extra-low voltage only | [D] HFD4; [T] HALL-REQ-001 |
| External input voltage (EXT mode) | 5 V | 24 V | 24 V | [T] ORDER_NOTES |
| Ambient (relay rating) | −40 °C | not specified | 85 °C | [D] HFD4 |

### Characteristics by design

All values come from the drawn part values and their tolerances, or from datasheets. None are measured.

Table: Main electrical characteristics {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| USB-C contract | 20 V minimum and maximum; 3 A operating and maximum (ADCIN1 index 4, ADCIN2 index 7, ADCIN3 index 3, ADCIN4 index 1) | [C/D, HALL-CALC-002] |
| USB-C charger below 3 A | the sink still closes; U605 toggles CAP_MIS (capability mismatch) and firmware keeps the cards off and says “charger under 60 W” | [D] TPS25730; [D, HALL-DEC-001 S-69] |
| eFuse U606 on / off window | on above 18.0 V (680 kΩ / 48.7 kΩ), off above 22.0 V (680 kΩ / 39.2 kΩ) | [C, HALL-CALC-002] |
| eFuse U606 current limit | 4.04 A typical (R662 = 825 Ω); about 3.6–4.4 A with the datasheet spread (3.96–4.84 A at 750 Ω, scaled) | [C, HALL-CALC-002; D, TPS25947] |
| eFuse U606 start ramp | C628 10 nF: 0 to 20 V in about 100 ms | [C, HALL-DEC-001 S-69j] |
| U605 over-voltage | internal over-voltage protection opens the sink path within 2–4 µs; the datasheet gives this time for a test step to 23 V, but no trip threshold for this resistor-configured mode (OPEN) | [D] TPS25730 |
| Barrel flag VIN1_HI (TPS3700, 1 MΩ / 19.6 kΩ) | rises at 21.26–22.31 V, falls at 19.54 V or above | [C, HALL-DEC-001 S-69n] |
| Opto input current, EXT at 24 V | 11.4 mA; 0.13 W in each 1 kΩ 1206 (52 % of 0.25 W) | [C, HALL-CALC-002] |
| Opto input current, EXT at the 5 V minimum | about 1.9 mA, with 1.2 V across the opto LED assumed; with the 10 kΩ pull-up R632/R642 to 3.3 V the opto must pass about 0.33 mA, a current transfer ratio of at least about 17 %. The LTV-357T ratio at this current is not in this document set (OPEN) | [C]; OPEN |
| Opto input current, INT (12 V wetting through 2 kΩ) | about 5.4 mA, with 1.2 V across the opto LED assumed | [C]; “about 5 mA” [T, HALL-REQ-001] |
| Relay coil drive | 3 V coil (64.3 Ω) plus 43 Ω from 5 V: 46.6 mA, 3.0 V on the coil, 0.09 W in the resistor | [C, HALL-CALC-002] |
| Relay coil, hot | 3.11 V on the coil against 2.80 V pick-up (+11 %) | [C, HALL-DEC-001 S-68] |
| DMX output | transmit only (receiver off), 250 kbit/s 8N2; driver rated 0.5 Mbit/s | [T, HALL-REQ-001]; [D] CA-IS3092 |
| DMX isolation | chip rating 5 kVrms for 1 min (UL 1577), 8 mm package creepage; board creepage 9.53 mm and 12.19 mm against an 8 mm rule; the rating belongs to the chip, not to the board; no hi-pot test is planned | [D] CA-IS3092; [C, HALL-LAY-001] |
| RS-232 | 9600 baud 8N1 default; UART clock 14.7456 MHz crystal (load slightly below its 20 pF, a few tens of ppm fast: no effect on a UART) | [T, HALL-REQ-001]; [E, HALL-CHK-002 HP-3] |

### Timing of the controls

- Relays drop out when the box loses power: the coils are fed from the motherboard's 5 V, and the drive transistors have 100 kΩ gate pull-downs [D, HALL-NET-001].
- At power-up the expander's outputs are inputs (high impedance): relays off, DMX driver off (10 kΩ pull-down on DMX_DE), USB-C eFuse on (10 kΩ pull-down on PD_EF_OFF) [D, HALL-CHK-001 A4].
- Change-over from USB-C to the barrel (rule 47): the Power Board's bank carries the box for about 3.6 ms at 50 W while its input switches change over [C, HALL-DEC-001 S-69c].

## Power {#sec-power}

### Rails and ground domains

Table: Rails {#tab-rails}

| Net | What it is |
|---|---|
| P1_MB | 5 V from the motherboard (J611 pins 13, 14): relay coils, DMX driver |
| V3V3 | 3.3 V from the motherboard (J611 pin 9): expander, UART bridge, RS-232 driver, TPS3700, logic side of the DMX driver |
| PORT9 to WET12V | 12 V from the motherboard (J611 pin 15) through a 0 Ω link R650: wetting voltage of the contact inputs |
| VISO | Isolated 5 V made inside U602 for the DMX line side |
| VIN1 | Barrel input, J605 to J606 |
| VBUS_PD, PPHV, VIN2 | USB-C: VBUS at the connector, PPHV after the sink switch inside U605, VIN2 after the eFuse U606 to J608 |

Table: Ground domains {#tab-grounds}

| Ground | Returns | Link to GND |
|---|---|---|
| GND | Motherboard ground, 8 pins of J611 | — |
| GND_IN1 | Barrel return, J605 to J606 pin 2 | None on the HALL Board: the barrel current returns to the Power Board only through its own lead |
| GND_IN2 | USB-C return, J607 to J608 pin 2 | 10 kΩ (R663), 100 nF and 1 nF (C644, C645) and two anti-parallel Schottky diodes MBRA340 (D691, D692): held within about ±0.55 V of GND. The five status and control lines from the USB-C side cross through 1 kΩ resistors (R665–R669) |
| GNDISO | DMX line side | Isolated (U602 barrier); the 2 kV stitch capacitors C618/C619 are drawn but not fitted |

Each input current returns on its own lead, never through the J611 ground pins. This was fixed in the schematic stage after a 2 A ground-path defect was found [D, HALL-DEC-001 S-69b].

> [!WARNING] The two input leads must not be crossed. A J608 lead wired backwards would short the USB-C source through D691/D692 and the J611 ground pins (INC-PWR-TP stage 0). If the J608 return wire is open or badly seated while USB-C is live, the USB-C return current takes the same path, through D691/D692 and the J611 ground pins [C, netlist]; seat both Micro-Fit latches fully and buzz the leads before power (INC-HALL-TP stage 0).

> [!WARNING] Power Board limit: no input above 12 V (24 V barrel, bench supply above 12 V, or USB-C) may reach the Power Board until C139 and C140 on it are confirmed as the 50 V parts in the final parts list of its order, or replaced (INC-HALL-TP, safety).

### Power-up of the inputs

1. **Barrel (IN1).** The barrel voltage goes straight to J606 and the Power Board's J1. The Power Board takes the higher of its two inputs [D, HALL-DEC-001 entry of 8 Dec 2026, Power Board input facts].
2. **USB-C (IN2), from a dead start.** U605 runs from VBUS alone (its VIN_3V3 pin is tied to its ground on purpose), reads its four ADCIN straps and asks the charger for 20 V at 3 A. When the contract is in place it closes its internal sink switch onto PPHV.
3. U606 switches on when PPHV is above 18.0 V and ramps VIN2 in about 100 ms to J608 and the Power Board's J2.
4. With the box running, firmware reads the USB-C status (CAP_MIS, SINK_EN, eFuse fault; PLUG_EVENT is not reliable, @tab-u601) and the barrel flag VIN1_HI, and decides by rule 47 whether USB-C stays live (@sec-firmware).

That a USB-C charger alone starts the box this way is not proven on paper: TI's datasheet does not say plainly that the resistor straps count as the configuration in this mode. It is the first bench test of the HALL Board (T-PD-DB, INC-HALL-TP) [D, HALL-CHK-001 H-01].

### Protection {#sec-protect}

Table: Protections {#tab-prot}

| Fault | Protection | Threshold or behaviour | Source |
|---|---|---|---|
| USB-C surge | TVS2200 (D606) on VBUS | intended to clamp below the U605 28 V rating; not confirmed: the clamp voltage is not in this document set (TVS2200 datasheet, OPEN) | OPEN |
| USB-C over-voltage | U605 internal OVP; U606 OVLO | U605 opens in 2–4 µs (threshold in this mode not stated, OPEN); U606 off above 22.0 V | [D]; [C, HALL-CALC-002] |
| USB-C under-voltage (5 V or 9 V source) | U606 UVLO | stays off below 18.0 V | [C, HALL-CALC-002] |
| Overload or short on VIN2 | U606 current limit, fault flag to U601 | 4.04 A typical | [C, HALL-CALC-002] |
| Low-power USB-C charger | U605 CAP_MIS, firmware rule 47 | cards kept off, message “charger under 60 W” | [D, HALL-DEC-001] |
| Barrel surge | Optional SMAJ36CA (D605) not fitted; the Power Board's input TVS and fuse protect the line | per INC-PWR-DS | [D, HALL-DEC-001 F-03]; INC-PWR-DS |
| DMX line surge, ESD | SM712 asymmetric TVS on A/B; isolation barrier | not specified here | [D] SM712 |
| Contact-input surge, reverse | SMBJ28CA across each input; 1N4148W across each opto LED | 28 V standoff (SMBJ28CA) | [D, HALL-CHK-002] |
| Relay coil switch-off | 1N4148W flyback diodes | clamps the coil to its supply | [D, HALL-CHK-002] |
| Ground offset between GND_IN2 and GND | MBRA340 pair, 3 A Schottky | about ±0.55 V | [D, HALL-DEC-001 S-69b, S-69o] |

## Thermal {#sec-thermal}

The HALL Board dissipates little: about 1.2 W in the box model with both relays held on [E, HALL-SIM-001]. Each relay takes about 0.23 W (coil 0.14 W plus 0.09 W in its 43 Ω resistor) [C]; the USB-C eFuse 0.18–0.25 W [E, HALL-SIM-001], on a copper pour of at least 4 cm².

Table: Box thermal model v5 (enclosure Rev N, 9 Dec 2026) {#tab-thermal}

| Case | HALL Board eFuse U606 | Hottest HALL Board part | Source |
|---|---|---|---|
| 35 °C room, fan on (design case) | 65.7 °C | not reported | [E, HALL-SIM-001] |
| 40 °C room, fan off | 77.6–78.7 °C | 79.5 °C | [E, HALL-SIM-001] |

U606 stays well below its 125 °C recommended junction limit [D] in every case. The HALL Board was not modelled on its own; these are results of the whole-box model.

## Mechanical {#sec-mechanical}

![Top-view outline drawing of the HALL Board with its mounting holes and main connectors; the text description below the figure gives the dimensions](figures/board_outline.svg)

Figure: Outline, holes and main parts, drawn from the order files (outline Gerber, NPTH drill file and CPL); coordinates are those of the motherboard {#fig-outline}

**Text description of @fig-outline** (all values in mm, motherboard coordinates):

- The board is 104.6 mm wide (x 62.0 to 166.6) and 56.3 mm deep (y 69.0 to 125.3).
- The left part reaches the rear edge at y 120.0, with a raised tab for the USB-C socket J607 from x 126 to x 141, up to y 125.3.
- The right part, from x 141.4, is shallower and ends at y 104.6, with a 2 mm notch from x 141.4 to x 159.9, down to y 102.6, that clears the motherboard's network jack.
- Four 2.7 mm mounting holes at (96.0, 73.0), (129.0, 73.0), (67.0, 102.0) and (124.0, 100.5).
- Along the rear: J601 DMX at the left, the isolator U602 with a milled slot under it, J604 relays, J603 inputs, J605 barrel and J607 USB-C; J606 and J608 to the Power Board on the right; J611 on the underside near the front edge.

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 104.6 × 56.3 mm (x 62.0–166.6, y 69.0–125.3 in motherboard coordinates), not rectangular: USB-C tab, RJ45 notch with R 0.5 mm inner corners | outline Gerber [C] |
| Board | 1.6 mm FR-4 TG155, 4 layers, stack-up JLC04161H-7628, outer copper 1 oz, inner 0.5 oz; ENIG finish; green mask, white silkscreen | ORDER_NOTES [D] |
| Mounting | 4 × Ø2.7 mm non-plated holes at (96.0, 73.0), (129.0, 73.0), (67.0, 102.0), (124.0, 100.5); no copper within 3.0 mm of a hole centre; not symmetric, so the board cannot be fitted turned | NPTH drill [C, HALL-CHK-003] |
| Stack height above the motherboard | 11.04 mm on M2.5 standoffs | [D, HALL-DEC-001 S-58] |
| Milled cut-outs | three, on the outline layer: 1.0 × 13.0 mm under the DMX isolator U602, and two 7.5 × 1.0 mm at y 91.7 and y 96.3 (x 69.75–77.25) | outline Gerber [C]; isolation slots: creepage across the isolated DMX barrier (1812 pad gap 3.10 mm → 12.2 mm path; U602 SOIC-16W rows 7.10 mm < 8 mm) [D, decision log HALL v2] |
| Parts | 113 assembled: 112 on the top side, J611 (through-hole) on the underside; 8 parts drawn but not fitted; 15 bare test pads | BOM, CPL [C] |
| Height | HALL Board parts ≤ 15 mm; free height under the HALL Board 11.04 mm minus the through-hole pin tails; smallest gap to a motherboard part 4.84 mm (to C422, which is not fitted on the first motherboard; the new smallest gap is OPEN until HALL-CHK-004 is re-run), smallest pin-tail clearance 2.84 mm | [D, HALL-DEC-001]; [C, HALL-CHK-004] |
| Clearance to the motherboard RJ45 jack | smallest gap 0.83 mm (jack body at its largest size); rear face 1.29 mm nominal, 1.04 mm with the jack at its ±0.25 mm limit | [C, HALL-CHK-004] |
| Rear openings (board x) | J604 relays about 80, J603 inputs about 103, J605 barrel 117.1, J607 USB-C 133.5 | CPL [C] |
| 3D model | `Inclusia_HALL_Board_v1.0.0-rc.1_STEP.zip` (EasyEDA Pro export of 13 Dec 2026; U605 has no 3D model and is missing) | export |

The back silkscreen carries the board name “INCLUSIA HUB HALL v1.0.0-rc.1”, the EcoFrames logo, the open-source hardware gear, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0”, a QR code (target: the project's video channel, by owner decision [D, HALL-DEC-001]; not decoded from the Gerber) and the connector labels (IN1+ IN1− IN2+ IN2−, NO1 C1 NC1 NO2 C2 NC2, G B A, “+” and “−” at J606 and J608) [C, HALL-CHK-005]. The silkscreen “INCLUSIA HUB HALL v1.0.0-rc.1” on the ordered boards marks HALL Board v1.0.0-rc.1.

## Firmware interface {#sec-firmware}

Table: I²C devices on the motherboard's main bus (through J611; the bus starts at 100 kHz, 400 kHz only after a bench rise-time test [D, HALL-DEC-001]) {#tab-i2c}

| Address | Part | Use |
|---|---|---|
| 0x76 | TCA9539 I/O expander (U601) | Relays, inputs, DMX enable, USB-C status and control, barrel flag |
| 0x4D | SC16IS752 dual UART (U604) | Channel A: RS-232. Channel B: spare (TP614/TP615) |

The USB-C controller's own I²C address is not on any bus (its I²C pins are grounded) [D, HALL-CHK-001 B5].

Table: U601 TCA9539 ports (netlist; direction derived from the circuit) {#tab-u601}

| Port | Signal | Direction | Meaning |
|---|---|---|---|
| P00 | RLY1 | out | 1 = relay 1 on |
| P01 | RLY2 | out | 1 = relay 2 on |
| P02 | IN1_N | in | 0 = input 1 active (opto on) |
| P03 | IN2_N | in | 0 = input 2 active |
| P04 | DMX_DE | out | 1 = DMX driver on |
| P05 | PD_CAP_MIS | in | toggling = USB-C charger below the 20 V 3 A request |
| P06 | PD_SINK_EN_N | in | 0 = USB-C sink path closed (reads 1 when no USB-C source is plugged) |
| P07 | PD_PLUG | in | U605 PLUG_EVENT (open drain, pulled up). Not a reliable “charger plugged” signal: with no USB-C source U605 is unpowered and P07 is expected to read 1 as well [C]. Use P06 = 0 as “USB-C power present” |
| P10 | EF2_FLT_N | in | 0 = USB-C eFuse fault |
| P11 | PD_EF_OFF | out | 1 = USB-C eFuse off (pulls its enable low through Q605) |
| P12 | VIN1_HI | in | 1 = barrel at or above about 21–22 V |
| P13–P17 | spare | in | pulled down |

Configuration [C, from the netlist]: write both output registers to 0 first, then configuration port 0 = **0xEC** and port 1 = **0xFD** (1 = input). The expander's interrupt joins the shared EXP_INT_N line, which U604 also uses. Its reset pin is pulled high on the HALL Board; the motherboard does not drive it, and neither U601 nor U604 has a reset line from the motherboard [D, HALL-NET-001]. Recommended for the firmware (from the review; to be confirmed by the firmware design): on every EXP_INT_N event read both U601 and U604, because a charger below 60 W makes CAP_MIS toggle about every 2 s; and clear a stuck I²C bus with clock pulses at start-up, since there is no hardware reset.

Rules for the motherboard firmware (from the decision log, HALL-DEC-001): rule 47 watches CAP_MIS for 3 s and keeps the cards off with a low-power charger; with a usable barrel at or above the VIN1_HI level USB-C stays live, otherwise firmware sets PD_EF_OFF while the barrel is usable (USB-C as a cold backup); rule 48 reads “HALL present”. Fire alarm (owner, 7 Dec 2026): input contact open = alarm, armed after one “closed” reading, about 200 ms debounce, latched until staff reset it.

## Compliance and environment {#sec-compliance}

- Lead-free assembly at JLCPCB, ENIG finish. RoHS status per part is on the LCSC part pages.
- The board is a component of the Hub. EMC, ESD and safety tests are done on the complete box.
- Relay contacts and contact inputs are for safety extra-low voltage (SELV) circuits only. Never connect mains to J603 or J604.
- DMX isolation holds only if the panel XLR-5F keeps pin 1 (GNDISO) and its shell free of the box ground; the enclosure design must confirm this (OPEN). The 2 kV stitch capacitors C618/C619 stay as an EMC option.
- The USB-C port takes power only. Use a charger of 60 W or more with its own safety certification; the barrel adapter must be a limited power source of at most 5 A (INC-PWR-DS).

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is [C], [E], [D] or [T].
2. **USB-C-only start is not proven on paper** (inspector H-01). Bench test T-PD-DB comes first, and the HALL Board stays at prototype quantity until it passes. If it fails, the barrel input still works alone; the fallback is a rework that feeds U605's VIN_3V3.
3. **USB-C as a live backup needs a barrel of about 22 V or more.** The Power Board takes the higher input, so with a barrel below 20 V a live 20 V USB-C, not the barrel, would carry the box. The decision log's check of a live backup with a barrel below 20 V puts the eFuse at its current limit in the 50 W case at 12 V, with thermal shut-down in under 1 ms [C, HALL-DEC-001 S-69k/l, F-04]; the bench gates T-PD-HOT24 and T-PD-HANDOVER confirm the behaviour. Firmware therefore keeps USB-C off while a barrel below the VIN1_HI level is usable. With a barrel at or above about 22 V the barrel is the higher input and carries the box, and USB-C stands by.
4. **No firmware yet.** The relays, DMX, RS-232 and the USB-C power gate need the motherboard firmware, which is not written yet.
5. **J611 has no key** (@sec-j611); the standoffs set the orientation.
6. **Through-hole pins of the Micro-Fit headers** J606/J608 sit in 1.20 mm holes; the Power Board uses 1.02 mm for the same part (inspector HP-1, accepted) [D, HALL-CHK-002].
7. **Reflow.** The relays allow 245 °C; the order asks JLC for a peak of 245 °C or less. Seven part types have no published reflow rating (ORDER_NOTES group b; inspect after assembly, INC-HALL-TP stage 0).
8. **Vias inside U605's exposed pad** (5 to ground, 3 to the drain island) are left open, not plugged; the paste openings on the pad are windowed (77 % and 79 %) against solder loss [D, ORDER_NOTES].
9. **The DE-9 lead of J602 is not specified as a part** (@sec-j602).
10. **Contact inputs in INT mode are not isolated.** The − terminal is the box ground, and the + terminal is fed from the box 12 V through 2 kΩ and the opto LED; connect only a floating (volt-free) contact next to the box in INT mode. Use EXT mode for a long venue run or a signal referred to another ground [D, HALL-REQ-001; netlist].
11. **U605's over-voltage threshold in this mode is not stated by TI** (OPEN). PPHV is bounded by U605's 28 V absolute maximum and the TVS2200 on VBUS; C627 (35 V) has 1.67× margin at the normal 21 V and 1.25× at 28 V [C, HALL-CALC-001].
12. **Rear connectors sit back from the panel** (this board version). J605's front sits 8.8 mm behind the back panel's outer face [C, enclosure check of the STEP model]. Barrel input: use the supplied adapter, or a USB-C PD charger. The adapter plug must be straight, 5.5 × 2.5 mm, centre positive, with a barrel of at least 9.5 mm and a plastic body of at most 11.9 mm diameter over its first 9 mm behind the shoulder; right-angle plugs do not fit. A guide sleeve in the panel leads the plug to the socket. The J603/J604 plugs stand about 2.8 mm out of the panel, with finger notches: pull them out by the plug body, never by the wires [D, enclosure design]. The next board version moves the rear edge and these three connectors back so the plugs stand out normally.
13. **Opto margin at the 5 V EXT minimum is not checked** (OPEN): about 1.9 mA into the LED and a needed transfer ratio of about 17 % [C]; the LTV-357T curve is not in this document set. Until checked, prefer 12–24 V signals in EXT mode (recommendation).

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Abbreviation | Meaning |
|---|---|
| BOM | bill of materials |
| CC | configuration channel (USB-C) |
| CPL | component placement list (pick-and-place file) |
| DMX | DMX512 lighting control |
| DTE | data terminal equipment |
| eFuse | electronic fuse |
| EMC | electromagnetic compatibility |
| ENIG | electroless nickel immersion gold |
| EP | exposed pad |
| ESD | electrostatic discharge |
| I²C | inter-integrated circuit, a two-wire control bus |
| IDC | insulation-displacement connector (ribbon cable) |
| LCSC | the parts distributor that supplies JLCPCB |
| NC | normally closed |
| NO | normally open |
| NPTH | non-plated through hole |
| OPEN | a value or question not settled by the sources; listed for a later check |
| OVLO | over-voltage lock-out |
| OVP | over-voltage protection |
| PCB | printed circuit board |
| PD | USB Power Delivery |
| PPHV | the switched high-voltage output of the PD controller |
| QFN | quad flat no-lead package |
| RoHS | EU restriction of hazardous substances |
| SELV | safety extra-low voltage |
| TVS | transient voltage suppressor |
| UART | universal asynchronous receiver-transmitter (serial port) |
| UVLO | under-voltage lock-out |
| XLR | the round locking connector used for DMX |

## Related documents and resources {#sec-related}

- INC-HALL-AR: every check and decision behind these numbers.
- INC-HALL-TP: bring-up stages, bench gates and the blank measurement log.
- INC-HALL-BG: order files, JLCPCB options, parts to buy, checks on arrival.
- Schematic: `Inclusia_HALL_Board_v1.0.0-rc.1_SCH.pdf`. 3D model: `Inclusia_HALL_Board_v1.0.0-rc.1_STEP.zip`.
- INC-PWR-DS: the Power Board, which receives both inputs.

## Annex A: Value sources {-}

The evidence files below are the design repository's internal records; they are not part of the public release. The public release carries these documents, the schematic PDF, the Gerber zip, the BOM and CPL files, the STEP model and the Annex B capacitor table of INC-HALL-AR.

Table: Evidence IDs used in this datasheet (full register in INC-HALL-AR; paths relative to `box/` in the design repository) {#tab-sources}

| ID | What | File |
|---|---|---|
| HALL-NET-001 | Schematic netlist export, 10 Dec 2026 (136 references, 109 nets) | `motherboard/schematic/gen/inbox/netlist_pads_hall.txt` |
| HALL-CHK-001 | Inspection: schematic, datasheet pin maps, straps, power-up defaults (H-01…H-09) | `inspector/HALL_INSPECTION_2026-12-10.md` |
| HALL-CHK-002 | Part values and pin-by-pin check (HP-1…HP-3) | `inspector/HALL_PARTS_PINS_CHECK_2026-12-11.md` |
| HALL-CHK-003 | Pre-order inspection of the Gerbers: opens/shorts, gaps, holes, rotations, J611 against J610 | `inspector/HALL_PREORDER_INSPECTION_2026-12-11.md` |
| HALL-CHK-004 | rev2 and rev2b re-check: notch, J608 move, 3D fit over the motherboard | `inspector/HALL_REV2_RECHECK_2026-12-11.md` |
| HALL-CHK-005 | rc1 package check on 12 Dec 2026: hashes, Gerber set, BOM against CPL, branding from the silk Gerbers | `motherboard/layout/pcb/hall_live/order/JLC_ORDER_SHEET_HALL.md`, section 7 |
| HALL-CALC-001 | Capacitor voltage check | `inspector/evidence/HALL_jlc_standard_2026-12-13/CAP_VOLTAGE_CHECK_2026-12-13.md` |
| HALL-CALC-002 | Resistor calculations (eFuse window, PD straps, opto, relay, ground links) | `inspector/HALL_PARTS_PINS_CHECK_2026-12-11.md`, section A |
| HALL-DEC-001 | Design decision log (entries S-58 … S-69z13 and later) | `motherboard/firmware_answers_2026-12-08_pi_slots.md` |
| HALL-LAY-001 | Layout gates 1–5: DRC, creepage, J611 link check | decision log, entries “HALL PCB gates 1+2”, “HALL gate 3/4/5”, 9 Dec 2026 |
| HALL-SIM-001 | Box thermal model v5, enclosure Rev N | decision log, entries “Thermal v5”, 9 Dec 2026 |
| HALL-REQ-001 | Hall-control requirements and owner decisions | `motherboard/slot-standard/hall_control_io_v0.1.md` |

## Colophon {-}

- **Document**: INC-HALL-DS revision 1.9, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-HALL-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet* (INC-HALL-DS, revision 1.9). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Argon reviewed the schematic before layout; its points were checked against the datasheets before any change, and no number was taken from it. Google Gemini 4 Neon and Gemini 4 Carbon reviewed these documents on 13 Dec 2026; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
