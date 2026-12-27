<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub S31 Card v1.0.0-rc.1: attachment documents

For the OSHWLab project page and the EasyEDA Spark 2026 jury. Built with the Inclusia documentation standard
INC-STD-DOC rev 0.1, from the order files of 12 Dec 2026 (Gerber zip SHA-256 `f439533291e6e4d1…`). Revision 1.0
(13 Dec 2026) was the first issue; revision 1.1 (13 Dec 2026) applies an independent review (`REVIEW_r1.0.md`); revision 1.2 (13 Dec 2026) applies two
Gemini reviews, each point checked against the design files (`REVIEW_r1.2.md`); revision 1.3 (15 Dec 2026) aligns the names to the
Inclusia naming standard of 14 Dec 2026 (former names: S31 card Rev A, rev A2, INC-S31C), and revision 1.4 (15 Dec 2026) completes that and corrects the company name, with no technical change;
revision 1.5 (16 Dec 2026) gives the source line with the full project name and web address;
revision 1.6 (17 Dec 2026) changes the wording of the release to rc1.
The silkscreen “INCLUSIA S31 CARD / REV A 2026-12” marks S31 Card v1.0.0-rc.1.
**Status: release candidate v1.0.0-rc.1.** Marks in the documents: calculated [C], estimated [E], from a datasheet or
design document [D], target [T]; OPEN where the sources do not
settle it.

The S31 Card is the radio card of the Inclusia Hub: two 2.4 GHz modules (the Inclusia S31 module or the Espressif
ESP32-S31-WROOM-3U, fitted by hand) that send the Hub's audio channels as Bluetooth LE Audio broadcasts.

**Complete source.** The complete design source is the EasyEDA Pro / OSHWLab project
“EcoFrames Inclusia Hub — One Screening for Everyone”,
https://oshwlab.com/info765/project_vvfmarmk (schematic, PCB, part library). The order files in
`order_files/` are generated from it.

