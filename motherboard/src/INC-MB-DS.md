---
doc_id: INC-MB-DS
title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Datasheet"
subtitle: "Connectors, card slots, power, interfaces and mechanical data of the Inclusia Hub Motherboard v1.0.0-rc.1"
doc_type: Board datasheet
board: "Motherboard"
board_version: "v1.0.0-rc.1"
applies_to: "Motherboard v1.0.0-rc.1 (design state SL8D, import package SL8D_R6, imported into the original project 19 Dec 2026)"
revision: "1.4"
status: Preliminary
date: 2026-12-19
lang: en-GB
language_name: English
authors: ["Motherboard documentation session (AI-assisted, Claude Opus 5.5)"]
reviewers: ["Hardware inspector session (AI-assisted design-file checks of 17–18 Dec 2026, quoted here)"]
approver: "Kyriakos Liarakos (approved 2026-12-19)"
owner: "EcoFrames non-profit organisation (Greece)"
licence: CC BY-SA 4.0
licence_short: CC BY-SA 4.0
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Motherboard v1.0.0-rc.1”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  The Motherboard is the main board of the Inclusia Hub. It carries the ESP32-P4 processor module, seven card slots in
  the Raspberry Pi 40-pin order, a 3-port Ethernet switch, a USB-C service port with a USB hub, a microSD slot, the
  front-panel and fan connectors, an I²C control tree with current and temperature monitors, and the link to the HALL
  Board. Power comes from the Power Board through one 40-pin header. This is a pre-production design: every number
  here is calculated, estimated or taken from a datasheet or a design file. Nothing is measured yet.
