<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub P4 Card v1.0.0-rc.2: attachment documents

The P4 Card is one board design with three uses in the Inclusia Hub. With two Waveshare ESP32-P4-Core-32MB modules (fitted
by hand) it is the **encoder build** (slot S4): it compresses up to 16 of the Hub's audio streams to Opus for listening on
smartphones. With one module and the screen leads it is the **screen build** (slot S3): it drives the Hub's 8-inch DSI touch
screen. The **combined build** (slot S4) does both on one card: Module 1 runs the screen and Module 2 encodes up to 16 streams
(designed for this; offered only after the bench heat runs). All builds use the same bare board and the same parts
fitted at assembly. The silkscreen “INCLUSIA HUB / P4 CARD v1.0.0-rc.2” marks P4 Card v1.0.0-rc.2.

Revision rc.2 (layout and manufacturing files of 24 Dec 2026) adds the combined build, a ready line (INT_N) from both modules, card
monitors on the slot ID bus, an extra display port J605, a slot-priority power mux, a panel eFuse with a backup over-voltage
cut-off, and a gate that keeps the slot lines away from an unpowered Module 2. What changed from rc.1 to rc.2 is in
[CHANGELOG.md](CHANGELOG.md).

**Status: release candidate v1.0.0-rc.2.** Marks in the documents: calculated [C], estimated [E], from a datasheet or
design document [D], target [T]; OPEN where no source exists yet.

