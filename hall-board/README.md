<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub HALL Board v1.0.0-rc.2: attachment documents

The HALL Board is the Hub's hall-control board. It drives the venue lights over DMX512 (isolated), controls a projector or
other device over RS-232 on a DE-9, switches two venue signals with relays and reads two contact inputs (for example a
fire-alarm contact). It plugs onto the Motherboard through the 2 × 8 socket J611.

Revision rc.2 (design of 21 Dec 2026) moves the power input off the HALL Board and onto the Motherboard, puts the DE-9 on
the board, uses through-hole relays and makes the board smaller: 79.4 × 51.0 mm plus a DE-9 tab [D]. The silkscreen
“INCLUSIA HUB HALL v1.0.0-rc.2” marks HALL Board v1.0.0-rc.2. **Status: Preliminary. Under development; no measured
values. Every number is calculated [C], estimated [E], from a datasheet or design document [D] or a target [T]; OPEN
where no source exists yet.**

## Which HALL Board goes with which Motherboard

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this folder) | **Motherboard v1.0.0-rc.2** (under development, first boards expected early 2027) | on the Motherboard v1.0.0-rc.2; the HALL Board has none |
| v1.0.0-rc.1 ([release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1)) | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2) |

**Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects
the power to come in through the HALL Board.

**HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back
panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches.
The Power Board is then fed from the Motherboard v1.0.0-rc.2, not through the HALL Board, and the firmware is planned to get a setting
for this case.

The rc.1 documents and manufacturing files stay available in release v1.0.0-rc.1: [hall-board at tag v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/hall-board).
Later rc.1 document fixes (for example product brief r1.8) are in the repository history. What changed from rc.1 to rc.2 is in
[CHANGELOG.md](CHANGELOG.md).

## Files

| File | Pages | What it is for |
|---|---|---|
| `docs/INC-HALL-PB_r2.0_EN.pdf` | 6 | Product brief: what the board does for an accessible screening, in plain language (start here) |
| `docs/INC-HALL-DS_r2.0_EN.pdf` | 23 | Datasheet: features, block diagram, J611 pin map with the mating J610 pins, connector pinouts (DE-9 included), jumpers, ratings, ground domains, protections, mechanical drawing, I²C and expander map, known limitations |
| `docs/INC-HALL-AR_r2.0_EN.pdf` | 21 | Design analysis and verification report: file checks with results, relay and reflow choices, isolation, fit on the Motherboard v1.0.0-rc.2, review decisions, open bench gates, evidence register |
| `docs/INC-HALL-TP_r2.0_EN.pdf` | 22 | Bring-up and test plan: safety, equipment, stages with pass limits traced to their source, bench gates, blank measurement log |
| `docs/INC-HALL-BG_r2.0_EN.pdf` | 15 | Build and ordering note: order files, JLCPCB options, the parts the owner fits (J611), parts to buy separately, checks on arrival, polarity table |
| `CHANGELOG.md` | — | What changed from v1.0.0-rc.1 to v1.0.0-rc.2 |
| `data/INC-HALL-AR_annexB_capacitor_voltage.csv` | — | Capacitor voltage check: every fitted capacitor, its net, worst-case voltage and margin |
| `src/*.md`, `src/make_outline_svg.py` | — | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-HALL-*_r2.0_EN.html` | — | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | — | Block diagram (SVG, real text) and outline drawing (SVG, real text, generated from the outline Gerber, drill file and CPL) |
| `schematic/Inclusia_HALL_Board_v1.0.0-rc.2_SCH.pdf` | 3 | Schematic |
| `manufacturing/` | — | Gerber and drill files, and the JLCPCB-format BOM (`_BOM.csv`, 29 lines, 67 parts) and placement file (`_CPL.csv`, 67 placements) that were checked before release |
| `3d/Inclusia_HALL_Board_v1.0.0-rc.2_STEP.zip` | — | 3D model of the board |
| `CONTRIBUTORS.md` | — | Contributors and the statement on AI assistance |
| `NOTICE` | — | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | — | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

## Manufacturing files

- The board is made for JLCPCB Economic assembly: all machine-fitted parts are on the top side, and every reflowed part is
  rated for 260 °C or more [D].
- **J611 (the 2 × 8 socket on the underside) is not in the BOM or CPL on purpose.** It is fitted by hand after assembly,
  soldered while it is plugged into the Motherboard's J610, so that it sits square. INC-HALL-BG gives the steps.
- Test points TP601–TP608, TP614 and TP615 are bare pads. C618, C619, R604–R606, R608 and R609 are not fitted (DNP).

Published with these documents: the schematic (220,795 bytes, SHA-256 `f977a76687178fa203bc4847894ff0dfa9cf232a4a8bebd2034c3c08faf82362`) and the 3D model `Inclusia_HALL_Board_v1.0.0-rc.2_STEP.zip` (8,632,412 bytes, SHA-256 `05277b957bcd711cde3b0ba5f92635bc1f902079a84db17c2a5d6e3a73fe2526`).
The documents carry no prices, order numbers, VAT number or address; the only personal name is the project lead's.

## Checks run

- Design checks of 21 Dec 2026: netlist compared with rc.1 (every difference is in `CHANGELOG.md`); Gerber net check 0 opens,
  0 shorts; no via in an SMD pad; reflow rating of every reflowed part ≥ 260 °C; fit on the Motherboard v1.0.0-rc.2
  checked from the design files. These are checks of the design files, not of a made board.
- veraPDF 1.30.3: all five PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed), 21 Dec 2026.
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the design files, the inspector's reports or the part datasheets. Where no source exists
  the text says OPEN.
- Approval: the project lead approves each release before it is published; revision 2.0 of the five documents was approved
  on 21 Dec 2026.

## Rebuild

Paths are relative to the design repository root (`box/`).

```text
cd motherboard/layout/pcb/hall_live/docs_rc2/src
set DOCBUILD_TMP=<a temporary folder>
python ../../../../../../documentation-standard/tools/docbuild.py INC-HALL-DS.md --out ../docs --keep-html
python ../../../../../../documentation-standard/tools/verapdf_check.py ../docs/INC-HALL-DS_r2.0_EN.pdf ua1
python ../../../../../../documentation-standard/tools/verapdf_check.py ../docs/INC-HALL-DS_r2.0_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. The outline drawing is rebuilt from the order files with
`python src/make_outline_svg.py <unzipped Gerber folder> <CPL file> src/figures/board_outline.svg`.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
