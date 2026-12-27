<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub HALL Board v1.0.0-rc.2: attachment documents

The HALL Board is the Hub's hall-control board. It drives the venue lights over DMX512 (isolated against ground loops), controls a projector or
other device over RS-232 on a DE-9, switches two venue signals with relays and reads two contact inputs (for example a
fire-alarm contact). It plugs onto the Motherboard through the 2 × 8 socket J611.

Revision rc.2 (layout of 24 Dec 2026) moves the power input off the HALL Board and onto the Motherboard, puts the DE-9 on
the board, uses through-hole relays and makes the board smaller: 79.4 × 51.0 mm plus a DE-9 tab [D]. The silkscreen
“INCLUSIA HUB HALL v1.0.0-rc.2” marks HALL Board v1.0.0-rc.2. **Status: release candidate v1.0.0-rc.2.** Marks in the documents: calculated [C], estimated [E], from a datasheet or
design document [D], target [T]; OPEN where no source exists yet.

> [!WARNING]
> The numbers are calculated or come from datasheets and design files; there are no measured values yet.

## Which HALL Board goes with which Motherboard

| HALL Board | Pairs with | Power input |
|---|---|---|
| **v1.0.0-rc.2** (this folder) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (same circuit) | on the Motherboard; the HALL Board has none |
| v1.0.0-rc.1 ([release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1)) | Motherboard v1.0.0-rc.1 | on the HALL Board (DC barrel jack and USB-C PD, with leads to the Power Board inputs J1 and J2) |

**Does not work:** HALL rc.2 on Motherboard v1.0.0-rc.1. That pair has no power input, because rc.1 of the Motherboard expects
the power to come in through the HALL Board.

**HALL rc.1 on Motherboard v1.0.0-rc.2:** designed to work with the HALL power inputs left unused and with the rc.1 back
panel of the enclosure (fit and power budget checked from the design files only). The connector J611/J610 matches.
The Power Board is then fed from the Motherboard v1.0.0-rc.2, not through the HALL Board, and the firmware is planned to get a setting
for this case.

The rc.1 documents and manufacturing files stay available in release v1.0.0-rc.1: [hall-board at tag v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/hall-board).
Later rc.1 document fixes (for example product brief r1.8) are in the repository history. The rc.2 documents are at revision 3.0 (27 Dec 2026) for the layout of 24 Dec 2026: the serial socket J602 sits in the middle between the terminal blocks, its shell is on its own nets CHASSIS_DE9_A and CHASSIS_DE9_B because its screw posts hold the enclosure's rear plate, and the I/O expander reads a revision mark (P17 = 1). Revision 3.0 also names the Motherboard v1.0.0-rc.3 as a partner (J610, standoff holes and free height as on rc.2, checked on the design files) and calls the 5 V supply PORT7, as on the Motherboard. The layout of 21 Dec 2026, published with revision 2.0, is withdrawn. What changed from rc.1 to rc.2 is in
[CHANGELOG.md](CHANGELOG.md).

## Files

| File | Pages | What it is for |
|---|---|---|
| `docs/INC-HALL-PB_r3.0_EN.pdf` | 7 | Product brief: what the board does for an accessible screening, in plain language (start here) |
| `docs/INC-HALL-DS_r3.0_EN.pdf` | 29 | Datasheet: features, block diagram, J611 pin map with the mating J610 pins, connector pinouts (DE-9 included), jumpers, ratings, ground domains, protections, mechanical drawing, I²C and expander map, known limitations |
| `docs/INC-HALL-AR_r3.0_EN.pdf` | 30 | Design analysis and verification report: file checks with results, relay and reflow choices, isolation, fit on the Motherboard v1.0.0-rc.2, review decisions, open bench gates, evidence register |
| `docs/INC-HALL-TP_r3.0_EN.pdf` | 24 | Bring-up and test plan: safety, equipment, stages with pass limits traced to their source, bench gates, blank measurement log |
| `docs/INC-HALL-BG_r3.0_EN.pdf` | 16 | Build and ordering note: order files, JLCPCB options, the parts the owner fits (J611), parts to buy separately, checks on arrival, polarity table |
| `CHANGELOG.md` | — | What changed from v1.0.0-rc.1 to v1.0.0-rc.2, and on 24 Dec 2026 |
| `data/INC-HALL-AR_annexB_capacitor_voltage.csv` | — | Capacitor voltage check: every fitted capacitor (8 rows, 18 capacitors), its net, worst-case voltage and margin, plus the order-day fallback for C96446 |
| `src/*.md`, `src/make_outline_svg.py` | — | Markdown sources of the five documents; the script that draws the outline figure (MIT) |
| `src/INC-HALL-*_r3.0_EN.html` | — | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | — | Block diagram (SVG, real text) and outline drawing (SVG, real text, generated from the outline Gerber, drill file and CPL) |
| `schematic/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_SCH.pdf` | 4 | Schematic (PDF of 27 Dec 2026) |
| `manufacturing/` | — | Gerber and drill files, and the JLCPCB-format BOM (`_BOM.csv`, 29 lines, 67 parts) and placement file (`_CPL.csv`, 67 placements) that were checked before release, and the netlist `Netlist_HALL_rc2_20261224_nets.txt` (85 nets, for checking; not sent to JLCPCB) |
| `3d/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_STEP.zip` | — | 3D model of the board |
| `CONTRIBUTORS.md` | — | Contributors and the statement on AI assistance |
| `NOTICE` | — | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | — | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

