<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub Audio IN Card v1.0.0-rc.1: attachment documents

For the OSHWLab project page “EcoFrames Inclusia Hub — One Screening for Everyone” and the EasyEDA Spark 2026 jury. Revision 1.6 issued on 17 Dec 2026 with the Inclusia
documentation standard INC-STD-DOC rev 0.1, from the order files as ordered on 14 Dec 2026 (Gerber zip SHA-256
`0da7a179d60acac6…`, unchanged since 13 Dec; `BOM_v3.csv`, `CPL_v3.csv`). Revision 1.0 (13 Dec 2026) was the first issue; revision 1.1 applied a second review round; revision 1.2 follows a parts change made before manufacture (decision IN-22): R206 is 10 kΩ instead of 100 kΩ, and D402/D432/D462 are BAT46W instead of B5819W, so that diode leakage cannot hold the converter in shutdown; revision 1.3 aligns the names with the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, IN_card, PCB1_1, project “Inclusia Audio IN card”), with no change to the ordered board; revision 1.4 completes the names and corrects the company name, with no technical change; revision 1.5 gives the source line with the full project name and web address; revision 1.6 changes the wording of the release to rc1. **Status: Preliminary. Manufacturing order submitted 2026-12-14; under development; no
measured values. Every number is calculated [C], estimated [E], from a datasheet or design document [D] or a target
[T]; what the sources do not settle is marked OPEN.**

The Audio IN Card brings live voices and line sound into the Inclusia Hub: three balanced XLR inputs with 48 V phantom
power and a relay-switched pad, one headset microphone input, and a TI TLV320ADC5140 converter that sends the four
inputs to the Hub's motherboard as TDM digital audio. The Hub uses them for audio description, interpretation and
assistive listening at accessible screenings.

**Complete source.** The complete design source is the board “Audio IN Card v1.0.0-rc.1” (schematic INC-AIN-SCH, PCB INC-AIN-PCB, part library) in
the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”,
https://oshwlab.com/info765/project_vvfmarmk, a copy of the as-ordered design. The order files in `order_files/` are the
manufacturing source.

