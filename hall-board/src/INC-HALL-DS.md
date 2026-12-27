---
doc_id: INC-HALL-DS
title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet"
subtitle: "Connectors, ratings, hall-control interfaces and mechanical data of the Inclusia Hub HALL Board v1.0.0-rc.2"
doc_type: Board datasheet
board: "HALL Board"
board_version: "v1.0.0-rc.2"
applies_to: "HALL Board v1.0.0-rc.2 (layout of 24 Dec 2026, Gerber sha256 d07187e4…; not yet ordered)"
revision: "3.0"
status: Preliminary
date: 2026-12-27
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["rc.1 text: hardware inspector session (AI-assisted design-file checks quoted here), independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md), and Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md); every point checked against the design files, no number taken from a reviewer", "rc.2 checks quoted here: hardware inspector session (HALL_rc2_20261221-0726, HALL_rc2_preorder_20261221-1724) and the Motherboard supervisor's fit gate on the Motherboard v1.0.0-rc.2, 21 Dec 2026", "rc.2 text: independent review by a separate Claude session, 23 Dec 2026 (REVIEW_r2.0.md, 42 findings); fixes in revision 2.1"]
approver: Kyriakos Liarakos (revision 3.0 approved 2026-12-27; revision 2.1 approved 2026-12-24; revision 2.0 approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "GitHub release hall-board-v1.0.0-rc.2 of https://github.com/ecoframes-inclusia/inclusia-hub-hardware (folder hall-board). The OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk, holds the board “HALL Board v1.0.0-rc.2” and follows when its page is published (OPEN). rc.1: release v1.0.0-rc.1 of the same repository"
summary: >-
  The HALL Board sits on top of the Inclusia Hub Motherboard (v1.0.0-rc.2 or v1.0.0-rc.3), at the back of the box. It connects the Hub to the
  cinema hall: DMX512 for the lights, RS-232 for the projector on a DE-9 socket on the board, two contact inputs and
  two relay contacts. Revision rc.2 has no power input of its own: it takes 5 V, 3.3 V and 12 V from the Motherboard,
  and it is designed only for these two Motherboard revisions. This is a design, not yet ordered: every number here is calculated,
  estimated or taken from a datasheet or a design file.
keywords: [datasheet, HALL Board, DMX512, RS-232, DE-9, relay, opto input, open hardware, accessibility, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: J611/J610 numbering, J604 part identity, change-over direction, U605 over-voltage wording, contact-input isolation, PD_PLUG meaning, schematic text errata, STEP file", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: UART count on J611, live-backup physics, contact-input wiring and long-run rule, opto margin at 5 V (OPEN), TVS2200 wording, J608 return path, Power Board 12 V limit, XLR isolation note, abbreviation table, figure text versions, public and internal sources, approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); schematic text notes corrected (RN601 47k, eFuse about 100 ms, relay 46.6 mA), so limitation 12 is now the rear-connector limitation (straight barrel plug, Phoenix grip); isolation slots on record [D]; C422 not fitted on the first motherboard (new free height OPEN)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: Power Board 12 V limit: wording aligned with INC-PWR-TP; withdrawn before release, because the parts change was not yet proven", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Power Board 12 V limit: it ends when C139 and C140 are confirmed as the 50 V parts in the parts list sent with the order, or replaced. The parts list shows the 50 V parts (checked on 15 Dec 2026); the check on delivery stays. The limit itself is unchanged", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-17, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-18, status: Preliminary, change: "Wording of the note on pictures of the board; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-21, status: Preliminary, change: "rc.2: power input removed, on-board DE-9, THT TX2 relays, new outline, JLC Economic (CHANGELOG_HALL_v1.0.0-rc.2.md). Power sections, connector list, J602 pin map, relay data, U601 ports, test pads, mechanical data, figures, limitations and sources updated. Revision 1.9 stays valid for the rc.1 boards on order", by: HALL Board documentation session, ecn: "–"}
  - {rev: "2.1", date: 2026-12-24, status: Preliminary, change: "Fixes from the independent review of revision 2.0 (REVIEW_r2.0.md, 23 Dec 2026): J610 check closed (supervisor sign-off of 21 Dec; 16/16 nets on the Motherboard rc.2 netlist of 23 Dec); relay gate with both criteria (4.50 V warm, 4.60 V after a 1 h soak); PORT7 range 4.75–5.25 V; opto margin at 5 V checked from the LTV-357T-C datasheet; DE-9 holes accepted; contact copper 0.5 mm measured; fire-alarm debounce figure removed; schematic, 3D model and picture strip stated as published; fit result dated; DE-9 tails over the Motherboard rc.2 USB-A sockets (frozen layout of 24 Dec, sockets 6.9 mm high): 2.54 mm free under the pins, 1.34 mm under the board locks, polyimide tape on the sockets a must; cable and plugs together on the bench OPEN; DMX isolation stated as functional, with the copper gaps per layer; one evidence register shared with INC-HALL-AR; source line names the GitHub release; related documents at revision 2.1. No change to the board", by: HALL Board documentation session, ecn: "–"}
  - {rev: "3.0", date: 2026-12-27, status: Preliminary, change: "Layout of 24 Dec 2026 (owner decisions of 24 Dec 2026): J602 moved to x 103.00, centred between the terminal blocks, DE-9 tab x 85-119; shell and board locks on their own nets CHASSIS_DE9_A and CHASSIS_DE9_B, joined by the shell and the case (screw posts hold the rear plate); revision strap U601 P17 = 1; Motherboard v1.0.0-rc.2 socket positions; file names and hashes of the new export; 27 Dec 2026: also designed for the Motherboard v1.0.0-rc.3 (checked on the design files of both boards); 5 V supply named PORT7, as on the Motherboard; circuit unchanged; schematic PDF of 27 Dec 2026 (4 pages)", by: HALL Board documentation session, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "3.0"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Bring-up and Test Plan", rev: "3.0"}
  - {id: INC-HALL-BG, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Build and Ordering Note", rev: "3.0"}
  - {id: INC-HALL-PB, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Product Brief", rev: "3.0"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

Table: Which HALL Board goes with which Motherboard {#tab-pairing}

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this document) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (under development; rc.2 was ordered on 27 December 2026, rc.3 is for review and not ordered) | on the Motherboard; the HALL Board has none |
| v1.0.0-rc.1 | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2 (J201/J202)); its documents stay in release v1.0.0-rc.1 |

- **Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects the power to come in through the HALL Board.
- **HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches; the Power Board is then fed from the Motherboard v1.0.0-rc.2, and the firmware is planned to get a setting for this case.


> [!IMPORTANT] **Status: design of 21 Dec 2026, ready to order from the board side; not ordered.** No rc.2 board exists yet, so no value in this document comes from a real board. Values carry a source marker: [C] calculated, [E] estimated or simulated, [D] from a part datasheet or design document, [T] target; OPEN marks a point the sources do not settle. Each marker names an evidence ID (for example HALL-RC2-NET-001); Annex A lists them. rc.1 boards keep revision 1.9 of this datasheet.

### Description

The Inclusia Hub is an open-source box for cinemas. It lets each person in the audience choose their own sound, audio description, subtitles or language on their own smartphone, earbuds or hearing aids. The HALL Board is the box's link to the cinema hall. It is a stacked board: it sits 11.04 mm above the motherboard on four standoffs, at the back of the box, and plugs into the motherboard through one 2 × 8 socket on its underside. Its RS-232 socket (a DE-9) is on the board, at the rear edge, with its front in line with the Motherboard v1.0.0-rc.2's rear connectors [D, HALL-RC2-CHG].

Its job is **hall control**: DMX512 out for the house lights (isolated), RS-232 for the projector, two opto-coupled contact inputs (one is the venue's fire-alarm input; isolated only in EXT mode, see @sec-jumpers) and two relay contacts. The motherboard's processor drives them over I²C, one shared interrupt line and one UART transmit line (DMX_TX); RS-232 runs through the I²C UART bridge on the HALL Board.

**No power input on rc.2.** The DC barrel jack, the USB-C Power Delivery port, the eFuse and the leads to the Power Board of rc.1 are gone from this board; the box's power input is now on the Motherboard v1.0.0-rc.2. The HALL Board takes 5 V, 3.3 V and 12 V from the Motherboard through J611 (@sec-power). **HALL Board rc.2 is designed only for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** [D, HALL-RC2-CHG, HALL-RC3-PAIR].

The HALL Board has no processor and no firmware of its own: nothing on it needs programming [D, HALL-CHK-001].

> [!NOTE] **No picture of the board in this document.** The rc.2 schematic PDF and 3D model are published with this document set (names and SHA-256 values in the README of the `hall-board` folder). A picture strip of rc.2 is on the release page, captioned “a computer image made from its order files, not a photograph”. This document shows the outline drawing (@fig-outline) and the block diagram (@fig-block).

### Features

- No power input: 5 V (PORT7), 3.3 V (V3V3) and 12 V (PORT9) come from the Motherboard v1.0.0-rc.2 through J611 [D, HALL-RC2-NET-001]. PORT7 is the Motherboard's 5 V output; the HALL Board uses the same net name since 27 Dec 2026 [D, HALL-RC2-OWN24, HALL-RC2-PORT7].
- DMX512 transmitter: CA-IS3092VW isolated RS-485 driver with an integrated isolated supply, chip rated 5 kVrms for 1 min (UL 1577) [D] (a rating of the chip, not of the board; no hi-pot test is planned); on the board this is functional isolation against ground loops; SM712 surge clamp, 3-pin lead to the panel XLR-5F.
- RS-232 (DTE, TX/RX/GND): SC16IS752 I²C-to-UART bridge at 0x4D and SP3232E driver, to a right-angle DE-9 male on the board's rear edge (CONNFLY DS1037-09MNAKT74-0CC) [D, HALL-RC2-BOM]. The hand-shake lines end on 0 Ω options that are not fitted.
- Two opto-coupled contact inputs (LTV-357T-C, current-transfer rank C), set by jumpers: INT (default) for a floating dry contact with internal 12 V wetting, the − terminal tied to the box ground and the + terminal fed from the box 12 V through two 1 kΩ resistors and the opto LED; or EXT for an external 5–24 V signal, isolated by the opto-coupler. Bidirectional 28 V TVS on each.
- Two relay contacts, change-over (NO/COM/NC): Panasonic TX2-5V through-hole relays, 5 V coil (28.1 mA), 2 Form C with both poles in parallel; relay contacts rated 2 A at 30 V DC resistive [D, TX2]; the HALL Board contact rating stays 1 A at 30 V DC (@tab-roc); for safety extra-low voltage only.
- I²C status and control: TCA9539 I/O expander at 0x76.
- 79.4 × 51.0 mm plus a 34.0 mm wide DE-9 tab (79.4 × 56.78 mm overall), 4 layers [C, HALL-RC2-GBR]; 67 parts assembled by JLCPCB on the top side only (Economic assembly); the J611 socket fitted by the owner; open hardware under CERN-OHL-S-2.0.

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | Connector | What it does |
|---|---|---|
| DMX512 out | J601 | House lights: dim, raise, or full light on a fire alarm |
| RS-232 | J602 (DE-9 on the rear edge) | Projector control (protocol chosen per venue) |
| Contact inputs 1 and 2 | J603 | Input from the venue, for example the fire alarm (open contact = alarm, by firmware); a floating contact in INT mode, any 5–24 V signal in EXT mode |
| Relay contacts 1 and 2 | J604 | Switch a venue signal, for example a "show running" lamp; contacts drop out when the box loses power |

The fire-alarm input works alongside the venue's own fire safety and never replaces it. What the Hub does on an alarm (mute programme sound, house lights to full by DMX, relays to their alarm state, a message on the screen and the smartphones, pause the film) is a firmware function, decided by the owner on 7 Dec 2026 [D, HALL-REQ-001].

### Block diagram

![Block diagram of the HALL Board v1.0.0-rc.2: the Motherboard link, the logic chips, the line drivers and relays, and the connectors; the text version below the figure gives the same content](figures/block_diagram.svg)

Figure: Block diagram of the HALL Board v1.0.0-rc.2 {#fig-block}

**Text version of @fig-block.**

- Supplies from the Motherboard (v1.0.0-rc.2 or v1.0.0-rc.3) through J611: 5 V (PORT7), 3.3 V (V3V3) and 12 V (PORT9). The box's power input is on the Motherboard, not on this board.
- Signals through J611: the I²C bus (both directions), the DMX transmit line DMX_TX (from the Motherboard) and the shared interrupt EXP_INT_N (to the Motherboard; named in the J611 box, drawn without an arrow).
- Both directions: the I²C bus between J611 and two chips, U601 (TCA9539 expander, address 0x76) and U604 (SC16IS752 UART bridge, address 0x4D).
- One direction: DMX_TX goes from J611 to U602 (isolated RS-485 driver), and the output of U602, with an SM712 clamp, goes to J601. U601 switches the driver on (DMX_DE, from U601 to U602).
- Both directions: UART A between U604 and U603 (SP3232E RS-232 driver), and the RS-232 lines between U603 and the DE-9 J602 at the rear edge.
- One direction: the two contact inputs go from J603 to the opto-couplers U630 and U640, and from there to U601. U601 drives the relay transistors of K670 and K680 (TX2-5V), and the relay contacts go to J604. Pins P05–P07 and P10–P16 of U601 are spare; P17 reads 1 as the revision mark.

### Compatibility

Table: What this datasheet revision fits {#tab-compat}

| Item | Value |
|---|---|
| Board version | v1.0.0-rc.2 (back silkscreen “INCLUSIA HUB HALL v1.0.0-rc.2”) [D, HALL-RC2-CHG] |
| Design files | `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_GERBER.zip` (layout of 24 Dec 2026, SHA-256 starts `d07187e488b5c0f0`), with the BOM (29 lines, 67 parts) and CPL made from the EasyEDA export columns (INC-HALL-BG) [D, HALL-RC2-L24] |
| Motherboard | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 only** [D, HALL-RC3-PAIR]. J611 mates with the motherboard's J610 (2 × 8, 2.54 mm), pin map in @tab-j611; four standoff holes at the positions in @tab-mech. J611 and the holes are the same as on rc.1. J610 on the Motherboard v1.0.0-rc.2: pin for pin as designed, PASS (supervisor sign-off, 21 Dec 2026, about 18:12 [D, HALL-RC2-SIGN]); 16 of 16 nets match again on the Motherboard rc.2 netlist of 23 Dec [C, HALL-RC2-SCHN]. Supervisor fit gate: PASS on the Motherboard rc.2 design of 21 Dec [D, HALL-RC2-FIT]; on its layout of the morning of 24 Dec the fit on paper is done again (J611 to J610 16 of 16) [C, HALL-DEC-001], and again on the v1.0.0-rc.2 order files and the v1.0.0-rc.3 design files: 16 of 16, standoff holes and USB-A sockets at the same places [C, HALL-RC3-PAIR]; no clash in the enclosure 3D check [C, ENC-3D-20261226]. Not measured on real boards yet (OPEN). Polyimide tape is a must on the USB-A sockets under the DE-9 tab (@tab-mech) [C, HALL-DEC-001] |
| Motherboard rc.1 | **Not supported.** On the Motherboard rc.1 the box's power came in through the HALL Board rc.1; with HALL rc.2 that pair has no power input [D, HALL-RC2-CHG] |
| Power Board | No connection to the HALL Board any more: the Power Board leads go to the Motherboard v1.0.0-rc.2 [D, HALL-RC2-CHG] |
| Firmware interface | I²C map and expander ports in @sec-firmware. The firmware is planned to treat the HALL revision as a setting, default rc.2 (project decision, 21 Dec 2026); U601 port 1 configuration 0xFF [D, HALL-RC2-CHG] |

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (pin numbers and nets from the rc.2 netlist, HALL-RC2-NET-001; parts from the rc.2 BOM, HALL-RC2-BOM) {#tab-conn}

| Ref | Part (LCSC) | Use |
|---|---|---|
| J601 | 3-pin 2.5 mm wafer header, XH-compatible (BOM text B3B-XH-A; LCSC C144394) | DMX512 out: 1 DMX_A (Data+), 2 DMX_B (Data−), 3 GNDISO (isolated common) |
| J602 | DE-9 male, right angle, through-hole, CONNFLY DS1037-09MNAKT74-0CC (C75750), with 4-40 screw posts and board locks [D, CONNFLY] | RS-232 (DTE) at the rear edge, in the middle between J604 and J603; shell on CHASSIS_DE9_A/_B (@tab-j602) |
| J603 | Phoenix MC 1,5/4-G-3,5, 4 pins, item 1844236 (C480590) | Contact inputs: 1 IN1+, 2 IN1−, 3 IN2+, 4 IN2− |
| J604 | Phoenix MC 1,5/6-G-3,5, 6 pins, item 1844252 (C3580663; the footprint is named DB2ERC-3.5-6P) | Relay contacts: 1 NO1, 2 COM1, 3 NC1, 4 NO2, 5 COM2, 6 NC2 |
| J611 | 2 × 8 female socket, 2.54 mm (rc.1 part C30734), **on the underside**; not in the JLC order, fitted by the owner | To motherboard J610 (@tab-j611) |
| JP630–JP632, JP640–JP642 | 1 × 3 and 1 × 2 pin headers, 2.54 mm (C42431836, C492401) | Contact-input mode jumpers (@tab-jumpers) |

> [!WARNING] J611 has no key. Turned by 180°, the 2 × 8 socket still plugs in and puts the 12 V line on ground. Only the four standoffs, which are not placed symmetrically, prevent it [C, HALL-CHK-003]. Screw all four standoff screws in before any power, and never plug or unplug J611 with the box on.

### J611 motherboard socket {#sec-j611}

Table: J611 pin map, with the motherboard pin each one meets. The J611 nets are the same as on rc.1 [D, HALL-RC2-NET-001]. The numbering is reversed across the pair: J611 pin p mates with J610 pin 16 − p (odd p) or 18 − p (even p). The net-by-net check of the pair gives 16/16 against the Motherboard rc.1 (HALL-CHK-003) and against the Motherboard v1.0.0-rc.2 J610 (supervisor sign-off of 21 Dec, HALL-RC2-SIGN; netlist of 23 Dec, HALL-RC2-SCHN) {#tab-j611}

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
| 13 | PORT7 (5 V from the motherboard) | 3 |
| 14 | PORT7 | 4 |
| 15 | PORT9 (12 V from the motherboard) | 1 |
| 16 | GND | 2 |

> [!WARNING] Never wire a test lead or harness between J611 and J610 by matching pin numbers: J610 pin 1 is the 12 V line, J611 pin 1 is ground. Use the third column.

The motherboard reads its J610 pin 14 (HALL_PRES_N), which meets J611 pin 4 (ground on the HALL Board), as “HALL fitted” [D, HALL-CHK-003, checked on the Motherboard rc.1]. On the Motherboard v1.0.0-rc.2 the line HALL_PRES_N goes to U313 pin 9 [D, HALL-RC2-SIGN].

### J602 RS-232 DE-9 {#sec-j602}

J602 is a male DE-9 wired as data terminal equipment (DTE), the same signal set as the rc.1 ribbon lead [D, HALL-RC2-NET-001; HALL-RC2-CHG]. Pins 1–5 are in the row further from the board edge; the shell and the two board locks are on their own nets CHASSIS_DE9_A (pin 10) and CHASSIS_DE9_B (pin 11), joined by the shell and the case, not on GND (since 24 Dec 2026).

Table: J602 DE-9 pins (netlist). Only RXD, TXD and GND are wired; the hand-shake lines end on 0 Ω options that are not fitted (R604–R606, R608, R609) {#tab-j602}

| DE-9 pin | Signal | Net and option |
|---|---|---|
| 1 | DCD | DB9_DCD; R605 to DTR (not fitted) |
| 2 | RXD (into the HALL Board) | RS232_RXD_LINE, to U603 pin 13 |
| 3 | TXD (out of the HALL Board) | RS232_TXD_LINE, from U603 pin 14 |
| 4 | DTR | DB9_DTR; R605, R606, R608 (from the spare driver output T2OUT), not fitted |
| 5 | GND | GND |
| 6 | DSR | DB9_DSR; R606 to DTR (not fitted) |
| 7 | RTS | DB9_RTS; R604 to CTS, R609 (from T2OUT), not fitted |
| 8 | CTS | DB9_CTS; R604 to RTS (not fitted) |
| 9 | RI | not connected |
| Shell | screen | CHASSIS_DE9_A (footprint pin 10) and CHASSIS_DE9_B (pin 11), joined by the shell and the case; not GND |

The cable to the projector depends on the projector's own port; it is chosen per venue with the protocol (OPEN). The DE-9 has 4-40 threads for the cable's screws [D, CONNFLY].

**Shell, screw posts and the case.** The two 4-40 screw posts of J602 hold the enclosure's rear plate: they go through the plate into the socket, finger-tight, with the gap to the flange filled by shims, and the plate has bare metal under the posts (owner, 24 Dec 2026) [D, HALL-RC2-OWN24]. The shell therefore meets the metal case, and it is on its own nets CHASSIS_DE9_A (footprint pin 10) and CHASSIS_DE9_B (pin 11), not on GND. On the HALL Board alone they float: there is no resistor or capacitor from them to GND, and no copper joins the two pads; the metal shell and the case do, so the drawing gives them two names. In the box, it is the case, which meets GND only on the Motherboard v1.0.0-rc.2 (1 nF and 1 MΩ, twice) [D, HALL-RC2-OWN24]. Signal ground goes over pin 5 only; a shielded serial cable connects its shield to the case, not to signal ground. Copper of every other net keeps at least 0.367 mm from CHASSIS_DE9_A and _B [C, HALL-RC2-L24-CHK]. The posts must span 1.30 mm at the plate; their stud length is not in the CONNFLY drawing (OPEN) [D, HALL-RC2-OWN24].

### Contact-input jumpers {#sec-jumpers}

Table: Mode jumpers per input (input 1: JP630/JP631/JP632; input 2: JP640/JP641/JP642) {#tab-jumpers}

| Mode | JP630 / JP640 | JP631 / JP641 | JP632 / JP642 |
|---|---|---|---|
| **INT: dry contact, internal 12 V wetting (default)** | 2–3 | 2–3 | fitted |
| EXT: the venue supplies 5–24 V | 1–2 | 1–2 | open |

Source: ORDER_NOTES “Opto-input jumpers” [D]. Six 2.54 mm shunts per board; they are not part of the JLC order and the owner fits them (INC-HALL-BG).

> [!CAUTION] Never apply an outside voltage to an input that is in INT mode. With the 12 V wetting fitted and −24 V applied from outside, up to 36 V lies across the two 1 kΩ 1206 resistors of that input: about 0.32 W in each 0.25 W part [C, HALL-CHK-001 H-07].

In INT mode the − terminal (J603 pin 2 or 4) is the box ground itself, through JP632/JP642. The + terminal (pin 1 or 3) reaches the 12 V only through the two 1 kΩ resistors and the opto LED, so a + terminal shorted to earth draws about the same 5.4 mA as a closed contact; the 12 V line itself is never on a terminal [D, HALL-RC2-NET-001; C]. Use INT only for a volt-free contact next to the box; bring a long venue run, or any signal referred to another ground, in EXT mode (recommendation from the review; the installation guide is not written yet).

### Test pads

TP601–TP608, TP614 and TP615 are bare round pads (1.0 mm copper, no pin fitted) [D, HALL-RC2-CHG]. Nets: TP601 PORT7, TP602 V3V3, TP603 GND, TP604 VISO, TP605 GNDISO, TP606 WET12V, TP607 DMX_TX, TP608 RS232_TX, TP614 UARTB_TX, TP615 UARTB_RX (the spare UART channel B of U604) [D, HALL-RC2-NET-001]. TP609–TP613 of rc.1 (power input nets) are gone. Measure each pad against the ground of its own domain (@tab-grounds).

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Value | Source |
|---|---|---|
| Contact inputs J603, between + and − of one input | 28 V standoff of the SMBJ28CA clamp; EXT mode only | [D] part name; [C] H-07 |
| Relay contacts J604, per relay (both poles in parallel) | 2 A at 30 V DC resistive (relay nominal switching capacity); 60 W maximum switching power | [D] Panasonic TX2 |
| Relay coil (on PORT7) | 150 % of the 5 V nominal = 7.5 V maximum applied voltage (at 20 °C) | [D] Panasonic TX2; [C] |
| Hot-plugging J611 | Not allowed | design rule |

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Min | Typ | Max | Source |
|---|---|---|---|---|
| 5 V supply PORT7 (relay coils) | 4.75 V | 5.00 V | 5.25 V | [D] Panasonic TX catalogue ASCTB18E: use the relay within ±5 % of the rated coil voltage. The tolerance of the Motherboard v1.0.0-rc.2 5 V rail is OPEN |
| Relay contact load (HALL Board rating) | not specified | not specified | 1 A at 30 V DC resistive, safety extra-low voltage only. The relay itself is rated 2 A at 30 V DC; whether J604 and the board tracks carry 2 A is OPEN | [T, HALL-REQ-001]; [D] TX2 |
| External input voltage (EXT mode) | 5 V | – | 24 V | [T] ORDER_NOTES |
| Ambient (relay rating) | −40 °C | not specified | 85 °C | [D] TX2 (coils up to 24 V) |

Relay check below the operating band: each relay pulls in 10 of 10 times at 4.50 V with a warm coil (about 60 °C) and 10 of 10 times at 4.60 V after a 1 h hot soak (bench gate G-RELAY-HOT, supervisor rulings of 21 Dec 2026, 18:09 and 18:11; INC-HALL-TP stage 7). It is a margin check, not an operating point [D, HALL-DEC-001].

### Characteristics by design

All values come from the drawn part values and their tolerances, or from datasheets. None come from a real board.

Table: Main electrical characteristics {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| Opto input current, EXT at 24 V | 11.4 mA; 0.13 W in each 1 kΩ 1206 (52 % of 0.25 W) | [C, HALL-CALC-002] |
| Opto input current, EXT at the 5 V minimum | about 1.9 mA, with 1.2 V across the opto LED assumed; with the 10 kΩ pull-up R632/R642 to 3.3 V the opto must pass about 0.33 mA, a current transfer ratio of at least about 17 %. The LTV-357T-C (rank C) has 200–400 % at 5 mA; the typical curve (datasheet Fig. 5, 25 °C) lies about 25 % lower at 2 mA than at 5 mA, so rank C gives about 150 % or more at 1.9 mA, far above the 17 % needed. Not measured | [C]; [D] LTV-357T-C, HALL-RC2-DS; [C, HALL-RC2-SCHN] |
| Opto input current, INT (12 V wetting through 2 kΩ) | about 5.4 mA, with 1.2 V across the opto LED assumed | [C]; “about 5 mA” [T, HALL-REQ-001] |
| Relay coil drive | TX2-5V coil 178 Ω ± 10 %, 28.1 mA and 140 mW at 5 V (20 °C); fed from PORT7 through the 0 Ω links R671/R681 and switched by the AO3400A Q670/Q680; both relays together 56.2 mA | [D] TX2; [D, HALL-RC2-NET-001]; [C] |
| Relay pick-up and drop-out | pick-up at 75 % of nominal or less = 3.75 V at 20 °C; about 4.35 V at 60 °C; drop-out at 10 % of nominal or more = 0.5 V | [D] TX2; [C, HALL-RC2-CHG] |
| Relay contacts | 2 Form C, both poles in parallel (COM pins 4+9, NO 5+8, NC 3+10); initial contact resistance 100 mΩ maximum (6 V DC, 1 A); electrical life at least 10⁵ operations at 2 A 30 V DC and 5 × 10⁵ at 1 A 30 V DC, resistive | [D] TX2; [D, HALL-RC2-NET-001] |
| Relay timing | operate time 4 ms maximum; release time 4 ms maximum without a coil diode (with the flyback diode on this board it is longer; value OPEN) | [D] TX2 |
| Relay insulation | 2,000 Vrms for 1 min between contact and coil, 1,000 Vrms between open contacts and between contact sets (initial) | [D] TX2 |
| DMX output | transmit only (receiver off), 250 kbit/s 8N2; driver rated 0.5 Mbit/s | [T, HALL-REQ-001]; [D] CA-IS3092 |
| DMX isolation | functional isolation against ground loops, not safety or reinforced isolation. Chip rating 5 kVrms for 1 min (UL 1577), 8 mm package creepage; the rating belongs to the chip, not to the board; no hi-pot test is planned. Board copper gaps between the two sides: top 7.10 mm (between the U602 pad rows), inner layers 8.00 mm, bottom about 8.7 mm, and 3.1 + 3.0 mm over the unfitted C618/C619 (U602, the slots and C618/C619 are unchanged from rc.1) | [D] CA-IS3092; [C, HALL-RC2-GAP]; [D, HALL-RC2-CHG] |
| RS-232 | 9600 baud 8N1 default; UART clock 14.7456 MHz crystal (load slightly below its 20 pF, a few tens of ppm fast: no effect on a UART) | [T, HALL-REQ-001]; [E, HALL-CHK-002 HP-3] |

### Timing of the controls

- Relays drop out when the box loses power: the coils are fed from the motherboard's 5 V, and the drive transistors have 100 kΩ gate pull-downs (R670/R680) [D, HALL-RC2-NET-001].
- At power-up the expander's outputs are inputs (high impedance): relays off, DMX driver off (10 kΩ pull-down R602 on DMX_DE) [D, HALL-RC2-NET-001].

## Power {#sec-power}

### Power from the Motherboard

The HALL Board rc.2 has no power input. The box's power input (DC barrel, USB-C Power Delivery and eFuse) is on the Motherboard v1.0.0-rc.2, and the Power Board leads go to the Motherboard v1.0.0-rc.2 [D, HALL-RC2-CHG]. The HALL Board takes its three supplies from the Motherboard through J611 and needs no start-up order of its own.

The relay coils take 28.1 mA each at 5 V, 56.2 mA for both [D] TX2; [C]; the firmware counts them in the box's 5 V budget [D, HALL-RC2-CHG]. The total HALL Board current on each rail is OPEN (not in the rc.2 sources).

### Rails and ground domains

Table: Rails {#tab-rails}

| Net | What it is |
|---|---|
| PORT7 | 5 V from the motherboard (J611 pins 13, 14; the Motherboard's 5 V output PORT7; on the HALL Board named P1_MB until 27 Dec 2026): relay coils, DMX driver |
| V3V3 | 3.3 V from the motherboard (J611 pin 9): expander, UART bridge, RS-232 driver, logic side of the DMX driver |
| PORT9 to WET12V | 12 V from the motherboard (J611 pin 15) through a 0 Ω link R650: wetting voltage of the contact inputs |
| VISO | Isolated 5 V made inside U602 for the DMX line side |

Table: Ground domains {#tab-grounds}

| Ground | Returns | Link to GND |
|---|---|---|
| GND | Motherboard ground, 8 pins of J611 (1, 2, 3, 4, 8, 11, 12, 16); DE-9 pin 5 | — |
| CHASSIS_DE9_A, CHASSIS_DE9_B | DE-9 board locks (J602 footprint pins 10 and 11), joined by the shell and the case; since 24 Dec 2026 | None on the HALL Board. In the box, it meets the case through the panel posts; the case meets GND on the Motherboard v1.0.0-rc.2 (1 nF and 1 MΩ, twice) |
| GNDISO | DMX line side | Isolated (U602 barrier); the 2 kV stitch capacitors C618/C619 are drawn but not fitted |

The second input ground of rc.1 (GND_IN2, with its diode bridge) and the barrel return GND_IN1 are gone with the power input [D, HALL-RC2-NET-001].

### Protection {#sec-protect}

Table: Protections {#tab-prot}

| Fault | Protection | Threshold or behaviour | Source |
|---|---|---|---|
| DMX line surge, ESD | SM712 asymmetric TVS on A/B; isolation barrier | not specified here | [D] SM712 |
| Contact-input surge, reverse | SMBJ28CA across each input; 1N4148W-7-F across each opto LED | 28 V standoff (SMBJ28CA) | [D, HALL-CHK-002; HALL-RC2-BOM] |
| Relay coil switch-off | 1N4148W-7-F flyback diodes D670/D680, cathode to the coil + | clamps the coil to its supply | [D, HALL-RC2-NET-001] |
| J611 turned by 180° | none on the board; the four asymmetric standoffs set the orientation | 12 V on ground if forced | [C, HALL-CHK-003] |

Protection of the box's power input (surge, over-voltage, over-current) is on the Motherboard v1.0.0-rc.2 and the Power Board, not on the HALL Board (see their own documents).

## Thermal {#sec-thermal}

The HALL Board dissipates little. Each relay coil takes 140 mW at 5 V [D] TX2; rc.2 has no dropping resistor in series with the coil (R671/R681 are 0 Ω) [D, HALL-RC2-BOM]. The relay coil warms by 50 °C at most at the nominal coil voltage with 2 A on the contacts [D] TX2.

The box thermal model v5 gave about 1.2 W for the rc.1 HALL Board with both relays held on [E, HALL-SIM-001]. rc.2 drops the USB-C eFuse (0.18–0.25 W on rc.1 [E, HALL-SIM-001]) and the two 43 Ω relay resistors (0.09 W each on rc.1 [C]), so it dissipates less than rc.1 [C]. The box model was not run again for rc.2 (OPEN).

## Mechanical {#sec-mechanical}

![Top-view outline drawing of the HALL Board v1.0.0-rc.2 with its mounting holes, DE-9 tab and main connectors; the text description below the figure gives the dimensions](figures/board_outline.svg)

Figure: Outline, holes and main parts of rc.2, drawn from the rc.2 design files (outline Gerber, drill files and pick-and-place, made by `make_outline_svg.py`); coordinates are those of the motherboard {#fig-outline}

**Text description of @fig-outline** (all values in mm, motherboard coordinates):

- The main board is a rectangle 79.4 mm wide (x 62.0 to 141.4) and 51.0 mm deep (y 69.0 to 120.0), with square corners.
- A tab for the DE-9 runs from x 85.0 to x 119.0 (34.0 mm) at the rear and reaches y 125.78, the Motherboard's rear line. Overall the board is 79.4 × 56.78 mm.
- Four 2.7 mm mounting holes at (96.0, 73.0), (129.0, 73.0), (67.0, 102.0) and (124.0, 100.5), as on rc.1.
- Two plated 3.25 mm board-lock holes of the DE-9 at (90.5, 116.26) and (115.5, 116.26), on the nets CHASSIS_DE9_A and CHASSIS_DE9_B.
- Along the rear: J604 relays at the left (x 73.5), the DE-9 J602 in the middle (x 103.0, on the tab) and J603 inputs at the right (x 129.0). The relays K680 and K670 sit in front of J604 and the DE-9. J601 DMX is at the left edge, next to the isolator U602 with a milled slot under it. U601 and U604 are at the right. J611 is on the underside near the front edge, at (112.0, 74.0).

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 79.4 × 51.0 mm (x 62.0–141.4, y 69.0–120.0 in motherboard coordinates) plus the DE-9 tab x 85.0–119.0 to y 125.78; 79.4 × 56.78 mm overall; square corners. rc.1 was 104.6 × 56.3 mm | outline Gerber [C, HALL-RC2-GBR] |
| Board | 4 copper layers. The rc.1 order used 1.6 mm FR-4 TG155, stack-up JLC04161H-7628, outer copper 1 oz, inner 0.5 oz, ENIG, green mask, white silkscreen [D, rc.1 ORDER_NOTES]; the rc.2 board options are set on the order day (OPEN). JLC Economic assembly takes 2, 4 or 6 layers, 0.8–1.6 mm [D, JLC-WEB] | Gerber [D]; OPEN |
| Mounting | 4 × Ø2.7 mm non-plated holes at (96.0, 73.0), (129.0, 73.0), (67.0, 102.0), (124.0, 100.5), unchanged from rc.1; not symmetric, so the board cannot be fitted turned. rc.1 kept copper 3.0 mm from each hole centre (HALL-CHK-003); for rc.2 this is not re-checked (OPEN) | NPTH drill [C, HALL-RC2-GBR] |
| Stack height above the motherboard | 11.04 mm on M2.5 standoffs (the change list calls them 11 mm standoffs) | [D, HALL-DEC-001 S-58; HALL-RC2-CHG] |
| Milled cut-outs | three, on the outline layer, unchanged from rc.1: 1.0 × 13.0 mm under the DMX isolator U602 (x 80.5–81.5, y 73.5–86.5), and two 7.5 × 1.0 mm at y 91.7 and y 96.3 (x 69.75–77.25) | outline Gerber [C, HALL-RC2-GBR]; isolation slots: creepage across the isolated DMX barrier [D, decision log HALL v2] |
| Parts | 67 assembled by JLCPCB, all on the top side: 55 surface-mount and 12 through-hole (J601–J604, the six jumper headers, K670, K680). J611 (through-hole, underside) is fitted by the owner. 7 parts drawn but not fitted (C618, C619, R604–R606, R608, R609); 10 bare test pads | BOM, pick-and-place [C, HALL-RC2-BOM, HALL-RC2-CPL] |
| Tallest parts | DE-9 flange 30.80 mm wide and 12.5 mm high; relays 15.0 × 7.4 × 8.2 mm (L × W × H). The rc.1 rule of parts ≤ 15 mm [D, HALL-DEC-001] is met by these figures | [D] CONNFLY, TX2 |
| Fit on the Motherboard v1.0.0-rc.2 | supervisor fit gate PASS on the Motherboard rc.2 design of 21 Dec 2026 (about 18:12): DE-9 tab clear; at least 5.8 mm clearance over the Motherboard v1.0.0-rc.2 input block under the west edge (11 mm standoffs, 2.5 mm leads); the microSD path clear. On the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 two USB-A sockets (J1906 and J1907, at x 94.00 and x 112.00, centred on J602 like the DE-9 [D, Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 placement lists]; C7419805, 6.9 mm high [D]) and two rear-panel openings sit under the DE-9 tab, their tops 4.14 mm below the HALL Board underside [D, HALL-DEC-001; C]. The DE-9 pins end 1.6 mm and the board locks 2.8 mm below the board (3.2 mm with tolerance), so 2.54 mm and 1.34 mm stay free above the sockets; with solder 2.24 mm and 1.04 mm, in the worst case 1.30 mm under the pins and 0.10 mm under the locks [D, CONNFLY drawing; C, HALL-DEC-001, 24 Dec 2026]. A board lock touching a USB-A shell does no harm, as both are chassis; the signal pins must not touch. Both board locks and six of the nine DE-9 pins stand over the metal sockets at these positions [E, HALL-RC2-CHK-005], so polyimide tape in two layers (at most 0.15 mm in total) on the socket tops is a must before the HALL Board goes on; the DE-9 pins and board locks are not cut. J611 to J610: 16 of 16 PASS again on the Motherboard layout of the morning of 24 Dec 2026 [C, HALL-DEC-001], and again on the Motherboard v1.0.0-rc.2 order files and the v1.0.0-rc.3 design files, with the standoff holes and USB-A sockets at the same places on both [C, HALL-RC3-PAIR]; the enclosure 3D check with the ordered rc.2 board file shows no clash with HALL rc.2 [C, ENC-3D-20261226]. Not measured on real boards yet (OPEN). A DE-9 cable next to two USB-A plugs is checked on the bench (OPEN; INC-HALL-TP stage 8). A part-by-part gap list like HALL-CHK-004 of rc.1 is not made for rc.2 (OPEN) | [D, HALL-RC2-FIT, HALL-RC2-SIGN]; OPEN |
| Rear openings (board x) | J604 relays 73.5, J602 DE-9 103.0 (front face at y 125.78; 101.0 on the layout of 21 Dec), J603 inputs 129.0. The J603 and J604 pin rows are at y 112.00, 8.00 mm from the y 120 rear edge | pick-and-place [D, HALL-RC2-CPL]; [D, HALL-RC2-CHG] |
| 3D model | `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_STEP.zip`, published with this document set | README of the `hall-board` folder |

The back silkscreen carries the board name “INCLUSIA HUB HALL v1.0.0-rc.2”, the QR code (moved from its rc.1 place, not scaled; target the project's video channel, by owner decision [D, HALL-DEC-001]), “Designed in / Dryopi 2026” on two lines, “CERN-OHL-S-2.0”, and the J603/J604 labels next to their pins. The power “+” and “−” labels of rc.1 are gone [D, HALL-RC2-CHG]. Whether the EcoFrames logo and the open-source hardware gear stay as on rc.1 is not stated in the rc.2 records (OPEN). The silkscreen “INCLUSIA HUB HALL v1.0.0-rc.2” marks HALL Board v1.0.0-rc.2.

The enclosure needs changes for rc.2: a new DE-9 opening, no USB-C or barrel opening, J603/J604 openings moved by about 0.1–0.2 mm, and room for the 8.2 mm relays. These are on the enclosure to-do list (OPEN) [D, HALL-RC2-CHG].

## Firmware interface {#sec-firmware}

Table: I²C devices on the motherboard's main bus (through J611; the bus starts at 100 kHz, 400 kHz only after a bench rise-time test [D, HALL-DEC-001]) {#tab-i2c}

| Address | Part | Use |
|---|---|---|
| 0x76 | TCA9539 I/O expander (U601) | Relays, inputs, DMX enable; other pins spare |
| 0x4D | SC16IS752 dual UART (U604) | Channel A: RS-232. Channel B: spare (TP614/TP615) |

Table: U601 TCA9539 ports (rc.2 netlist; direction derived from the circuit). The pins marked spare have no internal pull resistor in the TCA9539, so each has a 10 kΩ resistor on the board [D, HALL-RC2-NET-001; HALL-RC2-CHG] {#tab-u601}

| Port | Signal | Direction | Meaning |
|---|---|---|---|
| P00 | RLY1 | out | 1 = relay 1 on |
| P01 | RLY2 | out | 1 = relay 2 on |
| P02 | IN1_N | in | 0 = input 1 active (opto on) |
| P03 | IN2_N | in | 0 = input 2 active |
| P04 | DMX_DE | out | 1 = DMX driver on |
| P05 | U601_P05 (spare) | in | reads 0 (10 kΩ to GND, RN601); was PD_CAP_MIS on rc.1 |
| P06 | U601_P06 (spare) | in | reads 0 (RN601); was PD_SINK_EN_N on rc.1 |
| P07 | U601_P07 (spare) | in | reads 0 (RN601); was PD_PLUG on rc.1 |
| P10 | U601_P10 (spare) | in | reads 0 (RN601); was EF2_FLT_N on rc.1 |
| P11 | U601_P11 (spare) | in | reads 0 (10 kΩ to GND, RN602); was the output PD_EF_OFF on rc.1 |
| P12 | U601_P12 (spare) | in | reads 1 (10 kΩ to V3V3, RN602); was VIN1_HI on rc.1 |
| P13–P16 | spare | in | read 0 (pulled down, RN602 and RN603) |
| P17 | X76_P17 (revision strap) | in | reads 1 (10 kΩ to V3V3, RN603): rc.2 of 24 Dec 2026 or newer; reads 0 on rc.1 |

Configuration [C, from the netlist]: write both output registers to 0 first, then configuration port 0 = **0xEC** and port 1 = **0xFF** (1 = input). The expander's interrupt joins the shared EXP_INT_N line, which U604 also uses. Its reset pin is pulled high on the HALL Board (R601); the motherboard does not drive it, and neither U601 nor U604 has a reset line from the motherboard [D, HALL-RC2-NET-001]. Recommended for the firmware (from the review; to be confirmed by the firmware design): on every EXP_INT_N event read both U601 and U604; and clear a stuck I²C bus with clock pulses at start-up, since there is no hardware reset.

Rules for the motherboard firmware: rule 47 (the USB-C power gate) and every power-input line on the HALL Board are gone with rc.2; the power-input status is read on the Motherboard v1.0.0-rc.2 [D, HALL-RC2-CHG]. Rule 48 reads “HALL present” [D, HALL-DEC-001]. The firmware tells the HALL revisions apart by U601 P17: 1 = rc.2 of 24 Dec 2026 or newer, 0 = rc.1; P17 stays an input (firmware note 34) [D, HALL-RC2-OWN24]. Fire alarm (owner, 7 Dec 2026): input contact open = alarm, armed after one “closed” reading, debounced and latched until staff reset it, by firmware [T, HALL-REQ-001]. The firmware timing belongs to the firmware documents.

## Compliance and environment {#sec-compliance}

- Lead-free assembly at JLCPCB, Economic class, top side only, with a fixed reflow of 255 ± 5 °C [D, JLC-WEB]. Every part that JLCPCB reflows is rated for 260 °C or more [D, HALL-RC2-CALC-003]; the through-hole parts are soldered by wave or by hand at JLCPCB. RoHS status per part is on the LCSC part pages.
- The board is a component of the Hub. EMC, ESD and safety checks are for the complete box.
- Relay contacts and contact inputs are for safety extra-low voltage (SELV) circuits only. Never connect mains to J603 or J604.
- DMX isolation holds only if the panel XLR-5F keeps pin 1 (GNDISO) and its shell free of the box ground; the enclosure design must confirm this (OPEN). The 2 kV stitch capacitors C618/C619 stay as an EMC option.
- The RS-232 port is not isolated: pin 5 is on the board ground (GND). The DE-9 shell is on CHASSIS_DE9_A/_B, which meet the case through the panel posts; the case meets GND on the Motherboard v1.0.0-rc.2 (1 nF and 1 MΩ, twice) [D, HALL-RC2-OWN24].

## Known limitations {#sec-limitations}

1. **A design, not yet ordered.** No rc.2 board exists; every value is [C], [E], [D] or [T].
2. **Designed only for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3.** The box's power input is on these motherboards [D, HALL-RC3-PAIR]. On the Motherboard rc.1 the power came in through the HALL Board rc.1, so HALL rc.2 on the Motherboard rc.1 leaves the box with no power input [D, HALL-RC2-CHG].
3. **Revision mark.** U601 P17 reads 1 on HALL Board rc.2 of 24 Dec 2026 and 0 on rc.1 [D, HALL-RC2-L24]. A board of the 21 Dec layout would also read 0, but none was made [D, HALL-RC2-OWN24].
4. **No firmware yet.** The relays, DMX and RS-232 need the motherboard firmware, which is not written yet.
5. **J611 has no key** (@sec-j611); the standoffs set the orientation.
6. **J611 is fitted by the owner,** by hand, on the underside; it is not in the JLC order (INC-HALL-BG). J611 against the Motherboard v1.0.0-rc.2 J610: 16 of 16 nets match (@tab-j611); a continuity check through the mated pair stays a bench step before power (INC-HALL-TP stage 2).
7. **Relay pull-in margin on 5 V.** Panasonic recommends the 4.5 V relay type for a 5 V transistor drive [D] TX2; this board uses the 5 V type. Pick-up is 3.75 V or less at 20 °C [D] and about 4.35 V at 60 °C [C]. Bench gate: each relay pulls in 10 of 10 times at 4.50 V with a warm coil (about 60 °C) and 10 of 10 times at 4.60 V after a 1 h hot soak (bench gate G-RELAY-HOT, supervisor rulings of 21 Dec 2026, 18:09 and 18:11; INC-HALL-TP stage 7); OPEN until the test plan runs. The 4.5 V type TX2-4.5V was out of stock, so TX2-5V stays [D, HALL-DEC-001].
8. **Relay contact rating of the board.** The TX2 relay is rated 2 A at 30 V DC [D]; the HALL Board rating stays at 1 A at 30 V DC until J604 and the contact tracks are checked for 2 A (OPEN). The relay-contact copper is at least 0.5 mm wide, as measured on the Gerber [C, HALL-RC2-CHK-001]; 0.6 mm is the routing rule [D, HALL-RC2-REC].
9. **DE-9 hole sizes.** The drill file has 1.10 mm pin holes and 3.25 mm board-lock holes [D, HALL-RC2-GBR]; CONNFLY's recommended layout gives 1.00 mm and 3.20 mm [D, CONNFLY]. The supervisor accepted these sizes with no change (decision log, 21 Dec 2026 18:09) [D, HALL-DEC-001]. The fit look in JLC's preview stays an order-day step.
10. **Contact inputs in INT mode are not isolated.** The − terminal is the box ground, and the + terminal is fed from the box 12 V through 2 kΩ and the opto LED; connect only a floating (volt-free) contact next to the box in INT mode. Use EXT mode for a long venue run or a signal referred to another ground [D, HALL-REQ-001; netlist].
11. **Opto margin at the 5 V EXT minimum is checked from the datasheet only.** About 1.9 mA into the LED and a needed transfer ratio of about 17 % [C]; the LTV-357T-C gives about 150 % or more at this current (rank C, datasheet Fig. 5) [D; C]. Not measured: INC-HALL-TP step 4.5 checks it on the bench.
12. **Rear openings in the enclosure.** The DE-9 needs a new opening at x 103.00, with bare metal under its two screw posts, and the J603/J604 plug positions in the panel must be checked again after their pin rows moved to 8.00 mm from the rear edge (OPEN, enclosure to-do) [D, HALL-RC2-CHG].
13. **Reflow ratings.** The 1N4148W-7-F diodes rest on “Moisture Sensitivity: Level 1 per J-STD-020” [D], read as the 260 °C class for a small lead-free body [C]. The SC16IS752 rating comes from the rc.1 order notes (MSL 1, 260 °C), with no saved datasheet copy [D, HALL-RC2-CALC-003].
14. **Screw posts of J602.** In the box, the posts hold the rear plate and must span 1.30 mm; the stud length is not in the CONNFLY drawing (OPEN). Longer 4-40 posts may be needed (INC-HALL-BG) [D, HALL-RC2-OWN24].

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Abbreviation | Meaning |
|---|---|
| BOM | bill of materials |
| CPL | component placement list (pick-and-place file) |
| DE-9 | 9-pin D-subminiature connector |
| DMX | DMX512 lighting control |
| DTE | data terminal equipment |
| eFuse | electronic fuse |
| EMC | electromagnetic compatibility |
| ENIG | electroless nickel immersion gold |
| ESD | electrostatic discharge |
| I²C | inter-integrated circuit, a two-wire control bus |
| LCSC | the parts distributor that supplies JLCPCB |
| MB | motherboard |
| MSL | moisture sensitivity level |
| NC | normally closed |
| NO | normally open |
| NPTH | non-plated through hole |
| OPEN | a value or question not settled by the sources; listed for a later check |
| PCB | printed circuit board |
| PD | USB Power Delivery |
| RoHS | EU restriction of hazardous substances |
| SELV | safety extra-low voltage |
| TVS | transient voltage suppressor |
| UART | universal asynchronous receiver-transmitter (serial port) |
| XLR | the round locking connector used for DMX |

## Related documents and resources {#sec-related}

- `CHANGELOG_HALL_v1.0.0-rc.2.md`: every change from rc.1 to rc.2.
- INC-HALL-AR revision 3.0: every check and decision behind these numbers, and the evidence register (Annex A).
- INC-HALL-TP revision 3.0: bring-up stages, bench gates and the blank log.
- INC-HALL-BG revision 3.0: order files, JLCPCB options, the parts the owner fits, checks on arrival.
- INC-HALL-DS revision 1.9: the datasheet for the HALL Board v1.0.0-rc.1 boards on order.
- Schematic PDF `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_SCH.pdf` and 3D model `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_STEP.zip` (layout of 24 Dec 2026): published with this document set.

## Annex A: Value sources {-}

The evidence files below are the design repository's internal records; they are not part of a public release. INC-HALL-DS, INC-HALL-AR and INC-HALL-BG use this one register (the same table is Annex A of INC-HALL-AR).

Table: Evidence IDs used in these documents (paths relative to `box/` in the design repository; `hall_live/` stands for `motherboard/layout/pcb/hall_live/`) {#tab-sources}

| ID | What | File |
|---|---|---|
| HALL-RC2-CHL | Changes from rc.1 to rc.2 (changelog) | `hall_live/docs_rc2/CHANGELOG_HALL_v1.0.0-rc.2.md` |
| HALL-RC2-CHG | rc.2 change list, supervisor rulings, part picks | `hall_live/RC2_CHANGE_LIST_2026-12-21.md` |
| HALL-RC2-REC | rc.2 copy and edit record, self-checks, routing rules, M1 and silk fixes | `hall_live/RC2_COPY_RECORD_2026-12-21.md` |
| HALL-RC2-PKG | Pre-order check package with MANIFEST.sha256: netlist, placement, BOM and CPL check copies, the silk-1 Gerber `Gerber_HALL_rc2_2026-12-21_silk.zip` (04d8c744…), reflow table, order-day check | `hall_live/rc2_check_2026-12-21/` |
| HALL-RC2-NET-001 | rc.2 netlist, 83 nets | `hall_live/rc2_check_2026-12-21/Netlist_HALL_rc2_2026-12-21_nets.txt` |
| HALL-RC2-CPL | rc.2 placement, 85 rows (J611 included) | `hall_live/rc2_check_2026-12-21/PickAndPlace_HALL_rc2_2026-12-21_compact.txt` |
| HALL-RC2-BOM | rc.2 BOM in JLC format: check copy (29 lines, 67 parts; J611 left out) and the released BOM | `hall_live/rc2_check_2026-12-21/HALL_rc2_BOM_JLC_check.csv`; release file of 21 Dec `Inclusia_HALL_Board_v1.0.0-rc.2_BOM.csv` (not for the order); for the 24 Dec layout `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_BOM.csv` |
| HALL-RC2-GBR | rc.2 Gerber and drill files of the layout of 24 Dec 2026 (SHA-256 d07187e488b5c0f0…, 330,800 bytes); results marked 21 Dec come from the 21 Dec Gerber (SHA-256 0ecfcd16…, 330,873 bytes; published on 21 Dec, never ordered) | `hall_live/rc2_publish_2026-12-24/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_GERBER.zip`; 21 Dec: `hall_live/rc2_silk_2026-12-21/Inclusia_HALL_Board_v1.0.0-rc.2_GERBER_silk2.zip` |
| HALL-RC2-CHK-001 | Inspector rc.2 check, 21 Dec 07:26, with addendum 08:05 | `motherboard/reviews_inspector/HALL_rc2_20261221-0726.md` |
| HALL-RC2-CHK-002 | Inspector pre-order check, 21 Dec 17:24 | `HALL_rc2_preorder_20261221-1724.md` (inspector's report folder); summary in the decision log, 21 Dec 17:26, and in HALL-RC2-REC |
| HALL-RC2-CHK-003 | HALL self-checks (netlist, BOM, CPL, Gerber against rc.1) | HALL-RC2-REC, step 4 |
| HALL-RC2-CHK-004 | Inspector re-check of the silk-2 Gerber (0ecfcd16…), 21 Dec 23:50: non-silk layers identical | `HALL_rc2-silk2_20261221-2350.md` (inspector's report folder); summary in HALL-RC2-REC |
| HALL-RC2-LAY-001 | rc.2 routing and design-rule check | HALL-RC2-REC, steps 3, 5 and 6 |
| HALL-RC2-CALC-003 | Reflow rating, Basic/Extended and stock of every BOM line | `hall_live/rc2_check_2026-12-21/B_reflow_stock_table_2026-12-21.md` |
| HALL-RC2-FIT | Supervisor fit gate on the Motherboard v1.0.0-rc.2 | decision log, 21 Dec 17:16–17:18 |
| HALL-RC2-SIGN | Supervisor sign-off of the HALL boards on the Motherboard v1.0.0-rc.2 (fit, J610, addresses, Power Board feed, firmware), 21 Dec about 18:12, with updates at 18:25 and 18:35 | `hall_live/docs_rc2/SIGNOFF_HALL_on_MB_rc2_2026-12-21.md` |
| HALL-RC2-FW | Firmware integrator check and revision-setting ruling | decision log, 21 Dec 17:17 |
| HALL-RC2-SCHN | Schematic reviewer notes for the HALL master, 23 Dec 2026: opto margin at 5 V (row HALL-02-6); J611 against the Motherboard rc.2 J610, 16/16 nets on the netlist of 23 Dec (row HALL-02-14) | `out/schematic_reviewer_notes/HALL_reviewer_notes.md` |
| HALL-RC2-DS | rc.2 datasheets: Panasonic TX2-5V and TX catalogue ASCTB18E, CONNFLY DS1037-09M, 1N4148W-7-F, FH 0402, UNI-ROYAL; Lite-On LTV-357T-C; Chipanalog CA-IS3092VW (version 1.10) | `datasheets/hall_rc2_20261221/` and `datasheets/hall_r21_20261223/` (each with DOWNLOAD_LOG.md); `inspector/datasheets/C119091_LTV-357T-C.pdf` |
| HALL-RC2-REV | Independent review of the revision 2.0 documents, 23 Dec 2026 (42 findings, 4 board points) | `hall_live/docs_rc2/REVIEW_r2.0.md` |
| HALL-RC2-GAP | DMX barrier copper gaps per layer on the order Gerber, 23 Dec 2026: supervisor script and an independent raster check by the HALL session (0.02 mm grid); same results within 0.02 mm | `motherboard/rc2/HALL_rc2_iso_gap_check_20261223.py`; `hall_live/docs_rc2/tools/isogap_HALL_session_20261223.py`; decision log 23 Dec 2026, 19:34 |
| HALL-RC2-L24 | Layout change of 24 Dec 2026 on a private copy of the project: J602 to x 103.00, tab x 85–119, CHASSIS_DE9_A/_B, revision strap; edit steps and checks | `hall_live/RC3_COPY_RECORD_2026-12-24.md` (rc.3 was the copy's working name) |
| HALL-RC2-L24-CHK | Checks of the 24 Dec layout: EasyEDA snapshots, pin netlist compare, design-rule check, gap and edge scripts | `hall_live/rc3_work_2026-12-24/` |
| HALL-RC2-OWN24 | Owner decisions of 24 Dec 2026 (serial socket centred between the terminals; screw posts on the rear plate; all changes in rc.2) and the supervisor rulings on them (CHASSIS_DE9 and its split into CHASSIS_DE9_A and _B, clearance, revision strap, mounting, test values, the HALL 5 V feed from the Motherboard's PORT7) | decision log, 24 Dec 2026, 17:56–20:31 |
| HALL-RC2-CHK-005 | Inspector check of the order files of the 24 Dec layout | `box/motherboard/reviews_inspector/HALL_rc2_L24_20261224-2115.md` (PASS, 24 Dec 2026; SHA-256 starts `741da2e6973c5daf`). The schematic sheets show "Reviewed 2026-12-23" in their title block; they were changed on 24 Dec 2026 (J602 labels and note, revision strap, two cover lines) and this check covers them (Inspector remark R1, no change needed) |
| HALL-RC3-PAIR | Supervisor check of the HALL Board v1.0.0-rc.2 on the Motherboard v1.0.0-rc.3 (J610 pin map, standoff holes, free height, J1906/J1907), 27 Dec 2026, on the design files of both motherboards | `motherboard/rc3/HALL_RC3_PAIR_2026-12-27.md` |
| HALL-RC2-PORT7 | Rename of the 5 V net P1_MB → PORT7 in the EasyEDA project, 27 Dec 2026: plan, record, netlist and board compares, design-rule check | `hall_live/port7_turn_2026-12-27/RECORD.md` |
| ENC-3D-20261226 | Enclosure 3D check with the real part files, 26 Dec 2026: no clash with the HALL Board v1.0.0-rc.2; clean again with the ordered Motherboard v1.0.0-rc.2 export | `motherboard/firmware_answers_2026-12-08_pi_slots.md` (entries of 26 Dec 2026, 17:34 and 18:57) |
| MB-RC2-INSP | Inspector's check of the ordered Motherboard v1.0.0-rc.2 export, 26 Dec 2026: PASS; HALL connector, power connectors and screw holes at the same places as in the board checked before | `motherboard/reviews_inspector/` (check of 26 Dec 2026) |
| JLC-WEB | JLCPCB public pages read on 21 Dec 2026: PCB assembly capabilities (Economic assembly) and the PCB assembly FAQ (through-hole soldering) | jlcpcb.com/capabilities/pcb-assembly-capabilities and jlcpcb.com/help/article/pcb-assembly-faqs, quoted in HALL-RC2-CHG |
| HALL-CHK-001 … 004 | rc.1 inspection, part and pin check, pre-order inspection (J611 against J610 of the Motherboard rc.1), rev2/rev2b re-check | `inspector/HALL_INSPECTION_2026-12-10.md`, `HALL_PARTS_PINS_CHECK_2026-12-11.md`, `HALL_PREORDER_INSPECTION_2026-12-11.md`, `HALL_REV2_RECHECK_2026-12-11.md` |
| HALL-CALC-001 | rc.1 capacitor voltage check | `inspector/evidence/HALL_jlc_standard_2026-12-13/CAP_VOLTAGE_CHECK_2026-12-13.md`; rc.2 table `data/INC-HALL-AR_annexB_capacitor_voltage.csv` |
| HALL-CALC-002 | rc.1 resistor calculations (opto, relay, ground links) | `inspector/HALL_PARTS_PINS_CHECK_2026-12-11.md`, section A |
| HALL-DEC-001 | Design decision log (entries S-58 … and later, including the rulings of 21–24 Dec 2026) | `motherboard/firmware_answers_2026-12-08_pi_slots.md` |
| HALL-LAY-001 | rc.1 layout gates 1–5 (DRC, creepage, J611 link check) | decision log, entries “HALL PCB gates 1+2”, “HALL gate 3/4/5”, 9 Dec 2026 |
| HALL-SIM-001 | Box thermal model v5, enclosure Rev N (rc.1) | decision log, entries “Thermal v5”, 9 Dec 2026 |
| HALL-REQ-001 | Hall-control requirements and owner decisions | `motherboard/slot-standard/hall_control_io_v0.1.md` |

## Colophon {-}

- **Document**: INC-HALL-DS revision 3.0, Preliminary, 2026-12-27.
- **Source**: `docs_rc2/src/INC-HALL-DS.md`, made with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. Figures: `docs_rc2/src/figures/`; the outline drawing is made by `docs_rc2/src/make_outline_svg.py` from the rc.2 Gerber zip and pick-and-place.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet* (INC-HALL-DS, revision 3.0). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Argon reviewed the rc.1 schematic before layout; its points were checked against the datasheets before any change, and no number was taken from it. Google Gemini 4 Neon and Gemini 4 Carbon reviewed the rc.1 documents on 13 Dec 2026; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published. Revision 3.0 was approved on 27 Dec 2026; revision 2.1 was approved on 24 Dec 2026 and revision 2.0 on 21 Dec 2026. No rc.2 board exists yet; values are calculated, estimated or from datasheets and design files, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