> [!WARNING]
> **Safety notes for the S31 Card v1.0.0-rc.1.** The documents will get these in their next revision; until then these notes apply.
> - Fit or remove the card only with the box off and the power plug out.
> - At the first power-up on the bench, use a current-limited 5 V supply: 100 mA without modules, 0.35 A with modules. The card has no fuse.
> - Never write module eFuses on this card (its rail is 3.35 V; the limit for eFuse writing is 3.3 V), and never burn EFUSE_JTAG_SEL_ENABLE.
> - Never transmit without an antenna or a 50 Ω load on each module, and not with an Inclusia S31 module before the firmware has its transmit-power ceiling: either can damage the module.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_S31_Card_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| `order_files/` (Gerber, BOM, CPL; the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_S31_Card_v1.0.0-rc.1_GERBER.zip`, `_BOM.csv`, `_CPL.csv`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository; the editable EasyEDA project follows in a later update |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-S31-PB_r1.6_EN.pdf` | 5 | Product brief: what the card does for an accessible screening, in plain language (start here) |
| `INC-S31-DS_r1.6_EN.pdf` | 28 | Datasheet: features, block diagram, module compatibility, J101 slot pinout with signal directions, USB-C, module pad use, test pads, ratings, power, RF and antenna path, thermal, mechanical drawing, firmware interface, compliance, known limitations, abbreviations |
| `INC-S31-AR_r1.6_EN.pdf` | 23 | Design analysis and verification report: every file check with its result, independent review results, open bench gates, capacitor voltage annex |
| `INC-S31-TP_r1.6_EN.pdf` | 22 | Bring-up and test plan: stages from unpowered checks to RF, module hand-fit checks, every pass limit with its source, blank measurement log |
| `INC-S31-BG_r1.6_EN.pdf` | 17 | Build and ordering note: order files with hashes, JLCPCB options with reasons, DNP list, stencil and reflow profile for the two modules, checks on arrival, first programming, installation with the antenna mapping, polarity table of the 30 polarised parts |
| `Inclusia_S31_Card_v1.0.0-rc.1_SCH.pdf` | 7 | Schematic: front page, cover, and 5 sheets (slot, power, module 1, module 2, USB), front page with block diagram, issued 27 Dec 2026 (sheet texts corrected, safety notes added and the front-page diagram corrected; circuit unchanged); it contains no scripts. 1,478,796 bytes, SHA-256 `49fe9eeb76a5ed6ac7a5e61c9427279b78ed78556b1431cc66192fab1337b660`. The schematic text errata of INC-S31-DS, limitation 19 (module symbol text and internal references), are corrected in this schematic |
| `order_files/S31_card_Gerber.zip` (original name) | – | Gerber and drill files, 541,964 bytes, SHA-256 `f439533291e6e4d1aac99c201543fab60f8bcd01b852a0fa62c9c39226d65508` |
| `order_files/S31_card_BOM.csv` (original name) | – | Bill of materials for JLCPCB assembly, 3,114 bytes, SHA-256 `359f447d80b1f8f5657b43d86d71d2966e6b732b6f953f93b726130f30d1f539` |
| `order_files/S31_card_CPL.csv` (original name) | – | Placement file (tab-separated), 24,571 bytes, SHA-256 `be1db243d6b56c43590b1f872cf8ed0915af38ab9d82428d36bca237a9e8b827` |
| `order_files/S31_card_netlist_PADS.txt` (original name) | – | Netlist (PADS format), 9,217 bytes, SHA-256 `9dc941847d327f842fe206f1490bfc27225b7ed5be17498afc54c258b0534ca8` |
| `REVIEW_r1.0.md` | – | The independent review of revision 1.0: every finding; the outcome of each is in the revision 1.1 change notes |
| `REVIEW_r1.2.md` | – | The two Gemini reviews of revision 1.1: every point, its outcome and the source it was checked against |
| `data/INC-S31-AR_annexB_capacitor_voltage.csv` | – | Data annex of INC-S31-AR |
| `src/*.md`, `src/make_outline_svg.py` | – | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-S31-*_r1.6_EN.html` | – | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | – | Block diagram (SVG, real text) and outline drawing (SVG, real text, generated from the outline Gerber, the drill files and the placement files) |
| `superseded_r1.0/` to `superseded_r1.5/` | – | The revision 1.0 to 1.5 PDFs and HTML (1.2 to 1.5 also with their sources; 1.3 also with the schematic PDFs of 13 Dec 2026, 1.4 with the schematic PDF of 15 Dec 2026), kept for the record |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

The order files are published unchanged, as uploaded for the order; they were checked and carry no personal data.
A STEP model of the card (`Inclusia_S31_Card_v1.0.0-rc.1_STEP.zip`; the radio modules U301/U401 are fitted after assembly and not shown) and
labelled pictures accompany this set on the project page. The documents carry no prices, order numbers, VAT
number or address; the only personal name is the project lead's, as in the other Inclusia board documents.

## Checks run

- veraPDF 1.30.3, 18 Dec 2026: all five revision 1.6 documents pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a
  (153 rules, 0 failed).
- Name scan of revision 1.4, 15 Dec 2026: the PDF text of all five documents carries none of the former names,
  apart from the revision-history line that lists them and the order files cited by their original names.
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram
  and a text description of the outline drawing, table captions and header rows, document language en-GB, embedded
  Noto Sans.
- Every number was taken from the design files (requirements, calculations, netlist, rc1 BOM and CPL, Gerber and
  drill files, order notes), the independent design-review records or the part datasheets. Where the rc1 BOM and
  CPL differ from older notes, the BOM and CPL win. Where no source exists, the text says OPEN.
- Independent review of revision 1.0 (13 Dec 2026, `REVIEW_r1.0.md`): each finding was checked against the netlist,
  BOM and design files before any change; no number was taken from the reviewer. Board points went to the design
  team, not into the documents.
- Gemini 4 Neon and Gemini 4 Carbon reviews of revision 1.1 (13 Dec 2026, `REVIEW_r1.2.md`): same method; board
  points were also checked by the hardware inspector (keep the v1.0.0-rc.1 order; new points are bench items and items for the next board version).
- Public-safe scan of the sources, the PDF text and the order files: no prices, order numbers, VAT number,
  addresses, phone numbers, e-mail addresses or local paths.
- Approval: the project lead approves each release before it is published; revision 1.4 was approved on 15 Dec 2026 and revision 1.5 on 16 Dec 2026; revision 1.6 was approved on 17 Dec 2026; the current revisions were reissued with the same numbers and new wording of the status and of open checks, approved on 18 Dec 2026.

## Rebuild

For the project team: `docbuild.py` and `verapdf_check.py` belong to the Inclusia documentation standard
(INC-STD-DOC), which is not part of this release. Paths are relative to this folder.

```text
cd src
set DOCBUILD_TMP=<a temporary folder>
python <documentation-standard>/tools/docbuild.py INC-S31-DS.md --out .. --keep-html
python <documentation-standard>/tools/verapdf_check.py ../INC-S31-DS_r1.6_EN.pdf ua1
python <documentation-standard>/tools/verapdf_check.py ../INC-S31-DS_r1.6_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. docbuild writes the HTML as a hidden `.INC-S31-*.html` beside the source; rename it
without the dot. The outline drawing is rebuilt from the order files with
`python src/make_outline_svg.py <unzipped order_files/S31_card_Gerber.zip folder> order_files/S31_card_CPL.csv src/figures/board_outline.svg <full placement export>`;
the full placement export supplies the two hand-fitted module positions, which are not in the order CPL. That
export is not published.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT. The complete hardware source is the
EasyEDA Pro / OSHWLab project named above.
