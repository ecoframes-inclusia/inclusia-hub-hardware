<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Changelog: Inclusia Hub hardware

The main changes in this repository, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Each board has its own version, so a release can cover one
board only. Everything here is a release candidate, under development.

Details: [HALL Board changelog](hall-board/CHANGELOG.md), [enclosure changelog](enclosure/CHANGELOG.md).

## Current versions

| Part | Version | Release |
|---|---|---|
| HALL Board | v1.0.0-rc.2 | [hall-board-v1.0.0-rc.2] |
| Power Board, S31 Card, P4 Card, Audio IN Card, Audio OUT Card | v1.0.0-rc.1 | [v1.0.0-rc.1] |
| Motherboard (order files still to come) | v1.0.0-rc.1 | [v1.0.0-rc.1] |
| Enclosure (fits the v1.0.0-rc.1 boards) | v1.0.0-rc.1 | [v1.0.0-rc.1] |

The HALL Board v1.0.0-rc.2 works only with the Motherboard v1.0.0-rc.2, which is under development.

## [Unreleased]

### Added
- This changelog.
- A link to the clickable parts list of the HALL Board v1.0.0-rc.2.

### Changed
- Enclosure documents: they now say that the case fits the v1.0.0-rc.1 boards only. No case part has changed.

## [hall-board-v1.0.0-rc.2] - 2026-12-23

### Added
- HALL Board v1.0.0-rc.2: order files, schematic, 3D model and five documents at revision 2.0. Its clickable parts list
  is attached to the release.
- Clickable parts lists for the six boards at v1.0.0-rc.1, attached to release v1.0.0-rc.1.
- Parts lists and placement files in JLCPCB's format for six boards, and a guide on how to order.
- Block diagrams on the front pages of the schematics of the six boards.
- The project website, made from the README files.
- Automatic checks of licences, checksums, links and the website, and a machine-readable licence for every file (REUSE).

### Changed
- **Breaking:** the HALL Board has no power input any more. The Motherboard v1.0.0-rc.2 takes it over.
- Captions say that the board pictures are computer images made from the design or order files, not photographs.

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
