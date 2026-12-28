---
doc_id: INC-P4-BG
title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, module fitting, the encoder, screen and combined builds, checks on arrival and the bring-up order of the rc.2 parts"
doc_type: Build guide
board: "P4 Card (encoder build, slot S4; screen build, slot S3; combined build, slot S4)"
board_version: "v1.0.0-rc.2"
applies_to: "Inclusia Hub P4 Card v1.0.0-rc.2, all builds; schematic and board of 24 Dec 2026"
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
  How the P4 Card v1.0.0-rc.2 is ordered and assembled: the checked order files of 24 Dec 2026, the
  JLCPCB options with their reasons, the positions left empty, hand-fitting the ESP32-P4 modules, making the
  encoder, screen and combined builds, checks on arrival, the bring-up order of the rc.2 parts, writing the ID
  memory and the polarity of the 52 polarised parts. Release candidate v1.0.0-rc.2; revision 2.2
  (Preliminary).
keywords: [build guide, ordering, JLCPCB, PCBA, ENIG, 6 layers, impedance control, hand assembly, castellated module, bring-up, P4 Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (AI-assisted, REVIEW_r1.0.md) applied; technical-lead decisions P1–P6", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Review of revision 1.1 (AI-assisted) and the boards inspector's recheck applied (REVIEW_r1.1.md); technical-lead decisions of 14 Dec 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "Correction to the specified state: R115/R145 stay 10 kΩ on v1.0.0-rc.1 (bench check and rework option), no-paste note for the module lands, Hub rule without a ready line", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Pair widths of DSI and USB as adjusted by the manufacturer, production file checked; wording of the status and of open checks (last revision for v1.0.0-rc.1)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.0", date: 2026-12-24, status: Draft, change: "Draft for v1.0.0-rc.2: 236 positions (228 factory-fitted), new positions-left-empty list, paste-off in the footprints, J605 fitted by JLCPCB, combined build, bring-up order of the rc.2 parts, polarity annex from the placed model; copper and order-file facts from the export of 24 Dec 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.1", date: 2026-12-27, status: Preliminary, change: "Review (AI-assisted) of the schematic sheets against the documents (34 rows, 11 safety points) applied as far as it concerns rc.2: P7 current not measured (0.8 A is a firmware budget rule), J605 pin 1 is 5 V and at most 0.23 A, bench supply on J601 5.0 V with a 5.5 V limit (T12.7a stops at 5.5 V), shared P7 port on Motherboard v1.0.0-rc.2 and rc.3, box off before fitting, module lands bare gold (paste on every pad), TPS2116 values settled; block diagram links two-way", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "2.2", date: 2026-12-28, status: Preliminary, change: "Author block, statement on AI assistance and dates in line with the project's documentation rule; no technical change; the sentence on the file names in the release updated", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Product Brief", rev: "2.2"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Datasheet", rev: "2.2"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Design Analysis and Verification Report", rev: "2.2"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.2 - Bring-up and Test Plan", rev: "2.2"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Before you start {#sec-before}

**Status: release candidate v1.0.0-rc.2. Revision 2.2, Preliminary. Calculated or from datasheets; no measured values yet.** Schematic, placement and copper are fixed; the manufacturing files of 24 Dec 2026 were checked. Numbers are marked [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN marks what the sources do not settle. Release v1.0.0-rc.1 (revision 1.7 of this note) does not change.

The card is designed for **Motherboard v1.0.0-rc.2 and v1.0.0-rc.3** and fits every card slot (S1 to S7) of these Motherboards [D, net list: J1301 and J1401 carry the same signals on all 40 pins]. It also fits Motherboard v1.0.0-rc.1, where the P7 port feeds only the screen lead (@sec-install).

What the factory does and what you do:

- **JLCPCB** makes the 6-layer board with controlled impedance and places the 228 top-side parts of the BOM, including the extra display connector J605 (an SMD part) and the through-hole connectors J501, J601, J602 and J604 [C, rc.2 netlist and placed model; D, owner decision, “jlc fit”].
- **You** fit the ESP32-P4 modules, with solder paste on every pad (two for the encoder and the combined build, one for the screen build; @sec-modules), check the card, write its ID memory, program the modules and fit the card into the Hub. For the screen and combined builds you also make or buy the leads.

> [!CAUTION] The modules, the CH334F USB hub and the other semiconductors are sensitive to static. The ESD and moisture ratings of the Waveshare module are not stated in the sources used (OPEN). Work at an ESD-safe bench and keep the modules in their sealed bags until you fit them.

> [!WARNING] Use only modules with ESP32-P4 chip revision v3.1 or later; check the chip marking before you solder (@sec-modules). **Fit or remove the card only with the box off and the power plug out.** Plug or unplug the screen cable and leads only with the box off. Live plugging of the P7 lead (T4.5 of INC-P4-TP) is a bench step only, never in the Hub.

> [!CAUTION] The USB-C port J401 is a bench and service port. In rc.2 the power mux U101 (TPS2116) gives the slot 5 V priority over the USB 5 V [D, next-revision item 26]. Until the bench step T12.3 of INC-P4-TP has passed, keep the rc.1 rule: do not connect J401 to a PC while the card is in a powered Hub (decision of the technical lead); after that, still only for service. The slot-first rule holds only while the slot 5 V is above about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) [C]; below that the PC feeds the card.

### Abbreviations

Table: Abbreviations used in this note (the full list is in INC-P4-DS) {#tab-bgabbr}

| Abbreviation | Meaning |
|---|---|
| AI | artificial intelligence |
| AWG | American wire gauge |
| BOM, CPL | bill of materials; component placement list |
| CC | configuration channel of a USB-C port |
| CE0, CE1, MISO | the slot SPI chip selects and the data line from the card to the Hub |
| CRC | cyclic redundancy check, a checksum |
| DNP | do not place: a footprint left empty |
| DSI | the display link of the screen |
| DTR, RTS | the modem control lines of a serial adapter, often used for auto-reset |
| EDA | electronic design automation (the PCB design software) |
| eFuse | an electronic switch with current limit, soft start and over-voltage cut-off (U601) |
| ENIG | electroless nickel immersion gold, a flat pad finish |
| ESD | electrostatic discharge |
| FPC, FFC | flexible printed circuit connector; flat flexible cable |
| GH | a 1.25 mm-pitch wire-to-board connector type (J605) |
| GND | ground |
| GPIO | general-purpose input/output pin |
| GPIO35 | the module's boot pin: low at reset starts the ROM loader |
| I²C | a two-wire control bus |
| ID | identification |
| LCSC | the parts distributor that supplies JLCPCB |
| LDO | low-dropout linear regulator |
| LED | light-emitting diode |
| MIT | the MIT licence, a permissive software licence |
| MSL | moisture sensitivity level |
| OPEN | a value or question not settled by the sources |
| OVLO | over-voltage lock-out of the eFuse |
| PC | personal computer |
| PCB | printed circuit board |
| PCBA | printed circuit board assembly: the factory fits the parts |
| PDF | portable document format |
| POFV | via in pad, filled with epoxy and plated over |
| QFN, VQFN, VSON, WSON, USON | small packages with flat pads underneath |
| ROM loader | the chip's own boot program in ROM that receives new firmware |
| SDA, SCL | data and clock lines of I²C |
| SMD | surface-mount device |
| SPI | serial peripheral interface |
| TDM | time-division multiplexing (audio bus) |
| TG | glass-transition temperature of the board material (TG155 = 155 °C) |
| TI | Texas Instruments |
| TP | test pad (TP1–TP16) |
| UART | serial port |
| USB, VBUS | universal serial bus; the 5 V supply line of a USB port |
| WP | write protect (of the ID memory) |
| XH (JST XH) | a 2.5 mm-pitch wire-to-board connector series made by JST |

## What you need {#sec-need}

### Order files

The rc.2 order files of 24 Dec 2026 were checked. They passed two separate file checks: 164 nets, 0 open, 0 shorts, and the same 228 parts in the BOM and the position file [C]. The table gives the size and the SHA-256 (in two halves; join them) of each checked file. In the release the files have the names below; check the sums before you use them.

Table: Public order files of v1.0.0-rc.2 (planned names) {#tab-files}

| File | Size | SHA-256 | Content |
|---|---|---|---|
| `Inclusia_P4_Card_v1.0.0-rc.2_GERBER.zip` | 995 429 bytes | `4b6ee8b772af77abbcd460a429ffeb45` `cc1e9bb5d7e9a17b0a277f504335ba3b` | Gerber and drill files of the 6 layers, EasyEDA Pro export |
| `Inclusia_P4_Card_v1.0.0-rc.2_BOM.csv` | 11 492 bytes | `6d2cdd8018ce242d3e7a38950017e6f2` `eb0726942244a0ec2c8fec75e0628af8` | 59 lines, 228 parts, 52 LCSC part numbers [C, see below] |
| `Inclusia_P4_Card_v1.0.0-rc.2_CPL.csv` | 5 930 bytes | `9e34d3ce2cca84ccdf20bdd1dddd9236` `be3d5c4949a84431ba2be8f4e305e7a8` | Placement of the 228 factory-fitted parts, all top side [C, export of 24 Dec 2026] |

**Positions and BOM [C, by script from the frozen rc.2 netlist and BOM export of 22 Dec 2026].** The schematic has **236 parts, 164 nets and 762 pins**. The frozen export has 61 lines, 228 parts and 54 LCSC part numbers, J605 (HCTL HC-GH-10PWT, LCSC C2845405) included. The over-voltage divider change [D, design decision log, 22 Dec 2026] moves R608–R610 to 47 kΩ (C25792), 1 kΩ (C11702) and 10 kΩ (C25744), all already on the BOM, so the 12 kΩ and 15 kΩ lines go: **59 lines, 228 parts, 52 LCSC part numbers; 27 JLCPCB Extended and 25 Basic** [C, the frozen BOM against the JLC classes of the project's parts check; the two codes added after that check, C138719 and C2845405, are Extended]; recheck the classes on order day. The placed model marks the same 228 parts as fitted. Eight positions have no BOM line, on purpose: the six in @tab-dnp and the two module sites. The checked position file leaves out these eight as well [C, export of 24 Dec 2026]. If JLCPCB asks about them, answer “do not place” for exactly these eight, and for nothing else.

**R115 and R145 are 47 kΩ** in rc.2 (LCSC C25792, a Basic part, the same as R608) [D, next-revision item 29, ruling]; the v1.0.0-rc.1 rework is not needed.

### Parts of the BOM

Each Extended part stays because no Basic part does the job [D, rc.2 change list §6]. The rc.2 additions over rc.1 are: TPS2116 (U101), TPS259470A (U601), INA3221 (U504), TMP112 (U505), SN74LVC244A (U507), the 50 mΩ shunts (R561, R562), TPS2553 (U606, the rc.1 U601 part) and the HCTL GH connector (J605). Each new reflowed part has a rating of at least 260 °C in its datasheet, except the 2N7002 (Q502, Q503), which is on the order-day list [D, rc.2 change list §6]; J605's maker states a 260 °C maximum and a 255 ± 5 °C / 20 s soldering-heat test [D, rc.2 aux proposal]. One BOM line has no manufacturer field in rc.1: the 100 nF capacitors, LCSC C1525 (Samsung CL05B104KO5NNNC) [D]; rc.2 adds the field (next-revision item 5). Check stock on the day.

### Parts you buy separately

Table: Parts not in the factory order {#tab-extra}

| Item | Quantity | Notes |
|---|---|---|
| Waveshare ESP32-P4-Core-32MB module | 2 per encoder or combined build, 1 per screen build | Chip revision v3.1 or later (INC-P4-DS, module compatibility). Not an LCSC part [D] |
| Stencil for the module lands, lead-free solder paste, flux and solder wick | as needed | the two module lands are bare gold (ENIG) and carry no solder: the order files put no paste on U201, U301 and JP501, and JLCPCB prints none there [D, rc.2 layout plan, item 33]. At U201 a flat stencil of the usual size does not lie flat (@sec-modules) |
| Screen and combined builds: 22-pin 0.5 mm flat cable, **both types** | 1 of each | Same-side and opposite-side contacts, same pitch and length: 150 mm, or 200 mm with a service loop. Which type gives pin 1 to pin 1 is checked on the bench [D] |
| Screen and combined builds: panel power lead | 1 | JST XH 2-pin (to J602) to MX1.25 2-pin (the panel's power socket) [D]. J602 pin 1 is +5 V and pin 2 ground. You make this lead, and nothing on the card protects the panel against a reversed lead [D, net list]: before the first connection, check + and − at the panel plug with a meter against the panel's own marking. The backlight is capped at 0.4 A of panel current until the panel-voltage check (T4.1 of INC-P4-TP) passes in the Hub [D, rc.2 change list E], then at 0.7 A, or at 0.4 A while the extra display is on: the P7 lead carries at most 0.8 A in total in normal use, a firmware rule [D, design decision log, 24 Dec 2026]. Nothing measures the P7 current: the firmware keeps the rule by limiting the backlight and the extra display [D]; up to about 1.15 A without the cap [E]; the panel's MX1.25 socket is rated about 1 A per contact [D]. Lead about 200 mm (about 135 mm needed), 26 AWG or thicker [D, design decision log, 21 Dec 2026] |
| Screen and combined builds: P7 lead | 1 | XH 2-pin to XH 2-pin from the motherboard's J102 to J601, pin 1 to pin 1; 300 mm, 2 × 22 AWG, labelled “P7 IN, J601” [D, harness notes via the rc.2 change list]. In S4 the route needs about 215 mm of the 300 mm [C/E] [D, design decision log, 21 Dec 2026]. Feed J601 only from the Hub's P7 port. Never join P7 and the slot 5 V: the slot switch blocks reverse current only while it is off [D, sheet 06] |
| Infrared receiver | 1, if infrared is used | TSOP382xx type on a straight 3-pin XH lead to J604: card pins 1/2/3 to receiver OUT/GND/VS [D] |
| Extra display and its lead (optional) | 1, if used | A small display that takes a **5 V supply and 3.3 V logic signals**, on a 10-pin GH (1.25 mm) lead to J605. **J605 pin 1 carries 5 V** (AUX_5V, from the panel 5 V through U606) [D, net list]: never connect a display whose supply pin wants 3.3 V. Pin 1 AUX_5V, 2 GND, 3 TX, 4 RX, 5 SCLK, 6 MOSI, 7 CS, 8 DC, 9 RST, 10 IO (backlight or BUSY) [D, rc.2 aux proposal §0]. A display with 5 V logic signals needs a level shifter in the lead [E]. It may draw at most 0.23 A (the lowest limit of U606, which limits at 0.23–0.30 A) [C] |
| Spare through-hole connectors | only if your order does not place them | J501 slot header (LCSC C124369), J601 and J602 JST B2B-XH-A (C158012), J604 XH-3A (C2908601) [D, rc.1] |

### Tools

- ESD-safe bench, wrist strap, fine tweezers, magnifier or microscope.
- For the modules: a stencil for the module lands, lead-free solder paste, a hot-air station or a hot plate with bottom preheat, flux, solder wick and Kapton tape (@sec-modules).
- Bench supply with two channels and current limits (3 A or more): slot 5 V on J501, and P7 on J601. In the Hub, J601 is fed only from the Hub's P7 port (cut-off at 5.64–5.86 V) [D]. On the bench, set the P7 channel to 5.0 V with its voltage limit at 5.5 V at most; the over-voltage check T12.7a goes up to 5.5 V only, never higher [D].
- Electronic load of at least 3 A (panel 5 V, aux 5 V), multimeter with a µA range, oscilloscope of 200 MHz or more (INC-P4-TP) [D].
- USB-C cable to a PC with esptool or ESP-IDF.
- USB-to-UART adapter with 3.3 V logic, for the boot logs on the test pads [D].
- An I²C master with 3.3 V logic and its own 2.2–4.7 kΩ pull-ups, and a 3.3 V supply limited to 50 mA, to write the ID memory and read the monitors at 0x43 and 0x4B [D].
- A slot breakout for J501 (pull-ups and sources for RESET_N, BOOT_N, AUX1, the UART, SPI, TDM and INT_N), or a Hub slot, for the system steps [D].
- Screen and combined builds: the 8-inch DSI panel with the cables above, and an infrared remote [D].

## Ordering the PCB and assembly {#sec-order}

The settings below are the same as for v1.0.0-rc.1 where rc.2 does not change them. Prices and options shown by the order page are checked on order day.

### PCB options

Table: JLCPCB PCB options for v1.0.0-rc.2, with the reason for each {#tab-pcbopt}

| Option | Setting | Why |
|---|---|---|
| Base material | FR-4, TG155 (as rc.1) | rc.1 got TG155 with the 0.2 mm via option; whether rc.2 needs that option is seen on the order page, see the via row [D] |
| Layers | 6 | As rc.1 [D, rc.2 layout plan] |
| Size and quantity | 65 × 100 mm; quantity OPEN | Card outline of the Motherboard's slot standard [D] |
| Thickness | 1.6 mm | Slot guides and header [D] |
| Impedance control | Yes. Specified stack-up: **JLC06161H-3313** (as rc.1) | The DSI pairs need 100 Ω and the USB pairs 90 Ω differential [D]; the design files have the widths that JLCPCB set for rc.1 (see the PCB remark) |
| Copper weight | 1 oz outer, 0.5 oz inner | Set by the stack-up [D] |
| Via covering | **Epoxy filled and capped (POFV): required** | 59 vias in or touching pads: 55 at part pads, 4 at test pads [C] |
| Via sizes | 612 of 0.20 mm hole / 0.45 mm pad and 573 of 0.30 / 0.60 mm [C, drill files] | Fee-free rule: hole at least 0.30 mm with any pad, or 0.20/0.25 mm with a pad of at least 0.45 mm [D, rc.2 change list item 14]. rc.1 used a 0.198 mm hole, just under 0.20 mm [C]. Whether the small-via option is still charged is an order-day question |
| Surface finish | ENIG | Flat pads for the 0.5 mm-pitch parts (QFN hub, SOT-583 mux, VQFN eFuse), the FPC connector and the hand-fitted modules [D] |
| Colour | Green mask, white silkscreen | Same on all project boards [D] |
| Silkscreen | Top: “INCLUSIA HUB / P4 CARD v1.0.0-rc.2 / Designed in Dryopi 2026 / CERN-OHL-S-2.0”; bottom: “INCLUSIA P4 CARD v1.0.0-rc.2 / CERN-OHL-S-2.0 Dryopi 2026”. Part labels: 128 at 45 mil (0.85 mm printed), 29 at 40 mil (0.75 mm), 79 hidden and shown in a PDF label map | [C, silk check of the board export of 24 Dec 2026]; the 1.0 mm text rule is waived until the rc.1 boards are judged [D, next-revision item 38] |
| Confirm production file | Yes (forced by impedance control) | To check JLCPCB's impedance widths and the paste layer before manufacture [D] |
| PCB remark | Stack-up name, the drawn widths and the controlled nets: DSI_*_P/N 100 Ω, L1 0.138 / 0.361 mm and L3 0.125 / 0.297 mm; *USB_DP/DN 90 Ω, L1 0.170 / 0.315 mm and L3 0.150 / 0.250 mm, including USB_DP/USB_DN on L3; if the widths are adjusted, tell us the finished width. Clip the silkscreen at the mask openings | JLCPCB may adjust widths under impedance control [D] |

### Assembly options

Table: JLCPCB assembly options for v1.0.0-rc.2, with the reason for each {#tab-pcbaopt}

| Option | Setting | Why |
|---|---|---|
| Assembly type | Economic | The project's rule for cards [D] |
| Assembly side | Top side only | All parts are on the top side [D, placed model] |
| Through-hole parts | J501, J601, J602, J604 placed and hand-soldered by JLCPCB (they are in the BOM) | As rc.1. If your order does not accept them on Economic, mark them “do not place” too and fit them yourself before the first power (INC-P4-TP, stage 0) [D] |
| J605 | Placed by JLCPCB (HCTL HC-GH-10PWT, LCSC C2845405) | Owner decision; meets the 260 °C card rule [D, rc.2 aux proposal]. The pad-by-pad footprint check against the maker's land pattern is required [D] |
| Do not place | Exactly 8 positions: C106, C116, C146, R207, R208, JP501, U201, U301 | Listed in the assembly remark; they are in neither the BOM nor the position file (@tab-dnp) [C, export of 24 Dec 2026] |
| Photo confirmation, bake | No | Project default [D] |
| Assembly remark | Repeats the do-not-place list and says: no solder paste on U201, U301 and JP501 | The modules are fitted later by the builder, with solder paste on every pad (@sec-modules) [D] |
| Solder paste on the module lands and JP501 | None: the module footprints and JP501's footprint (SJ0402_NOPASTE) have no paste opening in rc.2 | Next-revision item 33 [D, rc.2 layout plan]; JLCPCB also prints no paste on parts that are not in the BOM [D, next-revision item 33]. The Gerber paste layer of 24 Dec 2026 has no opening there [C]; check the production file too. So the two module lands are bare gold (ENIG) and carry no solder [D] |

### Parts not fitted (DNP)

The schematic has 236 positions: 228 are fitted by the factory, 2 are the hand-fitted module sites and 6 stay empty [C].

Table: Positions left empty {#tab-dnp}

| Positions | What | When to fit |
|---|---|---|
| U201, U301 | The ESP32-P4 modules | By the builder, with solder paste: U201 on every card, U301 on the encoder and the combined build (@sec-modules) |
| C106 | 1206 pad on VBUS_F for a second 47 µF capacitor (C96123) | Only if the hot-plug check T3.1 asks for it [D, next-revision item 6] |
| C116, C146 | Third output capacitor of each buck, 10 µF 0603 | Only if the bench load-step check asks for it [D] |
| R207, R208 | Spare 0 Ω links between the modules (GPIO30, GPIO31) | Not planned [D] |
| JP501 | Two bare pads: write enable of the ID memory | Never soldered; bridged with tweezers only while writing (@sec-program) [D] |
| TP1–TP16 | Bare test pads | Never: they are pads only; they are in neither the BOM nor the position file |

Q502, R517 and R206, empty on v1.0.0-rc.1, are fitted in rc.2 (INT_N driver of module 1, its 100 kΩ gate pull-down and the 1 kΩ link between the modules' GPIO29) [D, next-revision item 20].

### Points to check on order day

- Parts without a published peak-reflow rating of 260 °C, as for rc.1: the CH334F USB hub (LCSC C5187527), the 12 MHz crystal (C50430), the tact switch (C318884), the 1N4148W (C81598), the 2N7002 (C8545, now three parts: Q501–Q503) and the FPC connector (C49274837). This is a note, not a question to JLCPCB: the project does not hold the order for it [D, project rule]. Check these parts in the preview together with the part rotations, and look at them again on the first cards [D, rc.1 note; rc.2 change list §6].
- Check that JLCPCB's production file shows the wanted widths of the PCB remark before you confirm it [D].
- See on the order page whether the 0.20/0.45 mm vias still need the small-via option.

## Incoming inspection {#sec-inspect}

Check each card before you fit the modules. Steps 1–9 follow stages 0 and 1 of INC-P4-TP and apply to every card; step 10 is for the first-article card only (stage 2).

1. **Identity.** Top silkscreen “INCLUSIA HUB / P4 CARD v1.0.0-rc.2” [D, rc.2 layout plan].
2. **Positions left empty (T0.6).** C106, C116, C146, R207, R208 have no parts; Q502, R517 and R206 are fitted. JP501 is open: an ohmmeter across its two pads reads open, and there is no solder bridge. The module lands U201 and U301 are bare gold and flat, not tinned [D]; if a land carries solder after all, note it in the unit record (@sec-record). If JP501 is bridged, remove the bridge with solder wick.
3. **Polarity (T0.1, T12.1).** Check the pin-1 mark of each of the 52 polarised parts against @tab-polarity in the annex; look closely at the LEDs D101, D201, D301, the diodes D111, D141, D142 and the new parts.
4. **Fine-pitch joints (T0.1).** No bridges on the USB hub U402 (QFN, 0.5 mm pitch), the bucks U111 and U141 (VSON), the mux U101 (SOT-583, 0.5 mm), the eFuse U601 (VQFN-10, 0.45 mm), the monitor U504 (QFN-16), the aux switch U606 (WSON-6) and the ESD arrays U401, U603, U604, U605 [D, rc.2 BOM].
5. **Slot header J501.** The plastic body sits on the bottom edge; the 40 pins point straight down past the edge, all parallel; pin 1 at the front end (x 8.37 mm) [C, placed model].
6. **Connectors.** J401 (USB-C) on the top edge near the front; J603 (FPC) at the front edge near the top; J605 (GH 10-pin) on the top edge at x 31.4–47.3 mm, its opening facing up over the edge, both mounting tabs soldered; J604 in the top-right corner; J601, J602 and J604 seated flat [C, placed model].
7. **No shorts (T0.2, T0.3)** [D]:
   - slot 5 V, card 5 V (5V_OR), 5V_M1, 5V_M2, filtered VBUS, VMOD1, VMOD2, hub 3.3 V, slot 3.3 V, P7, panel 5 V, AUX_5V and panel 3.3 V to ground, red lead on the rail: none below 1 kΩ. The card 5 V reads about 26 kΩ (two 52 kΩ brown-out dividers in parallel) with the other loads [C];
   - adjacent pins of J501, J603, J601, J602, J604 and J605: more than 1 MΩ, except between ground pins;
   - J501 pin 39 (PRES_N) to ground: tied on the card [D].
8. **Power without modules (stage 1 of INC-P4-TP)** [C]. Do this before fitting modules: a wrong rail then costs no module.
   - 5.00 V on J501 pins 2 and 4, current limit 100 mA: input 50 mA or less.
   - TP1 (VMOD1) and TP6 (VMOD2): 3.334–3.489 V (decision of the technical lead, kept).
   - Hub 3.3 V at C402: 3.267–3.333 V.
   - VMOD2 rises once, cleanly, 0.6–3.4 s after power; TP7 (M2 CHIP_PU) goes high 0.70–3.71 s after power.
   - TP2 (M1 CHIP_PU) goes high 121.7–354.6 ms after power; neither TP2 nor TP7 falls again.
   - P7 at 5.0 V on J601 with no module: PANEL_5V (TP13) and AUX_5V (C610) at 0.1 V or less (T1.5).
9. **Back-feed and slot priority (T1.4, T12.2, T12.3 of INC-P4-TP).** Slot supply off and disconnected, 5 V from a bench USB-C supply on J401: the slot 5 V pins (TP11) stay at 0.1 V or less. With both supplies on, the card runs from the slot.
10. **First-article card only (stage 2 of INC-P4-TP)** [C]: the brown-out ramp T2.1, the USB hot-plug step T3.1, the capacitor check T2.7, and the rc.2 power steps T12.5–T12.8 (@sec-bringup).
11. **USB to a PC.** Connect J401 of the other cards to a PC only after the first-article card has passed T3.1 and T2.7. Use the port on the bench only (@sec-before).

## Bring-up order of the rc.2 parts {#sec-bringup}

The full steps and their sources are in INC-P4-TP (stage 9, steps T12.1–T12.17). This is the order on the bench, with the limits to watch [C unless marked].

Table: Bring-up order of the parts new in rc.2 {#tab-bringup}

| When | Part | What to do | Pass |
|---|---|---|---|
| Unpowered | All new parts | Pin 1 and joints (T12.1, @tab-polarity) | as drawn |
| First power, no module | U101 TPS2116 | Slot and USB-C both on, then each alone; ramp the slot 5 V (T12.2, T12.3) | slot first; one clean change-over each way; change-over at 3.71–4.35 V, 4.03 V nominal (3.65–4.42 V with 1 % resistors) [D, TPS2116 §6.5; C] |
| First power, no module | U507, U508 gate | Card off, drive the slot TDM, SCLK, MOSI and CE1 lines at 3.3 V; read the module 2 side and VMOD2 (T12.4) | below 0.5 V [T] |
| Before the modules, first-article card | U601 eFuse | PNL_EN from the bench (3.3 V through 1 kΩ at R602 pin 1); ramp the J602 load (T12.5) | limit 1.31–1.69 A; PNL_FLT_N low while limiting |
| Before the modules, first-article card | U601 soft start | 470 µF on J602; switch PNL_EN (T12.6) | rise 18–83 ms; inrush at most 0.13 A |
| Before the modules, first-article card | R608–R610 OVLO | Ramp P7 from 5.0 to 5.5 V and back, never higher, and meter PNL_OVLO at 5.0 V and 5.5 V (T12.7a); then, with P7 at a normal 5.0 V, drive PNL_OVLO (R608 pin 1 / TP16) through 10 kΩ from a lab supply, up until the panel 5 V turns off and down until it turns on, then remove the source (T12.7b); never take the pin above 1.5 V (absolute maximum 6.5 V). No trip test with P7 above 5.5 V: U602 is rated 6.0 V absolute maximum, and the card's own cut-off (6.07–6.63 V) lies above that, so it is a backup only [D, TLV757P §5.1; C] | panel 5 V stays on from 5.0 to 5.5 V; PNL_OVLO 0.923–0.974 V at 5.0 V and 1.015–1.071 V at 5.5 V (T12.7a of INC-P4-TP) [C]; pin thresholds 1.183–1.223 V rising, 1.076–1.116 V falling [D, TPS25947 datasheet §6.5]; panel back on without a power cycle |
| Before the modules, first-article card | U606 aux limit | AUX_PWR_EN from the bench at R622 pin 1; load, then short J605 pin 1 (T12.8) | AUX_5V off when disabled; limit 234–303 mA; AUX_FLT_N low; U601 not limiting |
| Modules fitted | U504, U505 monitors | Read INA3221 channels and TMP112 against the bench (T12.9) | channels agree with the supply (limit set from the first card) |
| Slot breakout | ID bus | Scan the bus; 3V3_SLOT current; bus with 3V3_SLOT off (T12.10) | 0x43, 0x4B, 0x50, 0x58 only; at most 0.50 / 1.49 mA; while the ID memory is written with JP501 bridged about 3.8 mA (0.33 mA of it through R512), under 5 mA; bus not held low |
| Slot breakout | Q502, Q503 INT_N | Each module drives its line; card off (T12.11) | low at most 0.3 V [T]; card off at least 0.9 × the pull-up rail (2.97 V with 3.3 V) |
| Screen and combined builds | J605 extra display | Display works; aux short with firmware; panel-end voltage with the aux load; back-feed (T12.12–T12.15) | panel end at least 4.75 V before the firmware enables the aux power; back-feed at most 2.7 mA per line |
| Combined build | Whole card | 30 min, screen on, 16 streams; current per module and heat (T12.16, T12.17) | slot 5 V peak at most 0.85 A; the design team sets the release limits after this step; the build is offered only then [D] |

## Hand assembly {#sec-modules}

### Fitting the modules

The Waveshare ESP32-P4-Core-32MB has 76 castellated pads at 1.0 mm pitch on its four edges and no pads underneath [D]. Every joint is at the module edge, where it can be seen.

1. **Look at the underside of the module.** It must be flat, with no parts and no bare copper; the maker's 3D model shows it flat, but no paper shows its copper (OPEN). If there is bare copper or anything that is not flat, **stop and ask the project lead**.
2. **Chip revision.** Read the manufacturing-code letter on the ESP32-P4 chip: G is v3.1, H or J is v3.2; reject F (v3.0) [D]. The boot log confirms it later (T5.8, stage 3 of INC-P4-TP).
3. **Moisture.** Waveshare states no moisture level or bake rule in the sources used (OPEN). Keep the modules sealed until you fit them.
4. **Look at the lands, then apply paste.** The two module lands are bare gold (ENIG) and carry no solder: the order files put no paste on U201, U301 and JP501, and JLCPCB prints none there [D] (@sec-order). If a land carries solder after all, note it in the unit record (@sec-record). The modules are fitted after assembly and need lead-free solder paste on every pad. At U301 a flat stencil can lie on the card. At U201, 14 small parts stand close to the land (C503, R206, R611–R620, R623 and U505) [C, placed model], so a flat stencil of the usual size does not lie flat: use a stencil with openings over those parts, or put the paste on the module. No fitting method has been tried on this version yet.
5. **Place** the module on the paste. Both sites use rotation 180°. Module pad 1 goes on the land's pad 1, on the land edge nearer the card centre, towards the slot header: at x 32.5, y 17.0 mm (U201) and x 32.5, y 48.0 mm (U301) [C, placed model; both modules moved up 0.5 mm from rc.1]. Align the module with the two alignment dots at opposite corners of each land: (5.5, 12.0) and (35.5, 38.0) for U201; (5.8, 43.0) and (35.5, 69.0) for U301 [C, placed model]. The module lies flat on the card. Put nothing under it: a 0.5 mm pad would lift the solder edges off their lands [C].
6. **Solder once, lead-free.** Melt the paste with hot air or a hot plate, with bottom preheat. Follow the maker's profile for the sister module ESP32-P4-Module: peak about 238–241 °C, above 217 °C for about 70–80 s, solder once [D]. The hand method for the P4-Core module is OPEN until a first trial. **Press the module flat on the card while the solder melts; no solder or flux residue under it.** A gap of only 0.1 mm under the module can cost up to 0.09 A of the lasting current [C]. Solder each module once and do not reflow it again [D]. Keep the hot air off the nearby small parts; the slot header J501 is 6.66 mm from the U201 land [C, rc.2 layout plan]. When you use hot air on M1, cover the column of small resistors beside it (R611–R620, R623 at x 37.4 mm, 3.63 mm from the land) with Kapton tape [C, order Gerber and CPL files]. Record the land state, the stencil and paste and the method in the unit record.
7. **Inspect and buzz before power.** Under magnification, check every castellation for a joint and for bridges, especially CHIP_PU (pad 1), the UART pads and the rail pads 74–76 [D]. Test for shorts between neighbouring pads of different nets, and from each signal pad to ground [D, design decision log, 24 Dec 2026]. Then measure VMOD1 and VMOD2 to ground: no short, and close to the readings of the same card before fitting (@sec-inspect step 7). These are H.4 and H.5 of INC-P4-TP.

On the encoder and the combined build, fit U201 and U301. On the screen build, fit U201 only; U301's site stays empty, and its buck and supervisor run without a module [D].

**No thermal film and no heat sink on the first cards** [D, design decision log, 24 Dec 2026]. The film would gain only about 2 K, and lose about 4 K where one side does not touch; a small heat sink gains about 1.7 K at the chip [C]. Both are a reserve, used only if the bench heat test (INC-P4-TP, T8.1) still fails with the spring strip and the faster fan.

### After fitting: what proves the joints

There is no X-ray check. The joints are proven by looking and by function.

- **Look.** Each module sits flat; every castellation shows a fillet; no bridge and no solder ball under magnification.
- **Short check.** Repeat @sec-inspect step 7.
- **Function (stage 3 of INC-P4-TP).**
  - Power from 5.00 V on J501 with a 0.6 A current limit (decision of the technical lead): steady 0.35 A or less after boot; start-up surges shorter than 1 ms, typical 0.18–0.27 A, at most about 0.48 A at the worst corner [C, simulation S1 of rc.1]; VMOD1 and VMOD2 3.334–3.489 V [C]. Combined build: the bench current limit is OPEN (its peak is about 0.7–0.75 A or more (estimated), against the 0.85 A limit of S4 [D, design decision log, 21 Dec 2026]).
  - Boot log on TP4/TP5 (M1) and TP9/TP10 (M2), ground on TP14 or TP15, at 115200 baud [E]: chip revision v3.1 or later, 400 MHz; M2 starts 0.70–3.71 s after power and 0.34–3.6 s after M1 (343 ms by simulation, 355 ms by hand) [C].
  - A module that boots and answers on its UART is soldered on its power, reset and UART pins [D]. The USB, TDM, SPI, screen and J605 pads are proven by the later stages (3 to 5, 7 and 9).
  - The monitors give a second view: INA3221 channels 1 and 2 show each module's 5 V current (T12.9).

> [!CAUTION] The modules are soldered once, with no second reflow [D, design decision]. Removing a module with hot air is a repair, not an assembly step: it puts the module and the parts around it at risk. If a repair cannot be avoided, work on one module at a time, cover the aux resistor column with Kapton, and inspect the neighbouring parts afterwards.

### Making the screen build

1. Fit U201 only (above).
2. **Check the flat cable first (T0.5 of INC-P4-TP), unpowered.** With a meter, check that J603 pins 1, 2, 3 and 22 reach the panel's pins 1, 2, 3 and 22 through the real cable. Keep the cable type that gives pin 1 to pin 1 [D].
3. Connect, with everything switched off:
   - the flat cable from J603 to the panel; close both locks;
   - the panel power lead from J602 (pin 1 = +5 V) to the panel's MX1.25 power socket; before the first connection, check + and − at the panel plug with a meter against the panel's own marking (nothing on the card protects the panel against a reversed lead) [D]; check + and − of the P7 lead for J601 the same way: a reversed P7 lead puts a negative voltage on the monitor U504, whose inputs take no more than −0.3 V [D, INA3221 datasheet §6.1]; the eFuse U601 withstands down to −15 V [D, TPS25947 datasheet];
   - the P7 lead from the motherboard's J102 to J601;
   - the infrared receiver lead to J604, if used (card pin 1 OUT, 2 GND, 3 VS) [D];
   - the extra display lead to J605, if used: pin 1 = AUX_5V, which carries 5 V [D]; only a display that takes a 5 V supply and 3.3 V signals, at most 0.23 A [C]; never a display whose supply pin wants 3.3 V;
   - **do not swap J601 and J602.** J601 (P7 in) and J602 (panel 5 V out) are the same 2-pin XH connector. Swapped, P7 feeds the panel net directly: the screen stays dark, U602 and U606 get supply before the firmware's go, and the eFuse's 1.31–1.69 A limit and its 6.07–6.63 V cut-off are by-passed: the card cannot switch it off. No damage is expected, because U601 blocks reverse current [D, TPS25947 §8.1]. The lead labelled “P7 IN, J601” goes into J601.
4. The panel stays dark until the Hub's “go” and M1's panel-enable (GPIO27) [D]. The extra display stays off until the firmware sets AUX_PWR_EN (GPIO12), and the firmware does so only after T12.14 has shown at least 4.75 V at the panel end with the aux load [D, rc.2 aux proposal §0].
5. Screen steps (stage 7 of INC-P4-TP): panel 5 V 4.75–5.30 V at the panel end with a 1 A load, a short bench reading above the normal 0.8 A limit; one hard short at J602 limits at 1.31–1.69 A; picture, touch and infrared work [C]. On Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 the P7 port also feeds the HALL Board and the front board: normal about 1.24 A in total [E], so about 0.44 A for these boards comes on top of the card's 0.8 A [C from E]. A screen overload can reach about 2.09 A against the port's 1.91 A minimum [C from E]; then the port can switch off first, the HALL Board loses its 5 V and its relays release. In a Hub with these Motherboards, make the J602 short only as T4.12, with nothing connected to the HALL relay contacts. “No trip of the P7 port” is to be expected only on Motherboard v1.0.0-rc.1, where P7 feeds only the screen lead.

### Making the combined build

1. Fit U201 and U301 (above). Module 1 runs the screen; module 2 encodes up to 16 streams (designed for this) [D, rc.2 change list §1.1].
2. Make the screen connections as for the screen build; the card goes into slot S4.
3. The Hub reaches the screen module on SPI CE0 and the encoder module on CE1; the slot UART stays with module 1 (AUX1 high) [D].
4. Write card type **0x0006** into the ID record (@sec-program) [D, owner decision].
5. The combined build is offered as a product only after the bench numbers of T12.16 and T12.17 [D, design decision log, 21 Dec 2026].

## Programming and identification {#sec-program}

The card firmware is still to be checked on this card (OPEN). The steps below put a module into its ROM loader so that firmware can be written over USB [D].

Both modules start on their own when the card has 5 V: no Hub and no slot signals are needed [D]. Power the card from 5 V on J501 pins 2 and 4, or from the USB-C port J401 on the bench; never connect a PC to J401 while the card is in a powered Hub (@sec-before). The PC sees the USB hub and one USB-Serial-JTAG port per fitted module.

Table: Entering the ROM loader {#tab-rom}

| Module | From the buttons | From the slot (breakout or Hub) |
|---|---|---|
| M1 (U201) | Hold SW202 (BOOT, at x 57.6, y 79.5 mm), press and release SW201 (RST, at x 48.0, y 79.5 mm), then release BOOT | AUX1 (pin 37) high or open; hold BOOT_N (pin 13) low while RESET_N (pin 11) goes low and back high, and 10 ms or more after the release (the chip needs 3 ms or more) [D, firmware brief 2.7] |
| M2 (U301) | Hold SW302 (BOOT, at x 57.6, y 86.0 mm), press and release SW301 (RST, at x 48.0, y 86.0 mm), then release BOOT | AUX1 (pin 37) low; the same RESET_N and BOOT_N sequence. M1 keeps running |

The button positions are those of the placed rc.2 model [C]. The card has no DTR/RTS auto-reset circuit [D]. With AUX1 selecting a module, the slot UART (pins 8 and 10) reaches that module's UART0, for flashing from the Hub [D].

**ID record.** The slot ID memory (AT24CS02 at 0x50; serial number at 0x58) is written once per card [D]:

1. Power the memory from 3.3 V on J501 pins 1 and 17 (current limit 50 mA); connect the I²C master to pins 27 (SDA) and 28 (SCL) with its own pull-ups. The card has none [D]. The monitors U504 (0x43) and U505 (0x4B) share this bus and this supply [D].
2. With the power on, short the two pads of JP501 (at x 61.0, y 11.5 mm) with fine tweezers, only for the write. Do not solder them. The short pulls WP low; 0.33 mA flows through R512 [C].
3. Write the record; release the tweezers.
4. Check: a second write with JP501 open fails, and the read-back is unchanged with a correct CRC [D].

The record content (build, currents, TDM formats) is in INC-P4-DS, firmware interface. rc.2 adds a combined-build card type (0x0006) and a “card monitors present” flag; the rc.2 record layout is a draft pending approval (OPEN) [D, rc.2 change list]. The current fields take the bench values (OPEN until then).

## Per-unit production test {#sec-test}

Every card passes these checks before it goes into a Hub [D]. They are the production test of INC-P4-TP, about 5–10 minutes per card.

Table: Minimum check per card (limits from INC-P4-TP) {#tab-unittest}

| Step | Check | Pass |
|---|---|---|
| P1 | Rail resistances (@sec-inspect step 7) | none below 1 kΩ |
| P1a | New parts and the positions left empty (T12.1, T0.6) | as drawn |
| P2 | Chip marking of each module | revision v3.1 or later |
| P3 | Slot 5 V current, modules fitted, before the “go” | 0.35 A or less |
| P4 | VMOD1, VMOD2; hub 3.3 V | 3.334–3.489 V; 3.267–3.333 V |
| P5 | M2 start time | 4 s or less |
| P6 | Flash every fitted module over USB-C; AUX1 select check from the slot breakout | OK |
| P7 | ID record written with JP501 shorted by tweezers, then read back with JP501 open | CRC correct; write protect holds |
| P8 | Screen and combined builds: panel 5 V with a 1 A load (a short bench reading above the normal limit); one hard short at J602 (in a Hub with Motherboard v1.0.0-rc.2 or v1.0.0-rc.3 only as T4.12, with nothing connected to the HALL relay contacts); J605 short if J605 is used | 4.75–5.30 V; eFuse limit 1.31–1.69 A; aux limit 234–303 mA; no P7 trip expected only on Motherboard v1.0.0-rc.1 (@sec-modules, screen build step 5) |
| P9 | Screen and combined builds: picture, touch, infrared | OK |
| P9a | ID bus: 0x43, 0x4B, 0x50, 0x58 answer; monitor readings plausible | OK |
| P10 | Store the results with the serial number | done |

Record the results in the unit record (@sec-record).

## Installing into the Hub {#sec-install}

1. Switch the Hub off and pull its power plug: fit or remove the card only with the box off and the power plug out (@sec-before).
2. The card fits every card slot (S1 to S7) of Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 [D, net list]. Planned: the encoder and the combined build in slot S4, the screen build in slot S3; the screen lead J102 is beside S3 [D]. On Motherboard v1.0.0-rc.1 the card fits too; there the P7 port feeds only the screen lead. Slide the card into the slot guides with pin 1 of J501 at the front, and press the header fully into the socket.
3. Screen and combined builds: connect the P7 lead from the motherboard's J102 to J601, the panel power lead to J602, the flat cable to J603, the infrared lead to J604 and the extra display lead to J605, if used. For a card in S4 the P7 lead enters through the window between the S4 and S5 front fingers; that window, the J602 lead length and the room above the top edge for the GH plug are Enclosure items (OPEN) [D, rc.2 change list §1.2; rc.2 layout plan].
4. For long heavy use the card must be **pressed against its guide by the spring strip and pad; never the pad alone** [D, design decision log, 24 Dec 2026]. The strip and pad are a fixed part of the case design; the parts are not chosen yet (OPEN). A pad without the spring is worse than no pad: the calculation gives a warmer card [C].
5. Close the lid. The USB-C port J401 is a bench and service port: do not connect a PC to it while the card is in a powered Hub (@sec-before).
6. At power-up, check that the Hub reads the ID memory, then waits for this card's ready line INT_N, and sends the “go” (T11.1, stage 5 of INC-P4-TP) [D].

## Unit record {#sec-record}

Keep one record per card.

Table: Unit record (one row per card) {#tab-unitrec}

| Field | Entry |
|---|---|
| Card serial (from the ID memory) | (to fill in) |
| Order set and Gerber hash | order set: (to fill in); Gerber SHA-256 starts 4b6ee8b772af (@tab-files) |
| Build (encoder, screen or combined) | (to fill in) |
| Module M1: chip marking and revision | (to fill in) |
| Module M2: chip marking and revision (encoder, combined) | (to fill in) |
| Underside of each module: flat, no bare copper | (to fill in) |
| Modules fitted by, date; lands as found (bare gold, or with solder after all); stencil and solder paste used; soldering method and profile; Kapton used | (to fill in) |
| Flat cable type that gives pin 1 to pin 1 (screen, combined) | (to fill in) |
| Extra display on J605 (type, or none) | (to fill in) |
| Results of stages 0–9 and H, and of P1–P10 (INC-P4-TP) | (to fill in) |
| Bench 5 V currents written to the ID record | (to fill in) |
| DNP positions fitted later (for example C106), and why | (to fill in) |
| Firmware version | (to fill in) |
| Slot (planned S3 or S4), Hub serial and Motherboard version; spring strip and pad fitted (yes or no) | (to fill in) |
| Notes | (to fill in) |

## Troubleshooting {#sec-trouble}

Table: Assembly faults and first checks {#tab-trouble}

| Symptom | First check |
|---|---|
| VMOD1 or VMOD2 missing | Short to ground on that rail (@sec-inspect step 7); the shunt R561 or R562 (50 mΩ) in the feed; the buck U111 or U141 (VSON) joints; the 0.47 µH inductor L111 or L141 |
| VMOD out of its window | Divider of that buck: R111/R112 or R141/R142 (221 kΩ and 47.5 kΩ, 0.1 %); the 10 Ω feedback tops R120, R150 [D] |
| VMOD2 never rises | Its delay network: R143 (1 MΩ), C150 (10 µF), D142 orientation [D] |
| A module stays in reset or keeps resetting | Its supervisor (U112 or U142) and TP2 or TP7; R115 or R145 must be 47 kΩ (T0.7); the brown-out watch (U113 or U143) trips below 3.85–4.20 V and releases above 3.94–4.24 V on the card 5 V; RESET_N held low with that module selected [C] |
| A module always starts the ROM loader | GPIO35 at TP3 or TP8 must be high: pull-up R202 or R302; BOOT_N held low with that module selected; the BOOT button [D] |
| Card runs from USB-C although the slot 5 V is on | Slot 5 V on J501: below the change-over at about 3.7–4.4 V (3.65–4.42 V with 1 % resistors) it counts as absent [C]; U101 (TPS2116) joints and pin 1; the priority divider R106 (100 kΩ) / R107 (33 kΩ) on MUX_PR1 [D] |
| USB plug-in resets the card | VBUS damping parts R102, R103 (0.1 Ω) and C102, C103; fit the spare 47 µF at C106 if T3.1 asks for it [D] |
| No USB devices on the PC | The USB-C cable carries data; the hub U402 joints and its 12 MHz crystal Y401; hub 3.3 V at C402 (LDO U403) |
| Only one module on USB | That module's 22 Ω resistors (R203/R204 for M1, R303/R304 for M2) and its pads 37 and 38 |
| Slot UART silent | AUX1 selects the wrong module; the UART gates (U521/U522 for M1, U541/U542 for M2); R511, R521 or R541 |
| No SPI or TDM data at module 2 | VMOD2 present (the gate U507/U508 runs from VMOD2 and blocks while it is off); U507 (TSSOP-20) and U508 joints [D, item 30] |
| No SPI data from a module | Its chip select (CE0 for M1, CE1 for M2); its MISO gate U527 or U547; R524 or R544 |
| Hub cannot read the ID memory or the monitors | Slot 3.3 V on pins 1 and 17; U501, U504, U505 joints; the Hub's ID pull-ups; 0x43 and 0x4B must answer (T12.10) |
| INT_N stays low | Q502 or Q503 (2N7002) and their gate pull-downs R517, R519 (100 kΩ); a module firmware holding INT_DRV or M2_INT_DRV high [D] |
| Panel dark (screen and combined builds) | The Hub's “go” and GPIO27 (panel enable); P7 present on J601; the P7 lead and the panel lead swapped (J601 and J602 are the same XH connector; the lead labelled “P7 IN, J601” goes into J601) [D]; PNL_FLT_N low means the eFuse U601 is in current limit; on Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 a screen overload can switch off the shared P7 port, and then the HALL Board loses its 5 V too; P7 above 5.64–5.86 V makes the Hub's P7 port cut off (the card's backup cut-off is at 6.07–6.63 V); panel lead polarity (J602 pin 1 = +5 V; check against the panel's own marking); flat cable type (T0.5) [C] |
| Panel 5 V rises slowly | Normal: 18–83 ms after the panel enable [C] |
| Extra display dark | Panel 5 V present (U606 runs from PANEL_5V, so only after the go); AUX_PWR_EN (GPIO12) from the firmware; AUX_FLT_N (GPIO13) low means U606 is limiting at 234–303 mA; R621 (100 kΩ) sets the limit; lead pin 1 = AUX_5V [C] |
| Touch does not work | Panel 3.3 V at C605: 3.267–3.333 V; pull-ups R604 and R605 (2.2 kΩ); flat cable type |
| Module too warm (shield above 75 °C at a 35 °C room) | Spring strip and pad fitted and pressing the card against its guide; fan speed; card current on the INA3221 against the limits in INC-P4-DS |
| Infrared does not work | Receiver supply on J604 pin 3; receiver pin order OUT, GND, VS |

**Keep in a repair.** These parts and choices protect the card; do not remove or change them:

- R102, R103 and C103: they damp the ring when a USB-C cable is plugged in; the simulated peak on VBUS_F is 7.45 V without them and 5.69 V with them [C, simulation; sheet 01].
- The USB hub runs from 3.3 V on purpose: its V5 pin is rated 5.5 V absolute maximum, and the card 5 V (5V_OR) can peak at 5.96 V in a Hub converter fault [D, sheet 04].
- U601 pin 3 (AUXOFF) stays open on purpose [D, sheet 06].
- U606 is a second limiter for J605 because the eFuse type of U601 cannot be set below 0.5 A [D, sheet 06].
- R115 and R145 stay 47 kΩ (LCSC C25792), never 100 kΩ: the reset gate (SN74LVC1G125) may leak up to 10 µA [D]; with 100 kΩ CHIP_PU would fall to 2.32 V, below the 2.50 V the ESP32-P4 needs; with 47 kΩ it stays at 2.85 V [C].
- P7 and the slot 5 V are never joined (@tab-extra).

## Annex: Polarity of the 52 polarised parts {-}

Pin-1 positions read by script from the placed rc.2 model of 22 Dec 2026 (`data/INC-P4-PB-TP-BG_r2_counts.py`), as seen on the component side with the front edge to the left and the slot header at the bottom (as in the outline figure of INC-P4-DS). “Offset” is pin 1 relative to the part centre, in mm [C]. The rotation is the EasyEDA placement value of the model; it is counted from each footprint's own 0° position, so two parts with different rotations can still have pin 1 in the same corner. The CPL of the order files and JLCPCB's placement preview are checked against this list on order day. The parts carried over from rc.1 have the same offsets as in revision 1.7 of this note, except U403 (rotated in rc.2).

Table: Polarised parts placed by the factory {#tab-polarity}

| Parts | Package | Rotation | Pin 1 | Offset x, y |
|---|---|---|---|---|
| D101, D201, D301 | LED 0603, red | 90° | upper pad = anode; cathode below | 0, +0.75 |
| D111, D141, D142 | 1N4148W, SOD-123F | 90° | lower pad = cathode (band) | 0, −1.73 |
| Q501, Q502, Q503 | 2N7002, SOT-23 | 0° | lower right | +1.00, −0.95 |
| U101 | TPS2116, SOT-583 | 180° | upper right | +0.75, +0.64 |
| U111, U141 | TPS62825, VSON-6 1.5 × 1.5 mm | 180° | lower right | +0.58, −0.50 |
| U112, U142 | TPS3839G33, SOT-23 | 0° | lower right | +1.00, −0.95 |
| U113, U143 | TPS3700, SOT-23-6 | 0° | lower left | −0.95, −1.15 |
| U401, U603 | TPD4E05U06, USON-10 2.5 × 1.0 mm | 0° | lower left | −1.00, −0.40 |
| U604, U605 | TPD4E05U06, USON-10 2.5 × 1.0 mm | 180° | upper right | +1.00, +0.40 |
| U402 | CH334F, QFN-24 4 × 4 mm | 0° | lower left, on the lower row | −1.25, −2.00 |
| U403 | TLV75733P, SOT-23-5 | 90° | lower right | +1.10, −0.95 |
| U602 | TLV75733P, SOT-23-5 | 0° | lower left | −0.95, −1.10 |
| U501 | AT24CS02, SOT-23-5 | 0° | upper left | −1.30, +0.95 |
| U504 | INA3221, QFN-16 4 × 4 mm | 0° | upper left, on the left row | −1.97, +0.98 |
| U505 | TMP112, SOT-563 | 0° | lower right | +0.75, −0.50 |
| U507 | SN74LVC244A, TSSOP-20 | 0° | lower left | −2.93, −2.87 |
| U508, U521, U522, U524, U526, U527, U541, U542, U544, U546, U547 | SN74LVC1G125, SOT-23-5 | 0° | lower left | −0.95, −1.15 |
| U523, U525, U543, U545 | SN74LVC1G32, SOT-23-5 | 0° | lower right | +1.30, −0.95 |
| U601 | TPS259470A, VQFN-10 2 × 2 mm | 0° | upper left | −0.91, +0.90 |
| U606 | TPS2553, WSON-6 2 × 2 mm | 0° | upper left | −1.03, +0.65 |
| Y401 | Crystal 3.2 × 2.5 mm | 0° | lower left | −1.10, −0.85 |
| J501 | 2 × 20 right-angle header | 0° | front end (left), pin 1 at x 8.37, y 4.04 | −24.13, −1.27 |
| J601, J602 | JST XH 2-pin | 0° | right pin (towards the rear) | +1.25, 0 |
| J604 | XH 3-pin | 0° | left pin (towards the front) | −2.50, 0 |
| J603 | FPC 22-pin | 270° | upper end, pin 1 at x 8.37, y 97.15 | +1.57, +5.25 |
| J605 | HCTL HC-GH-10PWT, 10-pin 1.25 mm | 180° | rear end (right), pin 1 at x 44.98, y 95.05; opening faces up over the top edge | +5.63, −1.60 |
| J401 | USB-C | 180° | symmetric part; the opening faces out over the top edge | – |

Table: Polarised parts fitted by hand {#tab-polhand}

| Part | Rotation | Pin 1 |
|---|---|---|
| U201 (module M1) | 180° | on the land edge nearer the card centre, towards the slot header; pad 1 at x 32.5, y 17.0 |
| U301 (module M2) | 180° | the same corner of its land; pad 1 at x 32.5, y 48.0 |

The capacitors on the card are ceramic and have no polarity; the tact switches, inductors and the 2-terminal shunts R561, R562 have none either [D].

## Colophon {-}

- **Document**: INC-P4-BG revision 2.2, Preliminary. Release candidate v1.0.0-rc.2.
- **Source**: `src/INC-P4-BG.md`, made with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. Counts, positions and pin-1 offsets by `data/INC-P4-PB-TP-BG_r2_counts.py` and the placed model of 22 Dec 2026.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project on OSHWLab.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.2 - Build and Ordering Note* (INC-P4-BG, revision 2.2). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.

**Values:** No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
