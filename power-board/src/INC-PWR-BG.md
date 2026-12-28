---
doc_id: INC-PWR-BG
title: "Inclusia Hub Power Board v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, hand-fitted parts and checks on arrival for v1.0.0-rc.1"
doc_type: Build guide (ordering part)
board: "Power Board"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Power Board v1.0.0-rc.1 (order files final7, 7 Dec 2026)"
revision: "1.6"
status: Preliminary
date: 2026-12-28
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, see the colophon)"]
reviewers: ["Sophia Papachristou, independent review (AI-assisted, see the colophon)"]
approver: Kyriakos Liarakos (project owner)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  What you need to order the Power Board from JLCPCB with assembly, which options to choose, which parts
  you fit by hand afterwards, and what to check when the boards arrive. Prices and stock change every day,
  so check them again on the order day.
keywords: [build guide, ordering, JLCPCB, PCBA, BOM, CPL, Gerber, Power Board, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-06, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Power Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-07, status: Preliminary, change: "Order files final7 (D28–D35 now C8598 B5819W SL, silkscreen labels re-laid out); options as specified: plugged vias, TG135, 5 of 5 assembled", by: Power Board design session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-07, status: Preliminary, change: "Fan mounting: four male-female standoffs into the wall thread (enclosure change); the female-female standoffs and rear screws are no longer needed", by: Power Board design session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-07, status: Preliminary, change: "Mounting text: five M2.5 screws plus the four fan standoffs (MH6 is held by a standoff stud)", by: Power Board design session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: Power board, PWR Power Board; files Power_Board_v1.0.0-rc.1_schematic_A3.pdf, power_board_v1.0.0-rc.1_20261206_final6.step, Power_board_v1.0.0-rc.1_STEP.zip); official titles; company name EcoFrames non-profit organisation; related documents at their current revisions. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-18, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README; STEP row: 18 positions in the model are not fitted; parts list as specified, with the 50 V part for C139 and C140, and a warning about an older list; prices left out; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order events, promises and the dates of orders, checks, reviews and approvals removed; related documents at their new revisions. Technical text change: warning about the over-voltage trip at the checks on arrival", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-PWR-DS, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-PWR-TP, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.9"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Order files {#sec-files}

Table: Files for the order (exported from EasyEDA Pro on 7 Dec 2026) {#tab-files}

| File | Content |
|---|---|
| `gerber_20261207_final7.zip` | Gerbers and drill files: 4 layers, outline 100 × 100 mm |
| `Inclusia_Power_Board_v1.0.0-rc.1_BOM.csv` | Bill of materials for JLC assembly, as specified: 110 lines, 421 parts (JLC matched 104 BOM items) |
| `cpl_20261207_final7.csv` | Pick-and-place: 439 positions (includes the 18 not-fitted parts and test pads, which the BOM leaves out) |
| `Inclusia_Power_Board_v1.0.0-rc.1_SCH.pdf` | Schematic, A3, for checking and repair |
| STEP model | `Inclusia_Power_Board_v1.0.0-rc.1_STEP.zip` (55.5 MB unzipped; holes not modelled), for the enclosure fit. final7 changes no copper, outline, hole or part footprint, so the final6 model still fits. The model also shows 18 positions that are not fitted on this version: 7 parts and the 11 test pads (@sec-dnp) |

> [!WARNING] **C139 and C140.** These two parts must be the 50 V type, LCSC C307331. Use only the parts list above.

final6 differs from the checked final5 set only by the via change (151 vias enlarged to 0.3 mm, one via added on port P8); its Gerber-derived netlist matches the schematic, and the BOM and CPL are identical to final5 (INC-PWR-AR).

final7 (7 Dec 2026) differs from final6 in two ways, with the copper unchanged (DRC 0, Gerber-derived netlist matches the schematic):

- The eight port clamps D28–D35 are now LCSC C8598 (B5819W SL, 40 V 1 A Schottky, SOD-123, the same part as D25) instead of C82544 (1N5819HW). JLC's placement data for C82544 put the diode the wrong way round, which would have shorted every 5 V port to ground; the C8598 data places it correctly.
- The silkscreen part labels were re-laid out: one pattern per port channel, one line per row, no label on a pad or under a part.

## JLCPCB options {#sec-options}

Table: Order options (from `pcb/export/jlc/ORDER_CHECKLIST_v2.md`) {#tab-options}

| Option | Choice | Why |
|---|---|---|
| Layers, thickness | 4 layers, 1.6 mm, stack-up JLC04161H-7628 | The design and its current calculations assume it |
| Copper | Outer 1 oz, inner 0.5 oz (the default) | Do not pay for 1 oz inner layers |
| Solder mask, silkscreen | Green, white | Economic assembly allows only green on 4-layer 1.6 mm boards |
| Surface finish | Lead-free HASL (decided) | Specified for v1.0.0-rc.1. ENIG is an optional order-time upgrade for the 0.45–0.5 mm pitch QFN packages, at the owner's choice |
| Vias | Plugged (JLC's free default for 4-layer boards; tented is not offered), 0.3 mm via class | All 993 vias have a 0.3 mm hole and are covered by solder mask in the Gerbers. No via sits in a pad |
| Mark on PCB | Remove mark | Nothing is printed for an order number |
| Base material | FR-4 TG135 (JLC default) | Specified for v1.0.0-rc.1 |
| Assembly | Economic, top side only | All parts are on the top side |
| Confirm parts placement | Yes | Check the rotations of the ICs and polarised parts in JLC's preview, especially the diodes D28–D35 (cathode bar to the port output) |

> [!NOTE] **Via size.** Since final6 every via has a 0.3 mm hole, matching the 0.3 mm via class of the quote. Check on the quote that no small-via surcharge appears.

## Parts and stock {#sec-stock}

- JLCPCB stock at the design stage (live JLC data): every line in stock and at least 4 times the need [C, PWR-CALC-006]. Check stock again on the order page.
- Thinnest stocks: TLC555IDR (C6987) 269; EMZS 470 µF 35 V (C2164331) 386; LM61460 (C2876600) 441; LM2936 (C2865829) 761; 4.7 µH 24 A inductor (C408521) 768; Micro-Fit 2-pin (C293740) 1417.
- 34 of the codes are JLC “Extended” parts, which add a loading fee per code.
- This note states no prices. Check the JLC quote on the order day for the parts, the board and the assembly fees.

## Not fitted on purpose {#sec-dnp}

C136, C148, D12, L3, R157, R163 and R63 are drawn but not fitted (spare damper, switch-node snubber, options). TP1–TP11 are bare test pads. The TLC555 (U8) is fitted; if the sync bench gate fails, it can be removed and the 12 V converter free-runs.

## Fitted by hand after assembly {#sec-handfit}

Table: Hand-fitted parts per board (from `HANDFIT_BOM_2026-10-26.md`) {#tab-handfit}

| Item | Qty | Part | Note |
|---|---|---|---|
| Fan | 1 | Noctua NF-A9x14 PWM, 92 mm, 12 V (Noctua or AliExpress) | On four standoffs, blowing onto the board; cable to the motherboard fan header |
| Standoff, male-female | 4 | M2.5, brass, 12 mm, 6 mm stud (LCSC C50377852) | All four fan corners (13.5, 96), (96, 96), (96, 13.5) and (13.5, 13.5): the stud goes through the board into the wall thread and clamps the board |
| Nylon washer | 3 | ID 3, OD 6, 0.8 mm (LCSC C242932) | Under the standoff bases except MH6, insulating them from the board |
| Brass washer | 1 | M2.5 flat, DIN 125-A (ID 2.7, OD 6, 0.5 mm); a 0.3 mm brass shim is optional to match the 0.8 mm nylon height (any supplier) | MH6 (96, 96) only: keeps the GND-to-chassis bond there, so all six plated holes bond |
| Fan screws | 4 | M2.5 × 16 pan head, ISO 7045, A2 stainless (hardware store) | Through the fan corners |
| Heat sink on U1 | 1 | 6.8 × 12 × 6 mm, 4 fins (LCSC C4660; replaces C5250879) | 12 mm side along board x, centre (64.35, 89.60); overhangs the low neighbours with a 0.3 mm gap; top 7.1 mm above the board |
| Heat sink on L2 | 2 | 11 × 7 × 5 mm, 4 fins (LCSC C4658) | Two side by side (11 × 14 mm), centre (64.10, 78.43); L2 is 5.8 mm tall, so only 5 mm sinks fit (top 11.1 mm, 1.7 mm under the fan frame) |
| Heat sink on U24 | 1 | 11 × 7 × 5 mm (LCSC C4658) | 11 mm side along x, centre (22.15, 12.05); keep it level; at least 0.3 mm from the L4 sink |
| Heat sink on L4 | 1 | 6.8 × 12 × 6 mm (LCSC C4660) | 12 mm side along x, centre (21.90, 20.00): 1 mm towards +y off the L4 centre, to clear the U24 sink |
| Heat sink on U7 | 1 | 6.8 × 12 × 6 mm (LCSC C4660) | 12 mm side along x (across the leads), centre (32.32, 91.40); epoxy only, the tab is GND |
| Thermal adhesive | 1 set | Electrically insulating two-part thermal epoxy, ≥ 1 W/mK, ≥ 150 °C (for example Arctic Alumina Thermal Adhesive) | For all six heat sinks; not a foil tape. Epoxy is permanent: reworking U1 needs its sink removed with heat |

One adhesive set is enough for several boards. The heat sinks add thermal margin; every part passes the thermal model without the extra sinks (INC-PWR-AR).

**Mounting in the box.** The board lies on the box's aluminium wall with a Henkel TGP 3500ULM gap pad (1.0 mm, compressed to 0.8 mm) over its whole back, with 6 mm cut-outs at every M2.5 hole, held by five metal M2.5 screws and the four fan standoffs; at MH6 (96, 96) the stud of a fan standoff takes the place of the screw. The gap pad and screws belong to the enclosure build; the thermal results depend on them (`thermal/REPORT_power_board_rc1_thermal_2026-12-06.md`).

MH6 = (96, 96) gets a brass washer under its fan standoff (owner decision), so all six plated mounting holes bond GND to the chassis. The washer choice makes no thermal difference (under 0.05 K) [E, PWR-SIM-011].

## Checks on arrival {#sec-arrival}

> [!WARNING] **Known limit of v1.0.0-rc.1.** The 5 V over-voltage trip does not act during the first 0.17 to 0.39 s after plug-in [C]. Unplugging the adapter clears a trip. If the 5 V converter has failed, plugging in again at 24 V can put more than 16 V on the 5 V bus for up to about 1.5 s [E]. After a trip (red light) do not plug the adapter in again: check the 5 V converter first. The next revision will let the trip act during the reset too.

1. Count the boards and compare the silkscreen “POWER BOARD v1.0.0-rc.1”.
2. Look at the polarity of the bank capacitors C24, C15, C45 (“+” on the chamfered side), the diodes and the ICs against the assembly drawing.
3. Look for solder bridges at U1 (0.25 mm pads), U24 and the eFuse row.
4. Continue with stage 0 of the test plan INC-PWR-TP before any power is applied.

## Colophon {-}

- **Document**: INC-PWR-BG revision 1.6, Preliminary.
- **Source**: `docs_oshwlab/src/INC-PWR-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Power Board v1.0.0-rc.1 - Build and Ordering Note* (INC-PWR-BG, revision 1.6). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements exist yet; values are calculated, simulated or from datasheets, as marked.
