<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Purchased parts for one box (8-inch screen)

**Status: release candidate.** This list comes from the 3D model and from calculation. The whole set has not been assembled yet.

- Boards, cards and the leads between boards and cards are in the documents of each board, not here.
- "OPEN" means: not decided or not checked yet.
- "any" means: any part that matches the description.
- We name other makers' parts but don't include their models or drawings.

## Screen and controls

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Touch screen, 8 inch, DSI | 1 | [Waveshare 8-DSI-TOUCH-A](https://www.waveshare.com/product/8-dsi-touch-a.htm) | front panel | chosen |
| Push button, 22 mm, touch type, with light ring | 2 | [Schurter CPS22 series](https://cz.schurter.com/en/cps) | lid | OPEN: full part code |
| Headset jack, 3.5 mm, 4 contacts, threaded M7 x 0.5 | 1 | Same Sky SJ1-43502PM | left wall, in the bush CASE-JKB | chosen |
| Infrared receiver, 38 kHz | 1 | Vishay TSOP38238 | front panel | chosen |
| Lead, 3 wires, 200 mm, JST XH plug (3 pins) | 1 | any | infrared receiver to J604 on the P4 Card | OPEN: check the length with your card places |
| Polyimide tape | 1 small roll | any | screen glass edge, bonding point 1, rear guide screw heads | chosen |
| Neutral-cure silicone or UV-curing acrylic | 2 dots | any | holds the receiver; no superglue | chosen |

## Back panel

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| XLR socket, 3-pin male | 8 | [Neutrik NC3MD-L-1](https://www.neutrik.com/en/neutrik/products/xlr-connectors/xlr-chassis-connectors/dl-series) | audio outputs | chosen |
| XLR socket, 3-pin female | 3 | [Neutrik NC3FD-L-1](https://www.neutrik.com/en/neutrik/products/xlr-connectors/xlr-chassis-connectors/dl-series) | audio inputs | chosen |
| XLR socket, 5-pin female | 1 | [Neutrik NC5FD-LX](https://www.neutrik.com/en/neutrik/products/xlr-connectors/xlr-chassis-connectors/dlx-series) | DMX output. Not the -L-1 type: that one joins pin 1 to the case | chosen |
| Antenna lead, SMA female panel socket to u.FL plug, 200 mm | 2 | any | antennas of the radio card in slot 5 | lengths follow your card places |
| Antenna lead, SMA female panel socket to u.FL plug, 150 mm | 2 | any | antennas of the radio card in slot 7 | lengths follow your card places |
| Terminal plug, 4-way, 3.5 mm | 1 | [Phoenix Contact 1840382](https://www.phoenixcontact.com/us/products/1840382/pdf) | contact inputs | chosen |
| Terminal plug, 6-way, 3.5 mm | 1 | Phoenix Contact 1840405 | relay contacts | chosen |
| Plastic optical fibre, 3 mm, bend radius 32 mm or more | about 0.3 m | Mitsubishi ESKA CK-120 | lights of inputs 1 and 2 | OPEN: cut lengths |
| LED, 3 mm, with 2-wire lead, 180 mm | 1 | any | light of input 3 | OPEN: LED type |

### Serial port, only with CASE-BP-DE9C-MP (HALL Board v1.0.0-rc.2)

The socket and its two screw posts come with the HALL Board.

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Shim rings, inside diameter over 2.9 | a few | any | the 0.48 gap between panel and socket | OPEN: size at the first fit |

### Serial port, only with CASE-BP-DE9L-MP (HALL Board v1.0.0-rc.1)

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| D-sub 9 socket, male pins, for flat ribbon cable, with 4-40 UNC threaded inserts 24.99 apart, flange sheet up to 0.90 | 1 | any that meets this; reference TE Connectivity 1658608-4 (not 1658613-4: its holes have no thread) | on the panel, from inside | OPEN: buy one and check it |
| Female screw post for D-sub, 4-40 UNC, hex 4.75, 4.75 high | 2 | [NorComp SFSO4401NR](https://content.norcomp.net/rohspdfs/DSubHardware/SFS0-440-Y-NR.pdf) | on the panel, from outside; no washer | chosen |
| Ribbon cable, 10-way, with a socket for the HALL Board, 150 to 200 mm | 1 | any | D-sub socket to the HALL Board | OPEN: length |

## Motherboard and HALL Board

**Never use a hex 5 spacer under the Motherboard:** its corners come too close to a track.

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Spacer M2.5, male-female, 6 mm, round (outside 5.0 at most) or hex 4.5; stainless or brass, not aluminium, not nylon; stud 4 mm or shorter; inside thread 2.9 deep or more | 15 | reference RAF M2101-2545-SS | floor to Motherboard | chosen |
| Spacer M2.5, nylon, male-female, 6 mm | 4 | any | support pillars, no screw | chosen |
| Screw M2.5 x 4, socket head ISO 4762, plain head, 4.5 wide at most, no washer | 7 | any | Motherboard | chosen |
| Screw M2.5 x 8, socket head ISO 4762, plain head, 4.5 wide at most, no washer | 4 | any | card guide feet | chosen |
| Spacer M2.5, male-female, 11 mm, hex 5 or round; stud 3.6 to 4.2 mm | 4 | RAF M2106-2545-SS; or Würth 971110154 with the stud cut to 3.6 to 4.2 | HALL Board | chosen |
| Screw M2.5 x 6 | 4 | any | HALL Board | chosen |
| Anti-seize paste or light oil | a little | any | on stainless screws into stainless spacers; tighten by hand, 0.35 Nm at most. Or use zinc-plated 8.8 screws | advice |
| Jumper caps | see the Motherboard's documents | | | |

## Card guides to the left wall

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Screw M3 x 10, button head ISO 7380 | 2 | any | front guide | chosen |
| Screw M3 x 6, button head ISO 7380 | 2 | any | rear guide | chosen |
| Washer M3, small series ISO 7092 (6 x 0.5) | 4 | any | under the 4 screw heads | chosen |
| Shim ring DIN 988, 3 x 6, 0.1 mm | 4 | any | between guide and wall | chosen |
| Shim ring DIN 988, 3 x 6, 0.2 mm | 8 | any | between guide and wall | chosen |
| Shim ring 3 x 6, 0.5 mm (or small M3 washer, outside 6) | 8 | any | between guide and wall | chosen |
| Thread locker, medium strength | 1 small bottle | Loctite 243 | these 4 screws, and 2 of the rods | chosen |
| Gap pad, 1.0 mm (0.5 or 1.5 if your measured gap needs it) | front 8 x 92 and 7 pieces 7 x 30; rear 18 x 92 | [Henkel Bergquist TGP 3500ULM](https://datasheets.tdx.henkel.com/BERGQUIST-GAP-PAD-TGP-3500ULM-en_GL.pdf) | guides to wall | chosen |

## Cooling

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Fan, 92 x 92 x 14 mm, 12 V, PWM | 1 | [Noctua NF-A9x14 PWM](https://noctua.at/en/products/fan/nf-a9x14-pwm/specification) | on the Power Board | chosen |
| Gap pad 1.5 mm, about 100 x 100 mm | 1 | Henkel Bergquist TGP 3500ULM | Power Board to right wall | chosen |
| Gap pad 1.0 mm, 27 x 27 mm | 1 | Henkel Bergquist TGP 3500ULM | cooling block to Motherboard | chosen |
| Thermal gel | 1 cartridge | [Parker THERM-A-GAP GEL 30](https://ph.parker.com/us/17051/en/therm-a-gap-gel-30-high-performance-fully-cured-dispensable-gels) | 4 wall grooves | chosen |
| Stainless wave strip 0.1 mm, free height about 0.4 mm | 4 | any | wall grooves | OPEN: source |
| Soft thermal pad, silicone-free, about 3 x 50, 0.3 thick | 7 | any | card slots, front guide | OPEN: type and source |
| Stainless wave strip 0.20 x 2.6, 3 waves of 16, free height 1.0, with polyimide on the card side | 7 | any | card slots, front guide, with the pad | OPEN: source and drawing |
| Plastic leaf spring (acetal or PEEK) | 7 | any | card slots, rear guide | OPEN: source |

## Feet and rods

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Aluminium foot, 30 mm wide, 10 mm high, hole 4.5 mm | 4 | any | floor | chosen |
| Screw M4 x 10, button head ISO 7380, black | 4 | any | feet | chosen |
| Threaded rod M4, DIN 976, about 153 mm, cut at assembly | 4 | any | front to back panel | chosen |
| Cap nut M4, DIN 1587, stainless A2 | 4 | any | back panel | chosen |
| Toothed washer M4, DIN 6797 A, stainless | 4 + 2 spare | any | under the cap nuts | chosen |

## Power Board and fan

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Spacer under the board: inside 2.7, outside 5.0 (never above 5.5), stack 1.05 to 1.15 mm | 9 | stainless washers, two measured ones each; a polyimide disc if needed | Power Board to right wall | chosen |
| Screw M2.5 x 8, button head ISO 7380 | 5 | any | Power Board | chosen |
| Spacer M2.5, male-female, 12 mm, hex 5 or smaller, stud 6 mm | 4 | Würth 971120154, or LCSC C50377852 | fan | chosen |
| Washer 0.5 mm, **nylon**, inside 3, outside 6 | 3 | any | under fan spacers. Must be nylon at board position (13.5, 13.5): 12 V tracks run close | chosen |
| Washer M2.5, brass, DIN 125-A, 0.5 mm | 1 | any | only at board position (96, 96) | chosen |
| Screw M2.5 x 16, pan head | 4 | any | fan | chosen |

## Other screws

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Screw M3 x 6, countersunk ISO 7046-1, not longer | 2 | any | cooling block | chosen |
| Screw M3 x 8, countersunk, stainless | 24 | any | XLR sockets | OPEN: check the length on the first socket |
| Screw M3 x 10, not longer | 4 | any | screen clamps to the side walls | calculated |
| Screw M2.5 x 6, pan head | 4 | any | screen clamps to the screen | calculated |
| Screw M2.5 x 5, pan head | 2 | any | jack bush to the left wall | chosen |
| Screw M2 x 16, pan head | 2 | any | fibre clip | chosen |
| Screw M2.5 x 6, pan head | 1 | any | light clip | chosen |

## Bonding

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Flat braid 6 mm wide or more, in a sleeve, M3 rings (8.0 wide or less), 80 mm | 2 + 1 spare | any | points 1-3, 2-4 | chosen |
| Flat braid 6 mm wide or more, in a sleeve, M3 rings (8.0 wide or less), 180 mm | 1 + 1 spare | any | points 8-9 (front panel, above the screen) | length estimated |
| Wire 1.5 mm², M3 rings (8.0 wide or less), 80 mm | 2 + 1 spare | any | points 1-5, 2-6 | chosen |
| Wire 1.5 mm², M3 rings (8.0 wide or less), 250 mm | 1 + 1 spare | any | points 5-7 | chosen |
| Toothed washer M3, DIN 6797 A, stainless | 18 + 7 spare | any | bonding screws | chosen |
| Screw M3 x 6, stainless, ISO 7380 | 6 + 4 spare | any | points 1 to 6 | chosen |
| Screw M3 x 5, stainless, ISO 7380 | 2 + 2 spare | any | points 8 and 9 | chosen |
| Screw M3 x 4, stainless, ISO 7380 | 1 + 2 spare | any | point 7 | chosen |
| Toothed washer, hole 6.5 mm, outside 10.2 mm or less | 4 | any | antenna sockets, if they come without | chosen |

## Tools

- Ball-end hex driver 2.0 mm for the 4 card guide foot screws: blade 150 mm or longer, or a slim handle (12 mm or thinner) with a blade of 90 mm or more. It is used tilted by 10 to 25 degrees.
- Torque screwdriver, 0.35 to 0.5 Nm; feeler gauge; calliper; multimeter.