> [!WARNING]
> **Safety notes for the Audio IN Card v1.0.0-rc.1.** The documents will get these in their next revision; until then these notes apply.
> - Fit or remove the card only with the box off and the power plug out.
> - Phantom power (about 47 V) can harm unbalanced line equipment and some ribbon microphones. Switch it on only for a microphone that needs it.
> - The phantom lights show the command, not the voltage. After phantom is switched off, the XLR pins need about 11 to 13 s to fall below 5 V (calculated): wait 15 s and measure before you touch them or plug in other equipment.
> - Before the first power-up, measure TP1005 (V51) to GND without power: about 509 kΩ. Above 550 kΩ, do not apply 12 V (feedback resistor R319 open).
> - TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. P48 can stay up for several seconds after power-off.

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_Audio_IN_Card_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| `order_files/` (Gerber, BOM, CPL as ordered; the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_Audio_IN_Card_v1.0.0-rc.1_GERBER.zip`, `_BOM.csv`, `_CPL.csv`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository; the editable EasyEDA project follows in a later update |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-AIN-PB_r1.6_EN.pdf` | 5 | Product brief: what the card does for an accessible screening, in plain language (start here) |
| `INC-AIN-DS_r1.6_EN.pdf` | 40 | Datasheet: features, block diagram, J101 slot pinout, input connectors, analogue input chain, phantom supply, power tree, TDM output, I²C and expander map, ID record, ratings, power budget, thermal, mechanical drawing, test pads, known limitations, abbreviations |
| `INC-AIN-AR_r1.6_EN.pdf` | 43 | Design analysis and verification report: power and in-rush, 12 V eFuse, phantom boost and regulator, phantom feed, CMRR, level and noise, input protection, back-powering, TDM timing, thermal, stress, schematic review, layout, Gerber, BOM/CPL and JLCPCB checks, assembly and reflow, open bench gates, evidence register (Annex A), capacitor voltage check (Annex B) |
| `INC-AIN-TP_r1.6_EN.pdf` | 42 | Bring-up and test plan: safety, equipment, stages from unpowered checks to audio performance and fault cases, every pass limit with its source, where to probe, blank measurement logs |
| `INC-AIN-BG_r1.6_EN.pdf` | 27 | Build and ordering note: order files with hashes, JLCPCB options as ordered with reasons, assembly requests, DNP list, reflow notes, checks on arrival, polarity table |
| `data/INC-AIN-AR_annexB_capacitor_voltage.csv` | – | Capacitor voltage check: every fitted capacitor, its net, worst-case voltage and margin |
| `data/INC-AIN_CPL_full_all_316_parts.csv` | – | Placement list of all 316 part positions, the 21 not-fitted parts included (test pads TP10xx, C308, C313, R317, R501, R601, R701), with a column that says which are in the BOM; use it to find a part whose designator is not printed on the board. Its rows for the 295 fitted parts are generated from `CPL_v3.csv`, so positions and rotations agree with the order (D402, D432 and D462 at 180°); not an upload file |
| `order_files/` | – | The files of the manufacturing order, as ordered: `Gerber_PCB1_IN_card.zip`, `BOM_v3.csv`, `CPL_v3.csv` (hashes in INC-AIN-BG). They are order records and keep the names they were ordered with |
| `schematic/Inclusia_Audio_IN_Card_v1.0.0-rc.1_SCH.pdf` | 12 | Full schematic, A3: front page, cover, and 10 sheets (01 slot interface to 10 mechanics), front page with block diagram, issued 20 Dec 2026 (sheets as issued 16 Dec 2026) from the renamed EasyEDA Pro design in the state that matches the order (R206 10 kΩ, D402/D432/D462 BAT46W, decision IN-22); it contains no scripts; 1,720,218 bytes, SHA-256 `2c5dceef69b492da6dad8662da64d2ba65bbccc2951bfe186346a2b5f79db72e`. Each sheet carries the title block of the naming standard (board “Audio IN Card v1.0.0-rc.1”, schematic INC-AIN-SCH, version v1.0.0-rc.1, Drawn “EcoFrames”, Company “EcoFrames non-profit organisation”, review date) and one note line with the printed silkscreen mark; the dates beside the title block are EasyEDA's automatic create and update dates. One difference from the order files: the relays K501, K601 and K701 still carry the “DNP” mark of an earlier plan in which they were to be fitted by hand (the order BOM and placement file include them, so JLCPCB fits them). **The order files win**. |
| `3d/Inclusia_Audio_IN_Card_v1.0.0-rc.1.step` | – | 3D model of the assembled board (STEP, 61 MB), exported from the same project on 13 Dec 2026; 314 of the 316 parts at the positions of the order placement file (the two ESD diodes D801 and D802 have no 3D model). It also contains the 21 parts that are not fitted (INC-AIN-BG DNP list). Kept here for completeness; not uploaded to the project page (61 MB, over the 50 MB attachment limit): use the zip below. |
| `3d/Inclusia_Audio_IN_Card_v1.0.0-rc.1_STEP.zip` | – | The same STEP model zipped (12 MB), for upload where 50 MB is the limit; the model file inside keeps its original export name |
| `src/*.md`, `src/make_outline_svg.py` | – | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-AIN-*_r1.6_EN.html` | – | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | – | Block diagram, outline drawing (generated from the outline Gerber and the placement file), test-pad map and bench set-up (SVG, real text) |
| `REVIEW_r1.1.md` | – | The second Gemini round on revision 1.0, with the BOM and the netlist: 38 points, each checked against the design files, and what changed for revision 1.1; the hardware inspector's checks of revisions 1.1 and 1.2, with the inspected and released file hashes of revision 1.2 |
| `REVIEW_r1.0.md` | – | The independent reviews of revision 1.0: 76 findings from two read-only reviews and 36 points from a second-model review, what changed for each, the design points it raised and the rc1 shared values |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

The documents carry no prices, order numbers, VAT number or address; the only personal name is the project lead's,
as in the other boards' documents. Third-party datasheets are cited by maker and part number and are not attached.

## Checks run

- veraPDF 1.30.3: all five revision 1.6 PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed),
  17 Dec 2026.
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of each diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the design files, the hardware inspector's reports or the part datasheets; the evidence
  IDs (AIN-REQ, AIN-DEC, AIN-CALC, AIN-PRE, AIN-REV, AIN-DSR, AIN-RFL, AIN-NET, AIN-LAY, AIN-GBR, AIN-INS, AIN-ORD,
  AIN-JLC, AIN-TST, AIN-FW) are listed in INC-AIN-AR Annex A. Where no source exists the text says OPEN.
- Independent review: two read-only reviews of the drafts on 13 Dec 2026 (76 findings; 65 accepted, 9 partly accepted, 2 not taken), all applied before release; see `REVIEW_r1.0.md`. No change to the design or the order came out of it. A second-model review (Gemini 4 Neon and Gemini 4 Carbon) of the fixed sources followed on the same day (36 points; 26 accepted, 9 partly accepted, 1 not taken); every point was checked against the design files before anything changed, and its outcomes are in the same file. Last, the hardware inspector (AI-assisted) checked the finished package against the order files on 13 Dec 2026: pass, no severity-1 finding, one severity-2 (header vs XLR pin numbers in INC-AIN-TP) and eleven severity-3 points, all fixed in revision 1.0 (see `REVIEW_r1.0.md`). A second Gemini round on 14 Dec 2026, this time with the BOM and the netlist, gave 38 points: 18 accepted, 6 partly accepted, 9 already covered, 5 not taken; they and the design decisions on them (IN-21) are applied in revision 1.1 (see `REVIEW_r1.1.md`). The main correction: the microphone load is about 2.2 kΩ, not 2.8 kΩ, because the pad divider stays connected in mic mode. The hardware inspector checked the revision 1.1 changes on 14 Dec 2026: pass after fixes, no severity-1 finding (see `REVIEW_r1.1.md`). The same check raised one board point, F6: the leakage of the B5819W gate diodes D402/D432/D462 could hold the converter in shutdown through the 100 kΩ pull-up R206. It led to the parts change IN-22 before manufacture (R206 10 kΩ, BAT46W diodes; INC-AIN-AR, converter shutdown line) and to revision 1.2, with `BOM_v3.csv` and `CPL_v3.csv` (D402/D432/D462 at 180° for JLCPCB's part model). The EasyEDA project was set to the order's part data and checked against the order files (BOM, placement, Gerber geometry, netlist): equal, apart from those three rotations. The hardware inspector checked revision 1.2 with the new schematic PDF, `CPL_v3.csv` and the order files on 14 Dec 2026: pass, no severity-1 or severity-2 finding; its six severity-3 points were applied, and the released files differ from the inspected ones only by these fixes (see `REVIEW_r1.1.md`). Revision 1.3 (15 Dec 2026) changes names only: the EasyEDA design was renamed to the Inclusia naming standard 2026-12-14 (text and names only) and checked against the order files again: BOM and placement file identical to the earlier export, Gerber geometry identical, netlist equal apart from its time stamp, apart from the three known rotations.
- Schematic PDF of 16 Dec 2026: 12 pages; the part designators and values on the 10 sheets are the same as in the schematic PDF of 15 Dec 2026; no JavaScript, open action or embedded file (SHA-256 `c0cb3d371ef5bd6d…`). STEP model SHA-256 `80029fa889a39d2d…` (unchanged; renamed only).
- Approval: the project lead approves each release before it is published; revision 1.2 was approved on 14 Dec 2026, revisions 1.3 and 1.4 on 15 Dec 2026, revision 1.5 on 16 Dec 2026; revision 1.6 was approved on 17 Dec 2026; the current revisions were reissued with the same numbers and new wording of the status and of open checks, approved on 18 Dec 2026.

## Rebuild

Paths are relative to the board folder.

```text
cd docs_oshwlab/src
set DOCBUILD_TMP=<a temporary folder>
py -3.12 <documentation-standard>/tools/docbuild.py INC-AIN-DS.md --out .. --keep-html
py -3 <documentation-standard>/tools/verapdf_check.py ../INC-AIN-DS_r1.6_EN.pdf ua1
py -3 <documentation-standard>/tools/verapdf_check.py ../INC-AIN-DS_r1.6_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. docbuild writes the HTML as a hidden `.INC-AIN-*_r1.6_EN.html` beside the source; rename it
without the dot. The outline drawing is rebuilt from the order files and two part-placement exports of the EasyEDA
project (`pcb_parts.json`, not attached here, and the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv`) with
`py -3 src/make_outline_svg.py <unzipped Gerber folder> CPL_v3.csv src/figures/board_outline.svg pcb_parts.json data/INC-AIN_CPL_full_all_316_parts.csv`.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
