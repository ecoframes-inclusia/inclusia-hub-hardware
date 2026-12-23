<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Changes and open points

## Note of 23 December 2026

The documents now say that this case fits the v1.0.0-rc.1 boards only. No case part has changed.

Open: a back panel for the HALL Board v1.0.0-rc.2, with an opening for the DE-9 serial socket on the board and without the two power openings that the HALL Board v1.0.0-rc.1 uses. How the DE-9 socket is fixed to the panel is open too.

## Revision O, release candidate, 17 December 2026

Changed since revision N:

- Openings in the back panel fit closely around the sockets. The finger notches are gone.
- The USB-C socket for the computer sits directly at the back. It needs no extra lead.
- The serial port opening now follows the real connector.
- Every case part now has a thread for an electrical connection to the next part.
- The card guides are higher and hold the cards better. They have pockets for their screws, so the screws can be put in from above.
- A cooling block between the Motherboard and the floor was added.
- Clips for the input lights were added.
- The cooling block has thinner feet and shorter screws, so there is more space under the live pins of the Motherboard: 1.25 mm instead of 0.25 mm in the worst case (calculated).
- The floor has threads for 4 support pillars under the Motherboard, where it had 1.
- The four screen clamps now have one file each. They are different parts.
- The drawings of the card guides now show the plain holes at the wall end. Before, they named a thread by mistake.
- The front of the laptop USB-C socket and of the network socket now ends in the plane of the outer face of the back panel. The two openings are tight (9.2 x 3.5 and 16.24 x 13.7 mm, corner radius 0.7) and are provisional until the makers' drawings are checked. The plug lies on the face and the panel carries side loads.

## Open points before anyone should build it

The opening sizes of the laptop USB-C socket and the network socket in the back panel are provisional (point 10).

| No. | Point | Part |
|---|---|---|
| 1 | Re-check the case against the released Motherboard. It was checked against layout SL7a. | all |
| 2 | Buy and measure the serial connector. | back panel |
| 3 | New heat simulation. | card guides |
| 4 | The drawings are pictures without text. Use PARTS_AND_DRAWINGS.md until that is fixed. | all |
| 5 | Holder board for the headset jack. | left wall |
| 6 | Length of the leads between the back panel and the cards, so that the lid can slide in. | leads |
| 7 | Screw lengths at the screen, the XLR sockets and the headset jack. | screws |
| 8 | A mark to tell the two buttons apart by touch. | lid |
| 9 | First assembly, tests and measurements: no measured values yet. | all |
| 10 | Check the two flush socket openings against the makers' drawings. | back panel |
