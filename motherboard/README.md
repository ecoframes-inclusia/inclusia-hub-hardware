<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub Motherboard v1.0.0-rc.1: attachment documents

For the OSHWLab project page. First issued on 19 Dec 2026 with the Inclusia documentation standard INC-STD-DOC rev 0.2,
from the design state SL8B (import package r4, 18 Dec 2026). Current revisions describe the design state of this release,
SL8D (import package SL8D_R6, imported into the original project on 19 Dec 2026), and the order files exported after that import:
PB 1.4, DS 1.4, AR 1.4, TP 1.4, BG 1.5. They also carry the design team's decisions of 19 Dec 2026 (default jumper
fitting, mounting-hole names, no live card insertion, slot lines while a slot is off).

**Status: Preliminary, release candidate; under development; no measured values. Every number is calculated [C],
estimated [E], from a datasheet or design document [D] or a target [T]; where sources disagree the text says OPEN.**
The order files were exported from the design project after the import; INC-MB-BG Annex B lists their SHA-256 and that of
the schematic PDF, and INC-MB-AR (EV-49, EV-50) records their checks.

**Release set of 19 Dec 2026** for v1.0.0-rc.1. Every file of this folder, except this list itself, is
listed with its SHA-256 in `SHA256SUMS.txt`. A changed file needs a new revision and a new list.

## Files

| File | Pages | What it is for |
|---|---|---|
| `docs/INC-MB-PB_r1.4_EN.pdf` | 6 | Product brief: what the board does for an accessible screening, in plain language (start here) |
| `docs/INC-MB-DS_r1.4_EN.pdf` | 30 | Datasheet: features, block diagram, connectors and the slot pin map, per-slot capabilities, jumpers and probe pads, ratings, rails and protection, thermal, mechanical drawing, I²C map and firmware rules, known limitations, evidence IDs (Annex A) |
| `docs/INC-MB-AR_r1.4_EN.pdf` | 20 | Design analysis and verification report: design-file checks, TDM timing, clocks, pairs, power budgets, spacing, decoupling, grounding, ESD, I²C, assembly risks, review findings, open items, bench gates, evidence register (EV-01 to EV-51), capacitor voltage check |
| `docs/INC-MB-TP_r1.4_EN.pdf` | 18 | Bring-up and test plan: safety, equipment, stages 0–7 with pass limits traced to their source, 13 bench gates, corrections to the bench bring-up guide, blank measurement log |
| `docs/INC-MB-BG_r1.5_EN.pdf` | 19 | Build and ordering note: order files, JLCPCB options, assembly requests, hand steps (processor module, key pins), checks on arrival, polarity annex, SHA-256 of the order files and the schematic PDF |
| `schematic/Inclusia_Motherboard_v1.0.0-rc.1_SCH.pdf` | 27 | Schematic with cover, for checking and repair (EasyEDA Pro export, JavaScript removed; SHA-256 also in INC-MB-BG Annex B) |
| `3d/Inclusia_Motherboard_v1.0.0-rc.1_STEP.zip` | – | 3D model of the board, zipped STEP (EasyEDA Pro export; SHA-256 also in INC-MB-BG Annex B) |
| `3d/README.md` | – | Note on the 3D model: the shapes of purchased parts in it are not covered by our licence |
| `data/INC-MB-AR_annexB_capacitor_voltage.csv` | – | Capacitor voltage check: every capacitor, its two nets, worst-case voltage, rated voltage and margin (217 rows) |
| `data/INC-MB-BG_annex_polarity.csv` | – | Polarity and orientation of the 134 polarised parts, for the arrival check |
| `src/*.md` | – | Markdown sources of the five documents |
| `src/make_outline_svg.py` | – | The script that draws the outline figure (MIT) |
| `src/figures/` | – | Block diagram and outline drawing (SVG with real text; the outline is drawn from the outline Gerber, the hole list of the copper file and the CPL) |
| `SHA256SUMS.txt` | – | SHA-256 of every file of the release set (format of `sha256sum`; check with `sha256sum -c SHA256SUMS.txt`) |
| `CONTRIBUTORS.md` | – | Contributors and the statement on AI assistance |
| `NOTICE` | – | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | – | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

Still to come: the order files (Gerber, BOM, CPL); their SHA-256 are in
INC-MB-BG Annex B. The schematic PDF is in `schematic/`. The documents carry no prices, order numbers, tax number
or address; the only personal name is the project lead's.

## Checks run

- veraPDF 1.30.3: all five current documents pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed),
  20 Dec 2026.
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the import package, the test-import and real-import exports, the inspector's reports, the firmware
  notes, the decision log or the part datasheets. Document-level evidence IDs (MB-NET, MB-PKG, MB-CHK, MB-DS and
  others) are listed in INC-MB-DS Annex A; the check register (EV-01 to EV-51) is in INC-MB-AR Annex A. Every
  evidence ID used in the five documents resolves to one of these lists.
- The front pages carry no order, test or approval claim.
- Approval: the project lead approves each release before it is published; the current revisions (PB, DS, AR and TP 1.4, BG 1.5) were approved on 2026-12-19.

## Rebuild

Paths are relative to this folder. `<INC-STD-DOC>` stands for the folder of the Inclusia documentation standard
(INC-STD-DOC rev 0.2), which holds the build tools.

```text
cd src
python make_outline_svg.py
python <INC-STD-DOC>/tools/docbuild.py INC-MB-DS.md --out ../docs
python <INC-STD-DOC>/tools/verapdf_check.py ../docs/INC-MB-DS_r1.4_EN.pdf ua1
python <INC-STD-DOC>/tools/verapdf_check.py ../docs/INC-MB-DS_r1.4_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. A table row with an empty cell fails PDF/UA-1 (rule 7.2-43); write “–” instead.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
