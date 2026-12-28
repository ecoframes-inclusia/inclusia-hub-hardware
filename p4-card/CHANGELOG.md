<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Changelog: Inclusia Hub P4 Card

All notable changes to the P4 Card are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).
Each board in this repository has its own version.

Tags: [D] design file or datasheet, [C] calculated, [E] estimate, OPEN = not yet settled.

## [v1.0.0-rc.2] - 2026-12-24

Status: release candidate v1.0.0-rc.2. Calculated or from datasheets; no measured values yet.
Release v1.0.0-rc.1 describes the rc.1 card.

Documents: revision 2.2 of 28 December 2026. Layout and manufacturing files of 24 December 2026
(Gerber SHA-256 `4b6ee8b7…`).

**Pairing:** designed for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same slot and P7 circuit). The card fits every card slot; planned: encoder
and combined build in S4, screen build in S3.

### Added
- **Combined build** (card type 0x0006): Module 1 runs the screen, Module 2 encodes up to 16 streams (designed for this),
  both in one slot. Offered only after the bench heat runs.
- **Ready line INT_N:** Q502 (Module 1) and Q503 (Module 2) pull it low, open drain; R206 (1 kΩ) joins GPIO29 of both modules.
- **Card monitors on the slot ID bus:** INA3221 U504 (0x43) with 50 mΩ shunts in each module's 5 V feed and the P7 voltage on
  channel 3 (voltage only); TMP112 U505 (0x4B) between the modules.
- **Extra display port J605** (10-pin, 1.25 mm, latching) for a small serial, SPI or e-paper display. Pin 1 carries 5 V through
  the switch U606 (TPS2553, at most 0.23 A for the display); the signals are 3.3 V logic. ESD arrays U604 and U605.
- **Module 2 input gate:** U507 (SN74LVC244A) and U508 (SN74LVC1G125) on the Module 2 supply, with power-off protection, so
  the slot cannot drive an unpowered Module 2.
- C106: a not-fitted pad for a second 47 µF on the USB 5 V. R120 and R150 (10 Ω) in each buck's feedback for loop checks.

### Changed
| Item | rc.1 | rc.2 |
|---|---|---|
| 5 V input | two LM66100 ideal diodes: the higher supply wins | TPS2116 priority mux U101: the slot 5 V first, USB-C only when the slot 5 V is absent or below about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C] |
| Panel power U601 | TPS2553 switch, limit 1.318–1.540 A | TPS259470A eFuse: limit 1.31–1.69 A, soft start, backup over-voltage cut-off 6.07–6.63 V [C] |
| R115, R145 | 10 kΩ | 47 kΩ (LCSC C25792) |
| R607 (infrared lead supply) | 0402 | 1206, 1/4 W |
| Module land paste | the paste layer opened the module lands | no paste on U201, U301 and JP501: the lands are bare gold (ENIG) and carry no solder; the modules need solder paste on every pad |
| Pair widths | as designed; adjusted by the board maker in its own file | the board maker's adjusted DSI and USB widths drawn in the copper |
| Parts | 198 positions | 236 positions, 228 fitted at assembly [D] |

### Documents
- **Revision 2.2 (28 Dec 2026):** author block, statement on AI assistance and dates in line with the project's
  documentation rule; no technical change.
- **Revision 2.1 (27 Dec 2026):** a review (AI-assisted) of the schematic sheets against the documents (34 rows, 11 of them safety points)
  is applied as far as it concerns rc.2. Main points:
  - the P7 current is not measured, so the 0.8 A at J601 is a firmware budget rule;
  - J605 pin 1 carries 5 V, and an extra display may take at most 0.23 A;
  - bench supply on J601: 5.0 V with a voltage limit of 5.5 V; bench step T12.7a stops at 5.5 V;
  - on the Motherboard v1.0.0-rc.2 and rc.3 a screen overload can switch the shared P7 port off;
  - fit or remove the card only with the box off and the power plug out;
  - the screen lead polarity is checked with a meter before the first connection;
  - the module lands are bare gold and carry no solder, so every pad needs solder paste;
  - settled values for the TPS2116 switch-over, rating and reverse current.
  The block diagram shows the USB, extra-display and screen links as two-way.
- Revision 2.0 (24 Dec 2026): first issue for rc.2, not published.

### Open
- Every bench value; the heat runs that set the release limits of the combined build.
- A way to put paste on the U201 land: 14 small parts stand close to it, so a flat stencil of the usual size does not lie flat.
- The current per backlight step (bench step T4.6) for the firmware's 0.8 A budget.
- The allowed input current of the ESP32-P4 pins behind the 100 Ω header resistors.

## [v1.0.0-rc.1] - 2026-12-13

Documents revision 1.7. See
[release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1).
