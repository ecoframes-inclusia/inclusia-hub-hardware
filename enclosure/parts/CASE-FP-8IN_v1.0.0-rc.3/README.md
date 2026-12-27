<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# CASE-FP-8IN v1.0.0-rc.3: Front panel for the 8-inch screen

**Status: release candidate v1.0.0-rc.3.**

The front of the case. It holds the touch screen and the infrared receiver.

| | |
|---|---|
| Quantity | 1 |
| Material | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| Boards | Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; HALL Board v1.0.0-rc.1 or v1.0.0-rc.2 |
| Goes with | CASE-SWL-JACK, CASE-SWR, CASE-TP-BTNR, CASE-BT-P200, the four screen clamps |
| Files | `CASE-FP-8IN_v1.0.0-rc.3.step`, `CASE-FP-8IN_v1.0.0-rc.3.pdf`, `CASE-FP-8IN_v1.0.0-rc.3_engraving.dxf`, `CASE-FP-8IN_v1.0.0-rc.3_engraving.svg` |

## Safety and limits

- Fit and heat statements come from the 3D model or from calculation. There are no measured values yet.
- The screen is a Waveshare 8-DSI-TOUCH-A. Other screens don't fit this panel.
- Behind the small top window sits an infrared receiver (Vishay TSOP38238), without a cover.
- The 200 mm lead of the receiver to the P4 Card is calculated to reach; try it with your card places.
- If the drawing or this text differs from the STEP file, the STEP file is right.

## The part in words

All sizes in millimetres. "X" counts from the left edge seen from the front, "Z" from the bottom edge. No tolerance given:
ISO 2768 medium.

- It is a wedge. The back face is upright; the front face leans back by 7.5 degrees, so the screen tilts up. Outside size
  230 x 136, 12 thick at the back face, 32.8 deep over the whole wedge. Outer corners R10.
- Every feature on the front face (window, glass pocket, IR window, marking) is square to the **sloped** face. Their sizes
  are measured in the plane of that face.
- The front face is cosmetic: no clamp marks, tool marks or rack marks. Front edge chamfer 0.8 x 45 degrees.
- Screen window: 174.8 x 110.2, corner radius 1.5, chamfer 1.2 x 45 degrees at the front.
- Glass pocket, from the back: 194.4 x 119.4 +0.1/0, with round reliefs at the 4 corners. It leaves a lip of 2.5 at the front.
  The screen glass lies on this lip.
- IR window (new in rc.3): a round hole of diameter 5.0 +0.1/0 through the front skin, chamfer 0.8 at the front face.
  It sits on the centre line (X115), 6.7 below the top edge, measured in the plane of the face.
  - Behind it, from the back: a pocket 12 wide for the receiver, corner radius 1.25. Its roof is 2.6 +0.1/0 above the hole's
    centre line; the roof sets the height of the receiver. The pocket floor is the back of the front skin, 3.6 ±0.05 from
    the front face.
  - In front of the receiver's lens: a recess 8.1 x 4.55, corner radius 1.5. It leaves a skin of 1.5 (at least 1.4) around
    the hole.
- On the back: 4 keys and 10 pins locate the side walls.
  - Keys: 4 x 6 -0.05/-0.10 tall, 3 high, corner radius 0.5. They sit in the channels of the tie rods with 0.3 room on each
    side. The M4 holes go through the keys.
  - Pins: 10 x diameter 5 -0.02/-0.05, 3 high, position ±0.05, at X7 and X223, Z44, 60, 76, 92 and 108.
- Threads, blind, from the back face: 4 x M4x0.7, thread depth 7, drill 3.3 x 12, at X9.5 and X220.5, Z28 and Z116
  (measured from the top of the key). They hold the 4 tie rods. **Cut after anodising.**
- One more thread for the electrical connection: M3x0.5 blind, upright, in the lower inside edge at X47, 7 in front of
  the back face. Spot face diameter 8.5 at Z4.9, drill 2.5 x 3.9 (1.0 of metal left under it, no break-through), thread
  depth 3. **Cut after anodising.**
- Laser marking after anodising, below the screen: "EcoFrames Inclusia Hub", filled letters, in the box X86.08-144.12,
  Z3.67-7.76. Result: bright aluminium letters on the black face.

### Fitting the screen and the receiver

1. Lay the front panel on a soft cloth, face down.
2. Put a strip of polyimide tape on the top edge of the screen glass, where the IR receiver will sit. The bottom edge of the
   receiver body sits 0.05 behind that glass edge (calculated).
3. Lay the screen in its pocket. Screw the 4 printed clamps to the corner posts of the screen. All four clamps are different;
   the file names say where each one goes.
4. IR receiver TSOP38238, on its side, legs to the left (seen from the back: legs to the right):
   - Bend the 3 legs back by 90 degrees, at least 1.5 from the body, holding the leg (not the body) while you bend it.
   - Push the receiver into its pocket, lens first, so the lens sits in the recess behind the hole and the body touches the
     roof of the pocket.
   - Fix it with 2 dots of neutral-cure silicone or UV-curing acrylic. **No cyanoacrylate (superglue):** its fumes cloud the lens.
   - Solder the 200 mm 3-wire lead to the legs and insulate each joint. Wiring (pin numbers as in the Vishay datasheet and
     on the plug): receiver pin 1 (OUT) to plug pin 1, pin 2 (GND) to plug pin 2, pin 3 (VS, 3.3 V) to plug pin 3.
   - The lead goes to the **P4 Card**, connector **J604** (JST XH, 3 pins), not to the Motherboard. Run it under the lid,
     121 to 128 above the underside of the case. Plug it into J604 before that card goes into its slot (slot 5 in the
     reference box).
5. Continue with the tie rods, the walls and the clamp screws as in the assembly guide of the case release v1.0.0-rc.1.
