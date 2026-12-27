<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# CASE-BP-DE9L-MP v1.0.0-rc.1: Back panel for HALL Board v1.0.0-rc.1

**Status: release candidate v1.0.0-rc.1.**

The back of the case, with all its sockets.

| | |
|---|---|
| Quantity | 1 |
| Material | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| Boards | Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; HALL Board v1.0.0-rc.1 only |
| Goes with | both side walls, lid, floor |
| Files | `CASE-BP-DE9L-MP_v1.0.0-rc.1.step`, `CASE-BP-DE9L-MP_v1.0.0-rc.1.pdf`, `CASE-BP-DE9L-MP_v1.0.0-rc.1_engraving.dxf` |

## Safety and limits

- Fit and heat statements come from the 3D model or from calculation. There are no measured values yet.
- Fits only HALL Board v1.0.0-rc.1: the serial socket is screwed to the panel, with a ribbon cable to the HALL Board. The lower openings of the two back panels differ.
- Power goes in only through the Motherboard (USB-C or DC socket). There is no opening for the HALL Board's power inputs.
- A DC plug can be up to 11.9 mm outside diameter.
- If the drawing or this text differs from the STEP file, the STEP file is right.

## The part in words

Quantity 1. For the boxes with these two boards, with the 8-inch screen. Do not use it with another HALL Board: the lower openings differ.

This panel fits only the Motherboard v1.0.0-rc.2 with its seven rear sockets level with this panel; their fronts stand 2.5 over the board edge. On a board from earlier files they end at the board edge: do not combine them.

Outside size 230 × 136 × 4, with bars, keys and pins 3 high on the inside. Aluminium 6061, bead blasted, black matte anodised. Mass about 0.25 kg.

Positions: X and Z from the lower left corner, seen from **outside**.

| No. | X | Z | For | Opening | Joins |
|---|---|---|---|---|---|
| 1 | 195.45 | 13.3 | USB-C power | 9.55 × 3.75 R1.58 | Motherboard J1901, power input 20 V |
| 2 | 181 | 17.1 | DC jack | 9.6 × 11.6 | Motherboard J1902, 12 to 24 V, centre + |
| 3 | 160.5 | 28.5 | RS-232 (DE-9) | D 20.24 × 10.28 R3.6 | DE-9 socket, screwed on from inside, ribbon cable to the HALL Board |
| 4 | 173 | 28.5 | DE-9 screw | d3.3 | screw of the DE-9 socket |
| 5 | 148 | 28.5 | DE-9 screw | d3.3 | screw of the DE-9 socket |
| 6 | 158.85 | 15.65 | USB-A | 15.1 × 7.6 R2 | Motherboard J1905, named HDD |
| 7 | 117 | 15.65 | USB-A | 15.1 × 7.6 R2 | Motherboard J1906, named USB 2 |
| 8 | 99 | 15.65 | USB-A | 15.1 × 7.6 R2 | Motherboard J1907, named USB 1 |
| 9 | 131 | 26.3 | Relay outputs | 22 × 11.85 R0.7 | HALL Board J604, 6 poles |
| 10 | 108.02 | 26.3 | Contact inputs | 15 × 11.85 R0.7 | HALL Board J603, 4 poles |
| 11 | 60.2 | 18.35 | Network (RJ45) | 16.64 × 14.1 | Motherboard J501 |
| 12 | 41.35 | 13.3 | USB-C laptop | 9.55 × 3.75 R1.58 | Motherboard J403, audio in from the laptop |
| 13 | 30 | 12.55 | RESET pin hole | d2, C0.3 outside | Motherboard SW101 |
| 14 | 194 | 94.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 15 | 166 | 94.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 16 | 138 | 94.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 17 | 110 | 94.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 18 | 82 | 94.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 19 | 54 | 94.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 20 | 166 | 60.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 21 | 138 | 60.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 22 | 110 | 60.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 23 | 82 | 60.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 24 | 54 | 60.5 | XLR | d23.6 | XLR socket, 2 M3 screws |
| 25 | 194 | 60.5 | DMX (XLR-5) | d23.8 | 5-pin XLR socket, 2 M3 screws |
| 26 | 194 | 121.5 | Antenna (SMA) | d6.5 | SMA socket |
| 27 | 166 | 121.5 | Antenna (SMA) | d6.5 | SMA socket |
| 28 | 82 | 121.5 | Antenna (SMA) | d6.5 | SMA socket |
| 29 | 54 | 121.5 | Antenna (SMA) | d6.5 | SMA socket |
| 30 | 166 | 113 | IN1 light | d3.2 | light fibre 3 mm, centred above input 1 (hole 15) |
| 31 | 194 | 113 | IN2 light | d3.2 | light fibre 3 mm, centred above input 2 (hole 14) |
| 32 | 166 | 42.5 | IN3 light | d3.2 | IN3 LED in its clip |
| 33 | 220.5 | 28 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| 34 | 220.5 | 116 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| 35 | 9.5 | 28 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| 36 | 9.5 | 116 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| V | 22.5 | 35 to 107 | vents | 13 × (14 × 3), 6 apart | air beside the Power Board |

