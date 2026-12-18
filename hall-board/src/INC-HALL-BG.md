---
doc_id: INC-HALL-BG
title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, parts to buy separately and checks on arrival for v1.0.0-rc.1"
doc_type: Build guide (ordering part)
board: "HALL Board"
board_version: "v1.0.0-rc.1"
applies_to: "HALL Board v1.0.0-rc.1 (order files rev2b, 11 Dec 2026)"
revision: "1.9"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (order-file and JLCPCB preview checks quoted here)", "Independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md)", "Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md); every point checked against the design files, no number taken from a reviewer"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “HALL Board v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  What you need to order the HALL Board from JLCPCB with assembly, which options were chosen and why, what to buy
  separately (jumper shunts, standoffs, leads and plugs), and what to check when the boards arrive. The first order
  was placed on 13 Dec 2026 with JLCPCB Standard assembly on both sides. Prices and stock change every day, so check
  them again on the order day.
keywords: [build guide, ordering, JLCPCB, PCBA, BOM, CPL, Gerber, HALL Board, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: status wording, schematic and STEP file names, quantities, standoffs, mating plugs", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: board count (5 PCBs, 2 of them assembled), polarity table in this document, Annex B table and public files listed, Power Board 12 V limit, mating-part series and OPEN order codes, standoff wording, approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); Phoenix plug order codes 1840382 / 1840405 (-ST, not -STF); schematic errata note removed (notes corrected)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: Power Board 12 V limit: wording aligned with INC-PWR-TP; withdrawn before release, because the parts change was not yet proven", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Power Board 12 V limit: it ends when C139 and C140 are confirmed as the 50 V parts in the final parts list of the order, or replaced. The parts list shows the 50 V parts (checked on 15 Dec 2026); the check on delivery stays. The limit itself is unchanged", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet", rev: "1.9"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Status of the first order {#sec-status}

> [!IMPORTANT] **Ordered 2026-12-13; under development; no measured values.** First order: 5 PCBs, 2 of them with assembly, so 2 assembled boards and 3 bare PCBs arrive. **Prototype quantity only:** do not order the HALL Board in quantity before bench test T-PD-DB (INC-HALL-TP) passes [D, ORDER_NOTES item 3].

The HALL Board was ordered on its own, before the motherboard (owner decision, 12 Dec 2026). The motherboard keeps every item the HALL Board depends on frozen: J610 and its pin map, the four standoff holes, the RJ45 jack, the fan header and the height under the HALL Board (INC-HALL-AR, “Fit with the motherboard”).

## Order files {#sec-files}

Table: Files for the order (EasyEDA Pro export, rev2b, 11 Dec 2026) {#tab-files}

| File | Content |
|---|---|
| `HALL_gerber.zip` | Gerber and drill files: 4 copper layers, top/bottom mask and silkscreen, top paste, outline, plated, via and non-plated drill files, flying-probe file. Outline 104.6 × 56.3 mm. SHA-256 starts `30ec64f9993c9cc7` |
| `HALL_BOM_JLC.csv` | Bill of materials for JLCPCB assembly: 55 lines, 113 parts (Comment, Designator, Footprint, LCSC part number). SHA-256 starts `7dbadbbc608ef19e` |
| `HALL_CPL_JLC.csv` | Pick-and-place: 113 rows, 112 on the top side and J611 on the bottom (rotation 180). SHA-256 starts `5e2fd76354da11ab` |
| `Inclusia_HALL_Board_v1.0.0-rc.1_SCH.pdf` | Schematic, for checking and repair |
| `Inclusia_HALL_Board_v1.0.0-rc.1_STEP.zip` | 3D model (EasyEDA Pro export, 13 Dec 2026); U605 has no 3D model and is missing |
| `data/INC-HALL-AR_annexB_capacitor_voltage.csv` | Capacitor voltage check (Annex B of INC-HALL-AR), published with these documents |

The first three files are the order files; they come from one package (SHA-256 starts `cadc7d6078cf6f57`), which the inspector checked file by file (INC-HALL-AR). The package also holds an older `_economic` BOM/CPL pair for JLCPCB's Economic assembly with J611 and the relays left out; it is **not** used since the owner chose Standard assembly.

## JLCPCB options {#sec-options}

Table: Order options as placed on 13 Dec 2026 {#tab-options}

| Option | Choice | Why |
|---|---|---|
| Layers, thickness, material | 4 layers, 1.6 mm, FR-4 TG155 | The design and its trace widths assume it |
| Stack-up | Specified: JLC04161H-7628; impedance control not ordered | The DMX pair is the only controlled line; the zip carries no impedance table, so JLCPCB builds to the stack-up without changing track widths |
| Copper | Outer 1 oz, inner 0.5 oz | Standard |
| Surface finish | ENIG | Flat pads for the 0.4 mm-pitch QFN U605 and the VQFN U606; lead-free HASL was rejected as a yield risk on those parts (owner, with the inspector's agreement) |
| Solder mask, silkscreen | Green, white | All Inclusia boards (owner decision) |
| Via covering | Plugged, with a PCB remark: the vias inside U605's exposed pad and vias closer than 0.35 mm to a pad stay as in the Gerber (not plugged) | JLCPCB cannot ink-plug them; the windowed paste on the pad covers the solder loss |
| Confirm production file | Yes | To see the edge rails and break-off tabs before production |
| Assembly | **Standard, both sides**; 5 PCBs made, 2 of them assembled (JLCPCB ships 2 assembled boards and 3 bare PCBs) | J611 sits on the underside, and the relays need a reflow peak of 245 °C or less, which Economic assembly (fixed 255 ± 5 °C) cannot give |
| Confirm parts placement | Yes | Placement checked by the inspector in JLCPCB's preview: 0 turned or shifted (INC-HALL-AR) |
| Bake, photo confirmation | No | Owner's choice for this order |

### Assembly requests in the order remark

1. Reflow peak 245 °C or less (Hongfa HFD4/3-SR limit of K670/K680), with normal time above liquidus (60–90 s) for the exposed pads of U605 and U606. If that is not possible, the relays are hand-soldered after reflow.
2. Edge rails on the long bottom edge or the short sides; none on the USB-C tab (J607 opening) or the J603/J604/J605 connector faces; no V-cut. Standard assembly needs a panel at least 70 mm deep, so JLCPCB adds rails (panel 104.6 × 70.3 mm).
3. J611 (underside, 2 × 8 socket): seated flat and perpendicular, no tilt.
4. C627 (47 µF aluminium can): one reflow pass only.
5. Do not change any part orientation; ask first if any part does not suit the process.

## Parts and stock {#sec-stock}

- 55 BOM lines, 113 placed parts: 21 JLCPCB “Basic” and 34 “Extended” lines; each Extended line adds a loading fee [D, ORDER_NOTES].
- Every line had at least 200 pieces in stock at the part audit of 9 Dec 2026; JLCPCB matched 55 of 55 lines on 13 Dec 2026 [D].
- The two parts with the least margin on reflow (the relays, 245 °C) and seven part types without a published reflow rating are listed in INC-HALL-AR, “Assembly and reflow”.

## Not fitted on purpose {#sec-dnp}

C618 and C619 (2 kV stitch capacitors across the DMX barrier), D605 (optional SMAJ36CA on the barrel input) and the 0 Ω options R604, R605, R606, R608, R609 (RS-232 hand-shake links) are drawn but not fitted. TP601–TP615 are bare test pads [D, ORDER_NOTES].

## Through-hole parts {#sec-tht}

JLCPCB fits all through-hole parts in this order: J601–J606 and J608 and the six jumper headers JP630–JP632, JP640–JP642 on the top side, and J611 on the underside, soldered by hand or selectively after the top reflow. J607 (USB-C) has SMD pads plus plated shell pins and is reflowed [D, ORDER_NOTES; INC-HALL-AR].

## Parts to buy separately {#sec-separate}

Table: Not in the JLCPCB order (per board) {#tab-separate}

| Item | Qty | Part | Note |
|---|---|---|---|
| Jumper shunts | 6 | 2.54 mm shunt (LCSC C5305 or any) | Default INT positions in INC-HALL-DS (contact-input jumpers) |
| Standoffs and screws | 4 | M2.5 male-female standoffs, 11 mm, above the motherboard (the motherboard stands on 6 mm standoffs below), with M2.5 screws | From the enclosure kit [D, HALL-DEC-001, enclosure entry of 8 Dec 2026]. The design stack is 11.04 mm; the motherboard's mating header J610 is not named in this document set (OPEN), so check at the first fit that the HALL Board sits flat on all four standoffs with J611 fully engaged (gate G-J611) |
| Input lead J606 to Power Board J1 | 1 | Micro-Fit 3.0 2-way receptacle housings and crimp terminals on both ends (order codes OPEN, from the harness list), 18 AWG twisted, about 160 mm | Pin 1 to pin 1 (+). Length and route from the enclosure design [D, HALL-DEC-001] |
| Input lead J608 to Power Board J2 | 1 | same, about 150 mm | Pin 1 to pin 1 (+). A crossed lead shorts the USB-C source |
| DMX lead J601 to panel XLR-5F | 1 | 3-wire lead, about 90 mm, with an XH-series 3-way housing and crimps on the board end and a panel XLR-5F socket (order codes OPEN, from the harness list) | J601 pin 1 to XLR pin 3, pin 2 to XLR pin 2, pin 3 to XLR pin 1; XLR pins 4 and 5 not connected [D, ORDER_NOTES]. Keep XLR pin 1 and the XLR shell free of the box ground, or the DMX isolation is bypassed (enclosure check OPEN) |
| RS-232 lead J602 to panel DE-9 male | 1 | IDC-10 ribbon to DE-9 (order code OPEN) | J602 pin 3 to DE-9 pin 2, pin 5 to pin 3, pin 9 to pin 5 (INC-HALL-DS); buzz the lead before use |
| Plugs for J603 and J604 | 1 each | Phoenix MC 1,5/4-ST-3,5 (J603) and MC 1,5/6-ST-3,5 (J604), 3.5 mm pluggable terminal plugs | The headers are Phoenix MC 1,5/4-G-3,5 (1844236) and MC 1,5/6-G-3,5 (1844252); the plug series is named in their datasheets [D]. Plug order codes: Phoenix 1840382 (J603) and 1840405 (J604) [D, header datasheet accessory list; Phoenix product page]. Use the plain -ST plugs, not the -STF screw-flange type (the headers have no flanges). Pull a plug out by its body (INC-HALL-DS, limitation 12) |

## Checks on arrival {#sec-arrival}

1. Count: 2 assembled boards and 3 bare PCBs (5 PCBs in all). The back silkscreen reads “INCLUSIA HUB HALL v1.0.0-rc.1”. The silkscreen “INCLUSIA HUB HALL v1.0.0-rc.1” on the ordered boards marks HALL Board v1.0.0-rc.1.
2. Board edges where the rails were broken off: no stub at the USB-C tab or the rear connector faces.
3. J611 on the underside: flat and square; all 16 pins soldered.
4. Polarity of C627, the relays (pin-1 mark bottom-left), the diodes and the ICs against @tab-polarity.
5. No solder bridges at U605 and U606.
6. Continue with stage 0 of the test plan INC-HALL-TP before any power is applied. No input above 12 V may reach the Power Board until C139 and C140 on it are confirmed as the 50 V parts in the final parts list of its order, or replaced (INC-HALL-TP, safety).

## Annex: Polarity table {-}

Table: Where pin 1, the cathode or “+” sits on the board (rotation as in the CPL; from ORDER_NOTES, confirmed against the real pad-1 positions by the inspector [D, ORDER_NOTES; C, HALL-CHK-003]) {#tab-polarity}

| Part | Rotation | Pin 1 or mark |
|---|---|---|
| C627 47 µF aluminium | 180 | “+” on the right (silk “+”) |
| D601 SM712 | 90 | pin 1 right, up |
| D606 TVS2200 | 0 | pin 1 left, down (dot) |
| D630, D670, D680, D690 1N4148W | 90 | cathode band down |
| D640 1N4148W | 180 | cathode band right |
| D691 MBRA340T3G | 180 | cathode band right |
| D692 MBRA340T3G | 0 | cathode band left |
| D631, D641 SMBJ28CA | 180 | bidirectional, either way |
| U601, U603, U604, U690 | 0 | pin 1 left, down (dot) |
| U602 CA-IS3092VW | 90 | pin 1 right, down; isolated side faces the DMX zone (left) |
| U605 TPS25730D | 0 | pin 1 left, up (dot) |
| U606 TPS259470A | 180 | pin 1 right, down (dot) |
| U630, U640 LTV-357T | 0 | pin 1 left, up (dot) |
| Q605, Q670, Q680 (SOT-23) | 0 | pin 1 right, down |
| Y601 crystal | 270 | pin 1 left, up |
| J602 box header | 90 | pin 1 right, down; key notch as the silk |
| J605 barrel jack | 270 | pin 1 right, down; body as the silk |
| J606, J608 Micro-Fit | 180 | pin 1 left, latch towards −y |
| J607 USB-C | 180 | shell towards the tab edge |
| K670, K680 relays | 0 | pin 1 (coil +) bottom-left [C, HALL-CHK-007] |
| J611 (underside) | 180, bottom | seated flat and square on its 16 holes [D, HALL-CHK-007] |

## Colophon {-}

- **Document**: INC-HALL-BG revision 1.9, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-HALL-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.1 - Build and Ordering Note* (INC-HALL-BG, revision 1.9). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Neon and Gemini 4 Carbon reviewed these documents on 13 Dec 2026; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
