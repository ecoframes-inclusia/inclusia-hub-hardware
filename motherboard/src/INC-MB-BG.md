---
doc_id: INC-MB-BG
title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, hand steps, parts to buy separately and checks on arrival for v1.0.0-rc.1"
doc_type: Build guide (ordering part)
board: "Motherboard"
board_version: "v1.0.0-rc.1"
applies_to: "Motherboard v1.0.0-rc.1 (design state SL8D, import package SL8D_R6, imported into the original project 19 Dec 2026)"
revision: "1.5"
status: Preliminary
date: 2026-12-19
lang: en-GB
language_name: English
authors: ["Motherboard documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (export, print and socket-drawing checks of 18 Dec 2026, quoted here)"]
approver: "Kyriakos Liarakos (approved 2026-12-19)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Motherboard v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  What you need to order the Motherboard from JLCPCB with assembly: the order files, the board and assembly options,
  the steps done by hand (the processor module and the key pins), what to buy separately and what to check when the
  boards arrive. Points that are not settled yet are marked OPEN. Prices and stock change every day, so check them
  again on the order day.
keywords: [build guide, ordering, JLCPCB, PCBA, BOM, CPL, Gerber, Motherboard, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-19, status: Preliminary, change: "First issue, written from the SL8B import package r4 and the test-import export of 19 Dec 2026", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-19, status: Preliminary, change: "Design-team decisions applied: JLCPCB fits all through-hole parts, the slot sockets included; outline from the outline Gerber; rear overhang 3.0 mm; T501 stays on the order as a known limit; no questions to JLCPCB, order-day checks instead; 4 jumper caps per board plus 2 spare; ETH1_TX_N piece on L6 accepted", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-19, status: Preliminary, change: "Mounting holes in the work-file numbering, position binding; default jumper fitting (S1, S2 fitted; S4, S6 open); J403 legs as an order-day preview check, not a remark; ESD diodes D103, D405–D407 not polarised; related documents at revision 1.0", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-19, status: Preliminary, change: "Design state SL8D (package SL8D_R6): slot switches TPS22953DQCR, six 74LVC1G125 open-drain buffers, C901 2 kV, F802 0.35 A, J801 part; counts, stock, reflow, vias in pads, polarity rows (checked against the inspector’s SL8D export check), preview check of the turned parts; order BOM with two second-source swaps; checksums of the order files exported after the import into the original project", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-19, status: Preliminary, change: "Release set of 19 Dec 2026: schematic PDF with cover (27 pages) listed with its SHA-256 in Annex B; the schematic look pass changed no part, net or connection; the inspector's compare of the order files cited (INC-MB-AR EV-50); related revisions updated", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.5", date: 2026-12-19, status: Preliminary, change: "Release revision: public source location set (OSHWLab project of the Inclusia Hub, board Motherboard v1.0.0-rc.1); approved for publication by the project lead on 2026-12-19; impedance control shown as not ordered for this build (decision of 19 Dec 2026; inspector quick view MB-CHK-012)", by: Motherboard documentation session, ecn: "–"}
related:
  - {id: INC-MB-PB, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Product Brief", rev: "1.4"}
  - {id: INC-MB-DS, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Datasheet", rev: "1.4"}
  - {id: INC-MB-TP, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.4"}
  - {id: INC-MB-AR, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.4"}
  - {id: INC-HALL-BG, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Build and Ordering Note", rev: "1.9"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Status {#sec-status}

> [!IMPORTANT] **Release candidate; the order is not yet placed; no measured values.** This note was written from the design package SL8D_R6, imported into the original project on 19 Dec 2026, and from the order files exported from that project after the import; their SHA-256 values are in @tab-hash. They match the export of the earlier test import of the same package [C]. **Prototype quantity only.** The number of boards is OPEN.

Coordinates in this note are in millimetres, with zero at the front-left corner of the board seen from the top; +x runs towards the power connector J101 and +y towards the rear (J403 and J501).

The Motherboard keeps every item the HALL Board depends on unchanged: the link header J610 and its pin map and the four HALL standoff holes. The four HALL hole places match the HALL Board's own order files [D, Inspector check 17 Dec 2026].

## Order files {#sec-files}

Table: Files for the order (EasyEDA Pro v4.1.128 export) {#tab-files}

| File | Content |
|---|---|
| Gerber zip | 21 files: 8 copper layers (top, inner 1–6, bottom), top and bottom mask and silkscreen, top paste, outline, plated, via and unplated drill files, document and drill-drawing layers, flying-probe file [D] |
| BOM | Bill of materials as exported: 104 lines, 629 parts; every line has an LCSC part number. For checks [D, C] |
| Order BOM | Bill of materials for JLCPCB: 96 lines, one per LCSC part number, 629 parts; made by script from the BOM, with the two second-source swaps in @sec-stock. **Give JLCPCB this BOM** [D, C] |
| CPL with the 629 placed parts | Pick-and-place: 629 rows, the same set as the BOM, all on the top side. **Give JLCPCB only this placement file** [D, Inspector R3 check] |
| Full CPL (652 rows) | Placement of all parts, including the 22 not-fitted parts and the processor module U201. For checks only, not for JLCPCB [D] |
| `Inclusia_Motherboard_v1.0.0-rc.1_SCH.pdf` | Schematic with cover, 27 pages, for checking and repair. Made after the schematic look pass (sheet notes, title blocks, cover), which changed no part, net or connection [C] |
| `Inclusia_Motherboard_v1.0.0-rc.1_STEP.zip` | 3D model (EasyEDA Pro export) |
| `data/INC-MB-BG_annex_polarity.csv` | Pin-1 table of the 134 polarity-sensitive parts, published with this note |

## JLCPCB options {#sec-options}

Table: Board and assembly options (from the order-notes draft; checked against the SL8D design files where they say anything) {#tab-options}

| Option | Choice | Note |
|---|---|---|
| Layers | 8 copper layers | L1 signal (no copper pour), L2 ground, L3 signal, L4 ground, L5 3.3 V plane with 8 short signal tracks, L6 signal, L7 ground, L8 signal with one ground area under U201 [D] |
| Stack-up | JLC08161H-3313 (designed for 90/100 Ω pairs); impedance control **not** ordered for this build | Check on the order day that this stack-up is still offered. No design file names the stack-up; it comes from the order-notes draft [D]. Impedance control off: decision of 19 Dec 2026 after the inspector's quick view, which found the USB high-speed, Ethernet and RMII lines within their limits without it [MB-DEC-001, MB-CHK-012] |
| Size, thickness | 185.2 × 125.3 mm, 1.6 mm | The outline Gerber shows 185.2 × 120.0 mm plus a rear tab from x 141.9 to 177.4 that reaches y 125.3, with 0.5 mm corner arcs [D] |
| Material, copper | FR-4 TG155; outer 1 oz, inner 0.5 oz | The port feeds run on the inner 0.5 oz layers; 1 oz inner is not needed for this order [D] |
| Surface finish | ENIG | Required for the filled and capped vias in pads [D] |
| Solder mask, silkscreen | Green, white | All Inclusia boards |
| Via covering | Epoxy filled and capped, including the 194 vias in pads | 3,106 vias in all, every one a through via [D] |
| Smallest features | Via 0.35 mm pad / 0.20 mm drill (23 vias); track 0.10 mm; gap 0.10 mm on the dense nets, 0.16 mm elsewhere; copper to board edge 0.30 mm (planes 0.387 mm) [D] | JLCPCB's limit for 8-layer track width is 0.09 mm [D, draft] |
| Order number | “Specify a location” | The text “JLCJLCJLCJLC” on the bottom silkscreen marks the place [D] |
| Confirm production file | Yes | To see the edge rails and break-off tabs before production |
| Assembly | **Standard PCBA, top side only**; 629 placed parts | No part is on the bottom side; the export has no bottom paste layer [D] |

### Impedance {-}

Table: Tracks designed for an impedance (order-notes draft, design target ±10 %; track widths in mm, checked in the SL8D tracks; impedance control is not ordered for this build) {#tab-imp}

| Target | Nets | L1 / L8 | L3 | L6 |
|---|---|---|---|---|
| 90 Ω pair | SVC_DP/DN, SVCCON_DP/DN, USBHS_DP/DN | 0.136, gap 0.15 (SVCCON 0.18–0.22) | – | – |
| 100 Ω pair | ETH1_TX, ETH1_RX, ETH2_TX, ETH2_RX, ETH2C_TX, ETH2C_RX | 0.104, gap 0.15 (ETH2C 0.22) | 0.100, gap 0.15 (ETH1) | – (see below) |
| 50 Ω single | RMII_*, KSZ_RXD0/1, KSZ_CRS_DV, SD_CLK, SD_CMD, SD_D0–D3 | 0.151 | 0.121 | 0.121 |

The reference planes are L2 for L1 and L3, and L7 for L6 and L8. The TDM audio and SPI lines and the 12 Mbit/s USB lines have no impedance target [D, draft]. The SL8D widths match this table [C]. Known difference, accepted: ETH1_TX_N has a 9.7 mm piece on L6 at 0.100 mm, and the table has no L6 row for the 100 Ω pairs. At 100BASE-TX this piece is electrically short; the L6 row is added at the next revision [D, design-team decision 19 Dec 2026]. The new USB pair to J405 (USBFS_DP_P4/DN_P4) runs at 0.10 mm under its own design rule; widening it is listed for the next revision [D].

### Assembly requests in the order remark {-}

Draft text of the remark, item by item [D, order-notes draft; item 2 follows the decision of 19 Dec 2026 to order without impedance control, MB-DEC-001, MB-CHK-012]:

1. Vias: epoxy filled and capped, including vias in pads. Via diameters in pads 0.35, 0.40, 0.45 and 0.60 mm; drills 0.20 and 0.30 mm. Do not fill component holes.
2. Stack-up JLC08161H-3313, without impedance control; please do not change track widths without asking.
3. J702 pegs: one hole each, 1.00 mm, unplated.
4. Edge rails on the two long edges only, milled gap with stamp holes, no V-cut. The rear rail follows the step of the board edge (y 120.0; x 141.9–177.4 reaches y 125.3). J403 and the J501 shield overhang the rear edge by 3.0 mm: keep the rear rail clear of them.
5. Please send the production file for approval.

The overhang of J403 and the J501 shield is 3.0 mm in this design [D]. The Enclosure team checked the case against this board: no clash with the makers' part sizes [D, Enclosure check].

The four J403 shell legs keep their paste (pin-in-paste) [D, Inspector export check 18 Dec]. They are not named in the remark, so that the remark raises no questions; they are checked in the JLCPCB preview instead (order-day check 3) [D, design-team decision].

## Parts and stock {#sec-stock}

- 104 BOM lines, 629 placed parts, 96 different LCSC part numbers [C, SL8D export]. The class split (Basic or Extended) was counted for SL8B (35 Basic, 62 Extended, 3 unclear) and not again for SL8D; check the class of every line on the order day, in particular C1525, C52923, the new C471046 and the two order-BOM numbers C17702953 and C844478 [D, MB recount].
- Check the stock of every line on the order day. J301 (C160390), J405 (C160391) and J403 (C5368946) are new Extended parts [D].
- The slot switches U1102–U1702 are TPS22953DQCR (C471046, WSON-10 2 × 3 mm), because the earlier TPS22953DSQR (C2680343) was out of stock at JLCPCB and LCSC. Same chip and pin order; the land follows TI’s DQC drawing [D, MB-PKG-001].
- The order BOM uses two second sources in place of the design’s LCSC numbers: Q1101, Q1201, Q1401, Q1601 AON6407 (C13899) → MSKSEMI AON6407-MS (C17702953; fallbacks C7603355, C5148668), and R309 (C844275) → Vishay WSL0805R0100FEA18 (C844478). The design files keep the original numbers; nothing else differs between the BOM and the order BOM [D, design-team decision of 19 Dec 2026; C, Inspector SL8D export check, report of 19 Dec 2026, 10:25].
- F801 and F802 (both JK-nSMD035-16, C369158, 0.35 A hold) have **no approved substitute**; C89652 is not one. If the part is out of stock, the design team decides [D].
- R507 must be a 1 % part; the BOM has 11.8 kΩ 1 % (C93752) [D].
- BOM line 10 (100 nF, C1525, six parts) has no maker part number in the export; the LCSC number is the reference [D].

### Order-day checks on the JLCPCB page {-}

No questions go to JLCPCB for this order [D, design-team decision]. On the order day, check on the JLCPCB page:

1. Stock of J403 (C5368946). The fallback part C47817612 fits the same footprint [D, Inspector socket-drawing check]. Stock of C471046 (the seven slot switches).
2. The part class (Basic or Extended) of C1525, C844275 and C52923.
3. In the assembly preview: the four J403 shell legs show as plated slots with paste [D, Inspector preview list]. The six turned 74LVC1G125 (U104, U1311–U1711) show pin 1 as in @tab-polarity, like U1412 [C, Inspector SL8D export check, report of 19 Dec 2026, 10:25].

### Reflow {#sec-reflow}

- JLCPCB Standard assembly reflows at a peak of 240 ± 5 °C [D, JLCPCB answer for the HALL Board order]. The Motherboard follows JLCPCB's Standard process; the 260 °C rule for the cards does not apply to it.
- **Known limit:** T501 (Pulse HX1188NLT, C9363) is rated for at most 245 °C [D]. The Standard peak stays within this rating at the top of its tolerance [C]. T501 stays in the JLCPCB order.
- Parts without a published reflow rating are assembled under the same Standard process: U406, U408, U315, U1103, U1203, U1303, U1503, U1703, Y402, Y501, SW101, SW201, Q704, D103, D405–D407, D101, D501, the 2N7002 transistors (Q702, Q703, Q1102, Q1202, Q1402, Q1602), C523, C901 and C904 [D]. The ratings of the parts new in this design state (J301, J405, J403, U220–U224, U322, U327, U1304–U1704, the RN arrays, the slot switches U1102–U1702 in the DQC package) and of R309 were not looked up.

## Not fitted on purpose {#sec-dnp}

22 parts are drawn and have pads but are not fitted: R323, R324, R505, R506, R520, R951, R954, C111, C214, C215, C364–C368, C370–C372, C374–C377 [D].

- R505 and R506 would load the 50 MHz RMII clock.
- R323 and R324 are second pull-ups on the UART receive lines; R520 is an extra pull-up on KSZ_SPISN.
- C111, C214 and C215 are extra 10 µF capacitors on the module rail VMOD.
- C364–C377 are current-monitor input filters, fitted only if the readings show switching noise.
- R951 and R954 are options to tie the chassis copper hard to ground at J501 and at mounting hole MH4.

Paste openings on their pads stay; this is harmless [D]. The processor module U201 is also not in the JLCPCB order (@sec-u201). The 3 fiducials (FID1 at 5.0/10.0, FID2 at 180.75/7.0, FID3 at 11.5/113.25) and the 13 probe pads are bare copper on purpose [D].

## Steps done by hand {#sec-hand}

### Processor module U201 {#sec-u201}

U201 (Waveshare ESP32-P4-Core-32MB) is fitted by the owner after delivery. Its 76 lands have **no paste openings** on the board: the paste is printed on the module with a jig and stencil [D].

1. Find pin 1: only the **white** dot on the module's blue board counts. Put it at the front-left corner, next to the print “PIN 1 / WHITE DOT” (pin 1 pad at 151.00/39.50) [D].
2. Before soldering, beep the module: holes 1 and 2 together are 3.3 V; hole 4 and the first hole round the next corner are ground [D].
3. Before heating, cover R250, R255, R248 and U220 with Kapton tape. They sit 0.33–1.08 mm from the lands [D].
4. After fitting, check with a loupe for a bridge between R250 and module hole 3, and for moved or tombstoned small parts [D].

Parts within 3 mm of the U201 lands that are new since the order-notes draft: R250 0.33, R255 0.74, U220 1.03, R248 1.08, U221 2.06, U224 2.71, R257 2.97 and C220 2.98 mm. None lies under the module, and none is taller than 1.45 mm [D, Inspector ruling].

### Key pins in the slot sockets {-}

Fill hole 9 of each slot socket J1101, J1201, J1301, J1401, J1501, J1601 and J1701 with a key pin: a cut-off header pin, flush with the socket top (at most 0.5 mm proud), glued. That is 7 per board. **Not J801**: its pin 9 is a front-panel encoder line. A “K” is printed at pin 9 of all seven sockets. On the board, pin 9 stays ground [D].

### Through-hole parts {-}

18 parts are through-hole: J101 (40-pin right-angle header to the Power Board), J102, J501, J502, J610, J703, J801, the seven slot sockets J1101–J1701 and the four jumper headers JP1101, JP1201, JP1401, JP1601. **JLCPCB fits all of them** with its through-hole service as part of the Standard assembly; the owner solders none of them [D, design-team decision]. J702 (microSD) and J403 (USB-C) are surface-mount parts with peg holes and legs [D].

## Parts to buy separately {#sec-separate}

Table: Not in the JLCPCB order (per board) {#tab-separate}

| Item | Qty | Note |
|---|---|---|
| ESP32-P4-Core-32MB module (U201) | 1 | Fitted by the owner (@sec-u201) |
| Solder paste for U201 | 1 small syringe or jar | Lead-free SAC305, no-clean, type 4 [E] |
| Module jig with paste stencil | 1 | Prints the paste on the module [D] |
| Kapton tape, loupe | – | For the U201 steps |
| Key pins | 7 | Cut-off 2.54 mm header pins (hole 9 of J1101–J1701) |
| Jumper caps 2.54 mm | 4, plus 2 spare | For the 4 jumper headers JP1101, JP1201, JP1401, JP1601 (each printed “12V”: 12 V to the card in slot S1, S2, S4 or S6). Slim caps, top at most 8.5 mm above the board [D, Enclosure check]. Fitted by default: JP1101 and JP1201 (the planned Audio IN and Audio OUT cards use 12 V); JP1401 and JP1601 stay open, because their planned cards need no 12 V [D, design-team decision] |
| M2.5 screws and standoffs, board to case | 11 places | Screw lengths, standoff height and washers are OPEN with the Enclosure team: don't buy before that |
| M2.5 standoffs 11 mm and screws, board to HALL Board | 4 places | As in INC-HALL-BG |

### Mounting holes {-}

15 plated holes, 2.70 mm drill, 5.0 mm pad on all 8 layers. The holes are not parts: they have no rows in the placement file, the BOM or the netlist. The names below are those of the design work files, as in INC-MB-DS; older files number some holes differently [D].

**Hole names are document labels only; the position is binding.**

Table: Mounting holes (centre, mm) {#tab-holes}

| Hole | x, y | Use |
|---|---|---|
| MH1 | 4, 4 | case |
| MH2 | 62, 4 | case |
| MH3 | 122, 4 | case |
| MH4 | 176, 4 | case; chassis copper island with C904, R904 and R954 |
| MH5 | 4, 62 | case |
| MH6 | 62, 62.5 | case |
| MH7 | 123, 62 | case |
| MH8 | 164, 34 | case |
| MH9 | 4, 116 | case |
| MH10 | 96, 73 | HALL Board (11 mm standoff) |
| MH11 | 129, 73 | HALL Board |
| MH12 | 177, 70 | case |
| MH13 | 67, 102 | HALL Board |
| MH14 | 124, 100.5 | HALL Board |
| MH15 | 181, 108 | case; must touch bare metal in the case; chassis copper island with J403, J501, C901, R901 and R951 |

- Screw heads and standoffs at most 6 mm across; no flat washers [D].
- At MH4 (176, 4): the parts side only takes a head of at most 4.5 mm (M2.5 socket cap, DIN 912), with no washer. The pads of C904, R904 and R954 start 2.45 mm from the hole centre. A standoff under the board may be up to 6 mm across [D].
- On the outer layers, other-net copper is at least 3.21 mm from every hole centre, except the MH4 pads above [C].

## Checks on arrival {#sec-arrival}

1. Count the boards against the order. The bottom silkscreen reads “INCLUSIA HUB MOTHERBOARD v1.0.0-rc.1”, the official name of this board.
2. Edges where the rails were broken off: no stub or crack at the overhanging parts. J101 overhangs the right edge by about 5.2 mm, J702 the front edge by up to 1.7 mm, and J403 and J501 the rear edge by about 3.0 mm [D].
3. U201 lands: clean, with no paste or solder on them.
4. Polarity of the diodes, transistors, ICs and connectors against @tab-polarity.
5. No solder bridges at the fine-pitch parts (U501, U408, U406, the INA3221 monitors).
6. Slot sockets J1101–J1701 and J801: seated flat and fully soldered.
7. Continue with stage 0 of the test plan INC-MB-TP before any power is applied.

## Open points before the order {#sec-open}

Table: OPEN points named in this note (sources disagree or not settled) {#tab-open}

| No. | Point | Who decides |
|---|---|---|
| 1 | Number of boards | Owner (order item) |
| 2 | Screw lengths, standoff height under the board, washers | Enclosure team |

## Annex A: Polarity table {-}

Table: Where pin 1 sits, by part type and rotation (rotation from the placement file; pin-1 side seen from the top, “rear” = +y, “front” = −y). All 134 parts with their pin-1 pad and net are in `data/INC-MB-BG_annex_polarity.csv` [D, C]. There are no LEDs and no polarised capacitors on the board. The ESD diodes D103 and D405–D407 (LESD5D5.0CT1G) are two-way parts, so their direction does not matter [D, LRC datasheet p.1]. The rows of the 13 parts changed in SL8D (U104, U1311–U1711, U1102–U1702) come from the SL8D placement file: the six 74LVC1G125 have exactly the pin-1 offsets of the same part at the same rotation (U1412, U222, U1613), and the pin-1 corner of every changed part is the same as before [C, Inspector SL8D export check, report of 19 Dec 2026, 10:25] {#tab-polarity}

| Parts | Type | Rotation | Pin 1 |
|---|---|---|---|
| D101, D501 | 1N4148W | 270 | rear (pin 1 = cathode in the datasheet; check the band in the JLCPCB preview) |
| J101 | 2 × 20 right-angle header | 90 | right, front |
| J102 | JST XH 2-pin | 0 | right; “+” printed |
| J301 | JST SH 4-pin | 180 | right, rear |
| J403 | USB-C GT-USB-7004B | 180 | right, front; leg “1” is chassis |
| J405 | JST SH 5-pin | 90 | left, rear |
| J501 | RJ45 HY911105AE | 180 | right, front |
| J502 | 6-pin 1.25 mm | 90 | rear |
| J610 | 2 × 8 header | 0 | left, front |
| J702 | microSD | 0 | right, rear |
| J703 | fan header 4-pin | 180 | left |
| J801 | 2 × 8 header | 270 | left, rear |
| J1101, J1201, J1301, J1401, J1501, J1601, J1701 | 2 × 20 socket | 90 | left, front; “1” printed outside the body |
| JP1101, JP1201, JP1401, JP1601 | 2-pin header | 270 | rear |
| Q701 | AO3401A | 0 | right, front |
| Q702, Q1102, Q1202 | 2N7002 | 180 | left, rear |
| Q703, Q1402 | 2N7002 | 270 | left, front |
| Q1602 | 2N7002 | 90 | right, rear |
| Q704 | MMBT3904 | 180 | left, rear |
| Q1101, Q1201, Q1401, Q1601 | AON6407 | 0 | left, front |
| SW101 | tact switch | 180 | right |
| SW201 | tact switch | 90 | front |
| T501 | HX1188NLT | 90 | left, front |
| U101, U102, U1603 | TPS62825 | 0 | left, rear |
| U1403 | TPS62825 | 270 | right, rear |
| U103 | TPS3839 | 180 | left, rear |
| U105 | TPS3700 | 270 | left, rear |
| U201 (owner fits) | ESP32-P4-Core-32MB | 90 | left, front (white dot) |
| U220 | SN74LVC3G34 | 90 | right, rear |
| U221, U1311, U1412, U1414, U1511, U1619, U1711 | SN74LVC1G125 | 270 | left, rear |
| U104, U222, U1119, U1411 | SN74LVC1G125 | 90 | right, front |
| U224, U1112, U1413, U1419, U1612, U1614 | SN74LVC1G125 | 0 | left, front |
| U1611, U1613 | SN74LVC1G125 | 180 | right, rear |
| U301, U312 | TCA9548A | 270 | left, rear |
| U302, U303, U306, U307 | INA3221 | 90 | left, front |
| U304 | INA3221 | 180 | right, front |
| U308 | INA3221 | 0 | left, rear |
| U309, U310, U311 | TMP112 | 0 | right, front |
| U313, U1104, U1204 | TCA9555 | 0 | left, front |
| U314 | TCA9555 | 270 | left, rear |
| U315 | EMC2101 | 0 | left, front |
| U316, U807, U808 | TPD4E05U06 | 90 | right, front |
| U407 | TPD4E05U06 | 0 | left, front |
| U806 | TPD4E05U06 | 270 | left, rear |
| U322 | SN74LVC1G332 | 180 | left, rear |
| U327 | TPS2553 | 90 | right, rear |
| U406 | CH342F | 90 | left, front |
| U408 | CH334F | 0 | left, front |
| U412 | TS3USB221A | 0 | left, front |
| U413 | TPS70933 | 90 | right, rear |
| U501 | KSZ8863RLL | 180 | right, rear |
| U1102, U1202, U1302, U1402, U1502, U1602, U1702 | TPS22953DQCR | 0 | left, front |
| U1103, U1203, U1303, U1503, U1703 | XC6206P332 | 0 | right, front |
| U1105, U1206, U1305, U1405, U1705 | SN74LVC244A | 0 | left, front |
| U1406 | SN74LVC244A | 90 | right, front |
| U1505, U1605 | SN74LVC244A | 270 | left, rear |
| U1606 | SN74LVC244A | 180 | right, rear |
| U1220, U1310, U1415, U1417, U1710 | SN74LVC1G32 | 0 | right, front |
| U1410, U1510, U1610 | SN74LVC1G32 | 270 | left, front |
| U1420, U1615 | SN74LVC1G32 | 180 | left, rear |
| U1617, U1620 | SN74LVC1G32 | 90 | right, rear |
| U1304, U1404, U1504 | TCA9535 | 0 | left, front |
| U1604, U1704 | TCA9535 | 90 | right, front |
| Y402 | 12 MHz crystal | 270 | left, rear |
| Y501 | 25 MHz oscillator | 90 | right, front |

## Annex B: File checksums {-}

Table: SHA-256 of the order files and the schematic PDF, exported from the design project after the import into the original project, 19 Dec 2026 [C] {#tab-hash}

| File | SHA-256 |
|---|---|
| Gerber zip | `ac730d2dafd2a4de2bd45010769b37067638fbb4d803ce63ba9ad12df94cab35` |
| BOM | `a1319df28e7aa602fbf5d9c66ea7ace95be4c0c54c1992ea698df5a47901c399` |
| Order BOM | `61fc5faa33c270c6fcd1cbc79a5b0d5347ea88c2623f0a761f1586e9e6d2c198` |
| CPL, 629 placed parts | `83d2021d09260705fddf291b3d385bdb46833e950add027e8c7ea609dedd106f` |
| Full CPL, 652 rows | `a2cc51cb7a3effbf1928ee58fc25d57af786e7d78f890c9b0608dd09b8656e62` |
| Netlist (EasyEDA JSON) | `cb45a93c78db7f3b98a504f8dd4a46557713b6a78f0a12c0fbe6520e91970fa5` |
| 3D model (STEP, zipped) | `6c333def8788bb432d01560a17247c0b91a17bf3d3b5a8db67e6c83869de8e7b` |
| Schematic PDF, 27 pages | `d381260144edc41ef5a274c2238ce32d73854b1587f72822d63420067e2240c3` |

Compared with the export of the test import (SL8D_R6): the BOM, the order BOM and both placement files are byte-identical; the netlist has the same parts, pins and nets (only the project’s internal library and channel IDs differ); the Gerber files have the same objects on every layer, apart from one short plane fill stroke on the inner layers 1, 3, 4 and 6 that the test re-export had lost and this export has again; the drill files differ only in their date lines [C]. The schematic PDF was exported after the schematic look pass (sheet notes, title blocks, cover); the netlist, BOM and electrical rule check of the design project were the same before and after that pass [C]. The inspector compared the order files of this export with the files checked before and found no must (INC-MB-AR EV-50). The design package SL8D_R6 lists 73 files with their SHA-256 in its `SHA256.txt`; all 73 verify, and the list itself has the SHA-256 `fa1db7facd2f2898…` [C, D].

## Colophon {-}

- **Document**: INC-MB-BG revision 1.5, Preliminary, 2026-12-19.
- **Source**: `docs_oshwlab/src/INC-MB-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Motherboard v1.0.0-rc.1 - Build and Ordering Note* (INC-MB-BG, revision 1.5). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 19 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets and design files, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