- Centres ±0.1. Openings 1, 2, 3 and 6 to 12: size +0.1/0, never smaller.
- **Sockets level with the outside:** the fronts of the seven Motherboard sockets (openings 1, 2, 6, 7, 8, 11 and 12) stand in their openings, 0.2 behind the outside face. Inside edge of these openings: 0.5 × 45° chamfer, but 0.1 on the top edge of the three USB-A openings. Openings 2 and 11 have small corner reliefs, diameter 1.4, for the square corners of the sockets.
- Opening 3: D shape, wide side up, sides 10°, 18.86 wide over the round corners, 0.5 × 45° chamfer on the inside edge. Around it, from outside, one recess 31.59 × 6.60 with round ends, 1.0 +0.05/0 deep: 1.0 of metal stays under the two screw posts. Its two screw holes (openings 4 and 5) are 3.3 wide, so that the posts follow the inserts of the socket.
- Each XLR hole has 2 M3 threads, 19 × 24 apart. Seen from outside: upper left and lower right. KEEP BARE: plug or mask them during anodising, so that the bare thread joins the socket to the case electrically.
- Antenna holes: counterbore 12 × 2 from inside, 2.0 of wall left.
- **Power goes in only through the Motherboard** (openings 1 and 2). The power inputs of the HALL Board (J605 and J607) have no opening: the inputs of the Motherboard replace them.
- Keys: 4, 6.0 -0.05/-0.10 tall, 3 high. They sit in the rod channels of the side walls. Pins: 10, diameter 5 -0.02/-0.05, 3 high, position ±0.05.
- Case bonding: 2 bosses with M3 blind threads (drill 2.5 × 5.5, thread 4.5) at X 207 Z 22 and X 22 Z 20. KEEP BARE: plug or mask during anodising.
- IN3 clip: M2.5 blind thread (drill 2.05 × 3.0) at X 157 Z 43.
- Pocket behind the lower openings: 2.0 ±0.05 of skin, with small extra reliefs at the solder pins of the Motherboard, their corners R1.
- 9 raised icons, 0.8 deep pockets 9 × 7: power USB-C, DC jack, RS-232, USB-A (three, one under each socket), network, audio in, RESET.
- Laser marking after anodising: file `CASE-BP-DE9L-MP_v1.0.0-rc.1_engraving.dxf`, with the legend (8 lines, top left), 23 names at the sockets and the title "EcoFrames Inclusia Hub" (letters 3.2 high) with "Hardware Version rc1" (2.2 high) under it, above NETWORK. The names of the lowest row of sockets (AUDIO IN, NETWORK, USB 1, USB 2, HDD, DC 12-24 V) stand in one line below them; POWER with 20 V 60 W MIN and all other names stand above or beside.
- The USB-C power socket is marked POWER, 20 V 60 W MIN: a smartphone charger is not enough.
- Outside face cosmetic. Anodise rack contact only on the locating bars.

### Serial socket and screws

| Part | Quantity | Part code | For |
|---|---|---|---|
| DE-9 socket, male (pins), for flat ribbon cable (IDC), with 4-40 UNC threaded inserts, 24.99 apart, metal flange sheet up to 0.90 thick | 1 | any part that meets this; reference: TE Connectivity 1658608-4 (not 1658613-4: its holes have no thread) | RS-232 socket on the back panel |
| Female screw post for D-sub, 4-40 UNC, hex 4.75, 4.75 high, thread 7.92, nickel-plated brass | 2 | [NorComp SFSO4401NR](https://content.norcomp.net/rohspdfs/DSubHardware/SFS0-440-Y-NR.pdf) | RS-232 socket on the back panel |

If only a socket with plain holes can be found (for example TE Connectivity 1658613-4): put one small 4-40 UNC nut, 3/16 inch (4.76) across flats, behind its flange on each post, one flat side towards the plug body. A normal 1/4 inch nut does not fit beside the plug body. At least 2.9 of thread stands out behind the flange (calculated).

Maker's torque 0.35 Nm (50 oz-in). No washer under the post: it would lift the cable plug.

### Fitting this panel

- Slide the back panel on straight from behind, before the RS-232 posts, XLR sockets, light fibres and dome nuts are fitted. The seven Motherboard sockets go into their openings with 0.29 to 0.40 of play (calculated): do not force the panel.
- Motherboard screw at board position (4, 116): use a slim 2.0 hex key, 2.4 is free beside it (calculated).
- HALL Board screws: use a driver with a shaft of 6 mm or less.
- Wire the XLR sockets as named on the panel: OUT 1 to OUT 8, IN 1 to IN 3, DMX.
- Try real plugs in all sockets before the box is closed.
- DC plug: up to 11.9 mm outside diameter.

#### Inspection list (first part)

1. Overall 230 × 136, plate 4.0, keys, bars and pins 3.0 high
2. Inside face flat within 0.2 (it closes the side walls)
3. Pins D: d5 -0.02/-0.05, position ±0.05
4. Keys K: 6.0 -0.05/-0.10 tall
5. Openings 1, 2, 3, 6 to 12: size +0.1/0 to the table, never smaller, position ±0.1
6. Skin behind the lower band 2.0 ±0.05
7. 24 XLR threads and 2 boss threads: bare aluminium
8. No break-through at B1, B2 and C
9. Antenna holes: a real SMA socket and nut fit, 2.0 wall
10. 9 icons stand at face level, edges not broken
11. Legend, title and 23 names: right place, right way round, readable
12. Real plugs go in fully: USB-A, USB-C, DC plug (up to 11.9), network, DE-9, both terminals
13. First assembly: real USB-A sockets and plugs in openings 6, 7 and 8 (made for a socket of up to 14.55 × 7.10, the maker's limits)
14. First assembly: all seven sockets stand free in their openings; none presses on the panel
15. Recess S: 1.0 +0.05/0 deep, 1.0 metal left
16. RS-232 posts NorComp SFSO4401NR, 4.75 ±0.25 high, no washer: at the upper limit the cable plug stops 0.21 short (calculated)
17. RS-232 socket: DE-9 male, 4-40 UNC threaded inserts 24.99 apart, flange sheet up to 0.90. Before fitting: each post thread goes up to 7.2 into the socket; the threaded insert must be open at the back or at least that deep, so that the post sits tight on the panel
18. First assembly: a real RS-232 cable screws in and seats fully
