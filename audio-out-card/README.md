<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub Audio OUT Card v1.0.0-rc.1: attachment documents

For the OSHWLab project page “EcoFrames Inclusia Hub — One Screening for Everyone” and the EasyEDA Spark 2026 jury. Revision 1.4 issued on 17 Dec 2026 with the
Inclusia documentation standard INC-STD-DOC rev 0.1, from the order files as ordered on 14 Dec 2026 (Gerber zip SHA-256
`e23468e6fc848c3b…`). **Status: Preliminary. Manufacturing order submitted 2026-12-14; under development; no measured
values. Every number is calculated [C], estimated [E], from a datasheet or design document [D] or a target [T]; what
the sources do not settle is marked OPEN.** The manufacturer's review of the order was still running when this
revision was ordered; if it changes a part, the documents get a new revision. Revisions 1.1 and 1.2 change names only (Inclusia
naming standard of 14 Dec 2026; 1.2 also the company name); revision 1.3 gives the source line with the full project name and web address; revision 1.4 changes the wording of the release to rc1; no design, value or order change. The silkscreen
“INCLUSIA AUDIO OUT CARD / REV A 2026-12” on the ordered cards marks Audio OUT Card v1.0.0-rc.1.

The Audio OUT Card v1.0.0-rc.1 takes eight channels of digital audio from the Inclusia Hub's motherboard (TDM) and turns them into
eight balanced analogue line outputs on XLR sockets on the back panel, for amplifiers, hearing-loop drivers,
assistive-listening transmitters or a mixing desk, plus an operator headphone output. The outputs stay muted by
hardware until the Hub unmutes them, and mute again when the 12 V supply is missing. The Hub uses them to deliver film
sound, audio description and interpretation at accessible screenings.

**Complete source.** The complete design source is the board “Audio OUT Card v1.0.0-rc.1” (schematic INC-AOUT-SCH,
PCB INC-AOUT-PCB, part library) in the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”,
https://oshwlab.com/info765/project_vvfmarmk. The order files in `order_files/` are the manufacturing source.

> [!WARNING]
> **Safety notes for the Audio OUT Card v1.0.0-rc.1.** The documents will get these in their next revision; until then these notes apply.
> - Fit or remove the card only with the box off and the power plug out.
> - Take the headset off before the box is switched on or off: at power-off a step of up to about 5.4 V (calculated) can reach the headphones even when they are muted (to be measured).
> - XLR outputs 7 and 8 and the headphones share one digital level: raising one raises the other, and muting XLR 7 and 8 does not mute the headset.
> - Never feed phantom power into the outputs: that the card survives it, powered or not, is not proven yet.

## Where the files are in this repository

This README describes the full file set of the board. In this repository the files are arranged like this:

| In the table below | In this repository |
|---|---|
| the five `INC-*` documents (PDF) | `docs/` |
| the schematic `Inclusia_Audio_OUT_Card_v1.0.0-rc.1_SCH.pdf` | `schematic/` |
| `order_files/` (Gerber, BOM, CPL as ordered; the file names are shortened to the naming standard) | `manufacturing/` (`Inclusia_Audio_OUT_Card_v1.0.0-rc.1_GERBER.zip`, `_BOM.xlsx`, `_CPL.xlsx`) |
| the 3D model (STEP, zipped) | `3d/` |
| `CONTRIBUTORS.md`, `NOTICE`, `LICENSE` | this folder |
| `src/`, `data/` | `src/`, `data/` (same revision as the PDFs) |
| `REVIEW_*.md`, `superseded_*/` | not in this repository; the editable EasyEDA project follows in a later update |

The project is under development; all files are release candidate v1.0.0-rc.1.

## Files

