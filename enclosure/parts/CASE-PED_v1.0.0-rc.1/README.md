<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# CASE-PED v1.0.0-rc.1: Cooling block

**Status: release candidate v1.0.0-rc.1.**

Leads heat from the underside of the Motherboard into the floor.

| | |
|---|---|
| Quantity | 1 |
| Material | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| Boards | Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 |
| Goes with | CASE-BT-P200, a 1.0 mm gap pad |
| Files | `CASE-PED_v1.0.0-rc.1.step`, `CASE-PED_v1.0.0-rc.1.pdf` |

## Safety and limits

- Fit and heat statements come from the 3D model or from calculation. There are no measured values yet.
- Its two screws from below are M3 x 6 countersunk, not longer: live pins of the Motherboard are above.
- If the drawing or this text differs from the STEP file, the STEP file is right.

## The part in words

- Material: Al 6061-T6.
- Finish: BEAD BLASTING + ANODIZING, BLACK, MATTE (one batch with the other visible parts).
- Threads marked KEEP BARE: plug or mask them during anodising. No other masking except where this sheet says so.
- General tolerance ISO 2768-m. Break sharp edges 0.2 unless modelled. Units: mm.
- Threads are modelled as tap-drill holes; thread size and depth per this sheet. Positions are hole centres from the part's lower-left corner.
- COOLING BLOCK. Body 27 x 27 x 5.15, height +/-0.05; top and base flat 0.05 and parallel 0.05. No holes in the 27 x 27 face.
- 2x ear 3 thick, inside corners R1.5, each with M3x0.5 THROUGH (drill d2.5) at X4 Y13.5, X39 Y13.5.