## Manufacturing files

- The board is made for JLCPCB Economic assembly: all machine-fitted parts are on the top side, and every reflowed part is
  rated for 260 °C or more [D].
- **J611 (the 2 × 8 socket on the underside) is not in the BOM or CPL on purpose.** It is fitted by hand after assembly,
  soldered while it is plugged into the Motherboard's J610, so that it sits square. INC-HALL-BG gives the steps.
- Test points TP601–TP608, TP614 and TP615 are bare pads. C618, C619, R604–R606, R608 and R609 are not fitted (DNP).
- Net name: the 5 V supply from the Motherboard (J611 pins 13 and 14) is called PORT7, as on the Motherboard. Until 27 Dec 2026
  the HALL Board called it P1_MB, and the flying-probe test file `FlyingProbeTesting.json` in the Gerber zip still uses that name.
  Same 9 pins and the same copper: the order files were not exported again.

Published with these documents: the schematic of the layout of 24 Dec 2026 (PDF of 27 Dec 2026, 4 pages, 1,287,438 bytes, SHA-256 `3b23ea5678e58e2d158a84a7457829c2d33fd4c4e2adcdac1ee94fd798dc0c7b`) and the 3D model `Inclusia_HALL_Board_v1.0.0-rc.2_20261224_STEP.zip` (8,629,497 bytes, SHA-256 `b42ee0beaccaf84b2b3c98d84e7059c4b4d68ac04bde4328a81168d0ac5b1cd9`).
The documents carry no prices, order numbers, VAT number or address; the only personal name is the project lead's.

## Checks run

- Design checks of 21 Dec 2026: netlist compared with rc.1 (every difference is in `CHANGELOG.md`); Gerber net check 0 opens,
  0 shorts; no via in an SMD pad; reflow rating of every reflowed part ≥ 260 °C; fit on the Motherboard v1.0.0-rc.2
  checked from the design files. These are checks of the design files, not of a made board.
- Layout change of 24 Dec 2026: the pin netlist differs from the 21 Dec layout in exactly the three planned pins; the EasyEDA
  design-rule check shows only the marker by design (C618~C619); copper gaps and edge distances were checked; the Inspector
  checked the new order files from its own trace of the Gerber: PASS, no severity 1 or 2 (24 Dec 2026). Only the files with
  20261224 in their names are valid for an order: the 21 Dec files carry the same version number and print.
- Motherboard v1.0.0-rc.3 (27 Dec 2026): the supervisor compared the HALL Board with the rc.3 design files of 27 Dec 2026: J610 pin map
  16 of 16, the four standoff holes, the free height under the board and J1906/J1907 under the DE-9 tab are as on rc.2 (PASS,
  from the design files). Net name PORT7 (27 Dec 2026): the netlist differs from the 24 Dec one only in this name; the board
  copper and the order files did not change.
- veraPDF 1.30.3: all five PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed), 27 Dec 2026 (revision 3.0).
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Every number was taken from the design files, the inspector's reports or the part datasheets. Where no source exists
  the text says OPEN.
- Review: an independent review by a separate Claude session (23 Dec 2026, 42 findings) checked revision 2.0 against the
  design files; revision 2.1 applies the fixes. Revision 3.0 adds the layout of 24 Dec 2026, the Motherboard v1.0.0-rc.3 as a partner and the net name PORT7; its text has had
  no separate review yet.
- Approval: the project lead approves each release before it is published; revision 3.0 of the five documents was approved on 27 Dec 2026
  (revision 2.1 on 24 Dec 2026, revision 2.0 on 21 Dec 2026).

## Rebuild

Paths are relative to the design repository root (`box/`).

```text
cd motherboard/layout/pcb/hall_live/docs_rc2/src
set DOCBUILD_TMP=<a temporary folder>
python ../../../../../../documentation-standard/tools/docbuild.py INC-HALL-DS.md --out ../docs --keep-html
python ../../../../../../documentation-standard/tools/verapdf_check.py ../docs/INC-HALL-DS_r3.0_EN.pdf ua1
python ../../../../../../documentation-standard/tools/verapdf_check.py ../docs/INC-HALL-DS_r3.0_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime. The outline drawing is rebuilt from the order files with
`python src/make_outline_svg.py <unzipped Gerber folder> <CPL file> src/figures/board_outline.svg`.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT.
