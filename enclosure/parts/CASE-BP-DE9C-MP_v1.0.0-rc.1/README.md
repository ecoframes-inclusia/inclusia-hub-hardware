<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# CASE-BP-DE9C-MP v1.0.0-rc.1: Back panel for HALL Board v1.0.0-rc.2

**Status: release candidate v1.0.0-rc.1.**

The back of the case, with all its sockets.

| | |
|---|---|
| Quantity | 1 |
| Material | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| Boards | Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; HALL Board v1.0.0-rc.2 only |
| Goes with | both side walls, lid, floor |
| Files | `CASE-BP-DE9C-MP_v1.0.0-rc.1.step`, `CASE-BP-DE9C-MP_v1.0.0-rc.1.pdf`, `CASE-BP-DE9C-MP_v1.0.0-rc.1_engraving.dxf` |

## Safety and limits

- Fit and heat statements come from the 3D model or from calculation. There are no measured values yet.
- Fits only HALL Board v1.0.0-rc.2: the serial socket is on the HALL Board. The lower openings of the two back panels differ.
- Power goes in only through the Motherboard (USB-C or DC socket). There is no opening for the HALL Board's power inputs.
- A DC plug can be up to 11.9 mm outside diameter.
- If the drawing or this text differs from the STEP file, the STEP file is right.

## The part in words

Quantity 1. For the boxes with these two boards, with the 8-inch screen.

**Fits only** HALL Board v1.0.0-rc.2 with the serial socket at x 103.00 and its shell on CHASSIS_DE9 (files of 24 December 2026 or later), and Motherboard v1.0.0-rc.2 with its seven rear sockets level with this panel. On a HALL Board made from earlier files the serial socket sits 2.0 beside the opening and its shell is on the circuit ground: do not combine them.

How to recognise the right Motherboard: the fronts of the seven rear sockets stand 2.5 over the board edge. On a board from earlier files they end at the edge: do not combine them. The date alone is not enough, the earlier files are also from 24 December 2026.

Outside size 230 × 136 × 4, with bars, keys and pins 3 high on the inside. Aluminium 6061, bead blasted, black matte anodised. Mass about 0.25 kg.

Positions: X and Z from the lower left corner, seen from **outside**.

| No. | X | Z | For | Opening | Joins |
|---|---|---|---|---|---|
| 1 | 195.45 | 13.3 | USB-C power | 9.55 x 3.75 R1.58 | Motherboard J1901, power input 20 V. Name: POWER |
| 2 | 181 | 17.1 | DC jack | 9.6 x 11.6, note 4 | Motherboard J1902, 12 to 24 V, centre +. Name: DC 12-24 V |
| 3 | 108 | 30.49 | RS-232 (DE-9) | D 18.7 x 10 R3.6, note 1 | HALL Board J602, on the board itself. Name: RS-232 |
| 4 | 120.5 | 30.49 | DE-9 post | d3.3, recess S | screw post of J602, from outside |
| 5 | 95.5 | 30.49 | DE-9 post | d3.3, recess S | screw post of J602, from outside |
| 6 | 158.85 | 15.65 | USB-A | 15.1 x 7.6 R2 | Motherboard J1905. Name: HDD |
| 7 | 117 | 15.65 | USB-A | 15.1 x 7.6 R2 | Motherboard J1906. Name: USB 2 |
| 8 | 99 | 15.65 | USB-A | 15.1 x 7.6 R2 | Motherboard J1907. Name: USB 1 |
| 9 | 137.5 | 26.22 | Relay outputs | 21.69 x 11.7, note 4 | HALL Board J604, 6 poles. Name: RELAY OUT |
| 10 | 82 | 26.22 | Contact inputs | 14.69 x 11.7, note 4 | HALL Board J603, 4 poles. Name: CONTACT IN |
| 11 | 60.2 | 18.35 | Network (RJ45) | 16.64 x 14.1, note 4 | Motherboard J501. Name: NETWORK |
| 12 | 41.35 | 13.3 | USB-C laptop | 9.55 x 3.75 R1.58 | Motherboard J403. Name: AUDIO IN |
| 13 | 30 | 12.55 | RESET pin hole | d2, C0.3 outside | Motherboard SW101 |
| 14 | 194 | 94.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: IN 2 |
| 15 | 166 | 94.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: IN 1 |
| 16 | 138 | 94.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 4 |
| 17 | 110 | 94.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 3 |
| 18 | 82 | 94.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 2 |
| 19 | 54 | 94.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 1 |
| 20 | 166 | 60.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: IN 3 |
| 21 | 138 | 60.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 8 |
| 22 | 110 | 60.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 7 |
| 23 | 82 | 60.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 6 |
| 24 | 54 | 60.5 | XLR | d23.6, note 2 | XLR socket, 2 M3 screws. Name: OUT 5 |
| 25 | 194 | 60.5 | DMX (XLR-5) | d23.8, note 2 | 5-pin XLR socket, 2 M3 screws. Name: DMX |
| 26 | 194 | 121.5 | Antenna (SMA) | d6.5, note 3 | SMA socket, no name |
| 27 | 166 | 121.5 | Antenna (SMA) | d6.5, note 3 | SMA socket, no name |
| 28 | 82 | 121.5 | Antenna (SMA) | d6.5, note 3 | SMA socket, no name |
| 29 | 54 | 121.5 | Antenna (SMA) | d6.5, note 3 | SMA socket, no name |
| 30 | 166 | 113 | IN1 light | d3.2 | light fibre 3 mm, input 1 |
| 31 | 194 | 113 | IN2 light | d3.2 | light fibre 3 mm, input 2 |
| 32 | 166 | 42.5 | IN3 light | d3.2 | IN3 LED in its clip |
| 33 | 220.5 | 28 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| 34 | 220.5 | 116 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| 35 | 9.5 | 28 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| 36 | 9.5 | 116 | Tie rod M4 | d4.5 | tie rod, dome nut outside |
| V | 22.5 | 35 to 107 | vents | 13 × (14 × 3), 6 apart | air beside the Power Board |

