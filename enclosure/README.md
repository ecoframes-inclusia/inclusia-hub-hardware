<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Inclusia Hub case, 8-inch screen: set v1.0.0-rc.2

**Status: release candidate.** Every fit and heat statement comes from the 3D model or from calculation. There are no measured values yet.

![Three computer images made from the case's design files, not photographs: the open case with its boards and cards; an exploded view that names the front panel, the 8-inch screen, the base plate, the lid with two buttons, both side walls, the back panel and the Motherboard with cards; and the closed case from behind, with four antennas and two rows of round sockets.](pictures/case_8in_three_views.png)

This is the metal case of the Inclusia Hub, a box that sends audio description, hearing-aid sound and subtitles to people in a cinema or theatre. It holds one Motherboard, one HALL Board, one Power Board, up to seven plug-in cards, an 8-inch touch screen and a fan. Any card fits in any slot.

## Which parts you need

| Your boards | Back panel | All other parts |
|---|---|---|
| Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 with **HALL Board v1.0.0-rc.2** | CASE-BP-DE9C-MP | the same |
| Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 with **HALL Board v1.0.0-rc.1** | CASE-BP-DE9L-MP | the same |

The parts were drawn for Motherboard v1.0.0-rc.2. In v1.0.0-rc.3 only small parts moved, none added or taller, so it fits the same way (calculated from the board files).

## The parts

| Part | Version | Qty | What | Material |
|---|---|---|---|---|
| [CASE-FP-8IN](parts/CASE-FP-8IN_v1.0.0-rc.3/README.md) | v1.0.0-rc.3 | 1 | Front panel for the 8-inch screen | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-SCLL-8IN](parts/CASE-SCLL-8IN_v1.0.0-rc.2/README.md) | v1.0.0-rc.2 | 1 | Screen clamp, left, bottom (seen from the front) | Nylon PA12, 3D printed (MJF), black |
| [CASE-SCLU-8IN](parts/CASE-SCLU-8IN_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Screen clamp, left, top (seen from the front) | Nylon PA12, 3D printed (MJF), black |
| [CASE-SCRL-8IN](parts/CASE-SCRL-8IN_v1.0.0-rc.2/README.md) | v1.0.0-rc.2 | 1 | Screen clamp, right, bottom (seen from the front) | Nylon PA12, 3D printed (MJF), black |
| [CASE-SCRU-8IN](parts/CASE-SCRU-8IN_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Screen clamp, right, top (seen from the front) | Nylon PA12, 3D printed (MJF), black |
| [CASE-SWL-JACK](parts/CASE-SWL-JACK_v1.0.0-rc.3/README.md) | v1.0.0-rc.3 | 1 | Left side wall with the headset jack | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-JKB](parts/CASE-JKB_v1.0.0-rc.2/README.md) | v1.0.0-rc.2 | 1 | Bush for the headset jack | POM-C (acetal), black, machined |
| [CASE-SWR](parts/CASE-SWR_v1.0.0-rc.2/README.md) | v1.0.0-rc.2 | 1 | Right side wall (cools the Power Board) | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-TP-BTNR](parts/CASE-TP-BTNR_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Lid with two buttons, front right | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-BT-P200](parts/CASE-BT-P200_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Floor | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-CGF-P200](parts/CASE-CGF-P200_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Front card guide | Aluminium 6061-T6, CNC machined, hard anodised type III (electrically insulating) |
| [CASE-CGR-P200](parts/CASE-CGR-P200_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Rear card guide | Aluminium 6061-T6, CNC machined, hard anodised type III (electrically insulating) |
| [CASE-LBL-SLOTS](parts/CASE-LBL-SLOTS_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Slot labels (number and 12V) | Printed label film, matte white, black print |
| [CASE-PED](parts/CASE-PED_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Cooling block | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-FTC-P200](parts/CASE-FTC-P200_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Clip for the two light fibres | Nylon PA12, 3D printed (MJF), black |
| [CASE-L3C](parts/CASE-L3C_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Clip for the light of input 3 | Nylon PA12, 3D printed (MJF), black |
| [CASE-BP-DE9C-MP](parts/CASE-BP-DE9C-MP_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Back panel for HALL Board v1.0.0-rc.2 | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |
| [CASE-BP-DE9L-MP](parts/CASE-BP-DE9L-MP_v1.0.0-rc.1/README.md) | v1.0.0-rc.1 | 1 | Back panel for HALL Board v1.0.0-rc.1 | Aluminium 6061-T6, CNC machined, bead blasted, black matte anodised |

You need one of each, with only one of the two back panels.

## Documents

| Read this | To learn |
|---|---|
| [PURCHASED_PARTS.md](PURCHASED_PARTS.md) | what to buy: screws, standoffs, sockets, fan, pads, leads |
| [ASSEMBLY_NOTES.md](ASSEMBLY_NOTES.md) | how to put this set together, and what differs from the earlier assembly guide |
| each part's `README.md` | what the part is, what it fits, its limits, and the part in words for screen-reader users |
| [SAFETY_AND_MOUNTING.md](SAFETY_AND_MOUNTING.md) | read this before you switch it on |
| [CHANGELOG.md](CHANGELOG.md) | what changed and what is still open |

## The earlier case files

The case release v1.0.0-rc.1 (in the GitHub release v1.0.0-rc.1) was made for the Motherboard v1.0.0-rc.1. For the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3, this set replaces every case part of that release. Don't mix parts of the two. That release keeps the earlier files and its assembly guide, which the assembly notes of this set refer to. Material and finish of the new parts are on their drawings and in their `README.md` files.

## Licences

- Hardware design files (STEP, STL, drawings, engraving): CERN-OHL-S-2.0.
- Documents and pictures: CC BY-SA 4.0.
- The lettering uses the typeface Jost (SIL Open Font License 1.1).
- The case is made to hold parts from other makers. We name them, but their 3D models and drawings are theirs and are not included.

Made by EcoFrames non-profit organisation and contributors.
