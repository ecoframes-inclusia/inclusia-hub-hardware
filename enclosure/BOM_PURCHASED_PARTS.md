<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# Purchased parts for one box

**Status: release candidate, under development.** This list was made from the 3D model. The whole set has not been assembled yet. The same list is in [BOM_PURCHASED_PARTS.csv](BOM_PURCHASED_PARTS.csv).

- Boards, cards and the leads between boards are in the documents of each board, not here.
- "OPEN" means: not decided or not checked yet.
- An empty part number means: any part with this size is fine.
- We give links, not 3D models. The models belong to their makers.
- Links and stock were looked at in December 2026. Check them again before you buy.


## Screen and controls

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Touch screen, 8 inch, DSI | 1 | [Waveshare 8-DSI-TOUCH-A](https://www.waveshare.com/product/8-dsi-touch-a.htm) | front panel | chosen |
| Push button, 22 mm, touch type, with light ring | 2 | [Schurter CPS22 series](https://cz.schurter.com/en/cps) | lid | OPEN: full order code |
| Headset jack, 3.5 mm, 4 contacts | 1 | [Same Sky SJ-43514](https://www.sameskydevices.com/product/interconnect/connectors/audio-connectors/jacks/sj-43514) | left wall | OPEN: its small holder board is not designed yet |

## Back panel

This list is for the HALL Board v1.0.0-rc.1. The HALL Board v1.0.0-rc.2 has its serial socket on the board, so it does not use the serial lead.

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| XLR socket, 3-pin male | 8 | [Neutrik NC3MD-L-1](https://www.neutrik.com/en/neutrik/products/xlr-connectors/xlr-chassis-connectors/dl-series) | audio outputs | chosen |
| XLR socket, 3-pin female | 3 | [Neutrik NC3FD-L-1](https://www.neutrik.com/en/neutrik/products/xlr-connectors/xlr-chassis-connectors/dl-series) | audio inputs | chosen, check availability |
| XLR socket, 5-pin female | 1 | [Neutrik NC5FD-LX](https://www.neutrik.com/en/neutrik/products/xlr-connectors/xlr-chassis-connectors/dlx-series) | DMX output. Not the -L-1 type: that one joins pin 1 to the case | chosen, low stock seen |
| Antenna lead, SMA female panel socket to u.FL plug, 150 mm | 4 | HJ Tech HJ-IPEX1-SMA-RG1.13, 150 mm (LCSC C2689498) | antennas | chosen, low stock seen |
| Serial lead, 10-pin ribbon socket to 9-pin D-sub male, 150 to 200 mm | 1 | [made with TE Connectivity 1658613-4](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/1658613-4/825388) | serial port | OPEN: buy one and measure it before the back panel is made |
| Jack screw 4-40 UNC, thread 5.4 mm or longer | 2 | any | serial port | chosen |
| Terminal plug, 4-way, 3.5 mm | 1 | [Phoenix Contact 1840382 (MC 1,5/ 4-ST-3,5)](https://www.phoenixcontact.com/us/products/1840382/pdf) | contact inputs | chosen |
| Terminal plug, 6-way, 3.5 mm | 1 | Phoenix Contact 1840405 (MC 1,5/ 6-ST-3,5) | relay contacts | chosen |
| Plastic optical fibre, 3 mm, bend radius 32 mm or more | about 0.3 m | Mitsubishi ESKA CK-120 | lights of inputs 1 and 2 | OPEN: cut lengths |
| LED, 3 mm, with 2-wire lead, 180 mm | 1 | any | light of input 3 | OPEN: LED type |

## Cooling

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Fan, 92 x 92 x 14 mm, 12 V, PWM | 1 | [Noctua NF-A9x14 PWM](https://noctua.at/en/products/fan/nf-a9x14-pwm/specification) | on the Power Board | chosen |
| Gap pad 1.5 mm, about 100 x 100 mm | 1 | [Henkel Bergquist TGP 3500ULM](https://datasheets.tdx.henkel.com/BERGQUIST-GAP-PAD-TGP-3500ULM-en_GL.pdf) | Power Board to right wall | chosen |
| Gap pad 1.0 mm, 27 x 27 mm | 1 | [Henkel Bergquist TGP 3500ULM](https://datasheets.tdx.henkel.com/BERGQUIST-GAP-PAD-TGP-3500ULM-en_GL.pdf) | cooling block to Motherboard | chosen |
| Phase-change pad 0.25 mm | 2 strips | [Honeywell PTM7950](https://advancedmaterials.honeywell.com/pl/en/products/semiconductor-materials/thermal-management/phase-change-materials/ptm7950) | card guides to left wall | chosen |
| Thermal gel | 1 cartridge | [Parker THERM-A-GAP GEL 30](https://ph.parker.com/us/17051/en/therm-a-gap-gel-30-high-performance-fully-cured-dispensable-gels) | 4 wall grooves | chosen |
| Stainless wave strip 0.1 mm, free height about 0.4 mm | 4 | any | wall grooves | OPEN: source |
| Plastic leaf spring (acetal or PEEK) | 14 | any | card slots, 2 per card | OPEN: source |
| Soft thermal pad, 0.25 mm or less, silicone-free, strips | 14 | any | card slots | OPEN: type |

## Feet and rods

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Aluminium foot, 30 mm wide, 10 mm high, hole 4.5 mm | 4 | any | floor | chosen |
| Screw M4 x 10, button head ISO 7380, black | 4 | any | feet | chosen |
| Threaded rod M4, DIN 976, about 153 mm, cut at assembly | 4 | any | front to back panel | chosen |
| Cap nut M4, DIN 1587, stainless A2 | 4 | any | back panel | chosen |
| Toothed washer M4, DIN 6797 A, stainless | 4 + 2 spare | any | under the cap nuts | chosen |
| Thread locker, medium strength | 1 small bottle | Loctite 243 | 2 of the 4 rods | chosen |

## Motherboard and HALL Board

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Standoff M2.5, brass, male-female, 6 mm, hex 5, stud 4 mm or shorter | 15 | any | floor to Motherboard | chosen |
| Standoff M2.5, nylon, 6 mm | 4 | any | support pillars, no screw | chosen |
| Screw M2.5 x 6, socket head ISO 4762, no washer | 7 | any | Motherboard | chosen |
| Screw M2.5 x 10, socket head ISO 4762, no washer | 4 | any | card guide feet | chosen |
| Standoff M2.5, brass, male-female, 11 mm, hex 5, stud 5 to 6 mm | 4 | any | HALL Board | chosen |
| Screw M2.5 x 6 | 4 | any | HALL Board | chosen |
| Jumper cap 2.54 mm, no grip, 2.6 mm wide or less | 2 | any | JP1101 and JP1201 | OPEN: 2 more for JP1401 and JP1601? |

## Power Board and fan

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Spacer, stainless A2, inside 2.7, outside 5.0 (never above 5.5), 1.10 mm thick | 9 | any | Power Board to right wall | OPEN: source |
| Screw M2.5 x 8, button head ISO 7380 | 5 | any | Power Board | chosen |
| Standoff M2.5, male-female, hex 4.6, 12 mm, stud 6 mm | 4 | LCSC C50377852 | fan | chosen |
| Washer 0.5 mm, nylon, inside 3, outside 6 | 3 | any | under the fan standoffs | chosen |
| Washer M2.5, brass, DIN 125-A, 0.5 mm | 1 | any | under the fan standoff at board position (96, 96) | chosen |
| Screw M2.5 x 16, pan head | 4 | any | fan | chosen |

## Other screws

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Screw M3 x 8, button head ISO 7380 | 4 | any | card guides to left wall | chosen |
| Screw M3 x 6, countersunk ISO 7046-1, not longer | 2 | any | cooling block | chosen |
| Screw M3 x 8, countersunk, stainless | 24 | any | XLR sockets | OPEN: check the length on the first socket |
| Screw M3 x 10, not longer | 4 | any | screen clamps to the side walls | calculated, check on the first unit |
| Screw M2.5 | 4 | any | screen clamps to the screen (clamp 3.0 mm thick) | OPEN: length |
| Screw M2.5 | 2 | any | headset jack | OPEN: length |
| Screw M2.5 x 16, pan head | 2 | any | fibre clip | chosen |
| Screw M2.5 x 6, pan head | 1 | any | light clip | chosen |

## Bonding

| Item | Quantity | Maker and part number | Use | Status |
|---|---|---|---|---|
| Flat braid 6 mm wide or more, in a sleeve, M3 rings (8.0 wide or less), 80 mm | 3 + 1 spare | any | points 1-3, 2-4, 8-9 | chosen |
| Wire 1.5 mm², M3 rings (8.0 wide or less), 80 mm | 2 + 1 spare | any | points 1-5, 2-6 | chosen |
| Wire 1.5 mm², M3 rings (8.0 wide or less), 250 mm | 1 + 1 spare | any | points 5-7 | chosen |
| Toothed washer M3, DIN 6797 A, stainless | 18 + 7 spare | any | bonding screws | chosen |
| Screw M3 x 6, stainless, ISO 7380 | 6 + 4 spare | any | points 1 to 6 | chosen |
| Screw M3 x 5, stainless, ISO 7380 | 2 + 2 spare | any | points 8 and 9 | chosen |
| Screw M3 x 4, stainless, ISO 7380 | 1 + 2 spare | any | point 7 | chosen |
| Toothed washer, hole 6.5 mm, outside 10.2 mm or less | 4 | any | antenna sockets, if they come without | chosen |
| Polyimide tape | 1 small roll | any | over point 1 | chosen |
