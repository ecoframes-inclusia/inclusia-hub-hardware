---
doc_id: INC-P4-DS
title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet"
subtitle: "Two-site ESP32-P4 card for the Inclusia Hub: Opus encoder (S4) or touch-screen driver (S3)"
doc_type: Datasheet
board: "P4 Card (encoder variant, slot S4; screen variant, slot S3)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.1 (silkscreen “INCLUSIA P4 SLOT CARD / REV A 2026-12”), both variants, order files of 13 Dec 2026 (Gerber zip SHA-256 2075412589c3e0ee…)"
revision: "1.7"
status: Preliminary
date: 2026-12-18
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Independent AI-assisted review of revision 1.0, 13 Dec 2026 (REVIEW_r1.0.md); every point checked against the design files", "Gemini 4 Neon and Gemini 4 Carbon review of revision 1.1, 14 Dec 2026, every point checked against the design files and rechecked by the boards inspector"]
approver: Kyriakos Liarakos (approved 2026-12-18)
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk (the complete design source)"
summary: >-
  Datasheet of the Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3): features, block diagram,
  the 2 × 20 slot header pinout with signal directions, the screen and USB connectors, the module pads used,
  ratings, power per variant, timing, thermal and mechanical data, the firmware interface and the known
  limitations. Preliminary: manufacturing order submitted 2026-12-13, under development, no measured values.
keywords: [datasheet, P4 Card, ESP32-P4, Waveshare ESP32-P4-Core, Opus encoder, MIPI DSI, TDM, SPI, slot standard, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (REVIEW_r1.0.md) applied; technical-lead decisions P1–P6", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Gemini review of revision 1.1 (two models) and the boards inspector's recheck applied (REVIEW_r1.1.md); technical-lead decisions of 14 Dec 2026: R115/R145 100 kΩ, Hub driver rule, R607 and JP501", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "As-built correction: the BOM change of revision 1.2 was not applied; R115/R145 stay 10 kΩ (bench check and rework option), no-paste note for the module lands, Hub rule without a ready line", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: P4 slot card Rev A, P4 slot card, P4 slot card PCB, Encoder S4 card, INC-P4SC, P4_slot_card_STEP.zip)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README; limitation 24: two schematic notes that are now corrected on the sheet (M2 start time, 5 V supply rule) are removed from the errata list", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Pair widths of DSI and USB as adjusted by the manufacturer, production file checked on 17 Dec 2026; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

**Status: Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values.** Every number is marked: [D] from a part datasheet or a design document, [C] calculated, [E] estimated, [T] a target. OPEN marks a value or question the sources do not settle. Annex A lists the sources.

### Description

The **Inclusia Hub P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3)** is a plug-in card for the Inclusia Hub, an open-source box for accessible cinema screenings. It has two sites for the **Waveshare ESP32-P4-Core-32MB** processor module, which are fitted by hand after factory assembly. One bare board and one parts list serve two jobs [D]:

- **Encoder (slot S4):** both modules fitted. They take the Hub's two TDM audio buses and compress up to 16 audio streams to Opus for listening on phones [T]. The streams go to the Hub's main processor over the slot's SPI bus, about 2.05 Mbit/s in all [C].
- **Screen variant (slot S3):** module M1 only, plus the leads to the Hub's 8-inch DSI touch screen (Waveshare 8-DSI-TOUCH-A class), the panel power and an infrared receiver. M1 drives the screen; the panel's power comes from the Hub's P7 supply through a switch on the card [D].

The factory fits the same 188 parts on every card, including the screen connectors and the second module's power and reset parts. The builder's hand-fitted modules and the variant field in the ID memory decide the variant [D]. The card has no radio part: the module carries no Wi-Fi or Bluetooth chip [D].

### Features

- Two module sites, U201 (module M1) and U301 (module M2), each with the 76-pad castellated land of the Waveshare ESP32-P4-Core-32MB (ESP32-P4NRW32X, 32 MB PSRAM in the package, 32 MB flash, 24 × 20 × 3.3 mm) [D]. Chip revision v3.1 or later is required [D].
- TDM audio buses A and B from the slot reach both modules through 100 Ω resistors at the header, with 100 kΩ pull-downs on the module side [D]. First firmware release planned at 8 channels × 16 bit, 6.144 MHz bit clock [T].
- Slot SPI with two fast chip selects: CE0 to M1, CE1 to M2. Each module's data output (MISO) passes a gate that only its own chip select opens [D].
- Recovery mux: the slot's AUX1 line picks M1 (high or open) or M2 (low) for the slot UART, RESET_N and BOOT_N; the other module keeps running [D].
- Power from the slot's 5 V. Two ideal diodes OR it with the bench USB-C VBUS: the higher supply feeds the card [D]. One TPS62825 buck per module makes a 3.334–3.449 V module rail (up to 3.489 V in power-save mode); M2's buck starts later through an RC delay [C].
- Per-module reset: a TPS3839G33 supervisor on the module rail and a TPS3700 brown-out watch on the card 5 V [D].
- Screen connections: 22-pin 0.5 mm FPC (2-lane MIPI DSI, touch I²C, panel 3.3 V from its own LDO), P7 input and switched panel 5 V output through a current-limited TPS2553, and an infrared receiver lead [D].
- Bench USB-C port with a CH334F USB hub joined to both modules' USB-Serial-JTAG ports; reset and boot buttons for each module [D].
- Slot ID memory (AT24CS02 at 0x50), write-protected unless its solder link JP501 is bridged [D].
- Three red LEDs: power, one per module [D].
- 15 bare test pads for bring-up [D].
- 65.0 × 100.0 × 1.6 mm, 6 layers, ENIG, controlled impedance for the DSI and USB pairs; 188 parts placed by the factory on the top side, 8 positions not fitted, 2 module sites fitted by hand [D].

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | What it does for the audience |
|---|---|
| Two modules as the encoder | Compress the Hub's programme, language and audio-description channels so that people can listen on their own phones and earbuds [T] |
| One module as the screen variant | Runs the Hub's 8-inch touch screen, so staff can set up and run a screening at the box [T] |
| Wait for “go” after every start | Designed so that encoding and the panel power start only when the Hub allows it, which keeps a restart inside the Hub's power budget [T]. The firmware is still to be checked on this card |
| Slot ID memory | Tells the Hub which variant sits in the slot and how much power it needs [D] |
| USB-C service port and buttons | Let a technician program or repair the modules on the bench, with the lid off |
| Open hardware | A cinema, school or community group can build, repair and adapt the card |

### Block diagram

![Block diagram of the P4 Card in two bands, slot interface, modules and screen connections above, power, reset and USB below; the text version below the figure gives the same content](figures/block_diagram.svg)

