<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub HALL Board v1.0.0-rc.1: attachment documents

For the OSHWLab project page and the EasyEDA Spark 2026 jury. First issued on 13 Dec 2026 with the Inclusia documentation
standard INC-STD-DOC rev 0.1, from the order files rev2b (package of 11 Dec 2026). Revision 1.1 (13 Dec 2026) applies
an independent review (`REVIEW_r1.1.md`); revision 1.2 (13 Dec 2026) applies the Google Gemini 4 Neon and Gemini 4
Carbon reviews (`REVIEW_r1.2.md`); revisions 1.3 (14 Dec 2026) and 1.4 (15 Dec 2026) align the names to the Inclusia
naming standard of 14 Dec 2026 (former names: HALL board, HALL Hall-control board, HALL mezzanine). Revision 1.3 also
corrects a few notes (listed in its revision history); revision 1.4 changes names only; revision 1.6 of DS, TP and BG (15 Dec 2026) aligns the Power Board 12 V limit with INC-PWR-TP (revision 1.5 of these three was withdrawn before release); revision 1.5 of PB and AR and revision 1.7 of DS, TP and BG (16 Dec 2026) give the source line with the full project name and web address; revision 1.6 of PB and AR and revision 1.8 of DS, TP and BG (17 Dec 2026) change the wording of the release to rc1; revision 1.7 of PB and AR and revision 1.9 of DS, TP and BG (17 Dec 2026) change the wording of a note on pictures of the board.
The silkscreen “INCLUSIA HUB HALL v1.0.0-rc.1” on the ordered boards marks HALL Board v1.0.0-rc.1. **Status: Preliminary. Ordered 2026-12-13; under development; no measured
values. Every number is calculated [C], estimated [E], from a datasheet or design document [D] or a target [T].**

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_HALL_Board_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| `order_files/` (Gerber, BOM, CPL as ordered; the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_HALL_Board_v1.0.0-rc.1_GERBER.zip`, `_BOM.csv`, `_CPL.csv`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository; the editable EasyEDA project follows in a later update |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-HALL-PB_r1.8_EN.pdf` | 6 | Product brief: what the board does for an accessible screening, in plain language (start here) |
| `INC-HALL-DS_r1.9_EN.pdf` | 26 | Datasheet: features, block diagram, J611 pin map with the mating J610 pins, connector pinouts, jumpers, ratings, USB-C and eFuse settings, ground domains, protections, thermal, mechanical drawing, I²C and expander map, known limitations, abbreviations |
| `INC-HALL-AR_r1.7_EN.pdf` | 19 | Design analysis and verification report: every file check with its result, USB-C analysis, stress, isolation, fit with the motherboard, assembly and reflow, review decisions, open bench gates, evidence register |
| `INC-HALL-TP_r1.9_EN.pdf` | 19 | Bring-up and test plan: safety, equipment, stages 0–8 with pass limits traced to their source, the USB-C start gate T-PD-DB, bench gates, blank measurement log |
| `INC-HALL-BG_r1.9_EN.pdf` | 14 | Build and ordering note: order files, JLCPCB options as ordered, assembly requests, parts to buy separately, checks on arrival, polarity table |
| `data/INC-HALL-AR_annexB_capacitor_voltage.csv` | — | Capacitor voltage check: every fitted capacitor, its net, worst-case voltage and margin |
| `REVIEW_r1.1.md` | — | The independent review of revision 1.0: every finding, whether it was accepted, and what changed |
| `REVIEW_r1.2.md` | — | The Gemini 4 Neon and Gemini 4 Carbon reviews of revision 1.1: every point, whether it was accepted, and what changed |
| `src/*.md`, `src/make_outline_svg.py` | — | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-HALL-*_EN.html` | — | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | — | Block diagram (SVG, real text) and outline drawing (SVG, real text, generated from the outline Gerber, NPTH drill file and CPL) |
| `superseded_r1.0/` to `superseded_r1.8/` | — | The older PDFs, revision 1.0 to 1.8 (HTML from 1.1, sources from 1.3; 1.4 also with the schematic PDF of 15 Dec 2026), kept for the record |
| `CONTRIBUTORS.md` | — | Contributors and the statement on AI assistance |
| `NOTICE` | — | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | — | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

Published with these documents: the schematic `Inclusia_HALL_Board_v1.0.0-rc.1_SCH.pdf` (4 pages: front page, cover and 2 sheets;
front page with block diagram, issued 20 Dec 2026 (sheets as issued 16 Dec 2026); 1,184,105 bytes, SHA-256 `44ae9cdf4a23b7c37c37ab52a9405c0a148e98464449c5ec632759698df9fbe4`;
its four stale text notes were corrected with revision 1.3) and the 3D model `Inclusia_HALL_Board_v1.0.0-rc.1_STEP.zip` (U605 has no 3D model and is
missing from it). The picture on the front page of the schematic shows the board from its design files. The documents carry no prices, order numbers, VAT
number or address; the only personal name is the project lead's, as in the Power Board documents.

## Checks run

- veraPDF 1.30.3: all five current PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed), 18 Dec 2026 (PB revision 1.8: 21 Dec 2026).
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the design files, the inspector's reports or the part datasheets; the evidence IDs
  (HALL-NET, HALL-CHK, HALL-CALC, HALL-DEC, HALL-LAY, HALL-SIM, HALL-REQ, HALL-REV) are listed in INC-HALL-AR Annex A.
  Where no source exists the text says OPEN.
- Independent review of revision 1.0 by a separate Claude session (13 Dec 2026): 49 findings (7 severity 1, 13
  severity 2, 29 severity 3) and 14 board points. Each finding was checked against the netlist, BOM/CPL, Gerber and
  drill files, the decision log and the datasheets before any change; no number was taken from the reviewer. The
  outcome of every finding is in `REVIEW_r1.1.md`. Board points went to the hardware inspector, not into the
  documents.
- Google Gemini 4 Neon and Google Gemini 4 Carbon (`models/gemini-4-neon`, `models/gemini-4-carbon`) reviewed the
  revision 1.1 sources independently on 13 Dec 2026, with the project lead's OK (both: "yes after fixes"). 40 points:
  23 accepted, 10 partly accepted, 3 not taken, 4 already covered (`REVIEW_r1.2.md`). Each point was checked against
  the design files; **no number and no part number was taken from a reviewer**. Board points went to the hardware
  inspector.
- Approval: the project lead approves each release before it is published; revision 1.4 of PB and AR and revision 1.6 of DS, TP and BG were approved on 15 Dec 2026; revision 1.5 of PB and AR and revision 1.7 of DS, TP and BG on 16 Dec 2026; revisions 1.6 and 1.7 of PB and AR and revisions 1.8 and 1.9 of DS, TP and BG were approved on 17 Dec 2026; the current revisions were reissued with the same numbers and new wording of the status and of open checks, approved on 18 Dec 2026; revision 1.8 of PB, with one word of its revision history changed, was approved on 21 Dec 2026.

## Rebuild

Paths are relative to the design repository root (`box/`).

```text
cd motherboard/layout/pcb/hall_live/docs_oshwlab/src
set DOCBUILD_TMP=<a temporary folder>
python ../../../../../../documentation-standard/tools/docbuild.py INC-HALL-DS.md --out .. --keep-html
python ../../../../../../documentation-standard/tools/verapdf_check.py ../INC-HALL-DS_r1.9_EN.pdf ua1
python ../../../../../../documentation-standard/tools/verapdf_check.py ../INC-HALL-DS_r1.9_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. docbuild writes the HTML as a hidden `.INC-HALL-*.html` beside the source; rename it
without the dot. The outline drawing is rebuilt from the order files with
`python src/make_outline_svg.py <unzipped HALL_gerber.zip folder> HALL_CPL_JLC.csv src/figures/board_outline.svg`.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
