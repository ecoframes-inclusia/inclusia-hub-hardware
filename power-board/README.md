<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub Power Board v1.0.0-rc.1: attachment documents

For the OSHWLab project page and the EasyEDA Spark 2026 jury. First issued on 6 Dec 2026, revision 1.1 on 7 Dec 2026 (order files final7: D28–D35 now B5819W SL C8598, silkscreen labels re-laid out, assembly ordered for all 5 boards; the r1.0 files are in `superseded_r1.0/`), with the Inclusia documentation
standard INC-STD-DOC rev 0.1. **Status: Preliminary. The board is under development: every number is calculated [C],
simulated or estimated [E], from a datasheet [D] or a target [T]. There are no measured values.**

BG revision 1.2 (7 Dec 2026, evening): fan mounting changed with the enclosure — four male-female standoffs into the wall thread; the female-female standoffs and rear screws are dropped. BG r1.1 is in `superseded_r1.1/`. BG revision 1.3 (same evening): mounting text corrected to five M2.5 screws plus the four fan standoffs; r1.2 is in `superseded_r1.2/`. TP revision 1.2 (same evening): gates G-P1OV and G-PEAKS added; TP r1.1 is in `superseded_r1.1/`.
DS and TP revision 1.3 (10 Dec 2026): inspector findings P-05/P-06: adapter at most 5 A per input (LPS), and a Stage 0 buzz-out of the J1/J2 input cables. The r1.2 PDFs are in `superseded_r1.2/`.

AR and DS revision 1.2 (9 Dec 2026): thermal cross-check and heat-sink figures updated to the thermal report rev 1.1 (box CFD vents corrected for entry loss, enclosure Rev N as drawn): U1 design case 75.3 °C (71.0–94.7), five-sink set 75.3 → 73.7 °C; every part still ≥ 31 K below its rating, verdicts unchanged. AR/DS r1.1 are in `superseded_r1.1/`.

Naming revision (15 Dec 2026): PB revision 1.2, AR revision 1.3, DS and BG revision 1.4 and TP revision 1.5 align the names to the Inclusia naming standard of 14 Dec 2026 and its notice of 15 Dec 2026 (former names: Power board, PWR Power Board; files `Power_Board_v1.0.0-rc.1_schematic_A3.pdf`, `power_board_v1.0.0-rc.1_20261206_final6.step`, `Power_board_v1.0.0-rc.1_STEP.zip`). They change names, titles and the company name only. TP revision 1.5 is also the first PDF that contains the source text of TP revision 1.4 (11 Dec 2026: C139/C140 checks before any input above 12 V), which had no PDF before. Later the same day: DS revision 1.5 corrects the I²C pull-ups on the motherboard from 2.2 kΩ to 1.3 kΩ, and TP revision 1.7 changes stage 0 step 0 from a rework to a parts check on delivery: the parts list of the order shows the 50 V parts for C139 and C140 (checked on 15 Dec 2026), and both parts are replaced if the final parts list does not show them. TP revision 1.6 was withdrawn before release.

Revision of 17 Dec 2026: PB 1.3, AR 1.4, BG 1.5, DS 1.6 and TP 1.8 give the source line with the full project name and web address. DS 1.6 also corrects the port table (P4 supplies slot S3 with the P4 Card, screen variant; P7 supplies the 8-inch screen panel); DS 1.6 and BG 1.5 state that the 3D model also shows 18 positions that are not fitted; DS 1.6 and PB 1.3 have new pictures of the board as the factory delivers it; BG 1.5 and DS 1.6 name the parts list as ordered, with the 50 V part for C139 and C140. Earlier revisions are in the `superseded_r1.x/` folders.

> [!WARNING]
> **Known limit of v1.0.0-rc.1:** the 5 V over-voltage trip does not act during the first 0.17 to 0.39 s after plug-in
> (calculated). Unplugging the adapter clears a trip. If the 5 V converter has failed, plugging in again at 24 V can put more than
> 16 V on the 5 V bus for up to about 1.5 s (estimate). **After a trip (red light) do not plug the adapter in again: check the 5 V
> converter first.** The next revision will let the trip act during the reset too.

