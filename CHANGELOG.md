<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Changelog: Inclusia Hub hardware

The main changes in this repository, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Each board has its own version, so a release can cover one
board only. Everything here is a release candidate, under development.

Details: [HALL Board changelog](hall-board/CHANGELOG.md), [P4 Card changelog](p4-card/CHANGELOG.md), [Motherboard changelog](motherboard/CHANGELOG.md), [case changelog](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/blob/main/CHANGELOG.md).

## Current versions

| Part | Version | Release |
|---|---|---|
| HALL Board | v1.0.0-rc.2 | [hall-board-v1.0.0-rc.2] |
| P4 Card | v1.0.0-rc.2 | main branch, [Unreleased] |
| Power Board, S31 Card, Audio IN Card, Audio OUT Card | v1.0.0-rc.1 | [v1.0.0-rc.1] |
| Motherboard | v1.0.0-rc.3 | main branch, [Unreleased] |
| Case set (8-inch screen; Motherboard v1.0.0-rc.2 and v1.0.0-rc.3) | v1.0.0-rc.3 | moved to [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure) |
| Enclosure Rev O (Motherboard v1.0.0-rc.1) | v1.0.0-rc.1 | [v1.0.0-rc.1] |

The HALL Board v1.0.0-rc.2 pairs with Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same circuit). The P4 Card
v1.0.0-rc.2 pairs with Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same slot and P7 circuit).

## [Unreleased]

