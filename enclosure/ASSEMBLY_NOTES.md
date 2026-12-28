<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Assembly notes for this set

**Status: release candidate.** These steps come from the 3D model. Points marked OPEN are still to be checked on a real unit.

Use these notes together with the assembly guide of the case release v1.0.0-rc.1 ([ASSEMBLY_GUIDE.md](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/blob/v1.0.0-rc.1/enclosure/ASSEMBLY_GUIDE.md)). Read [SAFETY_AND_MOUNTING.md](SAFETY_AND_MOUNTING.md) first. **Where the two differ, these notes count.** Its pictures show the earlier parts.

Directions: **front** = screen side. **Left** and **right** = seen from the front. Sizes are in millimetres.

## Step 1. Floor (CASE-BT-P200)

- Cooling block CASE-PED: 2 countersunk screws M3 x 6 from below, not longer.
- 15 spacers, 6 high, round (5.0 at most) or hex 4.5. **Not hex 5.** 4 nylon pillars.
- The bonding points and their leads are as in the guide, except points 8 and 9 (see step 4).

## Step 2. Motherboard, left wall and card guides

1. Motherboard: 7 screws **M2.5 x 4**, no washers. Leave the 4 places under the guide feet and the 4 places of the HALL Board.
2. Slide the left wall (CASE-SWL-JACK) on, with wave strips and gel.
3. Set the two card guides on the board. 4 screws **M2.5 x 8** through the guide feet, 0.35 Nm, **without** the pad.
4. With a feeler gauge, measure the gap between guide and wall at each of the 4 wall screw places.
5. Take the guides out. At each wall screw place shim rings that add up to the gap, never more (the rings go in steps of 0.1).
6. Cut the gap pad: for a gap of 0.30 to 0.45 use the 0.5 sheet, for 0.45 to 0.90 the 1.0 sheet, for 0.90 to 1.35 the 1.5 sheet. Cut a hole of 8 round each screw. Under 0.30: stop, the parts don't fit as designed.
7. Guides back in: foot screws first (0.35 Nm), then the 4 wall screws (0.4 Nm) with washers and thread locker.
8. Over 90 percent of the heat to the wall goes through the front guide (calculated): its pad must lie flat and be pressed.
9. One dot of polyimide tape over each of the 2 rear screw heads.
10. Glue the slot labels (CASE-LBL-SLOTS) on the front guide, one beside each slot. Slot 1 is next to the left wall.

## Step 3. Right wall, Power Board, fan and HALL Board

- The right wall CASE-SWR is anodised all over. Scrape the five small rings bare (see its README).
- HALL Board: 4 spacers, 11 high, and 4 screws M2.5 x 6.
- Fan spacers: nylon washers must be used at board position (13.5, 13.5); brass only at (96, 96).

## Step 4. Front panel and screen

- Fit the infrared receiver as in the README of CASE-FP-8IN.
- The 4 printed clamps: M2.5 x 6 to the screen, M3 x 10 to the side walls, not longer.
- **Point 9 is not where the guide shows it.** It is now on the inside of the front panel **above the screen**, 47 from the left edge seen from the front, in the floor of the back cavity. There is no thread at the lower inside edge.
- Bonding lead between points 8 and 9: flat braid **in a sleeve**, **180 long** (estimated; the guide says 80). It runs from the floor up behind the screen. Screw at point 9: M3 x 5, not longer, with a toothed washer.
- The lead of the infrared receiver runs past point 9: keep it out from under the ring and the screw.
- OPEN: the run of the bonding lead next to the screen's cables, to be checked on a real unit. The sleeve must be whole: a bare braid can short the screen or a board.

## Step 5. Cards and leads

- **Any card fits in any slot.** The Audio IN Card must be in slot 1 only if you want its three input lights at the back; then fit the fibre clip (CASE-FTC-P200) and the IN3 light (CASE-L3C). With another card in slot 1, leave them out.
- Fit the headset jack into its bush CASE-JKB, and the bush into the left wall from inside, with 2 screws M2.5 x 5.
- Plug the receiver lead into J604 on the P4 Card before that card goes into its slot.
- Screen and power leads to the cards: see the documents of those cards. OPEN: the length of the screen's flat cable if the P4 Card is in slot 1.
- Card slots, front guide: glue the soft pad to the slot face, put the card in, then push the wave strip in from above. Take the strip out before the card. **Never fit the pad without the strip.**

## Step 6. Back panel and lid

- Follow "Fitting this panel" in the README of your back panel.
- OPEN: the lid slides in from the back, so the leads to the back panel need spare length at that moment.
- Buttons are at the front right of the lid (CASE-TP-BTNR).

## Taking it apart

As in the guide. With CASE-BP-DE9C-MP, take the two serial posts out before the panel comes off.
