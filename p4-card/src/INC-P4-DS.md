---
doc_id: INC-P4-DS
title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Datasheet"
subtitle: "Two-site ESP32-P4 card for the Inclusia Hub: Opus encoder (S4), touch-screen driver (S3) or both on one card (S4)"
doc_type: Datasheet
board: "P4 Card (encoder build, slot S4; screen build, slot S3; combined build, slot S4)"
board_version: "v1.0.0-rc.2"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.2 (silkscreen “P4 CARD v1.0.0-rc.2”), all builds: schematic of 21 Dec 2026 (236 parts, 164 nets, 762 pins), J605 part swap and placement of 22 Dec 2026; board routed; order files of 24 Dec 2026"
revision: "2.2"
status: Preliminary
date: 2026-12-28
lang: en-GB
language_name: English
authors: ["Inclusia Hub design team (AI-assisted, see the colophon)"]
reviewers: ["Sophia Papachristou, independent review (AI-assisted, see the colophon)"]
approver: "Kyriakos Liarakos (project owner)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "Design files: the schematic PDF and the manufacturing files in this folder (GitHub, p4-card/). EasyEDA Pro project: “EcoFrames Inclusia Hub — One Screening for Everyone” on OSHWLab, https://oshwlab.com/info765/project_vvfmarmk."
summary: >-
  Datasheet of the Inclusia Hub P4 Card v1.0.0-rc.2 (encoder build, slot S4; screen build, slot S3; combined build,
  slot S4): features, block diagram, the slot header and extra-display pinouts, the module pads used, ratings, power per
  build, the new card monitors, the firmware interface and the known limitations. Release candidate v1.0.0-rc.2;
  revision 2.2, Preliminary.
keywords: [datasheet, P4 Card, ESP32-P4, Waveshare ESP32-P4-Core, Opus encoder, MIPI DSI, TDM, SPI, INA3221, TMP112, eFuse, slot standard, open hardware, Inclusia]
revisions:
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Last revision for P4 Card v1.0.0-rc.1", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-24, status: Draft, change: "First draft for P4 Card v1.0.0-rc.2: combined build, priority power mux, M2 input gate, INT_N ready line, card monitors, panel eFuse, extra display connector J605, ID record additions; copper values from the board export of 24 Dec 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.1", date: 2026-12-27, status: Preliminary, change: "Review (AI-assisted) of the schematic sheets against the documents (34 rows, 11 safety points) applied as far as it concerns rc.2: P7 current not measured (0.8 A is a firmware budget rule), J605 pin 1 is 5 V and at most 0.23 A, bench supply on J601 5.0 V with a 5.5 V limit (T12.7a stops at 5.5 V), shared P7 port on Motherboard v1.0.0-rc.2 and rc.3, box off before fitting, module lands bare gold (paste on every pad), TPS2116 values settled; block diagram links two-way", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.2", date: 2026-12-28, status: Preliminary, change: "Author block, statement on AI assistance and dates in line with the project's documentation rule; no technical change", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief", rev: "2.2"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "2.2"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Bring-up and Test Plan", rev: "2.2"}
  - {id: INC-P4-BG, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Build and Ordering Note", rev: "2.2"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet (previous board version)", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

**Status: release candidate v1.0.0-rc.2. Revision 2.2, Preliminary. Calculated or from datasheets; no measured values yet.** The layout is finished; layout figures come from the board export of 24 Dec 2026, which passed two separate file checks (164 nets, 0 open, 0 shorts) [C]. The board maker's impedance value for the pairs is OPEN. Every number is marked: [D] from a part datasheet or a design document, [C] calculated, [E] estimated, [T] a target. OPEN marks a value or question the sources do not settle. Annex A lists the sources.

### Description

The **Inclusia Hub P4 Card v1.0.0-rc.2** is a plug-in card for the Inclusia Hub, an open-source box for accessible cinema screenings. It has two sites for the **Waveshare ESP32-P4-Core-32MB** processor module, which are fitted by hand after factory assembly. One bare board and one parts list serve three builds [D]:

- **Encoder (slot S4):** both modules fitted. They take the Hub's two TDM audio buses and compress up to 16 audio streams to Opus for listening on smartphones [T]. The streams go to the Hub's main processor over the slot's SPI bus.
- **Screen build (slot S3):** module M1 only, plus the leads to the Hub's 8-inch DSI touch screen, the panel power and an infrared receiver. M1 drives the screen; the panel power comes from the Hub's P7 supply through an eFuse on the card [D].
- **Combined build (slot S4, new in rc.2):** M1 runs the screen and M2 encodes up to 16 streams (designed for this). The hardware supports it; offering it as a product build waits for the bench numbers (design decision log, 21 Dec 2026) [D]. Card type 0x0006 [D].

An optional second display (a serial HMI screen, a small SPI screen or an e-paper panel) can be plugged into the new connector J605; M1 drives it [D].

**Pairing.** The card is designed for Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same slot and P7 circuit). It fits every card slot (S1 to S7) of these Motherboards [D, net list: J1301 and J1401 carry the same signals on all 40 pins]. Planned: encoder and combined build in S4, screen build in S3; the screen lead J102 is beside S3. On Motherboard v1.0.0-rc.1 the card has the same header and fits too; there the P7 port feeds only the screen lead.

The factory fits the same 228 parts on every card. Six positions stay empty (C106, C116, C146, JP501, R207, R208) and the two module sites are fitted by hand: 236 positions in all [C, netlist and BOM by script]. The builder's modules and the card type in the ID memory decide the build [D]. The card has no radio part [D].

### Features

- Two module sites, U201 (module M1) and U301 (module M2), each with the 76-pad castellated land of the Waveshare ESP32-P4-Core-32MB (ESP32-P4NRW32X, 32 MB PSRAM in the package, 32 MB flash, 24 × 20 × 3.3 mm) [D]. Chip revision v3.1 or later is required [D]. In rc.2 both sites sit 0.5 mm higher than in rc.1 [D].
- TDM audio buses A and B from the slot reach M1 through 100 Ω at the header and M2 through the same resistors **and an SN74LVC244A buffer (U507) on M2's own rail**. The buffer has power-off protection (Ioff), so the slot cannot back-feed an unpowered M2 [D]. 100 kΩ pull-downs on the slot side [D].
- Slot SPI with two fast chip selects: CE0 to M1, CE1 to M2 (through an SN74LVC1G125, U508, on M2's rail). Each module's data output (MISO) passes a gate that only its own chip select opens [D].
- Recovery mux: the slot's AUX1 line picks M1 (high or open) or M2 (low) for the slot UART, RESET_N and BOOT_N; the other module keeps running [D].
- **Ready line:** INT_N is driven open-drain by Q502 (gate on M1 GPIO33) or Q503 (gate on M2 GPIO33), wired-OR. M1 learns that M2 is up through a 1 kΩ link (R206) between their GPIO29 pins [D].
- **Slot-priority power mux:** a TPS2116 (U101) feeds the card 5 V from the slot 5 V first and from the bench USB-C VBUS only when the slot 5 V is absent or low (below about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C]) [D]. It replaces the two LM66100 ideal diodes of rc.1.
- One TPS62825 buck per module makes a 3.334–3.449 V module rail (up to 3.489 V in power-save mode); M2's buck starts later through an RC delay [C]. Each buck's feedback top has a 10 Ω resistor (R120, R150), a point to inject a loop-measurement signal [D].
- Per-module reset: a TPS3839G33 supervisor on the module rail (through 47 kΩ to CHIP_PU) and a TPS3700 brown-out watch on the card 5 V [D].
- **Card monitors on the slot ID bus (new):** an INA3221 (U504, address 0x43) measures each module's buck input current through a 50 mΩ shunt (R561, R562) and the P7 voltage; a TMP112 (U505, address 0x4B) between the two modules measures the board temperature. Both run from the slot 3.3 V and only the Hub reads them [D]. Their addresses stay free of those the Motherboard and slot standard reserve: 0x20, 0x21, 0x40, 0x41, 0x42, 0x48, 0x49, 0x4A, 0x4C, 0x70, 0x71 and the EEPROM block [D].
- Screen connections: 22-pin 0.5 mm FPC (2-lane MIPI DSI, touch I²C, panel 3.3 V from its own LDO), P7 input and switched panel 5 V output through a **TPS259470A eFuse** (U601: current limit 1.31–1.69 A, backup over-voltage cut-off 6.07–6.63 V, soft start), and an infrared receiver lead [C], [D].
- **Extra display connector J605 (new):** 10-pin, 1.25 mm pitch, latching, GH-type. M1's UART, SPI, DC, RST and one spare I/O line, with series resistors and two ESD arrays; pin 1 carries 5 V from the panel supply through its own TPS2553 switch (U606, limit 0.23–0.30 A; load at most 0.23 A), off until M1 turns it on; the display must take a 5 V supply and have 3.3 V signals [C], [D].
- Bench USB-C port with a CH334F USB hub joined to both modules' USB-Serial-JTAG ports; reset and boot buttons for each module [D].
- Slot ID memory (AT24CS02 at 0x50), write-protected unless its solder link JP501 is bridged [D].
- Three red LEDs: power, one per module [D].
- 16 bare test pads for bring-up: 15 at the rc.1 positions, and TP16 (PNL_OVLO) at (28.7, 74.3) mm [C].
- 65.0 × 100.0 × 1.6 mm, 6 layers, controlled impedance for the DSI and USB pairs [D]; 228 parts placed by the factory on the top side, 6 positions not fitted, 2 module sites fitted by hand [C].

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | What it does for the audience |
|---|---|
| Two modules as the encoder | Compress the Hub's programme, language and audio-description channels so that people can listen on their own smartphones and earbuds [T] |
| One module as the screen build | Runs the Hub's 8-inch touch screen, so staff can set up and run a screening at the box [T] |
| Combined build | One card in one slot does both jobs, which frees a slot [T] |
| Extra display | An optional second screen for staff or captions, driven by M1 [T] |
| Wait for “go” after every start | Encoding, the panel power and the extra-display power start only when the Hub allows it, which keeps a restart inside the Hub's power budget [T] |
| Card monitors | Let the Hub see each module's current, the P7 voltage and the board temperature in the field [D] |
| Slot ID memory | Tells the Hub which build sits in the slot and how much power it needs [D] |
| USB-C service port and buttons | Let a technician program or repair the modules on the bench, with the lid off |
| Open hardware | A cinema, school or community group can build, repair and adapt the card |

### Block diagram

![Block diagram of the P4 Card v1.0.0-rc.2 in two bands: slot interface, ID bus parts, M2 input gate, recovery mux, ready line, modules, screen and extra-display connections above; power mux, bucks with current shunts, reset and USB below. The text version below the figure gives the same content](figures/INC-P4-DS_block_diagram.svg)

