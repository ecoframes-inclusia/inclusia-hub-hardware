---
doc_id: INC-HALL-AR
title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report"
subtitle: "What was checked before the order of v1.0.0-rc.2, with every result traced to its source file"
doc_type: Design analysis report
board: "HALL Board"
board_version: "v1.0.0-rc.2"
applies_to: "HALL Board v1.0.0-rc.2 (layout of 24 Dec 2026, Gerber sha256 d07187e4…; not yet ordered)"
revision: "3.0"
status: Preliminary
date: 2026-12-27
lang: en-GB
language_name: English
authors: ["HALL Board documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["rc.2 design files: hardware inspector session, 21 Dec 2026 (check of 07:26 with addendum of 08:05, and pre-order check of 17:24); motherboard supervisor fit gate and firmware integrator check, 21 Dec 2026", "rc.1 text: independent review by a separate Claude session, 13 Dec 2026 (REVIEW_r1.1.md), and Google Gemini 4 Neon and Gemini 4 Carbon, 13 Dec 2026 (REVIEW_r1.2.md)", "rc.2 text: independent review by a separate Claude session, 23 Dec 2026 (REVIEW_r2.0.md, 42 findings); fixes in revision 2.1"]
approver: Kyriakos Liarakos (revision 3.0 approved 2026-12-27; revision 2.1 approved 2026-12-24; revision 2.0 approved 2026-12-21)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "GitHub release hall-board-v1.0.0-rc.2 of https://github.com/ecoframes-inclusia/inclusia-hub-hardware (folder hall-board). The OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk, holds the board “HALL Board v1.0.0-rc.2” and follows when its page is published (OPEN). rc.1: release v1.0.0-rc.1 of the same repository"
summary: >-
  HALL Board rc.2 removes the power input (barrel jack, USB-C Power Delivery, eFuse and barrel flag), which moves to
  the Motherboard v1.0.0-rc.2. It adds an on-board DE-9 serial port and through-hole relays, and every part the board maker
  reflows is rated for 260 °C or more. Before ordering, the rc.2 files were checked: the netlist against rc.1 and the
  change list, the Gerber copper against the netlist, the part list against the placement file, the board against the
  Motherboard v1.0.0-rc.2, and every reflowed part against its datasheet. The checks found no open, no short and no wrong pin.
  One severity-2 finding (vias in SMD pads) was fixed and closed. No measurement exists yet; the bench gates are in
  INC-HALL-TP.
keywords: [verification, design review, relay, DE-9, RS-232, isolation, creepage, derating, reflow, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (Claude, 49 findings), fixes applied: U605 over-voltage basis and C627 margin, plated-hole count, pin-check sources, J611/J610 numbering, reflow wording, edge rails, ground reference of the barrel flag, limits of the evidence", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Gemini 4 Neon + Gemini 4 Carbon review, fixes applied: summary wording, net-count note, live-backup physics, input-trace basis, gate list aligned with the test plan, unpowered-pin and opto-margin items (OPEN), public and internal sources, approval wording", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: HALL board, HALL Hall-control board, HALL mezzanine; EasyEDA documents HALL_mezzanine, HALL_PCB, sheets H1_HALL, H2_INPUTS; files as published in r1.2: SCH_HALL_mezzanine_2026-12-13.pdf, 3D_HALL_PCB_2026-12-13.step; the HALL design master inside the motherboard design project keeps these former names until its rename, so the published schematic comes from INC-HALL-SCH in the public project); C422 not fitted on the first motherboard (new free height OPEN); C627 margin accepted (review B4) with a bench VBUS check; schematic errata note removed (notes corrected)", by: HALL Board documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): this document states its own revision correctly; printed-mark sentence in INC-HALL-DS and INC-HALL-BG; Power Board and HALL Board written as official names; official titles in the citation and the related documents; company name EcoFrames non-profit organisation. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-21, status: Preliminary, change: "Revision for HALL Board v1.0.0-rc.2 (CHANGELOG_HALL_v1.0.0-rc.2.md). Power-input analysis removed (USB-C contract and start, eFuse, live backup, low-power chargers, VBUS layout, second ground and input traces, C627 margin). New: rc.2 checks (netlist against rc.1, Gerber net check, vias in pads M1, pre-order check, Motherboard v1.0.0-rc.2 fit gate, firmware check); relay choice and coil drive (TX2-5V, 0 Ω R671/R681); RN601 pull-downs on the freed U601 pins and the firmware revision setting; DE-9 tab and fit; J603/J604 rows at 8.00 mm; reflow ratings for JLC Economic assembly; via fences; Annex B for the kept capacitors. DMX isolation, RS-232 and contact-input analyses kept. rc.1 revision 1.7 stays valid for the rc.1 boards on order", by: HALL Board documentation session, ecn: "–"}
  - {rev: "2.1", date: 2026-12-24, status: Preliminary, change: "Fixes from the independent review of revision 2.0 (REVIEW_r2.0.md, 23 Dec 2026): C96446 fallback changed to C92487 (16 V; supervisor decision of 23 Dec); fit results dated 21 Dec; DE-9 tails over the Motherboard rc.2 USB-A sockets (frozen layout of 24 Dec, sockets 6.9 mm high): 2.54 mm free under the pins, 1.34 mm under the board locks, polyimide tape on the sockets a must; cable and plugs together on the bench OPEN; source line names the GitHub release; 329 plated holes; check-package line and register corrected (silk-1 and silk-2 Gerbers, silk-2 re-check, sign-off); silk waiver F1 and the J611 hand-soldering exception added; relay gate with both criteria; TX2 maximum applied voltage 150 % closed from ASCTB18E; opto margin at 5 V from the LTV-357T-C datasheet; diode paragraph; DMX isolation gaps re-measured per layer and stated as functional isolation (the 0.33, 8.03 and 15.36 mm figures withdrawn); Annex B rc.2 CSV, VISO rating and charge-pump fault case; one evidence register shared with INC-HALL-DS; related documents at revision 2.1. No change to the board", by: HALL Board documentation session, ecn: "–"}
  - {rev: "3.0", date: 2026-12-27, status: Preliminary, change: "Layout of 24 Dec 2026 (owner decisions of 24 Dec 2026): J602 moved to x 103.00, centred between the terminal blocks, DE-9 tab x 85-119; shell and board locks on their own nets CHASSIS_DE9_A and CHASSIS_DE9_B, joined by the shell and the case (screw posts hold the rear plate); revision strap U601 P17 = 1; Motherboard v1.0.0-rc.2 socket positions; file names and hashes of the new export; 27 Dec 2026: also designed for the Motherboard v1.0.0-rc.3 (checked on the design files of both boards); 5 V supply named PORT7, as on the Motherboard; circuit unchanged; schematic PDF of 27 Dec 2026 (4 pages)", by: HALL Board documentation session, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Datasheet", rev: "3.0"}
  - {id: INC-HALL-TP, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Bring-up and Test Plan", rev: "3.0"}
  - {id: INC-HALL-BG, title: "Inclusia Hub HALL Board v1.0.0-rc.2 - Build and Ordering Note", rev: "3.0"}
  - {id: INC-HALL-AR, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Design Analysis and Verification Report (for the rc.1 boards)", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary {#sec-summary}

**Result.** The rc.2 design files agree with each other and with the change list. The netlist differs from rc.1 only by the listed changes: 51 parts removed, 109 → 83 nets, and 0 changes on the pins of unchanged parts [C, HALL-RC2-CHK-003]. The Gerber copper has 0 opens and 0 shorts [C, HALL-RC2-CHK-001]. Every reflowed part is rated for 260 °C or more, so the board fits JLC Economic assembly (fixed 255 ± 5 °C peak) [D, HALL-RC2-CALC-003]. Every fitted capacitor, and the order-day fallback C92487 for C96446, has at least 2.4× margin to the worst voltage of its net (Annex B). The DMX port has functional isolation against ground loops; its copper gaps are 7.10–8.7 mm per layer, and 6.1 mm over the unfitted stitch capacitors (@sec-isolation). The board fits the Motherboard v1.0.0-rc.2 design of 21 Dec 2026: the DE-9 tab is clear and there is at least 5.8 mm of free height under the HALL Board's leads [C, HALL-RC2-FIT]. On the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 two USB-A sockets, 6.9 mm high, sit under the DE-9 tab (at x 94.00 and 112.00, centred on J602 [D, Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 placement lists]): 2.54 mm stays free under the DE-9 pins and 1.34 mm under its board locks (with solder 2.24 mm and 1.04 mm; in the worst case 1.30 mm and 0.10 mm), so polyimide tape on the socket tops is a must [C, HALL-DEC-001]. J611 to J610 passed again on the Motherboard layout of the morning of 24 Dec 2026, 16 of 16 [C, HALL-DEC-001]; the plugs together are checked on the bench (OPEN, @sec-fit). The inspector found one severity-2 defect (M1, vias inside SMD pads, added by the rc.2 re-route); it was fixed and closed the same morning. No severity-1 finding is open.

**Layout of 24 Dec 2026.** At the owner's request, the layout of 21 Dec was changed in three places before any board was made: the DE-9 J602 moved 2 mm to the middle between the terminal blocks, its shell got its own nets CHASSIS_DE9_A and CHASSIS_DE9_B (one per board lock, joined by the shell and the case) because its screw posts hold the enclosure's rear plate, and U601 P17 became a revision mark (@sec-l24). The netlist differs from the 21 Dec layout in exactly three pins, and the EasyEDA design-rule check shows only the marker that is there by design (C618~C619) [C, HALL-RC2-L24-CHK]. The Gerber-based results below were made on the 21 Dec Gerber; the copper outside the J602 area is unchanged, and the Inspector repeated the Gerber check on the export of the new layout from its own trace of the Gerber and drill files: PASS, no severity 1 or 2 (HALL-RC2-CHK-005, 24 Dec 2026).

**What kind of evidence this is.** This is a design freeze before fabrication, not a test report. rc.2 is not ordered, and no measurement exists. The evidence has three kinds:

1. **Checks of the design files**: netlist, bill of materials (BOM), placement file (CPL), Gerber and drill files, compared with each other, with rc.1, with the part datasheets and with the Motherboard v1.0.0-rc.2 files. These are exact.
2. **Calculations** with part tolerances (coil voltage, currents, stress). Each names its inputs.
3. **Bench gates**: the questions only hardware can answer, listed in @sec-open and in the test plan INC-HALL-TP.

**Which motherboard.** rc.2 has no power input of its own.

Table: Which HALL Board goes with which Motherboard {#tab-pairing}

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this document) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (under development; rc.2 was ordered on 27 December 2026, rc.3 is for review and not ordered) | on the Motherboard; the HALL Board has none |
| v1.0.0-rc.1 | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2 (J201/J202)); its documents stay in release v1.0.0-rc.1 |

- **Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects the power to come in through the HALL Board.
- **HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches; the Power Board is then fed from the Motherboard v1.0.0-rc.2, and the firmware is planned to get a setting for this case.

Table: Key results {#tab-key}

| Topic | Result | Marker and evidence |
|---|---|---|
| Netlist against rc.1 | 51 references removed (the power blocks), 109 → 83 nets, 6 new spare nets (U601_P05, P06, P07, P10, P11, P12); every difference is in the change list; 0 pin changes on unchanged parts | [C] HALL-RC2-CHK-001, HALL-RC2-CHK-003 |
| Netlist re-extracted from the Gerber copper (4 layers, 329 plated holes: 257 vias and 72 component holes) | 91 nets, 393 pads: 0 opens, 0 shorts. The pin groups match the delivered netlist. The 91 copper nets also count nets with a single pad, which the 83-net list leaves out [E] | [C] HALL-RC2-CHK-001, HALL-RC2-CHK-002 |
| Vias in SMD pads (finding M1) | 16 found after the re-route; all moved off; now 0. 257 vias, all tented | [C] HALL-RC2-CHK-001 (addendum 08:05) |
| Copper to the board edge | at least 0.32 mm on all 4 layers (JLCPCB needs 0.2 mm) | [C] HALL-RC2-CHK-001 |
| Reflow rating | all 22 reflowed BOM lines rated ≥ 260 °C (13 Basic, 9 Extended) | [D; C for 1N4148W-7-F] HALL-RC2-CALC-003 |
| Capacitor voltage, worst case | every fitted capacitor ≥ 2.4× its worst voltage; the C96446 fallback C92487 (16 V) 2.68× on PORT7 and 2.9× on VISO | [C] HALL-CALC-001, Annex B; [D] C92487 |
| DMX isolation (functional, against ground loops) | slots unchanged; copper gaps between the two sides: top 7.10 mm (between the U602 pad rows), inner layers 8.00 mm, bottom about 8.7 mm; 3.1 + 3.0 mm over the unfitted C618/C619; no copper island holds both domains | [C] HALL-RC2-GAP, HALL-RC2-CHK-001 |
| Relay coil drive | 5 V coil, 28.1 mA each, 2 × 28.1 mA = 56 mA from 5 V (rc.1: 2 × 46.6 mA); pick-up about 4.35 V at 60 °C | [D; C] HALL-RC2-DS |
| Outline | (62, 69)–(141.4, 120) = 79.4 × 51.0 mm, plus a DE-9 tab x 85–119 (34 mm, widened on 24 Dec 2026) to y 125.78; inside the rc.1 outline except the tab; under the owner's 100 mm width limit | [D; C] HALL-RC2-CHK-001, HALL-RC2-L24 |
| Fit on the Motherboard v1.0.0-rc.2 (designs of 21 and 24 Dec) | J611 and the four holes unchanged; J610 pin for pin PASS; DE-9 tab clear; ≥ 5.8 mm free height under the leads; microSD card path clear. Motherboard v1.0.0-rc.2 and v1.0.0-rc.3: two USB-A sockets (6.9 mm high) under the DE-9 tab, at x 94.00 and 112.00 [D, Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 placement lists], centred on J602; 2.54 mm free under the DE-9 pins, 1.34 mm under the board locks (worst case 1.30 mm and 0.10 mm); polyimide tape on the sockets a must; J611 to J610 16 of 16 again [C, HALL-DEC-001]; a DE-9 cable next to two USB-A plugs: bench check OPEN | [C] HALL-RC2-FIT, HALL-RC2-SIGN |
| Placement of new parts | pin 1 of K670/K680 (coil +), J602 and the four 1N4148W correct in the CPL; 67/67 placed parts on top | [C] HALL-RC2-CHK-002 |
| Layout change of 24 Dec 2026 | J602 x 101.00 → 103.00, tab x 85–119; J602 board-lock pads on CHASSIS_DE9_A and CHASSIS_DE9_B, at least 0.367 mm from every other net; U601 P17 strap; netlist = 21 Dec layout + 3 pin changes; design-rule check: only the marker by design (C618~C619) | [C] HALL-RC2-L24-CHK |

## Scope and method {#sec-scope}

### Design state

- EasyEDA Pro project “Inclusia HALL Board v1.0.0-rc.2” (design project), schematic INC-HALL-SCH and PCB INC-HALL-PCB, board “HALL Board v1.0.0-rc.2”. A copy of the board sits in the Hub's OSHWLab project, whose page is not yet published (OPEN); the public source is the GitHub release hall-board-v1.0.0-rc.2.
- Start point: a copy of the rc.1 board. Before any edit, the copy was compared with the rc.1 order files: 15/15 Gerber and drill layers identical, BOM 113 parts, CPL 113 placements and netlist 109 nets all equal [C, HALL-RC2-REC].
- Check package `rc2_check_2026-12-21` (MANIFEST.sha256; SHA-256 prefixes) [D, HALL-RC2-PKG]:
  - Gerber `Gerber_HALL_rc2_2026-12-21_silk.zip` (`04d8c744…`, silk-1): the copper after the M1 fix plus the first silk-only fix;
  - the released Gerber `Inclusia_HALL_Board_v1.0.0-rc.2_GERBER.zip` (`0ecfcd16…`, 330,873 bytes) is not in this package but in `rc2_silk_2026-12-21/` (HALL-RC2-GBR): the second silk-only fix, on the evening of 21 Dec, moved 74 part labels so none is off the board, over a pad or under a part, and showed U630; pads, mask, paste and drill are identical to the inspector-checked M1b set [C, HALL-RC2-REC], and the inspector's silk-2 re-check found the non-silk layers identical [D, HALL-RC2-CHK-004];
  - netlist `Netlist_HALL_rc2_2026-12-21_nets.txt` (`5ebcafad…`), 83 nets;
  - placement `PickAndPlace_HALL_rc2_2026-12-21_compact.txt` (`f4d3b9c9…`), 85 rows: 84 top, 1 bottom (J611);
  - BOM and CPL check copies in JLC format (`b41e8899…`, `a0c7ee58…`): 29 lines, 67 placed parts, J611 left out. They were made by script from the EasyEDA data; the order-day files are exported again from EasyEDA and compared with them.
- **Layout of 24 Dec 2026.** The changes of @sec-l24 were made on a private copy of the project, after a check that the live rc.2 project still matched the published 21 Dec files. The copy gets the project name “Inclusia Hub HALL Board v1.0.0-rc.2” before the export; the 21 Dec project stays unchanged as a fallback until the new set has passed [D, HALL-RC2-L24]. The order files of the new layout: `hall_live/rc2_publish_2026-12-24/` (the raw EasyEDA exports in `hall_live/rc2_l24_exports_2026-12-24/`, not published).
- Not fitted by JLC: C618, C619, R604–R606, R608, R609, test points TP601–TP608, TP614, TP615, and J611 (fitted by the owner) [D, BOM check copy].
- Changes from rc.1 are listed in `CHANGELOG_HALL_v1.0.0-rc.2.md`; the decisions behind them are in the change list (HALL-RC2-CHG) and the decision log of 21 Dec 2026 (HALL-DEC-001).

### Markers

[C] calculated or checked by script from stated inputs, [E] estimated, [D] from a part datasheet or a design document, [T] a target. OPEN marks what is not known yet. A number without a marker is a count or a file fact.

### How the checks were made

- The independent checks were run by a separate inspector session that only reads the files. Its scripts rasterise the Gerber copper of all four layers, join the layers at the plated holes and compare the result with the board's own net list (`gerber_netcheck.py`); compare positions and pads with the rc.1 set; and look for vias inside pad and mask openings [D, HALL-RC2-CHK-001].
- The inspector's rc.1 baseline was the 11 Dec rev2 order set (109 nets), with positions also checked against the rc.1 CPL of 13 Dec [D, HALL-RC2-CHK-001].
- The HALL session's own checks compared the rc.2 netlist, BOM, CPL and Gerber with the rc.1 exports by script (`nlcmp.py`, `bomcpl.py`, `gchk.py`) [D, HALL-RC2-REC].
- The supervisor checked the fit on the Motherboard v1.0.0-rc.2; the firmware integrator checked the U601 changes against the firmware [D, HALL-RC2-FIT, HALL-RC2-FW].
- The pixel image has a tolerance of a few hundredths of a millimetre on gaps and edge distances; it confirms the EasyEDA design-rule check, it does not replace it [D, HALL-CHK-003].
- No deliberate faults were planted in the HALL Board files to check these tools.

## Design-file checks {#sec-filechecks}

Table: Checks of the rc.2 netlist, BOM, CPL, Gerber and drill files {#tab-filechecks}

| ID | Check | Result |
|---|---|---|
| HALL-RC2-CHK-001 | Inspector, 21 Dec 07:26: (1) Gerber net check against the flying-probe file; (2) netlist difference against rc.1 = change list; (3) relay drive; (4) outline, keep-out, J611 and holes; (5) isolation slots and C618/C619; (6) test-point pads; (7) DFM for JLC Economic | 7/7 PASS. One severity-2 finding outside the 7 (M1, vias in SMD pads); notes S1, S2 and four severity-3 silk nits (@tab-decisions) |
| HALL-RC2-CHK-001 (addendum 08:05) | Re-check of the M1 fix (Gerber M1b) | M1 CLOSED: 0 vias in pads; 0 opens, 0 shorts; outline, holes and isolation unchanged; S2 withdrawn |
| HALL-RC2-CHK-002 | Inspector pre-order check, 21 Dec 17:24: (A) the Gerber with the silk fix; (B) BOM, reflow ratings and stock; (C) CPL rotations of the new parts; (D) Economic assembly eligibility | A, C, D PASS; B CLOSED after the reflow table (HALL-RC2-CALC-003). No severity-1 or 2; three old severity-3 silk notes, no change |
| HALL-RC2-CHK-003 | HALL session self-checks: netlist against rc.1; BOM against rc.1; CPL against rc.1; Gerber test points, outline and slots | Netlist: only the planned differences. BOM: only the planned LCSC changes (D630/D640/D670/D680, J602, K670/K680, R671/R681, RN601). CPL: 65 parts at their rc.1 position and rotation, 20 moved as planned. Test points 1.0 mm pad, 1.2 mm mask, no paste |
| HALL-RC2-LAY-001 | EasyEDA design-rule check after routing, after the M1 fix and after the silk fix | 0 unrouted; 1 marker by design (C618~C619 shared pad, both not fitted) |
| HALL-RC2-FIT | Supervisor fit gate on the Motherboard v1.0.0-rc.2 | PASS (@sec-fit) |
| HALL-RC2-FW | Firmware integrator check of the U601 changes | Nothing in firmware blocks the order (@sec-u601) |
| HALL-RC2-CALC-003 | Reflow rating, Basic/Extended and stock of every BOM line | All 22 reflowed lines ≥ 260 °C; in stock for 2 assembled boards on 21 Dec (@sec-assembly) |
| HALL-RC2-L24-CHK | HALL session, 24 Dec 2026: the layout change, checked on the EasyEDA data (pin netlist, design-rule check, copper against the edit plan, copper gaps, edge distance) | Netlist: exactly 3 pin changes; DRC: 1 marker, by design (C618~C619); copper 0 missing, 0 extra; gaps 0 below the rules; edge distance unchanged (@sec-l24) |
| HALL-RC2-CHK-005 | Inspector check of the order files of the 24 Dec layout, from its own trace of the Gerber and drill files | PASS, no severity 1 or 2: netlist exactly 3 pin changes (313 pins, 85 nets); 0 opens, 0 shorts, copper at all 393 pads; only J602 moved (+2.00 mm), copper changed only round J602 and at RN603.6; vias 257 → 254; tab x 85.00–119.00 to y 125.78; lock pads 5.0 mm, 0.50 mm to the pours, nearest track 0.37 mm; relay contacts 0.25 mm and smallest gap 0.155 mm, both unchanged; DMX copper identical; BOM and CPL equal to the board (67 parts); J611 on J610 of an earlier Motherboard v1.0.0-rc.2 layout 16 of 16 within 0.001 mm. Fit to the order files of the Motherboard v1.0.0-rc.2: OPEN, the Inspector repeats it |
| HALL-RC3-PAIR | Supervisor check of the HALL Board v1.0.0-rc.2 on the Motherboard v1.0.0-rc.3, on the design files of both motherboards, 27 Dec 2026 | PASS: J611 against J610 16 of 16 pins (15 with the same net name; J611.4 on GND meets HALL_PRES_N on purpose); J610 pads, the four standoff holes (2.7 mm, ring 5.0 mm, CHASSIS) and J1906/J1907 under the DE-9 tab the same as on rc.2; 11 of the 88 moved Motherboard parts lie under the HALL Board, all 0402 or 0603, largest move 1.26 mm, none added or taller, so the free height is as on rc.2. From the design files, not measured |
| HALL-RC2-PORT7 | 5 V net renamed P1_MB → PORT7 in the EasyEDA project, 27 Dec 2026 (schematic and board) | Netlist: only the name changed (85 nets, 313 pins; the 9 pins of the net); board: every record equal apart from the name; design-rule check as before (1 marker, C618~C619). The order files were not exported again (Gerber d07187e4… unchanged); its flying-probe file keeps the name P1_MB |
| HALL-CALC-001 | Capacitor voltage, worst case per net (rc.1 check, kept capacitors only) | PASS for all fitted capacitors (Annex B) |
| HALL-LAY-001 | rc.1 creepage across the DMX barrier | 9.53 / 12.19 mm against an 8 mm rule; isolated area unchanged in rc.2 (@sec-isolation) |

## Analysis by topic {#sec-analysis}

### Layout change of 24 Dec 2026 {#sec-l24}

At the owner's request, three changes were made to the layout of 21 Dec 2026 before any board was made, on a private copy of the EasyEDA project. No part was added or removed, and the version stays v1.0.0-rc.2 [D, HALL-RC2-L24, HALL-RC2-OWN24]. No board of the earlier rc.2 layout (21 Dec 2026) was ordered by us; the files of this layout carry 20261224 in their names, J602 sits at x 103.00 (21 Dec: 101.00), and U601 P17 reads 1.

1. **Serial socket centred.** J602 moved +2.00 mm in x to (103.00, 116.26), so that it sits in the middle between the terminal blocks: its footprint outline keeps 2.84 mm to J604 and 2.62 mm to J603 [C, HALL-RC2-L24-CHK]. The DE-9 tab grew to the right, to x 85–119 (34 mm) instead of 85–117. The left edge of the tab, the rest of the outline, J611, the four holes and every other part stay where they were [C, HALL-RC2-L24-CHK].
2. **Shell on its own net.** The owner mounts the two screw posts of J602 on the enclosure's rear plate, so the shell meets the metal case. On GND it would join the circuit ground to the case at the HALL Board. The shell and board-lock pads (footprint pins 10 and 11) therefore left GND for their own nets: pad 10 is CHASSIS_DE9_A, pad 11 is CHASSIS_DE9_B, joined by the shell and the case. Each net has one pad only: no part and no copper joins them to GND or to each other. They have two names, not one, so that the bare-board test of the maker does not look for a copper path between the pads (supervisor, 24 Dec 2026) [D, HALL-RC2-OWN24]. Pin 5 stays the signal ground. The case meets GND only on the Motherboard v1.0.0-rc.2 (1 nF and 1 MΩ, twice) [D, HALL-RC2-OWN24]. Copper of every other net keeps at least 0.367 mm from CHASSIS_DE9_A and _B (asked: 0.5 mm wanted, 0.32 mm at least); two keep-out circles of 3.0 mm radius keep the GND pours at least 0.5 mm away; two GND vias next to the lock pads were removed and five tracks shifted [C, HALL-RC2-L24-CHK].
3. **Revision strap.** RN603 pin 6 moved from GND to V3V3, so U601 P17 (net X76_P17) reads 1. P17 = 1 means HALL Board v1.0.0-rc.2 of 24 Dec 2026 or newer; P17 = 0 means rc.1. No board of the 21 Dec layout was made, so no rc.2 board reads 0 [D, HALL-RC2-L24, HALL-RC2-OWN24].

Table: Checks of the layout of 24 Dec 2026 {#tab-l24}

| Check | Result | Marker and evidence |
|---|---|---|
| Pin netlist against the 21 Dec layout | exactly three pins differ: J602.10 GND → CHASSIS_DE9_A, J602.11 GND → CHASSIS_DE9_B, RN603.6 GND → V3V3; schematic netlist = PCB netlist (85 parts, 313 connected pins); nets 83 → 85 | [C] HALL-RC2-L24-CHK |
| EasyEDA design-rule check | one marker, by design: C618~C619 (as on 21 Dec). With one net CHASSIS_DE9 there were two more (J602_10 and J602_11 not joined by copper); they went with the split into _A and _B | [C] HALL-RC2-L24-CHK |
| Copper against the edit plan | 0 missing, 0 extra; vias 257 → 254 (4 removed, 1 added, 2 moved; the Inspector counts a moved via as removed and added: 6 and 3) | [C] HALL-RC2-L24-CHK |
| Copper gaps in the changed area (x 78–142, y 98–127, every pair of nets, all four layers) | 0 below the routing rules (0.16 mm; 0.25 mm for relay contacts and PORT7; 0.32 mm for CHASSIS_DE9_A and _B); smallest 0.164 mm (IN2_LED to TXD) and 0.249 mm on the relay contacts, both as on 21 Dec | [C] HALL-RC2-L24-CHK |
| CHASSIS_DE9_A and _B to other copper | T2P 0.367 mm, R1_COM and R1_NO 0.46 mm, RTS 0.513 mm, R1_NC 0.538 mm, the rest 0.55 mm or more; pours 0.5 mm or more | [C] HALL-RC2-L24-CHK |
| Copper to the board edge | the nearest copper is the same track as on 21 Dec, at the same distance | [C] HALL-RC2-L24-CHK |
| DMX isolation | no copper changed at x below 83.8 mm: barrier, slots and gaps as in @sec-isolation | [C] HALL-RC2-L24-CHK |
| Gerber of the new layout | Inspector check of the export | PASS: 0 opens, 0 shorts, only the announced changes (HALL-RC2-CHK-005) |

Everything that depends only on the parts and the nets carries over from 21 Dec: BOM, reflow ratings, capacitor voltages (Annex B), relay drive, the U601 configuration and the isolation. The bench tests for the new net are in INC-HALL-TP r3.0: the shell open to GND on the board alone, the two lock pads joined by the shell, and, in the box, shell to case below 1 Ω and shell to GND about 0.5 MΩ.

### Power input removed {#sec-power}

The barrel jack J605, the USB-C port J607, the Power Board leads J606 and J608, the USB-C PD sink U605, the eFuse U606, the barrel flag U690, the second-ground bridge (D691, D692, R663, C644, C645), the status resistors R665–R668 and the test points TP609–TP613 are gone: 51 references in all [C, HALL-RC2-CHK-001]. The power input now sits on the Motherboard v1.0.0-rc.2, and the Power Board leads go there [D, HALL-RC2-CHG]. All the rc.1 analysis of the USB-C contract, the start from USB-C alone, the eFuse thresholds, the live backup, low-power chargers, the VBUS layout, the separate input grounds and the input traces no longer applies to the HALL Board; for the rc.1 boards it stays in INC-HALL-AR revision 1.7.

The HALL Board now takes three supplies from the Motherboard v1.0.0-rc.2 through J611: 5 V (PORT7, pins 13 and 14), 3.3 V (V3V3, pin 9) and 12 V (PORT9, pin 15, to the contact inputs through R650) [D, HALL-RC2-NET-001]. PORT7 is the 5 V output of the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 [D, HALL-RC2-OWN24, HALL-RC3-PAIR]. Since 27 Dec 2026 the HALL Board uses the same net name; until then it called the net P1_MB. Pins, copper and order files are the same [D, HALL-RC2-PORT7]. It has one ground, GND; the isolated DMX side has GNDISO.

### Relays and coil drive {#sec-relays}

**Why the relay changed.** The rc.1 relays (Hongfa HFD4/3-SR, SMD) allow a reflow peak of 245 °C at most [D]. rc.2 goes on JLC Economic assembly, which reflows at a fixed 255 ± 5 °C [D, JLC-WEB], and the project rule asks for 260 °C or more on every reflowed part. No SMD signal relay with a published rating of 260 °C or more was found (decision S-69z13). The supervisor's ruling asked for a through-hole relay fitted by JLC, 2 Form C, with a 5 V coil, contacts at least as good as the rc.1 relay's, and rated flyback diodes [D, HALL-RC2-CHG]. The pick is the Panasonic TX2-5V (C192257): a through-hole part, so it is not reflowed; Panasonic gives 260 ± 5 °C for about 6 s for wave soldering [D, Panasonic web page, quoted in HALL-RC2-CHG].

**Contacts.** 2 Form C, rated 2 A at 30 V DC (resistive) [D, HALL-RC2-DS]; the design asks for 1 A at 30 V DC [D, INC-HALL-DS]. As in rc.1, the two poles of each relay are wired in parallel: COM 4/9, NO 5/8, NC 3/10 [D, HALL-RC2-NET-001]. The relay-contact copper is at least 0.5 mm wide on both outer layers [C, HALL-RC2-CHK-001].

**Coil.** Pin 1 = coil +, pin 12 = coil −, from the Panasonic TX catalogue (ASCTB18E, page 6, bottom view, single side stable) [D, HALL-RC2-DS]. The relay is polarised, so this matters; the netlist follows it [D, HALL-RC2-NET-001]. The 5 V coil has 178 Ω ± 10 %, 28.1 mA and 140 mW at nominal voltage [D]. It runs straight from PORT7, so R671/R681 are now 0 Ω 1206 jumpers (C17888) on the rc.1 footprints; rc.1 needed 43 Ω because its coil was rated 3 V [D, HALL-RC2-REC]. The coil current from 5 V drops from 2 × 46.6 mA to 2 × 28.1 mA = 56 mA [C], and the coil power from about 0.23 W to 0.14 W per relay [C]. The firmware carries the 2 × 28 mA in its 5 V peak budget [D, HALL-RC2-FW].

**Pick-up.** Pick-up is 75 % of nominal or less, 3.75 V at 20 °C [D]. Copper resistance rises by about 0.39 % per kelvin, so the pick-up is about 4.35 V with the coil at 60 °C [C]. The supervisor set a bring-up check (decision log 21 Dec 06:24, completed at 18:09 and 18:11): each relay must pull in 10 of 10 times at 4.50 V with a warm coil (about 60 °C, +3.4 % over 4.35 V) and 10 of 10 times at 4.60 V after a 1 h hot soak (bench gate G-RELAY-HOT; supervisor rulings of 21 Dec 2026, 18:09 and 18:11, which kept the TX2-5V because the TX2-4.5V was out of stock) [C; D, HALL-DEC-001]. At 5.0 V the margin is +15 % [C]. The tolerance of the Motherboard v1.0.0-rc.2 5 V rail is not in this evidence set (OPEN). The datasheet allows a coil temperature rise of up to 50 K [D]; a relay switched on again soon after a long on-time in a warm box could need more than 4.35 V (OPEN; covered by the warm pull-in check).

**Drive.** Q670/Q680 (AO3400A, unchanged) switch coil −, with their gates on U601 P00/P01 and 100 kΩ pull-downs (R670/R680), so the relays stay off at power-up and drop out when the box loses power [D, HALL-RC2-CHK-001]. The flyback diodes D670/D680 have their cathode (pad 1) on coil +; the silk bar is on the pin-1 side [C, HALL-RC2-CHK-001].

**Diodes.** D670 and D680 are the flyback diodes across the relay coils (cathode on coil +); they carry the coil current, 28.1 mA, at switch-off [C]. D630 and D640 sit across the opto LEDs the other way round, so a reversed input voltage cannot reach the LEDs. All four are now Diodes Inc 1N4148W-7-F (C83528), SOD-123, moisture sensitivity level 1 per J-STD-020 [D]. rc.1 used C81598, which has no published reflow rating. The rated values are 100 V reverse and 300 mA forward [D].

**Height.** The TX2 body is 15.0 × 7.4 × 8.2 mm [D, LCSC]. The 8.2 mm height is on the Enclosure list.

### I/O expander, freed pins and firmware {#sec-u601}

U601 (TCA9539, I²C 0x76) has no internal pull resistors, so an unused input must not float [D, HALL-RC2-CHG]. Six of its pins lost their rc.1 job with the power block:

Table: U601 freed pins {#tab-u601}

| Pin | Port | rc.1 net | rc.2 | Reads |
|---|---|---|---|---|
| 9 | P05 | PD_CAP_MIS | spare, 10 kΩ to GND (RN601) | 0 |
| 10 | P06 | PD_SINK_EN_N | spare, 10 kΩ to GND (RN601) | 0 |
| 11 | P07 | PD_PLUG | spare, 10 kΩ to GND (RN601) | 0 |
| 13 | P10 | EF2_FLT_N | spare, 10 kΩ to GND (RN601) | 0 |
| 14 | P11 | PD_EF_OFF (output) | spare input, 10 kΩ to GND (RN602, unchanged) | 0 |
| 15 | P12 | VIN1_HI | spare input, 10 kΩ to V3V3 (RN602, unchanged) | 1 |

[D, HALL-RC2-NET-001; HALL-RC2-CHK-001]

- RN601 changes from 4 × 47 kΩ to V3V3 (C2028) to 4 × 10 kΩ to GND (C25725, the part already used for RN602–RN605, same footprint). This also removes C2028, one of the rc.1 parts without a published reflow rating [D, HALL-RC2-CHG].
- The rc.1 open question about the 47 kΩ pull-ups feeding unpowered U605/U606 pins through the 1 kΩ crossing resistors is gone: both chips and the resistors are removed.
- Unchanged: P00/P01 relays, P02/P03 contact inputs, P04 DMX_DE, P13–P16 spare with 10 kΩ pull-downs, address 0x76 (A1 to V3V3, A0 to GND) [D, HALL-RC2-CHK-001].
- **Firmware** [D, HALL-RC2-FW]: Port 0 configuration 0xEC, Port 1 0xFF (P11 is an input). Firmware rule 47 and every PD, eFuse and barrel input on the HALL Board go; PD_CAP_MIS now comes from the Motherboard v1.0.0-rc.2.
- **Revision strap (24 Dec 2026).** P17 (net X76_P17) is pulled up to V3V3 through RN603 (pin 6 moved from GND to V3V3), so it reads 1 on HALL Board rc.2 of 24 Dec 2026 or newer and 0 on rc.1; no board of the 21 Dec layout was made. Port 1 stays all inputs (0xFF), and P17 must stay an input [D, HALL-RC2-L24; firmware note 34]. The firmware setting for the HALL revision planned on 21 Dec drives P11 only on rc.1 [D, supervisor ruling 21 Dec 17:17]; P17 now tells the two apart. If an rc.2 board is still treated as rc.1, P11 drives 3.3 V into its 10 kΩ pull-down, 0.33 mA [C], which harms nothing.

### RS-232 and the DE-9 {#sec-rs232}

The RS-232 electronics are unchanged: U604 SC16IS752 (I²C 0x4D, crystal Y601 14.7456 MHz) feeds U603 SP3232E [D]. Only the connector changed. rc.1 had a 2 × 5 box header (J602, C5665) and needed a ribbon lead to a panel DE-9; rc.2 has a right-angle DE-9 male (DTE) on the board, CONNFLY DS1037-09MNAKT74-0CC (C75750) [D, HALL-RC2-CHG].

Table: J602 DE-9 pins (netlist) {#tab-j602}

| DE-9 pin | Signal | Net |
|---|---|---|
| 1 | DCD | DB9_DCD (to R605, not fitted) |
| 2 | RXD | RS232_RXD_LINE (U603 pin 13, R1IN) |
| 3 | TXD | RS232_TXD_LINE (U603 pin 14, T1OUT) |
| 4 | DTR | DB9_DTR (to R605, R606, R608, not fitted) |
| 5 | GND | GND |
| 6 | DSR | DB9_DSR (to R606, not fitted) |
| 7 | RTS | DB9_RTS (to R604, R609, not fitted) |
| 8 | CTS | DB9_CTS (to R604, not fitted) |
| 9 | – | not connected |
| shell and board locks (10, 11) | – | CHASSIS_DE9_A (pin 10) and CHASSIS_DE9_B (pin 11), joined by the shell and the case (since 24 Dec 2026; was GND) |

[D, HALL-RC2-NET-001]

This is the same signal set as the rc.1 IDC-to-DE-9 lead [D, HALL-RC2-CHK-001], so the rc.1 lead question (which IDC adapter, buzz the lead) is gone. As in rc.1, only TXD, RXD and GND are wired; the hand-shake lines end on 0 Ω options that are not fitted. The DE-9 has a dielectric withstanding voltage of 500 V AC rms for 1 min and a temperature range of −40 to +105 °C [D, HALL-RC2-DS]. Since 24 Dec 2026 the shell is not on GND (@sec-l24); signal ground goes over pin 5 only.

### Contact inputs {#sec-inputs}

Unchanged from rc.1: optocouplers U630/U640 (LTV-357T-C, current-transfer rank C), TVS D631/D641 (SMBJ28CA), jumpers JP630–JP642, J603, the 12 V wetting supply (PORT9 through R650 to WET12V) and the 10 kΩ pull-ups R632/R642 to 3.3 V [D, HALL-RC2-NET-001]. The stress results of rc.1 hold (@tab-stress). D631 and D641 moved by 4 mm to clear K670; their nets did not change [D, HALL-RC2-REC]. The opto margin at the 5 V minimum of EXT mode is now checked from the datasheet: about 1.9 mA into the LED needs a transfer ratio of about 17 % [C]; rank C gives 200–400 % at 5 mA, and the typical curve (Fig. 5) is about 25 % lower at 2 mA, so about 150 % or more [D; C, HALL-RC2-DS, HALL-RC2-SCHN]. Not measured; INC-HALL-TP step 4.5 checks it.

### Component stress {#sec-stress}

Table: Selected stress checks (all capacitors: Annex B) {#tab-stress}

| Part | Condition | Stress | Source |
|---|---|---|---|
| Relay coil K670/K680 (TX2-5V) | 5.0 V nominal; motherboard 5 V fault peak 5.96 V (rc.1 basis) | 119 % of nominal at 5.96 V: above Panasonic's ±5 % operating band, below the maximum allowable voltage of 150 % = 7.5 V (the TX coil table gives 150 % for the 1.5–24 V coils and 120 % only for the 48 V coil) | [D, TX catalogue ASCTB18E; C] |
| Relay coil, warm | 4.50 V check level against about 4.35 V pick-up at 60 °C; 4.60 V after a 1 h hot soak | +3.4 % (+15 % at 5.0 V) | [C] |
| Relay contacts | 1 A at 30 V DC needed | rated 2 A at 30 V DC: 2× | [D] |
| R671/R681 0 Ω 1206 (C17888) | 28.1 mA coil current | jumper rating 1 A, below 50 mΩ: under 3 % of rating | [D UNI-ROYAL chip-resistor sheet; C] |
| D670/D680 1N4148W-7-F | flyback at coil switch-off | 28.1 mA against 300 mA; reverse about 5–6 V against 100 V | [D; C] |
| Opto series resistors R630/R631, R640/R641 (1 kΩ 1206) | 24 V external | 0.13 W each, 52 % of 0.25 W | [C, HALL-CALC-002] |
| Same resistors, misuse: INT mode with −24 V applied | 36 V across the pair | about 0.32 W each (over rating); hence a rule in the user documents | [C, HALL-CHK-001 H-07] |
| 16 V 100 nF capacitors (the part that failed on the Power Board) | only on nets of 6.6 V or less | ≥ 2.4× | [C, HALL-CALC-001] |

The rc.1 rows for C627, C621, C625/C626, the 43 Ω coil resistors and the MBRA340 diodes are gone with those parts.

### Isolation and creepage {#sec-isolation}

The DMX line side (VISO, GNDISO, DMX_A, DMX_B: J601, D601 and the isolated side of U602) is separated from the rest of the board by the CA-IS3092VW (5 kVrms for 1 min to UL 1577, 8 mm package creepage and clearance [D]). On this board it is **functional isolation**: it keeps the ground of the venue's DMX lighting apart from the Hub's ground, against ground loops. It is not safety or reinforced isolation, and the board claims no isolation voltage. The rc.1 layout rule was 8 mm between the isolated and non-isolated copper, with nothing crossing under the isolator; its two creepage paths were 9.53 mm and 12.19 mm [C, HALL-LAY-001].

rc.2 keeps the isolated area as it was:

- The three milled slots are identical to rc.1: 69.75–77.25 × 91.2–92.2 mm, 69.75–77.25 × 95.8–96.8 mm, and 80.5–81.5 × 73.5–86.5 mm under U602 [C, HALL-RC2-CHK-001].
- In the 07:26 set, the isolated area (x 62–84, y 69–98) was pixel-identical to rc.1 on all four copper layers. The M1 fix then moved two GNDISO vias, to (71.97, 73.6) and (69.75, 75.15) [D, HALL-RC2-CHK-001 addendum].
- After that fix, no copper island holds both domains, and copper to slot is at least 1.05 mm [C, HALL-RC2-CHK-001 addendum].
- **Copper gaps between the two sides, per layer**, measured on the order Gerber on 23 Dec 2026 by the supervisor and checked by the HALL session with its own tool (same results within 0.02 mm) [C, HALL-RC2-GAP]:
  - top layer: 7.10 mm, between the two pad rows of U602 (the chip's own footprint), with the 1 mm slot under the chip; the top copper areas keep about 8.06 mm to the pads;
  - both inner layers: 8.00 mm, GNDISO area to GND area;
  - bottom layer: about 8.7 mm, at (76.3, 70.8) to (85.0, 71.3);
  - over the unfitted C618/C619: GNDISO to the shared DMX_STITCH pad 3.1 mm and that pad to GND 3.0 mm, with a slot in each gap, so 6.1 mm of free gap in all.
- **Figures withdrawn.** Revision 2.0 gave 0.33 mm (top), 8.03 mm (inner layers) and 15.36 mm (bottom) from the inspector's pixel check [D, HALL-RC2-CHK-001]. The 0.33 mm is not a gap between the two sides: it is the gap from the DMX-side copper to pad 11 of U602, a pad on the DMX side that is connected to nothing [C, HALL-RC2-GAP; D, HALL-RC2-NET-001]. The values above replace all three.
- The optional 2 kV stitch capacitors C618/C619 stay on the rc.1 shared pad (DMX_STITCH), not fitted. An rc.2 move of C619 had put one of its pads on slot 1, so both went back to the rc.1 positions; the design-rule marker C618~C619 is accepted by design (supervisor, 21 Dec 07:14) [D, HALL-RC2-REC].
- **Via fences** are not needed: the HALL Board carries only slow signals (I²C, UART, DMX, relay and input lines) over stitched GND planes [D, supervisor and inspector, decision log 21 Dec 17:34–17:36]. The DMX isolation gap must stay free of copper and of stitching vias; the rc.2 router was kept out of the isolation band and the GNDISO side [D, HALL-RC2-REC].

The 5 kVrms rating belongs to the isolator chip, not to the board, and no hi-pot test is planned.

### Copper, drills and Gerber geometry {#sec-copper}

- Opens and shorts from the Gerber copper itself: 91 nets, 393 pads, 329 plated holes (257 vias and 72 component holes), 0 opens, 0 shorts, after the M1 fix; the pre-order check repeated 91/0/0 on the Gerber with the silk fix [C, HALL-RC2-CHK-001, HALL-RC2-CHK-002].
- Routing rules of the rc.2 re-route: tracks 0.15 mm with 0.16 mm clearance; V3V3 and coil 0.3 mm; relay contacts and PORT7 0.6 mm with 0.25 mm clearance; vias 0.6 mm pad, 0.3 mm drill; inner GND planes untouched [D, HALL-RC2-REC]. Smallest track 0.15 mm against JLCPCB's 0.09 mm [C, HALL-RC2-CHK-001].
- Copper to the edge: at least 0.32 mm on all four layers; no copper outside the outline [C, HALL-RC2-CHK-001].
- Vias: 257 on the 21 Dec Gerber, all tented; none inside an SMD pad or a mask opening. On the 24 Dec Gerber 254, also all clear of every mask opening on both sides [C, HALL-RC2-L24-CHK]. Three vias sit 0.044–0.049 mm from a mask opening (editor value), at (132.00, 105.40) GND, (127.90, 83.60) and (131.50, 83.60); each is on the same net as the pad next to it, and the drill edge is at least 0.21 mm from the opening, so the hole stays tented. Accepted by the inspector [C, HALL-RC2-CHK-001 addendum].
- Test points: TP601–TP608, TP614, TP615 are round 1.0 mm copper pads with a 1.2 mm mask opening and no paste, as on rc.1. The import from the schematic had refreshed them to a larger library pad that overlapped tracks; the project footprint was set back to the rc.1 pad [C, HALL-RC2-REC; HALL-RC2-CHK-001].
- Fiducials: three, 2.0 mm mask opening, no paste, at (66, 116), (91.25, 75.75) and (139.5, 71.5). The one at (66, 116) lies under the J604 plug body, which is harmless because J604 is fitted after reflow [C, HALL-RC2-CHK-001].
- Mounting holes: 4 × 2.70 mm non-plated at (96, 73), (129, 73), (67, 102) and (124, 100.5), identical to rc.1 [C, HALL-RC2-CHK-001].
- **Layout of 24 Dec 2026.** Only the area round J602 changed: J602 and its pads moved 2.00 mm, the tracks at its pins were adjusted, five tracks near the board-lock pads were shifted and two GND vias next to them removed (254 vias in all, 3 fewer than on 21 Dec: two removed at the J602 pins and two next to the lock pads, one added for the revision strap; two more moved a little), two keep-out circles of 3.0 mm radius round the lock pads keep the GND pours away, and the outline tab grew to x 119. The numbers above are from the 21 Dec Gerber. The Inspector repeated the check on the new export: 0 opens, 0 shorts at all 393 pads, vias 257 → 254, copper to the edge 0.30 mm by its measure (the same as on 21 Dec), smallest gap 0.155 mm and relay contacts 0.25 mm, both unchanged [C, HALL-RC2-L24-CHK; HALL-RC2-CHK-005].

### Fit with the motherboard {#sec-fit}

- **J611.** Unchanged against rc.1: 16 pads at the same positions, with the same nets and pad and hole sizes, at (112, 74), bottom side, 180° [C, HALL-RC2-CHK-001]. It lies over the motherboard's J610; the pin numbering is reversed across the pair (J611 pin p meets J610 pin 16 − p for odd p, 18 − p for even p) [C, HALL-CHK-001, HALL-CHK-003]. J610, J611 and the four holes are unchanged on the Motherboard v1.0.0-rc.2 [D, HALL-RC2-FIT].
- **Standoff asymmetry.** The holes are the rc.1 holes, so the rc.1 result holds: turned 180°, two holes miss their standoffs by 2.2 mm [C, HALL-CHK-003].
- **Outline.** The supervisor's keep-out is the rc.1 outline: rc.2 may shrink but not grow [D, HALL-RC2-CHG]. The rc.2 rectangle (62, 69)–(141.4, 120) lies inside it on every side [C]. The DE-9 tab x 85–119 (34 mm since 24 Dec 2026), to y 125.78, is the one exception, at the owner's request (he asked for the serial port at the enclosure edge, like the motherboard connectors) [D, decision log 21 Dec 05:26]. The board is 79.4 mm wide, under the owner's 100 mm limit [C].
- **DE-9 tab.** J602 sits at (103.00, 116.26), rotation 180° (x 101.00 on the 21 Dec layout); its footprint outline keeps 2.84 mm to J604 and 2.62 mm to J603 [C, HALL-RC2-L24-CHK]. Its flange (30.80 mm wide, 12.5 mm high [D]) is flush with the Motherboard v1.0.0-rc.2 rear connector line at y 125.78; the board-lock holes, 24.99 mm apart [D], are at x 90.50 and 115.50, 9.52 mm behind the flange face [D, CONNFLY drawing]. The 34 mm tab leaves 2.6 mm left and 0.6 mm right of the flange [C]. The shell stands 6.1 mm in front of the flange [D] and goes into the enclosure opening; the two screw posts hold the rear plate (owner, 24 Dec 2026; @sec-l24). On the Motherboard rc.2 design of 21 Dec the supervisor found no motherboard part centre in x 82–120, y 104–127; only the edge of the microSD socket J702 reaches x 117.65–118, and the card path is clear of HALL leads and bodies [D, HALL-RC2-FIT]. On the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 two USB-A sockets J1906/J1907 (Yuandi USB90-03-T2-3A-W, LCSC C7419805, 6.90 ± 0.20 mm high [D]) and two rear-panel openings sit under the DE-9 tab, 18 mm apart: at x 94.00 and 112.00 (design of 21 Dec: 90.80 and 108.80), centred on J602 like the DE-9; the microSD socket J702 sits at x 128.00 [D, Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 placement lists]. Their fronts are level with the outside of the rear panel [D, HALL-DEC-001, 24 Dec 2026]. Their tops are 11.04 − 6.9 = 4.14 mm below the HALL Board underside [C]. The DE-9 pins reach 3.2 mm and the board locks 4.4 mm below the seating face [D, CONNFLY drawing], so they end 1.6 mm and 2.8 mm below the 1.6 mm board (the locks 3.2 mm with tolerance). That leaves 2.54 mm above the sockets under the pins and 1.34 mm under the board locks; with solder 2.24 mm and 1.04 mm, in the worst case 1.30 mm under the pins and 0.10 mm under the locks; both sides are metal shells [C, HALL-DEC-001, 24 Dec 2026, gaps worked out by the Enclosure session]. A board lock touching a USB-A shell does no harm, as both are chassis; the signal pins must not touch. So polyimide tape on the tops of J1906 and J1907 is a must before the HALL Board goes on (a HALL rc.1 board needs it as well: the pins of its J603 and J604 stand over the socket front edges); the DE-9 pins and board locks are not cut, and a look from the side confirms that no metal touches (INC-HALL-BG, J611 steps; INC-HALL-TP stage 0) [D, HALL-DEC-001]. The rear-panel openings take plug bodies up to about 16 × 8 mm; the sockets are 18 mm apart, so two such plugs fit side by side on paper [C, HALL-DEC-001]. The Inspector checked J611 to J610 again on the Motherboard layout of the morning of 24 Dec 2026, for HALL rc.1 and rc.2: 16 of 16 PASS [C, HALL-DEC-001]. Checked again on the order files of the Motherboard v1.0.0-rc.2 and the design files of v1.0.0-rc.3: J611 to J610 16 of 16, standoff holes and USB-A sockets at the same places on both [C, HALL-RC3-PAIR]; the Inspector's check of the ordered export found the HALL connector and the screw holes at the same places as before [D, MB-RC2-INSP]; the enclosure 3D check with the ordered rc.2 board file shows no clash with HALL rc.2 [C, ENC-3D-20261226]. Not measured on real boards yet (OPEN). The fit of a DE-9 cable next to two USB-A plugs (about 5 mm between plug and hood [C, HALL-DEC-001]) stays OPEN until the bench check (INC-HALL-TP stage 8, gate G-PANEL). The tab's inside corners will mill with about 0.5–1 mm fillets; nothing on the motherboard is near them [E, HALL-RC2-CHK-001].
- **Free height.** The Motherboard v1.0.0-rc.2 has new power-input parts under the HALL Board's west edge, below or near the J604 and K680 leads [D, decision log 21 Dec 17:17]. With 11 mm standoffs and leads about 2.5 mm long [E], at least 5.8 mm stays free [C, HALL-RC2-FIT]. The DE-9 tails are the one exception to the 2.5 mm lead length; they sit over the USB-A sockets (see the DE-9 tab above). This result is from the fit gate of 21 Dec 2026 (about 18:12, HALL-RC2-SIGN). The Motherboard rc.2 layout of the morning of 24 Dec 2026 passed the fit on paper, with J611 to J610 16 of 16 [C, HALL-DEC-001]; the sockets moved after that (positions above). The check on the Motherboard v1.0.0-rc.2 order files and the v1.0.0-rc.3 design files passed, with no part added or made taller under the HALL Board, and the enclosure 3D check shows no clash [C, HALL-RC3-PAIR, ENC-3D-20261226]. Not measured on real boards yet (OPEN); the plugs together stay a bench check (OPEN).
- **Assembly order.** A QWIIC socket of the Motherboard v1.0.0-rc.2 lies under the HALL Board with no HALL lead above it; plug its lead in before fitting the HALL Board [D, HALL-RC2-FIT].
- **J603 and J604 rows at 8.00 mm.** Both terminal-block pin rows are now exactly 8.00 mm from the rear edge (y 120 → rows at y 112.00): J603 moved from y 111.81 and J604 from y 111.873, that is +0.19 mm and +0.13 mm [C, HALL-RC2-CHG item N1]. J604 is now centred at x 73.5 and J603 at x 129. The enclosure openings for both move by these amounts.
- **Enclosure to-do** [D, HALL-RC2-FIT]: a new DE-9 opening, centred on x 103.00 since 24 Dec 2026, with bare metal under the two screw posts that hold the plate [D, HALL-RC2-OWN24]; the USB-C and barrel openings go; J603/J604 openings move (N1); top-side heights 8.2 mm (relays) and 12.5 mm (DE-9 flange).

### Assembly and reflow {#sec-assembly}

**Assembly class.** rc.1 was assembled on JLC Standard assembly, both sides. For rc.2 the owner fits J611 himself (the only bottom part), so every part JLC fits is on the top side and the board fits JLC Economic assembly: single-sided placement of SMD and through-hole parts, fixed reflow peak 255 ± 5 °C [D, JLC-WEB; decision log 21 Dec 05:31]. The THT relays, the DE-9, J601, J603, J604 and the jumper headers are top-side through-hole parts [C, HALL-RC2-CHK-002 D]. Jumper caps stay owner-fitted (plugging is not soldering).

**Reflow rating.** JLC Economic cannot lower its peak, so every reflowed part must be rated for 260 °C or more [D, project rule]. The rc.2 check table found all 22 reflowed BOM lines rated, each with its datasheet line [D, HALL-RC2-CALC-003]:

Table: Reflow ratings, summary {#tab-reflow}

| Group | Lines | Basis |
|---|---|---|
| Samsung MLCC 0402/0603 (C1525, C96446, C52923, C15195) | 4 | 260 +0/−5 °C [D] |
| FH 0402 C0G 22 pF (C1555) | 1 | solder-heat test 265 ± 5 °C, 10 s [D] |
| UNI-ROYAL chip resistors and 0 Ω (C25744, C25105, C4410, C17168, C25741, C17888) | 6 | 260 +0/−5 °C [D] |
| UNI-ROYAL 4 × 10 kΩ arrays RN601–RN605 (C25725) | 1 | solder-heat test 260 ± 5 °C, 10 s [D] |
| Semiconductors: SM712, SMBJ28CA, AO3400A, TCA9539, CA-IS3092VW, SP3232E, SC16IS752, LTV-357T-C | 8 | 260 °C or MSL 1/260 °C [D] |
| Crystal Y601 (C3034317) | 1 | 260 °C peak, from the profile graph only [D] |
| 1N4148W-7-F (C83528), new | 1 | MSL 1 per J-STD-020; J-STD-020 classifies small lead-free bodies at a 260 °C peak [D; C] |

Of the 22 reflowed lines, 13 are Basic and 9 Extended; the 7 through-hole lines are all Extended [D, HALL-RC2-CALC-003]. All the rc.1 order-day items without a published rating are gone: the 1N4148W is a rated part, Q605 (2N7002), R662 and C645 are removed, the FH capacitors and the arrays have their solder-heat ratings, and RN601 no longer uses C2028 [D, HALL-RC2-REC]. A correction to earlier notes: rc.1 was assembled on JLC Standard, not Economic, so rc.1 is no proof that these parts survive a 255 °C peak; each rating above rests on its datasheet line [D, HALL-RC2-CALC-003].

**Through-hole parts.** The DE-9, the relays, J601, J603, J604 and the jumper headers are wave-soldered or hand-fitted by JLC under Economic rules [D, JLC-WEB]. The TX2 allows 260 ± 5 °C for about 6 s [D].

**Stock** on 21 Dec covered two assembled boards [D, HALL-RC2-CALC-003]. Low-stock lines to watch on order day: C83528 (1N4148W-7-F), C480590 (J603), C3580663 (J604) and C3034317 (Y601). C96446 is in stock. If it runs out, the fallback is C92487 (Samsung CL10A106MO8NQNC, 10 µF 16 V X5R 0603) [D, JLC part page; supervisor decision of 23 Dec 2026, HALL-DEC-001]: C602/C620 on PORT7 then have 16/5.96 = 2.68× and C604 on VISO 16/5.5 = 2.9× [C]. It is an Extended part (an extra loading fee), and its reflow rating must be read from the Samsung datasheet before it is used (OPEN). The earlier fallback C19702 is a 10 V part and is no longer used.

**Placement.** The pre-order check confirmed pin 1 of K670/K680 (coil +), J602 and the four 1N4148W (cathode = pad 1) in the CPL, and all 67 placed parts on top [C, HALL-RC2-CHK-002]. The check in JLC's own placement preview is an order-day step (OPEN).

**Surface finish.** rc.1 used ENIG for the 0.4 mm-pitch QFN U605 and the VQFN U606. Both are gone; the finish for rc.2 is not in the rc.2 records (OPEN, order day).

**Edge rails.** Whether JLC adds rails to the rc.2 board, and where, is not in the rc.2 records (OPEN, order day). A rail must not run along the rear edge with the DE-9 tab and the connector faces [E].

### Thermal {#sec-thermal}

rc.1 was part of the whole-box thermal model v5 [E, HALL-SIM-001]: HALL Board load about 1.2 W with both relays on; eFuse 0.18–0.25 W; hottest HALL Board part 79.5 °C with the fan off in a 40 °C room. rc.2 removes the eFuse and the two 43 Ω resistors (0.09 W each), and each relay coil takes 0.14 W instead of about 0.23 W with its resistor [C]. So the rc.2 board load is below the rc.1 figure [E]. No new thermal model was made for rc.2; the power input's heat is now on the Motherboard v1.0.0-rc.2 and belongs to its thermal check.

### Interfaces {#sec-interfaces}

- **I²C.** 0x76 (TCA9539, A1 high, A0 low) and 0x4D (SC16IS752, I²C mode) are free on the motherboard's main bus [D, HALL-CHK-001 B5]. The UART bridge was changed from SC16IS740 to SC16IS752 because of stock in rc.1 (decision S-69h); channel B is spare, on test pads TP614/TP615 [D].
- **DMX.** CA-IS3092VW pin map checked for the VW variant: VCC 5 V, VCCL 3.3 V (so 3.3 V logic levels are valid), receiver off (RE high), SEL to VISO (5 V line side) [D, HALL-CHK-001 B1]. Unchanged in rc.2.
- **RS-232.** DE-9 male on the board (@sec-rs232).
- **Relays.** TX2-5V, pin 1 = coil + (from 5 V through the 0 Ω R671/R681), pin 12 = coil − (to the transistor); both poles in parallel (@sec-relays).
- **Defaults.** Relays off and DMX driver off at power-up, without any reset line from the motherboard [D, HALL-CHK-001 A4]. The rc.1 default “USB-C eFuse on” no longer applies.

## Review findings and decisions {#sec-decisions}

Table: Findings and decisions for rc.2 (owner decisions in the owner's own chat; technical decisions by the motherboard supervisor as the owner's delegate) {#tab-decisions}

| # | Finding | Decision | Re-check |
|---|---|---|---|
| Owner, 21 Dec | Power input to the Motherboard v1.0.0-rc.2; serial port on the board; all reflowed parts ≥ 260 °C; relay changed; no hand soldering, except J611 (the owner's own exception); width ≤ 100 mm | Change list approved by the supervisor; DE-9 tab, TX2-5V, 1N4148W-7-F picks accepted | netlist compare [C] |
| Owner, 21 Dec | Owner fits J611 himself | J611 not in the JLC BOM/CPL; JLC Economic assembly | check copies [D] |
| M1 (severity 2, inspector) | 16 vias inside or touching SMD pads after the re-route (11 pads on fitted parts) | All moved off the pads; 3 more moved for mask margin | 0 vias in pads; CLOSED 08:05 [C] |
| S1 (inspector) | A bottom-side J611 row in the CPL could make JLC treat the job as double-sided | Leave J611 out of the order-day CPL | order day |
| S2 (inspector) | Four auto net names in the flying-probe file | Withdrawn: rc.1 had the same; the flying-probe test compares connectivity; a re-import could undo the test-point fix | not needed |
| Silk nits (inspector) | K670 designator over D670; J602 silk past the tab edge | Designator moved; footprint silk trimmed to y 125.30 | silk Gerber [C] |
| Silk nits (inspector) | Fiducial (66, 116) under J604; tab inside corners will have fillets | Accepted, harmless | not needed |
| F1 (supervisor waiver, silk-2 re-check) | Printed label glyphs 0.70–0.80 mm, below the 1.0 mm card rule (same on rc.1) | No change for the rc.2 publication. Before any rc.2 order, judge the legibility on the real HALL rc.1 boards; if hard to read, rc.2 gets larger text then | order day [D, HALL-RC2-REC; HALL-RC2-CHK-004] |
| N2 | C618/C619 share a pad; design-rule marker | Kept as rc.1 (both not fitted); marker by design | DRC 1 marker |
| Test-point footprint (HALL self-check) | Import refreshed TPs to a larger pad | Project footprint set back to the rc.1 pad | Gerber [C] |
| TX2 coil polarity | First wired from the relay's own sheet, polarity not stated there | Proven from the Panasonic TX catalogue p. 6 | netlist [D] |
| Via fences (owner question) | Needed on this board? | Not needed; keep the DMX isolation gap clear | not needed |
| A-1 (rc.1) | Mirrored J610/J611 map would put the 12 V line on ground | J611 remapped in rc.1; unchanged in rc.2 | 16/16 [C] |
| HP-02 (rc.1) | J611 alone could be plugged turned by 180° | Rule: all four screws in before power; continuity check through the mated pair before power | bench |
| H-03, H-04, H-07 (rc.1) | Jumper text and defaults, DMX lead pin map, INT-mode misuse | Kept in the user documents | not needed |
| S-69h (rc.1) | SC16IS740 stock | SC16IS752 at 0x4D, unchanged | – |
| H-02 (rc.1, severity 2) | Part types without a published reflow rating | Resolved in rc.2: all reflowed parts rated | HALL-RC2-CALC-003 |
| H-01, F-04, S-69b, S-69z13, V1, HP-1, MBP-01 (rc.1) | USB-C start, live backup, input grounds, Schottky reflow, vias in U605's pad, Micro-Fit holes, RJ45 notch | No longer apply to the HALL Board: the parts or the east step are removed; rc.2 lies inside the rc.1 outline | – |
| H-06, J1 (rc.1) | Paste on SMD relay lands; JLC fits J611 without the motherboard | No longer apply: THT relays; the owner fits J611 | – |

## Open items and bench gates {#sec-open}

Table: What only hardware or order day can settle (set-ups and pass limits in INC-HALL-TP) {#tab-open}

| Gate | Question | Why the files cannot settle it |
|---|---|---|
| Relay pull-in, warm (G-RELAY-HOT) | Does each relay pull in 10 of 10 times at 4.50 V with a warm coil, and 10 of 10 times at 4.60 V after a 1 h hot soak? | Pick-up about 4.35 V at 60 °C [C]; Motherboard v1.0.0-rc.2 5 V tolerance OPEN |
| Relay drive extras | Diode test of D630/D640; scope at the Q670/Q680 drains at switch-off; RN and R values | Added to the test plan for rc.2 (change list, section 6) |
| G-J611 | J611, fitted by the owner, seats flat and square to J610; continuity through the mated pair before power | Hand assembly |
| Stages: relays, inputs, RS-232, DMX | Relays, contact inputs in INT and EXT modes, RS-232 loop-back through the DE-9, DMX frames | Need the Motherboard v1.0.0-rc.2 firmware |
| Opto margin at 5 V EXT | Does the opto switch at the 5 V minimum? | The datasheet margin is large (about 150 % or more against 17 % needed [D; C]); no measurement yet |
| G-THERM | Closed box, 1 h, both relays on | Whole-box model only; no board-level model |
| Fit on the Motherboard v1.0.0-rc.2 | On the bench: a DE-9 cable next to two USB-A plugs in J1906/J1907, and a look from the side that no DE-9 pin or board lock touches the taped sockets (1.34 mm free under the locks on paper, 0.10 mm in the worst case [C]; a lock touching a shell does no harm, both are chassis) | Fit on paper done on the Motherboard layout of the morning of 24 Dec (J611 to J610 16 of 16); checked again on the Motherboard v1.0.0-rc.2 order files and the v1.0.0-rc.3 design files (sockets at x 94.00 and 112.00): 16 of 16, holes and sockets at the same places, no clash in the enclosure 3D check [C, HALL-RC3-PAIR, ENC-3D-20261226]; not measured on real boards; the plugs together are not checked on paper |
| Enclosure | DE-9 opening at x 103.00 with the screw posts through the plate (bare metal under the posts, gap shimmed, finger-tight); stud length of the posts, not in the CONNFLY drawing (OPEN); J603/J604 openings moved by N1; heights 8.2 mm and 12.5 mm | Enclosure session; a sample part |
| Order day | only the Inspector-checked files of the 24 Dec layout (HALL-RC2-CHK-005, PASS on 24 Dec 2026), with the SHA-256 values of INC-HALL-BG; fit to the order files of the Motherboard v1.0.0-rc.2 (OPEN, the Inspector repeats it); BOM/CPL without J611, made from the EasyEDA export columns; pin 1 of TX2, DE-9 and 1N4148W in JLC's preview; stock of the four low-stock lines; surface finish; edge rails; silk legibility (waiver F1); reflow rating of C92487 if the C96446 fallback is used | Owner's OK for the export; JLC's own files |

## Limits of this evidence {#sec-limits}

- No measurement exists. rc.2 is not ordered. Relay pull-in, the RS-232 link through the DE-9, the contact inputs and the isolation are design assumptions until the bench gates pass.
- The TX2 pin map and coil polarity, and the DE-9 flange position, come from the HALL session's reading of the datasheets in HALL-RC2-DS. The inspector did not re-read them; its pre-order check confirmed pin 1 of these parts in the CPL [D, HALL-RC2-CHK-001, HALL-RC2-CHK-002].
- The 260 °C rating of the 1N4148W-7-F rests on its MSL 1 class per J-STD-020, not on a stated reflow peak [C]. The SC16IS752 rating comes from the rc.1 reflow record; no copy of its datasheet is saved (two download tries on 21 Dec returned web pages; inspector note H-05) [D, HALL-RC2-CALC-003].
- The TX2 maximum allowable voltage is 150 % of rated for the 1.5–24 V coils and 120 % only for the 48 V coil [D, TX catalogue ASCTB18E coil table], so 7.5 V for the TX2-5V.
- The SC16IS752 pin map was checked from the standard pinout, not against the manufacturer datasheet [E, HALL-CHK-002].
- The creepage figures 9.53 mm and 12.19 mm are the rc.1 results. rc.2 was checked by the copper gaps per layer and by the unchanged slots, not by a new creepage-path run [C, HALL-RC2-GAP].
- The motherboard 5 V fault peak (5.96 V) used for the capacitors and the relay coil is the rc.1 basis; the Motherboard v1.0.0-rc.2 value is not in this evidence set (OPEN).
- The Motherboard v1.0.0-rc.2 fit rests on its design of 21 Dec 2026, its layout of the morning of 24 Dec 2026 and the socket positions J1906 x 94.00, J1907 x 112.00 and J702 x 128.00, which are in the placement lists of both Motherboard versions [D, Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 placement lists].
- The BOM and CPL in the check package are script copies; four footprint names in them were typed by hand. The order-day export replaces them [D, HALL-RC2-PKG]. For the 24 Dec layout the BOM and CPL are made from the EasyEDA export columns (`rc2_publish_2026-12-24/make_bomcpl_l24.py`).
- The inspector's pre-order report (HALL-RC2-CHK-002) is held on the inspector's server; its results here are taken from the decision log and the copy record of 21 Dec.
- Gaps and edge distances come from a pixel image of the Gerber; they confirm the EasyEDA design-rule check.
- Thermal results come from the rc.1 whole-box model, not from a board-level model or an rc.2 model.
- No EMC, ESD or hi-pot test exists; they are done on the complete box.
- The opto margin at the 5 V minimum of EXT mode rests on the datasheet's typical curve and the rank C minimum, not on a measurement.
- The DMX isolation is functional (against ground loops), not safety or reinforced isolation. Not every gap reaches 8 mm: 7.10 mm between the U602 pad rows and 6.1 mm over the unfitted C618/C619 (@sec-isolation).
- The rc.1 text had an independent review by a separate Claude session (13 Dec 2026; `REVIEW_r1.1.md`) and by Google Gemini 4 Neon and Gemini 4 Carbon (13 Dec 2026; `REVIEW_r1.2.md`). The rc.2 text (revision 2.0) was reviewed by a separate Claude session on 23 Dec 2026 (`REVIEW_r2.0.md`, 42 findings, HALL-RC2-REV); revision 2.1 applies the fixes. Revision 3.0 adds the layout of 24 Dec 2026; no separate review of its text exists yet (OPEN), and the Inspector checked the new order files: PASS (HALL-RC2-CHK-005). On 27 Dec 2026 revision 3.0 added the Motherboard v1.0.0-rc.3 as a partner and the net name PORT7 (HALL-RC3-PAIR, HALL-RC2-PORT7).

## Annex A: Evidence register {-}

These evidence files are the design repository's internal records and are not part of a public release. INC-HALL-DS, INC-HALL-AR and INC-HALL-BG use this one register (INC-HALL-DS Annex A repeats it).

Table: Evidence IDs and files (paths relative to `box/` in the design repository; `hall_live/` stands for `motherboard/layout/pcb/hall_live/`) {#tab-register}

| ID | Content | File |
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

## Annex B: Capacitor voltage check {-}

Rule: rated voltage at least about 1.5× the worst voltage the net can see (normal, cut-off, surge, one part failing). The rows below are the rc.1 rows for the capacitors rc.2 keeps; their nets did not change [C, HALL-CALC-001; HALL-RC2-NET-001]. All PASS. No rc.2 capacitor sits on a net above 6.6 V in normal use. The rc.1 rows for C621–C629, C643, C644, C645, C690 and C691 are gone with those parts. The CSV `data/INC-HALL-AR_annexB_capacitor_voltage.csv` is the rc.2 version: 8 rows covering the 18 fitted capacitors, plus the two fallback rows below.

Table: Capacitor voltage, rc.2 {#tab-annexb}

| References | Part | Rated | Net | Normal | Worst case | Basis | Ratio |
|---|---|---|---|---|---|---|---|
| C601, C614, C617 | 100 nF 0402 X7R (C1525) | 16 V | V3V3 | 3.3 V | 5.96 V | motherboard 5 V fault peak if 3.3 V were shorted to 5 V | 2.7× |
| C606 | 1 µF 0402 (C52923) | 25 V | V3V3 | 3.3 V | 5.96 V | as above | 4.2× |
| C603 | 100 nF 0402 X7R (C1525) | 16 V | PORT7 | 5.0 V | 5.96 V | motherboard 5 V fault peak | 2.7× |
| C602, C620 | 10 µF 0603 X5R (C96446) | 25 V | PORT7 | 5.0 V | 5.96 V | motherboard 5 V fault peak | 4.2× |
| C604, C605, C607 | 10 µF 0603 / 100 nF 0402 / 1 µF 0402 | 16 V (lowest, C605; C604 and C607 are 25 V) | VISO | 5.0 V | 5.5 V | estimate [E] | 2.9× |
| C610–C613 | 100 nF 0402 X7R (C1525) | 16 V | SP3232E charge pump | 6.6 V | 6.6 V | 2 × VCC | 2.4× |
| C615, C616 | 22 pF 0402 C0G (C1555) | 50 V | crystal | 3.3 V | 3.3 V | logic supply | 15× |
| C630, C640 | 10 nF 0402 X7R (C15195) | 50 V | opto outputs | 3.3 V | 3.3 V | logic supply | 15× |
| C618, C619 | 1812 stitch capacitors | – | DMX_STITCH | – | – | not fitted by design | n/a |
| C602, C620 with the fallback C92487 | 10 µF 0603 X5R | 16 V [D, JLC part page] | PORT7 | 5.0 V | 5.96 V | motherboard 5 V fault peak | 2.68× |
| C604 with the fallback C92487 | 10 µF 0603 X5R | 16 V | VISO | 5.0 V | 5.5 V | estimate [E] | 2.9× |

Basis per row: the V3V3 rows use the fault case “3.3 V shorted to 5 V”; the charge-pump row uses normal operation, 2 × VCC. Under that V3V3 fault the charge pump would reach about 2 × 5.96 = 11.9 V, so C610–C613 would have 16/11.9 = 1.34×, below the 1.5× rule; the SP3232E itself would then be past its own limits [C]. The VISO rail comes from U602, whose datasheet gives 4.75–5.25 V [D, HALL-RC2-DS]; 5.5 V is an estimate with margin.

## Colophon {-}

- **Document**: INC-HALL-AR revision 3.0, Preliminary, 2026-12-27.
- **Source**: `docs_rc2/src/INC-HALL-AR.md`, made into HTML and PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub HALL Board v1.0.0-rc.2 - Design Analysis and Verification Report* (INC-HALL-AR, revision 3.0). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Google Gemini 4 Argon reviewed the rc.1 schematic before layout, and Google Gemini 4 Neon and Gemini 4 Carbon reviewed the rc.1 documents; each point was checked against the design files and no number was taken from them. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published. Revision 3.0 was approved on 27 Dec 2026; revision 2.1 was approved on 24 Dec 2026 and revision 2.0 on 21 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub, on a Motherboard v1.0.0-rc.2 or v1.0.0-rc.3.
