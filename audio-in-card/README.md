<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub Audio IN Card v1.0.0-rc.1: attachment documents

For the OSHWLab project page “EcoFrames Inclusia Hub — One Screening for Everyone” and the EasyEDA Spark 2027 jury. Revision 1.7 is made with the Inclusia
documentation standard INC-STD-DOC rev 0.2, from the order files (Gerber zip SHA-256
`0da7a179d60acac6…`; `BOM_v3.csv`, `CPL_v3.csv`). Revision 1.0 was the first issue; revision 1.1 applied a second review round; revision 1.2 follows a parts change (decision IN-22): R206 is 10 kΩ instead of 100 kΩ, and D402/D432/D462 are BAT46W instead of B5819W, so that diode leakage cannot hold the converter in shutdown; revision 1.3 aligns the names with the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, IN_card, PCB1_1, project “Inclusia Audio IN card”), with no change to the board; revision 1.4 completes the names and corrects the company name, with no technical change; revision 1.5 gives the source line with the full project name and web address; revision 1.6 changes the wording of the release to rc1; revision 1.7 brings the new author block and statement on AI assistance and removes order, review and approval dates; as technical text changes it adds a box with the safety notes below and corrects the TP1007 warning (up to about 80 V), one file name, the inspector result for the v3 files and the remarks on the relay DNP mark. **Status: release candidate v1.0.0-rc.1.** Marks in the documents: calculated [C], estimated [E], from a datasheet or
design document [D], target [T]; OPEN where the sources do not settle it.

The Audio IN Card brings live voices and line sound into the Inclusia Hub: three balanced XLR inputs with 48 V phantom
power and a relay-switched pad, one headset microphone input, and a TI TLV320ADC5140 converter that sends the four
inputs to the Hub's motherboard as TDM digital audio. The Hub uses them for audio description, interpretation and
assistive listening at accessible screenings.

**Complete source.** The complete design source is the board “Audio IN Card v1.0.0-rc.1” (schematic INC-AIN-SCH, PCB INC-AIN-PCB, part library) in
the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”,
https://oshwlab.com/info765/project_vvfmarmk, a copy of the released design. The order files in `order_files/` are the
manufacturing source.

> [!WARNING]
> **Safety notes for the Audio IN Card v1.0.0-rc.1.**
> - Fit or remove the card only with the box off and the power plug out.
> - Phantom power (about 47 V) can harm unbalanced line equipment and some ribbon microphones. Switch it on only for a microphone that needs it.
> - The phantom lights show the command, not the voltage. After phantom is switched off, the XLR pins need about 11 to 13 s to fall below 5 V (calculated): wait 15 s and measure before you touch them or plug in other equipment.
> - Before the first power-up, measure TP1005 (V51) to GND without power: about 509 kΩ. Above 550 kΩ, do not apply 12 V (feedback resistor R319 open).
> - TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. P48 can stay up for several seconds after power-off.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

