<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3): attachment documents

For the OSHWLab project page and the EasyEDA Spark 2026 jury. Built with the Inclusia documentation standard
INC-STD-DOC rev 0.1, from the order files of 13 Dec 2026 (Gerber zip SHA-256 `2075412589c3e0ee…`). Release
v1.0.0-rc.1. Revision 1.0 (13 Dec 2026) was the first issue; revision 1.1 (13 Dec 2026) applies an independent review
(`REVIEW_r1.0.md`); revision 1.2 (14 Dec 2026) applies two Gemini reviews and the boards inspector's recheck
(`REVIEW_r1.1.md`); revision 1.3 (14 Dec 2026) describes v1.0.0-rc.1 as ordered, with no change to the card, so R115/R145
stay 10 kΩ, with a bench check and a rework option; revision 1.4 (15 Dec 2026) aligns the names to the Inclusia
naming standard of 14 Dec 2026 (former names: P4 slot card Rev A, P4 slot card, P4 slot card PCB, Encoder S4 card,
INC-P4SC, P4_slot_card_STEP.zip); revision 1.5 (16 Dec 2026) gives the source line with the full project name and web
address and removes two corrected schematic notes from the errata list; revision 1.6 (17 Dec 2026)
changes the wording of the release to rc1; revision 1.7 (17 Dec 2026)
gives the widths of the DSI and USB pairs as the manufacturer adjusted them (production file checked on 17 Dec 2026). Each point was checked against the design files.
**Status: Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values. Every number is
calculated [C], estimated [E], from a datasheet or design document [D] or a target [T]; what the sources do not
settle is marked OPEN.**

The P4 Card is one board design with two uses in the Inclusia Hub. With two Waveshare ESP32-P4-Core-32MB
modules (fitted by hand) it is the encoder variant (slot S4), which compresses up to 16 of the Hub's audio streams to
Opus for listening on phones. With one module and the screen leads it is the screen variant (slot S3), which drives the
Hub's 8-inch DSI touch screen. Both variants use the same bare board and the same factory-fitted parts. The silkscreen “INCLUSIA P4 SLOT CARD / REV A
2026-12” on the ordered cards marks P4 Card v1.0.0-rc.1.

