<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Changelog: Inclusia Hub Motherboard

All notable changes to the Motherboard are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).
Each board in this repository has its own version.

## [v1.0.0-rc.3] - 2026-12-27

Status: release candidate, a design release for review. It is not ordered. No measured values.
The first boards were ordered on 27 December 2026 as v1.0.0-rc.2, with the same circuit.
The v1.0.0-rc.2 files are not published here. This list compares v1.0.0-rc.3 with v1.0.0-rc.1, the last version in this repository.

### Added
- Manufacturing files (Gerber, parts list, placement file) and the list of vias that must be filled and capped.
- Power inputs on the board: a DC barrel jack (J1902) and a USB-C Power Delivery socket (J1901, 20 V). Both feed the Power Board.
  On v1.0.0-rc.1 the power came in through the HALL Board.
- Three USB-A ports at the rear with their own 5 V supply: 2.5 A in all for long use, up to 2 A on port 1 and 0.5 A each on ports 2 and 3.

### Changed
- All seven slots now carry the same signals and have 5 V, 3.3 V and 12 V, each switched per slot. On v1.0.0-rc.1 only slots 1, 2,
  4 and 6 had 12 V. The 3.3 V supply gives up to 0.5 A in slots 4 and 6, and in the others up to 0.1 A,
  including the board's own buffers in that slot.
- Board size 185.2 × 125.78 mm, before 185.2 × 125.3 mm.
- 1,009 part positions, 942 parts placed by the assembler; before 652 parts, 629 placed.

### Changed since v1.0.0-rc.2 (same circuit)
- 88 small parts moved by small amounts, copper lines straightened, print cleaned. No part, order code or connection changed.
- The causes of most warnings of the EasyEDA board check are removed: 1,233 rows before, 4 now. All four are about one coil and
  are explained: its real distances are 0.199 to 0.597 mm.
- 16 names that stood on a single pin left the net list. All 715 joined nets are the same.

### Removed
- The v1.0.0-rc.1 schematic, 3D model and documents from the main branch. They stay in
  [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/motherboard) and describe that
  board only.

## [v1.0.0-rc.1] - 2026-12-20

First public version: schematic, 3D model and five documents, without order files.

[v1.0.0-rc.3]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/main/motherboard
[v1.0.0-rc.1]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/motherboard
