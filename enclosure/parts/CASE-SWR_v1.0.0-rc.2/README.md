<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# CASE-SWR v1.0.0-rc.2: Right side wall (cools the Power Board)

**Status: release candidate v1.0.0-rc.2.**

The right wall. The Power Board and the fan sit on it; fins outside.

| | |
|---|---|
| Quantity | 1 |
| Material | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| Boards | Power Board; Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 |
| Goes with | the lid, the floor, both panels, the fan |
| Files | `CASE-SWR_v1.0.0-rc.2.step`, `CASE-SWR_v1.0.0-rc.2.pdf` |

## Safety and limits

- Fit and heat statements come from the 3D model or from calculation. There are no measured values yet.
- The heat result of this wall is calculated, not measured. A bench test can still change the fins.
- Scrape the five bare rings under the Power Board at assembly (see the text below).
- If the drawing or this text differs from the STEP file, the STEP file is right.

## The part in words

Quantity 1. It carries the Power Board and the fan on the inside and cools the Power Board with fins on the outside. Outside size 138 x 136 x 14.0.
For the boxes with the Motherboard v1.0.0-rc.2, with the 8-inch screen.

Positions: Y from the front end face of the wall, Z from the underside. In the drawing's view of the inner face, the front end is on the right.

- Section 14 x 136, length 138 ±0.05. Both side walls equal in length within 0.05, end faces flat and square (0.05).
- Outer long edges R10. Plate grooves 2.7 +0.1/0 wide, 7 deep, 1.4 ±0.05 from the top and bottom faces, on the inner face.
- Tie-rod channels: open slots 6.6 wide on the inner face, full length, centred at Z 28 and Z 116, floor 6.2 from the outer face.
- Dowel holes: 5 in each end face, diameter 5.1 +0.05/0, 3.5 deep, 7 from the outer face, at Z 44, 60, 76, 92 and 108, position ±0.05. At the front end, the hole at Z 108 meets the end of screw hole 11. This is by design.
- **Finish:** anodise the whole wall, inner face too. There is no masked area. Only the thread in hole 12 stays bare: plug or mask it during anodising.
- **Bare spots, made by hand at assembly:** scrape a ring of about 7 mm down to bare metal round holes 1 to 5, under the steel spacers. They join the wall to the Power Board electrically. One good spot is enough. If a small M2.5 thread is tight after anodising, clean it with a hand tap.
- Fins on the outside: 12 vertical slots, 5 wide with round ends, 10 deep, 8 apart, first slot at Y 17, last at Y 105. Their lengths follow an audio waveform, see the STEP file. Behind the slots stay 4.0 of metal, but only 1.0 where the last slot lies over pocket C.

Threads in the inner face, all blind, position ±0.1:

| No. | Y | Z | Thread | Drill | Thread depth | For |
|---|---|---|---|---|---|---|
| 1 | 109.5 | 12.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | Power Board |
| 2 | 76.5 | 12.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | Power Board |
| 3 | 17.5 | 12.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | Power Board |
| 4 | 109.5 | 104.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | Power Board |
| 5 | 64.5 | 104.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | Power Board |
| 6 | 17.5 | 104.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | Power Board and fan |
| 7 | 17.5 | 22.4 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | fan |
| 8 | 100 | 22.4 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | fan |
| 9 | 100 | 104.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | fan |
| 10 | 4 | 34.5 | M3x0.5 | 2.5 x 6.5 | 5 | screen clamp |
| 11 | 4 | 108.5 | M3x0.5 | 2.5 x 6.5 | 5 | screen clamp |
| 12 | 125 | 17 | M3x0.5 | 2.5 x 6.5 | 5.5 | case bonding, KEEP BARE: plug or mask during anodising |
| 13 | 130 | 38 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | spare, for a wider Power Board |
| 14 | 130 | 104.9 | M2.5x0.45 | 2.05 x 6.5 | 5.5 | spare, for a wider Power Board |

Pockets in the inner face, corners R1, size and depth +0.1/0. They give room to the solder pins of the Power Board:

| Pocket | Y | Z | Depth | Power Board connector |
|---|---|---|---|---|
| A | 20.5 to 74 | 10.4 to 17.9 | 3.5 | J4 |
| B | 105 to 111.9 | 30.4 to 51.4 | 3 | J3 |
| C | 105.5 to 112.6 | 77.7 to 89.4 | 3 | J2 |
| D | 105.5 to 112.6 | 90.2 to 102 | 3 | J1 |
| E | 125 to 133 | 44 to 100 | 3 | spare, for a wider Power Board |

**Room for a wider Power Board.** Today's board is 100 wide. A later board can be up to 120 wide, 20 more towards the back (Y 13.5 to 133.5, same height). It must leave the lower rear corner free (Y above 120, Z below 22) for the case bonding screw, use holes 13 and 14, and keep the solder pins of its rear connectors over pocket E. A wider board needs its own fit and heat check (OPEN).

- Outside faces cosmetic. Anodise rack contact only on hidden faces: in a tie-rod channel.

### Fitting this wall

- Before the gap pad goes on: scrape the five bare rings round holes 1 to 5 and wipe the dust away. Put the pad straight on the anodised wall, not on "the bare area".
- If hole 12 came back anodised, clean its thread with a hand tap until the metal is bare.
- After the box is closed, power off, measure from the floor to Motherboard ground: less than 1 ohm. A higher value means the bare rings do not make contact.
- Screws at the clamps: M3 x 10, not longer. A longer screw can reach the upper dowel.
- To take this wall off later: it does not slide out to the rear, because the Power Board is plugged sideways into the Motherboard. Take off the lid, unplug the leads to the Power Board and the fan, take out the tie rods, take off both panels, then pull the wall straight out to the side (from the positions in the 3D model; try it at the first assembly).

### Inspection list (first part)

| No. | Size | Nominal | Tolerance |
|---|---|---|---|
| 1 | Length, and equal to the left wall | 138 | ±0.05, equal within 0.05 |
| 2 | End faces flat and square | — | 0.05 |
| 3 | Thickness | 14 | ISO 2768 medium |
| 4 | Plate grooves | 2.7 wide, 7 deep | width +0.1/0 |
| 5 | Dowel holes | 5.1 x 3.5 | +0.05/0, position ±0.05 |
| 6 | Holes 1 to 9, 13 and 14 | position per table, thread depth 5.5 | ±0.1 |
| 7 | Pockets A to E | place and depth per table | +0.1/0 |
| 8 | Rib between pockets C and D | 0.8 | at least 0.7 |
| 9 | Hole 12 | bare thread | — |
