<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Assembly guide

**Status: release candidate, under development.** This order comes from the 3D model. Points marked OPEN are still to be checked on a real unit.

This guide is for the v1.0.0-rc.1 boards. The back panel does not fit the HALL Board v1.0.0-rc.2 (see [README.md](README.md)).

Directions: **front** = screen side. **Left** and **right** = seen from the front. Sizes are in millimetres. Positions such as "x 45.5, y 77" count from the middle of the box (x, plus = right) and from the front face (y, plus = back).

In the step pictures the boards are simple coloured plates: light blue = Motherboard, dark blue = Power Board, violet = HALL Board, green = cards, brown = fan, orange = printed clamps.

## Before you start

- **Skill:** basic mechanical work with small screws. Soldering is needed for the XLR sockets. Time for one unit: OPEN.
- **Tools:** hex keys for M2.5, M3 and M4 screws, small torque screwdriver (0.3 to 0.5 Nm), calliper, multimeter, hacksaw and file for the rods.
- **Static electricity:** wear a wrist strap when you touch a board.
- **Power:** nothing is connected to power until the tests at the end are passed.
- **Dry fit first:** slide the floor and the lid into the wall grooves once, without gel. They must slide without force.
- **Threads marked "tap after anodising"** must be bright metal. If one is black, clean it with a tap. These threads connect the case parts electrically.

## Step 1. Floor

![Step 1: the floor plate on its feet, seen from the rear left. 15 short brass standoffs and 4 white nylon pillars stand on it. A square cooling block with a soft pad sits near the right side.](pictures/step_1_floor.png)

1. Fix the 4 feet from below: one M4 x 10 screw each, into the floor.
2. Fix the cooling block from below with 2 countersunk screws **M3 x 6**, at x 45.5 and x 80.5, y 77. Don't use longer ones: live pins of the Motherboard are above the right foot.
3. Put the 27 x 27 x 1.0 gap pad on the cooling block. Remove both protective films.
4. Screw 15 brass standoffs (M2.5, 6 high) into the floor. Two of them stand on bare metal rings, at (85, 133.5) and (80, 29.5). Keep these rings clean: they connect the Motherboard to the case.
5. Fit the 4 nylon pillars at (-61.5, 58), (-44, 58.5), (-8, 58.5) and (28.5, 58.5). They carry the board when you push the cards in. They get no screw on top.
6. **Bonding point 1**, at (-97, 134), is partly under the Motherboard. Fit its screw and leads A and D now (see "Bonding"), then cover the screw with polyimide tape.

## Step 2. Motherboard, left wall and card guides

![Step 2: the Motherboard lies on the standoffs. The left wall stands in place. Two dark card guides with upright fingers are screwed to the board and to the left wall.](pictures/step_2_motherboard_left_wall_card_guides.png)

1. Put the jumper caps on JP1101 and JP1201. You can't reach them when the audio cards are in. OPEN: whether JP1401 and JP1601 also need caps.
2. Lay the Motherboard on the standoffs. Use 7 screws M2.5 x 6, **without washers**. Leave free the 4 places under the card guide feet and the 4 places for the HALL Board.
3. Press the wave strips into the wall grooves and fill the grooves with thermal gel. Slide the left wall onto the edge of the floor.
4. Put the phase-change pad on the wall side of both card guides.
5. Set the card guides on the board. Use 4 screws M2.5 x 10 through the guide feet. Tighten them by hand only for now.
6. **Check before you tighten:** slide a strip of paper (0.1 thick) between the rear card guide and the parts of the board under it. It must move freely along the whole guide.
7. Screw both guides to the left wall from the inside: 4 screws M3 x 8, 0.4 to 0.5 Nm, crosswise in 2 or 3 rounds. Then tighten the 4 guide screws in the feet.
8. Warm the pad to 60 degrees Celsius for 30 minutes while it is clamped. Tighten the 4 wall screws again after it has cooled.

## Step 3. Right wall, Power Board, fan and HALL Board

![Step 3: the right wall stands in place. The Power Board hangs flat on it, with the fan in front. The small HALL Board sits above the rear right of the Motherboard.](pictures/step_3_right_wall_power_board_fan_hall.png)

1. Put the gap pad (1.5 thick, cut to the shape of the board) on the bare area of the right wall. Put a steel spacer, 1.10 thick, at all 9 threads.
2. Hold the Power Board with 5 screws M2.5 x 8.
3. Screw the 4 fan standoffs (12 long) through the board into the wall. Put a washer, 0.5 thick, under each one. Three washers are nylon. **The washer at the upper rear corner, board position (96, 96), is brass.**
4. Slide the right wall onto the floor, with strips and gel as before.
5. Plug the fan cable into J703 on the Motherboard **before** you fit the fan and the HALL Board. The wires leave to the right.
6. Fix the fan to the standoffs with 4 screws M2.5 x 16. It blows onto the Power Board. The cable leaves at the lower rear corner. Don't use the low-noise adapter. Tie the spare cable into a loop outside the fan frame.
7. Fit the HALL Board on 4 standoffs (11 high) with 4 screws M2.5 x 6.
8. Measure the gap between the fan plug and the edge of the HALL Board. The model says about 0.4. They must not touch.
9. Connect the two power leads from J606 and J608 to the Power Board. Lead them straight up, then to the right, behind the fan plug.

## Step 4. Front panel and screen

