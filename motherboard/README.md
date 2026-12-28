<!--
SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0
-->
# Inclusia Hub Motherboard v1.0.0-rc.3: schematic and manufacturing files

The Motherboard is the main board of the Inclusia Hub. It carries the processor module and joins all the other boards and
cards: seven card slots, the power inputs, the network, USB, microSD, the front panel, the fan and the HALL Board.

**Status: release candidate v1.0.0-rc.3.**

![Top view of the Motherboard v1.0.0-rc.3 on white, with its printed labels readable. Along the top edge, from the left: “USB-C IN 20 V”, “DC IN 24 V, CENTER +”, “USB-A 1, 2 A”, “USB-A 2, 0.5 A” and “USB-A 3, 0.5 A” with the line “ALL USB-A: 2.5 A MAX”, the microSD slot, the BOOT button, “ETHERNET 1”, “USB-C SERVICE, NO POWER IN” and the RESET button. Below them the “POWER BOARD IN 1” and “IN 2” sockets on the left and “FAN 12 V” on the right. In the middle the board name “INCLUSIA HUB MOTHERBOARD v1.0.0-rc.3, CERN-OHL-S-2.0, Designed in Dryopi 2026” and the “HALL BOARD” header. Along the bottom the seven card sockets “SLOT 1” to “SLOT 7”. On the left edge the “FRONT” header; on the right edge the “POWER BOARD” header, and beside it the processor module marked ESP32-P4-Core, “SCREEN 5 V” and “ETHERNET 2”](../images/motherboard-top.jpg)

*Motherboard v1.0.0-rc.3 from above, a computer image made from its design files, not a photograph. The processor module is fitted by hand.*

**Read [Before you order or fit parts](#before-you-order-or-fit-parts) first.** The manufacturing files alone do not say everything.

## Which boards go with it

| Part | Goes with the Motherboard v1.0.0-rc.3 |
|---|---|
| HALL Board v1.0.0-rc.2 | Yes. It works with the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 |
| HALL Board v1.0.0-rc.1 | Designed to work, with its own power inputs left unused (checked from the design files only) |
| P4 Card v1.0.0-rc.2 | Yes. It pairs with the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same slot and P7 circuit) |
| Power Board, S31 Card, P4 Card, Audio IN Card, Audio OUT Card v1.0.0-rc.1 | Designed to work (checked from the design files only) |
| The case set v1.0.0-rc.3 in [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure) | Yes. Drawn for v1.0.0-rc.2; on v1.0.0-rc.3 only small parts moved, none added or taller (checked from the board files) |

Where a HALL text names only the Motherboard v1.0.0-rc.2, it was written before v1.0.0-rc.3.

## Before you order or fit parts

> **Safety.** The Hub runs on 12–24 V DC from an external, certified power adapter. Never connect mains voltage to any
> connector. You use these files at your own risk (see [LICENSE](LICENSE)).
> The numbers are calculated or come from datasheets and design files; there are no measured values yet.

**Power**

1. Never connect a 24 V supply to the barrel jack J1902 without the Power Board connected.
2. J1902 is rated 5 A. On this board a fuse (F1901, 4 A) protects only the branch from the jack to the USB-A supply; the fuses of
   the main path are on the Power Board. Use a supply with its own current limit, or put a 5 A fuse in the lead. With a 12 V
   supply, keep the input below 5 A.
3. The 12 V jumpers of the slots (JP1101 to JP1701) ship open. Fit one only for a card that needs 12 V, at most 0.5 A per card.

**Cards in the slots**

4. The slots have no key pin. Plug a card in by the pin 1 mark, and only with the box switched off and unplugged.
5. 3.3 V: slots 4 and 6 give up to 0.5 A. The other slots give up to 0.1 A, including the board's own buffers in that slot. A card
   that needs more than 0.1 A goes in slot 4 or 6, or makes its own 3.3 V from the 5 V pins.

**Firmware**

6. The [public firmware](https://github.com/ecoframes-inclusia/inclusia-hub-firmware) runs today on the Inclusia Hub development prototype
   (Waveshare ESP32-P4-Module-DEV-KIT and Espressif ESP32-S31 boards). Its
   support for the boards of the Inclusia Hub is under development.

**Ordering the board**

7. 8 layers, stack-up JLC08161H-3313, 1.6 mm, ENIG. **The vias must be epoxy filled and capped.** The Gerber files cannot say
   this: choose it in the order form and write it in the order remark. 757 of the 3,753 vias touch a solder pad; they are listed
   in `manufacturing/Inclusia_Motherboard_v1.0.0-rc.3_VIAS_FILLED_CAPPED.csv`.
8. The Gerber files hold the bare board, 185.2 × 125.78 mm, without edge rails. Agree on rails with the board maker before
   assembly. The rear sockets stand 2.5 mm over the edge: keep a gap free there.
9. The zero point of the placement file is the lower left corner of the board. Check the placement preview before you confirm.
10. The CHASSIS copper is in separate groups on purpose. The metal case and its screws join them. Make it as drawn.

**Parts**

11. The board has 1,009 part positions: 942 parts placed by the assembler, all on the top side; the processor module U201, fitted
    by hand; and 66 positions that stay empty on purpose.
12. R505 and R506 must stay empty.
13. **R1919 is a 1 mΩ part (LCSC C7467246), not a 0 Ω link.** Never leave it out, and never use a common 0 Ω
    resistor such as C17888: it is not rated for the current.
14. The 3.3 V parts differ from slot to slot. Slots 4 and 6 have a converter; slots 1, 2, 3, 5 and 7 have a regulator. Never fit
    both in one slot.
15. U201 (Waveshare ESP32-P4-Core-32MB) is fitted by hand after assembly. The assembler puts no part and no solder paste there.
16. U1912 needs the 31 openings of the paste layer as drawn. Without them the chip gets no solder.

## Files

| File | What it is for |
|---|---|
| `schematic/Inclusia_Motherboard_v1.0.0-rc.3_SCH.pdf` | Schematic, 30 pages |
| `manufacturing/Inclusia_Motherboard_v1.0.0-rc.3_GERBER.zip` | Gerber and drill files, without edge rails |
| `manufacturing/Inclusia_Motherboard_v1.0.0-rc.3_BOM.xlsx` | Parts list: 151 lines, 145 order codes, 942 parts |
| `manufacturing/Inclusia_Motherboard_v1.0.0-rc.3_CPL.xlsx` | Placement file: 942 placements |
| `manufacturing/Inclusia_Motherboard_v1.0.0-rc.3_VIAS_FILLED_CAPPED.csv` | The 757 vias that touch a solder pad |
| `manufacturing/jlcpcb/` | The same parts list and placement file in one CSV format for every board |
| `CHANGELOG.md` | What changed from v1.0.0-rc.1 to v1.0.0-rc.3 |
| `CONTRIBUTORS.md` | Contributors and the statement on AI assistance |
| `NOTICE`, `LICENSE` | Licence notice and full text of the hardware licence |
| `SHA256SUMS.txt` | SHA-256 of every other file in this folder; check with `sha256sum -c SHA256SUMS.txt` |

This folder holds no datasheet, test plan or 3D model for v1.0.0-rc.3. The documents and the 3D model of the earlier Motherboard
are in [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/motherboard). They
describe that board only: do not use them for v1.0.0-rc.3.

Licence: hardware CERN-OHL-S-2.0; documents CC BY-SA 4.0.