**Where the documents are out of date:** port P8 supplies card slot S6, not a USB-A port as the documents and the schematic of 20 December 2026 say. The power-on reset takes 0.17 to 0.39 s
in all (calculated); the documents give only one part of it, 42 to 120 ms. The schematic of 27 December 2026 in this folder is right.

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_Power_Board_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| the order files `gerber_20261207_final7.zip`, `cpl_20261207_final7.csv` and the parts list as ordered (the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_Power_Board_v1.0.0-rc.1_GERBER.zip`, `_BOM.csv`, `_CPL.csv`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository; the editable EasyEDA project follows in a later update |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-PWR-PB_r1.3_EN.pdf` | 7 | Product brief: what the board does for an accessible screening, in plain language (start here) |
| `INC-PWR-DS_r1.6_EN.pdf` | 22 | Datasheet: features, block diagram, J1–J4 pinout, test pads, ratings, port limits, protections, thermal, mechanical, I²C map, known limitations |
| `INC-PWR-AR_r1.4_EN.pdf` | 20 | Design analysis and verification report: every file check and simulation with its result, worst-case windows, stress table, fault behaviour, review decisions, open bench gates, evidence register |
| `INC-PWR-TP_r1.8_EN.pdf` | 20 | Bring-up and test plan: safety, equipment, stages 0–9 with pass limits traced to their source, 13 bench gates, 5 review checks, blank measurement log |
| `INC-PWR-BG_r1.5_EN.pdf` | 11 | Build and ordering note: order files, JLCPCB options, stock check, hand-fitted parts (fan, six heat sinks), checks on arrival |
| `data/INC-PWR-AR_annexB_design_rule_checks.csv` | — | All 305 automated design-rule checks (value, limits, result) from `schematic/test_results.json` |
| `src/*.md` | — | Markdown sources of the five documents |
| `src/INC-PWR-PB_r1.3_EN.html`, `src/INC-PWR-DS_r1.6_EN.html`, `src/INC-PWR-AR_r1.4_EN.html`, `src/INC-PWR-TP_r1.8_EN.html`, `src/INC-PWR-BG_r1.5_EN.html` | — | HTML versions (open in a browser from `src/`, so the figures load) |
| `Inclusia_Power_Board_v1.0.0-rc.1_SCH.pdf` | 15 | Schematic: front page, overview, and 13 sheets (power inputs, converters, ride-through, ports P1–P9, standby, button logic, hub link, notes), front page with block diagram, issued 27 Dec 2026 (notes for reviewers added on 24 Dec 2026; circuit unchanged) with the standard title block; it contains no scripts. 1,712,672 bytes, SHA-256 `acc26099909fffae51c4ab9c8423e09d5b751a6e48b4f6c1702ab4d5760d0221` |
| `3d/Inclusia_Power_Board_v1.0.0-rc.1_STEP.zip` | — | 3D model of the board (STEP, zipped; export of final6, 55.5 MB unzipped; holes not modelled; renamed only) |
| `src/figures/` | — | Block diagram (SVG, real text) and two pictures of the board as the factory delivers it (JPEG, shown from its order files of December 2026, not-fitted parts left out) |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

## Checks run

- veraPDF 1.30.3, 18 Dec 2026: all five current PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed).
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was checked against the design files; the evidence IDs (PWR-CALC, PWR-SIM, PWR-CHK, PWR-REV) are listed
  in INC-PWR-AR Annex A.
- Google Gemini 4 Neon (`models/gemini-4-neon`) reviewed the outline and the full drafts twice. Its points were
  checked against the sources; no number was taken from it. Google Gemini 4 Carbon (`models/gemini-4-carbon`) gave an
  independent second opinion on the last drafts (verdict: ready after fixes); its documentation points were checked and
  applied, and its board points went to the Power Board design session.
- Approval: the project lead approves each release before it is published; PB revision 1.2, AR revision 1.3, BG revision 1.4, DS revision 1.5 and TP revision 1.7 were approved on 15 Dec 2026; PB 1.3, AR 1.4, BG 1.5, DS 1.6 and TP 1.8 were approved on 17 Dec 2026; the current revisions were reissued with the same numbers and new wording of the status and of open checks, approved on 18 Dec 2026.

## Rebuild

Run the commands in `src/`. `docbuild.py` and `verapdf_check.py` are tools of the Inclusia documentation standard.

```text
set DOCBUILD_TMP=<a temporary folder>
python docbuild.py INC-PWR-DS.md --out .. --keep-html
python verapdf_check.py ../INC-PWR-DS_r1.6_EN.pdf ua1
python verapdf_check.py ../INC-PWR-DS_r1.6_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
