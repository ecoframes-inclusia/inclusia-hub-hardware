<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Changelog: Inclusia Hub HALL Board

All notable changes to the HALL Board are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).
Each board in this repository has its own version.

Tags: [D] design file or datasheet, OPEN = not yet settled.

## [v1.0.0-rc.2] - 2026-12-21

Status: release candidate, under development. These are checks of the design files only; nothing has been measured.

rc.2 takes the power input off the HALL Board and moves it to the Motherboard v1.0.0-rc.2. It adds a DE-9 serial
socket on the board, uses through-hole relays and makes the board smaller: 79.4 × 51.0 mm plus a 32 mm DE-9 tab,
against 104.6 × 56.3 mm on rc.1 [D]. Every part the board maker solders in its reflow oven is rated for 260 °C or more,
so the board can use JLCPCB Economic assembly.

**Pairing:** HALL Board rc.2 works only with the Motherboard v1.0.0-rc.2 (under development). HALL Board rc.1 is meant
for the Motherboard v1.0.0-rc.1. It is also designed to work on the Motherboard v1.0.0-rc.2 with its own power inputs
left unused, the rc.1 back panel and the planned firmware setting; this was checked from the design files only, not on a board.

### Added
- DE-9 male RS-232 socket (J602, CONNFLY DS1037-09MNAKT74-0CC, LCSC C75750) on a tab at the rear edge, wired as DTE:
  1 DCD, 2 RXD, 3 TXD, 4 DTR, 5 GND, 6 DSR, 7 RTS, 8 CTS, 9 not connected, shell to ground [D]. It replaces the rc.1
  ribbon lead to a panel socket. The signals are the same as on rc.1.
- Six spare inputs on the I/O expander U601 (I²C 0x76): P05, P06, P07, P10 and P11 read 0, and P12 reads 1. On rc.1
  these pins read the power-input status. Port 1 is set to all inputs (0xFF).

### Changed
| Item | rc.1 | rc.2 |
|---|---|---|
| Relays K670/K680 | Hongfa HFD4/3-SR surface-mount, 3 V coil with a 43 Ω resistor (C90259) | Panasonic TX2-5V through-hole, 5 V coil, 28 mA (C192257); 2 Form C, both poles in parallel; relay rated 2 A at 30 V DC [D] |
| Board contact rating (J604) | 1 A at 30 V DC, safety extra-low voltage only | unchanged: 1 A at 30 V DC, safety extra-low voltage only (2 A on the board is OPEN) |
| R671/R681 | 43 Ω | 0 Ω: the 5 V coil needs no series resistor |
| Diodes D630/D640/D670/D680 | 1N4148W (C81598) | Diodes Inc 1N4148W-7-F (C83528), with a published reflow rating |
| RN601 | 4 × 47 kΩ to 3.3 V (C2028) | 4 × 10 kΩ to ground (C25725): holds the spare inputs low |
| J602 | 2 × 5 IDC box header (C5665) | DE-9 male, right angle, on the board (see Added) |
| J603 / J604 | pin rows about 8.2 mm from the rear edge | pin rows 8.00 mm from the rear edge |
| Board outline | 104.6 × 56.3 mm | 79.4 × 51.0 mm plus the DE-9 tab, 79.4 × 56.78 mm overall [D] |
| Assembly at JLCPCB | Standard assembly, parts on both sides | Economic assembly, top side only; the 2 × 8 socket J611 on the underside is fitted by hand |
| Parts list | 55 lines, 113 fitted parts | 29 lines, 67 fitted parts |
| Silkscreen | "INCLUSIA HUB HALL v1.0.0-rc.1" | "INCLUSIA HUB HALL v1.0.0-rc.2"; every part label sits on the board, clear of pads and part bodies, with no overlaps |

### Removed
- **Power input (breaking change).** The DC barrel jack J605, the USB-C Power Delivery port J607 with its controller
  U605 (TPS25730D), the eFuse U606 (TPS259470A), the barrel-detect circuit U690, the second-ground bridge and the two leads
  to the Power Board (J606, J608). The box's power input and the Power Board leads are now on the Motherboard
  v1.0.0-rc.2. 51 parts in all; nets 109 → 83 [D].
- The four status lines from the power input to U601 (R665-R668) and the test points TP609-TP613.

### Unchanged
- DMX512 out: isolated transceiver U602 (CA-IS3092VW; the chip is rated 5 kVrms for 1 minute, a rating of the chip, not
  of the board), J601, the surge clamp and the three isolation slots.
- RS-232 electronics: SP3232E U603 and I²C UART bridge SC16IS752 U604 (I²C 0x4D).
- Two opto-coupled contact inputs (J603): INT mode for a dry contact, EXT mode for a 5-24 V signal. Fire alarm:
  open contact = alarm, about 200 ms debounce, latched until staff reset it (firmware).
- The 2 × 8 socket J611 (position, pin map, underside), the four mounting holes, and the height of 11.04 mm above the
  motherboard on four standoffs.
- Licences: CERN-OHL-S-2.0 for the hardware, CC BY-SA 4.0 for the documents.

### Open
- Relay pull-in when warm: the relays must pull in at 4.6 V after one hour hot (bench check in the test plan).
- Case: rc.2 needs a new rear panel (a DE-9 opening; the barrel and USB-C openings go). How the DE-9 is fixed is OPEN.
- Board finish and options are set when the board is ordered.
- Firmware: a setting for the HALL revision (default rc.2) is planned; the firmware cannot tell rc.1 from rc.2 by itself.
- rc.3 idea: a revision strap (P17 pulled up) so the firmware can tell the boards apart.

## [v1.0.0-rc.1] - 2026-12-20

First release candidate. Its documents and manufacturing files stay in release v1.0.0-rc.1:
https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/hall-board

[v1.0.0-rc.2]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/hall-board-v1.0.0-rc.2/hall-board
[v1.0.0-rc.1]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1