> **Safety note, before the first 12 V:** with all power off, also measure across R320 (top side, centre at x 2.75 mm, y 85.8 mm from the bottom-left corner, top view), black lead on the upper pad (GND, y 86.55 mm) and red lead on the lower pad (y 85.05 mm). It must read about 10 kΩ (9.5 to 10.5 kΩ); if it reads near 0 Ω or anything else outside this range, do not apply 12 V, because the 51 V supply could run without control. The TP1005 resistance check in the revision 1.7 documents is not enough: a reading near 509 kΩ does not prove that R319 is good. So, still with all power off, also feed TP1005 with +3.3 V (never above 3.5 V) through 1 kΩ and measure both voltages to GND: the voltage on the lower pad of R320 divided by the voltage at TP1005 must be 0.0187 to 0.0206 (about 65 mV at 3.3 V). Outside this range, do not apply 12 V. Remove the 3.3 V afterwards.

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_Audio_IN_Card_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| `order_files/` (Gerber, BOM, CPL; the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_Audio_IN_Card_v1.0.0-rc.1_GERBER.zip`, `_BOM.csv`, `_CPL.csv`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-AIN-PB_r1.7_EN.pdf` | 5 | Product brief: what the card does for an accessible screening, in plain language (start here) |
| `INC-AIN-DS_r1.7_EN.pdf` | 39 | Datasheet: features, block diagram, J101 slot pinout, input connectors, analogue input chain, phantom supply, power tree, TDM output, I²C and expander map, ID record, ratings, power budget, thermal, mechanical drawing, test pads, known limitations, abbreviations |
| `INC-AIN-AR_r1.7_EN.pdf` | 43 | Design analysis and verification report: power and in-rush, 12 V eFuse, phantom boost and regulator, phantom feed, CMRR, level and noise, input protection, back-powering, TDM timing, thermal, stress, schematic review, layout, Gerber, BOM/CPL and JLCPCB checks, assembly and reflow, open bench gates, evidence register (Annex A), capacitor voltage check (Annex B) |
| `INC-AIN-TP_r1.7_EN.pdf` | 42 | Bring-up and test plan: safety, equipment, stages from unpowered checks to audio performance and fault cases, every pass limit with its source, where to probe, blank measurement logs |
| `INC-AIN-BG_r1.7_EN.pdf` | 28 | Build and ordering note: order files with hashes, JLCPCB options with reasons, assembly requests, DNP list, reflow notes, checks on arrival, polarity table |
| `data/INC-AIN-AR_annexB_capacitor_voltage.csv` | – | Capacitor voltage check: every fitted capacitor, its net, worst-case voltage and margin |
| `data/INC-AIN_CPL_full_all_316_parts.csv` | – | Placement list of all 316 part positions, the 21 not-fitted parts included (test pads TP10xx, C308, C313, R317, R501, R601, R701), with a column that says which are in the BOM; use it to find a part whose designator is not printed on the board. Its rows for the 295 fitted parts are generated from `CPL_v3.csv`, so positions and rotations agree with the order (D402, D432 and D462 at 180°); not an upload file |
| `order_files/` | – | The order files with their original names: `Gerber_PCB1_IN_card.zip`, `BOM_v3.csv`, `CPL_v3.csv` (hashes in INC-AIN-BG) |
| `schematic/Inclusia_Audio_IN_Card_v1.0.0-rc.1_SCH.pdf` | 12 | Full schematic, A3: front page, cover, and 10 sheets (01 slot interface to 10 mechanics), front page with block diagram (sheet texts corrected, safety notes added and the front-page diagram corrected; circuit unchanged) from the renamed EasyEDA Pro design in the state that matches the order files (R206 10 kΩ, D402/D432/D462 BAT46W, decision IN-22); it contains no scripts; 1,714,261 bytes, SHA-256 `d7622dac3b4dbdae07e40ae72003c725e8d5d7a832d733fbba5e70b9becb0519`. Each sheet carries the title block of the naming standard (board “Audio IN Card v1.0.0-rc.1”, schematic INC-AIN-SCH, version v1.0.0-rc.1, Drawn “EcoFrames”, Company “EcoFrames non-profit organisation”, review date) and one note line with the printed silkscreen mark; the dates beside the title block are EasyEDA's automatic create and update dates. |
| `3d/Inclusia_Audio_IN_Card_v1.0.0-rc.1.step` | – | 3D model of the assembled board (STEP, 61 MB), exported from the same project; 314 of the 316 parts at the positions of the order placement file (the two ESD diodes D801 and D802 have no 3D model). It also contains the 21 parts that are not fitted (INC-AIN-BG DNP list). Kept here for completeness; not uploaded to the project page (61 MB, over the 50 MB attachment limit): use the zip below. |
| `3d/Inclusia_Audio_IN_Card_v1.0.0-rc.1_STEP.zip` | – | The same STEP model zipped (12 MB), for upload where 50 MB is the limit; the model file inside keeps its original export name |
| `src/*.md`, `src/make_outline_svg.py` | – | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-AIN-*_r1.7_EN.html` | – | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | – | Block diagram, outline drawing (generated from the outline Gerber and the placement file), test-pad map and bench set-up (SVG, real text) |
| `REVIEW_r1.1.md` | – | The second round of the second-model review (AI-assisted) on revision 1.0, with the BOM and the netlist: 38 points, each checked against the design files, and what changed for revision 1.1; the hardware inspector's checks of revisions 1.1 and 1.2, with the inspected and released file hashes of revision 1.2 |
| `REVIEW_r1.0.md` | – | The independent reviews of revision 1.0: 76 findings from two read-only reviews and 36 points from a second-model review (all AI-assisted), what changed for each, the design points it raised and the rc1 shared values |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

The documents carry no prices, order numbers, VAT number or address; the only personal names are the project owner's
and the reviewer's. Third-party datasheets are cited by maker and part number and are not attached.

## Checks run

- veraPDF 1.30.3: all five revision 1.7 PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed).
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of each diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the design files, the hardware inspector's reports or the part datasheets; the evidence
  IDs (AIN-REQ, AIN-DEC, AIN-CALC, AIN-PRE, AIN-REV, AIN-DSR, AIN-RFL, AIN-NET, AIN-LAY, AIN-GBR, AIN-INS, AIN-ORD,
  AIN-JLC, AIN-TST, AIN-FW) are listed in INC-AIN-AR Annex A. Where no source exists the text says OPEN.
- Independent review: Sophia Papachristou (AI-assisted, see the statement on AI assistance in `CONTRIBUTORS.md`).
- Checks behind the revisions: two read-only reviews of the drafts (AI-assisted; 76 findings; 65 accepted, 9 partly accepted, 2 not taken), all applied; no change to the design came out of them. A second-model review (AI-assisted) of the fixed sources followed (36 points; 26 accepted, 9 partly accepted, 1 not taken); every point was checked against the design files before anything changed. The hardware inspector (AI-assisted) checked the finished package against the order files: pass, no severity-1 finding, one severity-2 (header vs XLR pin numbers in INC-AIN-TP) and eleven severity-3 points, all fixed in revision 1.0 (see `REVIEW_r1.0.md`). A second round of the second-model review, this time with the BOM and the netlist, gave 38 points: 18 accepted, 6 partly accepted, 9 already covered, 5 not taken; they and the design decisions on them (IN-21) are applied in revision 1.1 (see `REVIEW_r1.1.md`). The main correction: the microphone load is about 2.2 kΩ, not 2.8 kΩ, because the pad divider stays connected in mic mode. The hardware inspector checked the revision 1.1 changes: pass after fixes, no severity-1 finding. The same check raised one board point, F6: the leakage of the B5819W gate diodes D402/D432/D462 could hold the converter in shutdown through the 100 kΩ pull-up R206. It led to the parts change IN-22 (R206 10 kΩ, BAT46W diodes; INC-AIN-AR, converter shutdown line) and to revision 1.2, with `BOM_v3.csv` and `CPL_v3.csv` (D402/D432/D462 at 180° for JLCPCB's part model). The EasyEDA project was set to the part data of the order files and checked against them (BOM, placement, Gerber geometry, netlist): equal, apart from those three rotations. The hardware inspector checked revision 1.2 with the schematic PDF, `CPL_v3.csv` and the order files: pass, no severity-1 or severity-2 finding; its six severity-3 points were applied (see `REVIEW_r1.1.md`). Revision 1.3 changes names only: the EasyEDA design was renamed (text and names only) and checked against the order files again: BOM and placement file identical to the earlier export, Gerber geometry identical, netlist equal apart from its time stamp, apart from the three known rotations.
- STEP model SHA-256 `80029fa889a39d2d…`.

## Rebuild

Paths are relative to the board folder.

```text
cd src
set DOCBUILD_TMP=<a temporary folder>
py -3.12 <documentation-standard>/tools/docbuild.py INC-AIN-DS.md --out .. --keep-html
py -3 <documentation-standard>/tools/verapdf_check.py ../INC-AIN-DS_r1.7_EN.pdf ua1
py -3 <documentation-standard>/tools/verapdf_check.py ../INC-AIN-DS_r1.7_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. docbuild writes the HTML as a hidden `.INC-AIN-*_r1.7_EN.html` beside the source; rename it
without the dot. The outline drawing is rebuilt from the order files and two part-placement exports of the EasyEDA
project (`pcb_parts.json`, not attached here, and the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv`) with
`py -3 src/make_outline_svg.py <unzipped Gerber folder> CPL_v3.csv src/figures/board_outline.svg pcb_parts.json data/INC-AIN_CPL_full_all_316_parts.csv`.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
