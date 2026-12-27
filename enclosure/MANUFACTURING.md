<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Manufacturing notes

**Status: release candidate, under development.** Please don't order parts from these files yet. The open points are in [CHANGELOG.md](CHANGELOG.md).

**These parts fit the v1.0.0-rc.1 boards only.** `back_panel` does not fit the HALL Board v1.0.0-rc.2; a back panel for that board is under development.

## Machined parts

Nine parts, one of each, CNC machined from aluminium 6061. General tolerance ISO 2768 medium.

| Part | Finish | Threads |
|---|---|---|
| `front_panel` | bead blasted, black matte anodised, laser marking | yes |
| `back_panel` | bead blasted, black matte anodised, laser marking | yes |
| `side_wall_L`, `side_wall_R` | bead blasted, black matte anodised | yes |
| `top_plate` (lid) | bead blasted, black matte anodised | yes |
| `bottom_plate` (floor) | bead blasted, black matte anodised, 2 masked rings of 7.0 mm | yes |
| `card_guide_front`, `card_guide_rear` | **hard anodised, type III, insulating** | rear one only |
| `b07_pedestal` (cooling block) | bead blasted, black matte anodised | yes |

### What to tell the workshop

1. The walls, lid, floor, front and back fit into each other. Keep the grooves at 2.7 +0.1/0 and the tongues at 2.5 -0.05/-0.10. Make both side walls the same length within 0.05 mm.
2. Anodise all visible parts in one batch, so that they have the same black.
3. The outer faces are cosmetic. No clamp marks and no rack marks. Hang the parts on the hidden faces named in the notes of each part.
4. **Cut these threads after anodising**, so that the metal in them is bare: front panel 5, back panel 26, left wall 1, right wall 1, lid 1, floor 5. They join the case parts electrically.
5. Mask two places: two rings of 7.0 mm on the inside of the floor, and an area of about 102 x 102 mm on the inside of the right wall.
6. The openings for sockets in the back panel are tight on purpose: +0.2/0, never smaller.
7. If a drawing and the STEP file differ, ask. The STEP file is right.

A design-rule check for CNC work (wall thickness, hole depth, inside corners) found no issues in the nine parts. A workshop has not looked at them yet.

### Laser marking

- Front: `front_panel_engraving.dxf`, the name of the product, below the screen.
- Back: `back_panel_engraving.dxf`, the list of port names, seen from outside.
- The port icons at the back are not printed. They are milled and stand up from a small pocket, so you can feel them with a finger.

## Printed parts

| File | Quantity | Material |
|---|---|---|
| `screen_clamp_left_upper`, `screen_clamp_right_upper`, `screen_clamp_left_lower`, `screen_clamp_right_lower` | 1 of **each** | strong resin or nylon (MJF), black |
| `fibre_tip_clip` | 1 | PETG or ASA, 100 % infill near the holes |
| `in3_led_clip` | 1 | PETG or ASA |

Use no silicone parts or silicone sprays near the light fibres and the card slots. The files are in `print_files`, as STEP and STL, in millimetres.

## First unit

Make **one** set first. Assemble it, do the tests in the assembly guide and measure the open points. Order more only after that.
