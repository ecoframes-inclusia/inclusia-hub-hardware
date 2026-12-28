<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Changelog: Inclusia Hub HALL Board

All notable changes to the HALL Board are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).
Each board in this repository has its own version.

Tags: [D] design file or datasheet, OPEN = not yet settled.

## [v1.0.0-rc.2] - 2026-12-24

Status: release candidate, under development. These are checks of the design files only; nothing has been measured.

Documents: revision 3.1 (28 Dec 2026) for the layout of 24 Dec 2026.

### 28 Dec 2026: documents r3.1 (no change to the board or the order files)

- Author block and statement on AI assistance in the form used for all Inclusia Hub documents. Statements about
  orders and approvals, and the dates of checks, reviews and decisions, are taken out of the documents. No number and no safety note changed.

### 27 Dec 2026: net name PORT7, Motherboard v1.0.0-rc.3 (no change to the order files)

- 5 V supply named PORT7, as on the Motherboard; circuit unchanged. Until 27 Dec 2026 the HALL Board called this net P1_MB
  (J611 pins 13 and 14). Same 9 pins and the same copper; the order files were not exported again, so the flying-probe file
  in the Gerber zip still uses the old name [D].
- Documents r3.0: also designed for the Motherboard v1.0.0-rc.3 (J610 unchanged). Its J610 pin map, the four standoff holes,
  the free height under the HALL Board and J1906/J1907 under the DE-9 tab are the same as on the Motherboard v1.0.0-rc.2;
  checked on the design files of both motherboards, not on boards [D].
- Fit on the Motherboard (was open): checked on the design files of the Motherboard v1.0.0-rc.2 and
  v1.0.0-rc.3. J611 to J610 16 of 16; standoff holes and USB-A sockets at the same places on both; the
  enclosure 3D check with the rc.2 board file shows no clash with HALL rc.2 [C].
- Schematic PDF of 27 Dec 2026 (4 pages): same circuit; the sheet texts name the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 and
  the net PORT7.

### 24 Dec 2026: serial socket centred, shell on its own net, revision strap

The layout of 21 Dec 2026 was changed
in three places. The version stays v1.0.0-rc.2, so every HALL rc.2 board has this
layout. No part was added or removed.

- **Serial socket J602** moved 2.00 mm to x 103.00, in the middle between the terminal blocks J604 and J603. The DE-9 tab
  grew to the right: x 85-119 (34 mm) instead of 85-117. J611, the four mounting holes and every other part did not move [D].
- **Shell on its own net.** The screw posts of J602 hold the enclosure's rear plate, so the shell meets the metal case. The
  shell and board-lock pads (footprint pins 10 and 11) moved from ground to their own nets CHASSIS_DE9_A and CHASSIS_DE9_B, joined by the shell and the case; pin 5 stays signal
  ground. The case meets ground only on the Motherboard v1.0.0-rc.2 (1 nF and 1 MΩ, twice). Other copper keeps at least
  0.367 mm from them [D].
- **Revision strap.** RN603 pin 6 moved from ground to 3.3 V, so the I/O expander U601 (I²C 0x76) reads 1 on P17.
  P17 = 1 means HALL Board rc.2 of 24 Dec 2026 or newer; 0 means rc.1 [D].
- Netlist: exactly these three pin changes against the 21 Dec layout; 84 nets [D].
- The order files, schematic and 3D model of this layout carry the date 20261224 in their names.

**From rc.1 to rc.2** (the 21 Dec layout, with the changes above):

rc.2 takes the power input off the HALL Board and moves it to the Motherboard v1.0.0-rc.2. It adds a DE-9 serial
socket on the board, uses through-hole relays and makes the board smaller: 79.4 × 51.0 mm plus a 34 mm DE-9 tab,
against 104.6 × 56.3 mm on rc.1 [D]. Every part soldered in the reflow oven is rated for 260 °C or more,
so the board can use JLCPCB Economic assembly.

**Pairing:** HALL Board rc.2 works only with the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same circuit). HALL Board rc.1 is meant
for the Motherboard v1.0.0-rc.1. It is also designed to work on the Motherboard v1.0.0-rc.2 with its own power inputs
left unused, the rc.1 back panel and the planned firmware setting; this was checked from the design files only, not on a board.

### Added
- DE-9 male RS-232 socket (J602, CONNFLY DS1037-09MNAKT74-0CC, LCSC C75750) on a tab at the rear edge, wired as DTE:
  1 DCD, 2 RXD, 3 TXD, 4 DTR, 5 GND, 6 DSR, 7 RTS, 8 CTS, 9 not connected; shell on its own nets CHASSIS_DE9_A/_B since 24 Dec 2026 [D]. It replaces the rc.1
  ribbon lead to a panel socket. The signals are the same as on rc.1.
- Six spare inputs on the I/O expander U601 (I²C 0x76): P05, P06, P07, P10 and P11 read 0, and P12 reads 1. Since 24 Dec 2026 P17 reads 1 as a revision mark. On rc.1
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
  of the board; on the board it is functional isolation against ground loops), J601, the surge clamp and the three
  isolation slots.
- RS-232 electronics: SP3232E U603 and I²C UART bridge SC16IS752 U604 (I²C 0x4D).
- Two opto-coupled contact inputs (J603): INT mode for a dry contact, EXT mode for a 5-24 V signal. Fire alarm:
  open contact = alarm, debounced and latched until staff reset it (firmware).
- The 2 × 8 socket J611 (position, pin map, underside), the four mounting holes, and the height of 11.04 mm above the
  motherboard on four standoffs.
- Licences: CERN-OHL-S-2.0 for the hardware, CC BY-SA 4.0 for the documents.

### Open
- Relay pull-in when warm: each relay must pull in 10 of 10 times at 4.50 V with a warm coil and at 4.60 V after one hour hot
  (bench gate G-RELAY-HOT in the test plan).
- Fit on the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3: checked on the files (see 27 Dec 2026 above), not measured on real
  boards yet. Two USB-A sockets,
  6.9 mm high, sit under the DE-9 tab (at x 94.00 and 112.00, centred on J602): 2.54 mm stays free under
  the DE-9 pins and 1.34 mm under its board locks, so polyimide tape on the socket tops is a must before the HALL Board
  goes on (rc.1 as well). A DE-9 cable next to two USB-A plugs is a bench check.
- Case: rc.2 needs a new rear panel (a DE-9 opening; the barrel and USB-C openings go). The two DE-9 screw posts hold the rear plate;
  their stud length is OPEN.
- Board finish and options are chosen in the order form.
- Firmware: reads the HALL revision from U601 P17 (1 = rc.2 of 24 Dec 2026 or newer, 0 = rc.1).

## [v1.0.0-rc.1] - 2026-12-20

First release candidate. Its documents and manufacturing files stay in release v1.0.0-rc.1:
https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/hall-board

[v1.0.0-rc.2]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/hall-board-v1.0.0-rc.2/hall-board
[v1.0.0-rc.1]: https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1