![Step 4: the inside of the front panel with the screen in its pocket, four orange clamps at the corners and four long threaded rods pointing backwards.](pictures/step_4_front_panel_screen_clamps_rods.png)

1. Lay the front panel on a soft cloth, face down. Lay the screen in its pocket.
2. Screw the 4 printed clamps to the corner posts of the screen, with M2.5 screws. **All four clamps are different.** The file names say where each one goes. Screw length: OPEN, the clamp is 3.0 thick there.
3. Cut 4 rods M4. Measure the thread depth t of your cap nuts. Rod length = 149 + (t - 1), about 153.
4. Screw the rods into the front panel. Use thread locker (medium) on **two** of them only. The other two stay dry, because they connect the panels electrically.
5. Push the front panel onto the pins of both walls.
6. Screw the 4 clamps to the side walls: 4 screws M3 x 10 from the inside.
7. Fit bonding lead C between points 8 and 9.

## Step 5. Cards and leads

![Step 5: the open box from the rear left. Seven green cards stand in the card guides, the fan and the Power Board are on the right wall.](pictures/step_5_cards.png)

1. Fit the headset jack behind its hole in the left wall.
2. Fit the fibre clip on top of the rear card guide with 2 screws M2.5 x 16.
3. Put the soft pad strips and springs into the card slots. Then push the cards straight down into their sockets. Never force a card.
4. **Audio IN Card (slot S1) first.** Plug in the lead of the input light before the next card goes into slot S2.
5. **Screen lead:** plug the 5 V lead into J601 on the card in slot S3 before the card in slot S4 goes in. Red is pin 1. J602 beside it takes the same plug, but it is an output: don't swap them. Check the polarity with a meter first.
6. Keep all leads away from the fan. It has no guard.

## Step 6. Back panel and lid

![Step 6: the lid slides in from the back, above the cards. The back panel waits behind the box.](pictures/step_6_lid_and_back_panel.png)

1. Fit the 12 XLR sockets into the back panel, with 2 screws each. They go into bare threads.
2. Fit the 4 antenna sockets, the serial connector (2 jack screws 4-40 UNC) and the input light with its printed clip.
3. Push the two 3 mm light fibres into their holes. Bend them no tighter than a 32 mm radius. Their tips go into the fibre clip, about 1 mm from the lights on the card.

   ![The two light fibres run from the back panel to an orange clip on top of the rear card guide.](pictures/light_fibres_and_clip.png)

4. Fit the two buttons in the lid and bonding lead F at point 7. Tighten this screw by hand only: there is 1.0 of metal left under it.
5. Stand or lay the back panel behind the box. Connect the audio leads, antenna leads, serial lead and bonding leads. Audio leads go last.
6. Slide the lid in from the back, with strips and gel in the grooves.
7. Push the back panel onto the rods and the wall pins. Put a toothed washer M4 and a cap nut on each rod. Tighten crosswise.

**OPEN, check on the first unit:** the lid can only slide in from the back, so the back panel must still hang free on its leads at that moment. The leads need about 140 of extra length, or a plug pair near the lid. The antenna leads are only 150 long. Decide the lead lengths on the first unit, before you order leads for more.

## Bonding: connect all case parts

The finish doesn't conduct electricity. These points join all metal parts, so the case works as one shield.

![The inside faces of all case parts, unfolded, with numbers 1 to 15 at the bonding points.](pictures/case_bonding_points.png)

| No. | Where | Screw |
|---|---|---|
| 1 | floor, rear left (-97, 134) | M3 x 6 |
| 2 | floor, rear right (95, 137) | M3 x 6 |
| 3 and 4 | back panel inside, left and right | M3 x 6 |
| 5 and 6 | left wall and right wall, low at the rear | M3 x 6 |
| 7 | lid, rear left | M3 x 4, at most 0.3 Nm |
| 8 | floor, front left (-68, 17.5) | M3 x 5, not longer |
| 9 | front panel, lower inside edge | M3 x 5, not longer |
| 10 and 11 | floor, under two Motherboard standoffs | the standoff itself |
| 12 to 15 | front panel, the 4 rod threads | the rods |

| Lead | From, to | Type | Length |
|---|---|---|---|
| A | 1 to 3 | flat braid in a sleeve, 6 wide or more | 80 |
| B | 2 to 4 | the same | 80 |
| C | 8 to 9 | the same | 80 |
| D | 1 to 5 | wire 1.5 mm2 | 80 |
| E | 2 to 6 | the same | 80 |
| F | 5 to 7 | the same | 250 |

Every screw gets one toothed washer under its head and one between the part and the ring.

## Tests before the first power-on

1. **Floor to Motherboard ground**, before the Power Board and the antenna leads are connected: about 0.5 megohm.
2. **Finished box, floor to every case part** (front, back, both walls, lid) and to the metal shell of the USB-C socket for the computer: below 1 ohm.
3. **Pin 1 of the 11 audio XLR sockets to the floor:** below 1 ohm. **Not the DMX socket:** only its metal shell goes to the case, its pin 1 is isolated on purpose.
4. Turn the fan by hand: nothing may touch it.
5. Shake the box gently and listen for loose parts.

## Taking it apart

Switch off and unplug everything. Remove the 4 cap nuts, pull the back panel a little, unplug its leads, then slide the lid out to the back. Mind lead F on the lid. Pull relay and contact plugs by the plug body, never by the wires.
