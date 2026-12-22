---
doc_id: INC-HALL-BG
title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, parts the owner fits and checks on arrival for v1.0.0-rc.2"
doc_type: Build guide (ordering part)
board: "HALL Board"
board_version: "v1.0.0-rc.2"
applies_to: "HALL Board v1.0.0-rc.2 (design of 21 Dec 2026; not yet ordered)"
revision: "2.0"
status: Preliminary
date: 2026-12-21
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["rc.1 text: hardware inspector session (order-file and JLCPCB preview checks), independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md), and Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md)", "rc.2 checks quoted here: hardware inspector session (HALL_rc2_20261221-0726, HALL_rc2_preorder_20261221-1724) and the Motherboard supervisor's fit gate on the Motherboard v1.0.0-rc.2, 21 Dec 2026", "rc.2 text: review pending"]
approver: Kyriakos Liarakos (approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “HALL Board v1.0.0-rc.2”, https://oshwlab.com/info765/project_vvfmarmk (rc.1: board “HALL Board v1.0.0-rc.1” in the same project)"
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
related:
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet", rev: "2.0"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Bring-up and Test Plan", rev: "2.0"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "2.0"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Status of the order {#sec-status}

Table: Which HALL Board goes with which Motherboard {#tab-pairing}

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this document) | **Motherboard v1.0.0-rc.2** (under development, first boards expected early 2027) | on the Motherboard v1.0.0-rc.2; the HALL Board has none |
| v1.0.0-rc.1 | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2 (J201/J202)); its documents stay in release v1.0.0-rc.1 |

- **Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects the power to come in through the HALL Board.
- **HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches; the Power Board is then fed from the Motherboard v1.0.0-rc.2, and the firmware is planned to get a setting for this case.


> [!IMPORTANT] **Design of 21 Dec 2026; not yet ordered; no values from a real board.** HALL Board v1.0.0-rc.2 works **only with the Motherboard v1.0.0-rc.2**: it has no power input of its own and takes all its power through J611 [D, CHANGELOG]. When to order it, and how many, is the owner's decision (OPEN). **Prototype quantity only.** The rc.1 quantity gate (bench test T-PD-DB of the USB-C input) does not apply, because rc.2 has no USB-C input; the bench test that gates a larger order is OPEN (INC-HALL-TP, rc.2 revision).

The rc.1 boards, ordered from the board maker on 13 Dec 2026, serve for bench bring-up with the Motherboard v1.0.0-rc.2 (owner decision, 21 Dec 2026). For those boards, revision 1.9 of this document stays valid.

The Motherboard v1.0.0-rc.2 keeps every item the HALL Board depends on: J610 and its pin map, the four standoff holes and the height under the HALL Board. On rc.2, J611 keeps its rc.1 position, pin map and bottom side, and the holes stay at MH10 (96, 73), MH11 (129, 73), MH13 (67, 102) and MH14 (124, 100.5) [D, CHANGELOG]. The supervisor's fit gate on the Motherboard v1.0.0-rc.2 passed on 21 Dec 2026: the DE-9 tab is clear of Motherboard parts, at least 5.8 mm stays free under the HALL Board's through-hole leads [C], and the microSD card path is clear [D, RC2_COPY_RECORD].

## Order files {#sec-files}

Table: Files for the order (EasyEDA Pro export, 21 Dec 2026; check set `rc2_check_2026-12-21`) {#tab-files}

| File | Content |
|---|---|
| `Inclusia_HALL_Board_v1.0.0-rc.2_GERBER.zip` | Gerber and drill files: 4 copper layers, top/bottom mask and silkscreen, paste, outline, drill files, flying-probe file. Outline 79.4 × 51.0 mm, from (62, 69) to (141.4, 120), plus a DE-9 tab at x 85–117 that reaches y 125.78, so about 56.8 mm deep in all [D; C]. 329,243 bytes; SHA-256 starts `0ecfcd16290faffe` |
| BOM for JLCPCB | `Inclusia_HALL_Board_v1.0.0-rc.2_BOM.csv`, byte-identical to the BOM check copy of 21 Dec; re-exported from EasyEDA on the order day and compared with it; 29 lines, 67 parts (Comment, Designator, Footprint, LCSC part number); J611 and the not-fitted parts are left out. SHA-256 starts `b41e8899b89e341f` |
| CPL (pick-and-place) for JLCPCB | `Inclusia_HALL_Board_v1.0.0-rc.2_CPL.csv`, byte-identical to the CPL check copy of 21 Dec; re-exported from EasyEDA on the order day and compared with it; 67 rows, all on the top side; no J611 row. SHA-256 starts `a0c7ee588da77ec6` |
| `Netlist_HALL_rc2_2026-12-21_nets.txt` | Netlist (83 nets), for checking only; not sent to JLCPCB. SHA-256 starts `5ebcafad080fca57` |
| Schematic PDF and 3D model (STEP) of rc.2 | `Inclusia_HALL_Board_v1.0.0-rc.2_SCH.pdf` (3 pages) and `Inclusia_HALL_Board_v1.0.0-rc.2_STEP.zip`, published with these documents; their SHA-256 values are in the hall-board README |
| Capacitor voltage check (Annex B of INC-HALL-AR) for rc.2 | `data/INC-HALL-AR_annexB_capacitor_voltage.csv` (8 fitted capacitors, all PASS) |

The Gerber above is the current one: it holds the Inspector-checked copper (via fix M1) plus two silkscreen-only fixes (the second placed every part label on the board, clear of pads and parts); pads, mask, paste and drills are the same as the checked set [D, RC2_COPY_RECORD]. The BOM and CPL check copies were made by script from the EasyEDA data, and the Footprint column of the four new LCSC parts (C83528, C75750, C192257, C17888) was typed by hand.

**On the order day** (each EasyEDA export needs the owner's OK):

1. Re-export the BOM and CPL from EasyEDA and compare them line by line with the check copies above.
2. Leave J611 out of both files. A bottom-side row in the CPL could make JLCPCB treat the job as double-sided, which Economic assembly cannot take (Inspector S1).
3. Upload the Gerber, BOM and CPL.

## JLCPCB options {#sec-options}

Table: Order options for rc.2 (proposed; nothing is ordered yet) {#tab-options}

| Option | Choice | Why |
|---|---|---|
| Assembly | **Economic, top side only** | All 67 JLCPCB-fitted parts are on the top side; J611, the only bottom-side part, is fitted by the owner. Economic allows “single sided placement (SMT/Thru-hole)” and 2 to 50 boards [D, JLCPCB capabilities page, read 21 Dec 2026] |
| Reflow | Fixed 255 ± 5 °C (Economic, not adjustable) | Every reflowed part is rated at 260 °C or more [D, B_reflow_stock_table; Inspector check B] |
| Quantity | OPEN (owner) | Stock was checked for 2 assembled boards [D] |
| Layers, thickness, material | 4 layers, 1.6 mm, FR-4 TG155, as rc.1 | The design and its trace widths assume it; Economic takes 4 layers and 0.8–1.6 mm [D] |
| Stack-up | JLC04161H-7628, as rc.1; impedance control: OPEN (not ordered on rc.1) | The DMX pair is the only controlled line |
| Copper | Outer 1 oz, inner 0.5 oz | Standard |
| Surface finish | ENIG, as rc.1: OPEN | rc.1 chose ENIG for the 0.4 mm-pitch U605 and U606, which rc.2 no longer has. The finest pitch on rc.2 is 0.65 mm (TSSOP U601, U603, U604) [D, BOM footprints] |
| Solder mask, silkscreen | Green, white | All Inclusia boards (owner decision) |
| Via covering | OPEN (rc.1: plugged) | The Gerber has 257 vias, all tented, none in an SMD pad [D, Inspector M1 re-check]. Three vias sit 0.044–0.049 mm from a mask opening; the Inspector accepted them |
| Confirm production file | Yes | To see the edge rails and break-off tabs before production |
| Confirm parts placement | Yes | Check pin 1 of the new parts in JLCPCB's preview: relays K670/K680, DE-9 J602 and diodes D630, D640, D670, D680 (@tab-polarity) |
| Bake, photo confirmation | OPEN (owner's choice) | — |

### Assembly requests in the order remark

1. Edge rails, if JLCPCB adds them: not on the DE-9 tab (x 85–117) or the J603/J604 connector faces along the rear edge at y 120; no V-cut. OPEN: whether JLCPCB adds rails to this board, and the wording of this request (owner and supervisor, on the order day).
2. Do not change any part orientation; ask first if any part does not suit the process.

The rc.1 requests for a 245 °C reflow peak (relays), for J611 on the underside and for the one-pass aluminium capacitor C627 are gone: rc.2 has through-hole relays, J611 is fitted by the owner and C627 was removed with the power input.

## Parts and stock {#sec-stock}

- 29 BOM lines, 67 parts fitted by JLCPCB: 22 reflowed lines (13 JLCPCB “Basic”, 9 “Extended”) and 7 through-hole lines (all Extended); so 13 Basic and 16 Extended lines in all [D, B_reflow_stock_table; C]. Each Extended line adds a loading fee [D, ORDER_NOTES].
- All 22 reflowed lines are rated at 260 °C or more [D; C for the 1N4148W-7-F, from its MSL 1 rating per J-STD-020]. The rc.1 parts without a published rating are gone: the diodes are now 1N4148W-7-F (C83528), RN601 now uses C25725 like RN602–RN605, and Q605, R662 and C645 were removed with the power input [D, RC2_COPY_RECORD].
- Stock on 21 Dec 2026 covered 2 assembled boards on every line [D, JLCPCB part pages]. Low stock to watch on the order day: C83528 (1N4148W-7-F, 453), C480590 (J603, 126), C3580663 (J604, 179) and C3034317 (Y601, 683) [D].
- If C96446 (10 µF 0603) runs out: C19702 (CL10A106KP8NNNC, Basic) is the fallback [D, B_reflow_stock_table].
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
2. Fit the four standoffs to the Motherboard v1.0.0-rc.2.
3. Put J611 into its 16 holes from the **underside** of the HALL Board. Its outline and pin 1 are on the bottom silkscreen. Press the socket body flat against the board.
4. Plug J611 fully onto the Motherboard's J610, so that the HALL Board rests on all four standoffs. Fit the four screws.
5. Check before any soldering: the J611 body lies flat against the HALL Board underside, J611 is fully on J610, and the HALL Board sits flat on all four standoffs. Look from two sides: no tilt, no gap at one end.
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
| DMX lead J601 to panel XLR-5F | 1 | 3-wire lead, about 90 mm, with an XH-series 3-way housing and crimps on the board end and a panel XLR-5F socket (order codes OPEN, from the harness list) | J601 pin 1 to XLR pin 3, pin 2 to XLR pin 2, pin 3 to XLR pin 1; XLR pins 4 and 5 not connected [D, ORDER_NOTES]. Keep XLR pin 1 and the XLR shell free of the box ground, or the DMX isolation is bypassed (enclosure check OPEN) |
| Serial cable to the venue device | 1 | Cable with a DE-9 **female** plug on the HALL end, 4-40 jack screws | J602 is a DE-9 male (DTE) with 4-40 screws [D, CONNFLY drawing]: pin 2 RXD, 3 TXD, 5 GND, shell GND (INC-HALL-DS). Straight or null-modem depends on the venue device (OPEN, INC-HALL-DS) |
| Plugs for J603 and J604 | 1 each | Phoenix MC 1,5/4-ST-3,5 (J603) and MC 1,5/6-ST-3,5 (J604), 3.5 mm pluggable terminal plugs | The headers are unchanged from rc.1 (C480590, C3580663): Phoenix MC 1,5/4-G-3,5 (1844236) and MC 1,5/6-G-3,5 (1844252); the plug series is named in their datasheets [D]. Plug order codes: Phoenix 1840382 (J603) and 1840405 (J604) [D, header datasheet accessory list; Phoenix product page]. Use the plain -ST plugs, not the -STF screw-flange type (the headers have no flanges). Pull a plug out by its body (INC-HALL-DS) |

**Not needed on rc.2:** rc.1 needed two Micro-Fit input leads from J606/J608 to the Power Board (on rc.2 these leads go to the Motherboard v1.0.0-rc.2), and an IDC ribbon lead from the 10-way header J602 to a panel DE-9 male. rc.2 has the DE-9 on the board, at the rear edge [D, CHANGELOG].

## Checks on arrival {#sec-arrival}

1. Count against the order (quantity OPEN). The back silkscreen reads “INCLUSIA HUB HALL v1.0.0-rc.2”; it marks HALL Board v1.0.0-rc.2.
2. Board edges: if the boards come with edge rails, snap each rail off while you hold the board next to the break line, and file any mouse-bite nubs flush, mostly along the rear edge (y 120) and the DE-9 tab, which meet the enclosure [D, rc.1 JLCPCB file check, 21 Dec 2026]. The inside corners of the tab at (85, 120) and (117, 120) carry small milling radii, about 0.5–1 mm [E, Inspector]; that is normal.
3. DE-9 J602: seated flat, flange square and flush with the tab edge; both board locks soldered. Relays K670/K680 (8.2 mm high [D]) seated flat.
4. Polarity of the relays, the diodes and the ICs against @tab-polarity.
5. No solder bridges at the 0.65 mm-pitch parts U601, U603 and U604.
6. J611 not fitted yet: fit it as in @sec-owner-fit, then the jumper shunts.
7. Continue with stage 0 of the test plan INC-HALL-TP (rc.2 revision) before any power is applied. The board gets power only through J611 from the Motherboard v1.0.0-rc.2. One bring-up check is new on rc.2: the relays must pull in at 4.5 V when warm (pick-up 3.75 V at 20 °C [D], about 4.35 V at 60 °C [C]) [CHANGELOG].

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
| U630, U640 LTV-357T | 0 | pin 1 left, up (dot) |
| Q670, Q680 (SOT-23) | 0 | pin 1 right, down |
| Y601 crystal | 270 | pin 1 left, up |
| K670, K680 TX2-5V relays | 0 | pin 1 = coil +, pin 12 = coil − [D, Panasonic TX catalogue, bottom view]; pin 1 as the silk mark (which corner: OPEN, check in the JLCPCB preview) |
| J602 DE-9 male | 180 | pin 1 at the +x end (right); pins 1–5 in the row further from the rear edge [D, RC2_COPY_RECORD] |
| J611 (underside, owner-fitted) | 180, bottom | not in the JLCPCB CPL; seated flat and square on its 16 holes, pin 1 as the bottom silk [D, HALL-CHK-007] |

C627, D606, D690, D691, D692, U605, U606, U690, Q605, J605, J606, J607 and J608 of the rc.1 table were removed with the power input.

## Colophon {-}

- **Document**: INC-HALL-BG revision 2.0, Preliminary, 2026-12-21.
- **Source**: `docs_rc2/src/INC-HALL-BG.md`, made into HTML and PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Build and Ordering Note* (INC-HALL-BG, revision 2.0). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed the rc.1 documents; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 21 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