- Centres ±0.1. Openings 1, 2, 3 and 6 to 12: size +0.1/0, never smaller. They follow the sockets, 0.25 to 0.40 larger all round.
- Opening 3: D shape, wide side up, sides 10°, 18.7 wide over the round corners.
- Recess S round openings 3 to 5, from outside: two round seats of diameter 8.5 on the post holes, joined by a slot 8.5 high, 1.42 +0.05/0 deep. 0.82 of metal stays under the posts. **The two seats stay bare aluminium:** keep them bare, mask them during anodising.
- Frame F on the inside round opening 3: 0.24 higher than the pocket floor.
- Openings 2, 9, 10 and 11 have small reliefs of diameter 1.4 at the four corners.
- Inside edges of the seven Motherboard openings: slope 0.5, only 0.1 above the USB-A openings.
- Each XLR hole has 2 M3 threads, 19 × 24 apart. Seen from outside: upper left and lower right. Keep the threads bare: plug or mask them during anodising.
- Antenna holes: counterbore 12 × 2 from inside, 2.0 of wall left.
- **Power goes in only through the Motherboard** (openings 1 and 2). The power inputs of the HALL Board (J605 and J607) have no opening.
- Keys: 4, 6.0 -0.05/-0.10 tall, 3 high. Pins: 10, diameter 5 -0.02/-0.05, 3 high, position ±0.05.
- Case bonding: 2 bosses with M3 blind threads (drill 2.5 × 5.5, thread 4.5) at X 207 Z 22 and X 22 Z 20. Keep the threads bare: plug or mask them during anodising.
- IN3 clip: M2.5 blind thread (drill 2.05 × 3.0) at X 157 Z 43.
- Pocket behind the lower openings: 2.0 ±0.05 of skin.
- 9 raised icons, 0.8 deep pockets 9 × 7: power USB-C, DC jack, USB-A under HDD, USB-A / RS-232 / USB-A under USB 1 and USB 2, network, audio, RESET.
- Laser marking after anodising: legend, connector names and the title "EcoFrames Inclusia Hub, Hardware Version rc2", 25 text lines and the legend, file `CASE-BP-DE9C-MP_v1.0.0-rc.1_engraving.dxf`, page 4 of the drawing.
- Outside face cosmetic. Anodise rack contact only on the locating bars.

### Fitting this panel

1. Motherboard in. Its screw at board position (4, 116), beside the DC jack, has only 2.4 free: use a slim 2.0 mm key. HALL Board on, its screws loose. The serial socket must be soldered in before its posts come out: they also hold its front plate.
2. Slide the back panel on. XLR sockets are not fitted yet.
3. Put the shims in the gap at the serial socket, then the two posts from outside, finger-tight. Keep at least 0.1 of gap filled: do not pull the socket to the panel.
4. Tighten the HALL Board screws from above, lid off, with a straight driver of 6 mm or less. The posts stay finger-tight: no pull on the solder joints of the socket.
5. Fit the XLR sockets last.
6. **Take the two posts out before the panel comes off.**

#### Inspection list (first part)

1. Overall 230 x 136, plate 4.0, keys, bars and pins 3.0 high
2. Inside face flat within 0.2 (it closes the side walls)
3. Pins D: d5 -0.02/-0.05, position ±0.05
4. Keys K: 6.0 -0.05/-0.10 tall
5. Openings 1, 2, 3, 6 to 12: not smaller than the table, position ±0.1
6. Skin behind the lower band 2.0 ±0.05
7. Recess S: 1.42 +0.05/0 deep, 0.82 metal left under the posts, seats d8.5 bare (they carry the case contact)
8. 24 XLR threads and 2 boss threads: bare aluminium
9. No break-through at B1, B2 and C
10. Antenna holes: a real SMA socket and nut fit, 2.0 wall
11. 9 icons stand at face level, 1.0 of metal between the three under USB 1 and USB 2
12. Laser marking: legend and 25 text lines, right place, right way round, readable
13. First assembly: all sockets pass their openings without touching; fronts 0.2 behind the outside face
14. First assembly: DC plug goes fully home, no play, not warm at full current
15. First assembly: the thread of the RS-232 posts must reach at least 1.3 mm through panel and shims into the socket; shims fill the gap to the socket (0.48 nominal). If not: other 4-40 UNC posts, hex part not over 4.80 long
16. First assembly: the RS-232 posts unscrew by hand tool, and both screw locks are joined through the shell of the socket (below 1 ohm)
17. First assembly: a real RS-232 cable screws in and seats fully
