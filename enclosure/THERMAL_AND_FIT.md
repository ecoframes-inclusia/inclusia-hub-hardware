<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Heat and fit

**Status: release candidate, under development.** Nothing here has been measured on a real box. "Calculated" means from the 3D model or by formula.

## Heat target

- **Design target:** with the fan on, in a room of 35 degrees Celsius, every part stays at least 10 degrees below its own limit.
- **Check case:** the fan is off and the room has 40 degrees.
- The fan runs at full speed from power-on until the software takes over. The software warns the staff when the fan stops.
- **OPEN:** a new heat simulation of this revision has not been run yet. Until then we make no statement about temperatures inside the box.

## How the heat leaves the box

| From | Way | To |
|---|---|---|
| Power Board | gap pad, 1.5 mm pressed to 1.1 mm, on bare metal | right wall with fins |
| cards | edges of the cards in metal guides, then a thin pad | left wall |
| hottest area of the Motherboard | gap pad, then the cooling block | floor |
| air | in through 18 slots in the floor at the front and 2 slots under the Power Board | out through 12 slots at the back |

The black finish on the cooling block costs about 0.5 degrees at 5 W (calculated). It needs no masking.

**Keep these free:** the space under the box (the feet give 10 mm), the fins on the right side and the slots at the back.

## Tight places

Check these on the first unit. All values are calculated, in millimetres.

| Place | Space | What to do |
|---|---|---|
| live pins on the underside of the Motherboard, above the right foot of the cooling block | 1.25 in the worst case | use M3 x 6 screws there, never longer |
| parts of the Motherboard under the rear card guide | a few tenths | paper strip test in the assembly guide |
| fan plug to the edge of the HALL Board | about 0.4 | measure |
| fan plug to the fan frame | about 0.5 | look after plugging in |
| bonding braid A to the edge of the Motherboard | 0.6 | keep the braid in its sleeve |
| relay plugs at the back | they stand out only 0.8 to 0.9 | pull by the plug body |
| serial connector in its opening | the shell may be at most 18.1 x 9.5 | buy and measure the connector before the back panel is made |

The clash check of the whole model shows no clash that isn't known and accepted. The Motherboard in that check is an older layout. The layout of 17 December 2026 (SL7a) was compared by numbers and fits. The check must be done again with the released Motherboard.
