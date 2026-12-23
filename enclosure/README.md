<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Inclusia Hub enclosure

**Status: release candidate, under development.** Revision O, 18 December 2026. Every fit and heat statement comes from the 3D model or from calculation; there are no measured values yet. Expect changes.

> **This case fits the v1.0.0-rc.1 boards only.** The back panel is made for the HALL Board v1.0.0-rc.1. It does not fit
> the HALL Board v1.0.0-rc.2, which has its serial socket on the board and no power sockets. A back panel for that board
> is still to come, so please don't order this one for it. What is open: [CHANGELOG.md](CHANGELOG.md).

![The closed box seen from the front right: a dark aluminium case with a large screen, two round buttons on the lid and four round feet.](pictures/front_view.png)

## What it is

This is the metal case of the Inclusia Hub, a box that sends audio description, hearing-aid sound and subtitles to people in a cinema or theatre. The case holds one Motherboard, one HALL Board, one Power Board, up to seven plug-in cards, a screen and a fan.

| Item | Value |
|---|---|
| Size of the case | 230 wide x 154 deep x 136 high, in millimetres, without feet. The front leans by 7.5 degrees, so the lower edge comes 18 further forward. |
| Height with feet | 146 |
| Weight of our own parts | about 2.9 kg, calculated from the model. Boards, screen, sockets and screws are not included. |
| Material | aluminium 6061, 9 machined parts, plus 6 printed plastic parts |
| Screen | 8 inch touch screen in the front panel |
| Controls | power button and push-to-talk button on the lid, reset pin hole at the back |
| Left side | headset jack, 3.5 mm |
| Back | 8 audio outputs (XLR), 3 audio inputs (XLR), 1 DMX output (5-pin XLR), 4 antenna sockets (SMA), USB-C for power, DC socket, USB-C for a computer, network, serial port, relay contacts, contact inputs |
| Power input | USB-C PD 20 V, 60 W or more, or DC 12 to 24 V, centre positive |

![The back of the box: two rows of six XLR sockets, four gold antenna sockets above them, vent slots on the left and a row of small connectors at the bottom, each with a raised icon.](pictures/rear_view.png)

### The sockets at the back, in order

You look at the back of the box. Everything runs from left to right.

![The back panel from outside, straight on. Two rows of six large round sockets fill the middle, with antenna sockets above and small connectors below.](pictures/back_panel_outside.png)

- **Top:** two antenna sockets, the printed list of port names, then two more antenna sockets. To the left of each of the last two there is a small round light, which shows phantom power on an audio input.
- **Upper row of large round sockets:** 4 audio outputs, then 2 audio inputs.
- **Lower row of large round sockets:** 4 audio outputs, then 1 audio input, then the DMX output. The light of this input is below it.
- **Small sockets at the bottom:** reset pin hole, USB-C for a computer, network, USB-C for power, DC power, contact inputs (4 contacts), relay contacts (6 contacts), serial port.

## The documents

| Read this | To learn |
|---|---|
| [ASSEMBLY_GUIDE.md](ASSEMBLY_GUIDE.md) | how to put the box together, step by step, with pictures |
| [BOM_PURCHASED_PARTS.md](BOM_PURCHASED_PARTS.md) (also as [CSV](BOM_PURCHASED_PARTS.csv)) | what to buy: screws, sockets, fan, pads, leads |
| [PARTS_AND_DRAWINGS.md](PARTS_AND_DRAWINGS.md) | every part in words: sizes, tolerances, threads. It says the same as the drawings, for people who use a screen reader. |
| [MANUFACTURING.md](MANUFACTURING.md) | material, finish, masking, marking, 3D printing |
| [THERMAL_AND_FIT.md](THERMAL_AND_FIT.md) | the heat target, the air path and the tight places |
| [SAFETY_AND_MOUNTING.md](SAFETY_AND_MOUNTING.md) | before you switch it on, and where to put the box |
| [CHANGELOG.md](CHANGELOG.md) | what changed, and what is still open |
| [FILE_LIST.md](FILE_LIST.md) | all files of the release |

## Licences

- Hardware design files (CAD source, STEP, STL, drawings, engraving): CERN-OHL-S-2.0.
- Documents and pictures: CC BY-SA 4.0.
- The lettering uses the typeface Jost (SIL Open Font License 1.1).
- The case is made to hold parts from other makers. We name them, but their 3D models and drawings are theirs and are not in this release.

Made by EcoFrames non-profit organisation and contributors.