Figure: Block diagram of the P4 Card {#fig-block}

**Text version.**

- Slot header J501 brings 5 V (pins 2, 4), the slot 3.3 V (pins 1, 17), the ID bus (27, 28), the UART (pin 8 in, pin 10 out), RESET_N (11), BOOT_N (13), AUX1 (37), TDM A (12, 35, 40), TDM B (18, 22, 29) and SPI (SCLK 23, MOSI 19, MISO 21, CE0 24, CE1 26). INT_N (16) has a driver footprint that is not fitted. Pin 39 (PRES_N) and seven more pins are grounded.
- The ID memory U501 sits on the ID bus and runs from the slot 3.3 V. Only the Hub reads it.
- The TDM, SCLK and MOSI lines pass 100 Ω at the header and have 100 kΩ pull-downs. UART in, CE0 and CE1 pass 100 Ω and have 100 kΩ pull-ups. RESET_N, BOOT_N and AUX1 go straight to gate inputs with 10 kΩ pull-ups to VMOD1 [D]. TDM and SPI clock and data reach both modules.
- AUX1 and its inverter Q501 select one module. Per module, SN74LVC1G125 gates pass the UART both ways and pull CHIP_PU and GPIO35 low on RESET_N and BOOT_N; SN74LVC1G32 gates combine them with the select. A fifth buffer (1G125) per module passes MISO only while that module's chip select is low; so each module has seven gates, five 1G125 and two 1G32 [D].
- Module M1 (U201) is fitted on every card and has the screen lines: DSI, panel I²C, panel switch control, infrared input. Module M2 (U301) is fitted on the encoder only.
- Screen connections: J603 (22-pin FPC), J601 (P7 in) through the switch U601 to J602 (panel 5 V out), and J604 (infrared lead). U602 makes the panel's 3.3 V from the switched panel 5 V. U603 protects the panel I²C and infrared lines from ESD.
- Power: the slot 5 V (U101) and the USB-C VBUS (U102) meet in two LM66100 ideal diodes; the higher supply feeds the card. Their output, the card 5 V (5V_OR), feeds the buck U111 (VMOD1, module M1) and the buck U141 (VMOD2, module M2). The supervisors U112/U142 and the brown-out watches U113/U143 hold each module in reset.
- USB: the USB-C port J401 passes the ESD array U401 to the hub U402, which runs from its own LDO U403. Hub port 1 goes to M1 and port 2 to M2.

### Variants

Table: What differs between the variants (same board, same factory parts) {#tab-variants}

| Item | Encoder (S4) | Screen variant (S3) |
|---|---|---|
| Modules fitted by hand | U201 and U301 | U201 only; the U301 site stays empty, its parts stay fitted |
| Data link to the Hub | Slot SPI: M1 on CE0, M2 on CE1 [D] | Slot UART, pins 8 and 10, up to 4 Mbaud [T] |
| Audio input | TDM A and B into both modules [D] | Not used |
| Extra leads | None | 22-pin FPC cable to the panel; P7 lead from the motherboard's J102 to J601; panel power lead J602 to the panel; infrared receiver lead to J604 |
| ID record | variant = encoder; aux 5 V current 0; TDM format bit 0 [D] | variant = screen; aux 5 V figures of the panel; TDM formats 0 [D] |

### Module compatibility {#sec-compat}

Both sites take the same module. Only one module type fits this revision.

Table: What this datasheet revision fits {#tab-compat}

| Item | Waveshare ESP32-P4-Core-32MB |
|---|---|
| Chip | ESP32-P4NRW32X: ESP32-P4 with 32 MB PSRAM in the package; 32 MB GD25Q-series flash on the module [D] |
| Chip revision | v3.1 or later. The part number is the same for v3.0, v3.1 and v3.2; read the revision from the manufacturing-code letter on the chip (F = v3.0, rejected; G = v3.1; H or J = v3.2) or from the boot log [D] |
| Size and type | 24 × 20 × 3.3 mm; 76 castellated pads at 1.0 mm pitch; no pads on the bottom [D] |
| On the module | 40 MHz and 32.768 kHz crystals; MP1605 buck for the chip's 1.2 V core supply; no Wi-Fi, Bluetooth or Ethernet part [D] |
| Supply | 3.3 V into ESP_3V3 and VBAT; the card gives 3.334–3.449 V static and up to 3.489 V in power-save mode [C] (@sec-limitations item 27); the ESP32-P4's recommended supply is 3.0–3.6 V [D, ESP32-P4 datasheet Tables 5-1 and 5-2, as recorded in the design's part notes R5]. Supply current not stated by Waveshare [D] |
| Temperature | Not stated by Waveshare (OPEN) |
| Other version | The 16 MB-flash ESP32-P4-Core has the same pinout and differs only in its flash [D]; it is not part of this revision's checks |

The card's land has 76 pads (pad use in @tab-modpads). Its copper area is 26 × 22 mm, 1 mm beyond the module outline on each side [C], with two alignment dots on opposite corners [D].

### Identification

- Top silkscreen: “INCLUSIA P4 SLOT CARD”, “REV A 2026-12”, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0”, the EcoFrames mark and the open-hardware gear [D].
- Bottom silkscreen: a QR code to the project's video channel and the text “INCLUSIA P4 SLOT CARD REV A”, “CERN-OHL-S-2.0 Dryopi 2026” [D].
- Slot ID memory: AT24CS02 at 0x50 on the ID bus; its factory serial number is readable at 0x58 [D]. The record content is in @sec-firmware.
- The schematic title blocks read board “P4 Card v1.0.0-rc.1”, schematic “INC-P4-SCH”, version v1.0.0-rc.1, company “EcoFrames non-profit organisation” and drawn by “EcoFrames”; a note line on every sheet names the card and quotes the printed mark (text errata: @sec-limitations, item 24).
- The silkscreen “INCLUSIA P4 SLOT CARD / REV A 2026-12” on the ordered cards marks P4 Card v1.0.0-rc.1.

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (from the PCB pad export and the rc1 BOM) {#tab-conn}

| Ref | Part | Purpose |
|---|---|---|
| J501 | 2 × 20 right-angle male header, 2.54 mm (Ckmtw B-2100R40P-B110, LCSC C124369) [D] | Slot connector to the Hub's main board, on the bottom edge. Through-hole; soldered by hand at the factory [D] |
| J401 | USB-C receptacle, 16 contacts (HRO TYPE-C-31-M-12, LCSC C165948) [D] | Bench power and programming; usable only with the lid off [D] |
| J603 | 22-pin 0.5 mm FPC connector, dual contacts, flip lock (JUSHUO AFC24-S22FIA-00, LCSC C49274837) [D] | Screen variant: display, touch and panel 3.3 V |
| J601 | JST B2B-XH-A 2-pin, vertical (LCSC C158012) [D] | Screen variant: P7 input from the motherboard's J102 |
| J602 | JST B2B-XH-A 2-pin, vertical (LCSC C158012) [D] | Screen variant: switched 5 V to the panel |
| J604 | XH-type 3-pin, vertical (HCTL XH-3A, LCSC C2908601) [D] | Screen variant: infrared receiver lead |
| JP501 | Two bare pads, solder link | ID memory write enable; open = protected |
| TP1–TP15 | Bare pads (15) | Bring-up test points (@sec-testpads) |

### J501 slot header {#sec-j501}

The header follows slot standard v0.8 in the Raspberry Pi 40-pin order. Pin 1 is at the front end of the card (x 8.37 mm) [D]. Directions are seen from the card: “in” means from the Hub to the card.

Table: J501 pin map (PCB pad export; direction from the circuit) {#tab-j501}

| Pin | Slot signal | Dir | On the card |
|---|---|---|---|
| 1 | 3.3 V slot (3V3_SLOT) | power in | ID memory U501 and its write-protect pull-up R512 only; test pad TP12. Never connected to the card's own rails |
| 2 | 5 V (SLOT5V) | power in | Ideal diode U101 (slot input of the OR; the higher of slot 5 V and USB-C VBUS feeds the card); test pad TP11 |
| 3 | I²C SDA | – | Not connected: the card has no slot I²C |
| 4 | 5 V (SLOT5V) | power in | As pin 2 |
| 5 | I²C SCL | – | Not connected |
| 6 | GND | – | Ground |
| 7 | SYNC | – | Not connected |
| 8 | UART, Hub to card (net UTX_J) | in | 100 Ω (R511), 100 kΩ pull-up R518 to VMOD1, then the RX gate of the selected module to its U0RXD (GPIO38) |
| 9 | GND | – | Ground |
| 10 | UART, card to Hub (net URX_J) | out | TX gate of the selected module (from U0TXD, GPIO37), through 22 Ω (R521 or R541) |
| 11 | RESET_N | in, open drain | 10 kΩ pull-up R513 to VMOD1; through the reset gate of the selected module to its CHIP_PU |
| 12 | TDM A BCLK | in | 100 Ω (R501) to GPIO2 (pad 4) of both modules; 100 kΩ pull-down |
| 13 | BOOT_N | in, open drain | 10 kΩ pull-up R514 to VMOD1; through the boot gate of the selected module to its GPIO35 |
| 14 | GND | – | Ground |
| 15 | +12 V | – | Not connected |
| 16 | INT_N | out, open drain | Footprint for the driver Q502 (gate on M1 GPIO33), not fitted: the pin is undriven; the pull-up is on the Hub |
| 17 | 3.3 V slot (3V3_SLOT) | power in | As pin 1 |
| 18 | TDM B BCLK | in | 100 Ω to GPIO5 (pad 7) of both modules; 100 kΩ pull-down |
| 19 | SPI MOSI | in | 100 Ω (R508) to GPIO9 (pad 11) of both modules; 100 kΩ pull-down |
| 20 | GND | – | Ground |
| 21 | SPI MISO | out | MISO gate of M1 (open while CE0 is low) or of M2 (open while CE1 is low), each through 22 Ω; from GPIO10 (pad 12) |
| 22 | TDM B WS | in | 100 Ω to GPIO6 (pad 8) of both modules; 100 kΩ pull-down |
| 23 | SPI SCLK | in | 100 Ω to GPIO8 (pad 10) of both modules; 100 kΩ pull-down |
| 24 | SPI CE0 | in | 100 Ω (R509) to M1 GPIO11 (pad 13) and M1's MISO gate; 100 kΩ pull-up to VMOD1 |
| 25 | GND | – | Ground |
| 26 | SPI CE1 | in | 100 Ω (R510) to M2 GPIO11 (pad 13) and M2's MISO gate; 100 kΩ pull-up to VMOD2 |
| 27 | ID SDA | in/out | ID memory U501. Pull-ups are on the Hub |
| 28 | ID SCL | in | ID memory U501 |
| 29 | TDM B DOUT | in | 100 Ω to GPIO7 (pad 9) of both modules; 100 kΩ pull-down |
| 30 | GND | – | Ground |
| 31, 32, 33 | TDM C | – | Not connected |
| 34 | GND | – | Ground |
| 35 | TDM A WS | in | 100 Ω to GPIO3 (pad 5) of both modules; 100 kΩ pull-down |
| 36 | TDM C | – | Not connected |
| 37 | AUX1 | in | 10 kΩ pull-up R515 to VMOD1; inverter Q501 and the M2 gates. High or open: M1 selected. Low: M2 selected. No series resistor (@sec-limitations item 14) |
| 38 | TDM A DIN | – | Not connected (the card sends no audio back) |
| 39 | PRES_N | out | Tied to ground: tells the Hub a card is present |
| 40 | TDM A DOUT | in | 100 Ω to GPIO4 (pad 6) of both modules; 100 kΩ pull-down |

Rules the card keeps [D]: the slot 3.3 V reaches only the ID memory; the card never feeds the slot 5 V pins (U101 blocks reverse current, 2.7 µA or less); the gated slot lines (the UART in both directions, RESET_N, BOOT_N, AUX1 and MISO) pass gates with power-off protection (Ioff), so an unpowered module is not back-fed through them. The ungated lines are different: TDM A and B (BCLK, WS, DOUT), SPI_SCLK and SPI_MOSI reach both modules, and CE1 reaches M2, through 100 Ω only (CE0 reaches M1 the same way, but VMOD1 starts at once). While VMOD2 is off (until 0.59–3.36 s after power-up [C]) they rely on the Hub keeping its slot drivers Hi-Z (@sec-firmware, Hub rule; @sec-limitations item 28); no slot signal can change a module's boot mode. The slot UART reaches GPIO38 (U0RXD) of the selected module during reset, because its gate follows the module selection only; this is harmless because GPIO36 is pulled up on the module, and GPIO37/38 act as straps only when GPIO35 and GPIO36 are both low (decision D2 in INC-P4-AR, confirmed by the technical lead, 13 Dec 2026). BOOT_N on GPIO35 is the deliberate download request.

### J401 USB-C port

Table: J401 contacts {#tab-j401}

| Contacts | Use |
|---|---|
| VBUS (A4/B9, B4/A9) | 5 V from a USB host or charger, through 2 × 0.1 Ω (R102, R103) and a 47 µF capacitor (C103) that damp the plug-in ring, to the ideal diode U102 [D]. 100 kΩ (R105) holds this node low when nothing is plugged in |
| D+ (A6, B6), D− (A7, B7) | USB 2.0 through the ESD array U401 to the upstream port of the hub U402. The hub ports to the modules carry each module's USB-Serial-JTAG at full speed (12 Mb/s) [D] |
| CC1, CC2 | 5.1 kΩ to ground (R401, R402): the card is a sink only [D] |
| SBU1, SBU2 | Not connected |
| GND and shell | Ground; four plated shell slots and two Ø0.60 mm non-plated locating pegs [D] |

The port takes power only from a 5 V source. It never sends power out, and the slot 5 V pins are never fed from it: the ideal diodes block reverse current [D].

> [!CAUTION]
> J401 is a bench and service port. Do not connect it to a PC while the card is in a powered Hub. The two LM66100 ideal diodes pass the higher supply, not the slot first: U101 hands the load to the USB-C VBUS as soon as VBUS is about 0–80 mV above the slot 5 V [D, TI SLVSEZ8A, VOFF]. Decision of the technical lead, 13 Dec 2026; the next board version gets a priority power mux (TPS2116).

### Screen connectors

Table: J603 22-pin FPC (pin n = panel pin n) {#tab-j603}

| Pin | Signal | On the card |
|---|---|---|
| 1 | Panel 3.3 V | LDO U602 output (3.267–3.333 V [D]), 100 nF C606 at the pin |
| 2, 3 | Touch I²C SDA, SCL | M1 GPIO22, GPIO23; 2.2 kΩ pull-ups to the panel 3.3 V; ESD array U603 |
| 4, 7, 10, 13, 16, 19, 22 | GND | Ground |
| 5, 6, 8, 9, 11, 12 | Unused lanes and reserved pins of the panel | Not connected [D] |
| 14, 15 | DSI clock +, − | M1 pads 24, 23; 100 Ω pair |
| 17, 18 | DSI data lane 1 +, − | M1 pads 21, 22; 100 Ω pair |
| 20, 21 | DSI data lane 0 +, − | M1 pads 25, 26; 100 Ω pair |
| Tabs | Mounting tabs | Ground |

The connector has contacts on both sides, so the cable seats either way up at the card; the panel end sets which face of the cable is used. Whether pin 1 of the card reaches pin 1 of the panel depends on the cable type and is checked on the bench before the first panel connection (@sec-limitations item 11).

Table: J601, J602 and J604 {#tab-jscreen}

| Connector | Pin 1 | Pin 2 | Pin 3 |
|---|---|---|---|
| J601 P7 in | P7_IN: to U601 input, with 2 × 47 µF + 100 nF | GND | – |
| J602 panel 5 V out | PANEL_5V: U601 output (off until the go) | GND | – |
| J604 infrared lead | IR_OUT: receiver data, 100 Ω (R606) to M1 GPIO26 | GND | IR_VS: receiver supply from VMOD1 through 100 Ω (R607) and 100 nF |

J604's pin order matches TSOP382xx-type receivers (OUT, GND, VS) [D]. P7 and the slot 5 V are never joined on the card, not even through diodes [D].

### Module pads used by the card {#sec-modpads}

Table: Module pad use (same on U201 and U301 unless stated) {#tab-modpads}

| Pad | Module pin | Card use |
|---|---|---|
| 1 | ESP_EN (CHIP_PU) | Reset network: supervisor through 10 kΩ (R115, R145; 100 kΩ after the optional rework, @sec-power), 10 nF to ground; reset gate and RST button pull it low through 100 Ω [D] |
| 4, 5, 6 | GPIO2, GPIO3, GPIO4 | TDM A bit clock, word select, data (inputs) [D] |
| 7, 8, 9 | GPIO5, GPIO6, GPIO7 | TDM B bit clock, word select, data (inputs) [D] |
| 10, 11 | GPIO8, GPIO9 | SPI SCLK, MOSI (inputs) [D] |
| 12 | GPIO10 | SPI MISO, to the module's MISO gate; 100 kΩ pull-down [D] |
| 13 | GPIO11 | SPI chip select: CE0 on M1, CE1 on M2 [D] |
| 18, 19 | GPIO22, GPIO23 | M1 only: touch I²C SDA, SCL [D] |
| 21–26 | DSI D1 P/N, CLK N/P, D0 P/N | M1 only: to J603 [D] |
| 37, 38 | USB-Serial-JTAG D−, D+ (GPIO24, GPIO25) | 22 Ω each to hub port 1 (M1) or port 2 (M2) [D] |
| 39 | GPIO27 | M1 only: PNL_EN, panel switch enable; 100 kΩ pull-down (off at power-up) [D] |
| 40 | GPIO28 | M1 only: PNL_FLT_N, panel switch fault; 10 kΩ pull-up [D] |
| 41, 42, 43 | GPIO29, GPIO30, GPIO31 | Spare links M1 to M2 through 0 Ω positions R206–R208, not fitted [D] |
| 44 | GPIO32 | Module LED (D201, D301) through 1 kΩ [D] |
| 45 | GPIO33 | M1 only: INT_DRV, gate of the unfitted INT_N driver Q502 [D] |
| 46 | GPIO34 | Strap: 10 kΩ pull-down [D] |
| 47 | GPIO35 | Strap: 10 kΩ pull-up (SPI boot); boot gate and BOOT button pull it low through 100 Ω; test pad TP3 (M1) or TP8 (M2) [D] |
| 49, 50 | GPIO37 (U0TXD), GPIO38 (U0RXD) | UART0 to the slot through the recovery mux; 100 kΩ pull-ups; test pads TP4/TP5 (M1), TP9/TP10 (M2) [D] |
| 56 | GPIO26 | M1 only: infrared receiver data [D] |
| 74, 75, 76 | VBAT, ESP_3V3 | Module rail VMOD1 (U201) or VMOD2 (U301); 100 nF at each pad [D] |
| 20, 27, 34, 55, 73 | GND | Ground, with vias into the ground planes [D] |
| 2, 3, 14–17, 28–33, 35, 36, 48, 51–54, 57–72 | – | Not connected: GPIO0/1 (the module's 32 kHz crystal), GPIO12, 13, 20, 21, the camera lanes, USB high speed, GPIO36, the module LDO outputs VO1–VO4, GPIO39–54. On M2 the M1-only pads above are also open [D] |

### Test pads {#sec-testpads}

All test pads are bare round top-side pads, Ø1.5 mm copper, with no part fitted and no silk label [D]. They sit in a field at x 40.0–50.0 mm, y 69.5–74.5 mm, except TP2 (card coordinates as in @fig-outline).

Table: Test pads (free pads added in the PCB layout; not in the schematic netlist, BOM or CPL; nets from the flying-probe file of the order Gerber zip) {#tab-tp}

| Pad | Net | Pad | Net | Pad | Net |
|---|---|---|---|---|---|
| TP1 (40.0, 69.5) | VMOD1 | TP6 (40.0, 72.0) | VMOD2 | TP11 (40.0, 74.5) | Slot 5 V |
| TP2 (35.3, 16.0) | M1 CHIP_PU | TP7 (42.5, 72.0) | M2 CHIP_PU | TP12 (42.5, 74.5) | Slot 3.3 V |
| TP3 (45.0, 69.5) | M1 GPIO35 (boot) | TP8 (45.0, 72.0) | M2 GPIO35 (boot) | TP13 (45.0, 74.5) | Panel 5 V |
| TP4 (47.5, 69.5) | M1 U0TXD | TP9 (47.5, 72.0) | M2 U0TXD | TP14 (47.5, 74.5) | GND |
| TP5 (50.0, 69.5) | M1 U0RXD | TP10 (50.0, 72.0) | M2 U0RXD | TP15 (50.0, 74.5) | GND |

The hub 3.3 V, panel 3.3 V, card 5 V and the filtered USB VBUS have no test pad; probe them at the part pins listed in INC-P4-TP.

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Limit | Source |
|---|---|---|
| Slot 5 V (pins 2, 4) and USB VBUS | 6.0 V | [D] LM66100, TPS62825 and TLV75733P absolute maximum |
| P7 input (J601) | 6.0 V: the switch U601 takes 7.0 V, but the panel LDO U602 behind it is rated 6.0 V | [D] TPS2553, TLV75733P |
| Module rails VMOD1, VMOD2 | 3.6 V | [D] ESP32-P4 absolute maximum |
| Signal pins of J501 | Drive only from 3.3 V logic. The gate inputs are rated 6.5 V; the module GPIO limits behind the 100 Ω resistors are not in the design files used here (OPEN) | [D] SN74LVC1G125/1G32 |
| Temperature | Several parts are rated for 85 °C: the TPS3839 supervisors, the CH334F hub, the crystal, the ID memory, the LEDs, the XH connectors and the tact switches. The module's own rating is not stated by Waveshare (OPEN) | [D] |

### ESD and handling

- The USB data lines (U401) and the panel I²C and infrared lines (U603) have TPD4E05U06 ESD arrays [D]. VBUS has no clamp; a 5 V TVS clamps too high to protect the 6 V parts, so the plug-in ring is damped instead (@sec-protect) [D]. The DSI pairs and the slot pins have no ESD parts; the card is meant to sit inside the closed box.
- The ESD rating of the Waveshare module is not stated in the sources used (OPEN). Handle the card and the modules at an ESD-safe bench.
- Moisture sensitivity, where the part sources give it: TPS3700 level 2; AT24CS02, LM66100, TPS62825 and SN74LVC1G125 level 1 [D]. The CH334F's and the module's levels are not in the sources used (OPEN). See INC-P4-BG.

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Value | Source |
|---|---|---|
| Slot 5 V | 4.97–5.08 V at the motherboard bus, less the board and contact drops. In a slot fault the card withstands up to 5.70 V steady and 5.96 V for less than 105 µs; these are fault limits, not operating values | [D] Power Board |
| Card 5 V for the modules to run | above the brown-out release, 3.936–4.242 V rising | [C] |
| USB VBUS (bench) | 4.75–5.25 V; from a 4.75 V port the card 5 V stays at 4.42 V or more | [C] |
| P7 (screen variant) | Supplied by the Hub's P7 port: limit 1.91–2.58 A, over-voltage lockout 5.64–5.86 V | [D] Power Board |
| Panel supply at the panel | 4.75–5.30 V, at least 0.8 A | [D] panel data |
| Room around the Hub | 35 °C with the fan on (design case); 40 °C fan-off is a check only | [T] |
| TDM bit clock | 6.144 MHz (first release); 12.288 MHz only after the module's slave-clock limit is solved (@sec-limitations item 6) | [D], [E] |
| SPI clock | 10–16 MHz planned; the slot standard asks for 8 MHz or more | [E], [D] |
| Screen link UART | up to 4 Mbaud | [T] |

### Tested characteristics

None yet. The card is under development. The bench tests and their limits are in INC-P4-TP.

### Characteristics by design {#sec-bydesign}

Table: Main electrical characteristics by design {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| VMOD1, VMOD2 static | 3.334–3.449 V (nominal 3.392 V) | [C] 0.6 V reference, 221 kΩ / 47.5 kΩ 0.1 % |
| VMOD in power-save mode (below about 0.53 A per rail, so at all normal module loads) | up to about 40 mV higher (about 10 mV typical); reading limit 3.334–3.489 V, accepted for v1.0.0-rc.1 by the technical lead, 13 Dec 2026 (@sec-limitations item 27) | [D] TPS62825; [C] threshold from the inductor ripple |
| Supervisor threshold (TPS3839G33) | 3.003–3.126 V; release delay 120–350 ms | [D] |
| CHIP_PU level while held in reset | 0.40 V or less (module input low limit 0.75 V) | [C] |
| Brown-out watch on the card 5 V (TPS3700, 47 kΩ / 5.1 kΩ) | trips at 3.847–4.200 V falling, releases at 3.936–4.242 V rising; a trip always gives the full 120–350 ms reset | [C] |
| M2 start | M2's buck enable crosses its threshold 0.59–3.36 s after power-up; M2 leaves reset 0.70–3.71 s after slot power, at least 343 ms after M1 | [C] |
| Hub 3.3 V and panel 3.3 V (TLV75733P) | 3.267–3.333 V | [D] |
| Panel switch current limit (TPS2553, 18.0 kΩ) | 1.318–1.540 A | [C] |
| Card 5 V input capacitance on the slot side | about 25 µF nominal (slot limit 47 µF) | [C] |
| Series resistance on Hub-driven lines | 100 Ω; time constant about 2 ns with 20 pF, against an 81 ns half period at 6.144 MHz | [C] |
| Load on each slot TDM and SPI line, as routed | 12.9–21.1 pF on the TDM lines; 15.7–27.6 pF on SCLK, MOSI and CE1; 36.1–42.1 pF on CE0 (rule 20 pF; accepted exception, @sec-limitations item 26) | [C] |
| Card share of the SPI MISO path | about 6 ns (gate, 22 Ω, track) | [E] |
| MISO hand-over between modules | the gate turns off within 5.0 ns; the Hub needs a gap of more than 5 ns between CE0 and CE1 | [D] |
| Hub crystal | 12 MHz, ±10 ppm initial, ±20 ppm over −40 to +85 °C; no external load capacitors | [D] |
| DSI pairs | 100 Ω differential target ±10 %; 0.127 mm tracks with 0.295 mm gap on inner layer L3 (99.6 Ω); adjusted by the manufacturer to 0.125 / 0.297 mm (96–100 Ω) | [C] field solver calibrated on JLCPCB's calculator; production file checked on 17 Dec 2026; not measured |
| USB pairs | 90 Ω differential target ±10 %; L1 0.174 / 0.312 mm (90.0 Ω), L3 0.153 / 0.247 mm (90.6 Ω); adjusted by the manufacturer to L1 0.170 / 0.315 mm (88–91 Ω), L3 0.150 / 0.250 mm (87–95 Ω) | [C] as above |
| DSI routing | 69.7–70.2 mm per line; in-pair skew 0.001 mm or less; lane to clock 0.36 mm or less | [C] |
| USB routing skew | 0.01 mm or less module to hub; 0.02 mm upstream | [C] |

### Power consumption {#sec-current}

Table: Current from the slot 5 V and the P7 lead {#tab-current}

| Case | Current | Source |
|---|---|---|
| Card without modules (hub and logic) | 0.03 A; bench stop limit 50 mA | [E] |
| Encoder, power-up with M1 starting (M2 still off) | about 0.2 A | [E] |
| Encoder, both modules booted and idle, before the Hub's “go” | 0.23–0.33 A (slot limit 0.35 A) | [E] |
| Encoder, start-up surges | 0.48 A or less for less than 1 ms | [C] simulation |
| Encoder, busy (16 streams) | about 0.53 A | [E] |
| Encoder, peak | about 0.7 A (design target 0.7 A; slot current limit 0.80–1.11 A) | [E], [D] |
| Screen variant, slot 5 V | about 0.3–0.4 A | [E] |
| Screen variant, P7 before the “go” | switch off; the slot rule allows 0.05 A or less | [D] |
| Screen variant, P7 with the panel on | about 0.8 A panel at the backlight cap plus 0.1 A or less for the panel 3.3 V: 1.25 A or less with an uncapped backlight (about 1.15 A panel) | [E] |

No module current is measured; the figures use estimates for the ESP32-P4 module [E]. The ID record carries the values the Hub budgets with; they are filled in from the bench measurements (OPEN).

### Timing

Table: Control timing {#tab-timing}

| Item | Value | Source |
|---|---|---|
| RESET_N low | 1 ms or more: the module's minimum reset pulse; the card adds only microseconds | [D] ESP32-P4, [C] |
| BOOT_N | Held low while RESET_N is released, so that GPIO35 reads low at the module's start; the hold time after the release is OPEN | [D] |
| M2 ready after slot power | 0.70–3.71 s; the Hub waits at least 4 s, then polls | [C] |
| Heavy load after any boot | only after the Hub's “go” message | [D] slot standard |
| ID memory | readable as soon as the slot 3.3 V is up; the Hub reads it before it enables the card's signal lines | [D] slot standard |

### RF characteristics {#sec-rf}

Not applicable: the card and its modules have no radio [D].

### Audio characteristics

Not applicable: the card carries only digital audio (TDM) and has no analogue audio parts.

### Typical characteristics

None yet (see Annex B).

## Power {#sec-power}

### Rails

Table: Power rails {#tab-rails}

| Rail | Source | Feeds |
|---|---|---|
| SLOT5V | Slot pins 2, 4, through the slot's soft-start switch on the Hub | U101 (slot input of the OR) |
| 3V3_SLOT | Slot pins 1, 17 | ID memory U501 only |
| USB_VBUS → VBUS_F | USB-C J401, through 0.2 Ω and 47 µF | U102, and the control input (CE) of U101 |
| 5V_OR (card 5 V) | U101 and U102 outputs | Bucks U111 and U141, hub LDO U403, brown-out watches, power LED |
| VMOD1 | Buck U111 (TPS62825, 0.47 µH) | Module M1, the M1 gates, the slot-line pull-ups, the infrared receiver |
| VMOD2 | Buck U141 (TPS62825, 0.47 µH) | Module M2 and the M2 gates |
| HUB_3V3 | LDO U403 (TLV75733P) from 5V_OR | USB hub U402 |
| P7_IN | J601 from the Hub's P7 port | Panel switch U601 only |
| PANEL_5V | U601 output | J602 and the panel LDO U602 |
| PANEL_3V3 | LDO U602 (TLV75733P) | FPC pin 1, touch pull-ups |

Both bucks run whenever the card 5 V is present; the M2 buck starts later through its RC delay (1 MΩ, 10 µF, with a diode that empties the capacitor when 5 V falls) [D]. On the screen variant the M2 buck and supervisor run with no module [D].

### Power-up

1. The slot 5 V ramps through the Hub's load switch (soft start about 1.9 ms) [D].
2. U111 starts at once and makes VMOD1. M1 leaves reset 120–350 ms after VMOD1 is good [D].
3. U141 starts 0.59–3.36 s after power-up; M2 leaves reset 0.70–3.71 s after slot power [C].
4. Until the Hub sends “go”, the card draws at most 0.35 A from the slot [D] (0.23–0.33 A by estimate [E]); the panel switch stays off (100 kΩ pull-down on its enable) [D].

**Reset network (as ordered: 10 kΩ).** Each supervisor (U112, U142) drives its module's CHIP_PU push-pull through R115 or R145, fitted as 10 kΩ as in the schematic PDF of 13 Dec 2026; v1.0.0-rc.1 is kept as ordered (decision of the project lead, 14 Dec 2026). With 10 kΩ, a reset held by the RST button or by the slot RESET_N (through R522 or R542, 100 Ω) makes the supervisor's own output current, about 0.30 mA, flow through its 1 kΩ supply resistor (R114 or R144) and pulls its supply to 3.03–3.18 V, inside its 3.003–3.126 V trip window [C]. That can stretch the reset by up to the 120–350 ms supervisor delay, and at the worst corner (VMOD 3.334 V with a 3.126 V part) the dip at each release, at power-up too, could trigger it again, so that module would keep resetting [C]. Most combinations of rail voltage and threshold stay clear of this; INC-P4-TP checks it on every card (@sec-limitations item 30). **Rework if a module keeps resetting:** replace its R115 or R145 with 100 kΩ, 0402 (LCSC C25741). With 100 kΩ the supply sags by about 33 mV and stays at 3.30 V or more [C]; the supervisor still drives CHIP_PU push-pull in every state, and with the 10 nF on CHIP_PU the release has a 1 ms time constant, so CHIP_PU passes the 0.75 × VDD input-high level about 1.4 ms after the supervisor releases, about 1.3 ms later than with 10 kΩ, within the rounding of @tab-timing [C]. The brown-out path (R119 or R149, 4.7 kΩ, into the supervisor supply behind R114 or R144, 1 kΩ) is the same in both cases. The next board version fits 100 kΩ.

With the USB-C cable plugged in and the slot off, the card runs from VBUS. The slot 5 V pins stay unpowered (U101 blocks reverse current) [D]. The pull-ups on the slot lines then sit at VMOD1 and VMOD2: see @sec-limitations item 15. Use USB-C only on the bench, with the card out of the Hub (see the caution under J401).

### Protection {#sec-protect}

Table: Protections {#tab-prot}

| Threat | Protection | Source |
|---|---|---|
| Overload or short on the card 5 V | None on the card. The limit is the Hub's slot current limit (0.80–1.11 A) | [D] |
| Short on a module rail | TPS62825 current limit with hiccup (about 13 µs on, 100 µs off); inductor at its saturation rating in this fault | [D], [C] |
| Panel short or overload | TPS2553 current limit 1.318–1.540 A with thermal shutdown and restart; 2 × 47 µF at its input keep the P7 peak under the port's fast trip (5.5 A or less) | [C] simulation |
| Mirrored or shorted panel cable on the panel 3.3 V | TLV75733P fold-back limit and thermal shutdown | [D] |
| Back-feed into the slot | U101 blocks reverse current (2.7 µA or less); slot 3.3 V reaches only the ID memory; all slot-facing gates have power-off protection | [D] |
| USB plug-in ring | 0.2 Ω in series and 47 µF on VBUS: 5.69 V or less at the ideal diode, 5.54 V or less on the card 5 V | [C] simulation |
| Slot 5 V dips | the brown-out watch forces a full 120–350 ms reset, never a pulse shorter than the module's 1 ms minimum | [C] simulation |
| Supply dips at the module | supervisors reset each module at 3.003–3.126 V | [D] |

## Thermal {#sec-thermal}

The card's heat comes mostly from the two modules and their bucks: about 2.7 W busy and 3.5 W at peak for the encoder, from @tab-current at 5 V [C]. The heat path is the module ground pads and via fields into the solid ground planes, and the ground copper of the guide strips along the card edges [D].

Table: Box thermal model and card heat checks {#tab-thermal}

| Item | Value | Source |
|---|---|---|
| Module case, encoder, 35 °C room, fan on | about 69 °C with 1 oz inner copper; about 71 °C with 0.5 oz inner copper | [E] box thermal model |
| Module case, screen variant | about 1 K warmer than the encoder | [E] |
| Board away from the modules | about 55–60 °C | [E] |
| Module rating | not stated by Waveshare; about 14–16 K margin (case about 69–71 °C) if the chip's 85 °C class applies | OPEN, [E] |
| TPS3839G33 supervisors (85 °C) | about 60–65 °C, placed 5 mm or more from the module lands | [E] |
| TPS62825 bucks | junction about 75 °C (rating 125 °C) | [E] |
| CH334F hub (85 °C) | about 55 °C | [E] |
| Panel LDO U602 at 100 mA | junction 100 °C or less (rating 125 °C) | [C] |
| TPS2553 at 0.8 A | about 66 °C | [C] |
| Rule | every part 10 K or more below its rating at a 35 °C room, fan on | [D] |

The v1.0.0-rc.1 board is a 6-layer stack-up with 0.5 oz inner copper and two solid ground planes. The box thermal model was run before the change to 6 layers and was not re-run for this stack-up (OPEN). The bench heat test (INC-P4-TP) checks the module case.

## Mechanical {#sec-mechanical}

![Top-view outline drawing of the P4 Card with the slot header, the two module sites and the main parts; the text description below the figure gives the dimensions](figures/board_outline.svg)

Figure: Outline, module sites and main parts, drawn from the order files (outline Gerber, drill files and placement file); card coordinates in mm {#fig-outline}

**Text description.** The card is a plain 65.0 × 100.0 mm rectangle with no cut-outs and no mounting holes; the slot guides hold it. The origin is the front-bottom corner: x runs 0 to 65 mm from the front edge to the rear edge, y runs 0 to 100 mm from the bottom (slot) edge to the top edge. The slot header J501 sits on the bottom edge with pin 1 at the front end (x 8.37 mm). The two module sites are along the front, low: U201 centred at x 20.5, y 24.5 and U301 at x 20.5, y 55.5; each land is 26 × 22 mm of copper (x 7.5–33.5). The USB-C port J401 is on the top edge near the front (centre x 15.0). The FPC connector J603 is at the front edge near the top (x 3.3–9.0, y 84.1–99.7), its opening facing the front. The screen leads J601 and J602 are at about y 80, J604 on the top edge at the rear. Strips 3 mm wide along the front and rear edges, up to 84 mm from the bottom edge, carry no parts.

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 65.0 × 100.0 mm, 1.6 mm thick | [D] Gerber, order |
| Layers and stack-up | 6 layers, JLCPCB JLC06161H-3313; 1 oz outer, 0.5 oz inner copper. L1 signals and parts, L2 solid ground, L3 signals (DSI, USB), L4 ground with two slow signal runs, L5 power pours with ground fill, L6 slow signals and power | [D] |
| Material and finish | FR-4 TG155; ENIG; green solder mask, white silkscreen | [D] |
| Vias | 820: 340 of Ø0.20 mm (0.45 mm pad) and 480 of Ø0.30 mm (0.60 mm pad); 131 of them in or touching SMD pads, epoxy-filled and capped | [D] drill files, order notes |
| Other holes | 40 header holes Ø1.02 mm; 7 holes Ø1.00 mm for the XH connectors; 4 plated USB-C shell slots 0.80 mm; 2 non-plated Ø0.60 mm pegs | [D] drill files |
| Mounting holes | None | [D] |
| Guide strips | x 0–3 mm and x 62–65 mm, y 0–84 mm: no parts | [D] card rules |
| Tallest parts | XH connectors 7.0 mm (9.8 mm with the plug); header body 5.08 mm; module 3.3 mm; USB-C 3.26 mm; FPC connector 2.0 mm. Rule: 12 mm or less | [D] |
| Header position | Pin 1 at x 8.37, y 4.04 mm; the body sits on the bottom edge and the pins point down past it | [D] placement |
| Card bottom edge above the main board | about 9.4 mm (the same header position as the other Inclusia cards, slot standard v0.8) | [D] |
| Alignment dots for the modules | 1.0 mm copper, two per land on opposite corners: (5.5, 11.5) and (35.5, 37.5) for U201; (5.5, 42.5) and (35.5, 68.5) for U301 | [D] |
| Parts | All on the top side; nothing on the bottom | [D] |
| Mass | OPEN | – |
| 3D model | `Inclusia_P4_Card_v1.0.0-rc.1_STEP.zip` on the project page. 3D model of the bare card: the two hand-fitted ESP32-P4 modules (U201, U301) and the screen FPC connector J603 are not modelled; the 8 parts marked not fitted (Q502, R517, C116, C146, R206–R208, JP501) appear in the model but are not fitted. | [D] |

## Firmware interface {#sec-firmware}

The card firmware is still to be checked on this card. This section lists what the hardware gives the firmware and the rules the design sets for it.

Table: Module GPIO use (pads in @tab-modpads) {#tab-gpio}

| GPIO | Function | M1 | M2 |
|---|---|---|---|
| 2, 3, 4 | TDM A BCLK, WS, data in (I2S/TDM slave) | yes | yes |
| 5, 6, 7 | TDM B BCLK, WS, data in (I2S/TDM slave) | yes | yes |
| 8, 9, 10, 11 | SPI slave: SCLK, MOSI, MISO, CS (CE0 on M1, CE1 on M2) | yes | yes |
| 22, 23 | Touch I²C master (GT9271 at 0x14 or 0x5D; backlight at 0x45, register 0x86) | yes | – |
| 24, 25 | USB-Serial-JTAG (hub port 1 or 2) | yes | yes |
| 26 | Infrared receiver input (RMT) | yes | – |
| 27 | PNL_EN: 1 = panel 5 V on | yes | – |
| 28 | PNL_FLT_N: 0 = panel switch in current limit | yes | – |
| 29, 30, 31 | Spare links to the other module (0 Ω not fitted) | yes | yes |
| 32 | Module LED: 1 = on | yes | yes |
| 33 | INT_DRV (driver not fitted; no effect) | yes | – |
| 34, 35 | Straps (34 low; 35 high for SPI boot, low for the ROM loader) | yes | yes |
| 37, 38 | UART0 TX, RX to the slot through the recovery mux | yes | yes |
| DSI | 2-lane MIPI DSI to the panel | yes | – |

**ID record** (AT24CS02 at 0x50, written once per card on the bench with JP501 bridged; format of slot standard v0.8) [D]: the variant (card type), 5 V peak and busy current (offsets 0x1C and 0x3E, from the bench measurement), 12 V current 0, aux 5 V peak and busy current (0x42 and 0x44: 0 on the encoder, the panel figures on the screen variant), and the TDM formats (0x3C: bit 0 on the encoder, 0 on the screen variant). The values are OPEN until the bench. The modules are to send the same values in their handshake with the Hub [T].

**Rules for the card firmware** [D]:

1. Check the chip revision at every start: v3.1 or later, running at 400 MHz.
2. After every boot, wait for the Hub's “go” message before starting heavy loads: encoding on the encoder, PNL_EN on the screen variant. Before the go the card may draw 0.35 A from the slot and 0.05 A from P7.
3. Cap the panel backlight at about 0.8 A panel current until the bench shows margin. The cap protects the panel's MX1.25 power contact (about 1 A) and the panel's temperature (@sec-limitations item 8).
4. Expect M2 0.70–3.71 s after slot power: the Hub waits at least 4 s, then polls.
5. UART0 on GPIO37/38 carries the ROM boot messages. On the screen variant the link to the Hub uses UART1 mapped onto GPIO37/38 after boot; the application console goes to USB-Serial-JTAG.
6. INT_N is not driven by the card: the Hub polls.
7. The card has no DTR/RTS auto-reset circuit [D]; reset and download mode come from the buttons or the slot's RESET_N and BOOT_N.
8. Encoder: both modules receive TDM A and B as slaves (six inputs each); M1 can split the 16 streams 8/8, 9/7 or 16/0. A “start at frame N” command over the link, then counting WS, aligns them; no hardware is needed.
9. Screen variant: the panel has no touch interrupt or reset pin, so touch is polled.
10. Screen variant: drive the touch I²C on GPIO22 and GPIO23 open-drain only, with the internal pull-ups off, and set the pins up only after PNL_EN has switched the panel on. The pull-ups R604 and R605 (2.2 kΩ) go to the panel 3.3 V; the touch chip's absolute maximum is 3.47 V (INC-P4-AR, decision D3), while VMOD1 can reach 3.489 V [D].

**Rule for the Hub firmware** (decision of the technical lead, 14 Dec 2026): keep the slot's CARD_DIS line high (CARD_DIS_S4 for the encoder, CARD_DIS_S3 for the screen variant), so that the motherboard's slot drivers stay Hi-Z, for at least 4 s after the slot 5 V is good. Then enable the lines and check that both modules answer their SPI status within about 10 s of power-up; if not, switch the slot's lines off again (CARD_DIS high). Module M2 is unpowered for up to 3.36 s after power-up, and its TDM, SCLK, MOSI and CE1 inputs have no gate (@sec-limitations item 28). Version v1.0.0-rc.1 has no hardware “ready” line; the next board version fits Q502, R517 and R206 (1 kΩ) so the card can signal “ready” on INT_N.

## Compliance and environment {#sec-compliance}

- Lead-free assembly at JLCPCB, ENIG finish. The RoHS status of each part is on its LCSC part page.
- **No radio.** The ESP32-P4 module has no Wi-Fi or Bluetooth part [D], so the card needs no radio approval of its own.
- **EMC, ESD and safety: OPEN.** These tests are done on the complete box. A near-field scan and an ESD test of the cable entries are in INC-P4-TP; no unit leaves the project before the box is tested.
- The card works on safety extra-low voltage only (5 V).
- The screen's cable carries the ESD return to the card ground; the Hub's front guide is not an electrical bond [D].

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is [C], [E], [D] or [T].
2. **Firmware still to be checked on this card.** The rules in @sec-firmware must be in place before the first “go”.
3. **Module current not measured.** The pre-go estimate (0.33 A) is 6 % under the 0.35 A rule and the peak estimate (0.7 A) is at its target [E]. The bench sets the ID values.
4. **Module temperature rating** is not stated by Waveshare (OPEN). The bench heat test checks the module case against 75 °C.
5. **Thermal model not re-run for the rc1 stack-up.** The calculation notes ask for 1 oz inner copper; the rc1 6-layer stack-up has 0.5 oz inner copper, which the same model puts about 2 K warmer at the modules (about 71 °C) [E]. The model was run before the change from 4 to 6 layers and was not re-run (OPEN).
6. **TDM at 12.288 MHz is not usable yet.** It exceeds the ESP32-P4's estimated slave-clock limit (about 7.8 MHz, about 10 MHz on revision 3 [E]); the first release runs at 6.144 MHz.
7. **SPI link not proven.** The module's SPI-slave delay and maximum clock are not in the sources used; 16 MHz is a bench question. Fallback: a UART link at a lower Opus rate [D].
8. **Panel 5 V through one via; backlight cap.** The panel 5 V changes layer through a single 0.30/0.60 mm via at (29.44, 80.18): from U601's output on the top layer to the bottom layer and J602 pin 1 [D, copper export; the net has 6 vias; the other five serve only the panel LDO U602, its 1 µF capacitor C604 and test pad TP13]. Its current capacity is about 1.3 A at a 10 K rise [E: the design notes' 1 A for a 0.20 mm via, scaled to the larger barrel; it depends on the plating thickness]; INC-P4-TP checks its temperature with an infrared camera. The backlight cap of @sec-firmware rule 3 rests on the panel's MX1.25 power contact, rated about 1 A per contact [D], against about 1.15 A uncapped, and on the panel's temperature: decision of the technical lead, 13 Dec 2026. Next board version: at least 2 vias of 0.30/0.60 mm on the panel 5 V.
9. **6 V parts in a slot fault.** The bucks, LDOs and ideal diodes reach 95–99 % of their 6.0 V absolute maximum at the 5.70–5.96 V fault values [C]; accepted under the project's waiver for all cards.
10. **Buck inductor in a hard short** reaches its saturation rating (99 %) [C]; normal running uses 25 %.
11. **FPC cable direction.** The card's J603 pin 1 must reach panel pin 1; this depends on the cable type and is checked on the bench with both cable types (OPEN).
12. **Reflow ratings.** The CH334F, the crystal, the tact switches, the 1N4148W, the 2N7002 and the FPC connector have no published peak-reflow rating of 260 °C; JLCPCB was asked on order day (answers OPEN).
13. **INT_N not driven.** Q502 and R517 are not fitted; the Hub polls [D]. Next board version: fit Q502, R517 and R206 (1 kΩ) so the card can signal “ready” on INT_N.
14. **RESET_N, BOOT_N and AUX1 have no series resistor**, unlike the TDM, SPI and UART lines; they drive only gate inputs with power-off protection, and AUX1 also a transistor gate [D].
15. **Slot-line pull-ups.** RESET_N, BOOT_N and AUX1 (10 kΩ), the UART input (100 kΩ) and CE0 (R525, 100 kΩ) are pulled up to VMOD1, and CE1 (R545, 100 kΩ) to VMOD2 [D]. If the card runs from USB-C while it sits in a switched-off Hub, these pull-ups meet the motherboard's slot parts on the same lines. The boards inspector's check of 14 Dec 2026 found that the motherboard's slot-S4 parts on these lines are Ioff types powered from the slot 3.3 V, so only µA-level leakage flows and no shared line is driven [D, boards inspector]. Even so, use USB-C only on the bench, with the card out of the Hub (see the caution under J401).
16. **USB attach capacitance.** On USB plug-in the host sees about 25 µF plus the 47 µF damping capacitor, above USB 2.0's 10 µF attach limit [E]. The port is for bench use only.
17. **No ESD parts on the DSI pairs**; the ESD test of the screen cable is a bench item [D].
18. **Test pads have no silk labels**, and TP2 sits apart from the field. The hub 3.3 V, panel 3.3 V, card 5 V and VBUS_F are probed at part pins [D].
19. **Silkscreen:** the ordered silk has no text-on-text overlap; 31 small passive designators are hidden (the ends of each resistor row are labelled), and the labels kept can lose up to about 30 % of their ink to pad openings. Legibility only [D, silk audit of the order set; INC-P4-AR P4SC-CHK-007].
20. **Design-rule exceptions accepted:** 140 courtyard-only part spacings, 14 hole-to-track gaps of 0.275 mm or more on 0.20 mm vias, and 2 USB pair section lengths that match end to end [D].
21. **AUX1 inverter Q501** (2N7002) has no on-resistance row at the 3.4 V gate drive it gets [D]; it carries only a logic level. Bench check.
22. **Margins under 10 %:** VMOD floor (4 mV), inductor saturation in a hard short (1 %), pre-go current (about 6 %), peak current (0 %), P7 peak in a panel short (4 %), panel switch minimum limit against the uncapped panel (5.6 %) [C], [E]. Each has a bench test in INC-P4-TP.
23. **Paste on the module lands and JP501.** The published paste layer opens all 152 pads of the two module lands and the two pads of JP501 [D, paste Gerber]. Version v1.0.0-rc.1 is built as ordered, so expect solder on these pads: flatten the module lands with flux and solder wick before fitting the modules (INC-P4-BG), and check JP501 open with an ohmmeter. Anyone ordering this design should ask the manufacturer not to print paste on U201, U301 and JP501. The next board version removes them from the paste layer.
24. **Schematic text errata** in `Inclusia_P4_Card_v1.0.0-rc.1_SCH.pdf` (text only; parts and nets are right): the slot header symbol is labelled “J1 slot header” (designator J501); several notes cite internal calculation and decision references (for example “C4”, “D6”, “S-52”) that are not published; the slot page note on the module-side pull-down ends with a reference to an internal design-review answer.
25. **No pad for a second VBUS capacitor.** If the bench shows the 47 µF part below 15 µF at 5 V, v1.0.0-rc.1 has no place for a second one [D].
26. **CE0 is routed long (known exception).** CE0 has 249.5 mm of copper (a direct route would be about 50 mm), so its load is about 36–42 pF against the card's 20 pF rule; SCLK, MOSI and CE1 are at 16–28 pF and the TDM lines at 13–21 pF [C, INC-P4-AR finding N1]. With 100 Ω at the header the CE0 edge is about 9 ns, well inside a chip select's set-up time. Accepted for v1.0.0-rc.1; INC-P4-TP steps T6.2 and T6.2b check it; the next board version shortens the route.
27. **VMOD in power-save mode above the motherboard's module-rail window.** The bucks run in power-save mode below about 0.53 A per rail [C], so at every normal module load, and VMOD then reads up to about 40 mV above its static value [D, TPS62825]: 3.334–3.489 V [C]. The top is 19 mV over the 3.33–3.47 V window of the motherboard's module-rail requirement. Accepted for v1.0.0-rc.1 by the technical lead, 13 Dec 2026, on the ESP32-P4 supply rating: recommended VDD 3.0–3.6 V [D, ESP32-P4 datasheet Tables 5-1 and 5-2, as recorded in the design's part notes R5].
28. **M2's ungated inputs while VMOD2 is off.** The six TDM lines, SPI_SCLK and SPI_MOSI reach M2 directly, and CE1 too, each through 100 Ω only [D]. VMOD2 starts 0.59–3.36 s after power-up [C]; until then a line the Hub drives high would back-feed M2 through its input protection. The card relies on the Hub keeping these drivers Hi-Z (@sec-firmware, Hub rule; decision of the technical lead, 14 Dec 2026). Next board version: gate M2's inputs.
29. **Infrared supply resistor R607.** R607 (100 Ω, 0402, rated 1/16 W [D]) feeds the receiver supply IR_VS on J604 pin 3 from VMOD1. A shorted infrared lead puts about 0.12 W in it (3.489² / 99 Ω) [C], about twice its rating, and it may go open [E]. The value stays 100 Ω on v1.0.0-rc.1, because the project holds no infrared-receiver datasheet to qualify a larger one. Next board version: a larger package or value.
30. **Supervisor supply sag with a reset held (as ordered).** R115 and R145 are 10 kΩ. With a reset held by a button or the slot RESET_N, the supervisor's output current pulls its own supply to 3.03–3.18 V, inside its trip window; at the worst corner (VMOD 3.334 V with a 3.126 V part) the dip at release could trip it again, so a module could keep resetting [C, INC-P4-AR finding N4]. INC-P4-TP steps T0.7, T5.4 and T5.6a check it. Rework: R115/R145 → 100 kΩ (LCSC C25741), two parts per card (@sec-power). Next board version: 100 kΩ.

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Abbreviation | Meaning |
|---|---|
| AI | artificial intelligence |
| BCLK | bit clock of a TDM bus |
| BOM | bill of materials |
| CC | configuration channel (USB-C) |
| CE0, CE1 | the two chip selects of the slot SPI bus |
| CE (LM66100) | the ideal diode's control input |
| CHIP_PU | the module's enable (reset) pin |
| CPL | component placement list (pick-and-place file) |
| CS | chip select of an SPI bus |
| DNP | do not place: a footprint left empty |
| DOUT, DIN | data out of, or into, the Hub on a TDM bus |
| DSI | MIPI display serial interface |
| DTR, RTS | the modem control lines of a serial adapter, often used for auto-reset |
| EDA | electronic design automation (the PCB design software) |
| EMC | electromagnetic compatibility |
| ENIG | electroless nickel immersion gold |
| ESD | electrostatic discharge |
| FPC, FFC | flexible printed circuit connector; flat flexible cable |
| FR-4 | glass-epoxy board material |
| GND | ground |
| GPIO | general-purpose input/output pin |
| Hi-Z | high impedance: a driver that is switched off and does not drive its line |
| I2S | inter-IC sound, a serial audio bus; TDM is its multi-channel form |
| I²C | inter-integrated circuit, a two-wire control bus |
| ID | identification |
| Ioff | power-off protection of a logic gate: no current path when unpowered |
| LCSC | the parts distributor that supplies JLCPCB |
| LDO | low-dropout linear regulator |
| LED | light-emitting diode |
| MIPI | the industry alliance that defines the DSI display link |
| MISO, MOSI | SPI data from and to the Hub's main processor |
| MIT | the MIT licence, a permissive software licence |
| MSL | moisture sensitivity level |
| OPEN | a value or question not settled by the sources; listed for a later check |
| Opus | an open audio compression format |
| OR (ideal-diode OR) | two supplies joined through diodes so that the higher one feeds the load |
| P7 | the Hub Power Board port that feeds the screen panel |
| PC | personal computer |
| PCB | printed circuit board |
| PDF | portable document format |
| POFV | via in pad, plated over and filled |
| PSRAM | pseudo-static RAM, extra working memory in the chip package |
| QFN | quad flat no-lead package |
| QR code | a two-dimensional barcode |
| RC | resistor-capacitor (delay network) |
| RF | radio frequency |
| RMT | the ESP32's remote-control (infrared) peripheral |
| RoHS | EU restriction of hazardous substances |
| ROM loader | the chip's built-in program that receives new firmware |
| RX, TX | receive, transmit |
| SCLK | SPI clock |
| SDA, SCL | data and clock lines of I²C |
| SMD | surface-mount device |
| SPI | serial peripheral interface |
| strap | a pin read at reset that sets how the chip starts |
| TDM | time-division multiplexing (audio bus) |
| TG | glass-transition temperature of the board material (TG155 = 155 °C) |
| TI | Texas Instruments, the maker of several parts on the card |
| TSOP | a family of infrared receiver modules |
| TVS | transient voltage suppressor (clamp diode) |
| UART | universal asynchronous receiver-transmitter (serial port) |
| UART0, UART1 | the first and second UART of the ESP32-P4 |
| USB | universal serial bus |
| VBUS | the 5 V supply line of a USB port |
| VDD | the supply voltage of a chip |
| VMOD | the module supply rail (VMOD1, VMOD2) |
| WS | word select (frame clock) of a TDM bus |
| XH (JST XH) | a 2.5 mm-pitch wire-to-board connector series made by JST |
| _N (suffix) | a signal that is active when low, for example RESET_N |

## Related documents and resources {#sec-related}

- INC-P4-PB: product brief.
- INC-P4-AR: the checks and calculations behind these numbers.
- INC-P4-TP: bring-up stages, bench tests and limits.
- INC-P4-BG: order files, JLCPCB options, module fitting, checks on arrival, polarity table.
- Schematic: `Inclusia_P4_Card_v1.0.0-rc.1_SCH.pdf` (power, module 1, module 2, USB hub, slot and ID, screen, reset, recovery mux).
- Waveshare: ESP32-P4-Core schematic and dimension drawing.
- Espressif: *ESP32-P4 Series Datasheet* and hardware design guidelines.
- Texas Instruments datasheets: TPS62825, TPS3839, TPS3700, LM66100, TLV757P, TPS2553, TPD4E05U06, SN74LVC1G125, SN74LVC1G32. WCH: CH334 datasheet. Microchip: AT24CS02.

## Annex A: Value sources {-}

The files below are the design repository's internal records; they are not part of the public release. The public release carries these documents, the schematic PDF and the order files (Gerber zip, BOM, CPL). The complete design source is the EasyEDA Pro project shared on the OSHWLab page.

Table: Sources used in this datasheet (paths relative to the card folder of the design repository) {#tab-sources}

| Source | What | File |
|---|---|---|
| Requirements | Variants, slot pins, power, heat and build rules, rev C, approved 8 Dec 2026 | `PHASE1.md` |
| Parts review | Part choices, datasheet limits, Basic/Extended reasons, decisions D1–D7 | `PHASE2.md` |
| Calculations | Rail setpoint, brown-out trip, inductor, M2 delay, LDOs, capacitance, reset network, timing, current, stress, heat (C1–C11) | `PHASE3.md` |
| Simulations | Power-up stagger, slot dips, USB plug-in, panel short (S1–S4) | `sim/SIM_REPORT.md` |
| Pre-layout checks | Netlist (127 nets), BOM, interface and part audit results | `PRELAYOUT_REPORT.md` |
| Layout | Placement, DSI and USB routing, pours, keep-outs | `LAYOUT_NOTES.md` |
| PCB pad export | Pads and nets of all 198 positions | PCB pad export of the rc1 board (design repository) |
| BOM and CPL | rc1 order files: 45 lines, 188 parts; 198 placement rows (as ordered) | `order_files/Inclusia_P4_Card_v1.0.0-rc.1_BOM.csv`, `order_files/Inclusia_P4_Card_v1.0.0-rc.1_CPL.csv` (public) |
| Gerber and drill | Outline, drill files, layers of the order zip; the flying-probe file gives the test-pad nets | `order_files/Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip` (public) |
| 3D model | STEP model of the bare card (modules and J603 not modelled; not-fitted parts shown) | `Inclusia_P4_Card_v1.0.0-rc.1_STEP.zip` (public, project page) |
| Order notes | Stack-up, impedance widths, via-in-pad, not-fitted list, accepted exceptions, silkscreen | `ORDER_NOTES.md` |
| Test plan | Bench test stages and limits | `TEST_PLAN.md` |
| Next revision | Items left for the next board version | `NEXT_REV.md` |
| Slot standard | Pinout, ID record, pre-ID and “go” rules, v0.8 | motherboard design folder |

## Annex B: Typical characteristics {-}

None yet. Curves will be added from the bench measurements of INC-P4-TP.

## Colophon {-}

- **Document**: INC-P4-DS revision 1.7, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-P4-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. The outline figure is drawn by `src/make_outline_svg.py` from the order files.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project shared on the OSHWLab page.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet* (INC-P4-DS, revision 1.7). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this card were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published; this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
