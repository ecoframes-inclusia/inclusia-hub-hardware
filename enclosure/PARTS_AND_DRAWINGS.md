<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Parts and drawings in words

**Status: release candidate, under development.**

The drawings (PDF) are pictures, so a screen reader can't read them. This page says the same in text. **If a drawing or this page differs from the STEP file, the STEP file is right.** Tell us about the difference.

## How to read this page

- All sizes are in millimetres. "X, Y, Z" are distances from the corner named in the text.
- "M3x0.5" is a thread: 3 wide, 0.5 per turn. "Blind" means that the hole has a floor. "Through" means that it goes all the way.
- "+0.1/0" means: up to 0.1 bigger, never smaller. No tolerance given: ISO 2768 medium.
- "Tap after anodising" means: cut the thread after the black finish, so that the metal in it is bare and conducts.
- "Cosmetic" faces are visible: no clamp marks, no scratches.
- Finish of every part: see [MANUFACTURING.md](MANUFACTURING.md).

## Front panel (`front_panel`)

Quantity 1. It holds the screen. It is a wedge: the back is upright, the front leans back by 7.5 degrees. Outside size 230 x 136 x 32.8.

- WEDGE BLOCK: rear face vertical, front face sloped 7.5 degrees (see ISO view). All face features (window, glass pocket, marking) are; perpendicular to the SLOPED face; dimensions in the face plane per STEP.
- Overall 230 x 136 x 12 (+3 locating bars), corners R10.
- FRONT FACE IS COSMETIC (A-surface): no clamp/tool marks, no rack marks.
- Front perimeter chamfer 0.8x45; window chamfer 1.2x45.
- Glass pocket 194.4 x 119.4 +0.1/0, floor 2.5 from front face, R2 corner reliefs.
- Locating bars (rear): 3.0 wide, outer faces -0.05/-0.15 (slide inside plates).
- Side-wall dowels (rear): 10x diameter 5 -0.02/-0.05 x 3 high, position ±0.05.
- Side-wall keys (rear): 4x 6.4 -0.05/-0.10 tall x 3 high, R0.5, joined to the side locating bars; M4 holes drilled THROUGH the keys (per STEP).
- THREADS (blind, from REAR face; X/Z in FRONT-view datum): M4x0.7 thread depth 7, drill diameter 3.3 x 12 at X9.5 Z28 (from key top); M4x0.7 thread depth 7, drill diameter 3.3 x 12 at X9.5 Z116 (from key top); M4x0.7 thread depth 7, drill diameter 3.3 x 12 at X220.5 Z28 (from key top); M4x0.7 thread depth 7, drill diameter 3.3 x 12 at X220.5 Z116 (from key top)
- LASER MARKING after anodize (see page 2, 1:1 vector artwork): 'EcoFrames Inclusia Hub', filled, box X86.08-144.12 Z3.67-7.76. Result: bright aluminium letters on the anodized face.
- CASE BONDING: the 4x M4 rod threads: TAP AFTER ANODISING (bare thread = electrical contact). 1x M3x0.5 BLIND, vertical, in the lower inside edge at X47, 7 in front of the rear face: spot face diameter 8.5 at Z4.9, drill 2.5 x 3.9 (1.0 skin to the underside, NO break-through), thread 3: TAP AFTER ANODISING.

## Back panel (`back_panel`)

Quantity 1. It carries all sockets. Outside size 230 x 136 x 7.0. It is made for the HALL Board v1.0.0-rc.1 and does not fit the HALL Board v1.0.0-rc.2 (see [README.md](README.md)).

