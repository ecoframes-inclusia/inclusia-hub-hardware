---
doc_id: INC-AIN-DS
title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Datasheet"
subtitle: "Three XLR inputs with 48 V phantom power, one headset microphone input and a TDM output for the Inclusia Hub"
doc_type: Datasheet
board: "Audio IN Card v1.0.0-rc.1 (three XLR inputs with 48 V phantom, one headset mic input, TDM output)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio IN Card v1.0.0-rc.1 (back silkscreen “INCLUSIA AUDIO IN CARD / REV A 2026-12”)"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio IN Card v1.0.0-rc.1” (schematic INC-AIN-SCH, PCB INC-AIN-PCB; a copy of the released design), https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Datasheet of the Audio IN Card v1.0.0-rc.1: features, block diagram, the 2 × 20 slot header pinout, the input
  connectors, the analogue input chain, the 48 V phantom supply, power, the TDM output, the I²C and expander
  maps, the ID record, ratings, power budget, thermal and mechanical data, test pads and the known limitations.
  Preliminary. Under development; no measured values.
keywords: [datasheet, Audio IN Card, microphone input, phantom power, P48, XLR, TLV320ADC5140, TDM, slot standard, audio description, assistive listening, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, with two review rounds (AI-assisted; REVIEW_r1.0.md) applied", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Second round of the second-model review (AI-assisted, with the BOM and the netlist; REVIEW_r1.1.md): microphone load corrected to about 2.2 kΩ, the ID write-protect path documented, test limits for 4.1 and the production test, CMRR, fault and headset-detect steps, phantom wording after resets, registers and terms. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Parts change (decision IN-22, from the hardware inspector's finding F6 on revision 1.1): R206 is 10 kΩ instead of 100 kΩ and D402/D432/D462 are BAT46W (LCSC C7420332) instead of B5819W, so that diode leakage cannot hold the converter in shutdown. The order files are BOM_v3 and CPL_v3 (D402/D432/D462 at 180° for JLCPCB's part model); the Gerber is unchanged. Design source named: the board in the Inclusia Hub EasyEDA project", by: Inclusia Hub design team, ecn: "IN-22"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, Audio IN card, Rev A, IN_card, PCB1_1, Board1, PCB1, EasyEDA project “Inclusia Audio IN card”, Audio_IN_card_RevA_y11_STEP.zip, SCH_Audio_IN_card_2026-12-14.pdf). The schematic PDF is a new export from the renamed design: title block and one note line per sheet only, no change to parts or connections. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Audio OUT Card and Power Board written as their official names. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order, review and approval dates removed; related documents at their new revisions; technical text changes: box with the safety notes of the README and the schematic; the test-pad warning gives TP1007 as up to about 80 V. No change to the board", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AIN-PB, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-AIN-AR, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-AIN-TP, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
  - {id: INC-AIN-BG, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

**Status: Preliminary. Under development; no measured values.** Every number carries a marker: [D] from a part datasheet or a design document, [C] calculated, [E] estimated, [T] a target or a plan. OPEN marks a value or a question the sources do not settle. Source names such as AIN-CALC are evidence IDs; Annex A lists them. Datasheets are cited by maker and part number.

> [!WARNING] **Safety notes for the Audio IN Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Phantom power (about 47 V) can harm unbalanced line equipment and some ribbon microphones. Switch it on only for a microphone that needs it.
> - The phantom lights show the command, not the voltage. After phantom is switched off, the XLR pins need about 11 to 13 s to fall below 5 V (calculated): wait 15 s and measure before you touch them or plug in other equipment.
> - Before the first power-up, measure TP1005 (V51) to GND without power: about 509 kΩ. Above 550 kΩ, do not apply 12 V (feedback resistor R319 open).
> - TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. P48 can stay up for several seconds after power-off.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

### Description

The Inclusia Hub Audio IN Card v1.0.0-rc.1 is a plug-in card for the Inclusia Hub, an open-source box for accessible cinema screenings (*one screening for everyone*). It brings live voices and line sound into the Hub: the microphone of an audio describer or an interpreter, a presenter's headset, or the programme sound of a mixing desk. The Hub mixes these sources and sends them to the audience through its other cards.

The card has three balanced inputs (IN1–IN3). They come from XLR sockets on the Hub's back panel through short shielded leads. Each input has 48 V phantom power that the Hub switches on per input, and a pad that a small relay switches, so the same socket takes a microphone or a line signal up to +24 dBu [D]. A fourth input (IN4) takes the electret microphone of a headset, with microphone bias [D]. A four-channel converter, the TI TLV320ADC5140 (U801), sends all four inputs to the Hub as digital audio on the slot's TDM A bus [D].

The card sits in slot S1 of the default box [D, slot standard v0.8.1 §10]. It is powered from the slot's 5 V; the slot's 12 V feeds the phantom supply only [D].

### Features

- Three balanced inputs on JST XH headers J501, J601 and J701, wired to back-panel XLR sockets: hot, cold and shield [D AIN-NET].
- 48 V phantom power (P48) per input, 45.9–48.4 V open circuit [C INC-AIN-AR], through 6.78 kΩ per leg [D AIN-NET]. Off at every start-up (short power dips: limitation 31); switched on one input at a time with a slow ramp (time constant about 1.07 s) [C AIN-CALC].
- Pad relay per input (Omron G6K-2F-Y, K501/K601/K701): de-energised = pad in, −23.2 to −24.4 dB for line levels up to +24 dBu; energised = direct, for microphones. The −23.2 to −24.4 dB is the loss from the XLR to the converter pin, with the converter input load; the requirements named a −20 dB pad [C AIN-PRE, D AIN-REQ].
- Input protection for hot-plugging with phantom power on: ferrites and 470 pF capacitors, 58 V TVS diodes, a 47 µF DC block, a pulse-rated series resistor, a 5 V TVS and two Schottky clamp stages before the converter [D AIN-NET].
- Headset microphone input IN4 on J801, with a 2.2 kΩ bias resistor from the converter's 2.75 V microphone bias, an ESD diode and a plug-detect line [D AIN-NET].
- Four-channel converter TLV320ADC5140: 2 V rms differential full scale (+8.2 dBu) at 0 dB gain, gain 0–42 dB, 108 dB dynamic range (typical, TI) [D TI SBAS892A].
- TDM A output to the Hub: target mode (the Hub drives the clocks), slots 0–3 by default; first release planned at 8 × 16 bit, 48 kHz, 6.144 MHz bit clock [T]; the hardware is laid out for 8 × 32 bit at 12.288 MHz [D AIN-REQ].
- Phantom supply on the card: 12 V eFuse TPS259470A (U301), boost converter LM51551 (U302) to 50.9 V, low-noise regulator TPS7A4001 (U303), three P-channel MOSFET switches [D AIN-NET].
- Card logic: I²C buffer TCA9517A (U102), I/O expander TCA9535 at 0x24 (U901), 5 V supervisor TPS3808 (U202), 3.3 V regulator TPS7A2033 (U201), ID EEPROM AT24CS02 (U101) [D AIN-NET].
- Two side-view LEDs (LED901, LED902) for light pipes to the back panel, and a lead connector (J902) for the IN3 panel LED: they show which inputs have phantom power switched on [D AIN-NET].
- 65.0 × 100.0 × 1.6 mm, 4 layers, ENIG; 295 parts to be placed by the factory on the top side, 21 positions not fitted (DNP) [D AIN-ORD].

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | What it does for the audience |
|---|---|
| Three XLR inputs with phantom power | Take the condenser microphone of an audio describer or an interpreter, so blind and partially sighted people can follow the film, and other listeners can follow a talk in their language |
| Pad relay | Takes the line sound of a mixing desk on the same socket, so the cinema's own programme sound can reach every listener's headphones, hearing aid or earbuds |
| Headset input IN4 | Takes a presenter's or an operator's headset microphone |
| Phantom off at every start-up | Designed so that a start-up or a re-plug never puts 48 V on equipment that the operator did not choose; after a short dip the firmware restores only the channels the operator chose (limitation 31) [D AIN-FW, AIN-DEC IN-20] |
| Hot-plug protection | Designed so that a cable plugged in or pulled out during a show does not damage the card [T]; no bench check yet |
| Light pipes and panel LED | Show at the back panel which inputs have phantom power on; the Hub's touchscreen shows the same state [D AIN-REQ] |
| ID memory | Tells the Hub what card it is and how much power it needs, so the Hub can budget its power ports [D] |
| Open hardware | A cinema, a school or a community group can build, repair and adapt the card |

### Block diagram

![Block diagram of the Audio IN Card inside a dashed card edge. On the left are the panel-lead ports J801 (headset input IN4), J501, J601 and J701 (XLR inputs IN1 to IN3) and J902 (IN3 panel LED), and the J101 power pins for 12 V, 5 V and the slot 3.3 V. On the right are the J101 signal pins: TDM A data out, bit clock and frame sync in, SYNC, the slot I²C bus, INT_N and the ID bus. In the top band the inputs pass protection and phantom feeds, pad relays and clamps to the four-channel converter U801, which sends digital audio to pin 38; the buffer U104 brings the clocks in. The middle band is the phantom supply from 12 V: eFuse U301, boost U302, regulator U303 and three phantom switches, whose output P48 goes up to the phantom feeds. The lower band holds the 3.3 V regulator U201 and the 5 V supervisor U202, fed from 5 V, and the control parts: I²C buffer U102, I/O expander U901, interrupt buffer U103, ID EEPROM U101 and the indicators. Thick lines are power, thin solid lines audio and TDM, dashed lines control. The text version below the figure gives the same content.](figures/block_diagram.svg)

Figure: Block diagram of the Audio IN Card. Power pins are drawn on the left and signal pins on the right; both belong to J101 {#fig-block}

**Text version.** Line styles: power thick, audio and TDM thin solid, control dashed. Some control links are written in the blocks instead of drawn: U202 SHDNZ to U801 and the phantom gate; U901 to the phantom switches, the pad relays and the LEDs; the J801 plug detect to U901.

- Inputs: J801 (headset IN4) → IN4 path (mic bias through 2.2 kΩ, ESD diode, 2.2 µF coupling, pseudo-differential) → converter input 4. J501, J601, J701 (XLR IN1–IN3 through a panel lead of up to 15 cm: hot, cold, shield) → protection and phantom feed (ferrites, 470 pF, 58 V TVS diodes, 47 µF DC block, 3 × 7.5 Ω per leg, 6.78 kΩ feed per leg) → pad relay K501/K601/K701 (off: pad of about −24 dB, the default; on: direct for microphones; 5 V coil, 21 mA) → clamps (5 V TVS, 2.2 µF, 1.2 kΩ + 1.0 kΩ, two BAT54S to ground and 3.3 V) → converter.
- Converter U801 (TLV320ADC5140, I²C 0x4E, mic bias 2.75 V, gain 0–42 dB) → TDM A slots 0–3 (the Hub sets the offset) → R108 220 Ω → J101 pin 38. J101 pins 12 and 35 (bit clock and frame sync; 6.144 MHz in the first release, 12.288 MHz planned) → buffer U104 (SN74LVC2G34, with Ioff) → converter.
- Phantom supply: J101 pin 15 (12 V, phantom only, ≤ 0.25 A) → eFuse U301 (TPS259470A, trip 0.42–0.56 A) → boost U302 (LM51551, V51 = 50.9 V, locks to SYNC 400 kHz from J101 pin 7) → regulator U303 (TPS7A4001, P48 about 47 V, ≤ 47 mA) → three phantom switches (P-MOSFETs, slow ramp) → PH1–PH3 to the phantom feeds.
- Logic power: J101 pins 2 and 4 (5 V, ≤ 0.3 A) → regulator U201 (TPS7A2033, 3.3 V, ≤ 45 mA, to U801 and the logic) and supervisor U202 (TPS3808; its SHDNZ holds U801 and phantom off); the 5 V also drives the three pad relay coils directly (21 mA each). J101 pins 1 and 17 (slot 3.3 V, ≤ 5 mA) → ID EEPROM U101 and side A of the I²C buffer U102, and the ID write-protect pull-up R101, which also reaches the expander pin P1.6 through R102 (INC-AIN-AR, back-powering).
- Control: J101 pins 3 and 5 (slot I²C; the Hub sets the speed) → buffer U102 (TCA9517A) → expander U901 (TCA9535, 0x24) and converter U801. U901 switches phantom power, the pad relays and the LEDs, reads the plug detect and status inputs, releases U202 through P1.4, and drives INT through U103 (open drain) to J101 pin 16 (INT_N). J101 pins 27 and 28 (ID bus, 100 kHz) → ID EEPROM U101 (AT24CS02, 0x50). Indicators: LED901 and LED902 (light pipes, IN1 and IN2) and J902 (lead to the IN3 panel LED).

### Compatibility {#sec-compat}

Table: What this datasheet revision applies to {#tab-compat}

| Item | Value |
|---|---|
| Board | Inclusia Hub Audio IN Card v1.0.0-rc.1. The silkscreen “INCLUSIA AUDIO IN CARD / REV A 2026-12” on the cards marks Audio IN Card v1.0.0-rc.1 (back side) [D] |
| This document | INC-AIN-DS revision 1.7 (Preliminary) |
| Order files | Gerber_PCB1_IN_card.zip, BOM_v3.csv and CPL_v3.csv; SHA-256 in @tab-orderfiles [D AIN-ORD] |
| Slot standard | Inclusia slot standard v0.8 / v0.8.1: pinout, supplies, ID record v1, mechanics [D] |
| Motherboard | Inclusia Hub motherboard with slots to v0.8.x; slot S1 in the default box plan, 12 V jumper fitted, SYNC on [D slot standard v0.8.1 §10] |
| Hub firmware | Not written (OPEN). The firmware brief AIN-FW and @sec-firmware describe the card driver [T] |
| Back panel and harness | XLR wiring, light pipes and the IN3 panel LED from the Enclosure design [D AIN-LAY]; the headset socket wiring (IN4) is OPEN (@sec-limitations) |

Table: SHA-256 of the order files {#tab-orderfiles}

| File | SHA-256 |
|---|---|
| Gerber_PCB1_IN_card.zip | `0da7a179d60acac6f027d25555c0c136f12dd97b5b5af64a4cb4ae99cd126f99` |
| BOM_v3.csv | `abe306892fc54eca3c291936d0ac7b10b4bb798301d3ae1ae3be0748355970fc` |
| CPL_v3.csv | `c3ae5090ad9237928d0ebb74e87ed581d7d600236ba6998d44d8c750e2501168` |

BOM_v3 and CPL_v3 are the first BOM and CPL plus the three relays K501, K601 and K701, added so that JLCPCB fits them, with R206 changed to 10 kΩ and D402/D432/D462 to BAT46W (decision IN-22, @sec-power) [D AIN-ORD, AIN-DEC]. CPL_v3 gives D402, D432 and D462 a rotation of 180°, because JLCPCB's model of the BAT46W (C7420332) is drawn the other way round; on the board the cathode stays on pad 1, at ADC_SHDNZ [D AIN-ORD].

### Identification

- Back silkscreen: “INCLUSIA AUDIO IN CARD”, “REV A  2026-12”, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0”, the EcoFrames gear mark and a QR code to the project's video channel [D AIN-GBR].
- Top silkscreen: 124 of the 316 part positions carry a printed designator; the others are hidden to keep the board readable. A builder finds the other parts by their centre in the placement file CPL_v3.csv, and the test pads and the empty positions in the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv` of this release (INC-AIN-BG, incoming inspection) [D AIN-GBR, AIN-ORD].
- ID EEPROM: AT24CS02 at 0x50 on the ID bus, with a factory serial number at 0x58 [D]. The record content is in @sec-idrecord.

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (order-set BOM and netlist) {#tab-conn}

| Ref | Part [D AIN-NET] | Purpose |
|---|---|---|
| J101 | 2 × 20 right-angle male header, 2.54 mm (LCSC C124369) | Slot connector to the motherboard, on the bottom edge; through-hole, fitted by JLCPCB [D AIN-ORD] |
| J501, J601, J701 | JST S3B-XH-A, 3 pins, 2.5 mm pitch, side entry (LCSC C157928) | IN1, IN2, IN3: leads to the back-panel XLR sockets (@sec-xlr); through-hole, fitted by JLCPCB |
| J801 | JST S3B-XH-A (LCSC C157928) | IN4: lead to the headset socket (@sec-j801) |
| J902 | JST SM02B-GHS-TB, 2 pins, 1.25 mm, side entry (LCSC C189893) | Lead to the IN3 panel LED (@sec-j902); SMD |
| TP1001–TP1016 | Bare pads (15; TP1008 does not exist) | Bring-up test points (@sec-testpads); not fitted |

The mating parts are not on the BOM: JST XHP-3 housings with XH crimp contacts (for example SXH-001T-P0.6, 28–22 AWG) for the XH headers [D JST XH catalogue, AIN-DSR], and a JST GHR-02V-S housing with SSHL-002T-P0.2 contacts for J902 [D AIN-ORD].

### J101 slot header {#sec-j101}

The header follows slot standard v0.8.1 in the Raspberry Pi 40-pin order. Pin 1 is at the front end of the card; the odd row (row A) is nearer the card plane [D]. Pin 1 has the square pad.

Type codes: P power, G ground, I input to the card (from the motherboard), O output from the card, IO both ways, OD open-drain output, A analogue, NC not connected. The slot standard names directions from the motherboard; this table names them from the card.

Table: J101 pin map; all entries [D] from the order-set netlist (AIN-NET) and slot standard v0.8.1 unless marked {#tab-j101}

| Pin | Name | Type | Voltage domain | Function | State at reset | Notes |
|---|---|---|---|---|---|---|
| 1 | 3V3_SLOT | P | Slot 3.3 V | Supply for U101 and the slot side (A) of U102 | On while the slot is powered | ≤ 5 mA in all; never joined to the card's own 3.3 V |
| 2 | 5V_SLOT | P | 5 V | Main card supply | Off until the motherboard enables the slot | Soft start about 1.9 ms on the motherboard |
| 3 | SLOT_SDA | IO | Slot 3.3 V | Slot I²C data, to U102 side A | High impedance | 4.7 kΩ pull-up on the motherboard; none on the card |
| 4 | 5V_SLOT | P | 5 V | As pin 2 | As pin 2 | – |
| 5 | SLOT_SCL | I | Slot 3.3 V | Slot I²C clock, to U102 side A | High impedance | As pin 3 |
| 6 | GND | G | – | Ground | – | – |
| 7 | SYNC_400K | I | 3.3 V logic | 400 kHz sync for the boost converter, through R109 100 Ω and C322 1 nF to the FET Q301 | Off until the ID record asks for it [D AIN-REQ] | AC-coupled; the boost free-runs without it (@sec-phantom) |
| 8 | NC | NC | – | Slot UART (pin 8), not used | – | Isolated pad |
| 9 | GND | G | – | Ground | – | – |
| 10 | NC | NC | – | Slot UART (pin 10), not used | – | Isolated pad |
| 11 | NC | NC | – | RESET_N, not used | – | Isolated pad |
| 12 | TDMA_BCLK | I | 3.3 V logic | TDM A bit clock, to U104 (SN74LVC2G34) input 1A, then R106 33 Ω to ADC BCLK | U104 input; Ioff, so no back-feed when the card is unpowered | Line to the slot rules: ≤ 60 mm, ≤ 20 pF [D AIN-LAY] |
| 13 | NC | NC | – | BOOT_N, not used | – | Isolated pad |
| 14 | GND | G | – | Ground | – | – |
| 15 | 12V_SLOT | P | 12 V | Phantom supply only, through the eFuse U301 | Off until the Hub switches 12 V on (jumper fitted) | – |
| 16 | INT_N | OD | Motherboard pull-up | Interrupt to the Hub: U103 (SN74LVC1G07) passes the expander INT | Released unless the expander INT is low | 10 kΩ pull-up on the motherboard (motherboard design answer, AIN-PRE); none on the card |
| 17 | 3V3_SLOT | P | Slot 3.3 V | As pin 1 | As pin 1 | – |
| 18 | NC | NC | – | TDM B bit clock, not used | – | Isolated pad |
| 19 | NC | NC | – | Slot SPI, not used | – | Isolated pad |
| 20 | GND | G | – | Ground | – | – |
| 21 | NC | NC | – | Slot SPI, not used | – | Isolated pad |
| 22 | NC | NC | – | TDM B frame sync, not used | – | Isolated pad |
| 23 | NC | NC | – | Slot SPI, not used | – | Isolated pad |
| 24 | NC | NC | – | Slot SPI, not used | – | Isolated pad |
| 25 | GND | G | – | Ground | – | – |
| 26 | NC | NC | – | Slot SPI, not used | – | Isolated pad |
| 27 | ID_SDA | IO | Slot 3.3 V | ID bus data, U101 SDA | High impedance | 4.7 kΩ pull-up on the motherboard |
| 28 | ID_SCL | I | Slot 3.3 V | ID bus clock, U101 SCL | High impedance | As pin 27 |
| 29 | NC | NC | – | TDM B DOUT, not used | – | Isolated pad |
| 30 | GND | G | – | Ground | – | – |
| 31 | NC | NC | – | TDM C, not used | – | Isolated pad |
| 32 | NC | NC | – | TDM C, not used | – | Isolated pad |
| 33 | NC | NC | – | TDM C, not used | – | Isolated pad |
| 34 | GND | G | – | Ground | – | – |
| 35 | TDMA_WS | I | 3.3 V logic | TDM A frame sync, to U104 input 2A, then R107 33 Ω to ADC FSYNC | As pin 12 | As pin 12 |
| 36 | NC | NC | – | TDM C DIN, not used | – | Isolated pad |
| 37 | NC | NC | – | AUX1, not used | – | Isolated pad |
| 38 | TDMA_DIN | O | Card 3.3 V (ADC IOVDD) | TDM A data to the Hub: ADC SDOUT through R108 220 Ω | High impedance: ADC held in shutdown | No card pull-down; the motherboard's DIN input has a 100 kΩ pull-down [D AIN-REV B6] |
| 39 | PRES_N | G | – | Card present: tied to ground | – | Pull-up on the motherboard |
| 40 | NC | NC | – | TDM A DOUT, not used | – | Isolated pad |

In all, 14 pins carry signals or power, 8 are ground (including PRES_N) and 18 are not connected. The hardware inspector (AI-assisted) confirmed that the 18 unused pads are isolated [D AIN-INS].

### Input connectors J501, J601, J701 (XLR harness) {#sec-xlr}

Each balanced input uses one shielded pair of up to 15 cm from a chassis XLR socket on the back panel to a JST XH header on the card. XLR pin 1 is bonded to the chassis at the socket, and the cable shield is connected at the XLR end only [D AIN-LAY].

Table: J501 (IN1), J601 (IN2), J701 (IN3) pin map [D AIN-NET] {#tab-xlr}

| Pin | Name (IN1) | Type | Voltage domain | Function | State at reset | Notes |
|---|---|---|---|---|---|---|
| 1 | IN1_HOT | A | Audio; up to the P48 rail when phantom is on | Hot leg, from XLR pin 2 | Phantom off; the pad relay is de-energised (pad in) | IN2 and IN3 use the same pins on J601 and J701 |
| 2 | IN1_COLD | A | As pin 1 | Cold leg, from XLR pin 3 | As pin 1 | – |
| 3 | IN1_SHLD | G | – | Cable shield at the card end: C501 4.7 nF C0G to ground (RF only) | – | DC link R501 0 Ω is not fitted (DNP); the shield is grounded at the XLR end |

The header is rated 3 A, 250 V and −25 to +85 °C, including self-heating [D JST XH catalogue]. It mates with a JST XHP-3 housing.

### J801 headset microphone (IN4) {#sec-j801}

Table: J801 pin map [D AIN-NET] {#tab-j801}

| Pin | Name | Type | Voltage domain | Function | State at reset | Notes |
|---|---|---|---|---|---|---|
| 1 | HS_MIC | A | Microphone bias, 2.75 V through 2.2 kΩ | Electret microphone signal and bias: R802 2.2 kΩ from MICBIAS, ESD diode D801, C811 2.2 µF to IN4P (U801 pin 12) | Bias off (converter in shutdown) | Bias at the plug 2.2–2.6 V [D AIN-TST] |
| 2 | HS_MGND | G | – | Microphone ground: R803 0 Ω to ground; C812 2.2 µF to IN4M (U801 pin 13), pseudo-differential | – | R803 can become a resistor (next version, or fitted by a third party) if the headset wiring needs it [D AIN-REV Q5, AIN-DEC] |
| 3 | HS_DET | I | Card 3.3 V | Plug detect to expander P1.3; R804 100 kΩ pull-up, ESD diode D802 | Pulled high | Meaning depends on the headset socket wiring (OPEN) |

### J902 IN3 panel LED {#sec-j902}

IN3 has no light pipe. A 3 mm diffused red LED in the back panel shows its phantom state. It connects through a twisted lead of about 180 mm to J902 [D AIN-ORD].

Table: J902 pin map [D AIN-NET] {#tab-j902}

| Pin | Name | Type | Voltage domain | Function | State at reset | Notes |
|---|---|---|---|---|---|---|
| 1 | LED3_A | O | Card 3.3 V | LED anode (+), from expander P1.0 through R923 470 Ω | Low (LED off; R909 10 kΩ pull-down) | Mating housing JST GHR-02V-S |
| 2 | GND | G | – | LED cathode (−) | – | – |

The connector opens toward the rear edge; the mated height is 4.35 mm [D AIN-DEC IN-12], well inside the ≤ 12 mm component-side limit [D slot standard v0.8.1 §3]. The wires leave parallel to the card toward the rear, in the IN3 lead lane above the input leads; keep that lane free of other parts and leads [D AIN-DEC]. Plug the IN3 lead into the card before the card in slot S2 goes in [D AIN-ORD].

### Test pads {#sec-testpads}

The test pads are bare copper rectangles (Keystone 5017 land) and are not fitted (DNP) [D AIN-NET]. Positions are card coordinates in mm (@sec-mechanical): card y is the Mid X column and card z the Mid Y column of the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv`. The test pads are not in CPL_v3.csv, which lists only the fitted parts. INC-AIN-TP and INC-AIN-BG call the same axes x and y.

Table: Test pads (order-set placement file; nets from the netlist) [D] {#tab-tp}

| Pad | Net | Position y, z (mm; x, y in the placement files) | Use |
|---|---|---|---|
| TP1001 | 5V_SLOT | 26.75, 88.50 | Slot 5 V |
| TP1002 | 3V3 | 4.75, 61.50 | Card 3.3 V |
| TP1003 | 3V3_SLOT | 53.50, 12.00 | Slot 3.3 V |
| TP1004 | 12V_F | 8.25, 97.25 | 12 V after the eFuse |
| TP1005 | V51 | 26.75, 91.50 | Boost output, about 51 V |
| TP1006 | P48 | 25.75, 95.50 | Phantom rail, about 47 V |
| TP1007 | BST_SW | 18.90, 81.00 | Boost switch node: oscilloscope only, with a short ground spring |
| TP1009 | SYNC_400K | 57.50, 9.25 | Slot sync |
| TP1010 | GND | 49.75, 76.25 | Ground |
| TP1011 | GND | 49.75, 81.25 | Ground |
| TP1012 | 12V_SLOT | 59.50, 13.25 | Slot 12 V, before the eFuse |
| TP1013 | 5V_F | 59.25, 19.00 | 5 V after the 10 Ω filter |
| TP1014 | 12V_OK | 31.75, 88.50 | 12 V status divider |
| TP1015 | P48_OK | 30.75, 92.50 | P48 status divider |
| TP1016 | EFUSE_FLT_N | 34.75, 91.50 | eFuse fault flag, low = fault |

TP1008 was removed; probe ADC_SHDNZ at R206 pin 1 or U202 pin 6 [D AIN-DEC]. Some nets have no pad: the supervisor sense node (probe at C205), INT_N (U103 pin 4) and the card-side I²C lines (probe at the pull-ups R103 and R104) [D AIN-TST].

> [!WARNING] TP1005 and TP1006 carry about 47–51 V. TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. Keep the probe ground short and do not bridge them to nearby pads.

## Specifications {#sec-specs}

### Absolute maximum ratings

These are the lowest part ratings on each path. The card has no card-level rating of its own.

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Limit | Source |
|---|---|---|
| Slot 5 V (pins 2, 4) | 6.5 V | [C] lowest rating on the 5 V path: TPS7A2033 input 6.5 V [D TI SBVS338H]; relay coil 7.5 V, short-term only [D Omron G6K] |
| Slot 12 V (pin 15) | 28 V at the eFuse input | [D TI TPS25947xx, SLVSFC9C]; the card-level limit with the other 12 V parts is OPEN. The eFuse switches the card's 12 V off above 15.8–17.0 V [C INC-AIN-AR] |
| Slot 3.3 V (pins 1, 17) | 6.25 V | [C] AT24CS02 supply 6.25 V [D Microchip DS20006330A]; TCA9517A supply 7 V [D TI SCPS245E] |
| Slot I²C, pins 3 and 5 | −0.5 to 7 V | [D TI TCA9517A, SCPS245E] |
| ID bus, pins 27 and 28 | −1.0 to +7.0 V | [D Microchip AT24CS02] |
| TDM A, SYNC and INT_N pins (7, 12, 16, 35) | OPEN: the SN74LVC2G34, SN74LVC1G07 and FDV301N limits are not in the design records used here. Drive them only from the slot's 3.3 V logic | – |
| TDM A DIN, pin 38 (ADC SDOUT through 220 Ω) | −0.3 V to IOVDD + 0.3 V at the ADC pin | [D TI SBAS892A §7.1] |
| Converter analogue inputs (inside the card) | −0.3 V to AVDD + 0.3 V | [D TI SBAS892A §7.1]; held by the clamps (@sec-analog) |
| Expander inputs, among them 12V_OK (P1.1) and P48_OK (P1.2) (inside the card) | −0.5 to 6 V absolute; up to 5.5 V in operation (5 V tolerant ports) | [D TI TCA9535, SCPS201F]. 12V_OK reaches at most about 4.84 V, just before the eFuse cuts off at 17.0 V; P48_OK at most about 3.45 V [C INC-AIN-AR]. With the card 3.3 V off and 12 V on, TI gives no input rating (OPEN; bench test 1.6b) |
| XLR input pins, phantom on or off | OPEN: no external voltage limit is rated. The inputs are designed for hot-plugging with phantom power on [T] | AIN-PRE, simulation D |
| Relay ambient | −40 to +70 °C | [D Omron G6K] |
| JST XH header | −25 to +85 °C, 250 V | [D JST XH catalogue] |

### ESD and handling

- The converter U801 and the boost controller U302 are rated ±2000 V HBM and ±500 V CDM [D TI SBAS892A, TI LM5155x]. The ratings of the other parts are not collected here (OPEN). Handle the card at an ESD-safe bench.
- The headset lines have ESD diodes (D801 on HS_MIC, D802 on HS_DET) [D AIN-NET]. The XLR inputs have TVS diodes on both legs (@sec-analog). The slot pins have no ESD parts; the card is meant to sit inside the closed box.
- The design targets IEC 61000-4-2 at the XLR and headset contacts [T AIN-REQ]. OPEN: bench test 3.8.
- The phantom rail holds about 47 V on 47 µF capacitors. Switch phantom power off and wait before you touch the input chain (@sec-phantom).

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Value | Source |
|---|---|---|
| Slot 5 V at the card | 4.73–5.12 V | [D AIN-REQ]. The slot standard gives 5.06 V normal and up to 5.96 V if a converter fails; the card is designed to survive 5.96 V [D slot standard v0.8.1, C AIN-CALC] |
| Slot 12 V at the card | 11.7–12.3 V | [D AIN-REQ]. The eFuse turns on at 10.1–10.8 V [C INC-AIN-AR]; the boost starts at 8.4–9.6 V [C AIN-PRE] |
| Slot 3.3 V | From the slot; card draw ≤ 5 mA | [D slot standard v0.8.1] |
| SYNC_400K | 3.3 V logic, 360–440 kHz, 37–65 % duty | [D AIN-REQ]; optional |
| Room temperature | Up to 35 °C with the fan on (design case for the heat rule) | [D slot standard v0.8.1 §9] |
| Phantom load | Up to 10 mA per microphone | [D AIN-REQ, IEC 61938] |
| Line input level | Up to +24 dBu with the pad in | [D AIN-REQ] |
| Input level without the pad | Target about +6 dBu or more before clipping [T AIN-REQ]; by calculation 0 dBFS at about +9.7 to +10.7 dBu at the XLR, 0 dB gain, low-impedance source [C INC-AIN-AR] | [T AIN-REQ; C INC-AIN-AR] |

### Tested characteristics

None yet. The bench test plan INC-AIN-TP lists the tests and limits.

### Characteristics by design {#sec-bydesign}

Table: Characteristics by design (not measured) {#tab-bydesign}

| Parameter | Value | Source |
|---|---|---|
| Converter full scale | 2 V rms differential = +8.2 dBu at 0 dB gain | [D TI SBAS892A] |
| Converter gain | 0–42 dB | [D TI SBAS892A] |
| Converter input impedance setting | 10 kΩ on each input pin (INxP and INxM), typical | [D AIN-FW; TI SBAS892A] |
| Converter dynamic range, SNR, THD+N (typical, 10 kΩ input, 0 dB gain) | 108 dB, 107 dB (DRE off), −98 dB | [D TI SBAS892A] |
| Dynamic range of the 16-bit TDM transport in release 1 | About 96 dB | [C AIN-REQ] |
| Equivalent input noise at 42 dB gain | About −111 dBu A-weighted | [E AIN-REQ, read from a TI plot] |
| Pad attenuation (pad in), XLR to converter pin | −23.2 to −24.4 dB (the requirements named −20 dB) | [C AIN-PRE, D AIN-REQ] |
| +24 dBu line at the converter, pad in | +0.8 dBu (about 7 dB below full scale) | [C AIN-PRE] |
| Microphone load (pad out) | About 2.2 kΩ differential at the lowest converter input impedance (7 kΩ per pin); about 2.3 kΩ at the typical 10 kΩ per pin. This includes the pad divider, which stays connected in mic mode | [C INC-AIN-AR, AIN-NET] |
| Low-frequency response | −2.4 dB at 20 Hz, −0.67 dB at 40 Hz; within ±0.5 dB only from about 40–50 Hz up | [C AIN-CALC, INC-AIN-AR] |
| Phantom open-circuit voltage | 45.9–48.4 V, nominal 47.15 V (IEC 61938: 48 ± 4 V) | [C INC-AIN-AR, D AIN-REQ] |
| Phantom feed resistance | 6.78 kΩ per leg (3 × 2.26 kΩ, 0.1 %) | [D AIN-NET] |
| Phantom current into a shorted leg | ≤ 7.15 mA; ≤ 14.3 mA per channel with both legs shorted | [C AIN-CALC, INC-AIN-AR] |
| Phantom switch-on ramp | Time constant about 1.07 s; gate drive −9.5 to −10.4 V by calculation over the P48 window (test limit −9.4 to −10.4 V) | [C AIN-CALC, INC-AIN-AR] |
| Phantom off: XLR pins below 5 V | Target 10 s [T]; by calculation 11–13 s with the 47 kΩ bleeders, so wait at least 15 s and measure before touching the pins | [T AIN-TST; C INC-AIN-AR; D AIN-DEC IN-18] |
| Converter pin during a hot-plug short with phantom on | ≥ −0.218 V (limit −0.3 V) | [C AIN-PRE, simulation] |

### Power consumption {#sec-current}

Table: Power budget {#tab-current}

| Rail | Case | Current | Source |
|---|---|---|---|
| 5 V | Before the Hub's “go” (ID read, converter in reset), with in-rush | ≤ 166 mA; steady ≤ 50 mA | [C AIN-CALC, AIN-TST]; slot limit before ID ≤ 0.35 A [D slot standard] |
| 5 V | Busy: converter on, three relays energised, LEDs on | 109 mA | [C AIN-CALC] |
| 5 V | ID record values: busy / peak | 120 mA / 300 mA | [D AIN-CALC §8.4] |
| 5 V | One relay coil | 21.1 mA (237 Ω) | [D Omron G6K] |
| 12 V | Three phantom channels into 10 mA microphones | about 179 mA with the channel bleeders (163 mA without them) | [C INC-AIN-AR; AIN-CALC] |
| 12 V | All six legs shorted (worst case) | about 227 mA without the channel bleeders; about 242 mA with them, about 3 % under the budget | [C AIN-PRE, AIN-CALC; INC-AIN-AR] |
| 12 V | Card budget / motherboard allowance | 0.25 A / 0.30 A | [D AIN-REQ (project lead)], [D slot standard v0.8.1] |
| 12 V | ID record values: busy / peak | 180 mA / 250 mA | [D AIN-CALC §8.4] |
| 12 V | eFuse current limit | 0.416–0.562 A | [C AIN-CALC §9] |
| Slot 3.3 V | EEPROM and the slot side of the I²C buffer | ≤ 5 mA | [D slot standard v0.8.1] |
| Card 3.3 V | All loads (converter, expander, buffers, LEDs) | ≤ 45 mA | [C AIN-LAY] |

### Timing

Table: Timing {#tab-timing}

| Parameter | Value | Source |
|---|---|---|
| Slot 5 V soft start (motherboard) | About 1.9 ms | [D slot standard v0.8.1] |
| Slot 12 V ramp (motherboard) | 12–18 ms (≥ 10 ms) | [D slot standard v0.8.1] |
| Supervisor threshold on 5 V | Falling 4.11–4.44 V; rising ≤ 4.57 V; nominal 4.27 V | [C INC-AIN-AR; AIN-CALC §9] |
| Supervisor release delay | 12–28 ms | [D TI TPS3808, AIN-REV] |
| eFuse auto-retry after a fault | About 110 ms | [D TI TPS25947xx] |
| Phantom channels switched on | One at a time, ≥ 1.5 s apart | [D AIN-FW (project lead)] |
| Wait after a phantom switch before pad out | ≥ 3 s | [D AIN-FW] |
| Relay operate / release | ≤ 3 ms each | [D Omron G6K] |
| Clock-to-output at the slot pin, 12.288 MHz (BCLK in to DIN out) | 33 ns with 20 pF on DIN, 52 ns with 60 pF (buffer, converter 18 ns at 25 °C and 20 pF, 220 Ω into the DIN load), against a 49 ns budget. The motherboard DIN load at the S1 pin is about 10 pF [E AIN-DEC], so about 33 ns or less is expected (@sec-limitations) | [C INC-AIN-AR; D TI SBAS892A; E AIN-DEC] |
| Converter off before it may power up again | ≥ 100 ms | [D AIN-FW] |

### Audio characteristics

No audio value is measured. The bench targets are:

- THD ≤ −70 dB (0.03 %) at 1 kHz, +4 dBu, line mode [T AIN-CALC, set by the project lead]. Release 1 sends TDM at 8 × 16 bit, 6.144 MHz [D AIN-DEC]. In that format, line mode at +4 dBu is quantisation-limited at about −70 dB THD+N, at the target with no margin; mic mode meets it easily: +4 dBu reaches the converter at −27.4 to −28.6 dBFS through the pad [C INC-AIN-AR, INC-AIN-TP; D AIN-DEC IN-20]. No extra gain is used to chase it, because the pad's headroom is kept for +24 dBu sources;
- CMRR ≥ 50 dB with the pad in and 60 dB in microphone mode [T AIN-DEC IN-07]; the pad-mode worst case by calculation is about 40 dB (39.1–40.5 dB), below this target [C INC-AIN-AR] (OPEN, bench);
- frequency response: −3 dB point at 20 Hz or below; ±0.5 dB from about 40–50 Hz to 20 kHz, because at 20 Hz the response is −2.4 dB by calculation [T AIN-REQ; C AIN-CALC]. The requirement's 20 Hz–20 kHz ± 0.5 dB cannot hold at 20 Hz together with the −3 dB point (@sec-bydesign);
- crosstalk ≤ −80 dB, phantom noise ≤ 10 µV rms differential [T AIN-REQ].

Estimated distortion from the clamp leakage: −87 dB at a 55 °C card, −77 dB at 70 °C [C AIN-CALC].

### Typical characteristics

None yet (Annex B).

## Analogue inputs {#sec-analog}

### Input chain per channel

All three balanced inputs are the same. IN1 parts are listed; IN2 uses 6xx and IN3 uses 7xx (for example R511 → R611 → R711). The converter inputs are IN1P/IN1M (U801 pins 6/7), IN2P/IN2M (8/9) and IN3P/IN3M (10/11) [D AIN-NET].

Table: Input chain of IN1, from the XLR side to the converter (hot leg / cold leg) [D AIN-NET, BOM_v3] {#tab-chain}

| Stage | Parts (hot / cold) | Value | Purpose |
|---|---|---|---|
| 1 Entry | J501.1 / J501.2 | – | Hot and cold legs from the XLR (pins 2 and 3) |
| 2 RF filter | FB510 / FB540, ferrite Sunlord GZ1608D601TF; C510 / C540 to ground | 470 pF C0G 250 V | Keep RF out of the input |
| 3 Surge clamp | D510 / D540 SMBJ58CA, bidirectional TVS to ground | 58 V class | Hot-plug and phantom-short transients |
| 4 Phantom feed | R510 / R540 0 Ω links from the feed strings R405–R407 / R408–R410 | 3 × 2.26 kΩ 0.1 % per leg | P48 to the microphone |
| 5 DC block | C511 / C541 aluminium electrolytic, JIERR RV63V47M6X8, “+” toward the XLR | 47 µF 63 V | Keeps the 48 V off the circuit side |
| 6 Series resistor | R511–R513 / R541–R543, Vishay CRCW1206 HP (pulse-rated) | 3 × 7.5 Ω = 22.5 Ω | Limits the surge current |
| 7 Pad selector | K501, Omron G6K-2F-Y DC5: common = node A; de-energised contact = pad tap; energised contact = direct | Pad: R514 / R544 4.3 kΩ 0.1 % series, R516 / R546 470 Ω 0.1 % shunt | Pad in (line) or direct (microphone) |
| 8 Node A clamp | D511 / D541 SMF5.0CA to ground; R517 / R547 discharge resistor | 5 V TVS; 2.2 kΩ | Second surge stage |
| 9 Coupling | C512 / C542 X7R 1206 | 2.2 µF 50 V | Blocks DC from the converter |
| 10 Clamp B | R518 / R548; D512 / D542 BAT54S to ground and 3.3 V | 1.2 kΩ | First Schottky clamp |
| 11 Clamp P | R519 / R549; D513 / D543 BAT54S | 1.0 kΩ | Holds the converter pin inside its rating |
| 12 Converter | U801 IN1P (pin 6) / IN1M (pin 7) | Input impedance setting 10 kΩ | Conversion |
| Shield | J501.3 → C501 to ground; R501 0 Ω to ground not fitted | 4.7 nF C0G | RF ground of the shield at the card end |

The relay coil is driven from expander bit MIC1 through Q501 (MMBT3904, 1 kΩ base resistor R502), with D501 (1N4148W) across the coil; coil “+” is pin 1 on 5V_SLOT [D AIN-NET].

### Pad and microphone modes

- **Pad in (relay off, the reset state):** node A sits on the pad tap. A +24 dBu line arrives at the converter at about +0.8 dBu [C AIN-PRE]. This is the safe default: a loud line plugged in before set-up cannot overdrive the converter [D AIN-CALC].
- **Pad out (relay on):** node A connects directly; the microphone sees about 2.2 kΩ differential at the lowest converter input impedance, about 2.3 kΩ at the typical one; the pad divider stays connected in this mode [C INC-AIN-AR]. The converter gain sets the level.
- The converter gain may only change while that channel is powered down; the firmware mutes the channel during a pad or gain change [D AIN-FW].

### IN4 headset path

HS_MIC gets the converter's microphone bias (2.75 V) through R802 2.2 kΩ, with D801 (H5VND5B) to ground. C811 and C812 (2.2 µF each) couple the microphone signal and the microphone ground to IN4P and IN4M, so the input is pseudo-differential [D AIN-NET, AIN-CALC]. The converter has no detection of a microphone bias fault [D TI SBAS892A, AIN-DSR].

### Protection design

The input chain is designed for a cable plugged in or pulled out while phantom power is on, and for a phantom-powered leg shorted to the shield. In the simulation of these cases the converter pin stays at or above −0.218 V, against its −0.3 V limit; the series resistor takes 49.9 mJ (64 % of its pulse curve) and the node-A TVS 16.9 mJ [C AIN-PRE]. TI gives no injection-current rating for the converter inputs, so the design keeps to the voltage limit [D AIN-DSR]. The margin is small (@sec-limitations).

## Power {#sec-power}

### Power tree

Table: Card rails {#tab-rails}

| Rail | From | Made by | Feeds | Source |
|---|---|---|---|---|
| 5V_SLOT | J101 pins 2, 4 | Motherboard | 5V_F filter, relay coils, supervisor sense, 2.2 kΩ bleeder R201 | [D AIN-NET] |
| 5V_F | 5V_SLOT | R202 10 Ω + C203 10 µF | U201 input | [D AIN-NET] |
| 3V3 (card) | 5V_F | U201 TPS7A2033, 3.3 V, 300 mA class | ADC AVDD and IOVDD, TCA9535, TCA9517A side B, SN74LVC1G07, SN74LVC2G34, TPS3808, LEDs; bleeder R203 6.8 kΩ | [D AIN-NET, AIN-CALC] |
| 3V3_SLOT | J101 pins 1, 17 | Motherboard | U101 and U102 side A only (≤ 5 mA) | [D AIN-NET] |
| 12V_SLOT → 12V_F | J101 pin 15 | U301 eFuse | Boost U302 and the 12V_OK divider | [D AIN-NET] |
| V51 | 12V_F | U302 LM51551 boost | U303 | [D AIN-NET] |
| P48 | V51 | U303 TPS7A4001 | Phantom switches; bleeder R323 47 kΩ | [D AIN-NET] |
| PH_SW1–3 | P48 | Q401 / Q431 / Q461 | Feed strings of IN1–IN3; bleeders R411 / R441 / R471 47 kΩ | [D AIN-NET] |

The supervisor U202 (TPS3808G01) senses 5V_SLOT through R204 100 kΩ and R205 10 kΩ + R208 470 Ω (nominal 4.27 V) [D AIN-NET, C AIN-CALC]. Its open-drain output drives ADC_SHDNZ (R206 10 kΩ pull-up), so the converter is held in shutdown when 5 V is low. R206 was 100 kΩ in the first design; it was lowered to 10 kΩ, and the gate diodes D402/D432/D462 were changed to the low-leakage BAT46W, so that their reverse leakage cannot hold ADC_SHDNZ below the converter's 2.0 V input-high level, also in a warm box (decision IN-22; INC-AIN-AR, converter shutdown line) [D AIN-DEC, C INC-AIN-AR]. Its manual-reset input comes from expander P1.4, with R207 10 kΩ to ground, so the converter also stays in shutdown until the firmware releases it [D AIN-NET].

All capacitors on the 5 V rails are rated for at least 10 V [D AIN-CALC], so a 5.96 V converter fault on the motherboard does not over-stress them. The 5 V input capacitance is 20.1 µF on the 5 V rails, or 33.8 µF counting the 13.7 µF on 3V3 that the soft-started 3.3 V regulator charges during the ramp; both are below the slot limit of 47 µF. A further 22.2 µF behind the converter's internal regulator charges only when the firmware wakes the converter. Whether capacitance behind a regulator counts towards the limit is OPEN [C INC-AIN-AR].

### Phantom supply {#sec-phantom}

Table: Phantom supply chain {#tab-phantom}

| Block | Parts | Key values | Source |
|---|---|---|---|
| 12 V eFuse | U301 TI TPS259470A | Current limit 0.416–0.562 A (R304 6.8 kΩ); on at 10.1–10.8 V, off above 15.8–17.0 V (R301 470 kΩ / R302 22 kΩ / R303 39 kΩ); dV/dt C303 4.7 nF; timer C302 1 nF; auto-retry about 110 ms; blocks reverse current; fault flag to P1.5 | [D AIN-NET, C AIN-CALC, D TI] |
| Boost | U302 TI LM51551; L301 330 µH (SMDRI127-331MT, 12 × 12 × 7 mm); Q302 IRLML0100; D301 SS1H10; R315 0.10 Ω | V51 50.9 V (R319 499 kΩ / R320 10 kΩ, 0.1 %); free-run 325–450 kHz, about 388 kHz nominal (R312 56 kΩ); current limit 0.93–1.07 A; duty 0.779; efficiency 91 %; start 8.4–9.6 V; soft start C309 470 nF; output 3 × 2.2 µF 100 V | [D AIN-NET, C AIN-PRE, AIN-CALC] |
| Sync | Q301 FDV301N on the UVLO tap; R109 100 Ω, C322 1 nF, R311 10 kΩ, D303 B5819W | Locks to the 400 kHz SYNC; if SYNC stops, or sticks high or low, the boost free-runs | [D AIN-NET, AIN-REV B8] |
| Regulator | U303 TI TPS7A4001 | P48 45.9–48.4 V (R321 392 kΩ / R322 10 kΩ, 0.1 %; nominal 47.15 V with the typical reference); C321 10 nF output-to-feedback; output 4 × 2.2 µF 100 V; D302 BAT46WJ output-to-input (the regulator's reverse diode); current limit 51 mA minimum (given at 7–9 V input) and 309 mA typical, largely independent of the output voltage; the worst-case load is about 47 mA | [D AIN-NET, C AIN-PRE, AIN-REV D1, D TI SBVS162B §7.3.1, AIN-DEC] |
| Switches (× 3) | Q401 / Q431 / Q461 ZXMP10A13F; level shift Q402 / Q432 / Q462 MMBT5551; gate network R401 20 kΩ, R402 75 kΩ, R403 470 kΩ, C401 2.2 µF, zener D401 BZT52C12 | Gate −9.5 to −10.4 V by calculation (test limit −9.4 to −10.4 V); ramp time constant about 1.07 s, turn-off about 1.1 s | [D AIN-NET, C AIN-CALC] |
| Brown-out gate | D402 / D432 / D462 BAT46W (low-leakage Schottky) from ADC_SHDNZ to each level-shift base | While the supervisor holds the converter in reset, the switch gates discharge with a time constant of about 1.1 s (R401 + R403 into C401): phantom goes off after about 1–2 s of reset; a shorter 5 V dip leaves it on | [D AIN-NET, AIN-REV B5; C INC-AIN-AR] |
| Feeds | R405–R410, R435–R440, R465–R470: 3 × 2.26 kΩ 0.1 % per leg | 6.78 kΩ per leg | [D AIN-NET] |
| Status | 12V_OK: R306 100 kΩ / R307 39 kΩ from 12V_F to P1.1; P48_OK: R324 100 kΩ / R325 7.5 kΩ to P1.2 | 12V_OK reads 1 above about 8.2 V; P48_OK above about 33 V | [C, expander input high at 0.7 × VCC, AIN-REV Q8] |

> [!CAUTION] Phantom power can harm some unbalanced line equipment and some ribbon microphones. Switch it on only for an input with a microphone that needs it. After it is switched off, the XLR pins take about 11–13 s to fall below 5 V (target 10 s): wait at least 15 s and measure before you touch them [C INC-AIN-AR; T AIN-TST; D AIN-DEC IN-18].

### Power-up and safe state

1. The motherboard switches 5 V on. With the expander unconfigured, its pins are inputs and the 10 kΩ pull-downs hold phantom off, the relays off (pad in) and the LEDs off. P1.4 low keeps the supervisor in reset, so the converter stays in shutdown [D AIN-NET, AIN-REV].
2. The Hub reads the ID record, opens the I²C branch and, when the record asks for it, switches 12 V on and starts SYNC [D AIN-FW, slot standard v0.8.1].
3. The firmware writes the expander outputs to 0 before it makes them outputs, releases the converter through P1.4, and sets up the converter [D AIN-FW].
4. Phantom power is switched on only by a user action, one input at a time [D AIN-FW].

The hardware never switches phantom on after a reset, a re-plug or a brown-out: the pull-downs and the supervisor gate (D402/D432/D462) hold it off [D AIN-FW, AIN-REV B5]. At boot and after an expander reset it stays off until the user switches it on. After a converter reset with the card still powered, the firmware switches every channel off, sets the converter up again and switches the stored channels back on with the staggered start [D AIN-DEC IN-20]. A 5 V dip shorter than about 1 s does not switch phantom off either: the switch gates hold their charge through it, and the channels that were on stay on (@sec-limitations, item 31).

### Protection

- 12 V: the eFuse limits the current to 0.416–0.562 A, turns off above 15.8–17.0 V, blocks reverse current and retries after about 110 ms [C AIN-CALC, D TI]. Its limit can exceed the motherboard's allowance (@sec-limitations, item 12).
- Boost: cycle-by-cycle current limit 0.93–1.07 A [C AIN-CALC]. Removing the 0 Ω link R318 removed one way to open the feedback divider [D AIN-REV B7]. An open R319 (499 kΩ, 0603) would still run the boost without feedback, and there is no separate over-voltage clamp (OPEN, @sec-limitations) [D AIN-REV B7, INC-AIN-AR].
- Regulator: D302, the reverse diode across U303, keeps the output from rising above the input when the boost stops [D AIN-NET]. Its rating for a short on V51 is not checked (@sec-limitations, item 35).
- Phantom shorts: the feed resistors limit each leg to 7.15 mA [C INC-AIN-AR].
- Back-feed: U104 and U103 have Ioff, and the slot 3.3 V is never joined to the card 3.3 V, so an unpowered card does not load the slot lines [D AIN-REQ, AIN-DEC IN-07, AIN-PRE]. The bench test checks this with the slot 3.3 V on and 5 V off [T AIN-TST].

## Thermal {#sec-thermal}

Rule: every part stays at least 10 K below its datasheet rating at a 35 °C room with the fan on [D slot standard v0.8.1 §9]. The estimates use 35 °C room + 15 K box rise = 50 °C local air [E AIN-CALC]. The box thermal model has no value for slot S1 yet (OPEN); the slot standard names the Audio OUT Card as the hottest card [E slot standard v0.8.1].

Table: Estimated junction temperatures at 50 °C local air (none measured) {#tab-thermal}

| Part | Case | Estimate | Limit (rating − 10 K) | Margin to the limit | Source |
|---|---|---|---|---|---|
| U303 TPS7A4001 | All phantom legs shorted | 68 °C (0.27 W) | 115 °C | 47 K | [C INC-AIN-AR] |
| U201 TPS7A2033 | 5.96 V input (motherboard fault) | 73 °C | 115 °C | 42 K | [E INC-AIN-AR] |
| U302 LM51551 | 46 mA load | 60 °C | 115 °C | 55 K | [E INC-AIN-AR] |
| Q302 IRLML0100 | 46 mA load | 56 °C | 140 °C | 84 K | [C INC-AIN-AR] |
| U801 TLV320ADC5140 | Normal | 55 °C | 115 °C | 60 K | [C INC-AIN-AR] |
| U301 TPS259470A | 0.25 A | 50.2 °C | 140 °C | about 90 K | [C INC-AIN-AR] |

- The boost corner (L301, Q302, D301, U302, R315, U303) dissipates about 0.40 W normally and 0.49 W with all legs shorted [C AIN-LAY]. It sits at the front edge (card y 3–24, z 63–99), away from the inputs [D AIN-LAY].
- Electrolytics C511…C741 (2000 h at 105 °C): life about 14.6 years at 55 °C, 12 hours a day [C AIN-PRE]. Bench limit ≤ 55 °C case [T AIN-TST]. The maker rates the RV series for −40 to +105 °C, with 2000 h endurance at 105 °C [D JIERR RV series datasheet, AIN-DSR].
- Relays: ambient −40 to +70 °C [D Omron G6K], so the local air must stay ≤ 60 °C under the 10 K rule [C].
- BAT54S clamps: keep them cool; leakage rises with temperature and adds distortion (@sec-specs, audio) [C AIN-CALC].
- The solder side is the cold face: it presses on the guide's soft pad. GND copper runs into the 3 mm contact zones [D slot standard v0.8.1 §9].

## Mechanical {#sec-mechanical}

![Component-side drawing of the Audio IN Card, 65.0 mm wide and 100.0 mm tall. The slot header J101 runs along the bottom edge with pin 1 at the front (left). The four JST XH headers J501, J601, J701 and J801 stand in a column near the rear edge (right), with J902 above them and the light-pipe LEDs LED901 and LED902 at the rear edge near the top. The three pad relays stand in a column in the middle, with the six electrolytics C511 to C741 in a column beside them toward the rear, the boost corner sits at the front near the top, and the converter U801 sits above the header near the middle. Grey strips mark the guide contact zones, a dashed line marks z 94, and hollow squares mark the 15 test pads. Notes above and below the drawing explain the coordinates and the symbols. The text version and the tables below the figure give the same positions.](figures/board_outline.svg)

Figure: Board outline, keep-out zones and main part positions (drawn from the order files by make_outline_svg.py) {#fig-outline}

**Text version.** Card coordinates in mm, seen from the component side: y runs along the 65 mm edge from the front edge (y 0, the J101 pin-1 end) to the rear edge (y 65); z runs from the header edge (z 0) to the top edge (z 100). Card y and z are the X and Y columns of the placement file CPL_v3.csv, and the x and y of the inspection steps in INC-AIN-BG.

- Outline: 65.0 × 100.0 mm rectangle (outline Gerber 0–65.000 × 0–100.000 mm), 1.6 mm thick [D AIN-GBR]. No mounting holes and no non-plated holes; the order set has no NPTH drill file [D AIN-GBR].
- J101: centre (32.50, 5.31); pin 1 at (8.37, 4.04), square pad; odd row at z 4.04, even row at z 6.58, pitch 2.54 mm; holes Ø1.02 mm; the right-angle pins pass the bottom edge to about z −6.3 [D AIN-LAY part export].
- Input headers (pins Ø1.0 mm, pitch 2.5 mm, body toward the rear edge): J501 pins at y 52.6, z 65.85 / 68.35 / 70.85 (pin 1 hot at z 65.85); J601 centre z 57.0; J701 centre z 40.0; J801 pins at z 24.7 / 27.2 / 29.7 (pin 1 HS_MIC at z 24.7) [D CPL_v3, AIN-LAY].
- J902: centre (54.38, 78.50), opening toward the rear; pin 1 (+) at (52.70, 77.87), pin 2 (ground) at (52.70, 79.13) [D AIN-LAY].
- LED901 (IN1) at (64.07, 88.0) and LED902 (IN2) at (64.07, 93.0): side-view LEDs emitting toward the rear edge [D CPL_v3].
- Pad relays at y 29.51: K501 z 82.22, K601 z 59.22, K701 z 41.22 [D CPL_v3].
- Boost corner: L301 (10.4, 87.0), body to z 93.9; U302 (9.44, 70.4); Q302 (10.4, 78.3); D301 (16.0, 78.1); U303 (20.63, 67.59) [D CPL_v3].
- Other parts: U801 (37.0, 15.6), U101 (42.0, 10.6), U102 (12.0, 11.2), U103 (26.6, 11.0), U104 (21.0, 11.0), U201 (9.0, 18.0), U202 (28.75, 17.5), U301 (24.0, 18.0), U901 (13.5, 59.0) [D CPL_v3].
- Electrolytics C511, C541, C611, C641, C711, C741 (Ø6.3 × 7.7 mm, the tallest parts on the card; @tab-heights) at y 39.3, z 85.65 / 78.35 / 62.65 / 55.35 / 44.65 / 37.35 [D CPL_v3, AIN-DSR].
- Zones drawn: guide contact zones 3 mm deep, from the front edge to z 84 and from the rear edge to z 20; the line at z 94 (above it, parts up to 3 mm tall) (@tab-keepout).
- Test pads: positions in @tab-tp.

### Keep-out zones and limits

Table: Keep-out zones and height limits {#tab-keepout}

| Zone or limit | Value | Source |
|---|---|---|
| Front guide contact zone | y 0–3 (3 mm deep), z 0–84 (front guide finger): GND copper only, no parts or tracks. The “front guide y 0–4” in slot standard §3 is a keep-out on the motherboard, not on the card | [D slot standard v0.8.1 §9; AIN-DEC; z extent AIN-DEC IN-15] |
| Rear guide contact zone (slot S1) | y 62–65, z 0–20 | [D slot standard v0.8.1, Rev O fingers] |
| Rear edge | Nothing crosses y 65; the light-pipe fibre tips sit 1 mm behind the edge | [D AIN-LAY] |
| Lid air path | z 94–100: no part taller than 3 mm | [D AIN-PRE] |
| Harness band | z 22–74 at the rear: the input leads leave toward the back panel | [D AIN-DEC IN-14] |
| Component side height | ≤ 12 mm | [D slot standard v0.8.1]; the requirements said 14 mm (conflict, @sec-limitations) |
| Solder side height | ≤ 2 mm; only through-hole pins of J101 and the XH headers | [D slot standard, AIN-LAY] |
| Seated card | Card bottom edge 8.5 mm above the motherboard; slot pitch 17.6 mm | [D slot standard v0.8.1] |

Table: Tallest parts on the component side {#tab-heights}

| Part | Height | Source |
|---|---|---|
| L301 inductor | 7 mm | [D AIN-LAY] |
| C511…C741 electrolytics | Ø6.3 × 7.7 mm | [D AIN-DSR] |
| J501, J601, J701, J801 (side entry) | Header 6.1 mm high, 11.5 mm deep; 14.3 mm deep with the plug mated, along the card toward the rear edge | [D JST XH catalogue] |
| J902 | 4.35 mm mated | [D AIN-DEC IN-12] |

The XH bodies start at about card y 50.2 [D part export], so a mated plug ends at about y 64.5, just inside the rear edge [C]. The fit of the plug and the lead bend is to be checked on the first card (OPEN).

### Board build

- 4 layers, JLCPCB stack-up JLC041611-7628, 1.6 mm, 1 oz outer and 1 oz inner copper; FR-4 TG135 (the requirements asked TG155) [D AIN-JLC].
- ENIG finish, green solder mask, white silkscreen [D AIN-JLC]. ENIG because the 0.5 mm WQFN-24 (TLV320ADC5140, U801) and the 0.45 mm VQFN-10 (TPS259470, U301) need a flat finish [D AIN-ORD].
- Vias plugged (JLCPCB's option for this build; tented was not offered) [D AIN-JLC]. The board has 540 vias: 493 with a 0.30 mm hole and 0.60 mm pad, and 47 small ones with a 0.20 mm hole and 0.45 mm pad [C AIN-INS, drill files]. The order form's minimum-via field is 0.3 mm hole / (0.4 / 0.45 mm) diameter, JLCPCB's option without a surcharge [D AIN-JLC]. No impedance control [D AIN-JLC].
- Assembly: JLCPCB Economic PCBA, top side only. JLCPCB fits all 295 BOM parts (80 lines), including the through-hole J101, J501, J601, J701 and J801 and the relays [D AIN-JLC]. How the relays are fitted (by hand after reflow, or by reflow) is decided with the board maker. OPEN: no maker rating covers this profile (relays rated 250 °C at the terminals, 11 part types without a rating, profile 255 ± 5 °C); ask before production, or fit these parts by hand (@sec-limitations, item 3). Not fitted (DNP): the 15 test pads, C308, C313, R317, R501, R601, R701 [D AIN-ORD].

## Firmware interface {#sec-firmware}

The firmware is not written. This section describes what the hardware needs; the firmware brief AIN-FW holds the full set-up order [T].

### TDM A format {#sec-tdm}

Table: TDM A on the Audio IN Card {#tab-tdm}

| Item | Value | Source |
|---|---|---|
| Role | Converter in target mode; the Hub drives bit clock (pin 12) and frame sync (pin 35) | [D AIN-REQ] |
| First release | 8 slots × 16 bit, 48 kHz, bit clock 6.144 MHz (ID format mask bit 0) | [T AIN-REQ, slot standard v0.8.1] |
| Hardware ready for | 8 slots × 32 bit (24-bit data) at 12.288 MHz (mask bit 2): a hardware design target; no bench check on the Motherboard | [D AIN-REQ, AIN-FW] |
| Card channels | 4: IN1–IN4 in DIN slots 0–3 by default; the Hub writes the slot offset | [D AIN-FW] |
| Outside its own slots | DIN high impedance (TX_FILL = Hi-Z); no card pull-down | [D AIN-FW, AIN-REV B6] |
| Output timing at 12.288 MHz | 33 ns at the slot pin with 20 pF on DIN, 52 ns with 60 pF, against the 49 ns budget; the budget holds up to about 50 pF; the motherboard DIN load is about 10 pF [E AIN-DEC], so 12.288 MHz is expected to work (bench test 5.5b of INC-AIN-TP checks it) | [C INC-AIN-AR; E AIN-DEC] |
| Word length and format | Change only while the converter sleeps | [D AIN-FW] |

### I²C map {#sec-i2c}

Table: I²C devices {#tab-i2c}

| Bus | Device | Address (7-bit) | Notes | Source |
|---|---|---|---|---|
| Slot I²C (pins 3, 5), behind U102 | U901 TCA9535 expander | 0x24 (A2 = 1, A1 = 0, A0 = 0) | No internal pull-ups | [D AIN-NET] |
| Slot I²C, behind U102 | U801 TLV320ADC5140 | 0x4E (ADDR1 = 1, ADDR0 = 0) | Never set the broadcast bit I2C_BRDCAST_EN (P0_R2 bit 2): it would move the converter to 0x4C, reserved on the slot bus | [D AIN-NET, AIN-REV D3] |
| ID bus (pins 27, 28) | U101 AT24CS02 | 0x50 record, 0x58 serial number | Not on the slot I²C bus; 128-byte record | [D AIN-FW] |

### Expander bit map {#sec-expander}

U901 has no reset pin. At power-up all pins are inputs; 10 kΩ pull-downs hold the outputs in the safe state. The output registers start at 0xFF, so the firmware writes registers 0x02 and 0x03 to 0x00 before it writes the configuration registers 0x06 and 0x07 [D TI TCA9535, AIN-FW].

Table: TCA9535 port map [D AIN-NET, AIN-FW] {#tab-expander}

| Port | Net | Direction | Function | Reset state |
|---|---|---|---|---|
| P0.0 | PH1 | Output | Phantom IN1: 1 = on | Off (R901 10 kΩ pull-down) |
| P0.1 | PH2 | Output | Phantom IN2 | Off (R902) |
| P0.2 | PH3 | Output | Phantom IN3 | Off (R903) |
| P0.3 | MIC1 | Output | Relay K501: 1 = energised = pad out (microphone) | Pad in (R904) |
| P0.4 | MIC2 | Output | Relay K601 | Pad in (R905) |
| P0.5 | MIC3 | Output | Relay K701 | Pad in (R906) |
| P0.6 | LED1 | Output | LED901 (IN1 light pipe) through R921 470 Ω; 1 = on | Off (R907) |
| P0.7 | LED2 | Output | LED902 (IN2 light pipe) through R922 470 Ω | Off (R908) |
| P1.0 | LED3 | Output | IN3 panel LED on J902 pin 1 through R923 470 Ω | Off (R909) |
| P1.1 | 12V_OK | Input | 1 = 12 V present after the eFuse (above about 8.2 V [C]) | – |
| P1.2 | P48_OK | Input | 1 = P48 present (above about 33 V [C]) | – |
| P1.3 | HS_DET | Input | Headset plug detect (R804 100 kΩ pull-up) | – |
| P1.4 | SUP_MR | Output | Supervisor manual reset: 0 = converter held in shutdown and phantom gated off | 0 (R207 10 kΩ pull-down) |
| P1.5 | EFUSE_FLT_N | Input | 0 = eFuse fault (R305 100 kΩ pull-up) | – |
| P1.6 | EXP_WP | Input, or output 0 | 0 = ID EEPROM write enabled (through R102 1 kΩ); input = write-protected (R101 10 kΩ pull-up) | Write-protected |
| P1.7 | EXP_SP7 | Input | Spare (R911 10 kΩ pull-down) | – |

Firmware rules from the hardware [D AIN-FW]:

- Check P48_OK = 1 before any phantom channel goes on. If it drops while phantom is on, switch all channels off and report a phantom supply fault.
- 12V_OK = 0: phantom is unavailable (no 12 V, jumper open, or the eFuse is off).
- EFUSE_FLT_N = 0: switch all phantom channels off and report; the eFuse retries by itself, but the firmware does not switch phantom on again without a user action. The flag also goes low when the eFuse blocks reverse current [D AIN-PRE].
- Before a phantom or pad change on a channel: pad in, that converter channel off, switch, wait ≥ 3 s, then pad out if the user chose microphone mode.
- Read 0x06/0x07 at least once a second. 0xFF means the expander was reset: run the set-up again and leave phantom off. This poll does not see a dip that resets only the converter (@sec-limitations, item 31).
- Phantom needs P1.4 = 1 (supervisor released), because the supervisor gate holds phantom off while the converter is in shutdown [D AIN-NET].
- **The staggered phantom start is mandatory:** switch on one channel at a time, let its soft start finish, and switch on the next only after the previous one has settled (at least 1.5 s apart). The thin 12 V margin relies on it [D AIN-DEC, AIN-FW; C INC-AIN-AR].

### ID record {#sec-idrecord}

The ID record v1 is 128 bytes, little-endian, with a CRC-32 over 0x00–0x7B [D slot standard v0.8.1 §7]. The Hub firmware is planned to write it, with expander P1.6 low to release the write protection; no solder jumper is needed [D AIN-ORD]. The bench test checks the record CRC [T AIN-TST]. Fields that the sources do not settle are OPEN; the integrator sets them.

Table: ID record v1 fields for the Audio IN Card {#tab-idrecord}

| Offset | Field | Planned value | Source |
|---|---|---|---|
| 0x00 | Magic | “INCL” | [D slot standard] |
| 0x04 / 0x05 | Format version / record length | 1 / 128 | [D slot standard] |
| 0x06 | Card type | OPEN (card-type registry) | – |
| 0x08 / 0x3B | Hardware version MAJOR, MINOR / PATCH | OPEN (mapping of “v1.0.0-rc.1”) | – |
| 0x0A | Vendor | 0x0001 (EcoFrames) | [D slot standard] |
| 0x0C | Serial | Copy of the EEPROM factory serial (0x58, word 0x80, 16 bytes) | [D slot standard, AIN-FW] |
| 0x1C | 5 V peak current | 300 mA | [D AIN-CALC §8.4] |
| 0x1E | 12 V peak current | 250 mA | [D AIN-CALC §8.4] |
| 0x20 | 5 V input capacitance | OPEN; 20.1 µF on the 5 V rails, 33.8 µF with the 3.3 V rail (limit 47 µF) | [C INC-AIN-AR] |
| 0x21 | Power flags | Bit 0 = 1 (needs 12 V, for phantom only); bit 1 = 1 (uses SYNC_400K, preferred, not required) | [D AIN-CALC §8.4] |
| 0x22 / 0x23 | TDM buses listened / driven | Driven: bit 0 (TDM A DIN, pin 38); listened: OPEN (the card has no TDM data input) | [C AIN-NET] |
| 0x24 / 0x27 | First slot / number of slots, bus A | 0 / 4 (the Hub writes the offset) | [D AIN-FW] |
| 0x2A | Slot width | 16 bit in the first release | [T AIN-REQ] |
| 0x2B | Slot pins used | OPEN (from @tab-j101) | – |
| 0x30 | I²C addresses | 0x24, 0x4E | [D AIN-NET] |
| 0x38 | Bus flags | Bit 1 = 1 (INT_N used) | [C AIN-NET] |
| 0x39 | Minimum hub protocol version | OPEN | – |
| 0x3C | Supported TDM formats | Bit 0 (8 × 16 bit at 6.144 MHz); bit 2 when the firmware supports 12.288 MHz | [D AIN-FW] |
| 0x3E | 5 V busy current | 120 mA | [D AIN-CALC §8.4] |
| 0x40 | 12 V busy current | 180 mA | [D AIN-CALC §8.4] |
| 0x42 / 0x44 | Aux 5 V peak / busy | 0 / 0 (no aux lead) | [C] |
| 0x46 | Text body (54 bytes, fixed key list) | OPEN | – |
| 0x7C | CRC-32 | Over 0x00–0x7B | [D slot standard] |

### Light-pipe LEDs and the IN3 panel LED {#sec-leds}

- LED901 (IN1) and LED902 (IN2) are Lite-On LTST-S270KRKT red side-view LEDs at the rear edge, at card z 88 and z 93. They shine into Ø3 mm light pipes that run straight back to the panel beside the XLR sockets; the fibre tips sit 1 mm behind the card edge [D AIN-LAY, AIN-DEC IN-08].
- IN3 uses a 3 mm diffused red LED in the back panel on a lead to J902 [D AIN-ORD].
- Each LED is driven from an expander pin (high = on) through 470 Ω. The current is about 2.3–3.2 mA per LED: (3.3 V − 1.8 to 2.2 V) / 470 Ω, with a forward voltage from Lite-On's typical value (about 1.8 V at a few milliamperes, 2.0 V typical and 2.4 V maximum at 20 mA) up to about 2.2 V for a high part or the IN3 panel LED [C AIN-PRE DR9; D Lite-On LTST-S270KRKT]. The expander's output drop at this current, up to about 0.15 V, can lower it to about 2.0 mA [E TI TCA9535]; the design rule is 2–5 mA. Brightness through the light pipes is a bench check [T].
- The LEDs show the expander command, not the phantom voltage at the switch (@sec-limitations).

## Compliance and environment {#sec-compliance}

- Conformity is OPEN, and there are no measured values yet. The design targets are EN 55032 class B and EN 55035 for the box, IEC 61000-4-2 at the XLR and headset contacts, and IEC 61938 for phantom power (P48: 48 ± 4 V open circuit, 6.8 kΩ feed per leg) [T AIN-REQ].
- The phantom design is meant to meet IEC 61938 P48 by calculation: 45.9–48.4 V open circuit, 6.78 kΩ per leg, ≤ 10 mA per microphone [C AIN-PRE, AIN-CALC]. Not measured. The feed of 6.78 kΩ per leg is 0.44 % below the 6.81 kΩ ± 0.1 % of the requirements; IEC 61938 names 6.8 kΩ, and the two legs match within 0.2 % [C INC-AIN-AR, D AIN-REQ]. The requirement wording is OPEN (@sec-limitations, item 34).
- The card is a sub-assembly for use inside the Inclusia Hub. It carries no conformity marking. The box safety standard is EN 62368-1 [T AIN-REQ].
- The card runs from the slot's low-voltage supplies; the highest voltage on the card is about 51 V DC at the boost output [C AIN-CALC].
- Licences: hardware CERN-OHL-S-2.0, documents CC BY-SA 4.0, scripts MIT.

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is calculated, estimated or taken from datasheets and design documents.
2. **No firmware.** The card driver, the phantom rules and the ID record content are planned only (@sec-firmware).
3. **Relay reflow.** The relays K501/K601/K701 are rated 250 °C at the terminals, below JLCPCB's Economic profile of 255 ± 5 °C. Ask the board maker to hand-solder them after reflow or to confirm reflow before production, or fit them by hand. OPEN: no maker rating covers this profile; 11 more part types have no published rating (INC-AIN-BG). No relay with a ≥ 260 °C rating and the same footprint was found [D AIN-RFL]. If the board maker declines them, a third party fits them; the project lead does not hand-solder [D AIN-DEC].
4. **Parts with no published reflow rating** (JLCPCB asked to confirm; OPEN): U101, C511/C541/C611/C641/C711/C741, D302, D303, D501/D601/D701, the 12 BAT54S, Q301, Q402/Q432/Q462, Q501/Q601/Q701, the 6 ferrites and J902 [D AIN-RFL, AIN-ORD].
5. **Board maker's placement check: OPEN.** The placement preview showed 77 polarised parts: 63 pass, 14 bidirectional (no polarity), 0 fail; JLCPCB states the preview is for reference only [D AIN-JLC].
6. **G6K land pattern:** the library footprint's pad centres are 7.02 mm apart, wider than Omron's recommended land (about 5.2 mm). The relay feet reach ±3.9 mm and land on the pads, and JLCPCB's model sits on them in the preview; OPEN, low risk [C AIN-RFL].
7. **Questions to TI (OPEN):** converter injection current and input-impedance tolerance; LM5155 slope compensation with sync, guaranteed maximum duty at 400 kHz and light-load behaviour; TPS7A4001 reverse-diode forward voltage [D AIN-CALC §8.6]. The TPS7A4001 current limit is settled: 309 mA typical, largely independent of the output voltage [D TI SBVS162B §7.3.1, AIN-DEC].
8. **100 V MLCC DC-bias data not obtained** (OPEN). Boost output (C314–C316, 3 × 2.2 µF): the design works down to 1 µF effective [C AIN-CALC]. Regulator output (C317–C320, Murata GRM32ER72A225KA35L, 4 × 2.2 µF 100 V X7R, 8.8 µF nominal): TI asks for more than 4.7 µF; there is no part-specific DC-bias curve on file, so the effective value at 47 V is not known and may be near or below that minimum [D TI TPS7A4001; C INC-AIN-AR]. Bench test 2.17 of INC-AIN-TP decides [D AIN-DEC]. The project lead does not add parts by hand: a fix goes into the next version or is fitted by a third party [D AIN-DEC].
9. **Converter input margin.** The hot-plug simulation reaches −0.218 V against the −0.3 V absolute maximum, and TI gives no injection-current rating. On the positive side the clamp can reach about 3.54 V against 3.6 V at 25 °C [C AIN-REV Q3]. Bench check needed.
10. **THD and CMRR** are bench targets only (@sec-specs, audio). The pad-mode CMRR worst case by calculation is about 40 dB (39.1–40.5 dB), below the 50 dB target [C INC-AIN-AR]. Clamp leakage and TVS capacitance add distortion that rises with temperature [C AIN-CALC].
11. **Boost loop and light-load (DCM) behaviour** are not verified; the loop is to be checked by a load step on the bench, because the injection link R318 was removed [D AIN-TST].
12. **eFuse limit up to 0.562 A** is above the motherboard's 0.30 A allowance; a card-side 12 V fault could brown out the shared 12 V port P9 (Audio OUT Card and fan). Accepted [D AIN-REV B9].
13. **The phantom LEDs show the command, not the voltage.** A failed switch or a missing P48 can show the wrong state [D AIN-REV D4].
14. **R902 pin 1 has a via in its pad** (accepted exception): the PH2 pull-down may open after reflow. Bench check: PH2 must read low with nothing driving it [D AIN-ORD].
15. **Dead 3.3 V copper stub** of about 6.3 mm from R804, on the top and bottom layers (L1 and L4); harmless [D AIN-ORD].
16. **Silkscreen:** 124 of 316 designators are printed; R441 and D701 overlap; about 15 % of the D742 label's ink lies on R719's pads; the TVS labels sit inside the part bodies; the U102 and U103 labels sit inside their IC outlines. Text height 0.71–0.76 mm, below JLCPCB's 1.0 mm “clearly legible” height. Accepted as is (legibility only) [D AIN-GBR].
17. **High-voltage gaps accepted:** 0.287 mm between U303 OUT and FB inside TI's own MSOP-8 land pattern; seven 0.212–0.325 mm gaps between high-voltage tracks and other bare pads, all under solder mask on the track side [D AIN-ORD].
18. **Headset wiring (IN4) is OPEN:** the socket board, its mic-ground wiring and the meaning of HS_DET are not fixed yet. The detect line has an ESD diode, but no series resistor [D AIN-REQ, AIN-REV B10].
19. **P48 regulator accuracy:** TI specifies ±2.5 % only up to 24 V input, because of package dissipation at full load; the card's regulator dissipates about 0.27 W at most [C INC-AIN-AR]. OPEN, low risk [D AIN-DSR].
20. **Electrolytic reverse voltage:** with phantom off, a +24 dBu line at 20 Hz can put about 0.7 V reverse on the JIERR RV63V47M6X8, and the maker states no reverse rating (OPEN) [C AIN-DSR, calculated for the phase-2b circuit and not re-checked for the rc1 pad circuit; D AIN-TST]. The maker's datasheet confirms the 105 °C, 2000 h rating [D JIERR RV series].
21. **Slot I²C (SDA/SCL) on the bottom layer** runs about 22 mm without inner-layer copper above it; a slow bus, accepted for v1.0.0-rc.1 [D AIN-ORD].
22. **Small-via and high-voltage DRC items** were reviewed and accepted (via-hole gaps 0.274–0.297 mm under the 0.30 mm rule; HV clearance class items) [D AIN-ORD].
23. **Board material TG135**, against the TG155 in the requirements and the slot standard [D AIN-JLC].
24. **No impedance control** is specified; the TDM lines are short and slow, and the card has no RF or high-speed lines [D AIN-JLC, slot standard v0.8.1].
25. **XLR shield DC link not fitted:** the shield is grounded at the XLR end and through 4.7 nF at the card; R501/R601/R701 can be fitted, by a third party or in the next version, if the bench shows a need [D AIN-NET, AIN-DEC].
26. **Electrolytic life** is about 14.6 years at 55 °C, 12 hours a day; it falls quickly at higher temperatures [C AIN-PRE].
27. **Shared card 3.3 V:** the converter's AVDD shares U201 with the LEDs, relay drivers and logic; the converter's internal regulator gives some rejection [D AIN-REV D6].
28. **Mated XH plug and lead bend** near the rear edge are to be checked on the first card (@sec-mechanical).
29. **No box thermal value for slot S1** (OPEN; @sec-thermal).
30. **Component height limit:** 12 mm in slot standard v0.8.1, 14 mm in the requirements. The card's tallest part is about 7.7 mm, so both are met [D].
31. **Phantom during and after a short 5 V dip.** The supervisor gate removes the switches' base drive while RESET is low, but each switch gate discharges slowly, with a time constant of about 1.1 s (R401 + R403 into C401), so phantom goes off only after about 1–2 s of reset [C INC-AIN-AR, AIN-NET]. The dips of the bench test (4–110 ms) leave phantom on. The expander has no reset pin and keeps its bits while the card 3.3 V stays above about 1.5 V; between about 1.0 and 1.5 V they are not guaranteed, and below 0.75–1.0 V it resets [D TI TCA9535]. So after a short dip the channels that were on stay on, while the converter has been reset to its defaults; the firmware's check of 0x06/0x07 sees only a full expander reset. The firmware must detect the converter reset and set it up again, and it re-writes the expander outputs with the intended state [D AIN-FW §6]. The firmware rule [D AIN-DEC IN-20]: at boot and after any detected converter reset (a register read-back mismatch), first set the expander to a known state with every phantom channel off, then set the converter up again. After a converter reset while the card stayed powered (the expander kept its state), the firmware switches phantom back on from the stored settings, one channel at a time with the staggered start; after a boot or an expander reset, phantom stays off until the user switches it on. The next version adds a hardware phantom-off: the supervisor output to the spare expander input P1.7 or to the expander reset [D AIN-DEC IN-20]. Bench test 5.3 of INC-AIN-TP records the behaviour.
32. **TDM timing at 12.288 MHz:** 33 ns with 20 pF on DIN and 52 ns with 60 pF, against the 49 ns budget; the budget holds up to about 50 pF [C INC-AIN-AR]. The motherboard design team estimates the DIN load at the S1 pin at about 10 pF: a 30.1 mm stripline, two vias, a 100 kΩ pull-down stub and one SN74LVC1G125 input of about 4 pF, with no series resistor on the motherboard [E AIN-DEC]. With R108 at 220 Ω the clock-to-output is then about 33 ns or less, inside the 49 ns budget, so 12.288 MHz is expected to work [E AIN-DEC; C INC-AIN-AR]. The first release runs at 6.144 MHz, where the bit period is twice as long; 6.144 MHz also stays the fall-back. Bench test 5.5b of INC-AIN-TP checks the timing before the ID record offers 12.288 MHz.
33. **Boost over-voltage with an open R319:** removing R318 removed one way to open the feedback divider. An open R319 (499 kΩ, 0603) would still run the boost without feedback, because its over-voltage stop is sensed on the same pin, and V51 could rise past the 100 V ratings of the boost parts. Version v1.0.0-rc.1 has no independent clamp [D AIN-REV B7; INC-AIN-AR]. The guard is to check V51 at the first power-up on a current-limited supply; the next version adds a clamp [D AIN-DEC].
34. **Phantom feed value:** 6.78 kΩ per leg (3 × 2.26 kΩ), 0.44 % below the 6.81 kΩ ± 0.1 % of the requirements; IEC 61938 names 6.8 kΩ, and the legs match within 0.2 % [C INC-AIN-AR; D AIN-REQ, AIN-REV D2]. The requirement wording is OPEN.
35. **Boost output short:** Version v1.0.0-rc.1 is not designed to survive a deliberate short of the boost output V51, and that test is not run. In such a short, P48's capacitors discharge into V51 through D302, the reverse diode already across U303; its rating for that current is not checked. The next version sizes the reverse diode across U303 for this case [D AIN-DEC IN-18].
36. **ID memory write protection with the card's 5 V off:** the slot 3.3 V reaches the unpowered expander through the write-protect pull-up R101 and R102, at most about 0.3 mA [C INC-AIN-AR]; the write-protect line may then sit too low to protect the ID memory. The Hub writes the ID memory only in a programming mode with the card's 5 V on. The next version pulls write-protect to the memory's own supply [D AIN-DEC IN-21].
37. **Headset detect contact:** J801 pin 3 (HS_DET) goes to the expander with ESD protection and a 100 kΩ pull-up, but no series resistor. Connect only a headset socket or a passive switch to it, never a powered source or a voltage outside 0–3.3 V. The next version adds 1 kΩ in series [D AIN-DEC IN-21].

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Term | Meaning |
|---|---|
| ADC | Analogue-to-digital converter (here U801, TLV320ADC5140) |
| AVDD, IOVDD | Analogue and digital-interface supplies of the converter |
| BCLK | Bit clock of the TDM bus |
| BOM | Bill of materials |
| CMRR | Common-mode rejection ratio |
| CPL | Component placement list |
| dBFS | Decibels relative to digital full scale |
| dBu | Audio level in decibels relative to 0.775 V rms |
| DCM | Discontinuous conduction mode (of the boost converter) |
| DFM | Design for manufacture (the factory's file check) |
| DIN | TDM data from the card to the Hub |
| DNP | Do not populate (position not fitted) |
| DRC | Design rule check |
| DRE | Dynamic range enhancer, a TI converter feature |
| eFuse | Electronic fuse with current limit |
| EMC | Electromagnetic compatibility: the limits on electrical interference |
| ENIG | Electroless nickel, immersion gold (PCB finish) |
| ESD | Electrostatic discharge |
| FSYNC, WS | Frame sync (word select) of the TDM bus |
| HBM, CDM | Human-body and charged-device ESD models |
| I²C | Two-wire control bus |
| I/O expander | U901, the chip that gives the Hub on/off control lines on the card (phantom, pads, lights) |
| ID record | Card description in the ID EEPROM (slot standard §7) |
| Ioff | Logic input or output that is safe when its supply is off |
| LDO | Low-dropout linear regulator |
| MICBIAS | Microphone bias output of the converter |
| NC, NO | Normally closed, normally open (relay contacts) |
| OPEN | Not settled by the sources |
| P48 | 48 V phantom power (IEC 61938) |
| PCBA | PCB assembly |
| SNR | Signal-to-noise ratio |
| TDM | Time-division multiplexed audio bus |
| THD+N | Total harmonic distortion plus noise |
| THT | Through-hole technology |
| TRRS | Tip-ring-ring-sleeve plug of a headset |
| TVS | Transient voltage suppressor diode |
| UVLO | Under-voltage lockout |
| XLR | Round locking three-pin audio connector |

## Related documents and resources {#sec-related}

- INC-AIN-PB, Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief, rev 1.7.
- INC-AIN-AR, Inclusia Hub Audio IN Card v1.0.0-rc.1 - Design Analysis and Verification Report, rev 1.7: the evidence behind the [C] values.
- INC-AIN-TP, Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan, rev 1.7.
- INC-AIN-BG, Inclusia Hub Audio IN Card v1.0.0-rc.1 - Build and Ordering Note, rev 1.7.
- Inclusia slot standard v0.8.1: pinout, supplies, ID record v1, mechanics, heat rule.
- Order files: Gerber_PCB1_IN_card.zip, BOM_v3.csv, CPL_v3.csv (@tab-orderfiles), published beside these documents.
- Part datasheets (not attached): TI TLV320ADC5140 (SBAS892A), TI TPS25947xx (SLVSFC9C), TI LM5155x / LM51551, TI TPS7A4001, TI TPS7A20 (SBVS338H), TI TPS3808, TI TCA9535 (SCPS201F), TI TCA9517A (SCPS245E), TI SN74LVC2G34, TI SN74LVC1G07, Microchip AT24CS02 (DS20006330A), Omron G6K, JST XH and GH catalogues, Lite-On LTST-S270KRKT, Diodes ZXMP10A13F.

## Annex A: Value sources {-}

The evidence IDs below name the design team's internal records. They are not part of the public release; the analysis report INC-AIN-AR summarises them. The public release carries these documents, the order files and two data files: the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv` (all 316 positions; its rows for the fitted parts are generated from CPL_v3) and the capacitor-voltage table of INC-AIN-AR Annex B.

Table: Evidence used in this datasheet {#tab-sources}

| ID | Title and date |
|---|---|
| AIN-REQ | Audio IN Card requirements, rev 0.1, with the project lead's decisions |
| AIN-DEC | Audio IN Card decision log, entries IN-01 to IN-21 |
| AIN-CALC | Audio IN Card calculations (phases 2, 2b and 3) and the calculation scripts (static set, boost design, stress and thermal list) |
| AIN-PRE | Pre-layout verification report, schematic rev 0.1 |
| AIN-REV | Phase-4 independent schematic review (AI-assisted) findings |
| AIN-DSR | Datasheet reviews and part picks (converter, phantom supply, support parts, signal parts) |
| AIN-RFL | Reflow-temperature check rev 2, and the relay alternatives search |
| AIN-NET | Netlist (PADS export) and part export of the order set |
| AIN-LAY | Layout handover notes rev 0.1, and the part export of the order set |
| AIN-GBR | Gerber check and top-silk audit of the order set |
| AIN-INS | Hardware inspector (AI-assisted) reports |
| AIN-ORD | Order notes and the order-set change v2 (relays added to BOM and CPL) |
| AIN-JLC | JLCPCB form record, BOM match (79 of 79 lines; 80 of 80 with BOM_v3) and placement preview check |
| AIN-TST | Bench test plan rev 0.2 |
| AIN-FW | Firmware brief (draft) |

Where two sources disagree, the newer order-set record is used. Superseded notes: the firmware brief's “expander strap TBD” (it is 0x24) and “5 V busy 130 mA” (the ID value is 120 mA); the firmware brief's note that SYNC stuck high stops the boost (fixed by the AC coupling, AIN-REV B8); older order notes that say the relays are hand-fitted and that impedance control is on.

## Annex B: Typical characteristics {-}

No measured curves exist. INC-AIN-TP gives the bench steps that measure them.

## Colophon {-}

- **Document**: INC-AIN-DS revision 1.7. Status: Preliminary. Under development; no measured values.
- **Source**: `src/INC-AIN-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2. The outline figure is drawn by `src/make_outline_svg.py` from the order files (outline Gerber, drill file, CPL and part export).
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio IN Card v1.0.0-rc.1 - Datasheet* (INC-AIN-DS, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