Figure: Block diagram of the P4 Card v1.0.0-rc.2 {#fig-block}

**Text version.**

- Slot header J501 brings 5 V (pins 2, 4), the slot 3.3 V (pins 1, 17), the ID bus (27, 28), the UART (pin 8 in, pin 10 out), RESET_N (11), BOOT_N (13), AUX1 (37), TDM A (12, 35, 40), TDM B (18, 22, 29) and SPI (SCLK 23, MOSI 19, MISO 21, CE0 24, CE1 26). INT_N (16) is the card's ready line. Pin 39 (PRES_N) and seven more pins are grounded.
- The slot ID bus carries three parts, all on the slot 3.3 V: the ID memory U501 (0x50), the current and voltage monitor U504 (INA3221, 0x43) and the temperature sensor U505 (TMP112, 0x4B). Only the Hub reads them.
- The TDM, SCLK and MOSI lines pass 100 Ω at the header and have 100 kΩ pull-downs. UART in, CE0 and CE1 pass 100 Ω and have 100 kΩ pull-ups to VMOD1. RESET_N, BOOT_N and AUX1 go straight to gate inputs with 10 kΩ pull-ups to VMOD1 [D].
- M1 takes the TDM, SCLK, MOSI and CE0 lines directly. M2 takes TDM, SCLK and MOSI through the buffer U507 and CE1 through the gate U508, both powered from VMOD2 with power-off protection.
- AUX1 and its inverter Q501 select one module. Per module, SN74LVC1G125 gates pass the UART both ways and pull CHIP_PU and GPIO35 low on RESET_N and BOOT_N; SN74LVC1G32 gates combine them with the select. A fifth buffer (1G125) per module passes MISO only while that module's chip select is low.
- INT_N: Q502 (gate M1 GPIO33) and Q503 (gate M2 GPIO33) pull it low, open drain; the pull-up is on the Hub. M2's GPIO29 reaches M1's GPIO29 through R206 (1 kΩ).
- Module M1 (U201) is fitted in every build and has the screen lines (DSI, panel I²C, panel switch control, infrared input) and the extra-display lines. Module M2 (U301) is fitted in the encoder and combined builds.
- Screen connections: M1 and the screen exchange signals both ways (DSI out; touch and infrared back) through J603 (22-pin FPC) and J604 (infrared lead). J601 (P7 in) feeds J602 (panel 5 V out) through the eFuse U601. U602 makes the panel's 3.3 V from the switched panel 5 V. U603 protects the panel I²C and infrared lines from ESD.
- Extra display: J605 carries M1's UART, SPI, DC, RST and IO lines both ways through 33 Ω or 1 kΩ, with the ESD arrays U604 and U605 at the connector. Its pin 1 carries 5 V from the panel 5 V through the switch U606 (load at most 0.23 A).
- Power: the slot 5 V and the USB-C VBUS meet in the priority mux U101; the slot has priority. Its output, the card 5 V (5V_OR), feeds the buck U111 (VMOD1, module M1) through the shunt R561 and the buck U141 (VMOD2, module M2) through the shunt R562. The supervisors U112/U142 and the brown-out watches U113/U143 hold each module in reset.
- USB: the USB-C port J401 and the hub U402 are linked both ways (USB data) through the ESD array U401; the hub runs from its own LDO U403. Hub port 1 links M1 and port 2 links M2, both ways.

### Builds

Table: What differs between the builds (same board, same factory parts) {#tab-variants}

| Item | Encoder (S4) | Screen build (S3) | Combined build (S4) |
|---|---|---|---|
| Modules fitted by hand | U201 and U301 | U201 only; the U301 site stays empty, its parts stay fitted | U201 and U301 |
| Data link to the Hub | Slot SPI: M1 on CE0, M2 on CE1 [D] | Slot UART, pins 8 and 10, up to 4 Mbaud [T] | Slot SPI: screen (M1) on CE0, encoder (M2) on CE1; the slot UART stays with M1 (AUX1 high) [D] |
| Audio input | TDM A and B into both modules [D] | Not used | TDM A and B; M2 encodes up to 16 streams (designed for this) [T] |
| Extra leads | None | FPC cable to the panel; P7 lead from the motherboard's J102 to J601; panel power lead J602 to the panel; infrared lead to J604 | As the screen build. The 300 mm P7 lead reaches S4 (about 215 mm needed) [C], [E] |
| ID record card type | encoder | screen | 0x0006, “P4 Card, combined (screen + encoder)” [D] |
| Status | as rc.1 | as rc.1 | supported in hardware; product build after the bench [D] |

The extra display J605 can be used in the screen and combined builds; its parts are fitted on every card [D].

### Module compatibility {#sec-compat}

Both sites take the same module. Only one module type fits this revision.

Table: What this datasheet revision fits {#tab-compat}

| Item | Waveshare ESP32-P4-Core-32MB |
|---|---|
| Chip | ESP32-P4NRW32X: ESP32-P4 with 32 MB PSRAM in the package; 32 MB GD25Q-series flash on the module [D] |
| Chip revision | v3.1 or later. The part number is the same for v3.0, v3.1 and v3.2; read the revision from the manufacturing-code letter on the chip (F = v3.0, rejected; G = v3.1; H or J = v3.2) or from the boot log [D] |
| Size and type | 24 × 20 × 3.3 mm; 76 castellated pads at 1.0 mm pitch; no pads on the bottom [D] |
| On the module | 40 MHz and 32.768 kHz crystals; MP1605 buck for the chip's 1.2 V core supply; no Wi-Fi, Bluetooth or Ethernet part [D] |
| Pad supplies | VDDPST_1, VDDPST_2 and VDDPST_6 are on the module's ESP_3V3, so GPIO12, 13, 20, 21 and 49–54 (the extra-display pins) are 3.3 V from power-up [D, P4-Core schematic page 1] |
| Supply | 3.3 V into ESP_3V3 and VBAT; the card gives 3.334–3.449 V static and up to 3.489 V in power-save mode [C] (@sec-limitations item 24); the ESP32-P4's recommended supply is 3.0–3.6 V [D] |
| Temperature | Not stated by Waveshare (OPEN) |
| Other version | The 16 MB-flash ESP32-P4-Core has the same pinout and differs only in its flash [D]; it is not part of this revision's checks |

The card's land has 76 pads (pad use in @tab-modpads). Its copper area is 26 × 22 mm (U201 x 7.5–33.5, y 14.0–36.0; U301 x 7.5–33.5, y 45.0–67.0) [D], with two alignment dots per land on opposite corners.

**Module fitting.** The two module lands are bare gold (ENIG) and carry no solder: the order files put no paste on U201, U301 and JP501 [D]. The modules are fitted after assembly and need solder paste on every pad. At U301 a flat stencil can lie on the card. At U201, 14 small parts stand close to the land, so a flat stencil of the usual size does not lie flat: use a stencil with openings over those parts, or put the paste on the module. No fitting method has been tried on this version yet. Each module is soldered once (no second reflow). Maker profile of the sister module ESP32-P4-Module [D]: lead-free, peak about 238–241 °C, above 217 °C for about 70–80 s, solder once. The module must lie flat: press it flat on the card while the solder melts, with no solder or flux residue under it; a gap of only 0.1 mm under the module can cost up to 0.09 A of the lasting current [C]. Steps: INC-P4-BG.

### Identification

- Top silkscreen: “INCLUSIA HUB / P4 CARD v1.0.0-rc.2 / Designed in Dryopi 2026 / CERN-OHL-S-2.0” [D]. Checked on the Gerber print layer of 24 Dec 2026 [C].
- Bottom silkscreen: “INCLUSIA P4 CARD v1.0.0-rc.2 / CERN-OHL-S-2.0 Dryopi 2026” [D].
- Part labels: 157 designators printed and 79 hidden; the hidden ones go on a PDF map, as in rc.1 [C, silk check of the board export of 24 Dec 2026].
- Slot ID memory: AT24CS02 at 0x50 on the ID bus; its factory serial number is readable at 0x58 [D]. The record content, with the rc.2 additions, is in @sec-firmware.
- Schematic: “INC-P4-SCH”, 9 pages, board “P4 Card v1.0.0-rc.2” in the EasyEDA project [D].

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (from the rc.2 netlist and BOM) {#tab-conn}

| Ref | Part | Purpose |
|---|---|---|
| J501 | 2 × 20 right-angle male header, 2.54 mm (Ckmtw B-2100R40P-B110, LCSC C124369) [D] | Slot connector to the Hub's main board, on the bottom edge. Through-hole [D] |
| J401 | USB-C receptacle, 16 contacts (HRO TYPE-C-31-M-12, LCSC C165948) [D] | Bench power and programming; usable only with the lid off [D] |
| J603 | 22-pin 0.5 mm FPC connector, dual contacts, flip lock (JUSHUO AFC24-S22FIA-00, LCSC C49274837) [D] | Screen: display, touch and panel 3.3 V |
| J601 | JST B2B-XH-A 2-pin, vertical (LCSC C158012) [D] | Screen: P7 input from the motherboard's J102 |
| J602 | JST B2B-XH-A 2-pin, vertical (LCSC C158012) [D] | Screen: switched 5 V to the panel |
| J604 | XH-type 3-pin, vertical (HCTL XH-3A, LCSC C2908601) [D] | Screen: infrared receiver lead |
| J605 | 10-pin 1.25 mm SMD right-angle, latching, mates with JST GH housings (HCTL HC-GH-10PWT, LCSC C2845405), fitted by the factory; land pattern of the maker drawing (pads 0.6 × 1.7 mm, row to tabs 3.20 mm) [D] | Extra display (new in rc.2) |
| JP501 | Two bare pads, solder link, no paste | ID memory write enable; open = protected |
| TP1–TP16 | Bare pads (16) | Bring-up test points (@sec-testpads) |

> [!WARNING]
> Fit or remove the card only with the box off and the power plug out. Plug or unplug the screen cable and leads only with the box off. Live plugging of the P7 lead (INC-P4-TP T4.5) is a bench step only, never in the Hub.

### J501 slot header {#sec-j501}

The header follows the Motherboard's slot standard in the Raspberry Pi 40-pin order. Pin 1 is at the front end of the card (x 8.37 mm) [D]. Directions are seen from the card: “in” means from the Hub to the card. The pin map was read by script from the rc.2 netlist: 31 pins connected, the same pins and nets as rc.1 [C].

Table: J501 pin map (rc.2 netlist; direction from the circuit) {#tab-j501}

| Pin | Slot signal | Dir | On the card |
|---|---|---|---|
| 1 | 3.3 V slot (3V3_SLOT) | power in | ID memory U501 and its write-protect pull-up R512, monitor U504, temperature sensor U505, three 100 nF; test pad TP12. Never connected to the card's own rails |
| 2 | 5 V (SLOT5V) | power in | Priority input of the mux U101 and its priority divider R106/R107; test pad TP11 |
| 3 | I²C SDA | – | Not connected: the card has no slot I²C |
| 4 | 5 V (SLOT5V) | power in | As pin 2 |
| 5 | I²C SCL | – | Not connected |
| 6 | GND | – | Ground |
| 7 | SYNC | – | Not connected |
| 8 | UART, Hub to card (net UTX_J) | in | 100 Ω (R511), 100 kΩ pull-up R518 to VMOD1, then the RX gate of the selected module to its U0RXD (GPIO38) |
| 9 | GND | – | Ground |
| 10 | UART, card to Hub (net URX_J) | out | TX gate of the selected module (from U0TXD, GPIO37), through 22 Ω (R521 or R541) |
| 11 | RESET_N | in, open drain | 10 kΩ pull-up R513 to VMOD1; through the reset gate of the selected module to its CHIP_PU |
| 12 | TDM A BCLK | in | 100 Ω (R501) to M1 GPIO2 (pad 4) and through U507 to M2 GPIO2; 100 kΩ pull-down |
| 13 | BOOT_N | in, open drain | 10 kΩ pull-up R514 to VMOD1; through the boot gate of the selected module to its GPIO35 |
| 14 | GND | – | Ground |
| 15 | +12 V | – | Not connected. The Motherboard switches 12 V to this pin in all seven slots [D] |
| 16 | INT_N | out, open drain | Q502 (gate M1 GPIO33) and Q503 (gate M2 GPIO33), drains joined; the pull-up is on the Hub. Low = a module needs the Hub (@sec-firmware) |
| 17 | 3.3 V slot (3V3_SLOT) | power in | As pin 1 |
| 18 | TDM B BCLK | in | 100 Ω to M1 GPIO5 (pad 7) and through U507 to M2 GPIO5; 100 kΩ pull-down |
| 19 | SPI MOSI | in | 100 Ω (R508) to M1 GPIO9 (pad 11) and through U507 to M2 GPIO9; 100 kΩ pull-down |
| 20 | GND | – | Ground |
| 21 | SPI MISO | out | MISO gate of M1 (open while CE0 is low) or of M2 (open while M2's CE1 is low), each through 22 Ω; from GPIO10 (pad 12) |
| 22 | TDM B WS | in | 100 Ω to M1 GPIO6 (pad 8) and through U507 to M2 GPIO6; 100 kΩ pull-down |
| 23 | SPI SCLK | in | 100 Ω to M1 GPIO8 (pad 10) and through U507 to M2 GPIO8; 100 kΩ pull-down |
| 24 | SPI CE0 | in | 100 Ω (R509) to M1 GPIO11 (pad 13) and M1's MISO gate; 100 kΩ pull-up R525 to VMOD1 |
| 25 | GND | – | Ground |
| 26 | SPI CE1 | in | 100 Ω (R510) and 100 kΩ pull-up R545 to VMOD1 (moved from VMOD2 in rc.2), then the gate U508 to M2 GPIO11 (pad 13) and M2's MISO gate |
| 27 | ID SDA | in/out | U501, U504, U505. Pull-ups are on the Hub |
| 28 | ID SCL | in | U501, U504, U505; it is also their address-select line (U504 A0 and U505 ADD0 tied to it) |
| 29 | TDM B DOUT | in | 100 Ω to M1 GPIO7 (pad 9) and through U507 to M2 GPIO7; 100 kΩ pull-down |
| 30 | GND | – | Ground |
| 31, 32, 33 | TDM C | – | Not connected |
| 34 | GND | – | Ground |
| 35 | TDM A WS | in | 100 Ω to M1 GPIO3 (pad 5) and through U507 to M2 GPIO3; 100 kΩ pull-down |
| 36 | TDM C | – | Not connected |
| 37 | AUX1 | in | 10 kΩ pull-up R515 to VMOD1; inverter Q501 and the M2 gates. High or open: M1 selected. Low: M2 selected. No series resistor (@sec-limitations item 13) |
| 38 | TDM A DIN | – | Not connected (the card sends no audio back) |
| 39 | PRES_N | out | Tied to ground: tells the Hub a card is present |
| 40 | TDM A DOUT | in | 100 Ω to M1 GPIO4 (pad 6) and through U507 to M2 GPIO4; 100 kΩ pull-down |

Rules the card keeps [D]: the slot 3.3 V reaches only the three ID bus parts; the card never feeds the slot 5 V pins (the mux U101 blocks reverse current); every slot line that reaches M2 (TDM A and B, SCLK, MOSI, CE1, the UART, RESET_N, BOOT_N, AUX1, MISO) passes a gate with power-off protection (Ioff), so an unpowered M2 is not back-fed. M1's TDM, SCLK, MOSI and CE0 inputs pass 100 Ω only, but VMOD1 starts at once; into a module without supply 100 Ω still lets about 27 mA per line pass [C], so for M1 the protection is that the Motherboard keeps its drivers off (@sec-firmware, rule for the Hub). The slot UART reaches GPIO38 (U0RXD) of the selected module during reset, because its gate follows the module selection only; this is harmless because GPIO36 is pulled up on the module, and GPIO37/38 act as straps only when GPIO35 and GPIO36 are both low (rc.1 decision D2; rc.2 HOLD item 28). BOOT_N on GPIO35 is the deliberate download request.

### J605 extra display {#sec-j605}

Pin map read by script from the rc.2 netlist [C]; pin choice and parts from the design proposal accepted for rc.2 [D, design decision log, 21 Dec 2026]. All signal pins are 3.3 V logic; pin 1 is a 5 V supply.

> [!CAUTION]
> J605 pin 1 carries 5 V (AUX_5V, from the panel 5 V through U606) [D, net list]. The signals are 3.3 V logic. The display must take a 5 V supply and have 3.3 V signals: never connect a display whose supply pin wants 3.3 V. Load at most 0.23 A [C].

Table: J605 pin map {#tab-j605}

| Pin | Net | M1 pin | Dir | On the card |
|---|---|---|---|---|
| 1 | AUX_5V | – | power out | 5 V: output of the switch U606 (limit 0.23–0.30 A; load at most 0.23 A), 10 µF (C610); off until M1 sets AUX_PWR_EN. Not for a display whose supply pin wants 3.3 V |
| 2 | GND | – | – | Ground |
| 3 | AUX_TX | GPIO20 (pad 16) | out | 33 Ω (R611); ESD U604 |
| 4 | AUX_RX | GPIO21 (pad 17) | in | 1 kΩ (R617); ESD U604 |
| 5 | AUX_SCLK | GPIO49 (pad 67) | out | 33 Ω (R612); ESD U604 |
| 6 | AUX_MOSI | GPIO50 (pad 68) | out | 33 Ω (R613); ESD U604 |
| 7 | AUX_CS | GPIO51 (pad 69) | out | 33 Ω (R614); 10 kΩ pull-up R619 to VMOD1, so the display stays deselected while M1 boots; ESD U605 |
| 8 | AUX_DC | GPIO52 (pad 70) | out | 33 Ω (R615); ESD U605 |
| 9 | AUX_RST | GPIO53 (pad 71) | out | 33 Ω (R616); 10 kΩ pull-down R620, so the display stays in reset until the firmware releases it; ESD U605 |
| 10 | AUX_IO | GPIO54 (pad 72) | in or out | 1 kΩ (R618): BUSY input of an e-paper panel or backlight output; ESD U605 |
| Tabs (11, 12) | GND | – | – | Ground |

- **Use:** serial (HMI) screen = pins 1–4; SPI LCD = pins 1, 2 and 5–10 (pin 10 = backlight); e-paper = pins 1, 2 and 5–10 (pin 10 = BUSY) [D].
- **Not covered:** a second DSI panel; the ESP32-P4 has one DSI port [D].
- **5 V logic screens** need a level shifter in the lead; the M1 pins are 3.3 V [E].
- The 1 kΩ resistors on RX and IO limit back-feed from a powered screen into an unpowered M1 to 2.7 mA or less [C].
- **Power:** U606 TPS2553 (input PANEL_5V, 100 nF C609) limits the extra display to 234 / 266 / 303 mA (minimum / nominal / maximum) with R621 = 100 kΩ [C]. So the display may draw at most 0.23 A; 0.30 A is the upper end of the limiter, not a usable load. Its enable AUX_PWR_EN is M1 GPIO12 (pad 14) with a 100 kΩ pull-down (R622): off until the firmware turns it on. Its fault output AUX_FLT_N goes to M1 GPIO13 (pad 15) with a 10 kΩ pull-up (R623) to VMOD1 [D].

### J401 USB-C port

Table: J401 contacts {#tab-j401}

| Contacts | Use |
|---|---|
| VBUS (A4/B9, B4/A9) | 5 V from a USB host or charger, through 2 × 0.1 Ω (R102, R103) and a 47 µF capacitor (C103) that damp the plug-in ring, to the second input of the mux U101 [D]. 100 kΩ (R105) holds this node low when nothing is plugged in. A not-fitted 1206 pad (C106) beside C103 takes a second 47 µF if the bench asks for it [D] |
| D+ (A6, B6), D− (A7, B7) | USB 2.0 through the ESD array U401 to the upstream port of the hub U402. The hub ports to the modules carry each module's USB-Serial-JTAG at full speed (12 Mb/s) [D] |
| CC1, CC2 | 5.1 kΩ to ground (R401, R402): the card is a sink only [D] |
| SBU1, SBU2 | Not connected |
| GND and shell | Ground; four plated shell slots and two Ø0.60 mm non-plated locating pegs [D] |

The port takes power only from a 5 V source. It never sends power out, and the slot 5 V pins are never fed from it [D].

> [!CAUTION]
> J401 is a bench and service port. In rc.2 the TPS2116 mux gives the slot 5 V priority (it replaces the rc.1 “higher supply wins” ideal diodes), but only while the slot is above about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C]; below that the PC feeds the card (@sec-limitations item 21). Do not connect J401 to a PC while the card is in a powered Hub until bench step T12.3 of INC-P4-TP has passed; then still only for service.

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
| J601 P7 in | P7_IN: to the eFuse U601 input, with 2 × 47 µF + 100 nF; also the over-voltage divider R608–R610 and the voltage input of monitor channel 3. Feed only from the Hub's P7 port | GND | – |
| J602 panel 5 V out | PANEL_5V (+5 V): U601 output (off until the go); also feeds U602 and the extra-display switch U606 | GND | – |
| J604 infrared lead | IR_OUT: receiver data, 100 Ω (R606) to M1 GPIO26 | GND | IR_VS: receiver supply from VMOD1 through 100 Ω (R607, now 1206) and 100 nF |

J604's pin order matches TSOP382xx-type receivers (OUT, GND, VS) [D]. P7 and the slot 5 V are never joined on the card, not even through diodes, because the Motherboard's slot switch blocks reverse current only while it is off [D, schematic sheet 06].

> [!CAUTION]
> **J602 polarity.** Pin 1 is +5 V, pin 2 ground. The screen lead (XH to MX1.25) is made by the builder, and nothing on the card protects the panel against a reversed lead [D, net list]. Before the first connection, check + and − at the panel plug with a meter against the panel's own marking.
>
> **J601 polarity.** Check + and − of the P7 lead with a meter before its first connection too: a reversed P7 lead puts a negative voltage on the monitor U504, whose inputs take no more than −0.3 V [D, INA3221 datasheet §6.1]; the eFuse U601 withstands down to −15 V [D, TPS25947 datasheet].
>
> **J601 and J602 can be swapped:** they are the same 2-pin XH connector. Then P7 feeds the panel net directly: the screen stays dark, U602 and U606 get supply before the firmware's go, and the eFuse's 1.31–1.69 A limit and its 6.07–6.63 V cut-off are by-passed: the card cannot switch it off. No damage is expected: U601 blocks reverse current [D, TPS25947 §8.1]. Label the P7 lead “P7 IN, J601”.
>
> **Bench supply.** Feed J601 only from the Hub's P7 port (5.64–5.86 V protection) [D]. If a bench supply is needed: 5.0 V, with its voltage limit at 5.5 V at most [D]. U602 is rated 6.0 V absolute maximum [D], and the card's own cut-off (6.07–6.63 V [C]) lies above that rating, so it cannot protect U602.
>
> **Never join P7 and the slot 5 V:** the Motherboard's slot switch blocks reverse current only while it is off [D].

### Module pads used by the card {#sec-modpads}

Read by script from the rc.2 netlist: M1 (U201) uses 51 of its 76 pads, M2 (U301) 30 [C].

Table: Module pad use (same on U201 and U301 unless stated) {#tab-modpads}

| Pad | Module pin | Card use |
|---|---|---|
| 1 | ESP_EN (CHIP_PU) | Reset network: supervisor through 47 kΩ (R115, R145), 10 nF to ground; reset gate and RST button pull it low through 100 Ω [D] |
| 4, 5, 6 | GPIO2, GPIO3, GPIO4 | TDM A bit clock, word select, data (inputs); on M2 from U507 [D] |
| 7, 8, 9 | GPIO5, GPIO6, GPIO7 | TDM B bit clock, word select, data (inputs); on M2 from U507 [D] |
| 10, 11 | GPIO8, GPIO9 | SPI SCLK, MOSI (inputs); on M2 from U507 [D] |
| 12 | GPIO10 | SPI MISO, to the module's MISO gate; 100 kΩ pull-down [D] |
| 13 | GPIO11 | SPI chip select: CE0 on M1, CE1 (through U508) on M2 [D] |
| 14 | GPIO12 | M1 only: AUX_PWR_EN, extra-display power on (100 kΩ pull-down) [D] |
| 15 | GPIO13 | M1 only: AUX_FLT_N, extra-display power fault (10 kΩ pull-up) [D] |
| 16, 17 | GPIO20, GPIO21 | M1 only: extra-display UART TX, RX [D] |
| 18, 19 | GPIO22, GPIO23 | M1 only: touch I²C SDA, SCL [D] |
| 21–26 | DSI D1 P/N, CLK N/P, D0 P/N | M1 only: to J603 [D] |
| 37, 38 | USB-Serial-JTAG D−, D+ (GPIO24, GPIO25) | 22 Ω each to hub port 1 (M1) or port 2 (M2) [D] |
| 39 | GPIO27 | M1 only: PNL_EN, panel eFuse enable; 100 kΩ pull-down (off at power-up) [D] |
| 40 | GPIO28 | M1 only: PNL_FLT_N, panel eFuse fault; 10 kΩ pull-up [D] |
| 41 | GPIO29 | Link M1 to M2 through R206, 1 kΩ, fitted in rc.2: M2 signals “up” to M1 [D] |
| 42, 43 | GPIO30, GPIO31 | Spare links M1 to M2 through 0 Ω positions R207, R208, not fitted [D] |
| 44 | GPIO32 | Module LED (D201, D301) through 1 kΩ [D] |
| 45 | GPIO33 | INT_N driver gate: INT_DRV to Q502 on M1, M2_INT_DRV to Q503 on M2; 100 kΩ pull-down each (R517, R519) [D] |
| 46 | GPIO34 | Strap: 10 kΩ pull-down [D] |
| 47 | GPIO35 | Strap: 10 kΩ pull-up (SPI boot); boot gate and BOOT button pull it low through 100 Ω; test pad TP3 (M1) or TP8 (M2) [D] |
| 49, 50 | GPIO37 (U0TXD), GPIO38 (U0RXD) | UART0 to the slot through the recovery mux; 100 kΩ pull-ups; test pads TP4/TP5 (M1), TP9/TP10 (M2) [D] |
| 56 | GPIO26 | M1 only: infrared receiver data [D] |
| 67–71 | GPIO49–GPIO53 | M1 only: extra-display SCLK, MOSI, CS, DC, RST [D] |
| 72 | GPIO54 | M1 only: extra-display IO (BUSY or backlight) [D] |
| 74, 75, 76 | VBAT, ESP_3V3 | Module rail VMOD1 (U201) or VMOD2 (U301); 100 nF at each pad [D] |
| 20, 27, 34, 55, 73 | GND | Ground [D] |
| 2, 3, 28–33, 35, 36, 48, 51–54, 57–66 | – | Not connected on M1: GPIO0/1 (the module's 32 kHz crystal), the camera lanes, USB high speed, GPIO36, the module LDO outputs VO1–VO4, GPIO39–48. On M2 the M1-only pads above are also open [D] |

None of the new M1 pins is a strap pin (GPIO34–38), a JTAG pin (GPIO2–5 as MTCK/MTDI/MTMS/MTDO), USB-Serial-JTAG (GPIO24/25) or a flash or PSRAM pin [D]. GPIO39–48 were avoided because they hang on the module's VO4 supply, which the firmware must enable [D].

### Test pads {#sec-testpads}

All test pads are bare round top-side pads, Ø1.5 mm copper (TP16: Ø1.0 mm), with no part fitted [D]. In rc.2 they keep the rc.1 positions and nets: a field at x 40.0–50.0 mm, y 69.5–74.5 mm, and TP2 at (35.3, 16.0) [D]. TP16 (PNL_OVLO) at (28.7, 74.3) is new [C]. Pads for the hub 3.3 V, panel 3.3 V, card 5 V and VBUS_F were not added. Other copper runs close to TP1, TP3, TP4, TP6–TP8 and TP11–TP13 (0.052–0.087 mm from the mask opening): use a fine tip [C].

Table: Test pads (free pads of the layout; positions of the board export of 24 Dec 2026) {#tab-tp}

| Pad | Net | Pad | Net | Pad | Net |
|---|---|---|---|---|---|
| TP1 (40.0, 69.5) | VMOD1 | TP6 (40.0, 72.0) | VMOD2 | TP11 (40.0, 74.5) | Slot 5 V |
| TP2 (35.3, 16.0) | M1 CHIP_PU | TP7 (42.5, 72.0) | M2 CHIP_PU | TP12 (42.5, 74.5) | Slot 3.3 V |
| TP3 (45.0, 69.5) | M1 GPIO35 (boot) | TP8 (45.0, 72.0) | M2 GPIO35 (boot) | TP13 (45.0, 74.5) | Panel 5 V |
| TP4 (47.5, 69.5) | M1 U0TXD | TP9 (47.5, 72.0) | M2 U0TXD | TP14 (47.5, 74.5) | GND |
| TP5 (50.0, 69.5) | M1 U0RXD | TP10 (50.0, 72.0) | M2 U0RXD | TP15 (50.0, 74.5) | GND |

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Limit | Source |
|---|---|---|
| Slot 5 V (pins 2, 4) and USB VBUS | 6.0 V | [D] TPS62825 and TLV75733P absolute maximum; power mux U101 (TPS2116): 6 V absolute maximum, 5.5 V recommended [D, TPS2116 §6.1, §6.3] |
| P7 input (J601) | 6.0 V at the panel LDO U602 behind the eFuse. Over-voltage protection is the Hub's P7 port cut-off at 5.64–5.86 V, which keeps U602 and U606 below their ratings. The card's eFuse cut-off (6.07–6.63 V) lies above the U602 rating, so it cannot protect U602; it is a backup: it keeps U606 (7.0 V) below its rating if the port's cut-off fails. Feed J601 only from the Hub's P7 port; a bench supply is set to 5.0 V with its voltage limit at 5.5 V at most | [C], [D]; [D, design decision log, 22 Dec 2026]; [D, design decision log, 24 Dec 2026] |
| Module rails VMOD1, VMOD2 | 3.6 V | [D] ESP32-P4 absolute maximum |
| Signal pins of J501 | Drive only from 3.3 V logic. The gate and buffer inputs are rated 6.5 V. Into a module without supply the 100 Ω header resistors let about 27 mA per line pass ((3.45 V − 0.7 V) / 100 Ω) [C]; for M1 the protection is that the Motherboard keeps its drivers off, for M2 it is U507 and U508. The allowed input current of the ESP32-P4 pins is OPEN | [D] SN74LVC1G125/1G32; [C] |
| Slot ID bus (pins 27, 28) | INA3221 SDA/SCL 6 V; TMP112 SCL/SDA 4 V; neither loads the bus when unpowered | [D] |
| J605 signal pins; J605 pin 1 | Signal pins: 3.3 V logic only; no 5 V logic without a level shifter. Pin 1 is a 5 V output: only for a display whose supply pin takes 5 V; load at most 0.23 A | [D], [E]; [C] |
| Temperature | Several parts are rated for 85 °C: the TPS3839 supervisors, the CH334F hub, the crystal, the ID memory, the LEDs, the XH connectors and the tact switches. J605 is rated −40 to +105 °C. The P4 chip is rated −40 to 85 °C in the air next to it; Waveshare states no rating for the module (OPEN) | [D] |

### ESD and handling

- The USB data lines (U401), the panel I²C and infrared lines (U603) and the eight J605 signal lines (U604, U605) have TPD4E05U06 ESD arrays [D]. VBUS has no clamp; the plug-in ring is damped instead (@sec-protect) [D]. The DSI pairs and the slot pins have no ESD parts; the card is meant to sit inside the closed box.
- The ESD rating of the Waveshare module is not stated in the sources used (OPEN). Handle the card and the modules at an ESD-safe bench.
- Moisture sensitivity of the new parts: TPS259470A level 2 (260 °C, 1 year); INA3221, TMP112, SN74LVC244A and TPS2116 level 1 (260 °C) [D]. J605: use within 24 h of opening the bag [D]. The rc.1 parts as in INC-P4-DS r1.7; see INC-P4-BG.

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Value | Source |
|---|---|---|
| Slot 5 V | 4.97–5.08 V at the motherboard bus, less the board and contact drops. In a slot fault the card withstands up to 5.70 V steady and 5.96 V for less than 105 µs; these are fault limits, not operating values | [D] Power Board |
| Card 5 V for the modules to run | above the brown-out release, 3.936–4.242 V rising | [C] |
| Slot 3.3 V | card load 0.50 mA or less running, 1.49 mA or less during an ID read; slot rule 5 mA or less | [C], [D] |
| USB VBUS (bench) | 4.75–5.25 V | [D] |
| P7 (screen and combined builds) | Supplied only by the Hub's P7 port: limit 1.91–2.58 A, over-voltage lockout 5.64–5.86 V; normal P7 up to about 5.3 V. On Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the port also feeds the HALL Board and the front board: normal about 1.24 A in total [E]. Bench supply on J601: 5.0 V, voltage limit 5.5 V at most | [D] Power Board, [E]; [D, design decision log, 24 Dec 2026] |
| Panel supply at the panel | 4.75–5.30 V, at least 0.8 A | [D] panel data |
| Extra display | 5 V at 0.23 A or less (the lower end of the U606 limit, 0.23–0.30 A; 0.30 A is not a usable load). While it is on, the main panel stays at 0.4 A or less; with the panel 3.3 V (0.1 A or less) the total at J601 stays within 0.8 A. This is a firmware budget rule (@sec-firmware rule 3): the P7 current is not measured, and the only hardware limit for the sum is U601, 1.31–1.69 A | [C]; [D, design decision log, 24 Dec 2026] |
| Room around the Hub | 35 °C with the fan on (design case); 40 °C fan-off is a check only | [T] |
| TDM bit clock | 6.144 MHz (first release); 12.288 MHz only after the module's slave-clock limit is solved (@sec-limitations item 6) | [D], [E] |
| SPI clock | 10–16 MHz planned; the Motherboard's slot standard asks for 8 MHz or more | [E], [D] |
| Screen link UART (screen build) | up to 4 Mbaud | [T] |

### Measured characteristics

None yet. The bench tests and their limits are in INC-P4-TP.

### Characteristics by design {#sec-bydesign}

Table: Main electrical characteristics by design {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| VMOD1, VMOD2 static | 3.334–3.449 V (nominal 3.392 V); the 10 Ω in the feedback top adds 0.13 mV | [C] 0.6 V reference, 221 kΩ / 47.5 kΩ 0.1 % |
| VMOD in power-save mode | up to about 40 mV higher (about 10 mV typical); reading limit 3.334–3.489 V (@sec-limitations item 24) | [D] TPS62825 |
| Supervisor threshold (TPS3839G33) | 3.003–3.126 V; release delay 120–350 ms | [D] |
| Brown-out watch on the card 5 V (TPS3700, 47 kΩ / 5.1 kΩ) | trips at 3.847–4.200 V falling, releases at 3.936–4.242 V rising | [C] |
| M2 start | M2's buck enable crosses its threshold 0.59–3.36 s after power-up; M2 leaves reset 0.70–3.71 s after slot power and 0.34–3.6 s after M1 (343 ms by simulation, 355 ms by hand) | [C] |
| Hub 3.3 V and panel 3.3 V (TLV75733P) | 3.267–3.333 V | [D] |
| Power mux priority divider (R106 100 kΩ / R107 33 kΩ) | PR1 = 0.248 × slot 5 V; switch-over at 0.92–1.08 V × (1 + 100k/33k) = 3.71–4.35 V, 4.03 V nominal; with 1 % resistors 3.65–4.42 V. A slot voltage below about 3.7–4.4 V counts as absent | [D] TPS2116 §6.5; [C] |
| Panel eFuse current limit (TPS259470A, RILM 2.2 kΩ) | 1.515 A nominal; 1.31–1.69 A over tolerance | [C] |
| P7 port load, worst cases | Card, normal use: 0.8 A or less at J601 (firmware budget rule; the P7 current is not measured). Card, panel fault: the eFuse's maximum limit 1.692 A. Motherboard v1.0.0-rc.2 and v1.0.0-rc.3: this port also feeds the HALL Board 5 V and the front 5 V; normal use about 1.24 A in total [E], screen overload up to about 2.09 A (1.69 A + about 0.40 A) against the 1.91 A P7 minimum [C from E]. Then the port can switch off first: the HALL Board loses its 5 V and its relays release, and the front 5 V drops; the hub processor stays on. In a hard short the eFuse limits the card to 1.31–1.69 A, but with the other loads on the port the total can still reach the port's limit. A short or overload on J602 in such a Hub is made only as INC-P4-TP T4.12, with nothing connected to the HALL relay contacts. Motherboard v1.0.0-rc.1: the port feeds only the screen lead, so a panel fault stays 0.22 A under the 1.91 A P7 minimum; only there is no P7 trip to be expected | [C]; [D, design decision log, 24 Dec 2026] |
| Panel eFuse over-voltage cut-off, backup (R608 47 kΩ, R609 1 kΩ + R610 10 kΩ) | trips at 6.069–6.629 V rising, releases at 5.519–6.049 V falling (1 % resistors with temperature, pin leakage included), so it always turns on again at a normal P7 of 5.3 V or less. The main protection is the Hub's P7 port cut-off at 5.64–5.86 V | [C]; [D, design decision log, 22 Dec 2026] |
| Panel 5 V soft start (CdVdt 10 nF) | 0.06–0.28 V/ms: the panel 5 V rises in 18–83 ms; inrush 0.13 A or less into 470 µF | [C] |
| Extra-display switch limit (TPS2553, 100 kΩ) | 234 / 266 / 303 mA | [C] |
| Module current monitor (50 mΩ, INA3221) | 0.8 mA per step; shunt drop 25 mV at 0.5 A | [C] |
| Monitor channel 3 | P7 voltage only (no shunt). Nothing measures the P7 current: on the Motherboard, R309 (10 mΩ) in the screen lead is only a place to measure the screen current by hand; the HALL Board and front-board current do not pass through it | [D] |
| Card 5 V input capacitance on the slot side | about 25 µF nominal, the same capacitors as rc.1 (slot limit 47 µF) | [C] |
| Series resistance on Hub-driven lines | 100 Ω; time constant about 2 ns with 20 pF, against an 81 ns half period at 6.144 MHz | [C] |
| Load on each slot TDM and SPI line | rule: under 20 pF each. Slot lines after their 100 Ω resistors: CE0 81.5 mm, CE1 99.7 mm, SCLK 87.3 mm, MOSI 87.0 mm, TDM A 73.6–76.1 mm, TDM B 77.8–87.1 mm [C, copper export]. At 0.154–0.18 pF/mm (the rc.1 figure for CE0) the tracks alone carry about 13–15 pF (CE0), 15–18 pF (CE1) and 11–16 pF (SCLK, MOSI, TDM) [E]; the input pins come on top; the total is OPEN: the pin capacitances are missing | [D] rule, [C], [E] |
| M2 input gate delay | 1–5 ns extra on M2's SCLK, MOSI, TDM and CE1, equal on SCLK and MOSI | [E], [D] |
| MISO hand-over between modules | the gate turns off within 5.0 ns; the Hub needs a gap of more than 5 ns between CE0 and CE1 | [D] |
| Hub crystal | 12 MHz, ±10 ppm initial, ±20 ppm over −40 to +85 °C; no external load capacitors | [D] |
| DSI pairs | 100 Ω differential target; track / gap as drawn: L1 0.138 / 0.361 mm, L3 0.125 / 0.297 mm. Routed 69.2–69.7 mm; P and N within 0.01 mm over the full path, pair to pair 0.54 mm [C, second check of the order files of 24 Dec 2026]. Impedance: 96–101 Ω calculated for these widths [C, rc.1]; the manufacturer's own value is OPEN: it needs the production file | [D], [C] |
| USB pairs | 90 Ω differential target; track / gap as drawn: L1 0.170 / 0.315 mm, L3 0.150 / 0.250 mm; a short piece at J401 is 0.200 mm wide. Routed: port to hub 37.2 mm, hub to M1 98.1 mm, hub to M2 48.1 mm; P and N within 0.01 mm over the full path [C, second check of the order files of 24 Dec 2026]. Impedance: 87–95 Ω calculated for these widths [C, rc.1]; the manufacturer's own value is OPEN: it needs the production file | [D], [C] |
| Copper resistance of the supply paths, on the card | Slot 5 V, J501 to U101: about 90 mΩ (90 mV at 1 A, 180 mV at 2 A). Module 3.3 V: 55 mV (M1) and 30 mV (M2) at 1 A. Panel 5 V: 22 mV at 1.5 A. The measured drops are OPEN: bench | [C, second check of the order files of 24 Dec 2026] |

### Power consumption {#sec-current}

Table: Current from the slot 5 V, the slot 3.3 V and the P7 lead {#tab-current}

| Case | Current | Source |
|---|---|---|
| Card without modules (hub and logic) | 0.03 A | [E] |
| Encoder, both modules booted and idle, before the Hub's “go” | 0.23–0.33 A (slot limit 0.35 A) | [E] |
| Encoder, busy (16 streams split 8/8) | about 0.53 A | [E] |
| Encoder, peak | about 0.7 A | [E] |
| Screen build, slot 5 V | about 0.3–0.4 A | [E] |
| Combined build, slot 5 V | M1 screen 0.27–0.37 A, M2 at 16 streams 0.33 A or more, logic 0.03 A (estimated): sum 0.63–0.73 A; peak about 0.7–0.75 A or more (estimated) against the 0.85 A limit of slot S4 (Power Board port) | [E]; [D, design decision log, 21 Dec 2026] |
| Slot 3.3 V | 0.37 mA typical, 0.50 mA maximum running; 1.49 mA or less during an ID read; about 3.8 mA while the ID memory is written on the bench (JP501 bridged, which adds 0.33 mA through R512); still under 5 mA | [C] |
| P7 before the “go” | eFuse off; the slot rule allows 0.05 A or less | [D] |
| P7 with the panel on | at most 0.8 A in total at J601 in normal use (firmware budget rule; the P7 current is not measured). Panel 5 V: 0.4 A (interim, until bench test T4.1 passes in the Hub), later up to 0.7 A while the extra display is off; panel 3.3 V: 0.1 A or less. About 1.25 A with an uncapped backlight: the 1 A and 1.25 A panel loads of the bench steps are short bench readings above the normal limit | [D], [E] |
| P7, extra display | 0.23 A or less (the lower end of the U606 limit, 0.23–0.30 A), inside the 0.8 A total; the panel 5 V then stays at 0.4 A or less | [C]; [D, design decision log, 24 Dec 2026] |

No module current is measured. In rc.2 the card's own INA3221 measures each module's current on the bench and in the field. The ID record carries the values the Hub budgets with; they are filled in from the bench measurements (OPEN).

### Timing

Table: Control timing {#tab-timing}

| Item | Value | Source |
|---|---|---|
| RESET_N low | 1 ms or more: the module's minimum reset pulse | [D] ESP32-P4, [C] |
| BOOT_N | Held low while RESET_N is released, so that GPIO35 reads low at the module's start; hold it low 10 ms or more after the reset release (the chip needs 3 ms or more) | [D] firmware brief item 2.7 |
| M2 ready after slot power | 0.70–3.71 s | [C] |
| Ready on INT_N | the Hub first reads the card ID, then INT_N. Before the go, M1 pulls INT_N low only when both modules are up; the Hub reads INT_N twice, 4 s or more after the slot 5 V, and expects M1 within 10 s | [D] |
| Heavy load after any boot | only after the Hub's “go” message | [D] the Motherboard's slot standard |
| ID bus parts | readable as soon as the slot 3.3 V is up and the Hub opens the slot's ID branch | [D] |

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
| SLOT5V | Slot pins 2, 4, through the slot's soft-start switch on the Hub | Priority input of the mux U101, the divider R106/R107 |
| 3V3_SLOT | Slot pins 1, 17 | ID memory U501, monitor U504, temperature sensor U505 only |
| USB_VBUS → VBUS_F | USB-C J401, through 0.2 Ω and 47 µF | Second input of the mux U101 |
| 5V_OR (card 5 V) | Mux U101 output | Shunts R561, R562, hub LDO U403, brown-out watches, power LED, M2 enable delay |
| 5V_M1, 5V_M2 | 5V_OR through R561 / R562 (50 mΩ each) | Bucks U111, U141 and their input capacitors |
| VMOD1 | Buck U111 (TPS62825, 0.47 µH) | Module M1, the M1 gates, the slot-line pull-ups (including CE1), the infrared receiver, the extra-display pulls |
| VMOD2 | Buck U141 (TPS62825, 0.47 µH) | Module M2, the M2 gates, the input gate U507/U508 |
| HUB_3V3 | LDO U403 (TLV75733P) from 5V_OR | USB hub U402 |
| P7_IN | J601 from the Hub's P7 port | eFuse U601, its over-voltage divider, monitor channel 3 |
| PANEL_5V | U601 output | J602, the panel LDO U602, the extra-display switch U606 |
| PANEL_3V3 | LDO U602 (TLV75733P) | FPC pin 1, touch pull-ups |
| AUX_5V | U606 output | J605 pin 1 |

Both bucks run whenever the card 5 V is present; the M2 buck starts later through its RC delay (1 MΩ, 10 µF, with a diode that empties the capacitor when 5 V falls) [D]. On the screen build the M2 buck, supervisor and input gate run with no module [D].

### Power-up

1. The slot 5 V ramps through the Hub's load switch (soft start about 1.9 ms) [D].
2. U111 starts at once and makes VMOD1. M1 leaves reset 120–350 ms after VMOD1 is good [D].
3. U141 starts 0.59–3.36 s after power-up; M2 leaves reset 0.70–3.71 s after slot power [C].
4. Until the Hub sends “go”, the card draws at most 0.35 A from the slot [D]; the panel eFuse stays off (100 kΩ pull-down on its enable) and so does the extra-display switch (100 kΩ pull-down) [D].

**Reset network.** Each supervisor (U112, U142) drives its module's CHIP_PU push-pull through R115 or R145, now 47 kΩ (rc.1 had 10 kΩ, and its supply could sag into its own trip window with a reset held). With 47 kΩ the supervisor supply sags by about 69 mV and stays at 3.265 V or more [C]; CHIP_PU stays at 2.85 V or more even if the reset gate leaks its 10 µA maximum [C]. With the 10 nF on CHIP_PU the release has a 0.47 ms time constant, so CHIP_PU passes the 0.75 × VDD input-high level about 0.7 ms (at most about 1 ms) after the supervisor releases [C].

**USB-C.** With the USB-C cable plugged in and the slot off, the card runs from VBUS through the mux. The slot 5 V pins stay unpowered [D]. The pull-ups on the slot lines then sit at VMOD1: see @sec-limitations item 14.

### Protection {#sec-protect}

Table: Protections {#tab-prot}

| Threat | Protection | Source |
|---|---|---|
| Overload or short on the card 5 V | None on the card. The limit is the Hub's slot current limit: 0.85–1.17 A for S3 and S4 (Power Board port, slot standard §5.1); the Motherboard's slot switch U1402 has no current limit of its own | [D] |
| Short on a module rail | TPS62825 current limit with hiccup; inductor at its saturation rating in this fault | [D], [C] |
| Panel short or overload | TPS259470A active current limit 1.31–1.69 A, auto-retry. On Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the port also feeds the HALL Board 5 V and the front 5 V, so a screen overload can reach the port's limit; the port can switch off first and the HALL relays release [C from E] (@tab-char). There, short or overload J602 only as INC-P4-TP T4.12, with nothing connected to the HALL relay contacts. On Motherboard v1.0.0-rc.1 the card limit is below the P7 port's 1.91 A minimum, so the card limits before the port does | [C], [D] |
| P7 over-voltage | The Hub's P7 port cuts off at 5.64–5.86 V. Backup on the card: TPS259470A cut-off at 6.07–6.63 V rising; turns on again in current limit below 5.52–6.05 V (@sec-limitations item 29) | [C], [D] |
| Panel plug-in surge | soft start: inrush 0.13 A or less into 470 µF; any panel capacitance up to about 4.7 mF stays under the 1.31 A minimum limit | [C] |
| Extra-display short | TPS2553 limit 0.23–0.30 A, auto-retry; the main panel's eFuse never limits | [C] |
| J601 and J602 swapped (same 2-pin XH connector) | P7 feeds the panel net directly: the screen stays dark, U602 and U606 get supply before the go, and the eFuse's 1.31–1.69 A limit and its 6.07–6.63 V cut-off are by-passed: the card cannot switch it off. No damage expected: U601 blocks reverse current. Label the P7 lead “P7 IN, J601” | [D, TPS25947 §8.1] |
| Reversed screen lead on J602 | None on the card: check + and − at the panel plug with a meter before the first connection | [D, net list] |
| Reversed P7 lead on J601 | None on the card for U504: its inputs take no more than −0.3 V; the eFuse U601 withstands down to −15 V. Check + and − of the P7 lead with a meter before the first connection | [D, INA3221 §6.1; TPS25947] |
| Mirrored or shorted panel cable on the panel 3.3 V | TLV75733P fold-back limit and thermal shutdown | [D] |
| Back-feed into the slot | U101 blocks reverse current: blocking starts when its output is 42 mV (70 mV maximum) above the used input; leakage out of an input 0.001 µA at 25 °C and 0.15 µA at 105 °C, typical, no maximum given. Slot 3.3 V reaches only the ID bus parts; all slot-facing gates have power-off protection | [D]; [D, TPS2116 §6.5, §7.3.4] |
| Back-feed into an unpowered M2 | U507 and U508 on VMOD2 with power-off protection | [D] |
| Back-feed into an unpowered M1 from a powered extra display | 1 kΩ on RX and IO: 2.7 mA or less | [C] |
| USB plug-in ring | 0.2 Ω in series and 47 µF on VBUS (rc.1 simulation S3: 5.69 V or less); not re-run with the TPS2116 (OPEN) | [C] rc.1 |
| Slot 5 V dips | the brown-out watch forces a full 120–350 ms reset | [C] |
| Supply dips at the module | supervisors reset each module at 3.003–3.126 V | [D] |

## Thermal {#sec-thermal}

The card's heat comes mostly from the two modules and their bucks: about 2.7 W busy and 3.5 W at peak for the encoder [C rc.1], and about 3.5–3.8 W for the combined build [E]. The new parts add little: each 50 mΩ shunt 12.5 mW or less at 0.5 A [C]; the extra-display switch about 13 mW at 0.3 A (140 mΩ maximum) [C]. The heat path is the module ground pads and via fields into the ground planes, and the ground copper of the guide strips [D]. The TMP112 between the modules reports the board temperature to the Hub [D]; M2's die temperature comes from the ESP32-P4's own sensor through the firmware, only while M2 runs [D].

Table: Box thermal model and card heat checks {#tab-thermal}

| Item | Value | Source |
|---|---|---|
| Module shield, 35 °C room, fan on, at about 0.53 A per card (at 0.70 A) | loose card about 81 °C (93 °C); with the strip about 77 °C (87 °C); with the strip and the faster fan about 74 °C | [C, box heat calculation of 24 Dec 2026] |
| Module shield, combined build | OPEN until the bench: M2 runs near full load with the screen on | OPEN |
| Rating | ambient −40 to 85 °C next to the chip; no junction limit published; no module rating from Waveshare | [D], ESP32-P4 datasheet v0.7 |
| Target | 75 °C on the shield | [D, design decision log, 24 Dec 2026] |
| Lasting current per card (firmware rule, until the bench) | loose card 0.38 A (0.28 A in a busy Hub); with the strip 0.50 A (0.40 A); with the strip and the faster fan 0.56 A (0.46 A) | [D, design decision log, 24 Dec 2026], [C] |
| Condition for long heavy use | card pressed against its guide by the spring strip and pad; never the pad alone | [D, design decision log, 24 Dec 2026] |
| Rule | every part 10 K or more below its rating at a 35 °C room, fan on | [D] |

The box heat calculation of 24 Dec 2026 replaces the rc.1 figures; it is a few K uncertain, and no module current has been taken on the bench yet. The encoder at 16 streams (about 0.53 A [E]) is above the lasting limit of a loose card and of a card with the strip alone; it fits only with the strip and the faster fan, and not while the rest of the Hub is busy. The first bench run gives the real current. The pad and spring strip are a fixed part of the case design; the parts are not chosen yet (OPEN). The first cards have no thermal film and no heat sink; both stay in reserve. The bench heat test (INC-P4-TP) checks the module case; the ground pours lie on all six layers [C].

## Mechanical {#sec-mechanical}

![Top-view outline drawing of the P4 Card v1.0.0-rc.2 with the slot header, the two module sites and the main parts, drawn from the placement of 22 Dec 2026; the text description below the figure gives the dimensions](figures/INC-P4-DS_board_outline.svg)

Figure: Outline, module sites and main parts, drawn from the rc.2 placement export of 22 Dec 2026 (same part positions in the export of 24 Dec 2026; no copper shown); card coordinates in mm {#fig-outline}

**Text description.** The card is a plain 65.0 × 100.0 mm rectangle with no cut-outs and no mounting holes; the slot guides hold it. The origin is the front-bottom corner: x runs 0 to 65 mm from the front edge to the rear edge, y runs 0 to 100 mm from the bottom (slot) edge to the top edge. The slot header J501 sits on the bottom edge with pin 1 at the front end (x 8.37 mm). The two module sites are along the front, low: U201 centred at x 20.5, y 25.0 and U301 at x 20.5, y 56.0 (both 0.5 mm higher than in rc.1). The USB-C port J401 is on the top edge near the front (centre x 15.0). The FPC connector J603 is at the front edge near the top (x 3.3–9.0, y 84.1–99.7). The extra-display connector J605 is on the top edge at x 31.4–47.3, opening upwards. J601 and J602 sit at about y 80, J604 on the top edge at the rear (centre x 53.5). Strips 3 mm wide along the front and rear edges, up to 84 mm from the bottom edge, carry no parts.

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 65.0 × 100.0 mm, 1.6 mm thick | [D] placement export |
| Layers and use | 6 layers. Rules: fast nets on L1/L3; extra-display lines on L6, 3 × the line width away from the DSI and USB pairs, over solid ground; power tracks 0.4 mm or wider on L1/L6; L5 power islands. Stack-up and finish as rc.1 (JLC06161H-3313, 1 oz outer, 0.5 oz inner, ENIG) | [D] |
| Vias | rules: 0.20 mm drill / 0.45 mm pad for signals, 0.30 / 0.60 mm for power, drills set in mm; 2 or more vias at each power layer change (the slot 5 V feed keeps single vias). 1185 vias: 612 of 0.20 / 0.45 mm and 573 of 0.30 / 0.60 mm [C, drill files]. 59 of them sit in or touch pads (55 at part pads, 4 at test pads), so the filled-and-capped option (POFV) is required [C] | [D], [C] |
| Clearance | rules: 0.15 mm; copper to edge 0.30 mm. In the Gerber files: smallest gap between two nets 0.148 mm (between via rings); from a filled area to another net 0.25 mm; copper to the board edge at least 0.30 mm; via hole to other copper 0.272 mm; hole to hole 0.30 mm | [D] rules; [C, second check of the order files of 24 Dec 2026] |
| Connections | 164 nets, 762 connected pins: 0 open, 0 shorts | [C, check of the Gerber export of 24 Dec 2026] |
| Other holes | 40 header holes; 7 holes for the XH connectors; 4 plated USB-C shell slots; 2 non-plated Ø0.60 mm pegs | [D] placement export |
| Mounting holes | None | [D] |
| Guide strips | x 0–3 mm and x 62–65 mm, y 0–84 mm: no parts | [D] card rules |
| Tallest parts | XH connectors 7.0 mm (9.8 mm with the plug); header body 5.08 mm; J605 about 4.25 mm; module 3.3 mm; USB-C 3.26 mm. Rule: 12 mm or less | [D] |
| Header position | Pin 1 at x 8.37, y 4.04 mm; card bottom edge 8.5 mm above the main board top (the Motherboard's slot standard; the 9.4 mm of the rc.1 datasheet came from an older version) | [D] |
| Header to M1 land | 6.66 mm (rc.1: 6.16 mm); at U201 a flat stencil of the usual size does not lie flat (@sec-compat) | [C] |
| Ring around the modules | parts 5 mm or more from the module lands, except listed parts: C201–C203, C301–C303, U505 and C503 (3.0–4.2 mm), and the 11 extra-display resistors R611–R620, R623 (3.63 mm or more; cover them with polyimide tape when reworking M1 with hot air) | [C], [D] |
| Alignment dots for the modules | 1.0 mm copper, two per land on opposite corners, moved 0.5 mm up with the modules; one of U301's dots moved to (5.8, 43.0) to clear a track | [D] |
| Parts | All on the top side; nothing on the bottom | [D] |
| Extra-display lead | GH plug and lead leave over the top edge at x 31–47; the enclosure check of that space is OPEN | [D] |
| Mass | OPEN: weigh the first card | – |
| 3D model | STEP file exported on 24 Dec 2026; the public package is OPEN: release step | [C] |

## Firmware interface {#sec-firmware}

The card firmware is not yet written for rc.2. This section lists what the hardware gives the firmware and the rules the design sets for it.

Table: Module GPIO use (pads in @tab-modpads) {#tab-gpio}

| GPIO | Function | M1 | M2 |
|---|---|---|---|
| 2, 3, 4 | TDM A BCLK, WS, data in (I2S/TDM slave) | yes | yes |
| 5, 6, 7 | TDM B BCLK, WS, data in (I2S/TDM slave) | yes | yes |
| 8, 9, 10, 11 | SPI slave: SCLK, MOSI, MISO, CS (CE0 on M1, CE1 on M2) | yes | yes |
| 12 | AUX_PWR_EN: 1 = extra-display 5 V on | yes | – |
| 13 | AUX_FLT_N: 0 = extra-display switch in current limit | yes | – |
| 20, 21 | Extra-display UART TX, RX (any UART through the GPIO matrix) | yes | – |
| 22, 23 | Touch I²C master (GT9271 at 0x14 or 0x5D; backlight at 0x45, register 0x86) | yes | – |
| 24, 25 | USB-Serial-JTAG (hub port 1 or 2) | yes | yes |
| 26 | Infrared receiver input (RMT) | yes | – |
| 27 | PNL_EN: 1 = panel 5 V on | yes | – |
| 28 | PNL_FLT_N: 0 = panel eFuse in fault | yes | – |
| 29 | M2 drives, M1 reads: “M2 up” (R206, 1 kΩ) | yes | yes |
| 30, 31 | Spare links to the other module (0 Ω not fitted) | yes | yes |
| 32 | Module LED: 1 = on | yes | yes |
| 33 | INT_N driver: 1 = pull INT_N low (Q502 on M1, Q503 on M2) | yes | yes |
| 34, 35 | Straps (34 low; 35 high for SPI boot, low for the ROM loader) | yes | yes |
| 37, 38 | UART0 TX, RX to the slot through the recovery mux | yes | yes |
| 49, 50, 51 | Extra-display SPI SCLK, MOSI, CS | yes | – |
| 52, 53 | Extra-display DC, RST | yes | – |
| 54 | Extra-display IO: BUSY (e-paper) or backlight | yes | – |
| DSI | 2-lane MIPI DSI to the panel | yes | – |

**ID record** (AT24CS02 at 0x50, written once per card on the bench with JP501 bridged; format version 1 of the Motherboard's slot standard with the rc.2 additions, accepted as an addition to the Motherboard's slot standard; the parser and registry entries are integ's step, OPEN) [D]:

Table: ID record fields that are new or changed for rc.2 {#tab-idrec}

| Offset | Field | rc.2 value |
|---|---|---|
| 0x04 | format version | 1 (unchanged) |
| 0x06 | card type | encoder or screen as rc.1; combined build 0x0006 |
| 0x1C, 0x3E | 5 V peak and busy current | from the bench (combined estimate 0.7–0.75 A peak or more [E]) |
| 0x30 | I²C addresses | 0x43, 0x4B, then 0 |
| 0x38 | bus flags | bit 1 INT_N used, bit 2 AUX1 used, bit 3 card monitors present |
| 0x42, 0x44 | aux 5 V (P7) peak and busy current | from the bench; backlight cap 0.4 A until T4.1 passes |
| 0x4B | current from the slot 3.3 V | 2 mA |
| 0x4D | monitor kind | 1 (INA3221) |
| 0x4E | number of TMP112 sensors | 1 |
| 0x4F–0x51 | channel use | 1 (M1 5 V input), 2 (M2 5 V input), 3 (P7 input) |
| 0x52–0x57 | shunt per channel, 0.01 mΩ units | 5000, 5000, 0 (0 = voltage-only channel) |
| 0x58 | pre-release number | 2 |
| 0x59–0x7B | text body | 35 bytes (was 47 at 0x4D) |
| 0x7C | CRC-32 | over the record |

**Rules for the card firmware** [D unless marked]:

1. Check the chip revision at every start: v3.1 or later, running at 400 MHz.
2. After every boot, wait for the Hub's “go” message before starting heavy loads: encoding, PNL_EN, AUX_PWR_EN. Before the go the card may draw 0.35 A from the slot and 0.05 A from P7.
3. Cap the panel backlight at 0.4 A (interim, supervisor) until bench test T4.1 passes in the Hub. The rule for the sum: total at J601 (panel 5 V, panel 3.3 V and extra display) at most 0.8 A in normal use [D, design decision log, 24 Dec 2026]. So after T4.1 the panel 5 V may take up to 0.7 A while the extra display is off; while it is on, the panel 5 V stays at 0.4 A or less and the extra display at 0.23 A or less. **This is a firmware budget rule: nothing measures the P7 current, so the firmware keeps the sum by limiting the backlight level and the extra display. The only hardware limit for the sum is U601, 1.31–1.69 A [C].** The current per backlight step comes from bench step T4.6 (OPEN until then).
4. Turn the extra display's power on only after the bench has shown J602 at 4.75 V or more with the extra-display load (INC-P4-TP T12.14, a 0.23 A load); the shared P7 path drops up to about 90 mV more at 0.3 A, the upper end of the U606 limit [E].
5. INT_N rule (integ; the owner decides): INT_N low means “a module needs the Hub”; the Hub then reads both SPI statuses (CE0 M1, CE1 M2). Before the go, only M1 drives INT_N, and only when both modules are up (M2 “up” on GPIO29). M2 never drives Q503 before its own go. M1 releases INT_N when the go reaches it. After the go an event is a level held until the Hub has read the status. A module that reboots while running holds INT_N low again until its next go (M1 does it for M2 when it sees M2 restart on GPIO29).
6. UART0 on GPIO37/38 carries the ROM boot messages. On the screen build the link to the Hub uses UART1 mapped onto GPIO37/38 after boot; the application console goes to USB-Serial-JTAG.
7. The card has no DTR/RTS auto-reset circuit [D]; reset and download mode come from the buttons or the slot's RESET_N and BOOT_N.
8. Encoder: both modules receive TDM A and B as slaves (six inputs each); M1 can split the 16 streams 8/8, 9/7 or 16/0. Combined build: M2 takes all 16. A “start at frame N” command over the link, then counting WS, aligns them.
9. Screen: the panel has no touch interrupt or reset pin, so touch is polled.
10. Screen: drive the touch I²C on GPIO22 and GPIO23 open-drain only, with the internal pull-ups off, and set the pins up only after PNL_EN has switched the panel on. The pull-ups R604 and R605 (2.2 kΩ) go to the panel 3.3 V; the touch chip's absolute maximum is 3.47 V, while VMOD1 can reach 3.489 V [D].
11. Extra display: keep AUX_RST low and AUX_CS high until the display is powered and set up; read AUX_FLT_N (0 = U606 in current limit). Drivers per screen type come later.
12. The card monitors (INA3221, TMP112) sit on the slot ID bus, not on module pins: only the Hub reads them. Their alert outputs are not used.
13. Heat rule for the Hub: keep the lasting current per card within @tab-thermal. Card current = INA3221 channels 1 + 2 + about 0.03 A [E]; short peaks are allowed. Warm card (TMP112): first a faster fan, then less load. Averaging time and TMP112 limits: OPEN.

**Rule for the Hub** [D]: both steps apply: first the card ID, then for this card the ready line INT_N. The motherboard's slot code turns the slot's signal lines on from INT_N (two equal readings, 4 s or more after the slot 5 V, M1 within 10 s); once the slot is on it ignores INT_N, and the rest of the INT_N rule is Hub software. **The Hub keeps the 4 s rule** (drivers off for at least 4 s after the slot 5 V is good) for every card, because it also meets rc.1 cards, which need it and have no INT_N. An rc.2 card on its own would not need it, because U507 and U508 protect M2. The proposal to key the INT_N step on record bus-flag bit 1 instead of a record version is with integ (OPEN).

## Compliance and environment {#sec-compliance}

- Lead-free assembly at JLCPCB. Every reflowed part is rated for a 260 °C peak or is on the order-day list (@sec-limitations item 12).
- **No radio.** The ESP32-P4 module has no Wi-Fi or Bluetooth part [D], so the card needs no radio approval of its own.
- **EMC, ESD and safety: OPEN.** These tests are done on the complete box; the extra-display lead is a new cable entry. A near-field scan and an ESD test of the cable entries are in INC-P4-TP.
- The card works on safety extra-low voltage only (5 V).

## Known limitations {#sec-limitations}

1. **Release candidate v1.0.0-rc.2; revision 2.2 (Preliminary).** Every value is [C], [E], [D] or [T]. The board maker's impedance value for the pairs is OPEN.
2. **Firmware not yet written for rc.2.** The rules in @sec-firmware must be in place before the first “go”; the extra-display drivers come later.
3. **Module current not measured.** For the combined build the margin to 0.85 A is only about 0.10–0.15 A, or less, because M2 runs near full load at 16 streams (bench kit: about 85 % load, current not measured) [E]. The card's INA3221 measures it on the bench.
4. **Module temperature rating** is not stated by Waveshare; the chip is rated to 85 °C in the air next to it [D].
5. **Heat.** A card that sits loose in its guide goes above the 75 °C target at usual load, and in heavy use the space under the shield can go above the chip's 85 °C rating [C]. Long heavy use needs three things: the card pressed against its guide by the spring strip and pad (never the pad alone), the faster fan, and the current rule. **X5R capacitors in heavy use:** C114, C115, C144 and C145 (85 °C types) reach about 75 °C at usual load and about 85 °C, their rating, in heavy use on a loose card; with the strip about 71 °C and 80 °C [C]. The ID memory (85 °C case limit) reaches about 80 °C in heavy use on a loose card [C]. Screen and 16 streams on one card stay OPEN until the bench.
6. **TDM at 12.288 MHz is not usable yet.** It exceeds the ESP32-P4's estimated slave-clock limit (about 7.8 MHz, about 10 MHz on revision 3 [E]); the first release runs at 6.144 MHz.
7. **SPI link not proven.** The module's SPI-slave delay and maximum clock are not in the sources used; 16 MHz is a bench question. M2's input gate adds 1–5 ns [E]; the routed lengths are in this datasheet; the timing table for the Hub is OPEN: it needs the module's slave timing from the bench.
8. **Backlight cap 0.4 A (interim).** The P7 path is about 430–480 mΩ, so the backlight starts capped at 0.4 A until T4.1 passes in the Hub [C], [E]. The current per backlight step comes from bench step T4.6 (OPEN). J602 sits 16 mm from U601, so the “15 mm or less” aim for the panel 5 V cannot be met; the supervisor accepted this as an exception [D].
9. **6 V parts in a slot fault.** The bucks and LDOs reach 95–99 % of their 6.0 V absolute maximum at the 5.70–5.96 V fault values [C]; accepted under the project's waiver for all cards. The power mux U101 (6 V absolute maximum, 5.5 V recommended [D]) is the same accepted case: the 5.96 V slot fault is 99 % of its rating [C].
10. **Buck inductor in a hard short** reaches its saturation rating (99 %) [C]; normal running uses 25 %.
11. **FPC cable direction.** The card's J603 pin 1 must reach panel pin 1; this depends on the cable type and is checked on the bench (OPEN).
12. **Reflow ratings.** The 2N7002 (Q501–Q503) has no published 260 °C rating and stays on the order-day list, as do the rc.1 parts without one (CH334F, crystal, tact switches, 1N4148W, FPC connector) [D]. J605 (HCTL) is rated 250–260 °C peak, 20 s, and passed a 255 ± 5 °C, 20 s soldering-heat test; the supervisor accepted it as meeting the card rule [D]. All other new parts are rated 260 °C [D].
13. **RESET_N, BOOT_N and AUX1 have no series resistor**; they drive only gate inputs with power-off protection, and AUX1 also a transistor gate [D].
14. **Slot-line pull-ups.** RESET_N, BOOT_N and AUX1 (10 kΩ), the UART input, CE0 and CE1 (100 kΩ) are pulled up to VMOD1 [D]. If the card runs from USB-C while it sits in a switched-off Hub, these pull-ups meet the motherboard's slot parts on the same lines; use USB-C only on the bench, with the card out of the Hub.
15. **USB attach capacitance.** On USB plug-in the host sees about 25 µF plus the 47 µF damping capacitor, above USB 2.0's 10 µF attach limit [E]. The port is for bench use only.
16. **No ESD parts on the DSI pairs**; the ESD test of the screen cable is a bench item [D].
17. **Silkscreen text height.** The card rules ask for 1.0 mm text; rc.2 prints 0.85 mm (128 labels) and 0.75 mm (29 labels), and hides 79 labels that have no clear spot (PDF map). Waived until the rc.1 boards' legibility is judged [D].
18. **Test-pad additions.** Only TP16 (PNL_OVLO) was added; pads for HUB_3V3, PANEL_3V3, 5V_OR and VBUS_F were not, and TP2 stays at (35.3, 16.0) [C].
19. **Extra display.** J605 pin 1 carries 5 V; the signals are 3.3 V logic only (5 V logic screens need a level shifter in the lead). Never connect a display whose supply pin wants 3.3 V. Load at most 0.23 A [C]. It shares the P7 path with the main panel (up to about 90 mV more drop at 0.3 A [E]); the place for the screen in the box and the room for the plug above the card are OPEN.
20. **Ring exceptions near M1.** Eleven 0402 extra-display resistors sit 3.63 mm or more from the M1 land (rule 5 mm). Cover them with polyimide tape when reworking M1 with hot air [D].
21. **Power mux switch-over level.** The slot 5 V has priority while it is above 3.71–4.35 V (4.03 V nominal; 3.65–4.42 V with 1 % resistors) [D, TPS2116 §6.5; C]; below that the USB 5 V feeds the card. Bench step T12.3 checks this value. The TPS2116's JLC Basic status is OPEN.
22. **Monitor channel 3 is voltage only.** Nothing measures the P7 current. On the Motherboard, R309 (10 mΩ) in the screen lead is only a place to measure the screen current by hand; the HALL Board and front-board current do not pass through it [D]. The 0.8 A at J601 is a firmware budget rule (@sec-firmware rule 3).
23. **ID record additions** need integ's parser and registry entries before the Hub uses them (OPEN).
24. **VMOD in power-save mode above the motherboard's module-rail window** (3.334–3.489 V against 3.33–3.47 V) [C]; as rc.1, accepted on the ESP32-P4's 3.0–3.6 V rating. Lowering the set-point (NEXT_REV item 27) is on HOLD.
25. **UART RX gate during reset** follows the module selection only (NEXT_REV item 28, on HOLD); harmless while the module keeps its GPIO36 pull-up.
26. **eFuse fault timer.** U601's ITIMER pin is left open (shortest blanking); the bench decides whether the panel's start needs more (OPEN).
27. **Slot 5 V path.** From J501 to U101 it is one 0.5 mm track with single 0.20 mm vias, about 90 mΩ [C, second check of the order files of 24 Dec 2026]. Accepted for rc.2; the drop is measured on the bench, and the path gets wider in the next version.
28. **Phantom holes.** The EasyEDA footprints of J401 and U601 carry hole fields that must not be drilled [D]; the drill files of 24 Dec 2026 have no hole at those 8 spots [C].
29. **Panel over-voltage protection is the Hub's.** The P7 port's cut-off (5.64–5.86 V) protects the panel, U602 and U606. The card's eFuse cut-off (6.07–6.63 V) is a backup and releases at 5.52–6.05 V, so the panel always comes back at a normal P7 [C]. Above 6.0 V U602 is over its rating, so P7 is never raised to the backup trip; the trip and the release are checked by driving the OVLO pin at a normal P7 (INC-P4-TP T12.7b) [D, design decision log, 22 Dec 2026]. T12.7a ramps P7 only from 5.0 V to 5.5 V and back, never higher; no trip test with P7 above 5.5 V [D].
30. **Slow edges.** The edges on RESET_N, BOOT_N and NSEL1 (AUX1 inverted by Q501) are slower than the gate datasheet asks; accepted, the bench check is one clean reset [D].

### Repair notes

- Do not remove R102, R103 or C103: they damp the USB plug-in ring (simulated peak 7.45 V without them, 5.69 V with them) [C].
- The USB hub U402 runs from 3.3 V on purpose: its V5 pin is rated 5.5 V absolute maximum, and the card 5 V (5V_OR) can peak at 5.96 V in a Hub converter fault [D].
- U606 is a second current limiter for J605 because the eFuse type of U601 cannot be set below 0.5 A [D, schematic sheet 06].
- U601 pin 3 (AUXOFF) stays open on purpose; for pin 10 (ITIMER) see item 26 above [D].
- Never join P7 and the slot 5 V: the Motherboard's slot switch blocks reverse current only while it is off [D, schematic sheet 06].
- R115 and R145 are 47 kΩ (LCSC C25792); the rework value is 47 kΩ, never 100 kΩ: with the reset gate's leakage (SN74LVC1G125, ±10 µA) CHIP_PU would fall to 2.32 V with 100 kΩ, below the 2.50 V the ESP32-P4 needs; with 47 kΩ it stays at 2.85 V [D], [C].

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Abbreviation | Meaning |
|---|---|
| AI | artificial intelligence |
| BCLK | bit clock of a TDM bus |
| BOM | bill of materials |
| BUSY | the “still updating” output of an e-paper panel |
| CC | configuration channel (USB-C) |
| CE0, CE1 | the two chip selects of the slot SPI bus |
| CdVdt | the eFuse's soft-start capacitor |
| CHIP_PU | the module's enable (reset) pin |
| CPL | component placement list (pick-and-place file) |
| CS | chip select of an SPI bus |
| DC | data/command line of an SPI display |
| DNP | do not place: a footprint left empty |
| DOUT, DIN | data out of, or into, the Hub on a TDM bus |
| DSI | MIPI display serial interface |
| DTR, RTS | the modem control lines of a serial adapter, often used for auto-reset |
| eFuse | an electronic fuse: a switch with current limit and over-voltage cut-off |
| EMC | electromagnetic compatibility |
| ENIG | electroless nickel immersion gold |
| ESD | electrostatic discharge |
| FPC, FFC | flexible printed circuit connector; flat flexible cable |
| GH | a 1.25 mm-pitch latching wire-to-board connector series (JST GH and compatibles) |
| GND | ground |
| GPIO | general-purpose input/output pin |
| Hi-Z | high impedance: a driver that is switched off and does not drive its line |
| HMI | human-machine interface; here a smart serial screen with its own memory |
| I2S | inter-IC sound, a serial audio bus; TDM is its multi-channel form |
| I²C | inter-integrated circuit, a two-wire control bus |
| ID | identification |
| ILIM, RILM | current limit; the resistor that sets it |
| Ioff | power-off protection of a logic gate: no current path when unpowered |
| ITIMER | the eFuse's fault-timer pin |
| LCSC | the parts distributor that supplies JLCPCB |
| LDO | low-dropout linear regulator |
| LED | light-emitting diode |
| MIPI | the industry alliance that defines the DSI display link |
| MISO, MOSI | SPI data from and to the Hub's main processor |
| MSL | moisture sensitivity level |
| OPEN | a value or question not settled by the sources; listed for a later check |
| Opus | an open audio compression format |
| OVLO | over-voltage lockout (cut-off) |
| P7 | the Hub Power Board port that feeds the screen panel |
| PC | personal computer |
| PCB | printed circuit board |
| PDF | portable document format |
| PR1 | the priority input of the TPS2116 power mux |
| PSRAM | pseudo-static RAM, extra working memory in the chip package |
| RC | resistor-capacitor (delay network) |
| RF | radio frequency |
| RMT | the ESP32's remote-control (infrared) peripheral |
| ROM loader | the chip's own program in its read-only memory that receives new firmware |
| RX, TX | receive, transmit |
| SCLK | SPI clock |
| SDA, SCL | data and clock lines of I²C |
| SMD | surface-mount device |
| SPI | serial peripheral interface |
| strap | a pin read at reset that sets how the chip starts |
| TDM | time-division multiplexing (audio bus) |
| TI | Texas Instruments, the maker of several parts on the card |
| TSOP | a family of infrared receiver modules |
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

- INC-P4-PB r2.2: product brief.
- INC-P4-AR r2.2: the checks and calculations behind these numbers.
- INC-P4-TP r2.2: bring-up stages, bench tests and limits.
- INC-P4-BG r2.2: order files, JLCPCB options, module fitting, checks on arrival.
- INC-P4-DS r1.7: the datasheet of P4 Card v1.0.0-rc.1, for the parts and circuits rc.2 keeps unchanged.
- Waveshare: ESP32-P4-Core schematic and dimension drawing. Espressif: *ESP32-P4 Series Datasheet*.
- Texas Instruments datasheets: TPS62825, TPS3839, TPS3700, TPS2116, TPS259470A, TPS2553, INA3221, TMP112, SN74LVC244A, SN74LVC1G125, SN74LVC1G32, TLV757P, TPD4E05U06. WCH: CH334. Microchip: AT24CS02. Vishay: WSLP. HCTL: HC-GH-10PWT.

## Annex A: Value sources {-}

The files below are the design repository's internal records; they are not part of the public release.

Table: Sources used in this datasheet (paths relative to the card folder of the design repository) {#tab-sources}

| Source | What | File |
|---|---|---|
| rc.2 change list | Builds, INT_N, card monitors, panel eFuse, musts and other items, reflow check | `RC2_CHANGE_LIST_DRAFT2_2026-12-21.md` |
| Extra display | J605, U604–U606, pin choice, supervisor conditions, J605 part decision | `RC2_AUX_DISPLAY_PROPOSAL_2026-12-21.md` |
| ID record | rc.2 additions and values | `RC2_ID_RECORD_CHANGE_DRAFT_2026-12-21.md` |
| Layout plan | Update result, rules, J605 land pattern, placement, silk, brand text | `RC2_LAYOUT_PLAN_2026-12-22.md` |
| Routing plan | Routing rules and steps, supervisor rulings, R3 checklist | `RC2_ROUTING_PLAN_2026-12-22.md` |
| Floor plan | Block positions, ring exceptions, supervisor review | `layout/rc2/FLOOR_PLAN_v1.md` |
| Netlist and BOM | Frozen export of 22 Dec 2026 (after the J605 swap and the placement tweaks): 236 parts, 164 nets, 762 pins; BOM 61 lines, 228 parts, 54 part codes (27 JLCPCB Extended); after the over-voltage divider change (R608–R610 to values already on the BOM): 59 lines, 228 parts, 52 part codes | `rc2_work/exports_20261222/snap_tweak1_netlist.txt`, `P4_rc2_BOM_raw.csv` |
| Counts and maps by script | Parts, nets, pins, J501/J605 maps, module pad use, the recalculated values | `docs_oshwlab_rc2/data/INC-P4-AR_r2_calc.py` and its results file |
| Placement export | Outline, drill and part positions for @fig-outline (snapshot reopen2 named in the routing plan) | `layout/rc2/snap/gerber_reopen2.zip`, `snap_reopen2_parts.json` |
| Board export | Order files of 24 Dec 2026 and their two checks: nets, gaps, holes, pair widths and lengths, copper resistance | `reviews_inspector/P4_rc2_EXPORT_20261224-0628.md`, `P4_rc2_EXPORT3_20261224-1351.md` |
| Next revision | Items carried into rc.2 and those on hold | `NEXT_REV.md` |
| Sheet review (AI-assisted) | Schematic sheets against the rc.2 documents, with the Motherboard v1.0.0-rc.2 net list, slot standard v0.8.3 and the TPS2116, TPS25947, TPS2553, TLV757P and SN74LVC1G125 datasheets | review table (kept outside the card folder) |
| Firmware brief | BOOT_N hold time (item 2.7) | `FIRMWARE_BRIEF.md` |
| Names | Official name and document codes | `box/NAMING_NOTICE_2026-12-15.md` |
| rc.1 datasheet | Unchanged parts and circuits | `docs_oshwlab/src/INC-P4-DS.md` (r1.7) |

## Annex B: Typical characteristics {-}

None. No bench measurements of this card exist yet; INC-P4-TP lists the bench tests.

## Colophon {-}

- **Document**: INC-P4-DS revision 2.2, Preliminary.
- **Source**: `src/INC-P4-DS.md`, made into this PDF with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC. The outline figure is drawn by `src/INC-P4-DS_make_outline_svg_rc2.py` (a copy of the rc.1 script) from the rc.2 placement export.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.2 - Datasheet* (INC-P4-DS, revision 2.2). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.

**Values:** No measurements of this card exist yet.