- Overall 230 x 136 x 4 (+3 locating bars).
- 4x diameter 4.5 through (M4 tie-rods, dome nuts outside): at X9.5 Z28 (OUTSIDE-view datum, mirror of front); at X9.5 Z116 (OUTSIDE-view datum, mirror of front); at X220.5 Z28 (OUTSIDE-view datum, mirror of front); at X220.5 Z116 (OUTSIDE-view datum, mirror of front)
- Side-wall dowels (inside): 10x diameter 5 -0.02/-0.05 x 3 high, position ±0.05.
- Side-wall keys (inside): 4x 6.4 -0.05/-0.10 tall x 3 high, R0.5; the diameter 4.5 rod holes go through the keys.
- 11x XLR D-size cut-out diameter 23.6 through + 2x M3x0.5 THREAD through (drill 2.5, diagonal 19 x 24 as Neutrik's STEP), per STEP. DMX XLR-5: diameter 23.8, same 2x M3. ALL 24 XLR THREADS: TAP AFTER ANODISING (bare thread = electrical contact). No masking under the flanges.
- 4x diameter 6.5 through (SMA bulkheads at Z 121.5, centred above the outer 2 XLR columns each end). each with a diameter 12 x 2 deep counterbore from INSIDE (2.0 wall for the SMA-K nut + mating thread; test-fit an antenna on the first panel).
- LOWER BAND (inside view, left to right), all through, per STEP. TIGHT OPENINGS, size +0.2/0 (never smaller). Centres X / Z from the OUTSIDE-view datum: Serial DE-9: D shape 18.86 x 10.28, R3.6, sides 10 degrees, wide side up, 0.8 x 45 chamfer on the INSIDE edge, X162 Z27 + 2x diameter 3.1, 24.99 apart; terminals 22 x 12 at X131 and 15 x 12 at X108.02, Z26.22, corners R0.7 (not bigger), no notches; DC jack diameter 12.5 at X91.57 Z30.74 + GUIDE SLEEVE inside: wall 1.2, to 7 from the outside face; USB-C power 13 x 7.2 R1 at X77.55 Z25.84; RJ45 16.24 x 13.7 R0.7 at X60.2 Z18.35; USB-C laptop 9.2 x 3.5 R0.7 at X41.35 Z13.25. Both connector fronts end in the outer face plane (0.2 behind it); the plug lies on the face. diameter 2 RESET pin hole (paperclip) with 0.3 chamfer OUTSIDE. From INSIDE one pocket R2 leaving 2 skin behind the band.
- 3x diameter 3.2 through (phantom-power light pipes, 3 mm fibre).
- 6x tactile port icon: pocket 9 x 7.6 R1.5, 0.8 deep from OUTSIDE, icon left standing at face level (inner corners R0.65), per STEP.
- LASER MARKING (after anodising): port legend top middle, back_panel_engraving.dxf (OUTSIDE view).
- 12x horizontal vent slot 14 x 3 (R1.5 ends) through, beside the power board (inside view right).
- Outside face cosmetic.
- IN3 panel LED in the diameter 3.2 hole at (-51.0, 42.5); M2.5x0.45 BLIND thread from INSIDE at (-42.0, 43.0) (drill 2.05 x 3.0, thread 2.5, 1.0 skin to the outside face - NO break-through).
- CASE BONDING: 2x inside boss diameter 9 x 3 with M3x0.5 BLIND (drill 2.5 x 5.5, 1.5 skin, thread 4.5) at X207 Z22 and X22 Z20 (OUTSIDE-view datum): TAP AFTER ANODISING (bare thread = electrical contact).

## Left side wall (`side_wall_L`)

Quantity 1. It carries the headset jack and both card guides. Outside size 138 x 136 x 14.0.

- LEFT wall (seen from the front): carries the headset jack.
- Constant section 14 x 136, length 138 ±0.05; BOTH walls equal length within 0.05, end faces flat and square (0.05).
- Outer long edges R10. Plate grooves 2.7 +0.1/0 wide, 7 deep, 1.4 ±0.05 from top/bottom faces (inner face).
- Tie-rod channels: open slots 6.6 wide on the inner face, full length, centred Z 28 / 116 from bottom, floor 6.2 from the outer face.
- DOWEL HOLES: 5x diameter 5.1 +0.05/0 x 3.5 deep in EACH end face, 7 from outer face, Z 44 / 60 / 76 / 92 / 108 from bottom, position ±0.05.
- SCREEN CLAMPS: 2x M3x0.5 thread depth 5, drill diameter 2.5 x 6.5 in the INNER face, per STEP.
- HEADSET JACK (this wall only): diameter 6.5 +0.1/0 through, 0.3x45 outside chamfer; from the INNER face a 13 x 14 R2 pocket leaving 2 skin; 2x M2.5x0.45 thread depth 5 (drill 2.05 x 6) beside it, per STEP.
- CARD GUIDES: 4x M3x0.5 thread depth 5.5 (drill 2.5 x 6.5) in the INNER face, per STEP.
- No fins on this wall.
- CASE BONDING: 1x M3x0.5 BLIND in the INNER face, 13 from the rear end, Z17 from the bottom: drill 2.5 x 6.5, thread 5.5: TAP AFTER ANODISING (bare thread = electrical contact).
- Outside faces cosmetic.  Anodize rack contact ONLY on hidden faces: in a tie-rod channel.

## Right side wall (`side_wall_R`)

Quantity 1. It cools the Power Board. It has fins outside. Outside size 138 x 136 x 14.0.

- RIGHT wall (seen from the front): power board + fan inside, fins outside.
- Constant section 14 x 136, length 138 ±0.05; BOTH walls equal length within 0.05, end faces flat and square (0.05).
- Outer long edges R10. Plate grooves 2.7 +0.1/0 wide, 7 deep, 1.4 ±0.05 from top/bottom faces (inner face).
- Tie-rod channels: open slots 6.6 wide on the inner face, full length, centred Z 28 / 116 from bottom, floor 6.2 from the outer face.
- DOWEL HOLES: 5x diameter 5.1 +0.05/0 x 3.5 deep in EACH end face, 7 from outer face, Z 44 / 60 / 76 / 92 / 108 from bottom, position ±0.05.
- SCREEN CLAMPS: 2x M3x0.5 thread depth 5, drill diameter 2.5 x 6.5 in the INNER face, per STEP.
- OUTSIDE FINS 'Soundwave A': 12 vertical slots 5 wide (R2.5 ends) x 10 deep, 8 mm pitch, each slot's length per STEP (waveform pattern; 4 mm wall left under the slots). INNER face (power board mounts here): 9x M2.5x0.45 thread depth 5.5 (drill 2.05 x 6.5) (6 board + 3 fan); 4 pockets R1 (3 / 3.5 / 3 / 3 deep) under the board's connector leads, per STEP; mask about 102 x 102 under the board from anodise (bare land for the thermal pad and the 9 steel spacers).
- CASE BONDING: 1x M3x0.5 BLIND in the INNER face, 13 from the rear end, Z17 from the bottom: drill 2.5 x 6.5, thread 5.5: TAP AFTER ANODISING (bare thread = electrical contact).
- Outside faces cosmetic.  Anodize rack contact ONLY on hidden faces: in a tie-rod channel.

## Lid (`top_plate`)

Quantity 1. It carries the two buttons. It slides in the wall grooves. Outside size 213.8 x 137.8 x 4.0.

- Tongue 2.5 -0.05/-0.10 thick, 6 long, on INSIDE half of both long edges.
- Length 137.8 ±0.1.  Width across seam faces ±0.05.
- Outside face cosmetic.  Anodize rack contact ONLY on hidden faces: on a tongue (hidden in the groove).
- 2x button cut-out diameter 22.1 ±0.1 with anti-rotation flat 21.15 ±0.2 (Schurter CPS22), flat toward +X (right), at X/Y per STEP (front-left area). Plate 4 mm (switch allows 6 max).
- CASE BONDING: 1x M3x0.5 BLIND in the INSIDE face at X11.9 Y124.9 (top view): drill 2.5 x 3.0 (1.0 skin, NO break-through), thread 2.2: TAP AFTER ANODISING (bare thread = electrical contact).

## Floor (`bottom_plate`)

Quantity 1. It carries the Motherboard, the cooling block and the feet. Outside size 213.8 x 137.8 x 4.0.

- Tongue 2.5 -0.05/-0.10 thick, 6 long, both long edges.
- THREADS: 4x M4x0.7 THROUGH (drill diameter 3.3), for the feet screws; 19x M2.5x0.45 THROUGH (drill diameter 2.05), for the board standoffs and the 4 pillars.
- 1x diameter 3.2 earth-stud hole.
- Anodize rack contact ONLY on hidden faces: in the earth-stud hole.
- 2x vent slot 4 x 50 (R2 ends) through, under the power board, per STEP.
- 18x inlet slot 4 x 5.5 (R2 ends) through, in a row in front of the card guides, per STEP.
- COOLING BLOCK: 2x diameter 3.4 through + 90 degrees countersink diameter 6.3 from OUTSIDE (M3x6 ISO 7046-1 into the ears of the cooling block), per STEP.
- CASE BONDING: 3x M3x0.5 THROUGH (drill diameter 2.5) at X9.9 Y121.9, X201.9 Y124.9, X38.9 Y5.4 (from the lower-left corner, top view): TAP AFTER ANODISING (bare thread = electrical contact). BARE SEATS: MASK before anodising, INSIDE face diameter 7.0 round 2 of the M2.5 holes, at X191.9 Y121.4 and X186.9 Y17.4; tap these 2 M2.5 threads after anodising.
- All bonding points of the case are shown in the assembly guide.

## Front card guide (`card_guide_front`)

Quantity 1. It holds the front edge of the seven cards and leads their heat to the left wall. Outside size 149.8 x 92.5 x 18.5.

- Card edge guide, ALUMINIUM 6061, HARD ANODISED type III (insulating: card GND must not touch chassis).
- 7x card slot 2.4 +0.05/0 wide x 3 deep, R1 at the bottom, chamfer 0.5 at the slot entries.
- Underside relieved 1.5 (over the Motherboard) except the 2 screw bosses (diameter 2.7 through for M2.5 into the motherboard holes).
- Wall end: flange flat 0.05 (PTM7950 to the left wall), 2x diameter 3.4 THROUGH the 5.0 thick flange, NO thread (M3 x 8 screws into the left wall), per STEP.
- Raised to z 104.1; above the old top only one 6 mm finger per slot (windows between the cards, per STEP). Front screw tab stays at its old height.
- Slot pad: soft gap pad 0.25 compressed, at least 1.5 W/(m·K), NON-SILICONE, on the -x slot face.
- SCREW POCKET over each of the 2 bosses, 3 deep into the strip, from the boss top (4.0) up, open at the top, lower corners R1.5, per STEP. The boss top is the seat of an M2.5 screw head: flat, no burr.
- Round notch diameter 5.5 in the underside, 3 high, over one Motherboard screw head, per STEP.
- Slots S3 + S4 fingers stop at z 102.1 (card z 82) - room under the screen cards' flat cable connector.

## Rear card guide (`card_guide_rear`)

Quantity 1. It holds the rear edge of the seven cards and leads their heat to the left wall. Outside size 149.8 x 92.5 x 18.0.

- Card edge guide, ALUMINIUM 6061, HARD ANODISED type III (insulating: card GND must not touch chassis).
- 7x card slot 2.4 +0.05/0 wide x 3 deep, R1 at the bottom, chamfer 0.5 at the slot entries.
- Underside relieved 0.6 except the 2 screw bosses (diameter 2.7 through for M2.5 into the motherboard holes).
- Wall end: flange flat 0.05 (PTM7950 to the left wall), 2x diameter 3.4 THROUGH the 5.0 thick flange, NO thread (M3 x 8 screws into the left wall), per STEP.
- Raised to z 104.1; above the old top only one 8 mm finger per slot (windows between the cards, per STEP). Front screw tab stays at its old height.
- Slot pad: soft gap pad 0.25 compressed, at least 1.5 W/(m·K), NON-SILICONE, on the -x slot face.
- SCREW POCKET over each of the 2 bosses, 1.8 deep into the strip, from the boss top (4.0) up, open at the top, lower corners R1.2, per STEP. The boss top is the seat of an M2.5 screw head: flat, no burr.
- Round notch diameter 5.5 in the underside, 3 high, over one Motherboard screw head, per STEP. Local underside relief 1.1 high x 4.5 wide, per STEP.
- 2x M2.5x0.45 thread depth 5 (drill 2.05 x 7) DOWN into the wall-flange top for the fibre tip clip, per STEP.
- Slot S1 finger stops at z 40.1 (card z 20) - room for S1's rear XH harness connectors.
- Slot S2 finger stops at z 46.1 (card z 26) - room for S2's rear XH headers.

## Cooling block (`b07_pedestal`)

Quantity 1. It leads heat from the underside of the Motherboard into the floor. Outside size 43 x 27 x 5.15.

- COOLING BLOCK, ALUMINIUM 6061: motherboard underside to gap pad to cooling block to floor plate.
- Body 27 x 27 x 5.15 (height ±0.05); top and base faces flat 0.05, parallel 0.05 (the stack sets the gap-pad compression).
- 2 flange ears 8 out x 9 wide x 3 thick on the X sides, inside corners R1.5.
- 2x M3x0.5 thread THROUGH the ears (drill 2.5), 35 apart on the X axis through the body centre, per STEP.
- The 27 x 27 body stays solid: no holes in the contact face.
- Top face carries a Henkel TGP 3500ULM 1.0 mm gap pad 27 x 27 (0.85 compressed).
- FINISH: full black anodize like the box, NO masking. Anodize ~15 micrometres at ~0.7 W/(m·K); = ~21 mm²·K/W vs the pad ~240 mm²·K/W: ~0.5 K extra at 5 W over 15 x 15. Not an earth bond (serrated washers).

## Fibre clip, printed (`fibre_tip_clip`)

Quantity 1. It holds the ends of two light fibres in front of the lights on the Audio IN Card. Outside size 35.8 x 14.4 x 13.0.

- 3D PRINTED, PETG or ASA (NON-SILICONE), 100 % infill near the bores. Not machined.
- Holds the IN1/IN2 ESKA CK-120 diameter 3 fibre tips: diameter 3.1 bores, IN1 bore tilted 30 degrees toward +x, per STEP.
- Fixing: 2x M2.5x16 pan head into the rear card guide's flange top.

## Light clip, printed (`in3_led_clip`)

Quantity 1. It holds the light of input 3 in the back panel. Outside size 16.0 x 4.0 x 5.5.

- 3D PRINTED, PETG or ASA (NON-SILICONE). Not machined.
- Presses the 3 mm (T-1) IN3 LED flange onto the back panel's inside face; leads out through the diameter 3.2 bore.
- Fixing: 1x M2.5x6 pan head into the back panel's blind thread.

## Screen clamps, printed (`screen_clamp_*`)

Four **different** parts, one of each. They hold the corner posts of the screen and are screwed to the side walls.

| File | Place, seen from the front | Outside size |
|---|---|---|
| `screen_clamp_left_upper` | left, top | 23.6 x 8.8 x 20.7 |
| `screen_clamp_right_upper` | right, top | 18.4 x 8.8 x 20.7 |
| `screen_clamp_left_lower` | left, bottom | 23.6 x 22.5 x 30.2 |
| `screen_clamp_right_lower` | right, bottom | 18.4 x 22.5 x 30.2 |

- The tab at the screen is 3.0 thick, with a hole of diameter 2.9 for an M2.5 screw.
- The foot at the wall is 6.0 thick, with a hole of diameter 3.4 for an M3 x 10 screw. Don't use a longer screw.
