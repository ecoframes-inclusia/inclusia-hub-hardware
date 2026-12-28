---
doc_id: INC-S31-DS
title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Datasheet"
subtitle: "Two-module Bluetooth LE Audio broadcast card for the Inclusia Hub"
doc_type: Datasheet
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
  Datasheet of the S31 Card v1.0.0-rc.1: features, block diagram, the 2 × 20 slot header pinout with signal
  directions, module positions and the antenna path, ratings, power, RF, thermal and mechanical data, the
  firmware interface and the known limitations. Preliminary: release candidate, under development, no measured values.
keywords: [datasheet, S31 Card, ESP32-S31, ESP32-S31-WROOM-3U, LE Audio, broadcast audio, TDM, slot standard, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent AI-assisted review (REVIEW_r1.0.md) applied: USB upstream speed, reset-margin wording, firmware behaviour as intent, strapping rule, ESD rating per module type, markers, R502 option, complete-source statement", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Two AI-assisted reviews (REVIEW_r1.2.md) applied: slot signal pins on USB-C power, slot 5 V normal and fault values, heat figure, Espressif module current, figure axes, limitations 20–22, abbreviations", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "r1.3: names aligned to the Inclusia naming standard 2026-12-14 (former names: S31 card Rev A, rev A2, INC-S31C). No technical change; schematic PDF re-exported with the new names", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Power Board written as its official name; “next board version” as in the other boards; official titles in the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance renewed; order, review and approval dates and order status removed; safety notes added; limitations 19 and 20 and the 3D model entry corrected. No change to the circuit or to the values of the card", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-S31-PB, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-S31-AR, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-S31-TP, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
  - {id: INC-S31-BG, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

**Status: Preliminary. Release candidate v1.0.0-rc.1; under development; no measured values.** Every number is marked: [D] from a part datasheet or a design document, [C] calculated, [E] estimated, [T] a target. OPEN marks a value or question the sources do not settle. Annex A lists the sources.

> [!WARNING] **Safety notes for the S31 Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - At the first power-up on the bench, use a current-limited 5 V supply: 100 mA without modules, 0.35 A with modules. The card has no fuse.
> - Never write module eFuses on this card (its rail is 3.35 V; the limit for eFuse writing is 3.3 V), and never burn EFUSE_JTAG_SEL_ENABLE.
> - Never transmit without an antenna or a 50 Ω load on each module, and not with an Inclusia S31 module before the firmware has its transmit-power ceiling: either can damage the module.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

### Description

The S31 Card v1.0.0-rc.1 is a plug-in card for the Inclusia Hub, an open-source box for accessible cinema screenings. It carries two 2.4 GHz radio modules based on the Espressif ESP32-S31 chip. The modules receive audio channels from the Hub over two TDM buses and send them as Bluetooth LE Audio broadcasts, which listeners receive on their own earbuds, hearing aids or smartphones.

The card itself has no radio part. It holds the module positions and everything around them: power, reset and boot control, the link to the Hub's slot, a USB hub for programming, and the slot ID memory. Each module has its own u.FL antenna socket; a pigtail cable takes the signal to an SMA socket on the Hub's rear panel.

The Hub's default build holds two S31 Cards, in slots S5 and S7, so four modules and four rear-panel antennas [D].

### Features

- Two module positions, U301 (module 1) and U401 (module 2), with the land pattern and pinout of the Espressif ESP32-S31-WROOM-3U [D]. Each takes either module type in @tab-compat. The modules are fitted by hand after the factory assembly [D].
- Two TDM audio buses (A and B) from the slot reach both modules, each line through a 220 Ω series resistor [D]. The first firmware release is planned at 8 channels × 16 bit with a 6.144 MHz bit clock [T]; the hardware is laid out for 12.288 MHz [D].
- Shared serial link to the Hub at 4 Mbaud: one input to both modules, the two module outputs joined in an open-drain AND [D].
- Per-module reset: supervisors on each 3.3 V rail, an I²C expander that holds module 1 in reset or releases module 2, and the slot's RESET_N, BOOT_N and AUX1 (module select) lines [D].
- Power from the slot's 5 V through a priority power switch; the USB-C port can power the card on the bench. One 3.35 V buck per module [D].
- USB-C service port with a USB hub, so both modules can be programmed over their built-in USB-Serial-JTAG ports [D].
- Slot ID memory (AT24CS02 at address 0x50), write-protected unless a test pad is grounded [D].
- Four green LEDs: power, one status LED per module, one on the expander [D].
- 24 bare test pads for bring-up [D].
- 65.0 × 100.0 × 1.6 mm, 4 layers, ENIG; 116 parts placed by the factory on the top side, 40 positions not fitted (DNP) [D].

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | What it does for the audience |
|---|---|
| Two radio modules | Send the Hub's audio channels as LE Audio broadcasts that any number of listeners can receive without pairing |
| Two TDM buses from the Hub | Bring the soundtrack languages, audio description or clean dialogue channels the Hub has prepared |
| Wait for “go” after every start | Designed so that no module transmits before the Hub allows it, so a restart never sends noise or the wrong channel [T]. The firmware is not written yet |
| Slot ID memory | Tells the Hub what card it is and how much power it needs, so the Hub can budget its power ports [D] |
| USB-C service port | Lets a technician program or repair the modules on the bench, with the lid off |
| Open hardware | A cinema, school or community group can build, repair and adapt the card |

### Block diagram

![Block diagram of the S31 Card in two bands, slot interface and radios above, power and USB below; the text version below the figure gives the same content](figures/block_diagram.svg)

Figure: Block diagram of the S31 Card {#fig-block}

**Text version.**

- Slot header J101 brings 5 V (pins 2, 4), the slot 3.3 V (pins 1, 17), the slot I²C bus (pins 3, 5), the ID bus (pins 27, 28), the UART (pin 8 in, pin 10 out), RESET_N (11), BOOT_N (13), AUX1 (37), INT_N (16), TDM A (12, 35, 40) and TDM B (18, 22, 29). Pin 39 (PRES_N) and seven more pins are grounded.
- The ID memory U101 sits on the ID bus and runs from the slot 3.3 V. Only the Hub reads it.
- The slot I²C bus passes the buffer U102 to the expander U103 at address 0x24. The expander holds module 1 in reset, releases module 2 and drives LED D101.
- RESET_N reaches module 1's enable pin through the open-drain buffer U303, and module 2's through U403 when AUX1 selects module 2. The supervisors U302 and U402 hold each enable pin low until its 3.3 V rail is good.
- TDM A, TDM B and the UART input pass 220 Ω resistors and reach both modules. Both module UART outputs drive the open-drain buffers U104 and U105, whose joined outputs form pin 10. Each module can pull INT_N low through its own FET.
- Each module's u.FL socket feeds a pigtail cable, an SMA socket on the rear panel and a 2.4 GHz antenna outside the box. These parts are not on the card.
- Power: the slot 5 V (input 1, priority) and the USB-C VBUS (input 2) enter the power switch U202. Its output, the card 5 V, feeds the buck U203 (3V3_A: module 1, the USB hub and the card logic) and the buck U204 (3V3_B: module 2).
- USB: the USB-C port J201 passes the ESD array U201 to the USB hub U501. Hub ports 1 and 2 go to the USB ports of modules 1 and 2.

### Module compatibility {#sec-compat}

Both module positions take either module type. The firmware is to tell them apart by the module's IO2 pin (pad 6), which the card leaves open [T]. IO2 reads low on the Inclusia S31 module, which has a 2.2 kΩ pull-down on it, and high on the Espressif module [D].

Table: What this datasheet revision fits {#tab-compat}

| Item | Inclusia S31 module | Espressif ESP32-S31-WROOM-3U |
|---|---|---|
| Chip | ESP32-S31 with 16 MB flash and 16 MB PSRAM in the package, 40 MHz crystal [D] | ESP32-S31 with flash, 40 MHz crystal [D] |
| 2.4 GHz amplifier | Skyworks SKY66112-11 [D] | None [D] |
| Size and type | 22.0 × 24.0 mm (± 0.2), LGA, no metal can; up to 3.5 mm tall, 4.0 mm with a mated u.FL plug [D] | LGA, same land pattern and pinout [D]; height not taken into this document (OPEN) |
| Antenna output | u.FL socket on the module [D] | u.FL-compatible socket (first-generation IPEX type) [D]; the second antenna pad (ANT2, pad 91) is off by default and left open on the card [D] |
| Transmit power at the u.FL | up to about +19 dBm [E] | Bluetooth LE −18.5 to 19 dBm [D] |
| Supply | 3.3 V; peak current 304 mA worst case [D]; the card is sized for 322 mA [D] | 3.0–3.6 V, at least 0.6 A supply [D]; 340 mA peak at 19 dBm Bluetooth LE [D] |
| Temperature | −20 to +85 °C [D] | −40 to +85 °C [D] |
| Radio certificate | None (OPEN, see @sec-compliance) | No ESP32-S31 entry found in Espressif's certificate list (OPEN, see @sec-compliance) |
| Firmware rule | Transmit-power ceiling and module-type check needed before the first transmission (@sec-firmware) | Full chip power allowed by the module, within the venue setting |

The land pattern was re-checked against the WROOM-3U datasheet (Pre-release v0.7). The 98 edge and corner pads match within 0.002 mm [C]. The centre ground pads follow the datasheet's figure 11-2: nine 1.8 mm squares turned 45°, with 40 ground vias in the gaps [D]. The only deviation is in the solder mask. The centre pads have no mask expansion, so the gap vias stay covered [D].

### Identification

- Top silkscreen: “INCLUSIA S31 CARD”, “REV A 2026-12”, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0”, the EcoFrames mark and the open-hardware gear [D].
- Bottom silkscreen: a QR code to the project's video channel, an identity block and a table of the test points [D].
- Slot ID memory: AT24CS02 at 0x50 on the ID bus; the chip has a factory serial number [D]. The record content is in @sec-firmware.
- The silkscreen “INCLUSIA S31 CARD / REV A 2026-12” marks S31 Card v1.0.0-rc.1.

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (from the schematic netlist and the rc1 BOM) {#tab-conn}

| Ref | Part | Purpose |
|---|---|---|
| J101 | 2 × 20 right-angle male header, 2.54 mm (LCSC C124369) [D] | Slot connector to the Hub's main board, on the bottom edge. Through-hole; soldered by hand at the factory [D] |
| J201 | USB-C receptacle, 16 contacts (LCSC C165948) [D] | Bench power and programming; a service port usable only with the lid off [D] |
| u.FL (on each module) | Part of the module | Antenna output; mates with the pigtail of the antenna kit (@sec-rf) |
| TP101–TP407 | Bare pads (24) | Bring-up test points (@sec-testpads) |

### J101 slot header {#sec-j101}

The header follows slot standard v0.8 in the Raspberry Pi 40-pin order. Pin 1 is at the front end of the card; the odd row (row A) is nearer the card plane [D]. Directions are seen from the card: “in” means from the Hub to the card.

Table: J101 pin map (netlist; direction from the circuit) {#tab-j101}

| Pin | Slot signal | Dir | On the card |
|---|---|---|---|
| 1 | 3.3 V slot (SLOT3V3) | power in | ID memory U101, slot side of the I²C buffer U102; test pad TP111. Never connected to the card's own 3.3 V rails |
| 2 | 5 V (SLOT5V) | power in | Power switch U202, input 1 (priority); test pad TP110 |
| 3 | I²C SDA | in/out | Slot side of the buffer U102 |
| 4 | 5 V (SLOT5V) | power in | As pin 2 |
| 5 | I²C SCL | in | Slot side of the buffer U102 |
| 6 | GND | – | Ground |
| 7 | SYNC | – | Not connected |
| 8 | UART, Hub to card | in | 220 Ω (R107) to RX0 (pad 69) of both modules; 100 kΩ pull-up R108; test pads TP119, TP305, TP405 |
| 9 | GND | – | Ground |
| 10 | UART, card to Hub | out, open drain | Joined outputs of U104 (module 1 TX0) and U105 (module 2 TX0); 1 kΩ pull-up R119 to 3V3_A; test pad TP118 |
| 11 | RESET_N | in, open drain | 10 kΩ pull-up R115; through U303 and 220 Ω (R310) to module 1 EN; with AUX1 low, through Q403, U403 and R410 to module 2 EN |
| 12 | TDM A BCLK | in | 220 Ω (R101) to IO38 (pad 49) of both modules. No test pad: probe at R101 pin 2 |
| 13 | BOOT_N | in, open drain | Module 1 IO61 (pad 71) with 10 kΩ pull-up R305; test pad TP303. With AUX1 low, through Q404 to module 2 IO61 |
| 14 | GND | – | Ground |
| 15 | +12 V | – | Not connected |
| 16 | INT_N | out, open drain | FETs Q101 (module 1) and Q102 (module 2), gates on IO49 (pad 59) with 100 kΩ pull-downs; the pull-up is on the Hub |
| 17 | 3.3 V slot (SLOT3V3) | power in | As pin 1 |
| 18 | TDM B BCLK | in | 220 Ω (R104) to IO45 (pad 55) of both modules; test pad TP117 |
| 19 | SPI | – | Not connected |
| 20 | GND | – | Ground |
| 21 | SPI | – | Not connected |
| 22 | TDM B WS | in | 220 Ω (R105) to IO46 (pad 56) of both modules |
| 23 | SPI | – | Not connected |
| 24 | SPI | – | Not connected |
| 25 | GND | – | Ground |
| 26 | SPI | – | Not connected |
| 27 | ID SDA | in/out | ID memory U101; test pad TP114. Pull-ups are on the Hub |
| 28 | ID SCL | in | ID memory U101; test pad TP115 |
| 29 | TDM B DOUT | in | 220 Ω (R106) to IO47 (pad 57) of both modules |
| 30 | GND | – | Ground |
| 31 | TDM C | – | Not connected |
| 32 | TDM C | – | Not connected |
| 33 | TDM C | – | Not connected |
| 34 | GND | – | Ground |
| 35 | TDM A WS | in | 220 Ω (R102) to IO39 (pad 50) of both modules |
| 36 | TDM C | – | Not connected |
| 37 | AUX1 | in | 10 kΩ pull-up R120 to 3V3_A; inverter Q103. High or open: module 1 selected. Low: module 1 held in reset, module 2 released, RESET_N and BOOT_N passed to module 2 [D] |
| 38 | TDM A DIN | – | Not connected (the modules send no audio back) |
| 39 | PRES_N | out | Tied to ground: tells the Hub a card is present |
| 40 | TDM A DOUT | in | 220 Ω (R103) to IO40 (pad 51) of both modules |

Rules the card keeps [D]: a switched-off card never feeds a slot power pin; on the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same circuit), pins 8, 10, 11, 13 and 37 each go only to parts of that slot, so the card shares no signal line with another slot [D, motherboard netlist] (see @sec-limitations item 20); the slot 3.3 V reaches only the ID memory and the slot side of the buffer; no slot signal other than BOOT_N touches a module strapping pin (GPIO36, 37, 60, 61). BOOT_N drives IO61 on purpose, to enter the ROM loader.

### J201 USB-C port

Table: J201 contacts {#tab-j201}

| Contacts | Use |
|---|---|
| VBUS (A4/B9, B4/A9) | 5 V from a USB host or charger to U202 input 2, through the ESD array U201. 0.6 × 1.3 mm power pads [D] |
| D+ (A6, B6), D− (A7, B7) | USB 2.0 to the hub U501 upstream port, through U201: high speed (480 Mb/s) or full speed, as the PC sets it. The hub links to the modules run at full speed (12 Mb/s) [D] |
| CC1, CC2 | 5.1 kΩ to ground (R201, R202): the card is a sink only [D] |
| GND and shell | Ground; two Ø0.6 mm non-plated locating pegs [D] |

The port takes power only from a 5 V source. It never sends power out, and the slot pins are never fed from it: the power switch blocks reverse current in both directions [D].

### Module pads used by the card {#sec-modpads}

Table: Module pad use (same on U301 and U401 unless stated) {#tab-modpads}

| Pad | Module pin | Card use |
|---|---|---|
| 1, 2, 26, 47, 48, 72–90, 92–99, centre pads | GND | Ground; centre pads with 40 gap vias [D] |
| 3, 4 | 3V3 | 3V3_A (U301) or 3V3_B (U401); 22 µF at the pads [D] |
| 5 | EN | Supervisor through 10 kΩ, 1 µF to ground; reset paths in @tab-j101 [D] |
| 6, 8, 9 | IO2, IO0, IO1 | Left open: amplifier control on the Inclusia S31 module; IO2 also tells the module type [D] |
| 42, 43 | IO33, IO34 | USB D− and D+ through 22 Ω to hub port 1 (U301) or port 2 (U401); capacitor footprints DNP [D] |
| 46 | IO37 | 10 kΩ pull-down (R311, R411), fitted [D] |
| 49, 50, 51 | IO38, IO39, IO40 | TDM A bit clock, word select, data [D] |
| 55, 56, 57 | IO45, IO46, IO47 | TDM B bit clock, word select, data [D] |
| 58 | IO48 | Position strap: 10 kΩ to ground on module 1, 10 kΩ to 3V3_B on module 2 [D] |
| 59 | IO49 | Interrupt request: high pulls INT_N low [D] |
| 60 | IO50 | Status LED (D302, D402) through 220 Ω [D] |
| 61 | IO51 | Module 1 only: PWR_USB_N, low when the card runs on USB power (100 kΩ pull-up) [D] |
| 68, 69 | TX0, RX0 | Shared UART to the Hub (@tab-j101) [D] |
| 70 | IO60 | 10 kΩ pull-up [D] |
| 71 | IO61 | Boot strap: BOOT_N (module 1); 10 kΩ pull-up R405 and BOOT_N through Q404 (module 2) [D] |
| 7, 10–25, 27–41, 44, 45, 52–54, 62–67, 91 | – | Not connected (91 is the second antenna pad, ANT2); pad 61 is also open on module 2 [D] |

### Test pads {#sec-testpads}

All test pads are bare top-side pads with no part fitted [D]. Ground: J101 pins 6, 9 or 14.

Table: Test pads (netlist) {#tab-tp}

| Pad | Net | Pad | Net | Pad | Net |
|---|---|---|---|---|---|
| TP101 | ID write protect (short to GND to write) | TP301 | 3V3_A at module 1 | TP401 | 3V3_B at module 2 |
| TP110 | Slot 5 V | TP302 | Module 1 EN | TP402 | Module 2 EN |
| TP111 | Slot 3.3 V | TP303 | BOOT_N, module 1 IO61 | TP403 | Module 2 IO61 |
| TP112 | 3V3_A | TP304 | Module 1 TX0 | TP404 | Module 2 TX0 |
| TP113 | 3V3_B | TP305 | UART in, module 1 | TP405 | UART in, module 2 |
| TP114 | ID SDA | TP306 | Module 1 USB D+ | TP406 | Module 2 USB D+ |
| TP115 | ID SCL | TP307 | Module 1 USB D− | TP407 | Module 2 USB D− |
| TP117 | TDM B BCLK | TP118 | UART out | TP119 | UART in |

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Limit | Source |
|---|---|---|
| Slot 5 V (pins 2, 4) and USB VBUS | 6.0 V | [D] TPS2116 and TLV62569 absolute maximum |
| Module supply 3V3_A, 3V3_B | 3.6 V | [D] ESP32-S31 and WROOM-3U absolute maximum |
| Signal pins of J101 | OPEN: the pin limits of the TCA9517A, SN74LVC1G07, AT24CS02 and module inputs are not in the design files used here. Drive them only from a 3.3 V slot | – |
| Ambient air at J201 | 80 °C | [D] USB-C connector drawing |
| Ambient air at the modules | 85 °C | [D] module data |

### ESD and handling

- The Espressif ESP32-S31-WROOM-3U is rated ±2000 V HBM and ±500 V CDM [D, WROOM-3U datasheet]. The rating of the Inclusia S31 module is OPEN. Handle the card and the modules at an ESD-safe bench.
- Only the USB-C port has an ESD array (SRV05-4 on D+, D−, CC1, CC2 and VBUS) [D]. The slot pins have none; the card is meant to sit inside the closed box.
- The modules and the USB hub CH334F are moisture sensitive, level 3 [D]. See INC-S31-BG for the floor-life rule.

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Value | Source |
|---|---|---|
| Slot 5 V | 4.78–5.06 V in normal use. In a slot fault the card withstands up to 5.70 V steady and peaks up to 5.82 V for less than 105 µs with its input capacitance; these are fault limits, not operating values | [D] slot data, [C] |
| USB VBUS (bench) | 4.4 V or more at the card for the bucks to hold 3.3 V | [E] |
| Air around the card | up to 66.9 °C, the design ambient taken from the hottest slot (S5) of the box thermal model | [T] |
| Slot I²C bus | up to 100 kHz | [D] TCA9517A branch rule |
| UART | 4 Mbaud default | [D] slot standard |
| TDM bit clock | 6.144 MHz (first release); 12.288 MHz only after a bench test | [D] |

### Tested characteristics

None yet. The card is under development. The bench tests and their limits are in INC-S31-TP.

### Characteristics by design {#sec-bydesign}

Table: Main electrical characteristics by design {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| 3V3_A, 3V3_B static | 3.230–3.474 V (nominal 3.35 V) | [C] 0.6 V reference, 110 kΩ / 24 kΩ ±1 % |
| 3V3_A, 3V3_B at very light load | up to 3.554 V | [C] |
| Start-up overshoot | up to 3.534 V | [C] |
| Supervisor threshold (TPS3839G33) | 3.003–3.126 V | [D] |
| Margin between the rail and the reset threshold | +34 mV worst case with a 60 mV load-step dip [E]; it stays above zero up to a dip of 93 mV | [C]; the dip is a bench test |
| Enable release after the rail is up | 131–367 ms | [C] |
| Enable level while RESET_N is held low | 0.09 V or less (limit 0.485 V) | [C] |
| Slot-priority threshold of U202 | slot 5 V wins above 3.65–4.42 V | [C] 100 kΩ / 33 kΩ |
| Switchover between slot and USB | about 8 µs | [D] TPS2116 |
| Card 5 V input capacitance | 31 µF or less (slot limit 47 µF) | [C] |
| Series resistance on Hub-driven lines | 220 Ω; time constant about 4.8 ns with 20 pF, against a 40.7 ns half period at 12.288 MHz | [C] |
| UART output rise | 1 kΩ pull-up R119; target 60 ns or less (10–90 %) at 4 Mbaud | [T] bench test |

### Power consumption {#sec-current}

Table: Current from the slot 5 V per card {#tab-current}

| Case | Current | Source |
|---|---|---|
| Before the Hub's “go” (module 1 running, module 2 held, no radio) | 0.156 A (slot limit 0.35 A) | [C] |
| Busy (both modules broadcasting at the transmit cap) | 0.425 A | [C] |
| Peak | 0.634 A | [C] |
| Two S31 Cards on the shared power port of slots S5–S7 | 1.267 A of the port's 1.59 A minimum | [C] |

The figures use 322 mA per module at 3.3 V, from the Inclusia S31 module data [D]. The Espressif module lists 340 mA at 19 dBm Bluetooth LE [D], and the module study estimates about 347 mA for a module without an amplifier at full chip power [E, AR]; the card figures were not re-run for either (OPEN). The ID record carries the power values the Hub budgets with: proposed 650 mA peak and 450 mA busy [C]; bench values replace them.

### Timing

Table: Control timing the Hub must keep {#tab-timing}

| Item | Value | Source |
|---|---|---|
| RESET_N low | 5 ms or more | [D] |
| BOOT_N low after the RESET_N release | 20 ms or more | [D] |
| First transmission after any boot | only after the Hub's “go” message | [D] |
| ID memory read | at 100 kHz, 100 µs or more after the slot 3.3 V is stable | [D] |

### RF characteristics {#sec-rf}

The radio parts are all on the modules. The card's part of the RF path is the module position and the space around it: solid ground under each u.FL corner, and no tall parts close to the module outline [D].

Table: RF data and antenna path {#tab-rf}

| Parameter | Value | Source |
|---|---|---|
| Frequency | 2402–2480 MHz (Bluetooth LE channels) | [D] WROOM-3U datasheet |
| Transmit power at the u.FL | Inclusia S31 module: up to about +19 dBm. Espressif module: −18.5 to 19 dBm | [E], [D] |
| u.FL socket position on the card | about x 25.0, y 32.1 mm (U301) and x 25.0, y 58.5 mm (U401) | [C] from the module drawing (2.0 mm and 2.3 mm from the pin-1 corner) and the placement file |
| Pigtail, slot S5 | IPEX Gen 1 to SMA female bulkhead, RG1.13, 200 mm (LCSC C784405) | [D] |
| Pigtail, slot S7 | IPEX Gen 1 to SMA, RG1.13, 150 mm (LCSC C2689498); C784405 as fallback, extra length coiled | [D] |
| Antenna | 2.4–2.5 GHz rubber antenna, SMA male, foldable, 1.9 dBi, VSWR under 1.5 (LCSC C497017) | [D] |
| Rear-panel hole | Ø6.5 mm, 10 mm or more clear around each SMA | [D] |
| Cable loss | 0.5–0.7 dB | [E] |
| Planning value for the EU | 9.5 dBm EIRP; the firmware is to set the transmit power from the antenna gain minus the cable loss | [D] module RF study |

The antenna kit per box is four antennas and four pigtails (two of each length) [D]. The pigtail route from the card to the rear panel is set by the enclosure design (OPEN).

### Audio characteristics

Not applicable: the card carries only digital audio (TDM) and has no analogue audio parts.

### Typical characteristics

None yet (see Annex B).

## Power {#sec-power}

### Rails

Table: Power rails {#tab-rails}

| Rail | Source | Feeds |
|---|---|---|
| SLOT5V | Slot pins 2, 4, through the slot's load switch on the Hub | U202 input 1 |
| SLOT3V3 | Slot pins 1, 17 | ID memory U101, slot side of U102 only |
| VBUS | USB-C J201 | U202 input 2 |
| CARD5V | U202 output | Both bucks (their enable pins are tied to it) |
| 3V3_A | Buck U203 (TLV62569, 2.2 µH) | Module 1, USB hub, expander, logic, power LED D202 |
| 3V3_B | Buck U204 (TLV62569, 2.2 µH) | Module 2 only |

The two module rails are never switched on their own: both bucks run whenever the card 5 V is present, and module 2 is held only through its enable pin [D].

### Power-up

1. The slot 5 V ramps up through the Hub's load switch (soft start about 1.9 ms) [D].
2. The bucks start; module enable pins stay low for 131–367 ms after each rail is up [C].
3. Module 1 starts. Module 2 stays in reset (100 kΩ pull-up on its hold FET) until the expander releases it [D].
4. Until the Hub sends “go”, the card may draw at most 0.35 A [D] (0.156 A by calculation [C]). The firmware is to keep both modules from transmitting until then [T].

With the USB-C cable plugged in and the slot off, the card runs from VBUS. Module 1 sees this on IO51 (PWR_USB_N low). The slot power pins 2 and 4 stay unpowered (reverse leakage 0.15 µA or less [D]). The slot signal pins 8, 10, 11, 13 and 37 are pulled up to 3V3_A on the card and do carry about 3.3 V [C, netlist]: see the caution in @sec-limitations item 20.

### Protection {#sec-protect}

Table: Protections {#tab-prot}

| Threat | Protection | Source |
|---|---|---|
| Overload or short on the card | None on the card. The only limit is the Hub's Power Board port shared by slots S5, S6 and S7 (1.59–2.15 A); a short on one card power-cycles all three until the firmware switches that slot off | [D] |
| Back-feed into the slot | U202 blocks reverse current; slot 3.3 V reaches only the ID memory side; all card outputs are open drain or buffers with power-off protection | [D] |
| USB ESD | SRV05-4 on VBUS, D+, D−, CC1, CC2 | [D] |
| USB hot-plug ringing | Snubber R211 + C208 (DNP); fit if VBUS peaks above 5.8 V in the bench test | [D] |
| Supply dips | Supervisors reset each module at 3.003–3.126 V, above the module's 3.0 V minimum supply | [D], [C] |

## Thermal {#sec-thermal}

Nearly all of the card's input power becomes heat: about 2.1 W busy and up to about 3.2 W at peak, from @tab-current at 5 V [C]. Most of it comes from the two modules (about 0.75 W each at full transmit power [E]) and the two bucks; the earlier figure of 1.5–1.8 W per card [E] is a typical value, not the worst case. The heat path is the 1 oz inner copper of the stack-up, the module ground via fields and the ground copper of the guide strips along both card edges [D].

Table: Box thermal model and card heat checks {#tab-thermal}

| Item | Value | Source |
|---|---|---|
| Air at slot S5 (box thermal model of 27 Oct 2026) | 61.5 °C mean, 66.9 °C maximum | [D] |
| Air at slot S7 | 53.6 °C mean, 56.5 °C maximum | [D] |
| Design ambient for the card | 66.9 °C | [T] |
| Buck U203 junction, busy | 101 °C (target 115 °C) | [C] JEDEC thermal resistance |
| Buck U203 junction, both modules transmitting at full power without pause | 115.2 °C; informational, not an operating state | [C] |
| J201 (rated 80 °C) | 13 K margin | [C] |
| Parts rated 85 °C | about 18 K margin | [C] |
| Rule | every part 10 K or more below its rating at a 35 °C room, fan on | [D] |

The JEDEC figures are pessimistic for a 4-layer card with 1 oz planes [D]. The bench heat test (INC-S31-TP) checks the buck case and the air at the card.

## Mechanical {#sec-mechanical}

![Top-view outline drawing of the S31 Card with the slot header, the two module positions, the u.FL socket positions and the main parts; the text description below the figure gives the dimensions](figures/board_outline.svg)

Figure: Outline, module positions and main parts, drawn from the order files (outline Gerber, drill files and placement files); card coordinates in mm {#fig-outline}

**Text description.** The card is a plain 65.0 × 100.0 mm rectangle with no cut-outs and no mounting holes; the slot guides hold it. The origin is the front-bottom corner: x runs 0 to 65 mm from the front edge to the rear edge, y runs 0 to 100 mm from the bottom (slot) edge to the top (USB-C) edge. The slot header J101 sits on the bottom edge with pin 1 at the front end (x 8.37 mm). The two module positions are along the front edge, low: U301 centred at x 15.3, y 23.1 and U401 at x 15.3, y 49.5 (centres 26.4 mm apart, lands 5.0 mm apart), with their u.FL corners towards the rear and top. The USB-C port J201 is on the top edge near the front (centre x 14.0) and sticks out 1.01 mm past it. Strips 3 mm wide along the front and rear edges, up to 84 mm from the bottom edge, carry only ground copper for the slot guides.

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 65.0 × 100.0 mm, 1.6 mm thick; outline tolerance ±0.2 mm | [D] Gerber, order |
| Layers and stack-up | 4 layers, JLCPCB JLC041611-7628: 0.035 / 0.203 / 0.03 / 1.03 / 0.03 / 0.203 / 0.035 mm; 1 oz copper on all layers; FR-4 TG135 | [D] |
| Finish | ENIG; green solder mask, white silkscreen | [D] |
| Holes | 643 vias of Ø0.30 mm (563 with 0.60 mm pads, 80 with 0.45 mm pads); 40 header holes Ø1.02 mm; 4 USB-C shell slots 0.80 mm; 2 non-plated Ø0.60 mm pegs | [D] drill files |
| Mounting holes | None | [D] |
| Guide strips | x 0–3 mm and x 62–65 mm, y 0–84 mm: no parts or tracks, ground copper | [D] card rules |
| Slot pitch | 17.6 mm; component side up to 12 mm, solder side up to 2 mm | [D] |
| Tallest parts | Inclusia module with mated u.FL plug up to 4.0 mm; header body 5.08 mm; USB-C about 3.3 mm | [D] |
| Header position | Pin 1 at x 8.37 mm, odd row at y 4.04 mm; the body sits on the bottom edge and the pins point down past it | [D] placement file |
| Card bottom edge above the main board | OPEN: 8.5 mm in the design review's 3D check, about 9.4 mm in the early requirements; set by the main-board socket | [D] |
| Parts | All on the top side; nothing on the bottom | [D] |
| Mass | OPEN | – |
| 3D model | STEP file (zipped) in the GitHub repository of the project, folder `3d`; the radio modules U301 and U401 are not shown | [D] |

## Firmware interface {#sec-firmware}

The card firmware is not written yet. This section lists what the hardware gives it and the rules the design sets for it.

Table: TCA9555 expander U103 at address 0x24 (A2 high) {#tab-exp}

| Port | Name | Function |
|---|---|---|
| P0.0 | M1_RST_DRV | 1 = hold module 1 in reset |
| P0.1 | M2_REL_DRV | 0 = release module 2 (held in reset at power-up) |
| P0.2 | EXP_LED | 0 = LED D101 on |
| other ports | – | Unused; the expander's interrupt output is not connected |

Table: TDM slot map of the first release (bus A data; each module takes two slots) {#tab-tdm}

| Card position | Module 1 | Module 2 |
|---|---|---|
| Slot S5 | TDM slots 0–1 | TDM slots 2–3 |
| Slot S7 | TDM slots 4–5 | TDM slots 6–7 |

TDM bus B is wired to both modules for later use [D]. The plan is that the Hub assigns each module its slot pair in the start-up handshake [T]; the module can tell whether it is module 1 or 2 from its IO48 strap [D].

**ID record** (AT24CS02 at 0x50, written once on the bench with TP101 grounded) [D]: 5 V peak and busy current (proposed 650 mA and 450 mA [C] until bench values exist), 12 V and auxiliary 5 V current 0, TDM formats bit 0 and bit 3, AUX1 supported, slot I²C at 100 kHz at most. The card firmware is to answer the Hub's handshake with the same power and TDM fields [T].

**Rules for the card firmware** [D]:

1. Check the module type on IO2 at every start, then set the transmit-power ceiling, and only then allow transmission. With the Inclusia S31 module the chip setting must keep the amplifier input at +5 dBm or less; the chip ceiling is about +3 dBm, which gives about +19 dBm at the u.FL [E].
2. Transmit only after the Hub's “go” message, after every boot.
3. Do not write eFuses on this card's 3.35 V rail. Never burn EFUSE_JTAG_SEL_ENABLE.
4. Turn on the internal pull-downs of unused TDM inputs.
5. The ROM boot messages appear on the shared UART; reset a module only while that bus is idle.
6. Opening the USB console must never reset a module (no DTR/RTS auto-reset).
7. When PWR_USB_N is low (bench USB power), module 1 runs without transmitting, or with a low cap, and module 2 stays in reset unless asked.

## Compliance and environment {#sec-compliance}

- Lead-free assembly at JLCPCB, ENIG finish. The RoHS status of each part is on its LCSC part page.
- **Radio conformity: OPEN.** The card has no radio of its own; the product's radio conformity (EU Radio Equipment Directive) has to rely on the certification of the module fitted, and the antenna and pigtail must then match an antenna type covered by that certification. Otherwise the product needs its own assessment.
  - The Inclusia S31 module has no certificate.
  - For the Espressif ESP32-S31-WROOM-3U, Espressif's certificate list held no ESP32-S31 entry when checked on 27 Oct 2026; no later source says otherwise.
  - Espressif's datasheet names a monopole antenna (gain 2.33 dBi or less) for its certification and says a different antenna type or gain may need more testing [D]. The Hub's kit antenna is a different type, at 1.9 dBi.
  - The project lead's decision is to run laboratory tests before any box goes to someone else [D].
- Bluetooth SIG qualification of the product: OPEN. Bluetooth® and Auracast™ are trademarks of Bluetooth SIG, Inc.; the card carries no Bluetooth or Auracast logos [D].
- EMC, ESD and safety tests are done on the complete box. A harmonics pre-scan is planned before any box leaves the project [D].
- The card works on safety extra-low voltage only (5 V).

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is [C], [E], [D] or [T].
2. **No firmware yet.** In particular, the module-type check and the transmit-power ceiling must exist before the first transmission with an Inclusia S31 module fitted; too much drive destroys its amplifier [D].
3. **Radio conformity is OPEN** (@sec-compliance). No unit may be given to anyone outside the project before it is settled.
4. **Espressif module current not re-checked.** The power figures use 322 mA per module; the Espressif module lists 340 mA at 19 dBm [D], and the module study estimates about 347 mA at full chip power [E] (OPEN).
5. **Buck A heat at the limit.** With both modules transmitting at full power without pause, the buck U203 junction reaches the 115 °C target by the JEDEC calculation [C]. The bench heat test decides.
6. **J201 is rated 80 °C.** Its 13 K margin holds only at the 66.9 °C design ambient [C].
7. **3V3_A at very light load (3.554 V)** is 54 mV above the USB hub's recommended 3.5 V maximum, and far below its absolute maximum; accepted as a reviewed corner [C].
8. **Reset margin depends on the load step.** The margin is +34 mV with a 60 mV load-step dip [E] and falls to zero at a 93 mV dip [C]. If the bench shows more than 93 mV, the fix is a parts change (0.1 % divider resistors or more output capacitance).
9. **TDM at 12.288 MHz is not proven.** The S31 needs an internal clock of about 98.3 MHz for it and offers 96 MHz [D]; the first release uses 6.144 MHz.
10. **No reset or boot buttons.** The first programming without a Hub uses the AUX1 link and test pads (INC-S31-BG).
11. **TDM A bit clock has no test pad** (no room near the line); probe it at R101 pin 2 [D].
12. **USB hub ground-pad vias.** Four vias sit inside the paste opening of the CH334F centre pad; some solder may wick into them and small bumps may form under the bottom mask [E]. Planned change for the next board version.
13. **Module 2 rail fault not protected.** If buck U204 fails while 3V3_A is up, module 2's input pins can be back-fed to about 3 V [D].
14. **Two TDM tracks run near the bottom edge** (0.725 mm and 1.025 mm from the nominal edge), accepted as an EMC exception [C].
15. **Design-rule notes left open:** 17 part-to-part spacings of 0.07–0.25 mm (the bodies do not touch) and 3 USB pair length differences, acceptable at full speed [D].
16. **USB pull-up into a PC that is off.** The hub-reset parts Q501, Q502 and R503–R505 are DNP; fit them only if the bench test shows a problem [D]. R502 is a separate DNP option on the hub's PSELF pin: left open, the hub reports itself as self-powered [D].
17. **Pigtail route** through the enclosure is not fixed yet (OPEN).
18. **Card height above the main board** differs between sources (@tab-mech, OPEN).
19. **LED footprint name in the netlist.** The name LED0805-R-RD is the library's generic 0805 LED land; the fitted LEDs are green KT-0805G [D, BOM].
20. **USB-C power in a switched-off Hub.** On USB-C power the card pulls slot pins 8 (UART_IN_H, 100 kΩ), 10 (UART_OUT, 1 kΩ R119), 11 (RESET_N), 13 (BOOT_N) and 37 (AUX1) (10 kΩ each) up to 3V3_A [C, netlist]. On the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same circuit) these pins go only to parts of that slot [D, motherboard netlist]. Pins 8 and 10 end on logic chips specified for power-off [D]; pin 10 also has a 10 kΩ pull-up into the switched-off slot supply, about 0.30 mA through R119 [C]. Pins 11, 13 and 37 go through 100 Ω to the I/O expander of the slot; its input current without supply is not specified in the documents at hand, at most about 0.33 mA per pin [C] (OPEN, bench check). All five pins together: at most about 1.3 mA [C]. The expander runs from the 3.3 V supply of the Hub (V3V3), not from the switched slot supply [D, motherboard netlist]: with the Hub on and only the slot off, its pins are normal inputs. The open point matters only if the card is powered from USB-C while the whole Hub is off, which is not allowed. Do not power the card from USB-C while it sits in a Hub that is switched off. BOOT_N reaches module 1's IO61 directly, without a buffer [C]. Optional for the next board version: R119 of 4.7–10 kΩ, if the UART rise time allows.
21. **Pass transistors at 3.3 V.** The 2N7002 transistors Q403 and Q404, which pass RESET_N and BOOT_N to module 2, have no on-resistance specified at a 3.2 V gate drive [D]; they carry only logic signals. Planned for the next board version: a logic-level transistor rated at that drive.
22. **Expander interrupt unused.** Pin 1 of U103 (TCA9555) is its open-drain interrupt output; it is left unconnected on purpose. The TCA9555 has no reset pin [D, TI TCA9555 pin table].

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Abbreviation | Meaning |
|---|---|
| BCLK | bit clock of a TDM bus |
| BIG | broadcast isochronous group (one LE Audio broadcast) |
| BOM | bill of materials |
| CC | configuration channel (USB-C) |
| CPL | component placement list (pick-and-place file) |
| dBi | antenna gain compared with an ideal antenna that radiates equally in all directions |
| dBm | power in decibels relative to 1 mW |
| DNP | do not place: a footprint left empty |
| DOUT, DIN | data out of, or into, the Hub on a TDM bus |
| eFuse | one-time programmable fuse bits inside the chip |
| EIRP | equivalent isotropically radiated power |
| EN | enable (reset) pin of a module |
| ENIG | electroless nickel immersion gold |
| EP | exposed (centre) pad |
| ESD | electrostatic discharge |
| FR-4 | glass-epoxy board material |
| FET | field-effect transistor |
| GND | ground |
| HBM, CDM | human-body model, charged-device model (ESD ratings) |
| ID | identification |
| IPEX | a maker of u.FL-type connectors; “IPEX Gen 1” is the same size as u.FL |
| I²C | inter-integrated circuit, a two-wire control bus |
| JEDEC | the standards body whose test board defines package thermal resistance |
| JTAG | a debug and programming interface; the modules have it built into their USB port |
| LCSC | the parts distributor that supplies JLCPCB |
| LE Audio | Bluetooth Low Energy Audio |
| LED | light-emitting diode |
| LGA | land grid array: a package with flat pads underneath |
| MSL | moisture sensitivity level |
| OPEN | a value or question not settled by the sources; listed for a later check |
| PCB | printed circuit board |
| power-save mode | light-load mode of the buck regulators, which raises the output slightly |
| PSRAM | pseudo-static RAM, extra working memory in the chip package |
| QFN | quad flat no-lead package |
| RF | radio frequency |
| RG1.13 | a thin 50 Ω coaxial cable type, 1.13 mm across |
| RoHS | EU restriction of hazardous substances |
| ROM loader | the chip’s built-in program that receives new firmware |
| SMA | threaded coaxial connector used on the rear panel |
| strap | a pin read at reset that sets how the chip starts, or which module it is |
| TDM | time-division multiplexing (audio bus) |
| TG | glass-transition temperature of the board material (TG135 = 135 °C) |
| u.FL | miniature push-on coaxial connector |
| UART | universal asynchronous receiver-transmitter (serial port) |
| USB | universal serial bus |
| VSWR | voltage standing wave ratio, a measure of antenna match |
| _N (suffix) | a signal that is active when low, for example RESET_N |
| VBUS | the 5 V supply line of a USB port |
| WS | word select (frame clock) of a TDM bus |

## Related documents and resources {#sec-related}

- INC-S31-PB: product brief.
- INC-S31-AR: the checks and calculations behind these numbers.
- INC-S31-TP: bring-up stages, bench tests and limits.
- INC-S31-BG: order files, JLCPCB options, module fitting, checks on arrival, polarity table.
- Schematic: `Inclusia_S31_Card_v1.0.0-rc.1_SCH.pdf` (slot, power, module 1, module 2, USB).
- Inclusia S31 module documents (INC-S31M series), for the module itself.
- Espressif: *ESP32-S31-WROOM-3 & WROOM-3U Datasheet*, Pre-release v0.7; *ESP32-S31 Series Datasheet* v0.5 (preliminary).

## Annex A: Value sources {-}

The files below are the design repository's internal records; they are not part of the public release. The public release carries these documents, the schematic PDF and the order files (Gerber zip, BOM, CPL, netlist). The complete design source is the EasyEDA Pro project; see the project page on OSHWLab.

Table: Sources used in this datasheet (paths relative to the S31 Card folder of the design repository) {#tab-sources}

| Source | What | File |
|---|---|---|
| Requirements | Card requirements, slot data, power and heat rules, rev E | `PHASE1.md` |
| Calculations | Rails, reset, enable timing, slot priority, current, heat, scenarios, firmware rules | `phase2/PHASE2.md` |
| Netlist | Schematic netlist export of the order set (93 nets) | original name `order/2026-12-12_2240_ep-mask0/S31_card_netlist_PADS.txt` |
| BOM and CPL | rc1 order files: 30 lines, 116 parts; full placement export (156 parts) | `order/2026-12-12_2240_ep-mask0/` |
| Gerber and drill | Outline, drill files, layer stack of the order zip | original name `order/2026-12-12_2240_ep-mask0/S31_card_Gerber.zip` |
| Order notes | Antenna kit, JLCPCB options, land-pattern re-check, accepted exceptions, next-version list | `ORDER_NOTES.md` |
| Placement check | JLCPCB placement preview against the CPL, 30/30 polarised parts | `order/2026-12-12_2240_ep-mask0/jlc_evidence/S31_JLC_PLACEMENT_CHECK_2026-12-13.md` |
| Test plan | Bench test stages and limits, rev 0.2 | `schematic/TEST_PLAN.md` |
| Design reviews | Independent reviews (AI-assisted) of the schematic, parts and pins, placement and order files | internal records |
| Module data | Inclusia S31 module carrier notes, firmware brief and RF study; Espressif WROOM-3U datasheet v0.7 | module design folder |

## Annex B: Typical characteristics {-}

No measured curves exist. INC-S31-TP gives the bench steps that measure them.

## Colophon {-}

- **Document**: INC-S31-DS revision 1.7, Preliminary, 2026-12-28.
- **Source**: `docs_oshwlab/src/INC-S31-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. The outline figure is drawn by `src/make_outline_svg.py` from the order files.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project; see the project page on OSHWLab.
- **How to cite**: EcoFrames (2026). *Inclusia Hub S31 Card v1.0.0-rc.1 - Datasheet* (INC-S31-DS, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
