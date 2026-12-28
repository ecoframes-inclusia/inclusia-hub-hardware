---
doc_id: INC-S31-BG
title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, module fitting and checks on arrival"
doc_type: Build guide
board: "S31 Card (two-module LE Audio broadcast card)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub S31 Card v1.0.0-rc.1 (silkscreen “INCLUSIA S31 CARD / REV A 2026-12”), order files with Gerber zip SHA-256 f439533291e6e4d1…"
revision: "1.7"
status: Preliminary
date: 2026-12-28
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, see the colophon)"]
reviewers: ["Sophia Papachristou, independent review (AI-assisted, see the colophon)"]
approver: Kyriakos Liarakos (project owner)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk (the complete design source)"
summary: >-
  How the S31 Card v1.0.0-rc.1 is ordered and built: the public order files, every JLCPCB option
  with its reason, the parts left unfitted, hand-fitting the two radio modules, checks on arrival,
  first programming, installing the card and the polarity of the 30 polarised parts. Preliminary: release candidate, under development.
keywords: [build guide, ordering, JLCPCB, PCBA, ENIG, hand assembly, LGA module, S31 Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent AI-assisted review (REVIEW_r1.0.md) applied and aligned with INC-S31-TP r1.1: stage-1 current and rail limits, joint checks by function, module 2 without a Hub, stencil and reflow profile, USB speed, R502 option, antenna mapping, netlist in the order files", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Two AI-assisted reviews (REVIEW_r1.2.md) applied: values of the empty positions, BOM file encoding, SMA label names, rotation note, EN before IO61", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "r1.3: names aligned to the Inclusia naming standard 2026-12-14 (former names: S31 card Rev A, rev A2, INC-S31C). No technical change; schematic PDF re-exported with the new names", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Power Board written as its official name; “next board version” as in the other boards; official titles in the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance renewed; order, review and approval dates and order status removed; safety notes added; one rule for fitting and removing the card. No change to the circuit or to any value", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-S31-DS, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-S31-TP, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Before you start {#sec-before}

**Status: Preliminary. Release candidate v1.0.0-rc.1; under development; no measured values.** Nothing in this note has been tried on a real card yet. Numbers are marked [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN marks what the sources do not settle.

> [!WARNING] **Safety notes for the S31 Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - At the first power-up on the bench, use a current-limited 5 V supply: 100 mA without modules, 0.35 A with modules. The card has no fuse.
> - Never write module eFuses on this card (its rail is 3.35 V; the limit for eFuse writing is 3.3 V), and never burn EFUSE_JTAG_SEL_ENABLE.
> - Never transmit without an antenna or a 50 Ω load on each module, and not with an Inclusia S31 module before the firmware has its transmit-power ceiling: either can damage the module.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

What the factory does and what you do:

- **JLCPCB** makes the 4-layer board and places the 116 top-side parts of the BOM, including a hand-soldered slot header J101 [D].
- **You** fit the two radio modules (U301, U401) by hand, check the card, program the modules and fit the card into the Hub.

> [!CAUTION] The radio modules and the CH334F USB hub are sensitive to static (Espressif module rating ±2000 V HBM [D]; Inclusia S31 module rating OPEN) and to moisture (level 3 [D]). Work at an ESD-safe bench and keep the modules in their sealed bags until you fit them.

> [!WARNING] Do not let a module transmit until the radio conformity of the product is settled (INC-S31-DS, compliance) and, with an Inclusia S31 module, until the firmware has its transmit-power ceiling. Too much drive destroys the module's amplifier [D].

### Abbreviations

Table: Abbreviations used in this note (the full list is in INC-S31-DS) {#tab-bgabbr}

| Abbreviation | Meaning |
|---|---|
| BOM, CPL | bill of materials; component placement list |
| DNP | do not place: a footprint left empty |
| EN | enable (reset) pin of a module |
| ENIG | electroless nickel immersion gold, a flat pad finish |
| ESD, HBM | electrostatic discharge; human-body model rating |
| I²C | a two-wire control bus |
| LGA, QFN | packages with flat pads underneath |
| MSL | moisture sensitivity level |
| PSELF | the USB hub pin that sets self- or bus-powered |
| ROM loader | the chip's built-in program that receives new firmware |
| SAC305 | a lead-free tin-silver-copper solder |
| SMA, u.FL | rear-panel antenna socket; tiny push-on antenna socket on each module |
| UART | serial port |

## What you need {#sec-need}

### Order files

These are the public order files of v1.0.0-rc.1, published in the folder `order_files/` beside these documents. Upload the first three exactly as published; the netlist is for checking only.

Table: Public order files {#tab-files}

| Original name | Size | SHA-256 | Content |
|---|---|---|---|
| `S31_card_Gerber.zip` | 541,964 bytes | f439533291e6e4d1aac99c201543fab60f8bcd01b852a0fa62c9c39226d65508 | Gerber and drill files, EasyEDA Pro v4.1 export; no impedance table |
| `S31_card_BOM.csv` | 3,114 bytes | 359f447d80b1f8f5657b43d86d71d2966e6b732b6f953f93b726130f30d1f539 | 30 lines, 116 parts, LCSC part numbers; UTF-8 text, tab-separated |
| `S31_card_CPL.csv` | 24,571 bytes | be1db243d6b56c43590b1f872cf8ed0915af38ab9d82428d36bca237a9e8b827 | Placement of the same 116 parts, all top side (tab-separated) |
| `S31_card_netlist_PADS.txt` | 9,217 bytes | 9dc941847d327f842fe206f1490bfc27225b7ed5be17498afc54c258b0534ca8 | Netlist of all 156 positions (PADS format), for checks; not uploaded to JLCPCB |

The CPL holds only the parts in the BOM. The 40 positions that stay empty are left out on purpose, so JLCPCB can neither place them nor reject the file [D]. A full placement export with all 156 positions exists for reference only; never upload it.

### Parts of the BOM

Of the 30 BOM lines, 12 are JLCPCB Extended parts, one (SRV05-4) is on JLCPCB's Promotional list, and the other 17 are Basic parts [D]. Each Extended part stays because no Basic part does the job: the power switch, the bucks and their inductors, the supervisors, the I²C buffer and expander, the ID memory, the open-drain buffers, the USB hub, the USB-C port, the slot header and the hub crystal [D]. JLCPCB matched all 30 lines with none short [D].

### Parts you buy separately

Table: Parts not in the factory order {#tab-extra}

| Item | Quantity | Notes |
|---|---|---|
| Radio module: Inclusia S31 module or Espressif ESP32-S31-WROOM-3U | 2 per card | Either type fits either position (INC-S31-DS, module compatibility). Supply of either type: OPEN |
| Antenna, 2.4 GHz, SMA male, 1.9 dBi (BAT WIRELESS BW2.4JWX105-7KJ, LCSC C497017) | 4 per Hub | One per module [D] |
| Pigtail, IPEX Gen 1 to SMA bulkhead, RG1.13, 200 mm (BWIPX1-SMA-1.13L200, LCSC C784405) | 2 per Hub | For the card in slot S5 [D] |
| Pigtail, IPEX Gen 1 to SMA, RG1.13, 150 mm (HJ-IPEX1-SMA-RG1.13-L=150mm, LCSC C2689498) | 2 per Hub | For the card in slot S7; C784405 is the fallback, with the extra length coiled [D] |
| Solder paste for the module lands | – | The factory puts no paste on the module lands [D] |
| Stencil for the two module lands, 0.10–0.12 mm | 1 | Not part of the order, and no paste file for the module lands is published (OPEN); cut it from the land drawing of the WROOM-3U datasheet (figure 11-2). See @sec-modules |

### Tools

- ESD-safe bench, wrist strap, tweezers, magnifier or microscope.
- Hot-air station with bottom preheat, or a small reflow oven, for the modules.
- Multimeter; bench supply 5 V / 2 A with a current readout; oscilloscope of 100 MHz or more for the bring-up (INC-S31-TP) [D].
- USB-C cable to a PC.
- To run both modules at once without a Hub: a USB-to-I²C adapter with 3.3 V logic and 4.7 kΩ pull-ups, and a 3.3 V supply for J101 pins 1 and 17 (method A of INC-S31-TP) [D].
- A Hub slot, or a slot adapter, for the system tests [D].

## Ordering the PCB and assembly {#sec-order}

### PCB options

Table: JLCPCB PCB options, with the reason for each {#tab-pcbopt}

| Option | Setting | Why |
|---|---|---|
| Base material | FR-4, TG135 | Standard material; the card runs at up to 66.9 °C air [D] |
| Layers | 4 | Solid ground plane under all signals; the card build standard of the project [D] |
| Size and quantity | 65 × 100 mm, 5 boards, 1 design | Card outline of the slot standard [D] |
| Delivery format | Single PCB | 5 boards are under the 30-board panel threshold of Economic assembly [D] |
| Thickness | 1.6 mm | Slot guides and header [D] |
| Specify stack-up | Yes: JLC041611-7628 | The stack-up with **1 oz inner copper**, which spreads the module and buck heat into the ground planes and guide strips [D] |
| Impedance control | No requirement | The module USB links run at full speed (12 Mb/s) and the other lines are slow. The short upstream pair from J201 to the hub can run at high speed (480 Mb/s); its track widths are set for this stack-up and it is checked on the bench (INC-S31-TP) [D] |
| Colour | Green mask, white silkscreen | Same on all project boards [D] |
| Via covering | Plugged | Tented was not offered for this board. JLCPCB does not ink-plug vias closer than 0.35 mm to a pad; it leaves them as in the Gerber [D]. So the 80 module ground vias stay covered by the solder mask. The 4 vias in the USB hub's centre pad stay open on top. No remark was needed [D] |
| Surface finish | ENIG, 1 µ″ gold | Flat pads for the hand-fitted LGA modules (including their nine centre ground pads), the 0.5 mm-pitch QFN centre pad of the USB hub and the 0.5 mm-pitch SOT-583 power switch [D] |
| Copper weight | 1 oz outer, 1 oz inner | Heat path (see stack-up) [D] |
| Minimum via | 0.3 mm hole / 0.4–0.45 mm pad | The option without a surcharge; 643 vias, all 0.30 mm; 80 of them with 0.45 mm pads between the module centre pads [D] |
| Electrical test | Flying probe, fully tested | Bare-board opens and shorts [D] |
| Mark on PCB | Remove mark | The silkscreen carries the project's own marks; there is no space reserved for an order number [D] |
| Confirm production file | Yes | To check JLCPCB's edited production files before manufacture [D] |
| Board outline tolerance | ±0.2 mm (regular) | Enough for the slot guides [D] |
| Gold fingers, castellated holes, edge plating, blind slots, UL marking | No | Not used [D] |
| PCB remark | “Stack-up JLC041611-7628 (1 oz inner) requested; no impedance control. Zip SHA-256 f439533291e6e4d1” | Ties the order to the exact files [D] |

### Assembly options

Table: JLCPCB assembly options, with the reason for each {#tab-pcbaopt}

| Option | Setting | Why |
|---|---|---|
| Assembly type | Economic | The 65 mm side is below the 70 mm minimum of Standard assembly; Economic takes 2–50 boards and ENIG up to 50 [D] |
| Assembly side | Top side only | All parts are on the top side [D] |
| Quantity | 5 (all boards) | [D] |
| Tooling holes | Added by JLCPCB | [D] |
| Confirm parts placement | Yes | To check JLCPCB's placement of every polarised part before production. The preview was checked: 30 of 30 polarised parts correct [C] |
| Bake components | No | Decided by the project lead. The CH334F is moisture level 3 [D]; inspect its joints on arrival (@sec-inspect) |
| Photo confirmation | No | Decided by the project lead |
| Board cleaning, conformal coating | No | Not needed inside the Hub |
| Solder paste | High temperature (lead-free) | Every reflowed part is rated for 260 °C or more, against Economic's fixed 255 ± 5 °C profile, except the CH334F, which has no published rating (question for JLCPCB, below) [D] |
| Flying probe test of the assembly | No | Not offered for this order [D] |
| Function test | No | The card cannot work without its hand-fitted modules |
| Assembly remark | DNP and hand-fit list (U301, U401: modules fitted by the customer) | Tells the factory the empty module lands are intended [D] |
| Files | BOM and CPL above; no substitutions | [D] |

### Parts not fitted (DNP)

The schematic has 156 positions; 116 are fitted by the factory and 40 stay empty [D].

Table: Positions left empty {#tab-dnp}

| Positions | What | When to fit |
|---|---|---|
| U301, U401 | The two radio modules | Always, by hand (@sec-modules) |
| TP101, TP110–TP115, TP117–TP119, TP301–TP307, TP401–TP407 | 24 bare test pads | Never: they are pads only |
| C208, R211 | VBUS snubber: C208 4.7 µF 0805, R211 1 Ω 0603 [D, schematic] | Only if the USB hot-plug test shows a peak above 5.8 V [D] |
| C209, C210 | Buck feed-forward capacitors, 12 pF C0G 0402 [D, schematic] | Only if the bench load-step test asks for them [E] |
| C304, C305, C404, C405 | Capacitors on the module USB lines, 22 pF C0G 0402 [D, schematic] | Footprints for later use [D] |
| Q501, Q502, R503–R505 | Holds the USB hub in reset when no USB host is present: Q501, Q502 2N7002; R503 10 kΩ; R504, R505 100 kΩ [D, schematic] | Only after a bench check (INC-S31-TP) [D] |
| R502 | Strap on the hub's PSELF pin, 10 kΩ [D, schematic]; left open, the hub reports itself as self-powered | Not planned [D] |

### Questions for JLCPCB

The answers are not recorded in this note (OPEN).

- The CH334F (LCSC C5187527) has no published reflow peak or moisture rating in its datasheet; JLCPCB's part page lists moisture level 3. Ask whether it is fine on the 255 ± 5 °C profile [D].
- The 80 module ground vias have a 0.075 mm annular ring (0.30 mm hole, 0.45 mm pad) [C]; confirm that this via option is accepted without a surcharge.
- If an engineer asks about the vias near the module and hub centre pads: leave them as in the Gerber; do not plug them [D].

## Incoming inspection {#sec-inspect}

Check each card before you fit the modules.

1. **Count and identity.** Five boards; top silkscreen “INCLUSIA S31 CARD” and “REV A 2026-12” [D]. The silkscreen “INCLUSIA S31 CARD / REV A 2026-12” marks S31 Card v1.0.0-rc.1.
2. **Module lands are bare.** U301 and U401 have no paste, no solder and no parts, including the nine diamond-shaped centre pads and the alignment dots ST1–ST4 [D]. The 24 test pads are bare too.
3. **Polarity.** Check the pin-1 mark of each of the 30 polarised parts against @tab-polarity in the annex.
4. **Slot header J101.** The plastic body sits on the bottom edge; the 40 pins point straight down past the edge, all parallel; pin 1 (marked “1”) at the front end [D].
5. **USB-C J201.** On the top edge near the front; the opening faces out over the edge, which it overhangs by 1.01 mm [D].
6. **USB hub U501.** Side fillets on all 24 pins. Small solder bumps under the bottom mask around x 38.5, y 71 are possible (solder wicking into the centre-pad vias) and harmless where nothing touches them [E].
7. **No shorts (stage 0 of INC-S31-TP)** [D]:
   - slot 5 V, card 5 V, 3V3_A, 3V3_B and slot 3.3 V to ground: each more than 1 kΩ;
   - J101 pins 1 and 17 to 3V3_A and 3V3_B: open;
   - J101 pin 39 to ground: less than 1 Ω.
8. **Power without modules (stage 1 of INC-S31-TP)** [C]. Do this before fitting modules: a wrong rail then costs no module.
   - 5 V on J101 pins 2 and 4, no load: 3V3_A and 3V3_B between 3.23 V and 3.554 V. The upper value includes the regulators' light-load (power-save) offset; 3V3_B has almost no load without its module. At start-up the rails never exceed 3.60 V.
   - With a 10 Ω load on each rail in turn: 3.23–3.47 V.
   - 5 V current with no modules and no USB host: record it; stop above 100 mA. The USB hub runs on 3V3_A and its current depends on the host [D].

## Hand assembly {#sec-modules}

### Fitting the two radio modules

The two module lands are 5.0 mm apart [D]. Once one module is soldered, its body is 4.5 mm from the other land. A stencil with a normal 5 mm border then no longer lies flat [D]. So print paste on both lands first, place both modules, and reflow once.

1. **Moisture.** Fit the modules within 168 hours of opening their bag, at 25 ± 5 °C and 60 % RH at most; otherwise bake them first [D, WROOM-3U datasheet].
2. **Stencil.** A separate stencil, 0.10–0.12 mm thick, for the module land pattern. Edge pads 1:1; the nine centre squares at about 50–60 % (windowpane) [D]. No stencil file is published (OPEN): cut it from the land drawing of the WROOM-3U datasheet (figure 11-2). Nothing on the card is closer than 3.02 mm to a module land [D], so a frame of up to 3 mm around each land lies flat. If you must paste one land at a time, cut the border to 4 mm or less on the side facing the other land [D].
3. **Paste.** Print paste on all edge and corner pads of **both** lands. The centre pads are optional: paste them at 50–60 %, or leave them dry. If you solder them by hand afterwards, use a little more solder, because the mask ring of the gap vias is only 0.11–0.13 mm [D].
4. **Place.** Put module pin 1 on the land's pin-1 corner: the cut corner of the first centre pad. That is the rear-top corner of the land (towards the card centre, away from the slot header), where the module's u.FL socket sits. Pad 1 is at x 25.5, y 33.4 mm (U301) and x 25.5, y 59.8 mm (U401) [D]. Use the alignment dots at two corners of each land [D].
5. **Reflow once**, both modules together, on a hot plate or with hot air and bottom preheat. Keep the hot-air nozzle off the nearby small parts.

Table: Reflow profile for the modules (Espressif WROOM-3U datasheet, figure 12-1) {#tab-reflow}

| Phase | Setting |
|---|---|
| Solder | Lead-free Sn-Ag-Cu (SAC305) [D] |
| Ramp-up | 25 °C to 150 °C in 60–90 s, 1–3 °C/s [D] |
| Preheat | 150 °C to 200 °C for 60–120 s [D] |
| Above 217 °C | 60–90 s [D] |
| Peak | 235–250 °C [D] |
| Cooling | below 180 °C at 1–5 °C/s [D] |

Espressif asks for a single reflow of its module [D]. The Inclusia S31 module uses the same profile as a start value; it sees two reflows, one at its maker and one on your bench [D, Inclusia S31 module build note]. Record the profile you used in the unit record.

### After fitting: what proves the joints

There is no X-ray check. The joints are proven by looking and by function, not by meter readings.

- **Look.** Each module sits flat, not tilted. Every edge pad shows a fillet; no bridge and no solder ball under magnification.
- **Short check.** Repeat the short check of @sec-inspect step 7, and a resistance or diode test from ground to each module test pad, compared with a card without modules. This finds **shorts only**. It cannot prove that a pad is soldered, because each test-pad net also reaches other parts on the card [C, netlist].
- **Function.** For each module (INC-S31-TP, step H.7): its enable pin rises 131–367 ms after the rail; the ROM boot text appears on the UART; it enters the ROM loader; and it shows up on USB. A module that fails one of these has a suspect joint on that function: re-flow it before more tests. The ground and centre pads cannot be proven this way; the bench heat test is the indirect check [E].

> [!NOTE] If a module has to come off later, the other module and the parts within about 3 mm also get hot. Rework one module at a time and inspect its neighbour afterwards.

## Programming and identification {#sec-program}

The card firmware is not written yet (OPEN). The steps below put a module into its ROM loader so that firmware can be written over USB; they come from the bench test plan [D].

The card has no reset or boot buttons [D]. On the bench, power the card from the USB-C port J201 (lid off) or from 5 V on J101 pins 2 and 4. Without a Hub, only one module runs at a time: module 2 stays in reset until the expander releases it over the slot I²C bus, or until AUX1 selects it (which holds module 1) [C, netlist]. The PC then sees the running module's USB-Serial-JTAG port. To run both at once, use a bench I²C adapter on J101 (method A of INC-S31-TP), or a Hub slot.

Table: Entering the ROM loader without a Hub {#tab-rom}

| Module | Select it | Enter the ROM loader |
|---|---|---|
| Module 1 (U301) | Leave J101 pin 37 (AUX1) open: module 1 runs and module 2 stays in reset | Hold TP303 (IO61) to ground while you tap TP302 (EN) to ground; release EN first, then IO61 |
| Module 2 (U401) | Link J101 pin 37 (AUX1) to pin 39 (ground): module 1 is held in reset and module 2 is released | Hold TP403 (IO61) to ground while you tap TP402 (EN) to ground; release EN first, then IO61 |

Opening a USB console never resets a module: the card has no DTR/RTS auto-reset [D].

**ID record.** The slot ID memory (AT24CS02 at 0x50) is written once per card. Ground TP101 to lift the write protection, power the memory from 3.3 V on J101 pins 1 and 17, and write over the ID bus on pins 27 (SDA) and 28 (SCL). The card has no pull-ups on this bus; the Hub has 4.7 kΩ pull-ups, so a bench adapter needs its own [D]. The record content is in INC-S31-DS (firmware interface).

## Per-unit production test {#sec-test}

Every card passes the stages of INC-S31-TP before it goes into a Hub. In short [D]:

Table: Minimum test per card (limits from INC-S31-TP) {#tab-unittest}

| Stage | Check | Pass |
|---|---|---|
| 0, unpowered | Shorts and the PRES_N link (@sec-inspect) | as listed |
| 1, no modules | Rails at no load | 3.23–3.554 V; never above 3.60 V at start-up |
| 1, no modules | Rails with a 10 Ω load on each in turn | 3.23–3.47 V |
| 1, no modules | 5 V current | record; stop above 100 mA |
| H, modules fitted | Look; short check through the test pads | flat, fillets, no bridge; no short |
| H, modules fitted | Each module: enable rises, boot text on the UART, ROM loader, USB | all four, per module |
| 2, modules fitted | Current before the “go”, module 1 running, module 2 held | 0.35 A or less |
| 2, modules fitted | Modules seen over USB through the hub | 2 ports with the I²C adapter (method A); 1 port, the running module, without it (method B) |
| 3, in a Hub slot | ID memory read; TDM reception; current busy and peak | as in INC-S31-TP |

Record the results in the unit record (@sec-record).

## Installing into the Hub {#sec-install}

1. Switch the Hub off and pull the power plug. Fit or remove the card only with the box off and the power plug out.
2. The default Hub takes S31 Cards in slots S5 and S7 [D]. Slide the card into the slot guides with the components on the slot's component side and pin 1 of J101 at the front; press the header fully into the socket.
3. Connect the pigtails: on the card in S5, the 200 mm pigtails; on the card in S7, the 150 mm pigtails [D]. Push each u.FL plug straight down onto its module's socket until it clicks. Route the cables along the rear of the card, clear of the front and rear 3 mm guide strips; the exact route and clips are set by the enclosure design (OPEN).
4. Fit each SMA socket in its Ø6.5 mm panel hole with its nut and lock washer [D]. Match each module to its rear-panel SMA position as in @tab-antmap; the names are the panel labels of the Hub [D, order notes]. Each name, minus sign included, is the label printed beside its hole on the rear panel; it is not a voltage or a signal value.

Table: Module to rear-panel SMA position {#tab-antmap}

| Card slot | Module 1 (U301) | Module 2 (U401) | Pigtail |
|---|---|---|---|
| S5 | SMA −51 | SMA −79 | 200 mm |
| S7 | SMA 33 | SMA 61 | 150 mm |

5. Screw the antennas on by hand; they must tighten with no gap at the mating face. In each pair, the inner antenna stands upright and the outer one folds 90° outward; never fold one downwards [D].
6. Close the lid. The USB-C port is not reachable with the lid on [D].

## Unit record {#sec-record}

Keep one record per card.

Table: Unit record (one row per card) {#tab-unitrec}

| Field | Entry |
|---|---|
| Card serial (from the ID memory) | (to fill in) |
| Order set and Gerber hash | f439533291e6e4d1… |
| Module 1 type and its MAC address | (to fill in) |
| Module 2 type and its MAC address | (to fill in) |
| Modules fitted by, date, reflow profile used | (to fill in) |
| Stage 0–3 results (INC-S31-TP) | (to fill in) |
| DNP parts fitted later, and why | (to fill in) |
| Firmware version | (to fill in) |
| Slot (S5 or S7) and Hub serial | (to fill in) |
| Notes | (to fill in) |

## Troubleshooting the build {#sec-trouble}

Table: Build faults and first checks {#tab-trouble}

| Symptom | First check |
|---|---|
| A 3.3 V rail is missing | Short to ground on that rail (@sec-inspect step 7); the buck's joints; the 2.2 µH inductor |
| A rail is above 3.55 V | Divider resistors of that buck (110 kΩ and 24 kΩ, each built from two parts) [D] |
| Module 1 never starts | Expander U103 port P0.0 must be low; AUX1 (pin 37) must be high or open; the supervisor U302 and the EN pad TP302 |
| Module 2 never starts | It stays in reset until the expander sets P0.1 low, or AUX1 is low; check TP402 [D] |
| No USB ports on the PC | The USB-C cable carries data; the hub U501 joints and its 12 MHz crystal Y501; 3V3_A at the hub |
| Only one module on USB | That module's 22 Ω resistors and its D+ and D− test pads |
| Card resets when the radio starts | Load-step dip on the rail; must stay at 93 mV or less [C] (INC-S31-TP) |
| USB plug-in resets the card | Hot-plug peak on VBUS above 5.8 V: fit the snubber R211 and C208 [D] |
| Hub cannot read the ID memory | Slot 3.3 V on pins 1 and 17; U101 joints; TP114 and TP115 |

## Annex: Polarity of the 30 polarised parts {-}

Pin-1 positions from the placement file, as seen on the component side with the front edge to the left and the slot header at the bottom (as in the outline figure of INC-S31-DS). “Offset” is pin 1 relative to the part centre, in mm [C]. JLCPCB's placement preview was checked against this list: 30 of 30 correct [C].

The rotation is the placement-file value. It is counted from each footprint's own 0° position, so two parts with different rotations can still have pin 1 in the same corner.

Table: Polarised parts placed by the factory {#tab-polarity}

| Parts | Package | Rotation | Pin 1 | Offset x, y |
|---|---|---|---|---|
| D101, D202, D302, D402 | LED 0805 | 0° | right pad = anode; cathode to the left | +1.05, 0 |
| Q101, Q102, Q103, Q301, Q302, Q401, Q402, Q403, Q404 | SOT-23 | 0° | lower right | +1.00, −0.95 |
| U101 | SOT-23-5 | 0° | upper left | −1.30, +0.95 |
| U102 | VSSOP-8 | 0° | lower left | −0.98, −2.13 |
| U103 | TSSOP-24 | 0° | lower left | −3.58, −3.02 |
| U104, U105 | SOT-23-5 | 180° | upper left | −1.30, +0.95 |
| U201 | SOT-23-6 | 180° | upper right | +0.95, +1.20 |
| U202 | SOT-583 | 0° | lower left | −0.75, −0.74 |
| U203, U204 | SOT-23-5 | 0° | lower right | +1.30, −0.95 |
| U302 | SOT-23 | 0° | lower right | +1.00, −0.95 |
| U303 | SOT-23-5 | 0° | lower right | +1.30, −0.95 |
| U402 | SOT-23 | 180° | upper left | −1.00, +0.95 |
| U403 | SOT-23-5 | 180° | upper left | −1.30, +0.95 |
| U501 | QFN-24, 4 × 4 mm | 90° | lower right corner | +2.00, −1.25 |
| Y501 | Crystal 3.2 × 2.5 mm | 0° | lower left | −1.10, −0.85 |
| J101 | 2 × 20 right-angle header | 0° | front end (left), “1” mark at x 8.37, y 4.04 | −24.13, −1.27 |
| J201 | USB-C | 180° | symmetric part; the opening faces out over the top edge | – |

Table: Polarised parts fitted by hand {#tab-polhand}

| Part | Rotation | Pin 1 |
|---|---|---|
| U301 (module 1) | 270° | upper right corner of the land (rear-top), with the u.FL socket; pad 1 at x 25.5, y 33.4 |
| U401 (module 2) | 270° | upper right corner of the land (rear-top), with the u.FL socket; pad 1 at x 25.5, y 59.8 |

The 10 µF and 22 µF capacitors are ceramic and have no polarity [D].

## Colophon {-}

- **Document**: INC-S31-BG revision 1.7, Preliminary, 2026-12-28.
- **Source**: `docs_oshwlab/src/INC-S31-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project shared on the OSHWLab page.
- **How to cite**: EcoFrames (2026). *Inclusia Hub S31 Card v1.0.0-rc.1 - Build and Ordering Note* (INC-S31-BG, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