### Added
- README and website: under How to Order, one table for every board: a turning picture (a computer image made from
  its design files, with a still picture for reduced motion; a click opens the board's folder), its code and its
  order files. It replaces the section "What each board folder holds"; links to that section still land on the table.
  Under Design Details, every board has a newer picture: four labelled views. The Power Board's adapter line now
  separates 24 V / 60 W for the board alone from 24 V and 75 W or more for the whole Hub at full load (calculated).
  On the website, wide tables scroll sideways on small screens. The sentence about the editable EasyEDA project is
  gone from this README and from the Audio OUT Card README. The board files are unchanged.
- Motherboard v1.0.0-rc.3: schematic and manufacturing files, with a list of what to know before you order.
- P4 Card v1.0.0-rc.2: order files, schematic, 3D model and five documents at revision 2.2. Details in the
  [P4 Card changelog](p4-card/CHANGELOG.md).
- Case set v1.0.0-rc.2 (8-inch screen) for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 in `enclosure/`: 18 parts,
  each with its CASE code and version in its own folder under `enclosure/parts/`; two back panels, for the HALL
  Board v1.0.0-rc.2 and v1.0.0-rc.1. Details in the [case changelog](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/blob/main/CHANGELOG.md).

### Changed
- README and website: the seven board pictures under Design Details have more realistic light and surfaces;
  each board lies on a light grey table. Same boards, same labels and texts; five views are now seen from above at a
  slight angle instead of straight down.
- README: the software picture shows the Show Player, the hub's screen and EcoFrames Listen as their own test
  programs draw them, with no screen size; the firmware page shows the hub's screen with all 16 USB channels in use.
- README and P4 Card README: the Hub has two screen options, 7-inch and 8-inch; the screen build is designed
  to drive the 8-inch touch screen; the firmware has settings for two 7-inch panels today, and the 8-inch panel needs its
  own setting. The website's firmware page shows the hub's screen.
- The texts that say what the project is made for name EasyEDA Spark 2027 instead of 2026; revision tables keep
  their history.
- Case set v1.0.0-rc.3 (8-inch screen) in `enclosure/`: the front panel CASE-FP-8IN v1.0.0-rc.5 is changed so that a
  milling tool can reach every cut, and its bonding thread (point 9) moved above the screen; the bonding lead between
  points 8 and 9 is now 180 long (estimated). Use the front panel v1.0.0-rc.5, not v1.0.0-rc.3. All other parts are
  the same files as in set v1.0.0-rc.2. Details in the [case changelog](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/blob/main/CHANGELOG.md).
- Power Board v1.0.0-rc.1: schematic issued again, with notes for reviewers; the circuit is unchanged.
- S31 Card, Audio IN Card and Audio OUT Card v1.0.0-rc.1: schematics issued again: sheet texts corrected, safety notes added, front-page diagram corrected; the circuit is unchanged.
- Status texts shortened; no change to files, values or safety notes.
- The P4 Card picture shows v1.0.0-rc.2.
- The case picture shows the case set v1.0.0-rc.2.
- Authors, reviewers, approval and legal owner are stated the same way everywhere, with one statement on AI assistance.
- Product names: Inclusia Hub development prototype, Show Player Windows software, EcoFrames Listen Android app.
- Issue, review and approval dates removed from the texts.
- Documents of the boards issued again with the author block, the statement on AI assistance and the new names:
  HALL Board r3.1, S31 Card r1.7, Audio IN Card r1.7, Audio OUT Card r1.5, P4 Card r2.2 and Power Board
  (PB 1.4, DS 1.7, AR 1.5, TP 1.9, BG 1.6). Each document's revision table lists its changes.
- Test report INC-HUB-TR-001 issued again as revision 1.1, with the same records and results.
- Audio IN Card README: a safety note to measure R320 and the ratio of the R319 / R320 divider before the first 12 V.
- Audio OUT Card README, a note: in the placement files, the Device column names a wrong part for R1202, R1206 (right:
  0402WGF2002TCE, 20 kΩ) and R1211, R1212 (right: 0402WGF1002TCE, 10 kΩ). The Value column and the parts list are
  right; use the parts list to buy or fit parts. See also the build guide INC-AOUT-BG.
- README and the website: for the 7-inch screen (Waveshare 7inch DSI LCD (H)) there is a separate
  flat front, [CASE-FP-7IN-FLAT v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/releases/tag/case-front-7in-flat-v1.0.0-rc.1)
  in inclusia-hub-enclosure. It takes the place of the 8-inch front and its four screen clamps.

### Fixed
- Power Board v1.0.0-rc.1, placement file `power-board/manufacturing/Inclusia_Power_Board_v1.0.0-rc.1_CPL.csv`: 24
  rows named a different part than the parts list (BOM). C139 (converter input, up to 30.2 V) and C140 (12 V output)
  named a 16 V capacitor (CL05B104KO5NNNC); both must be the 50 V CL05B104KB54PNC (LCSC C307331), as in the parts
  list. The part names now match the parts list; C147 and R99 also show the right value, without their links to the
  data sheets of the old parts. Positions and rotations are unchanged. Release v1.0.0-rc.1 keeps the old file: take
  this file from the main branch.

### Removed
- The case: it moved to its own repository, [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure), with its releases (the case
  sets v1.0.0-rc.2 and v1.0.0-rc.3 and the case of v1.0.0-rc.1). The README and the website link there; the
  `enclosure/` folder is gone from the main branch.
- The Motherboard v1.0.0-rc.1 files from the main branch. They stay in release v1.0.0-rc.1.
- The P4 Card v1.0.0-rc.1 files from the main branch. They stay in release v1.0.0-rc.1.
- The enclosure Rev O files (v1.0.0-rc.1) from the main branch. They stay in release v1.0.0-rc.1.

## [hall-board-v1.0.0-rc.2] - 2026-12-27

### Added
- HALL Board v1.0.0-rc.2: order files, schematic, 3D model and five documents at revision 3.0, and its net list for
  checking. Its clickable parts list is attached to the release.
- Clickable parts lists for the six boards at v1.0.0-rc.1, attached to release v1.0.0-rc.1.
- Parts lists and placement files in JLCPCB's format for six boards, and a guide on how to order.
- Block diagrams on the front pages of the schematics of the six boards.
- The project website, made from the README files.
- Automatic checks of licences, checksums, links and the website, and a machine-readable licence for every file (REUSE).
- This changelog.
- Safety notes at the top of the READMEs of the Power Board, Audio IN Card, Audio OUT Card, S31 Card and P4 Card.

### Changed
- HALL Board v1.0.0-rc.2: the serial socket J602 moves by 2 mm, to the middle between
  the terminal blocks, to fit the new back panel, and its shell has its own net. All its files are new. Details in the
  [HALL Board changelog](hall-board/CHANGELOG.md).
- **Breaking:** the HALL Board has no power input any more. The Motherboard v1.0.0-rc.2 takes it over.
- Captions say that the board pictures are computer images made from the design or order files, not photographs.
- Enclosure documents: they now say that the case fits the v1.0.0-rc.1 boards only. No case part has changed.

### Removed
- The HALL Board v1.0.0-rc.1 files from the main branch. They stay in release v1.0.0-rc.1.

## [v1.0.0-rc.1] - 2026-12-20

First public release candidate.

### Added
- Order files, schematics, 3D models and documents of six boards: Power Board, HALL Board, S31 Card, P4 Card,
  Audio IN Card and Audio OUT Card.
- Motherboard: documents, schematic and 3D model.
- Enclosure, revision O.
- Test, simulation and measurement report INC-HUB-TR-001.

[Unreleased]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/compare/hall-board-v1.0.0-rc.2...main
[hall-board-v1.0.0-rc.2]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/hall-board-v1.0.0-rc.2
[v1.0.0-rc.1]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1