| File | Pages | What it is for |
|---|---|---|
| `INC-AOUT-PB_r1.4_EN.pdf` | 5 | Product brief: what the card does for an accessible screening, in plain language (start here) |
| `INC-AOUT-DS_r1.4_EN.pdf` | 40 | Datasheet: features, block diagram, J101 slot pinout, output connectors, DAC and analogue output chain, muting, power tree, TDM input, I²C and expander map, ID record, ratings, power budget, thermal, mechanical drawing, test pads, known limitations, abbreviations |
| `INC-AOUT-AR_r1.4_EN.pdf` | 44 | Design analysis and verification report: power and in-rush, regulators and 12 V supervisor, TDM timing, output stage, levels and noise, protection, photorelay mute, headphone amplifier, thermal, stress, schematic review, layout, Gerber, BOM/CPL and JLCPCB checks, assembly and reflow, open bench gates, evidence register (Annex A), capacitor voltage check (Annex B) |
| `INC-AOUT-TP_r1.4_EN.pdf` | 44 | Bring-up and test plan: safety, equipment, stages from unpowered checks to audio performance and fault cases, every pass limit with its source, where to probe, blank measurement logs |
| `INC-AOUT-BG_r1.4_EN.pdf` | 24 | Build and ordering note: order files with hashes, JLCPCB options as ordered with reasons, assembly requests, DNP list, reflow notes, checks on arrival, polarity table |
| `data/INC-AOUT-AR_annexB_capacitor_voltage.csv` | – | Capacitor voltage check: every fitted capacitor, its net, worst-case voltage and margin |
| `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` | – | Placement list of all 434 part positions, the 12 not-fitted ones included (R102 and the test pads TP1501, TP1505–TP1514); use it to find a part whose designator is not printed on the board. Its “Device” column still names the earlier resistor parts for R1202, R1206, R1211 and R1212; the value columns and the BOM are correct |
| `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf` | – | Assembly drawing with every designator, for the parts whose designator does not fit on the silkscreen |
| `order_files/` | – | `apO9e_gerber__Gerber_PCB1_2026-12-14.zip`, `apO9c_bom__Export_BOM.xlsx`, `apO9e_CPL.xlsx`: the files of the manufacturing order (hashes in INC-AOUT-BG) |
| `schematic/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_SCH.pdf` | 17 | Full schematic INC-AOUT-SCH: front page, cover, and 15 sheets (01 slot interface onwards), front page with block diagram, issued 20 Dec 2026 (sheets as issued 16 Dec 2026) from the EasyEDA Pro project; 1,920,972 bytes, SHA-256 `ef5f85445f90dc0774663892ba03e34df6a61be13663a880134d1a3b34c4579f`; the board files exported from the same project on 15 Dec 2026 match the order files (Gerber, netlist, placement and BOM compared). Each sheet has the standard title block and a name line; outdated sheet notes were corrected: headphone gain −0.513 and the CS2100 note (in the PDF of 15 Dec 2026); DAC analogue supply 5.04 V, its formula with VFB 1.185 V, and +15.4 dBu at 0 dBFS (in this PDF). The PDF contains no scripts. Some notes on the sheets still name internal design files (for example a calculation script) that are not part of this release; the documents here replace them. Sheet notes keep the maker's term “PhotoMOS” for the TLP172AM photorelays |
| `3d/Inclusia_Audio_OUT_Card_v1.0.0-rc.1.step` | – | 3D model of the assembled board (STEP, 48 MB), exported from the same project on 14 Dec 2026, with the rc1 silkscreen; kept for completeness, use the zip below for upload. Notes: U202 (TPS7A4901, HVSSOP-8) has no 3D model; R102 and the eight Keystone-land test pads are drawn although they are not fitted (TP1509–TP1511 have no model); the board solid is 1.787 mm thick because copper and mask are included (the order is 1.6 mm nominal) |
| `3d/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_STEP.zip` | – | The same STEP model zipped (9.4 MB) |
| `src/*.md`, `src/make_outline_svg.py` | – | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-AOUT-*_r1.4_EN.html` | – | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | – | Block diagram, outline drawing (generated from the outline Gerber and the placement file), output-leg and mute-gating diagrams, test-pad map, bench set-up, product overview (SVG, real text) |
| `REVIEW_r1.0.md` | – | The independent reviews of revision 1.0 and what changed for each finding |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

The documents carry no prices, order numbers, VAT number or address; the only personal name is the project lead's,
as in the other boards' documents. Third-party datasheets are cited by maker and part number and are not attached.

## Checks run

- veraPDF 1.30.3: all five revision 1.4 PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed),
  17 Dec 2026.
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of each diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the design files, the hardware inspector's reports or the part datasheets; the evidence
  IDs (AOUT-REQ, -DEC, -CALC, -DSR, -NET, -LAY, -GBR, -INS, -ORD, -JLC, -TST, -FW, -REV) are listed in INC-AOUT-AR
  Annex A. Where no source exists the text says OPEN.
- Independent review, 14 Dec 2026: two read-only reviews of the drafts (35 and 39 findings) and a second-model review by Gemini 4 Neon and Gemini 4 Carbon with the BOM and the netlist (22 and 21 points); 117 findings in all (15 severity 1, 51 severity 2, 51 severity 3): 113 accepted, 2 partly accepted, 2 not taken. Every point was checked against the design files before anything changed. The main corrections: probe grounding and safety wording in the test plan, the 40–60 % clock duty cycle, one calculation baseline (INC-AOUT-AR) for all shared numbers, thermal limits, probe coordinates at pad 1, the ID record offsets and the converter set-up registers (0x40 = 0xED, 0x41 = 0x80 + format). The design points the pass raised were decided by the design team on the same day; none changed the order. See `REVIEW_r1.0.md`.
- Hardware inspector (AI-assisted), read-only check of the package on 14 Dec 2026: no severity-1 finding. It checked the order-file hashes, outline, layers, vias, part counts, the J101 and connector pin-outs, the test pads, the polarity table, the schematic (434 references, 254 nets, no active content), the STEP positions and privacy against the order set: all pass. Its 15 severity-2 points (12 on bench procedure in INC-AOUT-TP: shutdown order, clocks into the unpowered converter, current measurement, phantom fixtures and discharge, one-output-first phantom test, ground for the harness) and its severity-3 notes were applied before release; see `REVIEW_r1.0.md`.
- Schematic PDF of 16 Dec 2026: 17 pages; the part designators and part values on the 15 sheets are the same as in the schematic PDF
  of 15 Dec 2026, only the sheet notes named above differ; no JavaScript, open action or embedded file (SHA-256 `23d9fbebdd21f7a2…`). STEP model SHA-256 `2c33fb6b783cb447…` (unchanged from revision
  1.0, renamed), zip `dc385b729675cb21…`.
- Revision 1.1 (names): the EasyEDA project was exported again after the renaming and compared with the order files:
  Gerber and drill files, netlist (434 parts, 282 nets), placement and BOM (422 designators) all identical.
- Approval: the project lead approves each release before it is published; revision 1.0 was approved on 14 Dec 2026;
  revisions 1.1 and 1.2 were approved on 15 Dec 2026 and revision 1.3 on 16 Dec 2026; revision 1.4 was approved on 17 Dec 2026; the current revisions were reissued with the same numbers and new wording of the status and of open checks, approved on 18 Dec 2026.

## Rebuild

Paths are relative to the board folder.

```text
cd docs_oshwlab/src
set DOCBUILD_TMP=<a temporary folder>
py -3.12 <documentation-standard>/tools/docbuild.py INC-AOUT-DS.md --out .. --keep-html
py -3 <documentation-standard>/tools/verapdf_check.py ../INC-AOUT-DS_r1.4_EN.pdf ua1
py -3 <documentation-standard>/tools/verapdf_check.py ../INC-AOUT-DS_r1.4_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. docbuild writes the HTML as a hidden `.INC-AOUT-*_r1.4_EN.html` beside the source; rename it
without the dot.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