keywords: [datasheet, Motherboard, ESP32-P4, card slots, TDM, Ethernet, USB-C, I2C, open hardware, accessibility, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-19, status: Preliminary, change: "First issue", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-19, status: Preliminary, change: "Default jumper fitting (S1, S2 fitted; S4, S6 open); mounting-hole names as labels, position binding; order notes of 19 Dec 01:21; related documents updated", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-19, status: Preliminary, change: "Design state SL8D (package SL8D_R6): slot switches TPS22953DQCR, six 74LVC1G125 open-drain buffers, C901 2 kV, F802 0.35 A, J801 part; evidence sources moved to SL8D; order files from the export after the import into the original project", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-19, status: Preliminary, change: "Release set of 19 Dec 2026: related revisions updated; no technical change", by: Motherboard documentation session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-19, status: Preliminary, change: "Release revision: public source location set (OSHWLab project of the Inclusia Hub, board Motherboard v1.0.0-rc.1); approved for publication by the project lead on 2026-12-19; impedance control shown as not ordered for this build (decision of 19 Dec 2026; inspector quick view added as MB-CHK-012)", by: Motherboard documentation session, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.2"}
  - {id: INC-MB-PB, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Product Brief", rev: "1.4"}
  - {id: INC-MB-BG, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
  - {id: INC-MB-TP, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.4"}
  - {id: INC-MB-AR, title: "Inclusia Hub Motherboard v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.4"}
  - {id: INC-HALL-DS, title: "Inclusia Hub HALL Board v1.0.0-rc.1 - Datasheet (mates with J610)", rev: "1.9"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

> [!IMPORTANT] **Status: release candidate v1.0.0-rc.1; under development; no measured values.** Values carry a source marker: [C] calculated, [E] estimated or simulated, [D] from a part datasheet or design file, [T] target. There are no [M] measured values yet. Most markers name an evidence ID (for example MB-NET-001); Annex A lists them. OPEN marks a point where the sources disagree or nothing settles it yet.

### Description

The Inclusia Hub is an open-source box for cinemas. It lets each person in the audience choose their own sound, audio description, subtitles or language on their own smartphone, earbuds or hearing aids. The Motherboard is the main board of the box. It lies at the bottom of the enclosure; the Power Board plugs into its east edge, the cards stand in its seven slots, and the HALL Board sits 11.04 mm above its rear part.

It has four jobs:

1. **Processing.** It carries the ESP32-P4 processor module U201 (Waveshare ESP32-P4-Core-32MB), with its reset and boot buttons, supervisors and console.
2. **Card slots.** Seven 40-pin sockets in the Raspberry Pi pin order (S1–S7). Each slot has its own switched 5 V with a current reading, its own 3.3 V regulator and its own I/O expander. Slots S1, S2, S4 and S6 can also give 12 V through a jumper. A card's signal lines pass through buffers that stay off until the processor has read the card's ID memory. Which buses reach each slot is set per slot (@tab-slotcap).
3. **Interfaces.** A 3-port 10/100 Ethernet switch (RJ45 at the rear, one port to the card in slot S7, one to the processor), a USB-C service port with a USB 2.0 hub, a microSD slot, a front-panel header, a fan header, an I²C sensor plug and the HALL Board link.
4. **Monitoring.** Six INA3221 monitors read the slot currents and the main rails, three TMP112 sensors and the EMC2101 fan controller read temperatures, all over an I²C tree with two multiplexers.

> [!NOTE] **No photograph of the board in this document.** The 3D model is published with these documents (3d/), and the front page of the schematic shows a top view drawn from the manufacturing files. This document shows the outline drawing (@fig-outline) and the block diagram (@fig-block).

### Features

- Processor module ESP32-P4-Core-32MB on 76 castellated lands, fitted by hand after assembly [D, MB-PKG-001].
- Processor rail VMOD about 3.39 V and logic rail V3V3 about 3.33 V, each from a TPS62825 step-down converter fed by the Power Board's port P1 [C, MB-NET-001, MB-DS-001].
- Seven card slots, 2 × 20 sockets, 2.54 mm, slot pitch 17.6 mm [D, MB-STD-001]. Per slot: TPS22953 5 V load switch from its own Power Board port, 3.3 V from an XC6206 regulator (S1, S2, S3, S5, S7) or a TPS62825 converter (S4, S6), TCA9555 or TCA9535 expander, 74LVC244 buffers held off by CARD_DIS [D, MB-NET-001].
- 12 V on slot pin 15 through an AON6407 switch and a 2-pin jumper on S1, S2, S4 and S6 [D, MB-NET-001].
- Three TDM audio buses (A, B, C), three UARTs to the slots, one SPI bus to S4 and S6, a 400 kHz sync line from the Power Board to S1, S4 and S6 [D, MB-NET-001].
- KSZ8863RLL 3-port 10/100 Ethernet switch: RJ45 with magnetics at the rear (port 1), magnetics T501 and a 6-pin header for the slot S7 card (port 2), RMII to the processor (port 3) [D, MB-NET-001].
- USB-C service port (USB 2.0 data only), powered from the cable: CH334F hub to the processor's high-speed USB, its USB serial/JTAG port and a CH342F console bridge [D, MB-NET-001].
- microSD push-push socket with a switched 3.3 V supply [D, MB-NET-001].
- I²C control tree: two TCA9548A multiplexers, nine I/O expanders, six INA3221 monitors, three TMP112 sensors, one EMC2101 fan controller; I²C sensor plug with a 0.2 A current-limited supply [D, MB-NET-001].
- 185.2 × 125.3 mm, 8 copper layers, 1.6 mm, ENIG, filled and capped vias; 652 parts, 629 of them placed by JLCPCB on the top side only; open hardware under CERN-OHL-S-2.0 [D, MB-PKG-001, MB-BOM-001].

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | Connector | What it does |
|---|---|---|
| Card slots S1–S7 | J1101–J1701 | Hold the audio, radio, screen and encoder cards; the default plan is Audio IN (S1), Audio OUT (S2), screen card (S3), encoder card (S4), radio cards (S5, S7) [D, MB-FWN-001] |
| TDM audio buses | slot pins | Carry many audio channels between the cards, so one soundtrack reaches many listeners |
| Ethernet | J501, J502 | Venue network for set-up and control; the card in slot S7 gets its own switch port |
| USB-C service port | J403 | A laptop reaches the processor's console, USB and serial/JTAG port for set-up and firmware updates |
| microSD | J702 | Storage for the processor |
| Front panel | J801 | Buttons, rotary knob, talk button and lights of the box front |
| HALL Board link | J610 | Hall lights (DMX), projector (RS-232), contact inputs and relays, through the HALL Board |
| Fan and sensors | J703, J301 | Keep the box cool; optional extra I²C sensors |

### Block diagram

![Block diagram of the Motherboard in two bands: power, processor and interfaces at the top, the seven card slots below; the text version below the figure gives the same content](figures/block_diagram.svg)

Figure: Block diagram of the Motherboard {#fig-block}

**Text version of @fig-block.**

- The Power Board feeds the Motherboard through J101: eight 5 V ports (P1–P8) and one 12 V port (P9), plus the main I²C bus, a shared interrupt and the 400 kHz sync line.
- Port P1 feeds the two step-down converters U101 (VMOD, processor rail) and U102 (V3V3, logic rail).
- The processor module U201 drives the three TDM buses, the UARTs, the SPI bus, the main I²C bus and a second I²C bus (named I3C bus in the design files) to the two multiplexers.
- The Ethernet switch U501 links the processor (RMII), the RJ45 socket J501 and, through T501, the header J502 for the slot S7 card.
- The USB-C port J403 feeds the hub U408, which reaches the processor's high-speed USB, its USB serial/JTAG port (through the switch U412) and the console bridge U406.
- The I²C tree reaches 9 I/O expanders, 6 current monitors, 3 temperature sensors, the fan controller U315 and the sensor plug J301.
- Each slot has its own 5 V switch, 3.3 V regulator, expander and buffers; 12 V reaches slots S1, S2, S4 and S6 through jumpers.

### Compatibility

Table: What this datasheet revision fits {#tab-compat}

| Item | Value |
|---|---|
| Board version | v1.0.0-rc.1 (bottom silkscreen “INCLUSIA HUB MOTHERBOARD v1.0.0-rc.1”) |
| Design files | Design state SL8D, import package SL8D_R6, imported into the original project on 19 Dec 2026. This datasheet was written from the order files exported after the import (Gerber SHA-256 starts `ac730d2d`, BOM `a1319df2`, CPL `a2cc51cb`). The order files are exported again after the import into the design project; their checksums are in INC-MB-BG |
| Power Board | J101, 40-pin right-angle header; port map in @tab-j101 |
| HALL Board | J610 mates with the HALL Board's J611; pin map in @tab-j610 and INC-HALL-DS. J610 and the four HALL standoff holes are frozen for the HALL Board [D, MB-DEC-001] |
| Cards | Slot standard v0.8.1, with the per-slot differences of this board in @tab-slotcap. The standard says all seven slots are the same; this board does not (OPEN, see @sec-limitations) |
| Firmware | Firmware notes for SL8B r4 (MB-FWN-001): I²C map, start-up order, slot rules; summary in @sec-firmware. The SL8D part changes keep the same logic and pin functions, so the notes stand [D, MB-PKG-001] |

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (pin numbers and nets from the netlist of the export, MB-NET-001; positions from the CPL) {#tab-conn}

| Ref | Part (LCSC) | Position (x, y) | Use |
|---|---|---|---|
| J101 | 2 × 20 right-angle male header, 2.54 mm, B-2100R40P-B110 (C124369) | east edge, pins y 9.87–57.63 | Power Board (@tab-j101) |
| J102 | JST XH 2-pin, B2B-XH-A (C158012) | (151.9, 17.3) | Screen 5 V lead: 1 P7_SCR (port P7), 2 GND |
| J301 | JST SH 4-pin, BM04B-SRSS-TB (C160390) | (49.4, 88.65) | I²C sensor plug (Qwiic-type): 1 GND, 2 QWIIC_3V3, 3 SDA, 4 SCL |
| J403 | USB-C receptacle GT-USB-7004B (C5368946) | rear tab (169.65, 120.675) | Service port (@tab-small) |
| J405 | JST SH 5-pin, BM05B-SRSS-TB (C160391) | (142.0, 92.0) | Internal USB full-speed of the processor, for a later HALL Board revision; not used now (@sec-limitations) |
| J501 | RJ45 with magnetics and LEDs, HY911105AE (C69427) | rear (150.8, 115.39) | Ethernet, switch port 1 |
| J502 | 6-pin wafer header, 1.25 mm, A1251WV-6P (C225094) | (145.5, 22.25) | Ethernet to the slot S7 card (switch port 2, after T501) |
| J610 | 2 × 8 male header, 2.54 mm (C779499) | (112, 74) | HALL Board link (@tab-j610) |
| J702 | microSD push-push, TF PUSH (C393941) | front edge (154.5, 7.8) | microSD card |
| J703 | Molex 4-pin fan header 470531000 (C240840) | (172.5, 95.5) | Fan: 1 GND, 2 FAN12V, 3 tachometer, 4 PWM |
| J801 | 2 × 8 male header, 2.54 mm, C779499 (the same part as J610) | (19.15, 41) | Front panel (@tab-j801) |
| J1101–J1701 | 2 × 20 female socket, 2.54 mm, vertical (C5124634) | x 28.15 to 133.75, pin 1 at y 9.37 | Card slots S1–S7 (@tab-slotpins) |
| JP1101, JP1201, JP1401, JP1601 | 1 × 2 pin header, 2.54 mm (C492401) | beside S1, S2, S4, S6 | 12 V jumper per slot (@sec-jumpers) |
| SW101, SW201 | side-actuated tact switch TS-1186E (C2885153) | rear (181, 117.7), (138.75, 115.5) | RESET and BOOT buttons |

All connectors are fitted by JLCPCB as part of the assembly; the owner solders none of them [D, MB-DEC-001]. The only parts fitted by hand are the processor module U201 and the key pin in each slot socket (INC-MB-BG).

### J101 Power Board header {#sec-j101}

Table: J101 pin map (MB-NET-001) {#tab-j101}

| Pins | Net | Use |
|---|---|---|
| 15, 17, 18 | PORT1 | Port P1, 5 V: board supply (P1_MB) through the 50 mΩ shunt R308 |
| 13 | PORT2 | Port P2, 5 V: slot S1 |
| 21 | PORT3 | Port P3, 5 V: slot S2 |
| 19 | PORT4 | Port P4, 5 V: slot S3 |
| 27 | PORT5 | Port P5, 5 V: slot S4 |
| 23, 25, 26 | PORT6 | Port P6, 5 V: slots S5 and S7 |
| 29, 31, 32 | PORT7 | Port P7, 5 V: screen lead J102 through R309 |
| 33 | PORT8 | Port P8, 5 V: slot S6 |
| 37, 38 | PORT9 | Port P9, 12 V: slot 12 V switches, fan, HALL Board, monitor U308 |
| 1, 3 | I2C_SCL, I2C_SDA | Main I²C bus (the Power Board's expander sits at 0x23) |
| 5 | 3V3_HUB | 3.3 V from VMOD through R101 100 Ω, for the Power Board expander's logic side |
| 9 | EXP_INT_N | Shared interrupt line |
| 36 | SYNC_400K | 400 kHz sync from the Power Board, to slots S1, S4, S6 |
| 10 | 5V_SB_MB | No connection on the Motherboard |
| 2, 4, 6, 7, 8, 11, 12, 14, 16, 20, 22, 24, 28, 30, 34, 35, 39, 40 | GND | 18 ground pins |

The header's body reaches about 5.2 mm past the east edge [D, MB-ON-001], and its pin tails stick out about 1.4 mm under the board (about 1.75 mm worst case) [D, MB-ONE-001].

### Card slot sockets {#sec-slots}

Every slot socket has the same pin functions; the net names end in the slot number (for example SDA_S4). Pin 1 is at the front end of the socket. Which of these pins are driven depends on the slot (@tab-slotcap).

Table: Slot socket pins (J1101–J1701; MB-NET-001, slot standard v0.8.1) {#tab-slotpins}

| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | 3.3 V (slot regulator) | 2 | 5 V (slot switch) |
| 3 | I²C SDA (slot branch) | 4 | 5 V |
| 5 | I²C SCL (slot branch) | 6 | GND |
| 7 | SYNC (400 kHz) | 8 | UART TX to the card |
| 9 | GND; **key hole** (filled with a key pin) | 10 | UART RX from the card |
| 11 | RESET_N | 12 | TDM A BCLK |
| 13 | BOOT_N | 14 | GND |
| 15 | 12 V (through the jumper; S1, S2, S4, S6 only) | 16 | INT_N (card interrupt) |
| 17 | 3.3 V | 18 | TDM B BCLK |
| 19 | SPI MOSI | 20 | GND |
| 21 | SPI MISO | 22 | TDM B WS |
| 23 | SPI SCLK | 24 | SPI CE0 |
| 25 | GND | 26 | SPI CE1 |
| 27 | ID SDA (joined to pin 3) | 28 | ID SCL (joined to pin 5) |
| 29 | TDM B DOUT (to the card) | 30 | GND |
| 31 | TDM C BCLK | 32 | TDM C WS |
| 33 | TDM C DOUT (to the card) | 34 | GND |
| 35 | TDM A WS | 36 | TDM C DIN (from the card) |
| 37 | AUX1 | 38 | TDM A DIN (from the card) |
| 39 | PRES_N (the card grounds it; 10 kΩ pull-up and 10 nF on the Motherboard) | 40 | TDM A DOUT (to the card) |

Table: What each slot carries (MB-NET-001; “low” = the buffer input is tied to ground, so the pin is driven low while the card is enabled) {#tab-slotcap}

| Item | S1 | S2 | S3 | S4 | S5 | S6 | S7 |
|---|---|---|---|---|---|---|---|
| 5 V from port | P2 | P3 | P4 | P5 | P6 | P8 | P6 |
| 3.3 V regulator | XC6206 | XC6206 | XC6206 | TPS62825 | XC6206 | TPS62825 | XC6206 |
| 12 V on pin 15 | yes | yes | – | yes | – | yes | – |
| Expander, address | TCA9555, 0x20 | TCA9555, 0x21 | TCA9535, 0x22 | TCA9535, 0x24 | TCA9535, 0x25 | TCA9535, 0x26 | TCA9535, 0x27 |
| I²C branch (U301) | ch 0 | ch 1 | ch 2 | ch 3 | ch 4 | ch 5 | ch 6 |
| TDM A BCLK, WS | yes | – | low | yes | yes | yes | yes |
| TDM A DOUT | low | – | low | yes | yes | yes | yes |
| TDM A DIN | yes | – | – | yes | – | yes | – |
| TDM B | – | – | – | yes | – | yes | – |
| TDM C out | – | yes | – | yes | – | yes | – |
| TDM C DIN | – | – | – | yes | – | yes | – |
| SPI | – | – | – | yes | – | yes | – |
| UART TX / RX | TX low / – | – | UART4 | UART2 | UART1 | UART2 | UART1 |
| SYNC 400 kHz | yes | – | – | yes | – | yes | – |
| RESET_N, BOOT_N, AUX1 | yes | yes | yes | yes | yes | yes | yes |
| Default card plan | Audio IN | Audio OUT | screen card | encoder card | radio card | I²C card; carries every bus | radio card |

Notes on @tab-slotcap:

- The card plan is the default only; a card may go in any slot that carries every pin it needs and can supply its 3.3 V current [D, MB-FWN-001].
- UART2 is shared by S4 and S6, UART1 by S5 and S7. The receive lines are wired-AND through open-drain gates (74LVC1G125 with the input at ground, switched by its enable); the firmware enables one card per UART at a time [D, MB-NET-001, MB-FWN-001].
- Slot S2 has no SYNC and no TDM B word clock: SYNC_S2 and CB_WS_S2 end at the socket without a source, on purpose [D, MB-PKG-001].
- Unused buffer inputs are tied to ground, so on S1 (pins 8, 40) and S3 (pins 12, 35, 40) the card sees a low level while it is enabled. A processor card in S3 must keep its TDM A pins as inputs [D, MB-CHK-004].
- The ID memory of a card (0x50) is read through the slot's I²C branch after the slot's 5 V is on; pins 27/28 are joined to pins 3/5 on the Motherboard [D, MB-FWN-001].

### J610 HALL Board link

Table: J610 pins (MB-NET-001). J611 on the HALL Board mates with it in reversed numbering (INC-HALL-DS) {#tab-j610}

| Pin | Net | Use |
|---|---|---|
| 1 | PORT9 | 12 V to the HALL Board |
| 3, 4 | P1_MB | 5 V to the HALL Board |
| 7 | V3V3 | 3.3 V to the HALL Board |
| 8 | EXP_INT_N | Shared interrupt |
| 9, 11 | I2C_SDA, I2C_SCL | Main I²C bus (HALL Board devices at 0x4D and 0x76) |
| 12 | DMX_TX | DMX transmit line from the processor, through R237 100 Ω |
| 14 | HALL_PRES_N | HALL Board present (read by U1104) |
| 2, 5, 6, 10, 13, 15, 16 | GND | Ground (7 pins) |

### J801 front panel

Table: J801 pins (MB-NET-001). All 11 signal lines have ESD protection (U806–U808) {#tab-j801}

| Pin | Net | Pin | Net |
|---|---|---|---|
| 1 | FRONT_PTT (talk button) | 2 | FRONT_R (RGB light, red) |
| 3 | FRONT_BTN1 | 4 | FRONT_G |
| 5 | FRONT_BTN2 | 6 | FRONT_B |
| 7 | FRONT_ENC_A (knob) | 8 | FRONT_LED1 |
| 9 | FRONT_ENC_B | 10 | FRONT_LED2 |
| 11 | FRONT_ENC_SW (knob push) | 12 | no connection |
| 13 | FRONT_5V (through PTC F801) | 14 | FRONT_3V3 (through PTC F802) |
| 15 | GND | 16 | GND |

The inputs go to expander U1204 (0x21, port 1 pins 2–7), the outputs come from expander U1304 (0x22, port 1 pins 2–6) [D, MB-NET-001]. J801 has no key pin: its pin 9 carries FRONT_ENC_B [D, MB-PKG-001].

### Other connectors

Table: Pins of the smaller connectors (MB-NET-001) {#tab-small}

| Connector | Pins |
|---|---|
| J403 USB-C | A6/B6 D+, A7/B7 D− (to the hub U408); A5 CC1 and B5 CC2, each 5.1 kΩ to GND (device side); A4B9/B4A9 VBUS (powers the hub through U413); A1B12/B1A12 GND; shell legs on CHASSIS. ESD: U407 on D+/D−, D405–D407 on CC1, CC2, VBUS |
| J405 internal USB | 1 GND, 2 D− (USBFS_DN_P4), 3 D+ (USBFS_DP_P4), 4 GND, 5 no connection, mounting pads GND. No VBUS, no ESD protection |
| J501 RJ45 | 1/2 TX+/TX−, 3/6 RX+/RX−, 4/5 centre taps; 9–12 LEDs (driven by U501); 8 and the shield on CHASSIS |
| J502 Ethernet to S7 | 1 TX+, 2 TX−, 3 GND, 4 RX+, 5 RX−, 6 GND (line side of T501) |
| J702 microSD | 1 D2, 2 D3, 3 CMD, 4 SD_VDD (switched 3.3 V), 5 CLK, 6 GND, 7 D0, 8 D1, CD card detect (to U1104), 10–13 GND |
| J703 fan | 1 GND, 2 FAN12V (port P9 through a ferrite), 3 tachometer (10 kΩ pull-up), 4 PWM (open drain through Q703) |

### Jumpers, key pins and buttons {#sec-jumpers}

- **12 V jumpers JP1101, JP1201, JP1401, JP1601** sit between the slot's 12 V switch and socket pin 15. Without a cap, pin 15 has no 12 V. By default JP1101 and JP1201 get a cap (the planned Audio IN and Audio OUT cards use 12 V); JP1401 and JP1601 stay open, because their planned cards need no 12 V. The caps are slim, top at most 8.5 mm above the board [D, MB-NET-001, MB-STD-001, MB-DEC-001, MB-ON-001].
- **Key pin.** The slot sockets have no key. After assembly, one cut header pin goes into socket hole 9 (a ground pin) of each of the seven slots, and every card has its pin 9 cut. The board marks pin 1 with “1” and hole 9 with “K” on every slot [D, MB-PKG-001].
- **RESET (SW101)** pulls the processor's CHIP_PU low through 1 kΩ. **BOOT (SW201)** pulls the GPIO35 strap low through 1 kΩ: hold it while pressing RESET to start the processor's download mode [D, MB-NET-001].

> [!WARNING] A card can still be pushed in one row or one column off its place, or turned by 180°; the key pin stops only some of these mistakes. Fit and remove cards with the box switched off, and check the card's pin 1 against the “1” mark. With a turned card, damage to the card is possible; the Motherboard is unlikely to be damaged, and no 12 V reaches a card without a valid ID [C/E, MB-CHK-007].

### Probe pads

Thirteen bare pads on the top side carry the slot supplies: PP_SLOT3V3_S1 to PP_SLOT3V3_S7 and PP_SLOT5V_S1, S2, S4, S5, S6, S7. Slot S3 has no 5 V pad: measure its 5 V at R1305 [D, MB-PKG-001]. There are no test points on the main rails; measure them at the capacitor pads (INC-MB-TP).

## Specifications {#sec-specs}

### Absolute maximum ratings

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Value | Source |
|---|---|---|
| 5 V ports P1–P8 (J101) | 6 V (input limit of the TPS62825 converters and the TPS22953 slot switches) | [D, MB-DS-001, MB-DS-002] |
| Slot 3.3 V regulators XC6206, input | 7.0 V | [D, MB-DS-003] |
| 12 V port P9 (J101) | 25 V (rating of the 12 V capacitors, C105, C703, C704); slot switch AON6407: −30 V drain to source | [D, MB-CHK-002, MB-DS-004] |
| Current per socket contact | 2.5 A | [D, MB-STD-001] |
| Plugging cards, the HALL Board or the Power Board lead with the box on | Not allowed: cards are cold-plug only; J101 and J610 have no key | [D, MB-CHK-004, MB-BENCH-001] |

### Recommended operating conditions

Table: Recommended operating conditions. The current limits of the ports are those of the Power Board's switches {#tab-roc}

| Parameter | Min | Typ | Max | Source |
|---|---|---|---|---|
| 5 V ports, voltage at J101 | 2.4 V (converter minimum) | 5.0 V | 5.5 V | [D, MB-DS-001]; [T] Power Board |
| Port P1 (board supply) | – | – | 1.59–2.15 A (port limit) | [C, MB-BENCH-001] |
| Ports P2, P3, P4, P5 (slots S1, S2, S3, S4) | – | – | 0.85–1.17 A each | [C, MB-BENCH-001] |
| Port P6 (slots S5 + S7 together) | – | – | 1.59–2.15 A | [C, MB-BENCH-001] |
| Port P8 (slot S6) | – | – | 1.30–1.76 A | [C, MB-BENCH-001] |
| Port P7 (screen lead J102) | – | – | 1.91–2.58 A | [C, MB-BENCH-001] |
| Port P9, 12 V, all users together | – | – | at least 1.05 A available; fan 0.11 A and HALL inputs 0.01 A included | [D, MB-STD-001, MB-FWN-001] |
| Card current on 5 V before its ID is read | – | – | 0.35 A | [D, MB-FWN-001] |
| Card current on 3.3 V, slots with XC6206 (S1, S2, S3, S5, S7) | – | – | 50 mA (rule); regulator about 100 mA | [D, MB-ON-001, MB-CHK-004] |
| Card current on 3.3 V, slot S6 (TPS62825) | – | – | at least 1 A | [D, MB-ONE-001] |
| Card current on 3.3 V, slot S4 (TPS62825) | – | – | not stated (OPEN) | – |
| Card input capacitance on 5 V | – | – | 47 µF | [D, MB-STD-001] |
| Front-panel load on FRONT_5V | – | about 0.15 A | 0.35 A (PTC hold at 25 °C; 0.24 A at 60 °C) | [D/E, MB-BENCH-001] |
| I²C sensor plug load on QWIIC_3V3 | – | – | 200 mA | [D, MB-FWN-001] |
| Room temperature of the box | – | 35 °C (design case of the box model) | – | [E, MB-STD-001] |

### Characteristics by design

All values come from the drawn part values and their tolerances, or from datasheets. None are measured.

Table: Main electrical characteristics {#tab-char}

| Parameter | Value | Source |
|---|---|---|
| VMOD (processor rail), U101 | 0.600 V × (1 + 221 kΩ / 47.5 kΩ) = 3.39 V; 3.36–3.43 V with the feedback-voltage spread (0.594–0.606 V), before resistor tolerance | [C, MB-NET-001; D, MB-DS-001] |
| V3V3 (logic rail), U102; also slot 3.3 V on S4 and S6 | 0.600 V × (1 + 100 kΩ / 22 kΩ) = 3.33 V; 3.29–3.36 V with the feedback-voltage spread | [C, MB-NET-001; D, MB-DS-001] |
| Slot 3.3 V, XC6206P332 (S1, S2, S3, S5, S7) | 3.3 V ± 2 % | [D, MB-DS-003] |
| V3V3 plane drop | 4.0 mV at 0.98 A shared; 7.0 mV with all of it at the worst place | [C, MB-GATE-001] |
| Slot 5 V switch-on | soft start about 1.9 ms into the card's capacitance; power-good PG5 read by the slot expander | [D/C, MB-STD-001] |
| Slot 12 V switch-on | starts about 50 ms after EN12, rises in about 12–18 ms | [C, MB-STD-001] |
| Current shunts | 50 mΩ on each slot 5 V and on P1; 100 mΩ on each slot 12 V | [D, MB-NET-001] |
| Current reading error before calibration | slot 5 V readings high by 1–19 % (copper in series with the shunts); slot S6 12 V about 4.5 % high; calibration factors are found on the bench | [C, MB-BENCH-001, MB-FWN-001] |
| Sensor plug supply U327 | current limit 234 / 266 / 303 mA (min / typ / max, R384 100 kΩ) | [C/D, MB-CHK-010] |
| Front-panel PTCs | F801 on FRONT_5V: 0.35 A hold, 1.3 Ω maximum; F802 on FRONT_3V3: the same part (JK-nSMD035-16), 0.35 A hold, 0.75 A trip | [D, MB-PKG-001, MB-NET-001] |
| P1 voltage watch U105 | releases the processor reset only while P1_MB is inside its window; falling threshold 3.95–4.36 V | [D, MB-DEC-001] |
| TDM format, release 1 | TDM A and B: 8 channels × 16 bit at 6.144 MHz bit clock | [D, MB-FWN-001] |
| TDM timing at 12.288 MHz (hardware limit analysed) | one bit 81.4 ns; Motherboard round trip about 47 ns worst case; card clock-to-data limit 33 ns for new cards, 39 ns for Audio IN in S1. How these add up is not shown in the sources (OPEN) | [C/E, MB-CHK-006, MB-FWN-001] |
| Main I²C bus | 1.3 kΩ pull-ups to VMOD; about 150–250 pF [E]; firmware starts at 100 kHz, 400 kHz only after a bench rise-time test | [C/E, MB-CHK-002] |
| Second I²C bus to the multiplexers (I3C bus) | 2.2 kΩ pull-ups to VMOD; 400 kHz; 1 MHz not possible | [C, MB-CHK-002] |
| Branch 8 (monitors, sensors, fan) | 2.2 kΩ pull-ups to V3V3; 400 kHz | [C, MB-CHK-002] |
| Slot branches, sensor plug | 4.7 kΩ pull-ups to the slot 3.3 V and to QWIIC_3V3; plug at 400 kHz only with a short cable | [C, MB-CHK-002] |
| Ethernet | 10/100 Mbit/s, 100 Ω pairs (track widths designed for 100 Ω on the stack-up; impedance control not ordered for this build); RMII clock 50 MHz from U501 | [D, MB-NET-001, MB-CHK-003, MB-DEC-001, MB-CHK-012] |
| USB | USB 2.0 high speed through the hub; hub crystal 12 MHz without load capacitors, by the hub maker's advice | [D, MB-CHK-002] |

### Start-up and control timing

- **Power-up order.** Port P1 → VMOD (U101 enabled from P1_MB) → VMOD_PG enables U102 → V3V3 → V3V3_PG releases U104 (a 74LVC1G125 with its input at ground, used as an open drain). The processor leaves reset when VMOD, V3V3 and the P1 window are all good; the supervisor U103 (TPS3839) adds its reset delay, and R109 680 kΩ with C118 10 nF delay CHIP_PU [D, MB-NET-001].
- **Slots at power-up.** Each slot's 5 V and 12 V enables have 4.7 kΩ pull-downs, so every slot starts unpowered. CARD_DIS has a 10 kΩ pull-up to V3V3, so the signal buffers start off [D, MB-NET-001].
- **Card bring-up.** PRES_N low means a card is present. The firmware switches on 5 V (the slot 3.3 V follows), reads the ID memory, and only then sets CARD_DIS low to connect the signal lines. 12 V comes last, and only for a card whose ID allows it [D, MB-STD-001, MB-FWN-001].

## Power {#sec-power}

### Rails and ground

Table: Rails (MB-NET-001) {#tab-rails}

| Rail | Comes from | Feeds |
|---|---|---|
| P1_MB (5 V) | Port P1 through R308 50 mΩ | U101, U102, the P1 watch U105, front-panel 5 V (F801), HALL Board (J610 pins 3/4) |
| VMOD (3.39 V) | U101 TPS62825 | Processor module U201, console bridge U406, USB switch U412, reset parts U103/U104, the I²C and bus pull-ups, 3V3_HUB (R101) |
| V3V3 (3.33 V) | U102 TPS62825, enabled after VMOD | Plane on layer L5: expanders, monitors, sensors, multiplexers, Ethernet switch, clock buffers, microSD supply switch, sensor plug switch, front-panel 3.3 V (F802), HALL Board (J610 pin 7) |
| SLOT5V_Sk | Its port through U1k02 TPS22953 and a 50 mΩ shunt | Socket pins 2 and 4, the slot's 3.3 V regulator |
| SLOT3V3_Sk | XC6206 (S1, S2, S3, S5, S7) or TPS62825 (S4, S6) from SLOT5V | Socket pins 1 and 17, the slot's buffers and branch pull-ups |
| SLOT12V_Sk | Port P9 through Q1k01 AON6407 and a 100 mΩ shunt, then the jumper | Socket pin 15 (S1, S2, S4, S6) |
| P7_SCR (5 V) | Port P7 through R309 10 mΩ | Screen lead J102 (no current reading) |
| FAN12V | Port P9 through ferrite FB701 | Fan header J703 |
| SVC_3V3 | USB-C VBUS through U413 TPS70933 | USB hub U408 (the hub runs from the service cable) |
| SD_VDD | V3V3 through Q701 | microSD J702 |
| QWIIC_3V3 | V3V3 through U327 TPS2553 | Sensor plug J301 |

- **Ground.** Layers L2, L4 and L7 are full ground planes, each one piece with all 1,004 ground vias; L5 is the V3V3 plane [D, MB-CHK-009]. J101 brings 18 ground pins, each slot socket 7 [D, MB-NET-001].
- **Chassis.** The USB-C shell and the RJ45 shield sit on a CHASSIS copper island at mounting hole MH15, joined to ground by 1 nF 2 kV ∥ 1 MΩ (C901, R901). Mounting hole MH4 has its own island (C904 1 nF 2 kV ∥ R904 1 MΩ). R951 and R954 are 0 Ω options, not fitted. The one hard chassis-to-ground tie of the box is at the Power Board [D, MB-PKG-001, MB-BENCH-001].

### Protection {#sec-protect}

Table: Protections (MB-NET-001; checks in MB-CHK-010 and MB-CHK-004) {#tab-prot}

| Where | Protection | Note |
|---|---|---|
| Ports P1–P9 | Current limit and retry in the Power Board's port switches | The Motherboard's slot switches TPS22953 have no current limit [D, MB-CHK-007] |
| Front-panel supplies | PTC F801 (5 V) and F802 (3.3 V), each 0.35 A hold, 0.75 A trip | Hold current falls when hot (0.24 A at 60 °C for F801) |
| Sensor plug supply | TPS2553 current-limited switch, fault flag to U313 | In a short it limits at about 0.27 A and may heat until it cycles [C/E, MB-CHK-010] |
| Slot 12 V | Switch + jumper per slot | A hard short on a card's 12 V trips the shared port P9 first [D, MB-CHK-004] |
| Fan 12 V | none (ferrite only) | A fan-cable short heats its thin track until port P9 trips [D, MB-CHK-004] |
| USB-C service port | ESD diodes on D+/D−, CC1, CC2, VBUS | U407, D405–D407 |
| Front panel, sensor plug | ESD arrays on all signal lines | U806–U808, U316 |
| RJ45 | Magnetics and chassis island; no extra surge part | Accepted for this revision |
| microSD, slot lines, J610, J703, J405 | none | Listed for the next revision (@sec-limitations) |

## Thermal {#sec-thermal}

No board-level thermal model of the Motherboard exists. The box model gives, for a 35 °C room with the fan on, about 55 °C at the processor module and about 69 °C at the encoder card in S4 [E, MB-STD-001]. The front-panel PTC F801 should stay at or below 60 °C in the closed box (a bench check) [E, MB-BENCH-001]. The area under the processor module is kept free of tall parts for a cooling block: nothing with pins or height in x 145.5–172.5, y 38–65 [D, MB-ONE-001].

## Mechanical {#sec-mechanical}

![Top-view outline drawing of the Motherboard with its 15 mounting holes, the seven slots and the main connectors; the text description below the figure gives the dimensions](figures/board_outline.svg)

Figure: Outline, holes and main parts, drawn from the outline Gerber, the hole list of the design file and the CPL centres; small squares mark connector centres, not their bodies {#fig-outline}

**Text description of @fig-outline** (all values in mm, origin at the front-left corner, top view):

- The board is 185.2 mm wide (x) and 120.0 mm deep (y), with a rear tab from x 141.9 to 177.4 that reaches y 125.3; the corners of the tab have 0.5 mm arcs. Overall 185.2 × 125.3 mm.
- The front edge (y 0) carries the pin-1 ends of the seven slots and the microSD socket J702. The east edge (x 185.2) carries the Power Board header J101. The rear tab carries the USB-C port J403 and the RJ45 socket J501.
- The seven slots stand at x 28.15, 45.75, 63.35, 80.95, 98.55, 116.15 and 133.75 (17.6 mm pitch), pins from y 9.37 to 57.63. The front-panel header J801 is west of slot S1. The processor module U201 lies at x 149–169, y 39.5–63.5.
- Fifteen mounting holes; four of them (MH10, MH11, MH13, MH14) carry the HALL Board standoffs around J610.

Table: Mechanical data {#tab-mech}

| Item | Value | Source |
|---|---|---|
| Outline | 185.2 × 125.3 mm, rectangle with a rear tab (above) | outline Gerber [D, MB-GBR-001] |
| Board | 1.6 mm FR-4 TG155, 8 copper layers, stack-up JLC08161H-3313 (designed for 90/100 Ω pairs; impedance control not ordered for this build, decision of 19 Dec 2026 after the inspector's quick view); outer copper 1 oz, inner 0.5 oz; ENIG; green mask, white silkscreen; all vias filled and capped | INC-MB-BG [D, MB-DEC-001, MB-CHK-012] |
| Parts | 652 in the design; 629 placed by JLCPCB, all on the top side; 22 not fitted; U201 fitted by hand | [D, MB-BOM-001] |
| Mounting holes | 15, plated, 2.70 mm drill, 5.0 mm round pad on CHASSIS; no plane copper within 3.0 mm of a hole centre; screw heads and standoffs at most 6 mm across, no flat washers; at MH4 the head is at most 4.5 mm (@tab-holes) | [D, MB-PKG-001, MB-ON-001] |
| HALL Board | 11.04 mm above the Motherboard on M2.5 standoffs at MH10, MH11, MH13, MH14 | [D, INC-HALL-DS] |
| Cards | standing in the slots; card bottom edge 8.5 mm above the Motherboard; card 65 × 100 × 1.6 mm (short card 65 × 84) | [D, MB-STD-001] |
| Overhangs | J101 about 5.2 mm past the east edge; J702 up to 1.7 mm past the front edge; J403 and the J501 shield 3.0 mm past the rear tab edge, their faces at y 128.30, flush with the rear panel | [D, MB-ON-001, MB-PKG-001] |
| Fiducials | (5.0, 10.0), (180.75, 7.0), (11.5, 113.25); 1.0 mm on top copper | [D, MB-PKG-001] |
| 3D model | `Inclusia_Motherboard_v1.0.0-rc.1_STEP.zip` (EasyEDA Pro export) | export |

Table: Mounting holes (names as in the design work files, as in INC-MB-BG from revision 1.2; the holes are not parts in the order files, so the names are document labels only and the position is binding) {#tab-holes}

| Hole | x | y | Use | Hole | x | y | Use |
|---|---|---|---|---|---|---|---|
| MH1 | 4.0 | 4.0 | case | MH9 | 4.0 | 116.0 | case |
| MH2 | 62.0 | 4.0 | case | MH10 | 96.0 | 73.0 | HALL Board |
| MH3 | 122.0 | 4.0 | case | MH11 | 129.0 | 73.0 | HALL Board |
| MH4 | 176.0 | 4.0 | case; chassis island | MH12 | 177.0 | 70.0 | case |
| MH5 | 4.0 | 62.0 | case | MH13 | 67.0 | 102.0 | HALL Board |
| MH6 | 62.0 | 62.5 | case | MH14 | 124.0 | 100.5 | HALL Board |
| MH7 | 123.0 | 62.0 | case | MH15 | 181.0 | 108.0 | case; must touch bare metal in the case; chassis island |
| MH8 | 164.0 | 34.0 | case (under the processor's cooling block) | – | – | – | – |

The bottom silkscreen carries the board name “INCLUSIA HUB MOTHERBOARD v1.0.0-rc.1”, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0” and the place for the manufacturer's order number [D, MB-GBR-001].

## Firmware interface {#sec-firmware}

Table: I²C devices on the Motherboard (addresses from the address straps in the netlist; MB-NET-001, MB-FWN-001) {#tab-i2c}

| Bus | Address | Device |
|---|---|---|
| Main | 0x20, 0x21 | U1104, U1204 TCA9555: slots S1, S2; U1104 also reads USB VBUS, microSD card detect, HALL present and resets the Ethernet switch; U1204 reads the front-panel inputs |
| Main | 0x22 | U1304 TCA9535: slot S3 and the front-panel lights |
| Main | 0x23 | Power Board TCA6424A (through J101); never a slot |
| Main | 0x24–0x27 | U1404, U1504, U1604, U1704 TCA9535: slots S4–S7; U1604 also drives MUX_RST_N |
| Main | 0x40, 0x41, 0x42 | U302, U303, U304 INA3221: slot currents |
| Main | 0x5F | U501 KSZ8863 management (from its straps; OPEN until confirmed by the firmware owner) |
| Main | 0x4D, 0x76 | HALL Board U604 and U601 (through J610) |
| Second bus | 0x70 | U301 TCA9548A: channels 0–6 = slots S1–S7, channel 7 = branch 8 |
| Second bus | 0x71 | U312 TCA9548A: channel 0 = sensor plug J301 |
| Branch 8 | 0x20, 0x21 | U313, U314 TCA9555: SPI select, plug supply, sync and TDM B enables |
| Branch 8 | 0x40, 0x41, 0x42 | U306, U307, U308 INA3221: slot currents, P1 current, voltages of P9, VMOD, V3V3 (U308 at 0x42 is not yet in the firmware notes) |
| Branch 8 | 0x48, 0x49, 0x4A | U309, U310, U311 TMP112 temperature sensors |
| Branch 8 | 0x4C | U315 EMC2101 fan controller |
| Slot branch | 0x50 | The card's ID memory (on the card); no Motherboard device at 0x50–0x53 or 0x58–0x5B |

Main firmware rules [D, MB-FWN-001]:

- Open only one multiplexer channel at a time over U301 and U312 together; open a slot branch only while that slot's 5 V is on, and close it before switching the slot off.
- If a branch stays stuck low, pulse MUX_RST_N (it resets both multiplexers), send 9 clocks and set U301 again.
- Start the main I²C bus at 100 kHz.
- U1304–U1704 (TCA9535) have no internal pull-ups: set their unused pins as outputs.
- Only one card may drive a shared return line at a time (TDM C DIN, SPI MISO, the shared UARTs): switch the old one off first.
- UART4_TX and SPI_MOSI at the processor have no pull-down: set those pins early.
- The processor's GPIO numbers for the main I²C pins and the shared interrupt are OPEN with the firmware owner.

## Compliance and environment {#sec-compliance}

- Lead-free assembly at JLCPCB, ENIG finish. RoHS status per part is on the LCSC part pages.
- The board is a component of the Hub. EMC, ESD and safety tests are done on the complete box; none have been done yet.
- All voltages on the board are safety extra-low voltages from the Power Board. Never connect mains to any connector.
- ESD protection exists only on the USB-C service port, the front-panel lines and the sensor plug. The other connectors stay inside the box.

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is [C], [E], [D] or [T].
2. **The slots are not all the same.** The slot standard v0.8.1 describes seven equal slots; this board carries a different set of buses on each slot (@tab-slotcap), uses XC6206 regulators on five slots, and puts slot S6 on port P8. Use @tab-slotcap, not the standard, to choose a slot [D, MB-NET-001]. OPEN: the standard text.
3. **Slot S5 has a small signal set:** UART1 and the TDM A output lines (bit clock, word clock, data to the card) only. A slot 5 with every signal was planned and stopped for this revision [D, MB-NEXT-001].
4. **No hardware version mark.** The firmware cannot tell this board revision from a later one by hardware [D, MB-NEXT-001].
5. **The internal USB header J405 cannot take a plug** while the current HALL Board is fitted: a HALL Board terminal sits above it [D, MB-NEXT-001].
6. **Tight spacing near 5 V and 12 V.** Some tracks keep 0.10–0.16 mm to 5 V and 12 V nets. The factory electrical test must be part of the order; the next revision keeps 0.16 mm [D, MB-CHK-011, MB-NEXT-001].
7. **Slot S7 3.3 V has only 1 µF** of output capacitance on the Motherboard; cards carry their own bulk capacitance [D, MB-NEXT-001].
8. **Few ground vias at three signal-via clusters, at the processor's ground pads and near the USB high-speed vias.** Slightly more crosstalk and emission are possible [E, MB-CHK-003].
9. **Ungated pins on S1 and S2.** On S1 pins 32/33 and on S2 pins 7, 18, 22 and 29 have no driver; the planned cards do not use them [D, MB-CHK-004].
10. **Slots S1 and S2 can feed a little current into an unpowered card** through the TCA9555's internal pull-ups (up to about 0.3 mA per slot until the firmware runs). Prefer processor cards in slots S3–S7 [C, MB-CHK-010].
11. **No ESD parts on the microSD, slot lines, J610, J703 and J405**; no fuse on the fan's 12 V [D, MB-NEXT-001].
12. **The screen current is not measured** (R309 has no sense lines) [D, MB-CHK-004].
13. **Cards are cold-plug only.** Fit and remove cards, the HALL Board and the Power Board lead with the box off. The firmware reads PRES_N after a 300 ms settling time [D, MB-CHK-004].
14. **Open points from the design files.** KSZ8863 management address (0x5F, calculated); INA3221 U308 address and the unused monitor channels in the firmware notes; what the three TMP112 sensors are placed to measure; the 3.3 V budget of slot S4; the processor's GPIO numbers on the main I²C pins; ETH1 RX− at 51.4 mm against a 50.8 mm guideline (skew passes). All OPEN; details in INC-MB-AR.

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Term | Meaning |
|---|---|
| BCLK, WS, DOUT, DIN | Bit clock, word select (frame), data out, data in of a TDM bus |
| CARD_DIS | Card disable: the slot line that keeps a card's signal buffers off |
| CHASSIS | The net of the metal shells and mounting-hole rings, kept apart from ground except through R and C |
| CPL | Component placement list (part positions for assembly) |
| ENIG | Electroless nickel, immersion gold (board finish) |
| ESD | Electrostatic discharge |
| GKO | Outline layer of the Gerber files |
| I²C | Two-wire control bus |
| I3C bus | The design's name for the processor's second I²C bus (used as I²C) |
| LDO | Linear low-dropout regulator |
| PTC | Resettable fuse (positive temperature coefficient) |
| RMII | Reduced media-independent interface (Ethernet switch to processor) |
| TDM | Time-division multiplexed audio bus |
| UART | Serial port |

## Related documents and resources {#sec-related}

- INC-MB-PB: one-page product brief.
- INC-MB-BG: order files, JLCPCB options, hand steps, parts to buy, checks on arrival.
- INC-MB-TP (planned): bring-up stages and bench gates.
- INC-MB-AR (planned): every check and decision behind these numbers.
- Schematic: `Inclusia_Motherboard_v1.0.0-rc.1_SCH.pdf`. 3D model: `Inclusia_Motherboard_v1.0.0-rc.1_STEP.zip`.
- INC-HALL-DS: the HALL Board, which mates with J610.

## Annex A: Value sources {-}

The evidence files below are the design repository's internal records; they are not part of the public release. The public release carries these documents, the schematic PDF, the Gerber zip, the BOM and CPL files and the STEP model.

Table: Evidence IDs used in this datasheet (paths relative to `box/` in the design repository) {#tab-sources}

| ID | What | File |
|---|---|---|
| MB-NET-001 | Netlist of the design state SL8D_R6 (652 parts, 647 nets; SL8B r4 plus 12 planned pin changes at U104 and U1311–U1711); the same parts, pins and nets as the netlists of the SL8D test export and of the export after the import | `motherboard/import_replace/PACKAGE_SL8D_R6/import/netlist.csv` |
| MB-BOM-001 | BOM and CPL exported after the import into the original project, 19 Dec 2026 (104 lines, 629 placed parts; byte-identical to the test export); the order BOM for JLCPCB swaps two LCSC numbers (INC-MB-BG) | export on the work drive, BOM SHA-256 starts `a1319df2` |
| MB-GBR-001 | Gerber files exported after the import into the original project, 19 Dec 2026 (outline layer GKO, silkscreens; the outline is the same as in SL8B) | same place, SHA-256 starts `ac730d2d` |
| MB-PKG-001 | Import package SL8D_R6 (SL8B r4 plus the SL8C/SL8D part changes): README, import notes, value changes, counts, planes and footprints, probe pads, vias in pads | `motherboard/import_replace/PACKAGE_SL8D_R6/` |
| MB-GATE-001 | Full design gate of SL8D (equal to SL8B on every line) and plane model of SL8B | `motherboard/import_replace/PACKAGE_SL8D_R6/gate/` |
| MB-FWN-001 | Firmware notes for SL8B r4 | `motherboard/FIRMWARE_NOTES_MB_FINAL_20261218.md` |
| MB-STD-001 | Inclusia slot standard v0.8.1 | `motherboard/slot-standard/inclusia_slot_standard_v0.8.1.md` |
| MB-DEC-001 | Design decision log | `motherboard/firmware_answers_2026-12-08_pi_slots.md` |
| MB-NEXT-001 | List of changes for the next revision | `motherboard/NEXT_MB_REVISION.md` |
| MB-ON-001 | Order notes, draft of 19 Dec 2026, 01:21 (recount, order-day checks, jumper fitting) | `motherboard/ORDER_NOTES_MB_NEXT_DRAFT_20261219-0121.md` |
| MB-ONE-001 | Change list on top of design state SL4, 17 Dec 2026 (slot 6, keep-outs, J101 pin tails) | `motherboard/ONE_LIST_MB_2026-12-17.md` |
| MB-BENCH-001 | Bench bring-up guide, draft 2 (plan; some lines older than SL8B) | `inspector/BENCH_BRINGUP_GUIDE_2026-12-16.md` |
| MB-CHK-002 | Inspector: decoupling, termination, bus loads, chip by chip | `inspector/MB_SL8-decoupling-termination_20261218-0150.md` |
| MB-CHK-003 | Inspector: grounding, noise, fast signals, pair lengths | `inspector/MB_SL8-grounding-noise-fast-signals_20261218-0252.md` |
| MB-CHK-004 | Inspector: rulings on the outside review | `inspector/MB_SL8B-outside-review-rulings_20261218-2130.md` |
| MB-CHK-005 | Inspector: slot 4 and slot 6 circuit checks (clock drivers, sync line, power budgets) | `inspector/MB_slot4-circuit-check_20261217-1019.md`, `inspector/MB_slot6-circuit-check_20261217-0636.md` |
| MB-CHK-006 | Inspector: lists and TDM timing | `inspector/MB_SL7A-list-check_20261217-1416.md` |
| MB-CHK-007 | Inspector: card plugged in turned | `inspector/MB_SL8A-turned-card_20261218-0545.md` |
| MB-CHK-009 | Checks of the SL8D test-import export and of the export after the real import: Gerbers, parts, nets, floating copper, export files | test-import check files on the work drive |
| MB-CHK-010 | Inspector: slot 1/2 reset lines and the sensor plug circuit | `inspector/MB_small-circuit-check_20261217-1900.md` |
| MB-CHK-011 | Inspector: spacing to 5 V and 12 V nets | `inspector/MB_SL8-spacing-5V-12V_20261217-2033.md` |
| MB-CHK-012 | Inspector: order without impedance control, quick view (stack-up kept, widths as drawn) | `inspector/MB_impedance-control-off_20261219-0508.md`, SHA-256 starts `d34cbce3` |
| MB-DS-001 | TPS62825 datasheet (TI) | `motherboard/datasheets_order/mb_fullcheck_20261217/C2650334_TPS62825.pdf` |
| MB-DS-002 | TPS22953 datasheet (TI; one datasheet for the DSQ and DQC packages, same pin order) | `motherboard/datasheets_order/mb_fullcheck_20261217/C2680343_TPS22953.pdf` |
| MB-DS-003 | XC6206 datasheet (Torex) | `motherboard/datasheets_order/mb_fullcheck_20261217/C5446_XC6206.pdf` |
| MB-DS-004 | AON6407 datasheet (AOS) | `motherboard/datasheets_order/mb_fullcheck_20261217/C13899_AON6407.pdf` |

## Colophon {-}

- **Document**: INC-MB-DS revision 1.4, Preliminary, 2026-12-19.
- **Source**: `docs_oshwlab/src/INC-MB-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1. The outline drawing is generated by a script from the outline Gerber coordinates, the hole list and the CPL.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Motherboard v1.0.0-rc.1 - Datasheet* (INC-MB-DS, revision 1.4). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this board were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation sessions under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviews and decides every design choice and takes responsibility for the content; he approves each release before it is published, and this revision was approved on 19 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets and design files, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.