**Complete source.** The complete design source is the EasyEDA Pro / OSHWLab project
“EcoFrames Inclusia Hub — One Screening for Everyone”,
https://oshwlab.com/info765/project_vvfmarmk (schematic, PCB, part library). The order files in
`order_files/` are generated from it.

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_P4_Card_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| `order_files/` (Gerber, BOM, CPL as ordered; the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip`, `_BOM.csv`, `_CPL.csv`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository; the editable EasyEDA project follows in a later update |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-P4-PB_r1.7_EN.pdf` | 5 | Product brief: what the card does for an accessible screening, in plain language (start here) |
| `INC-P4-DS_r1.7_EN.pdf` | 34 | Datasheet: variants, features, block diagram, J501 slot pinout, USB-C and screen connectors, module pad use, test pads, ratings, power per variant, timing, thermal, mechanical drawing, firmware interface, compliance, known limitations, abbreviations |
| `INC-P4-AR_r1.7_EN.pdf` | 35 | Design analysis and verification report: requirements, calculations, simulations, pre-layout and layout checks with their results, findings and decisions, open bench gates, capacitor voltage annex |
| `INC-P4-TP_r1.7_EN.pdf` | 30 | Bring-up and test plan: stages from unpowered checks to the screen and encoder functions, module hand-fit checks, every pass limit with its source, blank measurement log |
| `INC-P4-BG_r1.7_EN.pdf` | 20 | Build and ordering note: order files with hashes, JLCPCB options with reasons, what the factory fits and what the builder fits, the two variants, ID memory programming, checks before power-up |
| `Inclusia_P4_Card_v1.0.0-rc.1_SCH.pdf` | 10 | Schematic: front page, cover, and 8 sheets (power, module 1, module 2, USB hub, slot, screen, reset, recovery mux), front page with block diagram, issued 20 Dec 2026 (sheets as issued 16 Dec 2026); it contains no scripts. 1,564,108 bytes, SHA-256 `a048833342f821d9482325d61cc38c539aaeec2d603dc7111e5ed95ab4872ddb`. Two power-sheet notes were corrected in this issue (M2 start time, 5 V supply rule). Its remaining text notes are listed in INC-P4-DS |
| `order_files/Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip` | – | Gerber and drill files, 817,738 bytes, SHA-256 `2075412589c3e0eee4e1b9fea9fc76d8a85d40d271f76259bd561ca5574df126` |
| `order_files/Inclusia_P4_Card_v1.0.0-rc.1_BOM.csv` | – | Bill of materials for JLCPCB assembly, 4,780 bytes, SHA-256 `36cd64828fc5cd07e66b9f2dd7a44e4fc6001512345016c40d99085196aa8dcd` (as ordered, 13 Dec 2026; R115 and R145 10 kΩ, as in the schematic PDF; 100 kΩ is a change for the next board version and a bench rework option, see INC-P4-DS) |
| `order_files/Inclusia_P4_Card_v1.0.0-rc.1_CPL.csv` | – | Placement file (tab-separated), 40,064 bytes, SHA-256 `d801bc7ce80e484d368f9334d5cee33b79b67c383cec66eece73495ac5c82f1f` |
| `data/INC-P4-AR_annexB_capacitor_voltage.csv` | – | Data annex of INC-P4-AR: working voltage against rating for every capacitor group |
| `src/*.md`, `src/make_outline_svg.py` | – | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/figures/` | – | Block diagram (SVG, real text) and outline drawing (SVG, real text, generated from the outline Gerber, the drill files and the placement file) |
| `REVIEW_r1.0.md` | – | The independent review of revision 1.0: every finding, and the outcome of each in revision 1.1 |
| `REVIEW_r1.1.md` | – | The Gemini reviews of revision 1.1 and the boards inspector's recheck: every point and its outcome in revisions 1.2 and 1.3 |
| `superseded_r1.3/` to `superseded_r1.6/` | – | The revision 1.3 to 1.6 PDFs with their sources (1.3 and 1.4 also with their schematic PDFs), kept for the record |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

The order files are published unchanged, as uploaded for the order (ordered as `Gerber_Encoder_6L_final.zip`, `BOM.csv`
and `CPL.csv`; only the public file names follow the naming standard); they were checked and carry no personal data.
The 3D model is published on the project page as `Inclusia_P4_Card_v1.0.0-rc.1_STEP.zip` (not in this folder): 3D model of the bare card: the two hand-fitted ESP32-P4 modules (U201, U301) and the screen FPC connector J603 are not modelled; the 8 parts marked not fitted (Q502, R517, C116, C146, R206–R208, JP501) appear in the model but are not fitted. The documents carry no prices, order numbers, VAT number or
address; the only personal name is the project lead's, as in the other Inclusia board documents.

## Checks run

- veraPDF 1.30.3, 18 Dec 2026: all five revision 1.7 documents pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a
  (153 rules, 0 failed).
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram
  and a text description of the outline drawing, table captions and header rows, document language en-GB, embedded
  Noto Sans.
- Every number was taken from the design files (requirements, calculations, simulations, PCB pad export, rc1 BOM
  and CPL, Gerber and drill files, order notes) or the part datasheets. Where the rc1 BOM, CPL and Gerber files
  differ from older notes, the rc1 files win. Where no source exists, the text says OPEN.
- Public-safe scan of the sources, the PDF text and the order files: no prices, order numbers, VAT number,
  addresses, phone numbers, e-mail addresses or local paths.
- Independent review of revision 1.0 (13 Dec 2026, `REVIEW_r1.0.md`): 34 findings and 7 board points. Each finding
  was checked against the netlist, copper export, BOM and design files before any change; no number was taken from
  the reviewer unchecked. Board points went to the design team; their decisions are recorded in INC-P4-AR.
- Gemini reviews of revision 1.1 (14 Dec 2026, `REVIEW_r1.1.md`), two models, rechecked by the boards inspector: one
  board point (R115/R145 100 kΩ) that is a change for the next board version, while v1.0.0-rc.1 is built as ordered with a bench check and a
  rework option; one Hub firmware rule, bench limits and documentation fixes.
- Approval: the project lead approves each release before it is published; revision 1.3 was approved on 14 Dec 2026;
  revision 1.4 of all five documents was approved on 15 Dec 2026 and revision 1.5 on 16 Dec 2026; revisions 1.6 and 1.7 were approved on 17 Dec 2026; the current revisions were reissued with the same numbers and new wording of the status and of open checks, approved on 18 Dec 2026.

## Rebuild

For the project team: `docbuild.py` and `verapdf_check.py` belong to the Inclusia documentation standard
(INC-STD-DOC), which is not part of this release. Paths are relative to this folder.

```text
cd src
set DOCBUILD_TMP=<a temporary folder>
python <documentation-standard>/tools/docbuild.py INC-P4-DS.md --out ..
python <documentation-standard>/tools/verapdf_check.py ../INC-P4-DS_r1.7_EN.pdf ua1
python <documentation-standard>/tools/verapdf_check.py ../INC-P4-DS_r1.7_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. The outline drawing is rebuilt from the order files with
`python src/make_outline_svg.py <unzipped order_files/Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip folder> order_files/Inclusia_P4_Card_v1.0.0-rc.1_CPL.csv src/figures/board_outline.svg`;
the placement file holds the two hand-fitted module sites (U201, U301), so no other export is needed.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT. The complete hardware source is the
EasyEDA Pro / OSHWLab project named above.
