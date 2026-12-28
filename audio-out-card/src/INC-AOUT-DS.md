---
doc_id: INC-AOUT-DS
title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Datasheet"
subtitle: "Eight balanced XLR line outputs and an operator headphone output from a TDM input, for the Inclusia Hub"
doc_type: Datasheet
board: "Audio OUT Card (eight balanced XLR line outputs, operator headphone output, TDM input)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 (silkscreen “INCLUSIA AUDIO OUT CARD / REV A 2026-12”)"
revision: "1.5"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio OUT Card v1.0.0-rc.1” (schematic INC-AOUT-SCH, PCB INC-AOUT-PCB), https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  Datasheet of the Audio OUT Card v1.0.0-rc.1: features, block diagram, the 2 × 20 slot header pinout, the eight XLR
  output channels on four headers and the headphone header, the DAC and analogue output chain, muting, power,
  the TDM C input, the I²C and expander maps, the ID record, ratings, power budget, thermal and mechanical data,
  test pads and the known limitations. Preliminary. Under development;
  no measured values.
keywords: [datasheet, Audio OUT Card, line output, XLR, PCM1690, OPA1612, photorelay, headphone output, TDM, slot standard, audio description, hearing loop, assistive listening, open hardware, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-14, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, from the design files (netlist, BOM and placement file)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio OUT card Rev A, AOUT card, OUT_card, PCB1); PhotoMOS changed to photorelay (Toshiba's term for the TLP172AM); the schematic, 3D model, placement list and assembly drawing files renamed to match; the schematic re-exported from the renamed project with the standard title block and a name line on every sheet, and two outdated sheet notes corrected (headphone gain −0.513; CS2100 note); the printed mark quoted with single spaces. No design, value or order change.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-15, status: Preliminary, change: "r1.2: naming corrections after r1.1 (former names: see 1.1): company name EcoFrames non-profit organisation; the printed mark quoted in full; official titles in the citation and the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address; sheet count and file details of the schematic PDF moved to the README", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-18, status: Preliminary, change: "Wording of the release changed to rc1; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance in the form used for all Inclusia Hub documents; order, review and approval dates and statements removed; safety notes of the README added as a box; related documents at revision 1.5. No change to the board", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical change: the firmware cap of the headphone level is −12 dB, not −3 dB, until the temperature of the headphone amplifier U1201 is measured (INC-AOUT-TP step 10.4), because U1201 is close to its 300 mW package rating at full scale (calculated 277 mW); the values that depend on the cap follow", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical text change: the card fits every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; calculated temperatures of the X5R capacitors with and without the pad and spring strip at the front guide (limitation 33); card mean 74 °C [C], not 63–65 °C [E]", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AOUT-PB, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief", rev: "1.5"}
  - {id: INC-AOUT-AR, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.5"}
  - {id: INC-AOUT-TP, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.5"}
  - {id: INC-AOUT-BG, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Overview {#sec-overview}

**Status: Preliminary. Under development; no measured values.** Every number carries a marker: [D] from a part datasheet or a design document, [C] calculated, [E] estimated, [T] a target or a plan. OPEN marks a value or a question the sources do not settle. Source names such as AOUT-CALC are evidence IDs; Annex A lists them. Datasheets are cited by maker and part number.

> [!WARNING] **Safety notes for the Audio OUT Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Take the headset off before the box is switched on or off: at power-off a step of up to about 5.4 V (calculated) can reach the headphones even when they are muted (to be measured).
> - XLR outputs 7 and 8 and the headphones share one digital level: raising one raises the other, and muting XLR 7 and 8 does not mute the headset.
> - Never feed phantom power into the outputs: that the card survives it, powered or not, is not proven yet.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

### Description

The Audio OUT Card v1.0.0-rc.1 is a plug-in card for the Inclusia Hub, an open-source box for accessible cinema screenings (*one screening for everyone*). The Hub receives the film sound, audio description and interpretation, mixes them, and sends eight channels of digital audio to this card. The card turns them into eight balanced analogue line outputs. They go to XLR sockets on the Hub's back panel, and from there to amplifiers, hearing-loop drivers, assistive-listening transmitters or a mixing desk. An operator headphone output lets the operator listen in.

The motherboard sends the eight channels on the slot's TDM C bus [D AOUT-REQ]. A TI PCM1690 eight-channel converter (U301) makes eight differential analogue signals. Each channel then passes a TI OPA1612 filter and line driver, a solid-state mute switch on each leg, protection parts and a DC block, and leaves the card on a JST XH header, two channels per header [D AOUT-NET]. A Nisshinbo (formerly JRC) NJM4556AM amplifier (U1201) drives the headphones from channels 7 and 8 [D AOUT-NET].

Every output is muted by hardware until the Hub unmutes it. The mute switches are photorelays that are open when their LED is off, so an unpowered or reset card is silent; the outputs mute again by themselves if the 12 V supply falls too low [D AOUT-REQ, AOUT-NET].

The card fits every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, once that slot's 12 V jumper is fitted; usual place S2 [D AOUT-DEC]. It needs the slot's 5 V and 12 V; the 12 V jumper of the slot must be fitted [D AOUT-REQ, slot standard v0.8.1 §5.4].

### Features

- Eight balanced line outputs, OUT1–OUT8, on four 4-pin JST XH headers J1401–J1404 (hot and cold of two channels each), wired to XLR sockets on the back panel; the cable shield is bonded at the XLR only [D AOUT-NET, AOUT-REQ].
- Output level at 0 dBFS: +15.39 dBu balanced with no load and about +15.24 dBu into 10 kΩ, at the nominal converter supply of 5.04 V; +14.87 to +15.75 dBu into 10 kΩ over the supply and resistor tolerances, +14.33 to +16.26 dBu with the converter's maximum gain error; about +13.5 dBu into 600 Ω [C INC-AOUT-AR].
- Eight-channel 24-bit converter TI PCM1690: 113 dB dynamic range and −94 dB THD+N (typical, TI, 48 kHz) [D TI SBAS448B §6].
- Per channel: TI OPA1612 second-order low-pass filter and differential-to-single-ended stage (gain 0.8, 51 kHz, Q 0.70) and a unity inverter for the cold leg [C AOUT-CALC; D AOUT-NET].
- Hardware mute: one Toshiba TLP172AM photorelay in series with each leg (16 for the outputs, 2 for the headphones), open = muted when unpowered [D AOUT-NET, Toshiba TLP172AM].
- Fail-safe mute drive: a TI TPS3808 supervisor removes the LED supply of every photorelay when 12 V falls below 9.80–10.60 V or when the Hub clears the global unmute bit [C AOUT-CALC; D AOUT-NET].
- Protection against 48 V phantom power fed back into an output: 100 V DC-block capacitors (2 × 4.7 µF per leg), 47 Ω surge resistor, BAV99 clamps to the rails, 22 kΩ bleeder [D AOUT-NET; C AOUT-CALC].
- Operator headphone output on J1201: NJM4556AM, gain −0.513, 0.46 V rms (6.6 mW) into 32 Ω at 0 dBFS, with its own photorelay mute and 220 µF coupling [C AOUT-CALC; D AOUT-NET].
- TDM C input: 8 slots × 32 bit (24-bit data), 48 kHz, bit clock 12.288 MHz, which is also the converter's system clock [D AOUT-REQ, AOUT-DSR].
- Card logic: I²C buffer TCA9517A (U102), I/O expander TCA9535 at 0x24 (U1301), open-drain interrupt buffer SN74LVC1G07 (U103), ID EEPROM AT24CS02 at 0x50 (U101) [D AOUT-NET].
- Supplies made on the card: 3.3 V (AMS1117-3.3, U201) from 5 V; the converter's analogue 5 V (TPS7A4901, U202) and a 6 V mid-rail reference (VMID, buffered by U204) from 12 V [D AOUT-NET].
- Two red status LEDs (LED1301, LED1302) under firmware control [D AOUT-NET].
- 65.0 × 100.0 × 1.6 mm, 6 layers, ENIG; 422 parts on the top side, fitted by the factory; 12 positions not fitted (R102 and 11 bare test pads) [D AOUT-ORD].

### Roles in a screening

Table: What each function does for an accessible screening {#tab-roles}

| Function | What it does for the audience |
|---|---|
| Eight balanced line outputs | Feed the cinema amplifier, a hearing-loop driver, an assistive-listening transmitter or a mixing desk, so that film sound, audio description and interpretation reach every listener in the way that suits them |
| Muted until the Hub says go | Designed so that a power-up, a reset or a re-plug never sends a thump or noise into a hearing loop, a headset or the hall [T]; to be checked on the built cards |
| Mute on low 12 V | Designed so that a failing supply mutes the outputs instead of sending distorted sound [T AOUT-TST]. With a fast 12 V drop at full scale, a short clipped burst before the mute is possible; at −6 dBFS there is none (@sec-mute) [C INC-AOUT-AR] |
| Phantom-power protection | Designed so that a desk or a transmitter with 48 V phantom power switched on does not damage the output [T]; to be tested on the built cards |
| Operator headphones | The operator can listen to the audio description or the interpretation before and during a show |
| ID memory | Tells the Hub what card it is and how much power it needs, so the Hub can budget its supplies [D slot standard v0.8.1 §7] |
| Open hardware | A cinema, a school or a community group can build, repair and adapt the card |

### Block diagram

![Block diagram of the Audio OUT Card inside a dashed card edge. On the left are the J101 slot pins: TDM C bit clock, frame sync and data in on pins 31, 32 and 33; the slot I²C bus on pins 3 and 5; INT_N on pin 16; the ID bus on pins 27 and 28; and the power pins for 5 V, 12 V and the slot 3.3 V. On the right are the output headers J1401 to J1404, two channels each, and the headphone header J1201. In the top band the TDM lines pass 100 Ω series resistors into the converter U301, which feeds eight output stages with OPA1612 op amps; each of the 16 output legs then passes a build-out resistor, a photorelay mute, a clamp, a surge resistor, a DC block, a bleeder and an RF filter to the headers. Below them the headphone amplifier U1201 takes channels 7 and 8 and drives J1201 through its own photorelay mutes. The middle band holds the I²C buffer U102, the interrupt buffer U103, the ID EEPROM U101, the I/O expander U1301 and the mute drive with the supervisor U203. The lower band holds the supplies: the 3.3 V regulator U201 from 5 V, the 12 V filter FB201, the converter supply U202 behind a pre-drop resistor, the VMID reference and a list of the 12 V loads. Thick lines are power, thin solid lines audio and TDM, dashed lines control. The text version below the figure gives the same content.](figures/block_diagram.svg)

Figure: Block diagram of the Audio OUT Card. Slot pins are on the left, output headers on the right {#fig-block}

**Text version.** Line styles: power thick, audio and TDM thin solid, control dashed.

- TDM input: J101 pins 31, 32, 33 (TDM C bit clock, frame sync, data; 12.288 MHz) → R106, R107, R108 (100 Ω in series) → U301 BCK, LRCK, DIN. The bit clock also drives the converter's system clock SCKI through the 0 Ω link R304.
- Converter U301 (PCM1690, I²C 0x4E, analogue supply VCC_A, digital supply 3V3) → eight differential outputs → eight output stages U401–U1101 (OPA1612: a multiple-feedback low-pass filter with gain 0.8 makes the hot leg; a unity inverter makes the cold leg).
- Each of the 16 legs → 22 Ω build-out → photorelay mute (TLP172AM, open = muted) → node held at VMID through 100 kΩ, BAV99 clamp to GND and 12V_A → 47 Ω surge resistor → DC block 2 × 4.7 µF 100 V → 22 kΩ bleeder to GND → ferrite and 1 nF to GND → header J1401 (OUT1, OUT2), J1402 (OUT3, OUT4), J1403 (OUT5, OUT6) or J1404 (OUT7, OUT8). The headers carry no shield pin; the shield is bonded at the XLR.
- Headphones: the hot legs of channels 7 and 8 → U1201 (NJM4556AM, gain −0.513) → 47 Ω → photorelay K1201, K1202 → 220 µF → J1201 (L, R, GND, GND).
- Control: J101 pins 3 and 5 (slot I²C) → U102 (TCA9517A) → U301 and the expander U1301 (TCA9535, 0x24). U1301 switches each channel's mute (P0.0–P0.7), the global unmute (P1.0), the two status LEDs (P1.2, P1.3) and the headphone mute (P1.4), and reads "12 V present" (P1.1). Its interrupt goes through U103 (open drain) to J101 pin 16 (INT_N). J101 pins 27 and 28 (ID bus) → ID EEPROM U101 (AT24CS02, 0x50).
- Mute drive: U203 (TPS3808) watches 12V_A and the global unmute bit; Q201 and Q202 switch the photorelay LED supply 12V_LED; one MMBT3904 per channel and one for the headphones switches each LED string.
- Power: J101 pins 2 and 4 (5 V) → U201 (AMS1117-3.3) → 3V3 for the converter's digital side and the logic. J101 pin 15 (12 V) → FB201 → 12V_A for the output stages, the VMID buffer, the headphone amplifier, the clamp rail, the mute LED supply, the 12 V present divider and the supervisor; 12V_A → 3 × 100 Ω pre-drop → U202 (TPS7A4901) → VCC_A about 5.04 V for the converter's analogue side; 12V_A → R215/R216 divider → U204 buffer → VMID about 6 V. J101 pins 1 and 17 (slot 3.3 V, ≤ 5 mA) → U101 and side A of U102 only.

### Compatibility {#sec-compat}

Table: What this datasheet revision applies to {#tab-compat}

| Item | Value |
|---|---|
| Board | Inclusia Hub Audio OUT Card v1.0.0-rc.1; back silkscreen “INCLUSIA AUDIO OUT CARD / REV A 2026-12” [D AOUT-GBR] |
| This document | INC-AOUT-DS revision 1.5 (Preliminary), 2026-12-28 |
| Order files | Gerber zip, BOM and placement file, in `order_files/`; SHA-256 in INC-AOUT-BG [D AOUT-ORD] |
| Slot standard | Inclusia slot standard v0.8 / v0.8.1: pinout, supplies, ID record v1, mechanics [D] |
| Motherboard | Inclusia Hub motherboard with slots to v0.8.x; every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, once that slot's 12 V jumper is fitted; usual place S2; TDM C to the slot through the motherboard's per-slot buffers [D AOUT-REQ, AOUT-REV] |
| Hub firmware | Not written (OPEN). The firmware brief AOUT-FW and @sec-firmware describe the card driver [T] |
| Back panel and harness | Eight XLR sockets and the operator headset jack with their leads, from the enclosure design; the panel wiring is not part of this card (OPEN here, @sec-limitations) |

The BOM lists LCSC C6186 for U201 (AMS1117-3.3); if a part changes, the documents get a new revision (@sec-limitations) [D AOUT-ORD]. The build and ordering note INC-AOUT-BG holds the rc1 file list.

### Identification

- Back silkscreen: “INCLUSIA AUDIO OUT CARD”, “REV A 2026-12”, “Designed in Dryopi 2026”, “CERN-OHL-S-2.0”, the EcoFrames mark, an open-hardware gear, a QR code to the project's video channel, the pin labels of J1401–J1404 and J1201, and a test-pad table, and a label at every test pad except TP1507 [D AOUT-GBR]. The silkscreen “INCLUSIA AUDIO OUT CARD / REV A 2026-12” marks Audio OUT Card v1.0.0-rc.1.
- Top silkscreen: 92 of the 434 part positions carry a printed designator; the others did not fit. A builder finds them in the assembly drawing `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf`, or by their centre in the placement list `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` of this release, which also lists R102 and the test pads [D AOUT-GBR, AOUT-ORD].
- ID EEPROM: AT24CS02 at 0x50 on the ID bus. Its factory serial number reads at device address 0x58, word address 0x80, 16 bytes read from the start [D Microchip DS20006330A]. The record content is in @sec-idrecord.

## Connectors and pinout {#sec-connectors}

### Connector list

Table: Connectors (order BOM and netlist) {#tab-conn}

| Ref | Part [D AOUT-NET] | Purpose |
|---|---|---|
| J101 | 2 × 20 right-angle pin header, 2.54 mm (B-2100R40P-B110, LCSC C124369) | Slot connector to the motherboard, on the bottom edge; through-hole, soldered by hand by JLCPCB [D AOUT-ORD] |
| J1401–J1404 | JST S4B-XH-A, 4 pins, 2.5 mm pitch, side entry (LCSC C157925) | OUT1–OUT8: leads to the back-panel XLR sockets, two channels per header (@sec-xlr); through-hole, soldered by hand by JLCPCB |
| J1201 | JST S4B-XH-A (LCSC C157925) | Lead to the operator headset jack: headphones L, R and ground (@sec-j1201) |
| TP1501, TP1505–TP1514 | Bare pads (11) | Bring-up test points (@sec-testpads); not fitted |

The mating parts are not on the BOM: a JST XHP-4 housing with XH crimp contacts for each header [D JST XH catalogue]. The JST XH series is rated 3 A and 250 V, −25 to +85 °C including self-heating [D JST T-1-2187 §3, AOUT-DSR].

### J101 slot header {#sec-j101}

The header follows slot standard v0.8 in the Raspberry Pi 40-pin order. Pin 1 is at the front end of the card; the odd row (row A) is nearer the card plane [D]. Pin 1 has the square pad.

Type codes: P power, G ground, I input to the card (from the motherboard), O output from the card, IO both ways, OD open-drain output, NC not connected. The slot standard names directions from the motherboard; this table names them from the card.

Table: J101 pin map; all entries [D] from the order netlist (AOUT-NET) and slot standard v0.8.1 unless marked {#tab-j101}

| Pin | Name | Type | Voltage domain | Function | State at reset | Notes |
|---|---|---|---|---|---|---|
| 1 | 3V3_SLOT | P | Slot 3.3 V | Supply for U101 and the slot side (A) of U102 | On while the slot is powered | ≤ 5 mA in all; never joined to the card's own 3.3 V |
| 2 | 5V_SLOT | P | 5 V | Card logic supply, to U201 | Off until the motherboard enables the slot | 2.2 kΩ bleeder R201 on the card |
| 3 | SLOT_SDA | IO | Slot 3.3 V | Slot I²C data, to U102 side A | High impedance | 4.7 kΩ pull-up on the motherboard; none on the card |
| 4 | 5V_SLOT | P | 5 V | As pin 2 | As pin 2 | – |
| 5 | SLOT_SCL | I | Slot 3.3 V | Slot I²C clock, to U102 side A | High impedance | As pin 3 |
| 6 | GND | G | – | Ground | – | – |
| 7 | NC | NC | – | SYNC_400K, not used | – | Isolated pad |
| 8 | NC | NC | – | Slot UART, not used | – | Isolated pad |
| 9 | GND | G | – | Ground | – | – |
| 10 | NC | NC | – | Slot UART, not used | – | Isolated pad |
| 11 | NC | NC | – | RESET_N, not used | – | Isolated pad |
| 12 | NC | NC | – | TDM A bit clock, not used | – | Isolated pad |
| 13 | NC | NC | – | BOOT_N, not used | – | Isolated pad |
| 14 | GND | G | – | Ground | – | – |
| 15 | 12V_SLOT | P | 12 V | Analogue supply: output stages, converter LDO, headphones, mute drive | Off until the Hub switches 12 V on (jumper fitted) | Through FB201 to 12V_A |
| 16 | INT_N | OD | Motherboard pull-up | Interrupt to the Hub: U103 (SN74LVC1G07) passes the expander INT | Released unless the expander INT is low | 10 kΩ pull-up on the motherboard; none on the card |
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
| 29 | NC | NC | – | TDM B, not used | – | Isolated pad |
| 30 | GND | G | – | Ground | – | – |
| 31 | TDMC_BCLK | I | 3.3 V logic | TDM C bit clock, through R106 100 Ω to U301 BCK; also the converter system clock SCKI through R304 0 Ω | Driven by the motherboard buffer only after the slot is enabled | 12.288 MHz |
| 32 | TDMC_WS | I | 3.3 V logic | TDM C frame sync, through R107 100 Ω to U301 LRCK | As pin 31 | 48 kHz |
| 33 | TDMC_DOUT | I | 3.3 V logic | TDM C data from the Hub, through R108 100 Ω to U301 DIN1 | As pin 31 | 8 slots × 32 bit |
| 34 | GND | G | – | Ground | – | – |
| 35 | NC | NC | – | TDM A frame sync, not used | – | Isolated pad |
| 36 | NC | NC | – | TDM C DIN (card to Hub), not used: the card only receives | – | Isolated pad |
| 37 | NC | NC | – | AUX1, not used | – | Isolated pad |
| 38 | NC | NC | – | TDM A DIN, not used | – | Isolated pad |
| 39 | PRES_N | G | – | Card present: tied to ground | – | Pull-up on the motherboard |
| 40 | NC | NC | – | TDM A DOUT, not used | – | Isolated pad |

In all, 13 pins carry signals or power, 8 are ground (including PRES_N) and 19 are not connected [C AOUT-NET]. The 100 Ω series resistors R106–R108 limit the current into the converter's clock and data pins; the slot standard puts its own 22 Ω series resistor at the motherboard buffer [D AOUT-NET, slot standard v0.8.1 §6.1].

### Output connectors J1401–J1404 (XLR harness) {#sec-xlr}

Each header carries two balanced channels: hot and cold of the odd channel on pins 1 and 2, hot and cold of the even channel on pins 3 and 4. There is no shield pin on the card: each channel's cable shield is bonded to the chassis at the XLR socket only [D AOUT-NET, AOUT-REQ]. By the usual XLR convention, hot goes to XLR pin 2 and cold to XLR pin 3; the panel wiring is part of the enclosure design (OPEN in this datasheet).

Table: J1401–J1404 pin map [D AOUT-NET] {#tab-xlr}

| Header | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|
| J1401 | OUT1 hot (CH1_OH) | OUT1 cold (CH1_OC) | OUT2 hot (CH2_OH) | OUT2 cold (CH2_OC) |
| J1402 | OUT3 hot (CH3_OH) | OUT3 cold (CH3_OC) | OUT4 hot (CH4_OH) | OUT4 cold (CH4_OC) |
| J1403 | OUT5 hot (CH5_OH) | OUT5 cold (CH5_OC) | OUT6 hot (CH6_OH) | OUT6 cold (CH6_OC) |
| J1404 | OUT7 hot (CH7_OH) | OUT7 cold (CH7_OC) | OUT8 hot (CH8_OH) | OUT8 cold (CH8_OC) |

Table: Electrical data of each output pin {#tab-xlrpin}

| Item | Value | Source |
|---|---|---|
| Type | Analogue output, balanced, ground-referenced (DC-blocked) | [D AOUT-NET] |
| State at reset | Muted: the photorelay is open; the pin is held near 0 V by the 22 kΩ bleeder | [D AOUT-NET] |
| DC resistance to ground, any state | 22 kΩ per pin (bleeder), so about 44 kΩ hot to cold whatever the mute state | [D AOUT-NET; C] |
| Source impedance, unmuted | About 70–71 Ω per leg (22 Ω build-out + 47 Ω surge resistor + 1–2 Ω photorelay on-resistance), about 140 Ω balanced | [C AOUT-CALC; D Toshiba TLP172AM] |
| Level at 0 dBFS | +15.39 dBu with no load, about +15.24 dBu into 10 kΩ; about +13.5 dBu into 600 Ω | [C INC-AOUT-AR] |
| Peak current per leg into 600 Ω balanced | About 9.2 mA | [C INC-AOUT-AR] |
| External DC on the pin | Survives 48 V phantom power fed in through 6.81 kΩ per leg, by design (39.8 V across the 100 V DC block) | [C INC-AOUT-AR; T AOUT-TST] |

The headers are on the rear edge, pin 1 nearest the slot header; pin positions are in @sec-mechanical.

### J1201 operator headphones {#sec-j1201}

The operator's headset jack sits on the left wall of the box; its headphone wires come to J1201 on this card, and its microphone goes to the Audio IN Card [D AOUT-REQ].

Table: J1201 pin map [D AOUT-NET] {#tab-j1201}

| Pin | Name | Type | Voltage domain | Function | State at reset | Notes |
|---|---|---|---|---|---|---|
| 1 | HP_L | A | Audio, 0 V DC | Left headphone: channel 7 through U1201, 47 Ω, K1201 and C1204 220 µF | Muted (K1201 open); 10 kΩ R1204 to ground | – |
| 2 | HP_R | A | Audio, 0 V DC | Right headphone: channel 8 through U1201, 47 Ω, K1202 and C1205 220 µF | Muted (K1202 open); 10 kΩ R1208 to ground | – |
| 3 | GND | G | – | Headphone return | – | – |
| 4 | GND | G | – | Headphone return | – | – |

> [!WARNING] Hearing safety: full scale at the headphones is about 0.46 V rms, 6.6 mW into 32 Ω [C INC-AOUT-AR]. The firmware is planned to start the headphone volume at −12 dB with a user-set maximum [D AOUT-FW], and to cap the output at −12 dB digital on top of that maximum (converter attenuation 0xE7 on channels 7 and 8), about 0.12 V rms, 0.4 mW into 32 Ω, until the temperature of U1201 is measured: U1201 is close to its 300 mW package rating at full scale (calculated 277 mW) [D AOUT-DEC P2; C]. Until then the user can only turn the volume down from the start level. Put the headset on only after the level is set.

### Test pads {#sec-testpads}

The test pads are bare copper on the top side and are not fitted (DNP) [D AOUT-NET]. Positions are card coordinates in mm (@sec-mechanical). This datasheet calls the axes y and z: card y is the X column and card z the Y column of the placement list `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv`, which lists the test pads too. INC-AOUT-TP and INC-AOUT-BG give the same numbers as x, y. The back silkscreen repeats this table, and every test pad has a label beside it except TP1507 (no free spot) [D AOUT-GBR].

Table: Test pads (order placement file; nets from the netlist) [D] {#tab-tp}

| Pad | Net | Position y, z (mm) | Pad | Use |
|---|---|---|---|---|
| TP1514 | GND | 58.60, 26.67 | 3.4 × 1.8 mm | Ground reference for every reading |
| TP1501 | 5V_SLOT | 1.57, 87.46 | 3.4 × 1.8 mm | Slot 5 V |
| TP1505 | VCC_A | 50.67, 45.46 | 3.4 × 1.8 mm | Converter analogue supply, 4.92–5.23 V, nominal 5.04 V [C] |
| TP1506 | VMID | 50.67, 53.66 | 3.4 × 1.8 mm | Mid-rail reference, about 6 V [C] |
| TP1507 | 12V_LED | 50.67, 61.96 | 3.4 × 1.8 mm | Photorelay LED supply: about 12 V = unmute allowed, 0 V = muted |
| TP1508 | SUP_OK | 50.67, 70.16 | 3.4 × 1.8 mm | Supervisor output: high (3.3 V) = 12 V good and global unmute set |
| TP1509 | DAC_BCK | 26.40, 9.88 | Ø1.1 mm | TDM bit clock at the converter (= SCKI), 12.288 MHz |
| TP1510 | DAC_LRCK | 17.28, 9.88 | Ø1.1 mm | TDM frame clock at the converter, 48 kHz |
| TP1511 | DAC_DIN | 29.05, 9.88 | Ø1.1 mm | TDM data into the converter |
| TP1512 | SDA | 60.80, 21.80 | 3.4 × 1.8 mm | Card-side I²C data |
| TP1513 | SCL | 58.81, 97.97 | 3.4 × 1.8 mm | Card-side I²C clock |

Pad sizes are from the IPC-D-356A netlist: 3.43 × 1.78 mm (Keystone 5017 land) and 1.10 mm round [D AOUT-GBR]. Some nets have no pad. Probe them at pad 1 of a capacitor (the Pad X, Pad Y columns of the placement list): 3V3 at C307 pad 1 (19.79, 9.98), 3V3_SLOT at C101 pad 1 (35.78, 22.23) and 12V_A at C207 pad 1 (7.81, 20.69). A ground near the TDM pads is C307 pad 2 (21.79, 9.98) [D CPL, AOUT-NET]. TP1502–TP1504 and TP1515 were removed during layout and do not exist [D AOUT-TST].

> [!WARNING] The output pins can carry about 40 V DC if a source with phantom power is connected to them [C AOUT-CALC]. Unplug the output leads, or switch phantom power off at the far end, before you probe the output nodes.

## Specifications {#sec-specs}

### Absolute maximum ratings

These are the lowest part ratings on each path. The card has no card-level rating of its own.

Table: Limits that must not be exceeded {#tab-absmax}

| Parameter | Limit | Source |
|---|---|---|
| Slot 5 V (pins 2, 4) | 15 V at the AMS1117 input; the 5 V capacitors are rated 25 V | [D AMS1117 datasheet, AOUT-CALC]. Dissipation in U201 limits long-term use well before that; the slot gives at most 5.96 V in a motherboard converter fault, 40 % of the rating [C AOUT-CALC] |
| Slot 12 V (pin 15) | OPEN at card level. Lowest ratings on the 12 V path: SS8550 (Q202) 25 V; OPA1612 40 V absolute (36 V operating); TPS7A4901 36 V; NJM4556AM ±18 V; 12 V capacitors 50 V | [D AOUT-CALC, TI SBOS450C, TI SBVS121E, Nisshinbo (formerly JRC) NJM4556AM]. The calculations check every part up to the motherboard's 12 V over-voltage limit of 15.7 V: worst part 63 % (Q202) [C AOUT-CALC] |
| Slot 3.3 V (pins 1, 17) | 6.25 V | [D Microchip DS20006330A, AT24CS02 supply]; TCA9517A supply 7 V [D TI SCPS245] |
| Slot I²C, pins 3 and 5 | −0.5 to 7 V | [D TI TCA9517A, SCPS245] |
| ID bus, pins 27 and 28 | −1.0 to +7.0 V | [D Microchip AT24CS02] |
| INT_N, pin 16 | −0.5 to 6.5 V at the SN74LVC1G07 output | [D TI SN74LVC1G07, SCES296] |
| TDM C pins 31, 32, 33 | −0.3 V to VDD + 0.3 V (and < 4 V) at the converter pin, behind 100 Ω; input current ±10 mA | [D TI SBAS448B §6.1] |
| Converter analogue supply VCC_A (inside the card) | 6.5 V | [D TI SBAS448B §6.1]; the LDO sets 4.92–5.23 V [C AOUT-CALC] |
| Converter digital supply 3V3 (inside the card) | 4.0 V | [D TI SBAS448B §6.1] |
| Expander inputs, among them 12 V present (P1.1) | −0.5 to 6 V (5.5 V recommended maximum) | [D TI TCA9535, SCPS201D]; P1.1 reaches 3.95 V at 15.7 V on 12 V [C AOUT-CALC] |
| Output pins J1401–J1404 | No voltage limit is rated. By design they withstand 48 V phantom power through 6.81 kΩ per leg (IEC 61938 feed) | [C AOUT-CALC; T AOUT-TST] |
| Headphone pins J1201 | OPEN: no external voltage is rated. Connect only headphones | – |
| Ambient for the lowest-rated parts | −25 to +85 °C (JST XH); −40 to +85 °C (PCM1690, NJM4556AM, OPA1612 specified range) | [D JST T-1-2187; TI SBAS448B §6.3; Nisshinbo (formerly JRC) NJM4556AM; TI SBOS450C §6.3] |

### ESD and handling

- The converter U301 is rated ±1000 V HBM and ±250 V CDM; the OPA1612 is rated ±3000 V HBM [D TI SBAS448B §6.2, TI SBOS450C]. The ratings of the other parts are not collected here (OPEN). Handle the card at an ESD-safe bench.
- The output legs reach the op amps only through the DC block and the BAV99 clamps to ground and 12V_A; there is no TVS diode on the outputs [D AOUT-NET]. The 1 nF RF capacitor at each pin takes an ESD strike first (@sec-limitations).
- The slot pins have no ESD parts; the card is meant to sit inside the closed box.

### Recommended operating conditions

Table: Recommended operating conditions {#tab-roc}

| Parameter | Value | Source |
|---|---|---|
| Slot 5 V at the card | 4.73–5.12 V; the slot gives 5.06 V normally and up to 5.96 V if a converter fails, which the card is designed to survive | [D AOUT-REQ, slot standard v0.8.1 §5.1; C AOUT-CALC] |
| Slot 12 V at the card | 11.4–12.3 V (the output headroom is calculated at 11.4 V) | [D AOUT-CALC]. Below 9.80–10.60 V the card mutes itself [C AOUT-CALC] |
| Slot 3.3 V | From the slot; card draw ≤ 5 mA | [D slot standard v0.8.1 §5.3] |
| TDM C | 8 slots × 32 bit, 48 kHz, bit clock 12.288 MHz | [D AOUT-REQ] |
| Slot I²C speed | 100 kHz (the TCA9517A path) | [D AOUT-FW] |
| Output load | 10 kΩ or more balanced for the full level and bass; 600 Ω works at about −1.87 dB and with the bass corner at about 54 Hz (worst case) | [C INC-AOUT-AR] |
| Headphone load | 32 Ω or more | [C AOUT-CALC] |
| Room temperature | Up to 35 °C with the fan on (design case for the heat rule) | [D slot standard v0.8.1 §9] |

### Tested characteristics

None yet. The bench test plan INC-AOUT-TP lists the tests and limits.

### Characteristics by design {#sec-bydesign}

Table: Characteristics by design (not measured) {#tab-bydesign}

| Parameter | Value | Source |
|---|---|---|
| Converter full scale | 1.6 × VCC_A peak-to-peak differential: 8.06 V p-p at 5.04 V | [D TI SBAS448B §7.3.1; C] |
| Converter dynamic range, SNR | 113 dB typical, 106 dB minimum (A-weighted, 48 kHz) | [D TI SBAS448B §6.6] |
| Converter THD+N at 0 dB | −94 dB typical, −88 dB maximum (48 kHz) | [D TI SBAS448B §6.6] |
| Converter channel separation | 109 dB typical, 103 dB minimum | [D TI SBAS448B §6.6] |
| Converter gain error | ±2 % typical, ±6 % maximum of full scale | [D TI SBAS448B §6.6] |
| Output stage gain (differential to single-ended) | 0.80 (R2/R1 = 12 kΩ / 15 kΩ) | [C AOUT-CALC] |
| Line level at 0 dBFS, balanced | +15.39 dBu with no load, about +15.24 dBu into 10 kΩ (−0.15 dB), at VCC_A 5.04 V; +14.87 to +15.75 dBu into 10 kΩ over VCC_A 4.92–5.23 V and R2/R1 ± 2 %; +14.33 to +16.26 dBu with the converter's ±6 % maximum gain error | [C INC-AOUT-AR; D TI SBAS448B §6.6] |
| Line level at 0 dBFS, 600 Ω balanced | About +13.5 dBu (−1.87 dB from the build-out and surge resistors) | [C INC-AOUT-AR] |
| Low-pass filter | f0 51 kHz, Q 0.70; −0.12 dB at 20 kHz, plus −0.04 dB from the converter's own filter, about −0.16 dB in all | [C AOUT-CALC; D TI SBAS448B §6.6] |
| Low-frequency −3 dB point | 4.1 Hz into 10 kΩ and 46 Hz into 600 Ω balanced at nominal capacitance; 4.8 Hz and 54 Hz with −10 % capacitance and −5 % DC bias | [C INC-AOUT-AR] |
| Headroom at 0 dBFS, 11.4 V supply | About 1.3 V to the op-amp swing limit; per-leg peak about 3.41 V around VMID (worst case) | [C, E INC-AOUT-AR] |
| Converter load | R1 15 kΩ against the 14.3 kΩ minimum for a DC-coupled load | [D TI SBAS448B note 3; C AOUT-CALC] |
| Mute off-isolation (photorelay open, COFF 20 pF typical) | About −60 dB at 2 kHz and −40 dB at 20 kHz into 10 kΩ; about −27 dB at 20 kHz with no load | [C AOUT-REV C1; D Toshiba TLP172AM] |
| Muted output vs unmuted (bench limit) | ≥ 80 dB below the unmuted level | [T AOUT-TST] |
| Power-up bump at the output, muted | About 0.28 V peak nominal, subsonic, with the 2.2 s VMID time constant; 0.32–0.41 V with the tolerance and DC-bias loss of the X5R VMID capacitors | [C, E INC-AOUT-AR] |
| Phantom fed into an output | 39.8 V DC across the DC block (100 V parts); 22 kΩ bleeder 72 mW (77 % of its derated rating); plug-in step 7.7 mA into the clamps | [C INC-AOUT-AR] |
| Phantom short (leg shorted to ground with phantom on) | DC-block discharge about 0.83 A peak through the 47 Ω surge resistor, time constant 0.44 ms; about 7.4 mJ per leg, 33 W peak in the resistor. BAV99 surge rating 1 A for a 1 ms square pulse | [C INC-AOUT-AR; D Nexperia BAV99] |
| Output short while playing, 0 dBFS | Hot to cold: about 48 mA peak through 2 × 71 Ω, about 0.35 W in one OPA1612 package (Tj about 122 °C at 70 °C local air: above the 115 °C rule, inside the 125 °C operating limit, for the fault's duration only). Hot to ground: about 0.24 W. Resistive path only | [C, E INC-AOUT-AR] |
| Headphone gain | −0.513 (R1202 20 kΩ / R1201 39 kΩ) | [D BOM, AOUT-DEC; C] |
| Headphone level at 0 dBFS | 1.16 V rms open circuit; about 0.46 V rms, 6.6 mW into 32 Ω (0.47 V rms, 7.0 mW at VCC_A 5.04 V) | [C AOUT-DEC, INC-AOUT-AR] |
| Headphone low-frequency −3 dB point | About 9 Hz into 32 Ω (220 µF with 32 Ω + 47 Ω) | [C] |
| Output noise, converter and analogue chain | About −93.9 dBu (15.7 µV rms) balanced, a dynamic range of about 109 dB: the output stage's unweighted noise (about 11.9 µV rms, −96.3 dBu, at 50 °C) added to the converter's typical A-weighted noise. About −89.6 dBu (25.8 µV rms) with the converter at its 106 dB minimum. No noise target is set (OPEN) | [E INC-AOUT-AR; D TI SBAS448B §6.6, TI SBOS450C] |

### Power consumption {#sec-current}

Table: Power budget {#tab-current}

| Rail | Case | Current | Source |
|---|---|---|---|
| 5 V | Peak, with the start-up in-rush | 0.232 A by calculation; declared 240 mA in the ID record | [C AOUT-CALC; D AOUT-FW] |
| 5 V | Busy (converter running, logic, LEDs) | 0.067 A by calculation; declared 80 mA | [C AOUT-CALC; D AOUT-FW] |
| 5 V | Pre-ID allowance of the slot | ≤ 0.35 A | [D slot standard v0.8.1 §5.2] |
| 3V3 (card) | Converter digital side | 57 mA typical, 90 mA maximum | [D TI SBAS448B §6.7] |
| VCC_A | Converter analogue side | 74 mA typical, 110 mA maximum | [D TI SBAS448B §6.7] |
| 12 V | Peak: 9 × OPA1612 at the hot-case maximum, LDO, headphones at 0 dBFS, photorelay LEDs, 600 Ω loads | About 343 mA; declared 380 mA in the ID record (about 10 % margin) | [C INC-AOUT-AR; D AOUT-FW] |
| 12 V | Busy | About 212 mA by calculation; declared 250 mA | [C INC-AOUT-AR; D AOUT-FW] |
| 12 V | Photorelay LED strings | 5.3–6.6 mA each; 8 channel strings and 1 headphone string | [C DR6, INC-AOUT-AR] |
| 12 V | OPA1612 quiescent | 3.6 mA typical, 4.5 mA maximum per channel at 25 °C; 2 channels per package, 9 packages | [D TI SBOS450C §6.5] |
| 12 V | NJM4556AM quiescent | 8 mA typical, 12 mA maximum | [D Nisshinbo (formerly JRC) NJM4556AM] |
| 12 V | Motherboard port P9, shared | ≥ 1.05 A, shared with the fan and the Audio IN Card; the slot standard books the Audio OUT Card at 0.45 A worst case | [D slot standard v0.8.1 §5.4] |
| Slot 3.3 V | EEPROM and the slot side of the I²C buffer | ≤ 5 mA | [D slot standard v0.8.1 §5.3] |
| All | Busy power, from the declared busy currents | About 3.4 W (5 V × 80 mA + 12 V × 250 mA) | [C] |

Table: Input capacitance {#tab-cin}

| Rail | Capacitance | Limit | Source |
|---|---|---|---|
| 5 V, directly on the pins | 10.1 µF | – | [C AOUT-NET, BOM] |
| 5 V, with the 3.3 V rail behind U201 | 42.7 µF (the AMS1117 has no soft start, so it charges its 32.6 µF output with the slot ramp); 47.0 µF at +10 % tolerance, accepted for v1.0.0-rc.1 | ≤ 47 µF | [C AOUT-NET; D slot standard v0.8.1 §5.1] |
| 12 V, up to the LDO input | 41.1 µF (12V_SLOT 10.1 µF, 12V_A 21.0 µF, 12V_PRE 10.0 µF) | – | [C AOUT-NET, BOM] |
| 12 V, with VCC_A behind U202 | 73.4 µF | ≤ 120 µF | [C AOUT-NET; D slot standard v0.8.1 §5.4] |

The VMID capacitors (66 µF) charge through the 50 kΩ of R215 ∥ R216, and each 220 µF headphone capacitor through 10 kΩ + 10 kΩ in series (left R1211 and R1204, right R1212 and R1208), so they add no in-rush [C AOUT-NET, BOM].

### Timing

Table: Timing {#tab-timing}

| Parameter | Value | Source |
|---|---|---|
| Slot 12 V start (motherboard) | About 50 ms after the enable, then a ramp of 12–18 ms (≥ 10 ms) | [D slot standard v0.8.1 §5.4] |
| 12 V only after the slot 5 V, and only when the ID asks for it | Rule of the motherboard firmware | [D slot standard v0.8.1 §5.4] |
| Supervisor threshold on 12V_A | 9.80–10.60 V falling; hysteresis 1.5 % typical | [C AOUT-CALC; D TI SBVS050N] |
| Supervisor release delay (CT open) | 20 ms typical, 12–28 ms | [D TI SBVS050N §6.6] |
| Photorelay turn-on / turn-off | ≤ 2 ms / ≤ 0.5 ms (at 5 mA LED current) | [D Toshiba TLP172AM §13] |
| VMID time constant | 2.2 s | [C AOUT-CALC] |
| Earliest line unmute | ≥ 16 s after 12 V is up (DC-block capacitors charged through VMID; they then lag VMID by less than 10 mV) | [D AOUT-FW; C INC-AOUT-AR] |
| Headphone coupling pre-charge | Time constant 4.4 s: each 220 µF charges through 10 kΩ + 10 kΩ in series (left R1211 and R1204, right R1212 and R1208); earliest headphone unmute ≥ 20 s after 12V_A is up, restarted after any 12V_A dip | [C AOUT-DEC, INC-AOUT-AR; D AOUT-FW] |
| Converter internal reset after clocks start | 3846 SCKI cycles, about 313 µs at 12.288 MHz | [D TI SBAS448B §7.3; C] |
| TDM bit period at 12.288 MHz | 81.4 ns; the converter needs ≥ 40 ns period and ≥ 15 ns high and low on BCK | [C; D TI SBAS448B §6.10] |
| SCKI (= BCK) duty cycle | 40–60 %, that is 32.6–48.8 ns high and low at 12.288 MHz, because BCK is also the system clock; the motherboard guarantees it by a firmware rule, to be verified at the bench (OPEN, @tab-tdm) | [D TI SBAS448B §6.8, AOUT-DEC P6; C] |
| TDM frame sync and data set-up and hold | ≥ 10 ns each to the BCK rising edge; about 40 ns available when the Hub launches on the falling edge | [D TI SBAS448B §6.10; E AOUT-DSR] |

## DAC and analogue outputs {#sec-analog}

### Converter

U301 is a TI PCM1690 in HTSSOP-48 with an exposed pad [D AOUT-NET]. It runs in software (I²C) control mode: MODE (pin 24) and ADR0 (pin 22) are tied to ground and ADR1 (pin 23) is pulled to 3V3 by R303, giving the address 0x4E [D AOUT-NET, TI SBAS448B §7.3]. RST (pin 15) is pulled high by R301 10 kΩ, so the converter runs from its internal power-on reset [D AOUT-NET]. The analogue mute input AMUTEI (pin 18) is tied straight to 3V3, so it never mutes; the converter is muted only over I²C [D AOUT-NET, AOUT-FW].

The analogue supply VCC1/VCC2 (pins 25, 47) comes from VCC_A, with 10 µF + 1 µF + 100 nF at each pin; the digital supply VDD (pin 12) comes from 3V3 with the same set; VCOM (pin 26) has 10 µF [D AOUT-NET]. The PCM1690 needs no supply sequence; the mute switches cover the output transient at power-up [D TI SBAS448B §7.3, AOUT-DSR].

### Output chain per channel

All eight channels are the same. Channel 1 parts are listed; channel 2 uses 5xx, … channel 8 uses 11xx (for example R409 → R509 → … → R1109) [D AOUT-NET].

Table: Output chain of channel 1, from the converter to the header (hot leg / cold leg) [D AOUT-NET, BOM] {#tab-chain}

| Stage | Parts (hot / cold) | Value | Purpose |
|---|---|---|---|
| 1 Converter | U301 VOUT1+ / VOUT1− (pins 43 / 44) | Differential, centred on VCOM | Conversion |
| 2 Filter input | R404 / R401 (R1) | 15 kΩ 1 % | Converter load and filter |
| 3 Filter | R405 to VMID / R402 to the output (R2) 12 kΩ; R406 / R403 (R3) 820 Ω; C403 to VMID / C402 (C2) 330 pF C0G; C404 (C1) between the two nodes 1.5 nF C0G | Multiple-feedback, second order (TI PCM1690 Fig. 40 topology) | Removes the converter's out-of-band noise; gain 0.8 |
| 4 Driver | U401 half A | OPA1612, 12V_A supply, VMID reference | Makes the hot leg (CH1_HOT) |
| 5 Inverter | U401 half B with R407 / R408 10 kΩ and C405 22 pF | Gain −1 | Makes the cold leg (CH1_COLD) |
| 6 Build-out | R409 / R410 | 22 Ω | Isolates the op amp from cable capacitance |
| 7 Mute | K401 / K402, Toshiba TLP172AM | On-resistance ≤ 2 Ω; open when the LED is off | Series mute (@sec-mute) |
| 8 Bias and clamp (node X) | R411 / R412 100 kΩ to VMID; D401 / D402 BAV99 to GND and 12V_A | – | Keeps the node at VMID while muted (no step at unmute); clamps transients to the rails |
| 9 Surge resistor | R418 / R419, 1206 | 47 Ω | Limits the discharge of the DC block into the clamps after a phantom short |
| 10 DC block | C406 + C407 / C408 + C409, Taiyo Yuden HMK325C7475KMHPE | 2 × 4.7 µF 100 V X7S per leg | Blocks VMID from the line and phantom power from the card |
| 11 Bleeder (node Y) | R413 / R414 to GND | 22 kΩ | Holds the line side at 0 V DC |
| 12 RF filter | FB401 / FB402 ferrite (Sunlord GZ1608D601TF); C410 / C411 to GND | 1 nF 100 V X7R | Keeps RF from the cable out of the card |
| 13 Header | J1401 pin 1 / pin 2 | – | To the XLR |

The photorelay sits on the op-amp side of the DC block, so it never sees the phantom DC; its 60 V off-state rating is not stressed by a phantom source [D AOUT-CALC, Toshiba TLP172AM].

Table: Channel blocks {#tab-channels}

| Output | Converter pins (+ / −) | Op amp | Mutes | Header pins | Mute bit |
|---|---|---|---|---|---|
| OUT1 | 43 / 44 | U401 | K401, K402 | J1401.1 / .2 | P0.0 |
| OUT2 | 41 / 42 | U501 | K501, K502 | J1401.3 / .4 | P0.1 |
| OUT3 | 39 / 40 | U601 | K601, K602 | J1402.1 / .2 | P0.2 |
| OUT4 | 37 / 38 | U701 | K701, K702 | J1402.3 / .4 | P0.3 |
| OUT5 | 35 / 36 | U801 | K801, K802 | J1403.1 / .2 | P0.4 |
| OUT6 | 33 / 34 | U901 | K901, K902 | J1403.3 / .4 | P0.5 |
| OUT7 | 31 / 32 | U1001 | K1001, K1002 | J1404.1 / .2 | P0.6 |
| OUT8 | 29 / 30 | U1101 | K1101, K1102 | J1404.3 / .4 | P0.7 |

All [D AOUT-NET]. TDM slot n goes to output n + 1 (slots 0–7 → OUT1–OUT8) [D AOUT-DSR, TI SBAS448B Fig. 36].

### Headphone path

U1201 (NJM4556AM, DMP-8) is an inverting amplifier with both halves referenced to VMID. Its left input takes CH7_HOT through R1201 39 kΩ, its right input CH8_HOT through R1205 39 kΩ; the feedback resistors R1202 and R1206 are 20 kΩ with 47 pF, so the gain is −0.513 [D BOM, AOUT-DEC; C]. Each output passes 47 Ω (R1203, R1207), a photorelay (K1201, K1202, LEDs in series, switched by Q1201 from HP_ON), and a 220 µF 16 V 105 °C electrolytic (C1204, C1205) to J1201 [D AOUT-NET]. On the amplifier side, R1211 and R1212 (10 kΩ) hold the capacitor at VMID while muted, so unmuting gives no step; on the jack side R1204 and R1208 (10 kΩ) hold the pin at 0 V. Each capacitor therefore pre-charges through 10 kΩ + 10 kΩ in series (left R1211 and R1204, right R1212 and R1208), time constant 4.4 s [C]; D1201 and D1202 (BAV99) clamp the amplifier side to the rails [D AOUT-NET].

R1211/R1212 were changed from 100 kΩ to 10 kΩ, and R1202/R1206 from 10 kΩ to 20 kΩ, before manufacture: this shortens the capacitor pre-charge from about 24 s to about 4.4 s and doubles the headphone level [D AOUT-DEC; C]. The netlist of the order set was exported before this change and the placement list's “Device” column still names the old parts; the BOM and the schematic PDF of this release carry the specified values and win [D AOUT-DEC].

The volume is set digitally by the Hub (router gain); the card has no volume control [D AOUT-REQ].

## Muting {#sec-mute}

### Hardware

Each channel has one photorelay per leg. The two LEDs of a channel are in series: 12V_LED → 1.5 kΩ (R415) → LED of K401 → LED of K402 → an MMBT3904 (Q401) → GND. Q401 is driven from its expander bit through 10 kΩ, with a 100 kΩ pull-down, so a high-impedance expander pin leaves the channel muted [D AOUT-NET]. The headphone pair works the same way (R1213, K1201, K1202, Q1201, HP_ON) [D AOUT-NET].

The LED supply 12V_LED comes from 12V_A through the PNP switch Q202 (SS8550), driven by Q201 from SUP_OK, the open-drain output of the supervisor U203 (TPS3808G01) [D AOUT-NET]. U203 senses 12V_A through R208 220 kΩ / R209 9.1 kΩ: SUP_OK goes low below 9.80–10.60 V [C AOUT-CALC]. Its manual-reset input MR is the expander's global-unmute bit MUTE_ALL_N (P1.0), held low at reset by R211 10 kΩ against the supervisor's internal 70–90 kΩ pull-up (MR 0.42 V) [C AOUT-CALC; D TI SBVS050N]. U203 runs from the card 3.3 V.

An output plays only when all of these hold: the card 3.3 V is up, 12V_A is above the threshold, MUTE_ALL_N = 1, and the channel's bit is 1. Any one of them missing opens the photorelay pair [D AOUT-NET].

Table: Mute states {#tab-mutestates}

| Condition | 12V_LED | Photorelay | Output |
|---|---|---|---|
| Card unpowered, or 12 V off | Off | Open | Muted |
| Power-up, expander not yet configured (all pins inputs, pull-downs) | Off (MR low) | Open | Muted |
| 12V_A below 9.80–10.60 V | Off (supervisor reset) | Open | Muted |
| MUTE_ALL_N = 0 | Off | Open | Muted |
| MUTE_ALL_N = 1, CHn_ON = 0 | On | Open for channel n | Channel n muted |
| MUTE_ALL_N = 1, CHn_ON = 1, 12 V good | On | Closed for channel n | Channel n plays |
| HP_ON = 1 (with MUTE_ALL_N = 1, 12 V good) | On | K1201, K1202 closed | Headphones play |

All [D AOUT-NET, AOUT-FW]. The LED current is 5.3–6.6 mA from 11.4 to 12.3 V (LED forward voltage 1.1–1.4 V), at least 1.7 times the 3 mA maximum trigger current [C DR6, INC-AOUT-AR; D Toshiba TLP172AM].

### Firmware order

The card has no processor: the Hub's unmute write is its "go" [D AOUT-REQ]. The order below is from the firmware brief AOUT-FW [D]:

1. At reset every expander pin is an input; the pull-downs keep the card muted.
2. Write the expander output registers 0x02 and 0x03 to 0x00, then the configuration registers 0x06 = 0x00 and 0x07 = 0xE2. Read P1.1: if 0, report "12 V missing: fit the slot's 12 V jumper" and stop.
3. Start the TDM C clocks; set up the converter with register 0x40 = 0xED and 0x41 = 0x80 OR FMTDA (@tab-tdm), with its soft mute (MUTDA) on.
4. Wait until at least 16 s after the card's 12 V came up (headphones: 20 s after 12V_A).
5. Set MUTE_ALL_N = 1, then CHn_ON = 1 for the channels in use (and HP_ON = 1), then switch the converter's soft mute off.
6. To mute: converter soft mute on → CHn_ON = 0 and HP_ON = 0 → MUTE_ALL_N = 0 if wanted.

The converter's soft mute comes first and goes last, because the open photorelay still passes high frequencies through its off capacitance (@tab-bydesign) [D AOUT-REV C1].

The Hub also mutes the card on any slot power warning (12 V under- or over-voltage, a power-good drop) before the hardware mute trips, so a fast 12 V loss at full scale gives no clipped burst at the outputs [D AOUT-DEC P4]. With at least 25 ms of warning it uses the converter's soft mute (MUTDA, a ramp of about 21 ms); with less, it also sets the fast output power-down OPEDA = 1111 (register 0x42, bits 7–4), which takes the outputs straight to VCOM because PSMDA = 1 [D AOUT-DEC §8].

## Power {#sec-power}

### Power tree

Table: Card rails {#tab-rails}

| Rail | From | Made by | Feeds | Source |
|---|---|---|---|---|
| 5V_SLOT | J101 pins 2, 4 | Motherboard | U201 input; 2.2 kΩ bleeder R201 (below 0.3 V in 500 ms after switch-off) | [D AOUT-NET] |
| 3V3 (card) | 5V_SLOT | U201 AMS1117-3.3, 3.201–3.399 V over load and temperature [D AMS1117]; 2 × 10 µF tantalum output capacitors (C203, C220) | Converter VDD, TCA9535, TCA9517A side B, SN74LVC1G07, TPS3808, status LEDs; bleeder R202 6.8 kΩ | [D AOUT-NET] |
| 3V3_SLOT | J101 pins 1, 17 | Motherboard | U101 and U102 side A only (≤ 5 mA) | [D AOUT-NET] |
| 12V_SLOT → 12V_A | J101 pin 15 | FB201 ferrite (100 Ω at 100 MHz, 0.15 Ω DC, 800 mA) and 2 × 10 µF | Output op amps, VMID buffer, headphone amp, BAV99 clamp rail, Q202, supervisor and 12 V present dividers | [D AOUT-NET] |
| 12V_PRE | 12V_A | R203–R205, 3 × 100 Ω 1206 in parallel = 33 Ω | U202 input; ≥ 7.7 V at the lowest 12 V | [D AOUT-NET; C AOUT-CALC] |
| VCC_A | 12V_PRE | U202 TPS7A4901 with R206 39 kΩ / R207 12 kΩ, 10 nF feed-forward and noise capacitors | Converter VCC1, VCC2; 4.92–5.23 V, nominal 5.04 V (VFB 1.185 V) | [D AOUT-NET; C AOUT-CALC] |
| VMID | 12V_A | R215/R216 100 kΩ divider with 2 × 22 µF, U204 (OPA1612 follower), R217 47 Ω and 22 µF | Op-amp references, the 100 kΩ bias resistors at every node X and the headphone bias; about 6.0 V at 12 V | [D AOUT-NET; C] |
| 12V_LED | 12V_A | Q202, switched by the supervisor | Photorelay LED strings (@sec-mute) | [D AOUT-NET] |

The slot 5 V reaches about 4.73–4.76 V at the card, so the converter's analogue 5 V is made from 12 V instead, to keep the full output level [D AOUT-REQ]. The card 3.3 V is never joined to the slot 3.3 V [D AOUT-NET].

At power-off, D203 and D204 (B5819W) let the VMID capacitors discharge into 12V_A instead of into the op-amp inputs [D AOUT-NET, AOUT-REV B3].

### Status inputs

- 12 V present: R218 100 kΩ / R219 33 kΩ from 12V_A to expander P1.1 (12V_SENSE): 2.98 V at 12 V, 2.44 V at 10 V, 3.95 V at 15.7 V; it reads 1 above about 9.3 V (input high 2.31 V), inside the expander's 5.5 V recommended input maximum (6 V absolute) [C AOUT-CALC; D TI TCA9535]. It does not depend on the global mute [D AOUT-NET].
- The motherboard has no "12 V jumper fitted" sense bit; the card reports a missing 12 V rail itself [D slot standard v0.8.1 §5.4].

### Protection

- The card has no fuse or eFuse of its own on 12 V or 5 V; the motherboard measures each slot's currents and switches off and latches a slot above its declared peak [D slot standard v0.8.1 §5.5]. This is why the 12 V peak is declared at 380 mA (@sec-current).
- The AMS1117 survives the 5.96 V motherboard fault case [D AMS1117; C AOUT-CALC].
- The TDM C lines reach the card only through the motherboard's per-slot buffers, which are high-impedance while the slot is off, so the unpowered converter is not back-fed [D AOUT-REV B7].
- If phantom power is applied to the outputs of an unpowered card, the BAV99 upper diodes can lift 12V_A (@sec-limitations).

## Thermal {#sec-thermal}

Rule: every part stays at least 10 K below its datasheet rating at a 35 °C room with the fan on [D slot standard v0.8.1 §9]. The slot standard names the Audio OUT Card as the hottest card in the box [E slot standard v0.8.1 §9]. The card mean is calculated at about 74 °C, 83 °C at heavy load [C INC-AOUT-AR].

Table: Estimated dissipation and temperatures (none measured) {#tab-thermal}

| Part | Case | Estimate | Limit (rating − 10 K) | Source |
|---|---|---|---|---|
| U202 TPS7A4901 | Worst normal case: 12.3 V, 110 mA, 70 °C local air, θJA 63.4 K/W | 0.41 W, Tj about 96 °C | 115 °C | [C INC-AOUT-AR; D TI SBVS121E] |
| U202 TPS7A4901 | Slot 12 V at the 15.7 V over-voltage cut-off (fault only) | 0.79 W, Tj about 120 °C | 115 °C | [C INC-AOUT-AR; AOUT-REV C3: accepted as a fault-only state] |
| R203–R205 pre-drop | Worst normal case | 0.13 W each, 54 % of rating; 0.40 W in all | – | [C AOUT-CALC] |
| U1201 NJM4556AM | 0 dBFS sine on both sides into 32 Ω (gain 0.513), 70 °C local air | 187–277 mW against the 300 mW package rating; Tj about 103–114 °C at θJA 120–160 K/W (the maker gives no θJA); about 162 °C at the 333 K/W implied by the 300 mW rating. At the firmware cap of −12 dB (@sec-j1201): about 187 mW (213 mW into a shorted plug), Tj about 92–100 °C | OPEN (no Tj rating published; ambient rating 85 °C) | [E INC-AOUT-AR; D Nisshinbo (formerly JRC) NJM4556AM; D AOUT-DEC P2] |
| U201 AMS1117-3.3 | 5.06 V in, about 0.1 A | 0.17 W, about +10 K | – | [C, E AOUT-CALC] |
| U301 PCM1690 | 48 kHz, 70 °C local air, 29.2 K/W | 558 mW typical, 847 mW maximum; Tj about 95 °C at the maximum | Local air below 75 °C (ambient rating 85 °C) | [D TI SBAS448B §6.7; C INC-AOUT-AR] |
| U401–U1101, U204 OPA1612 | Full scale into 600 Ω loads, 70 °C local air, 150 K/W (SOIC-8) | About 176 mW per package; Tj about 90–96 °C | 115 °C (operating range to 125 °C) | [C, E INC-AOUT-AR; D TI SBOS450C] |
| Logic ICs (85 °C ambient types) | Local air | About 68–70 °C, 5–7 K below the 75 °C limit | 75 °C | [E AOUT-CALC] |
| TLP172AM | – | Rated −40 to 110 °C | 100 °C | [D Toshiba TLP172AM §6] |

- The converter LDO U202 and the pre-drop resistors sit low at the front edge, next to the front guide contact zone, as the slot standard asks for hot parts [D AOUT-LAY, slot standard v0.8.1 §9]. The converter U301 sits about 17 mm from U202 [C CPL].
- The electrolytics C1204 and C1205 are 105 °C, 2000 h parts [D DMBJ RVT series].
- The guide contact zones are GND copper on the outer layers, stitched to the inner ground planes; the solder side presses on the guide's soft pad and is the cold face [D AOUT-LAY, slot standard v0.8.1 §9]. Pad and spring strip are a condition for use: limitation 33, @sec-limitations.
- The bench heat test (INC-AOUT-TP stage 10) decides; the NJM4556AM stays OPEN until TP step 10.4 [T AOUT-TST].

## Mechanical {#sec-mechanical}

![Component-side drawing of the Audio OUT Card, 65.0 mm wide and 100.0 mm tall. The slot header J101 runs along the bottom edge with pin 1 at the front (left). The four output headers J1401 to J1404 and the headphone header J1201 stand in a column at the rear edge (right), with the two 220 µF capacitors near the top. Two columns of parts run up the front half: the eight output op amps U401 to U1101 at the front edge and the 16 photorelay mutes beside them; the headphone amplifier U1201 and its two photorelay mutes sit at the top. The converter U301 and its supply LDO U202 sit above the header at the front; the logic, the 3.3 V regulator, the supervisor and the VMID buffer sit above the header toward the rear. Grey strips mark the guide contact zones, hollow squares mark the 11 test pads and black dots the three fiducials. Notes above and below the drawing explain the coordinates and the symbols. The text version and the tables below the figure give the same positions.](figures/board_outline.svg)

Figure: Board outline, keep-out zones and main part positions (drawn from the order files by make_outline_svg.py) {#fig-outline}

**Text version.** Card coordinates in mm, seen from the component side: y runs along the 65 mm edge from the front edge (y 0, the J101 pin-1 end) to the rear edge (y 65); z runs from the header edge (z 0) to the top edge (z 100). Card y and z are the Mid X and Mid Y columns of the placement list.

- Outline: 65.0 × 100.0 mm rectangle (outline Gerber 0–65.000 × 0–100.000 mm), 1.6 mm nominal (1.538 mm in the nominal JLC06161H-3313 stack-up) [D AOUT-GBR, AOUT-JLC]. No mounting holes and no non-plated holes; the order set has no NPTH drill file [D AOUT-GBR].
- J101: centre (32.50, 5.31); pin 1 at (8.37, 4.04), square pad; odd row at z 4.04, even row at z 6.58, pitch 2.54 mm; holes Ø1.02 mm; the body spans y 6.9–58.1, and the right-angle pins pass the bottom edge to about z −6.3 [D AOUT-GBR, AOUT-LAY part export].
- Output headers (holes Ø1.0 mm, pitch 2.5 mm, row at y 55.61, body to the rear edge y 65.0, opening toward the rear): J1401 pins 1–4 at z 30.69 / 33.19 / 35.69 / 38.19; J1402 at z 44.63–52.13; J1403 at z 58.57–66.07; J1404 at z 72.52–80.02 [D AOUT-GBR].
- J1201: pins 1–4 at y 55.61, z 86.46 / 88.96 / 91.46 / 93.96 [D AOUT-GBR].
- Output op amps U401–U1101 at y 5.83, z 30.80 to 88.50 (8.2 mm steps); photorelay pairs at y 20.24 and 24.74, from z 31.01 (K401, K402) to z 88.81 (K1101, K1102) [D CPL].
- Headphone block: U1201 (6.79, 95.65), K1201 (14.84, 95.54), K1202 (23.05, 95.44), C1204 (38.54, 95.95), C1205 (47.69, 95.95) [D CPL].
- Converter and supplies: U301 (21.00, 17.00), U202 (5.35, 11.17), R203–R205 near (4.4–5.6, 16.6–25.5), FB201 (10.24, 25.62), U201 (58.00, 11.97), U204 (44.60, 18.96), U203 (56.02, 18.59) [D CPL].
- Logic: U1301 (35.08, 11.85), U102 (32.91, 18.95), U103 (36.55, 17.40), U101 (33.29, 23.59), LED1301 (32.83, 26.13), LED1302 (36.33, 26.13) [D CPL].
- Fiducials (1.0 mm copper, 2.0 mm mask opening): (17.60, 25.40), (60.40, 4.00), (51.80, 83.00) [D AOUT-GBR].
- Guide contact zones drawn: front y 0–3, z 0–84; rear y 62–65, z 0–26 (@tab-keepout).
- Test pads: positions in @tab-tp.

### Keep-out zones and limits

Table: Keep-out zones and height limits {#tab-keepout}

| Zone or limit | Value | Source |
|---|---|---|
| Front guide contact zone | y 0–3, z 0–84: GND copper and stitching vias only, no parts or tracks | [D AOUT-LAY, slot standard v0.8.1 §9] |
| Rear guide contact zone (slot S2) | y 62–65, z 0–26; the lowest header starts above z 26 | [D AOUT-LAY] |
| Rear edge | The XH bodies reach the rear edge (y 65.0); a mated plug and its lead continue behind the card into the space behind slot S2 | [D AOUT-LAY part export] |
| Component side height | ≤ 12 mm | [D slot standard v0.8.1 §3] |
| Solder side height | ≤ 2 mm; no parts on the solder side, only the through-hole pins of J101 and the XH headers | [D slot standard v0.8.1 §3, AOUT-LAY] |

Table: Tallest parts on the component side {#tab-heights}

| Part | Height | Source |
|---|---|---|
| C1204, C1205 electrolytics | Ø6.3 × 7.7 mm | [D DMBJ RVT1C221M0607] |
| J1401–J1404, J1201 (side entry) | OPEN: height not checked here (JST XH side-entry drawing); body 11.8 mm deep along the card in the part export | [D AOUT-LAY part export] |
| U1201 and the op amps | Below the electrolytics (SOIC-8 / DMP-8) | [E] |

The fit of the mated plugs and the lead bend behind the rear edge is to be checked on the first card (OPEN).

### Board build

- 6 layers, JLCPCB stack-up JLC06161H-3313, 1.6 mm (1.538 mm nominal for this stack-up), 1 oz outer and 0.5 oz inner copper; FR-4 TG155 [D AOUT-JLC].
- Layer use: L1 signals and parts / L2 GND / L3 signals / L4 GND / L5 12V_A, VMID and 3V3 pours with GND fill / L6 signals [D AOUT-ORD, AOUT-GBR].
- ENIG 1 µ" finish, green solder mask, white silkscreen [D AOUT-JLC]. ENIG for the 0.5 mm-pitch HTSSOP-48 of U301 [D AOUT-ORD].
- Vias: 1398 with a 0.20 mm hole and 0.457 mm pad, all epoxy-filled and capped (POFV), via-in-pad included [C AOUT-GBR drill file; D AOUT-JLC]. No impedance control; IPC Class 2; flying-probe and 4-wire Kelvin test [D AOUT-JLC].
- Through holes: 40 × Ø1.02 mm (J101), 20 × Ø1.0 mm (XH headers) [C AOUT-GBR drill file].
- Assembly: JLCPCB Economic PCBA, top side only. JLCPCB fits all 422 BOM parts (59 lines), including the through-hole J101, J1201 and J1401–J1404, which it solders by hand [D AOUT-JLC, AOUT-ORD]. Not fitted (DNP): R102 and the 11 test pads [D AOUT-ORD].

## Firmware interface {#sec-firmware}

The firmware is not written. This section describes what the hardware needs; the firmware brief AOUT-FW holds the full set-up order [T].

### TDM C input format {#sec-tdm}

Table: TDM C on the Audio OUT Card {#tab-tdm}

| Item | Value | Source |
|---|---|---|
| Role | The card only receives; the Hub drives bit clock (pin 31), frame sync (pin 32) and data (pin 33). Pin 36 (TDM C DIN) is not connected | [D AOUT-NET] |
| Format | 8 slots × 32 bit, 24-bit data MSB first, fs 48 kHz, bit clock 12.288 MHz (256 fs) on DIN1 | [D AOUT-REQ, AOUT-DSR] |
| Frame alignment | 24-bit left-justified TDM (frame sync high first, no bit delay) or 24-bit I²S TDM (one-bit delay); the converter's format register must match what the Hub sends (OPEN until the firmware sets it) | [D AOUT-DSR, TI SBAS448B §7.4.2] |
| System clock | SCKI = BCK through R304 0 Ω (256 fs); the PCM1690 needs no fixed phase between SCKI and BCK/LRCK, only a fixed ratio; the system-clock duty cycle must be 40–60 % (@tab-timing) | [D AOUT-NET; TI SBAS448B §7.4.3, §6.8] |
| Control mode | Software (I²C) only: in hardware mode TDM needs SCKI at 512 fs | [D TI SBAS448B Table 5, AOUT-DSR] |
| Mode control, register 0x40 | 0xED: MRST = 1, SRST = 1; AMUTE[3:0] = 1011 (mute on the DAC-disable command, on asynchronous clocks and on SCKI halt; zero detect off, so silence does not mute); SRDA = 01, single rate. Single rate is required: with SCKI = BCK = 256 fs the automatic mode would pick dual rate and lose outputs 5–8 | [D AOUT-DEC §8, TI SBAS448B Table 12; AOUT-REV A3] |
| Format, register 0x41 | 0x80 OR the format bits FMTDA: PSMDA = 1, so that a fast output power-down (OPEDA) goes to VCOM instead of AGND, which would thump through the DC-block capacitors. FMTDA follows the frame alignment above (OPEN) | [D AOUT-DEC §8, TI SBAS448B] |
| Slot map | Slot 0 → OUT1 … slot 7 → OUT8; slots 0–1 are the hall pair | [D AOUT-DSR, AOUT-FW] |
| Clock loss | The converter resets internally and returns by itself; its output goes to VCOM | [D TI SBAS448B §7.3] |
| ID format mask | 0x0004 (bit 2: 8 × 32 bit at 12.288 MHz, bus C) | [D AOUT-FW] |
| BCK duty cycle from the Hub | The TDM C source is the ESP32-P4 I²S controller through the motherboard's slot buffer. The motherboard guarantees 40–60 % by a firmware rule: BCK comes from an even integer divider of the main audio clock MCLK, never 1 or an odd number (plan: MCLK 49.152 MHz, bus C BCK = MCLK / 4), giving 50 % nominal and about 47.5–52.5 % with buffer and trace asymmetry. Verified at the bench (motherboard scope check at the slot, INC-AOUT-TP step 4.3): OPEN | [D AOUT-DEC P6; E] |
| Bench proof | The SCKI = BCK clocking has never been run on a bench; INC-AOUT-TP steps 4.3 and 6.11 test it (@sec-limitations) | [D AOUT-TST] |

### I²C map {#sec-i2c}

Table: I²C devices {#tab-i2c}

| Bus | Device | Address (7-bit) | Notes | Source |
|---|---|---|---|---|
| Slot I²C (pins 3, 5), behind U102 | U301 PCM1690 | 0x4E (MODE = 0, ADR0 = 0, ADR1 = 1) | The Audio IN Card's converter also uses 0x4E on its own slot branch; the Hub opens one branch at a time | [D AOUT-NET; slot standard v0.8.1 §6.4] |
| Slot I²C, behind U102 | U1301 TCA9535 | 0x24 (A2 = 1, A1 = 0, A0 = 0) | No internal pull-ups | [D AOUT-NET] |
| ID bus (pins 27, 28) | U101 AT24CS02 | 0x50 record, 0x58 serial number | Not on the slot I²C bus | [D AOUT-NET, Microchip DS20006330A] |

Both slot-bus addresses are clear of the reserved list of slot standard v0.8.1 §6.4 [C]. The bus runs at 100 kHz through the TCA9517A; the buffer has pull-ups of 4.7 kΩ on its card side (R103, R104) and none on the slot side [D AOUT-NET, AOUT-FW].

### Expander bit map {#sec-expander}

U1301 has no reset pin. At power-up all pins are inputs; pull-downs hold the outputs in the safe state. The output registers start at 0xFF, so the firmware writes registers 0x02 and 0x03 to 0x00 before it writes the configuration registers 0x06 and 0x07 [D TI TCA9535, AOUT-FW].

Table: TCA9535 port map [D AOUT-NET, AOUT-FW] {#tab-expander}

| Port (pin) | Net | Direction | Function | Reset state |
|---|---|---|---|---|
| P0.0 (4) | CH1_ON | Output | OUT1 photorelay pair: 1 = unmuted | Muted (R420 100 kΩ pull-down) |
| P0.1 (5) | CH2_ON | Output | OUT2 | Muted (R520) |
| P0.2 (6) | CH3_ON | Output | OUT3 | Muted (R620) |
| P0.3 (7) | CH4_ON | Output | OUT4 | Muted (R720) |
| P0.4 (8) | CH5_ON | Output | OUT5 | Muted (R820) |
| P0.5 (9) | CH6_ON | Output | OUT6 | Muted (R920) |
| P0.6 (10) | CH7_ON | Output | OUT7 | Muted (R1020) |
| P0.7 (11) | CH8_ON | Output | OUT8 | Muted (R1120) |
| P1.0 (13) | MUTE_ALL_N | Output | Global unmute: 1 = allowed; 0 holds the supervisor in reset, so every LED string loses its supply | Muted (R211 10 kΩ pull-down) |
| P1.1 (14) | 12V_SENSE | Input | 12 V present: 1 above about 9.3 V [C]; valid also while muted | – |
| P1.2 (15) | LED1 | Output | LED1301 through R1310 470 Ω; 1 = on | Off (R1301 10 kΩ) |
| P1.3 (16) | LED2 | Output | LED1302 through R1311 470 Ω | Off (R1302) |
| P1.4 (17) | HP_ON | Output | Headphone photorelay pair: 1 = unmuted | Muted (R1303 10 kΩ) |
| P1.5 (18) and P1.6 (19) | EXP_SP6 | Input only | Spare; the two pins are joined on the board: never set either as an output | Low (R1305 10 kΩ) |
| P1.7 (20) | EXP_SP7 | Input | Spare | Low (R1306 10 kΩ) |

Configuration 0x07 = 0xE2 makes P1.0, P1.2, P1.3 and P1.4 outputs and keeps P1.1 and P1.5–P1.7 inputs [D AOUT-FW; C]. The expander INT output (pin 1) has a 10 kΩ pull-up (R105) and drives INT_N through U103 [D AOUT-NET]. The status LEDs draw about 3 mA each [E AOUT-NET].

Firmware rules from the hardware [D AOUT-FW]:

- An OUT-card reset or power loss resets the expander and mutes the card. Poll configuration registers 0x06/0x07 (or watch INT_N); after a reset, run the start sequence again from step 2, in order.
- P1.1 falling mutes the card in hardware already; the firmware logs it and restarts from step 2 when P1.1 returns.
- The hardware analogue mute pin of the converter is not used; the converter mutes over I²C only.

### ID record {#sec-idrecord}

The ID record v1 is 128 bytes, little-endian, with a CRC-32 over 0x00–0x7B [D slot standard v0.8.1 §7]. The EEPROM's write-protect pin is pulled high to 3V3_SLOT by R101 10 kΩ (write-protected); R102 (0 Ω to ground) is not fitted [D AOUT-NET]. The record is written once per card at bench bring-up with no soldering: a temporary short across the R102 pads (a 2-pin spring probe or tweezers) is held while the Hub's `id write <slot>` command runs (under 1 s, with CRC check and read-back) [D AOUT-DEC P7]. The record content itself is still OPEN in several fields. Fields that the sources do not settle are OPEN; the integrator sets them.

Table: ID record v1 fields for the Audio OUT Card (offsets and sizes from slot standard v0.8.1 §7) {#tab-idrecord}

| Offset | Size (bytes) | Field | Planned value | Source |
|---|---|---|---|---|
| 0x00 | 4 | Magic | “INCL” | [D slot standard] |
| 0x04 | 1 | Format version | 1 | [D slot standard] |
| 0x05 | 1 | Record length | 128 | [D slot standard] |
| 0x06 | 2 | Card type | OPEN (card-type registry) | – |
| 0x08 | 2 | Hardware version MAJOR (0x08), MINOR (0x09) | OPEN (mapping of v1.0.0-rc.1) | – |
| 0x0A | 2 | Vendor | 0x0001 (EcoFrames) | [D slot standard] |
| 0x0C | 16 | Serial | Copy of the EEPROM factory serial number, zero-padded | [D slot standard] |
| 0x1C | 2 | 5 V peak current, mA | 240 | [D AOUT-FW] |
| 0x1E | 2 | 12 V peak current, mA | 380 | [D AOUT-FW] |
| 0x20 | 1 | 5 V input capacitance, µF | OPEN; 42.7 µF with the 3.3 V rail, 10.1 µF on the pins (limit 47 µF) | [C AOUT-NET] |
| 0x21 | 1 | Power flags | Bit 0 = 1 (needs 12 V after 5 V); bit 1 = 0 (no SYNC_400K) | [C AOUT-NET] |
| 0x22 | 1 | TDM buses listened | 0x04 (bit 2, bus C) | [C AOUT-NET] |
| 0x23 | 1 | TDM buses driven on DIN | 0x00 (the card sends no TDM data) | [C AOUT-NET] |
| 0x24–0x26 | 3 | First TDM slot per bus A, B, C | 0, 0, 0 (bus C byte at 0x26) | [D AOUT-DSR] |
| 0x27–0x29 | 3 | Number of TDM slots per bus A, B, C | 0, 0, 8 (bus C byte at 0x29) | [D AOUT-DSR] |
| 0x2A | 1 | Slot width, bits | 32 | [D AOUT-REQ] |
| 0x2B | 5 | Slot pins used (bit n−1 = pin n) | OPEN; the 13 signal and power pins of @tab-j101 give the mask 0x01CC01C01F (ground pins not counted) | [C AOUT-NET] |
| 0x30 | 8 | I²C addresses used | 4E 24 00 00 00 00 00 00 | [D AOUT-FW] |
| 0x38 | 1 | Bus flags | Bit 1 = 1 (INT_N used); bits 0 and 2 = 0 | [C AOUT-NET] |
| 0x39 | 2 | Minimum hub protocol version | OPEN | – |
| 0x3B | 1 | Hardware version PATCH | OPEN | – |
| 0x3C | 2 | Supported TDM formats | 0x0004 | [D AOUT-FW] |
| 0x3E | 2 | 5 V busy current, mA | 80 | [D AOUT-FW] |
| 0x40 | 2 | 12 V busy current, mA | 250 | [D AOUT-FW] |
| 0x42 | 2 | Aux 5 V peak current, mA | 0 (no aux lead) | [D AOUT-FW] |
| 0x44 | 2 | Aux 5 V busy current, mA | 0 | [D AOUT-FW] |
| 0x46 | 54 | Text body (fixed key list) | OPEN | – |
| 0x7C | 4 | CRC-32 | Over 0x00–0x7B | [D slot standard] |

The firmware brief also asks for a flag "bit 3 = 1: slot I²C at most 100 kHz" [D AOUT-FW]. Slot standard v0.8.1 defines only bits 0–2 of the bus flags (0x38), so where this flag goes is OPEN.

## Compliance and environment {#sec-compliance}

- There are no measured values yet. The card is a sub-assembly for use inside the Inclusia Hub and carries no conformity marking; the box-level EMC and safety targets are set in the Hub's own documents (OPEN here).
- The outputs are designed to survive 48 V phantom power (IEC 61938 P48: 48 ± 4 V through 6.8 kΩ per leg) fed into them, muted or unmuted, powered or not [T AOUT-TST; C AOUT-CALC].
- The card runs from the slot's low-voltage supplies; the highest voltage it makes is 12 V. An external phantom source can put up to about 52 V on the output side of the DC block [C AOUT-CALC].
- Licences: hardware CERN-OHL-S-2.0, documents CC BY-SA 4.0, scripts MIT.

## Known limitations {#sec-limitations}

1. **No measured values yet.** Every value is calculated, estimated or taken from datasheets and design documents.
2. **No firmware.** The card driver, the mute order and the ID record content are planned only (@sec-firmware).
3. **Converter clock not bench-proven.** The PCM1690 runs with SCKI = BCK at 256 fs in software mode, which the datasheet allows; the bench test (INC-AOUT-TP steps 4.3 and 6.11; row T7 of the internal plan) has never been run. The CS2100 clock-generator option was deleted from v1.0.0-rc.1, so there is no fallback clock on the board; INC-AOUT-TP compares THD+N with a clean external clock fed through R304 lifted [D AOUT-TST, AOUT-DSR].
4. **U201 part.** The BOM lists LCSC C6186 for U201 (AMS1117-3.3); the BOM may change in a later version [D AOUT-ORD].
5. **Reflow ratings to confirm (OPEN).** Ask JLCPCB to confirm the 255 ± 5 °C Economic profile for 19 parts with no published ≥ 260 °C rating, among them the TLP172AM (no MSL published) and the 220 µF electrolytics (260 °C for 5 s, one reflow only). U203 (TPS3808 in the DRV package) is rated 260 °C, MSL 1 [D, TI Package Option Addendum].
6. **U301 solder-mask dam** is 0.092 mm, under JLCPCB's 0.10 mm minimum; gang relief between the pins was accepted. Check U301 for bridges under magnification before the first power-up [D AOUT-DEC, AOUT-TST].
7. **Via-in-pad on small parts:** 28 0402 parts have a via fully or partly in one pad (confirmed by the hardware inspector's order-gate count), for example C501 and R511; they and the TSSOP pins with vias in the pad were accepted with filled and capped vias. INC-AOUT-BG lists them; INC-AOUT-TP step 0.2 inspects all of them for tombstones [D AOUT-DEC, AOUT-INS].
8. **Mute off-isolation** is only about −40 dB at 20 kHz into 10 kΩ, because of the photorelay off capacitance. The converter's soft mute must come first [C AOUT-REV C1].
9. **Power-down transients:** when 12 V falls, VMID and the muted nodes follow, giving a common-mode step of about −1.1 V per leg; the headphone clamps D1201/D1202 can pull the amplifier side down with 12V_A and couple a step to the headphones. Balanced inputs reject most of the line step; the size is to be measured (bench) [E AOUT-REV C2, AOUT-DEC]. The next board version adds a series resistor before the headphone clamp or moves it to the jack side.
10. **VMID crosstalk into the headphones:** R217 sits outside the U204 follower loop, so low-frequency current from the eight output stages modulates VMID, which the headphone amplifier passes on (estimate about −47 dB for one channel at 20–100 Hz). The balanced line outputs cancel it [E AOUT-REV]. The next board version puts R217 inside the loop or enlarges C218.
11. **VMID capacitors are X5R:** their DC bias lowers the capacitance and the 2.2 s time constant, so the power-up bump can reach 0.32–0.41 V instead of the 0.28 V nominal; INC-AOUT-TP step 5.1 records it [C, E INC-AOUT-AR; AOUT-REV].
12. **NJM4556AM heat is OPEN:** at full headphone level it dissipates up to about 277 mW against its 300 mW package rating, and its junction temperature (about 103–114 °C; 92–100 °C at the −12 dB firmware cap, 187 mW) is estimated only. Until INC-AOUT-TP step 10.4 (row 22 of the internal plan) decides, the firmware caps the headphone output at −12 dB digital (@sec-j1201) [E INC-AOUT-AR; D AOUT-DEC P2].
13. **TPS7A4901 at the 12 V over-voltage cut-off** (15.7 V) reaches about 120 °C (0.79 W), over the 115 °C rule limit; accepted as a fault-only state [C INC-AOUT-AR, AOUT-REV C3].
14. **Surge-resistor pulse rating:** the 47 Ω 1206 resistors take about 7.4 mJ and 33 W peak per phantom short; the maker's pulse curve was not checked (OPEN, INC-AOUT-TP step 7.2) [C INC-AOUT-AR].
15. **No TVS on the outputs:** an ESD strike at the XLR reaches the 1 nF 0603 capacitor first, then the BAV99 through the DC block [E AOUT-REV C8].
16. **No shield pin on the card:** the RF capacitors return to card ground, which reaches the chassis only through the slot connector [E AOUT-REV C7].
17. **Phantom into an unpowered card** can back-power 12V_A through the BAV99 upper diodes, up to about 122 mA with phantom on all 16 legs [C AOUT-REV C9].
18. **No 3.3 V brown-out supervisor:** in a partial 3.3 V sag the supervisor and the expander may keep the outputs unmuted while the converter is out of its supply range [E AOUT-REV C10].
19. **AMS1117 minimum load:** with the converter idle the 3.3 V load can be under the regulator's 10 mA minimum, so the output may creep up; bench check at 5 V only, no clocks [D AMS1117, AOUT-REV C4].
20. **Converter outputs sink DC** of about 130 µA into the VMID-referenced filter; the datasheet only specifies loads to ground. The bench THD+N test checks the effect [C AOUT-REV C6].
21. **DC-block capacitors are X7S ceramics:** into 600 Ω at 20–60 Hz, and with phantom applied, their voltage coefficient can raise distortion and move the bass corner [E AOUT-REV C11].
22. **1210 capacitors near the rear connectors** can crack if the board flexes when leads are plugged in; a cracked capacitor with phantom applied feeds DC into the clamp node [E AOUT-REV C12].
23. **Silkscreen:** 92 of 434 designators fit on the top side; the rest are in the placement list [D AOUT-GBR].
24. **Layout items for the next board version:** one DAC_OUT7P bottom-layer leg crosses a 12V_A strip edge without a stitching capacitor; inner-layer 12V_A and VMID pour pieces; the 1.10 mm test-pad footprint and its 0.132 mm gap to a ground via; a via inside one fiducial's clear ring [D AOUT-DEC].
25. **ID record writing:** the write protection is released by a temporary short across the R102 pads while the Hub's `id write` command runs, once per card at bring-up [D AOUT-DEC P7]; several record fields are still OPEN (@sec-idrecord).
26. **Bus flag for 100 kHz** has no defined bit in slot standard v0.8.1 (@sec-idrecord).
27. **Output noise** is an estimate only (about −93.9 dBu typical, −89.6 dBu worst, @tab-bydesign), and no noise target is set (OPEN); TP measures it at digital zero.
28. **Harness:** the XLR and headset jack wiring and the fit of the mated XH plugs behind the rear edge are to be checked on the first card (OPEN).
29. **No hardware limit on the headphone level:** the safe start level relies on the firmware's −12 dB default and its −12 dB cap (@sec-j1201).
30. **LED-string resistors:** the nine 1.5 kΩ 0603 resistors run at about 65 % of their 0.1 W rating (117 mW only in the 15.7 V fault band), above the 60 % rule; accepted for v1.0.0-rc.1, INC-AOUT-TP step 3.10 measures the string current; the next board version uses 1206 parts or 2 × 3.0 kΩ [C INC-AOUT-AR; D AOUT-DEC P1].
31. **5 V capacitance at the limit:** 42.7 µF nominal reaches 47.0 µF, the slot limit, only at +10 % capacitance tolerance; accepted for v1.0.0-rc.1, the next board version trims one capacitor [C INC-AOUT-AR; D AOUT-DEC P3].
32. **Clipping before the mute:** with a fast 12 V drop at full scale, the op amps can clip at about the same 12 V level at which the supervisor mutes (9.8 V into 10 kΩ, 10.2 V into 600 Ω), so a short clipped burst is possible; at −6 dBFS there is none. The Hub soft-mutes the card on any slot power warning before the hardware mute trips [C INC-AOUT-AR; D AOUT-DEC P4].
33. **X5R capacitors near the front edge need the pad and the spring strip.** They are rated 85 °C; the 10 K rule asks for 75 °C. Calculated for the board under them, 35 °C room, fan on, not measured [C INC-AOUT-AR]: **card not pressed to the guide:** C205, C207, C208 and C209 75–88 °C, at heavy load 82–97 °C; C212, C301, C304, C305, C307 and C310 70–84 °C, at heavy load 77–93 °C, so the parts can be above their rating; **card pressed with pad and spring strip:** C205 and C207 to C209 71 °C, at heavy load 78 °C; C212 67 °C, at heavy load 74 °C. Above their rating the parts lose capacitance and age faster. Condition for use: the card is pressed to the front guide with the pad and the spring strip, never with the pad alone [D AOUT-DEC]. **Never run the card at heavy load without the pad and the spring strip.** INC-AOUT-TP step 10.8 measures C205 and C208.

## Abbreviations {#sec-abbr}

Table: Abbreviations {#tab-abbr}

| Term | Meaning |
|---|---|
| BCK, BCLK | Bit clock of the TDM bus |
| BOM | Bill of materials |
| COFF | Off-state output capacitance of a photorelay |
| CPL | Component placement list |
| DAC | Digital-to-analogue converter (here U301, PCM1690) |
| dBFS | Decibels relative to digital full scale |
| dBu | Audio level in decibels relative to 0.775 V rms |
| DC block | Capacitors in series with the output that pass audio but stop DC |
| DIN, DOUT | TDM data; on the slot, DOUT is from the Hub to the card |
| DNP | Do not populate (position not fitted) |
| ENIG | Electroless nickel, immersion gold (PCB finish) |
| ESD | Electrostatic discharge |
| HBM, CDM | Human-body and charged-device ESD models |
| I²C | Two-wire control bus |
| I/O expander | U1301, the chip that gives the Hub on/off control lines on the card (mutes, LEDs) |
| ID record | Card description in the ID EEPROM (slot standard §7) |
| LDO | Low-dropout linear regulator |
| LRCK, WS | Frame sync (word select) of the TDM bus |
| MFB | Multiple-feedback active filter |
| MR | Manual-reset input of the supervisor |
| OPEN | Not settled by the sources |
| PCBA | PCB assembly |
| Photorelay | Solid-state relay: an LED that switches two MOSFETs through an optical link |
| POFV | Plated over filled via (epoxy-filled and capped) |
| SCKI | System clock input of the converter |
| SNR | Signal-to-noise ratio |
| TDM | Time-division multiplexed audio bus |
| THD+N | Total harmonic distortion plus noise |
| VCOM | Common-mode voltage output of the converter |
| VMID | The card's mid-rail reference, about half of 12V_A |
| XLR | Round locking three-pin audio connector |

## Related documents and resources {#sec-related}

- INC-AOUT-PB, Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief, rev 1.2.
- INC-AOUT-AR, Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report, rev 1.2: the evidence behind the [C] values.
- INC-AOUT-TP, Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan, rev 1.2.
- INC-AOUT-BG, Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note, rev 1.2.
- Inclusia slot standard v0.8.1: pinout, supplies, ID record v1, mechanics, heat rule.
- Order files in `order_files/` (SHA-256 in INC-AOUT-BG), the placement list `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` and the assembly drawing `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf`, published beside these documents.
- Schematic `schematic/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_SCH.pdf` and the 3D model `3d/Inclusia_Audio_OUT_Card_v1.0.0-rc.1.step` (also as `3d/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_STEP.zip`), published beside these documents.
- Part datasheets (not attached): TI PCM1690 (SBAS448B), TI OPA1612 (SBOS450C), TI TPS7A4901 (SBVS121E), TI TPS3808 (SBVS050N), TI TCA9535 (SCPS201D), TI TCA9517A (SCPS245), TI SN74LVC1G07 (SCES296), Microchip AT24CS02 (DS20006330A), Advanced Monolithic Systems AMS1117, Nisshinbo (formerly JRC) NJM4556AM, Toshiba TLP172AM, Nexperia BAV99, JST XH (T-1-2187 and catalogue), DMBJ RVT series.

## Annex A: Value sources {-}

The evidence IDs below name the design team's internal records. They are not part of the public release; the analysis report INC-AOUT-AR summarises them. The public release carries these documents, the order files and the full placement list.

Table: Evidence used in this datasheet {#tab-sources}

| ID | Title and date |
|---|---|
| AOUT-REQ | Audio OUT Card phase-1 report with the project lead's decisions (slot, TDM C format, op amps, photorelay muting, headers, budgets, heat rule) |
| AOUT-DEC | Design decisions: review fixes, accepted layout exceptions, value changes before manufacture (R1202/R1206, R1211/R1212) |
| AOUT-CALC | Calculations (phase 2 script and output), design-rule tests DR1–DR14 on the drawn values, and the pre-layout verification report with its addendum |
| AOUT-DSR | Datasheet facts (TLP172AM, RVT electrolytic, JST XH, NJM4556AM, TPS7A4901, TPS3808) and the PCM1690 TDM check |
| AOUT-NET | Netlist (PADS and EasyEDA export), BOM and placement file of the order set |
| AOUT-LAY | Layout notes, routing plan and placement notes, and the part export of the design |
| AOUT-GBR | Gerber zip, drill files and IPC-D-356A netlist of the order set, with the back-silkscreen content |
| AOUT-INS | Hardware inspector (AI-assisted) reports: order gate pass, BOM rows, silkscreen, back silkscreen, submit check |
| AOUT-ORD | Order notes and settings |
| AOUT-JLC | JLCPCB form record: stack-up, options, BOM match (59 of 59 lines) and placement-viewer pin-1 check |
| AOUT-TST | Bench test plan rev 0.1 with its updates and the test-pad map |
| AOUT-FW | Firmware brief rev 0.2, with its additions |
| AOUT-REV | Phase-4 independent schematic review and the second-model design review with its triage |

Where two sources disagree, the order netlist, BOM and placement file win. Superseded notes, not used here: relays, NE5532 op amps, a ULN2803 driver, a CS2100 clock generator, a TCA9555 expander and 3-pin headers in the early plans; the PCM1690 address 0x4C; 33 Ω TDM series resistors; a 4-layer stack-up; the 100 kΩ / 10 kΩ headphone values; the CS2100 address 0x4F in the ID record; and older test-pad and probe positions in the test plan (the placement list is used).

## Annex B: Typical characteristics {-}

No measured curves exist. INC-AOUT-TP gives the bench steps that measure them.

## Colophon {-}

- **Document**: INC-AOUT-DS revision 1.5, 2026-12-28. Status: Preliminary. Under development; no measured values.
- **Source**: `docs_oshwlab/src/INC-AOUT-DS.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. The outline figure is drawn by `src/make_outline_svg.py` from the order files (outline Gerber, drill file, top solder mask, placement list) and a part export.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Datasheet* (INC-AOUT-DS, revision 1.5). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
