<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# CASE-CGR-P200 v1.0.0-rc.1: Rear card guide

**Status: release candidate v1.0.0-rc.1.**

Holds the rear edge of the seven cards and leads their heat to the left wall.

| | |
|---|---|
| Quantity | 1 |
| Material | Aluminium 6061-T6, CNC machined, hard anodised type III (electrically insulating) |
| Boards | Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; all cards, in any slot |
| Goes with | CASE-SWL-JACK, the Motherboard |
| Files | `CASE-CGR-P200_v1.0.0-rc.1.step`, `CASE-CGR-P200_v1.0.0-rc.1.pdf` |

## Safety and limits

- Fit and heat statements come from the 3D model or from calculation. There are no measured values yet.
- The guide must be hard anodised: a card ground must not touch the case.
- Foot screws M2.5 x 8. A longer screw can reach the bottom of the standoff's thread.
- Set the gap to the wall with shim rings before you tighten the wall screws (see the assembly notes).
- If the drawing or this text differs from the STEP file, the STEP file is right.

## The part in words

- Material: Al 6061-T6.
- Finish: HARD ANODIZING TYPE III (electrically insulating), whole part, no bead blasting. Thickness 25 to 50 um, any colour. Sizes on this sheet count BEFORE anodising.
- General tolerance ISO 2768-m. Break sharp edges 0.2 unless modelled. Units: mm.
- Threads are modelled as tap-drill holes; thread size and depth per this sheet. Positions are hole centres from the part's lower-left corner.
- REAR CARD GUIDE: 7 card grooves 2.4 +0.05/0 wide, R1 at the bottom, chamfer 0.5 at the entries. Groove positions +/-0.1.
- The left end face (X0) carries a heat pad: flat within 0.05, no marks, no burr.
- 2x d4.0 THROUGH the wall end at Y10 Z44.4, Y10 Z72.4, each with a round pocket d8 from the inside: flat floor for a washer, 0.8 +0.1/0 of metal left under it, no burr.
- 2x M2x0.4 BLIND from the top at X1.85 Y4.9, X1.85 Y15: drill d1.6 x 7, thread 5.5 (+0.5/0): plug or mask during anodising.
- 2x FOOT, each with a d2.7 hole THROUGH at X8.25 Y8.5, X128.25 Y8.5 for an M2.5 screw: contact ring d4.8, relieved 0.3 round it, per STEP. The two contact rings in one plane within 0.05. Screw seat over the foot flat, no burr.
- No bare spot: all faces anodised, also the screw seats and the rings under the feet.
- Inside corners at the two feet, up to 4 deep: the cutter radius may stay, R1.0 at most. All other corners per STEP.
- Thin edges at the feet and grooves: break 0.1 to 0.2 by hand, no burr (they stand over a circuit board).