> [!WARNING]
> **Safety notes for the P4 Card v1.0.0-rc.2.** INC-P4-DS, INC-P4-TP and INC-P4-BG give the details.
> - Fit or remove the card only with the box off and the power plug out. Plug or unplug the screen leads only with the box off.
> - Feed J601 (P7) only from the Hub's P7 port. On the bench: 5.0 V with a voltage limit of 5.5 V. The panel regulator U602 is
>   rated 6.0 V; the card's own over-voltage cut-off (6.07 to 6.63 V, calculated) lies above that and is only a backup.
> - J605 pin 1 carries 5 V. Connect only an extra display that takes a 5 V supply and 3.3 V signals, at most 0.23 A.
> - Do not connect a PC to the bench USB-C port J401 while the card sits in a powered Hub until bench step T12.3 has passed:
>   the slot 5 V has priority only while it is above about 3.7 to 4.4 V (calculated, with 1 % resistors 3.65 to 4.42 V).
> - On the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the P7 port also feeds the HALL Board and the front board. A screen
>   overload (about 2.09 A against the port's 1.91 A minimum, calculated and estimated) can switch the port off; the HALL relays
>   then release. The P7 current is not measured: the 0.8 A at J601 is a firmware budget rule.
> - Check + and − of the P7 lead (J601) and of the screen lead (J602) with a meter before the first connection: a reversed P7
>   lead puts a negative voltage on the monitor U504, whose inputs take no more than −0.3 V. J601 (P7 in) and J602 (panel 5 V
>   out) are the same 2-pin connector: label the P7 lead. A P7 lead put into J602 feeds the panel and U602 directly, past the
>   cut-off and the current limit, and cannot be switched off by the card.
> - Heat: a loose card in long heavy use reaches the 85 °C rating of its parts (calculated). Keep the card pressed against its
>   guide and its lasting current within the limits in INC-P4-DS.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

## Which P4 Card goes with which Motherboard

| P4 Card | Pairs with | Note |
|---|---|---|
| **v1.0.0-rc.2** (this folder) | **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** (same slot and P7 circuit) | fits every card slot; planned S4 (encoder, combined) and S3 (screen, beside the screen lead J102); the P7 port is shared with the HALL Board and the front board |
| v1.0.0-rc.1 ([release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1)) | Motherboard v1.0.0-rc.1 | same slot header; the P7 port feeds only the screen lead there |

The Hub firmware keeps the drivers of a slot off for at least 4 s after its 5 V is good for every card, because rc.1 cards
need it; an rc.2 card also signals “ready” on INT_N. The rc.1 documents and manufacturing files stay available in release
v1.0.0-rc.1: [p4-card at tag v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/p4-card).

## Files

| File | Pages | What it is for |
|---|---|---|
| `docs/INC-P4-PB_r2.1_EN.pdf` | 7 | Product brief: what the card does for an accessible screening, in plain language (start here) |
| `docs/INC-P4-DS_r2.1_EN.pdf` | 39 | Datasheet: builds, features, block diagram, J501 slot pinout, USB-C, screen and extra-display connectors, monitors, ratings, power, timing, heat, mechanical drawing, firmware interface, known limitations |
| `docs/INC-P4-AR_r2.1_EN.pdf` | 33 | Design analysis and verification report: changes from rc.1, file checks with results, analyses of the new parts, review findings, open bench gates, evidence register, capacitor voltage annex |
| `docs/INC-P4-TP_r2.1_EN.pdf` | 42 | Bring-up and test plan: stages from unpowered checks to the screen, the encoder and the rc.2 hardware, every pass limit with its source, blank measurement log |
| `docs/INC-P4-BG_r2.1_EN.pdf` | 27 | Build and ordering note: manufacturing files with hashes, JLCPCB options, module fitting with paste, the three builds, first checks, bring-up order, polarity table |
| `CHANGELOG.md` | — | What changed from v1.0.0-rc.1 to v1.0.0-rc.2, and the document revisions |
| `data/INC-P4-AR_annexB_capacitor_voltage.csv` | — | Capacitor voltage check (Annex B of INC-P4-AR): working voltage against rating for every capacitor group |
| `src/*.md` | — | Markdown sources of the five documents |
| `src/INC-P4-*_r2.1_EN.html` | — | HTML versions (open in a browser from `src/`, so the figures load) |
| `src/figures/` | — | Block diagram (SVG, real text) and outline drawing (SVG, real text, drawn from the placement export of 22 Dec 2026; the part positions are the same in the manufacturing files) |
| `src/INC-P4-DS_make_outline_svg_rc2.py`, `src/INC-P4-DS_snap2cpl.py` | — | Scripts that draw the outline figure (MIT) |
| `schematic/Inclusia_P4_Card_v1.0.0-rc.2_SCH.pdf` | 10 | Schematic: front page with block diagram and picture, cover and 8 sheets (A3). Sheet texts and safety notes of 27 Dec 2026; every part label and value of the schematic behind the manufacturing files of 24 Dec 2026 is on its sheet (text check). 1,787,689 bytes, SHA-256 `8553f992998d0f967242489f977264b512ba5c0197cfa32352197c87d56a1973` |
| `manufacturing/Inclusia_P4_Card_v1.0.0-rc.2_GERBER.zip` | — | Gerber and drill files of the 6 layers, 995,429 bytes, SHA-256 `4b6ee8b772af77abbcd460a429ffeb45cc1e9bb5d7e9a17b0a277f504335ba3b` |
| `manufacturing/Inclusia_P4_Card_v1.0.0-rc.2_BOM.csv` | — | Bill of materials for JLCPCB assembly: 59 lines, 228 parts, 52 LCSC part numbers; 11,492 bytes, SHA-256 `6d2cdd8018ce242d3e7a38950017e6f2eb0726942244a0ec2c8fec75e0628af8` |
| `manufacturing/Inclusia_P4_Card_v1.0.0-rc.2_CPL.csv` | — | Placement file of the 228 assembled parts, all on the top side; 5,930 bytes, SHA-256 `9e34d3ce2cca84ccdf20bdd1dddd9236be3d5c4949a84431ba2be8f4e305e7a8` |
| `3d/Inclusia_P4_Card_v1.0.0-rc.2_STEP.zip` | — | 3D model of the card without the two ESP32-P4 modules (STEP, zipped), from the same export as the Gerber files; 10,391,705 bytes, SHA-256 `bb7639af07b0ee318325c7a9bca3c15681fc53a3ee06a9368f218c14e6a099fb` |
| `CONTRIBUTORS.md` | — | Contributors and the statement on AI assistance |
| `NOTICE` | — | Licence notice for the hardware (CERN-OHL-S v2): copyright, what is covered, Source Location |
| `LICENSE` | — | Full text of the CERN Open Hardware Licence Version 2 - Strongly Reciprocal |

## Manufacturing files

- 6 layers, 65 × 100 mm, 1.6 mm, stack-up JLC06161H-3313 with impedance control; ENIG. All vias are epoxy filled and capped:
  59 vias sit in or touching pads [C]. The DSI (100 Ω) and USB (90 Ω) pair widths are drawn as agreed with the board maker; the PCB
  remark gives them.
- The board is made for JLCPCB Economic assembly: all 228 machine-fitted parts are on the top side, including the
  through-hole connectors J501, J601, J602 and J604 and the extra display port J605.
- **Not fitted at assembly:** C106, C116, C146, JP501, R207 and R208 (options), and the two modules U201 and U301.
  They are in neither the BOM nor the CPL, and the paste layer has no opening on U201, U301 and JP501. The two module lands
  are bare gold (ENIG) and carry no solder. The modules are fitted after assembly and need solder paste on every pad. At U301
  a flat stencil can lie on the card. At U201, 14 small parts stand close to the land, so a flat stencil of the usual size
  does not lie flat: use a stencil with openings over those parts, or put the paste on the module. INC-P4-BG gives the
  steps.
- The manufacturing files are published unchanged (only the public file names follow the naming standard). They were
  checked and carry no customer code, order number or personal data. An independent check of the Gerber files passed them on 24 Dec 2026.

The documents carry no prices, order numbers, VAT number or address; the only personal name is the project lead's.

## Checks run

- Design checks of 24 Dec 2026 on the manufacturing files: Gerber net check 164 nets, 0 opens, 0 shorts; parts list and placement
  file agree (228 parts, positions and rotations); the pair widths measured in the Gerber match the agreed widths; no paste
  on the module lands and JP501. An independent check of the Gerber files, from its own trace of the Gerber: PASS
  (24 Dec 2026).
- Review of the schematic sheets against the documents (27 Dec 2026): 34 rows, 11 of them safety points; revision 2.1
  applies them as far as they concern rc.2. Its text has had no separate review yet.
- veraPDF 1.30.3: all five PDFs pass PDF/UA-1 (106 rules, 0 failed) and PDF/A-2a (153 rules, 0 failed).
- Tagged PDF with real headings and bookmarks, alternative text on every figure, a text version of the block diagram,
  table captions and header rows, document language en-GB, embedded Noto Sans.
- Public-safe scan of the sources, the PDF text and the manufacturing files: no prices, order numbers, customer codes, addresses
  or local paths.
- Every number was taken from the design files, the independent checks of the Gerber files or the part datasheets. Where no source exists
  the text says OPEN.
- Approval: the project lead approves each release before it is published; revision 2.1 of the five documents was approved on 27 Dec 2026.

## Rebuild

For the project team: `docbuild.py` and `verapdf_check.py` belong to the Inclusia documentation standard
(INC-STD-DOC), which is not part of this release. Paths are relative to this folder.

```text
cd src
set DOCBUILD_TMP=<a temporary folder>
python <documentation-standard>/tools/docbuild.py INC-P4-DS.md --out ../docs --keep-html
python <documentation-standard>/tools/verapdf_check.py ../docs/INC-P4-DS_r2.1_EN.pdf ua1
python <documentation-standard>/tools/verapdf_check.py ../docs/INC-P4-DS_r2.1_EN.pdf 2a
```

docbuild needs Python 3.12 with the packages of the documentation standard and Microsoft Edge for printing; veraPDF
needs a Java 10+ runtime.

Licence: documents CC BY-SA 4.0; hardware CERN-OHL-S-2.0; scripts MIT. The complete hardware source is the
EasyEDA Pro / OSHWLab project named in `NOTICE`.
