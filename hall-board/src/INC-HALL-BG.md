---
doc_id: INC-HALL-BG
title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, parts the owner fits and checks on arrival for v1.0.0-rc.2"
doc_type: Build guide (ordering part)
board: "HALL Board"
board_version: "v1.0.0-rc.2"
applies_to: "HALL Board v1.0.0-rc.2 (layout of 24 Dec 2026, Gerber sha256 d07187e4…; not yet ordered)"
revision: "3.0"
status: Preliminary
date: 2026-12-27
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["rc.1 text: hardware inspector session (order-file and JLCPCB preview checks), independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md), and Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md)", "rc.2 checks quoted here: hardware inspector session (HALL_rc2_20261221-0726, HALL_rc2_preorder_20261221-1724) and the Motherboard supervisor's fit gate on the Motherboard v1.0.0-rc.2, 21 Dec 2026", "rc.2 text: independent review by a separate Claude session, 23 Dec 2026 (REVIEW_r2.0.md, 42 findings); fixes in revision 2.1"]
approver: Kyriakos Liarakos (revision 3.0 approved 2026-12-27; revision 2.1 approved 2026-12-24; revision 2.0 approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "GitHub release hall-board-v1.0.0-rc.2 of https://github.com/ecoframes-inclusia/inclusia-hub-hardware (folder hall-board). The OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk, holds the board “HALL Board v1.0.0-rc.2” and follows when its page is published (OPEN). rc.1: release v1.0.0-rc.1 of the same repository"
summary: >-
  What you need to order the HALL Board v1.0.0-rc.2 from JLCPCB with assembly, which options to choose and why, what
  the owner fits by hand (the J611 socket and the jumper shunts), what to buy separately, and what to check when the
  boards arrive. rc.2 is not ordered yet. It is meant for JLCPCB Economic assembly, top side only, with 67 parts fitted
  by JLCPCB. Prices and stock change every day, so check them again on the order day.
keywords: [build guide, ordering, JLCPCB, PCBA, Economic assembly, BOM, CPL, Gerber, HALL Board, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: status wording, schematic and STEP file names, quantities, standoffs, mating plugs", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: board count (5 PCBs, 2 of them assembled), polarity table in this document, Annex B table and public files listed, Power Board 12 V limit, mating-part series and OPEN order codes, standoff wording, approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); Phoenix plug order codes 1840382 / 1840405 (-ST, not -STF); schematic errata note removed (notes corrected)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: Power Board 12 V limit: wording aligned with INC-PWR-TP; withdrawn before release, because the parts change was not yet proven", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Power Board 12 V limit: it ends when C139 and C140 are confirmed as the 50 V parts in the parts list sent with the order, or replaced. The parts list shows the 50 V parts (checked on 15 Dec 2026); the check on delivery stays. The limit itself is unchanged", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-21, status: Preliminary, change: "Revision for HALL Board v1.0.0-rc.2 (CHANGELOG_HALL_v1.0.0-rc.2.md). Power input removed, so the Power Board leads J606/J608 and their parts are gone from this note; RS-232 on an on-board DE-9 (the rc.1 ribbon lead to a panel DE-9 is no longer needed); Panasonic TX2-5V through-hole relays; JLC Economic assembly, top side only, 29 BOM lines and 67 JLC-fitted parts; J611 and the jumper shunts fitted by the owner, with fitting steps; order files, options, order remark, stock, not-fitted list, polarity table and arrival checks updated. Revision 1.9 stays valid for the rc.1 boards on order", by: HALL Board documentation session, ecn: "–"}
  - {rev: "2.1", date: 2026-12-24, status: Preliminary, change: "Fixes from the independent review of revision 2.0 (REVIEW_r2.0.md, 23 Dec 2026): Gerber size 330,873 bytes; C96446 fallback changed to C92487 (16 V; supervisor decision of 23 Dec); fit result dated 21 Dec; DE-9 tails over the Motherboard rc.2 USB-A sockets (frozen layout of 24 Dec, sockets 6.9 mm high): 2.54 mm free under the pins, 1.34 mm under the board locks, polyimide tape on the sockets a must; cable and plugs together on the bench OPEN; relay gate with both criteria; order-day notes on the two expected footprint-text differences and on silk waiver F1; finest pitch 0.5 mm (resistor arrays); Annex B 8 rows for 18 capacitors; order gate named; evidence IDs from the one register (INC-HALL-AR Annex A); source line names the GitHub release; related documents at revision 2.1. No change to the board", by: HALL Board documentation session, ecn: "–"}
  - {rev: "3.0", date: 2026-12-27, status: Preliminary, change: "Layout of 24 Dec 2026 (owner decisions of 24 Dec 2026): J602 moved to x 103.00, centred between the terminal blocks, DE-9 tab x 85-119; shell and board locks on their own nets CHASSIS_DE9_A and CHASSIS_DE9_B, joined by the shell and the case (screw posts hold the rear plate); revision strap U601 P17 = 1; Motherboard v1.0.0-rc.2 socket positions; file names and hashes of the new export; 27 Dec 2026: also designed for the Motherboard v1.0.0-rc.3 (checked on the design files of both boards); 5 V supply named PORT7, as on the Motherboard; circuit unchanged; schematic PDF of 27 Dec 2026 (4 pages)", by: HALL Board documentation session, ecn: "–"}
related:
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet", rev: "3.0"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Bring-up and Test Plan", rev: "3.0"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "3.0"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Status of the order {#sec-status}

Table: Which HALL Board goes with which Motherboard {#tab-pairing}

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this document) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (under development; rc.2 was ordered on 27 December 2026, rc.3 is for review and not ordered) | on the Motherboard; the HALL Board has none |
| v1.0.0-rc.1 | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2 (J201/J202)); its documents stay in release v1.0.0-rc.1 |

- **Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects the power to come in through the HALL Board.
- **HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches; the Power Board is then fed from the Motherboard v1.0.0-rc.2, and the firmware is planned to get a setting for this case.


> [!IMPORTANT] **Layout of 24 Dec 2026; not yet ordered; no values from a real board.** HALL Board v1.0.0-rc.2 is designed **only for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3**: it has no power input of its own and takes all its power through J611 [D, CHANGELOG; HALL-RC3-PAIR]. When to order it, and how many, is the owner's decision (OPEN). **Prototype quantity only.** The rc.1 quantity gate (bench test T-PD-DB of the USB-C input) does not apply: rc.2 has no such input. Which bench results gate a larger order is a supervisor and owner decision (OPEN); candidates are gates G-J611 and G-RELAY-HOT on both boards (INC-HALL-TP).

The rc.1 boards, ordered from the board maker on 13 Dec 2026, serve for bench bring-up with the Motherboard v1.0.0-rc.2 (owner decision, 21 Dec 2026). For those boards, revision 1.9 of this document stays valid.

**Layout of 24 Dec 2026.** The layout of 21 Dec 2026 was published but never ordered. On 24 Dec 2026, at the owner's request, the DE-9 J602 moved 2 mm to the middle between the terminal blocks (tab now x 85–119), its shell and board locks moved to their own nets CHASSIS_DE9_A and CHASSIS_DE9_B (joined by the shell and the case) because its screw posts hold the enclosure's rear plate, and U601 P17 became a revision mark (reads 1). The version stays v1.0.0-rc.2; no part was added or removed [D, INC-HALL-AR r3.0]. Under the DE-9 tab the Motherboard has two USB-A sockets J1906/J1907, which sit at x 94.00 and 112.00, centred on J602 like the DE-9; the microSD socket J702 sits at x 128.00 [D, Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 placement lists].

The Motherboard v1.0.0-rc.2 keeps J610 and its pin map (checked pin for pin, supervisor sign-off of 21 Dec 2026 [D, HALL-RC2-SIGN]) and the four standoff holes. On rc.2, J611 keeps its rc.1 position, pin map and bottom side, and the holes stay at MH10 (96, 73), MH11 (129, 73), MH13 (67, 102) and MH14 (124, 100.5) [D, CHANGELOG]. The supervisor's fit gate on the Motherboard v1.0.0-rc.2 design of 21 Dec 2026 (about 18:12) passed: the DE-9 tab is clear of Motherboard parts, at least 5.8 mm stays free under the HALL Board's through-hole leads [C], and the microSD card path is clear [D, RC2_COPY_RECORD]. On the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 two USB-A sockets (J1906/J1907, C7419805, 6.9 mm high [D]) sit under the DE-9 tab (at x 94.00 and 112.00), their tops 4.14 mm below the HALL Board [D, HALL-DEC-001; C]. The DE-9 pins end 1.6 mm and its board locks 2.8 mm below the HALL Board, so 2.54 mm and 1.34 mm stay free; with solder 2.24 mm and 1.04 mm, in the worst case 1.30 mm under the pins and 0.10 mm under the locks [C, HALL-DEC-001, 24 Dec 2026, gaps worked out by the Enclosure session]. A board lock touching a USB-A shell does no harm, as both are chassis; the signal pins must not touch. **Polyimide tape on the tops of J1906 and J1907 is a must before any HALL Board goes on** (rc.1 as well); do not cut the DE-9 pins or board locks (@sec-owner-fit). J611 to J610 passed again on the Motherboard's 24 Dec morning layout, 16 of 16 [C, HALL-DEC-001]. A DE-9 cable next to two USB-A plugs is checked on the bench (OPEN).

## Order files {#sec-files}

Table: Files for the order (EasyEDA Pro export of the layout of 24 Dec 2026) {#tab-files}

| File | Content |
|---|---|
| `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_GERBER.zip` | Gerber and drill files: 4 copper layers, top/bottom mask and silkscreen, paste, outline, drill files, flying-probe file (it still names the 5 V net P1_MB, its name before 27 Dec 2026). Outline 79.4 × 51.0 mm, from (62, 69) to (141.4, 120), plus a DE-9 tab at x 85–119 that reaches y 125.78, so about 56.8 mm deep in all [D; C]. 330,800 bytes; SHA-256 starts `d07187e488b5c0f0` |
| BOM for JLCPCB | `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_BOM.csv`, made from the columns of the EasyEDA export; 29 lines, 67 parts (Comment, Designator, Footprint, LCSC part number); J611 and the not-fitted parts are left out. The relay footprint name “RELAY-TH_TX2-3V” is a library name: the part is the 5 V type TX2-5V (C192257), as the comment column says. SHA-256 starts `597099b1bcdd2937` |
| CPL (pick-and-place) for JLCPCB | `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_CPL.csv`, from the EasyEDA export; 67 rows, all on the top side; no J611 row. SHA-256 starts `05a525ea47f356aa` |
| `Netlist_HALL_rc2_20261224_nets.txt` | Netlist (85 nets; the 5 V net is PORT7 since 27 Dec 2026), for checking only; not sent to JLCPCB. SHA-256 starts `61321149f9806e60` |
| Schematic PDF and 3D model (STEP) of rc.2 | `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_SCH.pdf` (4 pages, PDF of 27 Dec 2026) and `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_STEP.zip`, published with these documents; their SHA-256 values are in the hall-board README |
| Capacitor voltage check (Annex B of INC-HALL-AR) for rc.2 | `data/INC-HALL-AR_annexB_capacitor_voltage.csv` (8 rows covering the 18 fitted capacitors, all PASS; plus two rows for the C96446 fallback) |

The Gerber above is the layout of 24 Dec 2026: the Inspector-checked copper of 21 Dec (via fix M1, two silkscreen-only fixes) with the changes round J602 (INC-HALL-AR r3.0, layout change). The Inspector checked these order files on 24 Dec 2026: PASS, no severity 1 or 2 (HALL-RC2-CHK-005). **Only the files with 20261224 in their names and the SHA-256 values in this table are valid for the order.** The files of 21 Dec 2026 carry the same version number and the same board print: keep them away from the order. The fit to the order files of the Motherboard v1.0.0-rc.2 and the design files of v1.0.0-rc.3 is checked: J611 to J610 16 of 16, holes and sockets at the same places, no clash in the enclosure 3D check [C, HALL-RC3-PAIR, ENC-3D-20261226]; not measured on real boards yet (OPEN). The BOM and CPL come from the EasyEDA export columns; no column is typed by hand.

**On the order day** (each EasyEDA export needs the owner's OK):

1. Upload the files above as they are; their SHA-256 values are in the manifest. If anything is exported again, compare the new files with these first.
2. Leave J611 out of both files. A bottom-side row in the CPL could make JLCPCB treat the job as double-sided, which Economic assembly cannot take (Inspector S1).
3. Silk waiver F1: the printed part labels are 0.70–0.80 mm high, below the 1.0 mm card rule (the same as on rc.1). Before ordering, judge their legibility on a real HALL rc.1 board; if they are hard to read, rc.2 gets larger text first (supervisor waiver, 21 Dec 2026) [D, HALL-RC2-REC].
4. Upload the Gerber, BOM and CPL.

## JLCPCB options {#sec-options}

Table: Order options for rc.2 (proposed; nothing is ordered yet) {#tab-options}

| Option | Choice | Why |
|---|---|---|
| Assembly | **Economic, top side only** | All 67 JLCPCB-fitted parts are on the top side; J611, the only bottom-side part, is fitted by the owner. Economic allows “single sided placement (SMT/Thru-hole)” and 2 to 50 boards [D, JLC-WEB, read 21 Dec 2026] |
| Reflow | Fixed 255 ± 5 °C (Economic, not adjustable) | Every reflowed part is rated at 260 °C or more [D, B_reflow_stock_table; Inspector check B] |
| Quantity | OPEN (owner) | Stock was checked for 2 assembled boards [D] |
| Layers, thickness, material | 4 layers, 1.6 mm, FR-4 TG155, as rc.1 | The design and its trace widths assume it; Economic takes 4 layers and 0.8–1.6 mm [D] |
| Stack-up | JLC04161H-7628, as rc.1; impedance control: OPEN (not ordered on rc.1) | The DMX pair is the only controlled line |
| Copper | Outer 1 oz, inner 0.5 oz | Standard |
| Surface finish | ENIG, as rc.1: OPEN | rc.1 chose ENIG for the 0.4 mm-pitch U605 and U606, which rc.2 no longer has. The finest pitch on rc.2 is 0.5 mm (the 4 × 0402 resistor arrays RN601–RN605); the finest IC pitch is 0.65 mm (TSSOP U601, U603, U604) [D, BOM footprints] |
| Solder mask, silkscreen | Green, white | All Inclusia boards (owner decision) |
| Via covering | OPEN (rc.1: plugged) | The Gerber of 24 Dec has 254 vias (257 on 21 Dec), all tented, none in an SMD pad or a mask opening [D, Inspector M1 re-check; C, HALL-RC2-L24-CHK]. Three vias sit 0.044–0.049 mm from a mask opening; the Inspector accepted them |
| Confirm production file | Yes | To see the edge rails and break-off tabs before production |
| Confirm parts placement | Yes | Check pin 1 of the new parts in JLCPCB's preview: relays K670/K680, DE-9 J602 and diodes D630, D640, D670, D680 (@tab-polarity) |
| Bake, photo confirmation | OPEN (owner's choice) | — |

### Assembly requests in the order remark

1. Edge rails, if JLCPCB adds them: not on the DE-9 tab (x 85–119) or the J603/J604 connector faces along the rear edge at y 120; no V-cut. OPEN: whether JLCPCB adds rails to this board, and the wording of this request (owner and supervisor, on the order day).
2. Do not change any part orientation; ask first if any part does not suit the process.

The rc.1 requests for a 245 °C reflow peak (relays), for J611 on the underside and for the one-pass aluminium capacitor C627 are gone: rc.2 has through-hole relays, J611 is fitted by the owner and C627 was removed with the power input.

## Parts and stock {#sec-stock}

- 29 BOM lines, 67 parts fitted by JLCPCB: 22 reflowed lines (13 JLCPCB “Basic”, 9 “Extended”) and 7 through-hole lines (all Extended); so 13 Basic and 16 Extended lines in all [D, B_reflow_stock_table; C]. Each Extended line adds a loading fee [D, ORDER_NOTES].
- All 22 reflowed lines are rated at 260 °C or more [D; C for the 1N4148W-7-F, from its MSL 1 rating per J-STD-020]. The rc.1 parts without a published rating are gone: the diodes are now 1N4148W-7-F (C83528), RN601 now uses C25725 like RN602–RN605, and Q605, R662 and C645 were removed with the power input [D, RC2_COPY_RECORD].
- Stock on 21 Dec 2026 covered 2 assembled boards on every line [D, JLCPCB part pages]. Low stock to watch on the order day: C83528 (1N4148W-7-F, 453), C480590 (J603, 126), C3580663 (J604, 179) and C3034317 (Y601, 683) [D].
- If C96446 (10 µF 0603, 25 V) runs out: the fallback is C92487 (Samsung CL10A106MO8NQNC, 10 µF 16 V X5R 0603) [D, JLC part page; supervisor decision of 23 Dec 2026]. C602/C620 on PORT7 then have 2.68× and C604 on VISO 2.9× of their worst voltage (INC-HALL-AR Annex B). It is an Extended part (an extra loading fee), and its reflow rating must be read from the Samsung datasheet before it is used (OPEN). The fallback C19702 named in the stock table of 21 Dec is a 10 V part and is no longer used.
- Changes against the rc.1 BOM are only the planned ones: D630/D640/D670/D680 C81598 → C83528, J602 C5665 → C75750, K670/K680 C90259 → C192257, R671/R681 C18014 → C17888, RN601 C2028 → C25725. Every other line keeps its rc.1 LCSC number [D, RC2_COPY_RECORD]. The footprint name of K670/K680 reads “RELAY-TH_TX2-3V” in EasyEDA; it is the same TX2 through-hole footprint for every coil voltage, and the part is the TX2-5V [D].

## Not fitted on purpose {#sec-dnp}

C618 and C619 (2 kV stitch capacitors across the DMX barrier) and the 0 Ω options R604, R605, R606, R608, R609 (RS-232 hand-shake links) are drawn but not fitted. TP601–TP608, TP614 and TP615 are bare test pads (1.0 mm round pad, no paste) with no part [D, RC2_COPY_RECORD]. J611 is drawn but not in the JLCPCB order; the owner fits it (@sec-owner-fit). D605 and TP609–TP613 of rc.1 were removed with the power input.

## Through-hole parts {#sec-tht}

JLCPCB fits all through-hole parts in this order, all on the top side: J601 (DMX), J602 (DE-9), J603 and J604 (Phoenix-type headers), the relays K670 and K680, and the six jumper headers JP630–JP632 and JP640–JP642. On Economic assembly they are wave- or hand-soldered after the reflow, not reflowed [D, JLCPCB part pages “Wave Soldering”; RC2_COPY_RECORD]. The TX2 relay is rated for wave soldering at 260 ± 5 °C for about 6 s [D, Panasonic]. J611 on the underside is fitted by the owner.

## Parts the owner fits {#sec-owner-fit}

### J611 (2 × 8 socket to the Motherboard v1.0.0-rc.2)

J611 is a 2 × 8 female header, 2.54 mm pitch (LCSC C30734, as rc.1), one per board. It sits on the **underside** and mates with J610 on the Motherboard v1.0.0-rc.2 [D, rc.1 BOM; footprint, position and pin map unchanged on rc.2]. Fit it before the first fit on the Motherboard v1.0.0-rc.2.

You need: the assembled HALL Board, J611, a Motherboard v1.0.0-rc.2 with J610 fitted, the four 11 mm standoffs and their M2.5 screws (@tab-separate), and a temperature-controlled soldering iron.

1. Power off. If a QWIIC lead goes into the Motherboard's J301, plug it in now: J301 sits under the HALL Board [D, supervisor fit gate, 21 Dec 2026].
2. Fit the four standoffs to the Motherboard v1.0.0-rc.2. Before the HALL Board goes on, measure the Motherboard's USB-A probe pads D+ and D− (the HALL Board covers them), then put polyimide tape in two layers (at most 0.15 mm in total) on the tops of the USB-A sockets J1906 and J1907: this is a **must**, as the DE-9 pins and board locks end only 2.54 mm and 1.34 mm above them [C, HALL-DEC-001]. At these socket positions (x 94.00 and 112.00) both board locks and six of the nine DE-9 pins stand over the metal sockets [E, HALL-RC2-CHK-005]; measure the gaps again on the first box (OPEN). Do not cut the DE-9 pins or board locks; only a tail that reaches more than 3.2 mm below the HALL Board (longer than the drawing allows) is cut back to 3.2 mm; check this on the first unit [D, HALL-DEC-001, 24 Dec 2026].
3. Put J611 into its 16 holes from the **underside** of the HALL Board. Its outline and pin 1 are on the bottom silkscreen. Press the socket body flat against the board.
4. Plug J611 fully onto the Motherboard's J610, so that the HALL Board rests on all four standoffs. Fit the four screws.
5. Check before any soldering: the J611 body lies flat against the HALL Board underside, J611 is fully on J610, and the HALL Board sits flat on all four standoffs. Look from two sides: no tilt, no gap at one end, and no DE-9 pin or board lock touches the taped USB-A sockets.
6. Solder J611 from the **top** side of the HALL Board **while it stays plugged into J610**, so that it stays square to the mating header. Solder two opposite corner pins first, check step 5 again, then solder the other 14 pins.
7. Check all 16 joints: each one filled, no bridges between pins.
8. Remove the screws and lift the HALL Board straight up off J610, evenly, without rocking. Check J611 again from the side: flat and square, no tilt.

### Jumper shunts

Six 2.54 mm shunts go onto JP630–JP632 and JP640–JP642. This is plugging, not soldering. Fit them with the power off, in the default INT positions given in INC-HALL-DS (contact-input jumpers): JP630/JP640 on 2–3, JP631/JP641 on 2–3, JP632/JP642 fitted [D, ORDER_NOTES; jumpers unchanged on rc.2]. Never apply an external voltage to an input that is set to INT (INC-HALL-DS).

## Parts to buy separately {#sec-separate}

Table: Not in the JLCPCB order (per board) {#tab-separate}

| Item | Qty | Part | Note |
|---|---|---|---|
| J611 socket | 1 | 2 × 8 female header, 2.54 mm, LCSC C30734 | Fitted by the owner (@sec-owner-fit) |
| Jumper shunts | 6 | 2.54 mm shunt (LCSC C5305 or any) | Default INT positions in INC-HALL-DS (contact-input jumpers) |
| Standoffs and screws | 4 | M2.5 male-female standoffs, 11 mm, above the Motherboard v1.0.0-rc.2, with M2.5 screws; mounting holes Ø 2.7 mm | From the enclosure kit [D, HALL-DEC-001, enclosure entry of 8 Dec 2026; ORDER_NOTES]. The standoff height is unchanged from rc.1 [D, CHANGELOG]. Check at the first fit that the HALL Board sits flat on all four standoffs with J611 fully engaged on J610 (gate G-J611) |
| DMX lead J601 to panel XLR-5F | 1 | 3-wire lead, about 90 mm [E], with an XH-series 3-way housing and crimps on the board end and a panel XLR-5F socket (order codes OPEN, from the harness list) | J601 pin 1 to XLR pin 3, pin 2 to XLR pin 2, pin 3 to XLR pin 1; XLR pins 4 and 5 not connected [D, ORDER_NOTES]. Keep XLR pin 1 and the XLR shell free of the box ground, or the DMX isolation is bypassed (enclosure check OPEN) |
| Serial cable to the venue device | 1 | Cable with a DE-9 **female** plug on the HALL end, 4-40 jack screws | J602 is a DE-9 male (DTE) with 4-40 screws [D, CONNFLY drawing]: pin 2 RXD, 3 TXD, 5 GND; the shell is on CHASSIS_DE9_A/_B, not GND, and meets the case through the posts (INC-HALL-DS). A shielded cable connects its shield to the case, not to signal ground. Straight or null-modem depends on the venue device (OPEN, INC-HALL-DS) |
| Longer J602 screw posts (only if needed) | 2 | 4-40 hex screw posts with a longer stud, if the supplied posts cannot span 1.30 mm at the rear plate | The stud length of the supplied posts is not in the CONNFLY drawing (OPEN); measure the first part [D, decision log 24 Dec 2026] |
| Plugs for J603 and J604 | 1 each | Phoenix MC 1,5/4-ST-3,5 (J603) and MC 1,5/6-ST-3,5 (J604), 3.5 mm pluggable terminal plugs | The headers are unchanged from rc.1 (C480590, C3580663): Phoenix MC 1,5/4-G-3,5 (1844236) and MC 1,5/6-G-3,5 (1844252); the plug series is named in their datasheets [D]. Plug order codes: Phoenix 1840382 (J603) and 1840405 (J604) [D, header datasheet accessory list; Phoenix product page]. Use the plain -ST plugs, not the -STF screw-flange type (the headers have no flanges). Pull a plug out by its body (INC-HALL-DS) |

**Not needed on rc.2:** rc.1 needed two Micro-Fit input leads from J606/J608 to the Power Board (on rc.2 these leads go to the Motherboard v1.0.0-rc.2), and an IDC ribbon lead from the 10-way header J602 to a panel DE-9 male. rc.2 has the DE-9 on the board, at the rear edge [D, CHANGELOG].

## Checks on arrival {#sec-arrival}

1. Count against the order (quantity OPEN). The back silkscreen reads “INCLUSIA HUB HALL v1.0.0-rc.2”; it marks HALL Board v1.0.0-rc.2.
2. Board edges: if the boards come with edge rails, snap each rail off while you hold the board next to the break line, and file any mouse-bite nubs flush, mostly along the rear edge (y 120) and the DE-9 tab, which meet the enclosure [D, rc.1 JLCPCB file check, 21 Dec 2026]. The inside corners of the tab at (85, 120) and (119, 120) carry small milling radii, about 0.5–1 mm [E, Inspector]; that is normal.
3. DE-9 J602: seated flat, flange square and flush with the tab edge, in the middle between J604 and J603; both board locks soldered; the two 4-40 screw posts present. Relays K670/K680 (8.2 mm high [D]) seated flat.
4. Polarity of the relays, the diodes and the ICs against @tab-polarity.
5. No solder bridges at the 0.65 mm-pitch parts U601, U603 and U604.
6. J611 not fitted yet: fit it as in @sec-owner-fit, then the jumper shunts.
7. Continue with stage 0 of the test plan INC-HALL-TP revision 3.0 before any power is applied. The board gets power only through J611 from the Motherboard v1.0.0-rc.2. One bench gate is new on rc.2: each relay must pull in 10 of 10 times at 4.50 V when warm and 10 of 10 times at 4.60 V after a 1 h hot soak (gate G-RELAY-HOT; pick-up 3.75 V at 20 °C [D], about 4.35 V at 60 °C [C]) [D, CHANGELOG; supervisor rulings of 21 Dec 2026].

## Annex: Polarity table {-}

Table: Where pin 1, the cathode or “+” sits on the board (rotation as in the rc.2 CPL check copy). Unchanged parts as rc.1 [D, ORDER_NOTES; C, HALL-CHK-003]; new parts from the rc.2 records; the Inspector found pin 1 correct for K670/K680, J602 and the 1N4148W diodes in the CPL check [D, Inspector pre-order report, 21 Dec 2026] {#tab-polarity}

| Part | Rotation | Pin 1 or mark |
|---|---|---|
| D601 SM712 | 90 | pin 1 right, up |
| D630 1N4148W-7-F | 90 | cathode band down (pads and nets as rc.1 [C]) |
| D640 1N4148W-7-F | 180 | cathode band right (pads and nets as rc.1 [C]) |
| D670, D680 1N4148W-7-F | 0 | cathode (pin 1) on the relay coil + net; band on the left [C, from the D630/D640 rotations]; confirm against the silk in the JLCPCB preview (OPEN until the order day) |
| D631, D641 SMBJ28CA | 180 | bidirectional, either way |
| U601, U603, U604 | 0 | pin 1 left, down (dot) |
| U602 CA-IS3092VW | 90 | pin 1 right, down; isolated side faces the DMX zone (left) |
| U630, U640 LTV-357T-C | 0 | pin 1 left, up (dot) |
| Q670, Q680 (SOT-23) | 0 | pin 1 right, down |
| Y601 crystal | 270 | pin 1 left, up |
| K670, K680 TX2-5V relays | 0 | pin 1 = coil +, pin 12 = coil − [D, Panasonic TX catalogue, bottom view]; pin 1 as the silk mark (which corner: OPEN, check in the JLCPCB preview) |
| J602 DE-9 male | 180 | pin 1 at the +x end (right); pins 1–5 in the row further from the rear edge [D, RC2_COPY_RECORD] |
| J611 (underside, owner-fitted) | 180, bottom | not in the JLCPCB CPL; seated flat and square on its 16 holes, pin 1 as the bottom silk [D, HALL-RC2-CPL] |

C627, D606, D690, D691, D692, U605, U606, U690, Q605, J605, J606, J607 and J608 of the rc.1 table were removed with the power input.

## Colophon {-}

- **Document**: INC-HALL-BG revision 3.0, Preliminary, 2026-12-27.
- **Evidence**: the evidence IDs and the record names cited here are in the one register of INC-HALL-AR, Annex A (RC2_COPY_RECORD = HALL-RC2-REC, B_reflow_stock_table = HALL-RC2-CALC-003, CHANGELOG = HALL-RC2-CHL, JLCPCB pages = JLC-WEB).
- **Source**: `docs_rc2/src/INC-HALL-BG.md`, made into HTML and PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Build and Ordering Note* (INC-HALL-BG, revision 3.0). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed the rc.1 documents; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published. Revision 3.0 was approved on 27 Dec 2026; revision 2.1 was approved on 24 Dec 2026 and revision 2.0 on 21 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
