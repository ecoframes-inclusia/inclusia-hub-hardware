---
doc_id: INC-P4-BG
title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options as submitted, module fitting, variant build and checks on arrival"
doc_type: Build guide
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
  How the P4 Card v1.0.0-rc.1 is ordered and built: the public order files, the JLCPCB options as submitted on
  2026-12-13 with their reasons, the parts left unfitted, hand-fitting the ESP32-P4 modules, building the encoder
  and screen variants, checks on arrival, writing the ID memory and the polarity of the 43 polarised parts.
  Preliminary: manufacturing order submitted 2026-12-13, under development.
keywords: [build guide, ordering, JLCPCB, PCBA, ENIG, 6 layers, impedance control, hand assembly, castellated module, P4 Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent review (REVIEW_r1.0.md) applied; technical-lead decisions P1–P6", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Gemini review of revision 1.1 (two models) and the boards inspector's recheck applied (REVIEW_r1.1.md); technical-lead decisions of 14 Dec 2026: R115/R145 100 kΩ, Hub driver rule, R607 and JP501", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-14, status: Preliminary, change: "As-built correction: the BOM change of revision 1.2 was not applied; R115/R145 stay 10 kΩ (bench check and rework option), no-paste note for the module lands, Hub rule without a ready line", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: names aligned to the Inclusia naming standard 2026-12-14 (former names: P4 slot card Rev A, P4 slot card, P4 slot card PCB, Encoder S4 card, INC-P4SC, P4_slot_card_STEP.zip)", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-17, status: Preliminary, change: "Related documents at their new revisions", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-18, status: Preliminary, change: "Pair widths of DSI and USB as adjusted by the manufacturer, production file checked on 17 Dec 2026; related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-P4-PB, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-P4-DS, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-P4-AR, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-P4-TP, title: "Inclusia Hub P4 Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Before you start {#sec-before}

**Status: Preliminary. Manufacturing order submitted 2026-12-13; under development; no measured values.** The order for five bare boards, two of them with factory assembly, was submitted on 2026-12-13. Both assembled cards are planned as encoders, with two modules each [D, order notes]; one of them runs the first-article tests of INC-P4-TP stage 2 before its modules are fitted. INC-P4-TP calls the design released only after at least 2 cards per variant pass, so this order covers the encoder; the screen variant needs two more assembled cards from a later order (OPEN). The three other boards are bare. Nothing in this note has been tried on a real card yet. Numbers are marked [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN marks what the sources do not settle.

What the factory does and what you do:

- **JLCPCB** makes the 6-layer board with controlled impedance and places the 188 top-side parts of the BOM, including the through-hole connectors J501, J601, J602 and J604, which are soldered by hand at the factory [D].
- **You** fit the ESP32-P4 modules by hand (two for the encoder, one for the screen variant), check the card, write its ID memory, program the modules and fit the card into the Hub. For the screen variant you also make or buy the leads.

> [!CAUTION] The modules, the CH334F USB hub and the other semiconductors are sensitive to static. The ESD and moisture ratings of the Waveshare module are not stated in the sources used (OPEN). Work at an ESD-safe bench and keep the modules in their sealed bags until you fit them.

> [!WARNING] Use only modules with ESP32-P4 chip revision v3.1 or later; check the chip marking before you solder (@sec-modules). Fit and remove the card, and plug or unplug the screen cable and leads, only with the box switched off.

> [!CAUTION] The USB-C port J401 is a bench and service port. Do not connect it to a PC while the card is in a powered Hub. The two ideal diodes pass the higher supply, not the slot first, so the PC can take over the card's supply from the slot [D, TI LM66100]. This is a decision of the technical lead, 13 Dec 2026; the next board version gets a priority power mux (TPS2116).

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
| ENIG | electroless nickel immersion gold, a flat pad finish |
| ESD | electrostatic discharge |
| FPC, FFC | flexible printed circuit connector; flat flexible cable |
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
| OPEN | a value or question not settled by the sources; listed for a later check |
| PC | personal computer |
| PCB | printed circuit board |
| PCBA | printed circuit board assembly: the factory fits the parts |
| PDF | portable document format |
| POFV | via in pad, filled with epoxy and plated over |
| QFN, VSON, WSON | small packages with flat pads underneath |
| ROM loader | the chip's built-in program that receives new firmware |
| SDA, SCL | data and clock lines of I²C |
| SMD | surface-mount device |
| SPI | serial peripheral interface |
| TDM | time-division multiplexing (audio bus) |
| TG | glass-transition temperature of the board material (TG155 = 155 °C) |
| TI | Texas Instruments |
| TP | test pad (TP1–TP15) |
| UART | serial port |
| USB, VBUS | universal serial bus; the 5 V supply line of a USB port |
| WP | write protect (of the ID memory) |
| XH (JST XH) | a 2.5 mm-pitch wire-to-board connector series made by JST |

## What you need {#sec-need}

### Order files

These are the public order files of v1.0.0-rc.1, published in the folder `order_files/` beside these documents. Upload them exactly as published. They are byte-identical to the files uploaded for the order (ordered as `Gerber_Encoder_6L_final.zip`, `BOM.csv` and `CPL.csv`); only the public file names follow the naming standard.

Table: Public order files (order set of 13 Dec 2026) {#tab-files}

| File | Size | SHA-256 | Content |
|---|---|---|---|
| `Inclusia_P4_Card_v1.0.0-rc.1_GERBER.zip` | 817,738 bytes | 2075412589c3e0eee4e1b9fea9fc76d8a85d40d271f76259bd561ca5574df126 | Gerber and drill files of the 6 layers, EasyEDA Pro export (with its flying-probe file); no impedance table |
| `Inclusia_P4_Card_v1.0.0-rc.1_BOM.csv` | 4,780 bytes | 36cd64828fc5cd07e66b9f2dd7a44e4fc6001512345016c40d99085196aa8dcd | 45 lines, 188 parts, LCSC part numbers; UTF-8 text, tab-separated; as ordered, 13 Dec 2026 (R115, R145 10 kΩ) |
| `Inclusia_P4_Card_v1.0.0-rc.1_CPL.csv` | 40,064 bytes | d801bc7ce80e484d368f9334d5cee33b79b67c383cec66eece73495ac5c82f1f | Placement of all 198 positions, all top side; UTF-8 text, tab-separated |

**R115 and R145 (10 kΩ as ordered).** Version v1.0.0-rc.1 is kept as ordered; the change to 100 kΩ planned in revision 1.2 of this note was not applied. If a module keeps resetting on the bench, change its R115 or R145 to 100 kΩ, 0402 (LCSC C25741, a Basic part already on the BOM); the reason is in INC-P4-DS, power section and limitation 30. The next board version fits 100 kΩ. If you order this design yourself, you can move R115 and R145 to the 100 kΩ line of the BOM before you order; the footprint, the CPL and the Gerber files stay the same.

The CPL holds all 198 positions. Ten of them have no BOM line, on purpose: the eight positions in @tab-dnp and the two module sites [D]. JLCPCB flags these ten rows as having no BOM line; answer “do not place” for exactly these ten, and for nothing else [D].

### Parts of the BOM

The 45 BOM lines use 43 different LCSC parts: the XH 2-pin connector and the tact switch appear on two lines each [C]. At the pre-layout check the 43 parts were 22 JLCPCB Basic and 21 Extended parts [C]. Each Extended part stays because no Basic part does the job; the reasons are in the parts review of the design notes [D]. One BOM line has no manufacturer field: the 29 × 100 nF capacitors, LCSC C1525, which is the Samsung CL05B104KO5NNNC, 100 nF 16 V X7R 0402 [D, LCSC stock notes of the design]. Check stock on the day. The TPS3839G33DBZR supervisor (LCSC C485802) has no second source in its package; the INPAQ inductor (C964119) and the JUSHUO FPC connector (C49274837) are the other parts to watch [D].

### Parts you buy separately

Table: Parts not in the factory order {#tab-extra}

| Item | Quantity | Notes |
|---|---|---|
| Waveshare ESP32-P4-Core-32MB module | 2 per encoder, 1 per screen variant | Chip revision v3.1 or later (INC-P4-DS, module compatibility). Not an LCSC part [D] |
| Flux and solder wick for the module lands | as needed | The v1.0.0-rc.1 lands arrive tinned (kept as ordered): wick them flat, then flux; no new paste and no stencil (decision of the technical lead, 13 Dec 2026). See @sec-modules |
| Screen variant: 22-pin 0.5 mm flat cable, **both types** | 1 of each | Same-side and opposite-side contacts, same pitch and length: 150 mm, or 200 mm with a service loop. Which type gives pin 1 to pin 1 is checked on the bench; with both on hand a wrong cable never stops the work [D] |
| Screen variant: panel power lead | 1 | JST XH 2-pin (to J602) to MX1.25 2-pin (the panel's power socket) [D]. J602 pin 1 is +5 V and pin 2 ground; match them to the panel's own marking. The lead carries about 0.8 A with the backlight cap and about 1.15 A without it [E]; the panel's MX1.25 socket is rated about 1 A per contact [D], one more reason for the cap. Wire size OPEN |
| Screen variant: P7 lead | 1 | XH 2-pin to XH 2-pin from the motherboard's J102 to J601, pin 1 to pin 1 [D]; about 75 mm of twisted 22 AWG pair [D, requirements] |
| Screen variant: infrared receiver | 1, if infrared is used | TSOP382xx type on a straight 3-pin XH lead to J604: card pins 1/2/3 to receiver OUT/GND/VS (receiver pins 1/2/3) [D] |
| Spare through-hole connectors | only if your order does not place them | J501 slot header (LCSC C124369), J601 and J602 JST B2B-XH-A (C158012), J604 XH-3A (C2908601) [D] |

### Tools

- ESD-safe bench, wrist strap, fine tweezers, magnifier or microscope.
- For the modules: a fine soldering iron with solder wire, or a hot-air station with bottom preheat; flux; solder wick. No solder paste and no stencil (@sec-modules).
- Bench supply with two channels and current limits (0–6 V, 3 A or more): slot 5 V on J501, and P7 on J601 for the screen variant [D].
- Multimeter; oscilloscope of 200 MHz or more for the bring-up (INC-P4-TP) [D].
- USB-C cable to a PC with esptool or ESP-IDF.
- USB-to-UART adapter with 3.3 V logic, for the boot logs on the test pads [D].
- An I²C master with 3.3 V logic and its own 2.2–4.7 kΩ pull-ups, and a 3.3 V supply limited to 50 mA, to write the ID memory [D].
- A slot breakout for J501 (pull-ups and sources for RESET_N, BOOT_N, AUX1, the UART, SPI and TDM), or a Hub slot, for the system tests [D].
- Screen variant: the 8-inch DSI panel with the cables above, and an infrared remote [D].

## Ordering the PCB and assembly {#sec-order}

The settings below are the ones recorded in the design's order notes and form sheet. Settings that are not recorded there are marked OPEN; a rebuilder can leave them at JLCPCB's defaults.

### PCB options as submitted

Table: JLCPCB PCB options as submitted on 2026-12-13, with the reason for each {#tab-pcbopt}

| Option | Setting | Why |
|---|---|---|
| Base material | FR-4, TG155 | TG155 comes with the 0.2 mm via option [D] |
| Layers | 6 | Routing of the DSI and USB pairs and the module escapes; decided after a 4-layer attempt [D] |
| Size and quantity | 65 × 100 mm; 5 boards, 1 design | Card outline of the slot standard [D] |
| Thickness | 1.6 mm | Slot guides and header [D] |
| Impedance control | Yes. Specified stack-up: **JLC06161H-3313** | The DSI pairs need 100 Ω and the USB pairs 90 Ω differential [D] |
| Copper weight | 1 oz outer, 0.5 oz inner | Set by the stack-up [D] |
| Via covering | Epoxy filled and capped (POFV) | 131 vias sit in or touch SMD pads, all on the pad's own net [D] |
| Minimum via | 0.2 mm hole / 0.45 mm pad | 340 of the 820 vias are 0.20 mm, the rest 0.30 mm [D, drill files]. The option adds a forced 4-wire (Kelvin) electrical test and TG155 [D] |
| Surface finish | ENIG | Flat pads for the 0.5 mm-pitch QFN hub and FPC connector and the hand-fitted castellated modules [D] |
| Colour | Green mask, white silkscreen | Same on all project boards [D] |
| Electrical test | 4-wire Kelvin test (forced by the via option) | [D] |
| Confirm production file | Yes (forced by impedance control) | To check JLCPCB's impedance widths before manufacture; checked on 17 Dec 2026, adjusted widths accepted [D] |
| PCB remark | The stack-up name, the target widths and the nets: DSI 100 Ω differential on L3 0.127 / 0.295 mm (L1 0.168 / 0.332 mm); USB 90 Ω differential on L1 0.174 / 0.312 mm and L3 0.153 / 0.247 mm; nets DSI_*_P/N and *USB_DP/DN; no other controlled nets | Asks JLCPCB to confirm the widths within ±10 % [D]. JLCPCB then adjusted them: DSI L3 0.125 / 0.297 mm, L1 0.138 / 0.361 mm; USB L1 0.170 / 0.315 mm, L3 0.150 / 0.250 mm. In the remark of a new order, give these adjusted widths (only for stack-up JLC06161H-3313) and also name the nets M1/M2_USB_DP_P/DN_P; the published Gerber files keep the design widths |
| Delivery format, mark on PCB, outline tolerance, other options | Not recorded in the order notes | OPEN |

### Assembly options as submitted

Table: JLCPCB assembly options as submitted on 2026-12-13, with the reason for each {#tab-pcbaopt}

| Option | Setting | Why |
|---|---|---|
| Assembly type | Economic | The project's rule for cards [D] |
| Assembly side | Top side only | All parts are on the top side [D] |
| Quantity | 2 of the 5 boards | [D] |
| Through-hole parts | J501, J601, J602, J604 placed and hand-soldered by JLCPCB (they are in the BOM) | If your order does not accept them on Economic, mark them “do not place” too and fit them yourself before the first power (INC-P4-TP, stage 0) [D] |
| Do not place | Exactly 10 positions: Q502, R517, C116, C146, R206, R207, R208, JP501, U201, U301 | The CPL rows without a BOM line (@tab-dnp) [D] |
| Photo confirmation | No | Project default [D] |
| Bake components | No | Project default [D] |
| Assembly remark | Asks JLCPCB to confirm six parts at its 255 ± 5 °C reflow peak (below) and to contact the project before production if not; repeats the do-not-place list | [D] |
| Files | BOM and CPL above; no substitutions | [D] |

### Parts not fitted (DNP)

The schematic has 198 positions; 188 are fitted by the factory, 2 are the hand-fitted module sites and 8 stay empty [D].

Table: Positions left empty {#tab-dnp}

| Positions | What | When to fit |
|---|---|---|
| U201, U301 | The ESP32-P4 modules | By hand: U201 on every card, U301 on the encoder only (@sec-modules) |
| Q502, R517 | INT_N driver: 2N7002 (LCSC C8545) with a 100 kΩ gate pull-down | Not fitted on v1.0.0-rc.1; the Hub polls [D]. The next board version fits them, with R206 at 1 kΩ, as a “ready” line on INT_N |
| C116, C146 | Third output capacitor of each buck, 10 µF 0603 | Only if the bench load-step test asks for it [D] |
| R206, R207, R208 | Spare 0 Ω links between the modules (GPIO29–31) | Not planned [D] |
| JP501 | Two bare pads: write enable of the ID memory | Never soldered; bridged with tweezers only while writing (@sec-program) [D] |
| TP1–TP15 | Bare test pads | Never: they are pads only; they have no CPL row |

### Questions for JLCPCB on order day

JLCPCB's answers are not recorded yet (OPEN).

- Six parts have no published peak-reflow rating of 260 °C: the CH334F USB hub (LCSC C5187527), the 12 MHz crystal (C50430), the tact switch (C318884), the 1N4148W (C81598), the 2N7002 (C8545) and the FPC connector (C49274837, whose maker shows only a 260 ± 5 °C / 5 s soldering-heat test). Ask whether each is fine on the 255 ± 5 °C Economic profile [D].
- Ask JLCPCB to confirm the impedance widths of the PCB remark in its production file; if it changes them, check that the change stays within the routed gaps before you approve [D]. The tracks in the production file are drawn about 0.02–0.04 mm wider than the agreed widths, because etching takes some copper away [D].
- When you order this design, ask JLCPCB (order remark or message): “Please do NOT print solder paste on U201, U301 (module lands) or JP501.” The published paste layer opens all 152 module pads (76 per land) and both pads of JP501 [D, paste Gerber], although none of these is placed. The v1.0.0-rc.1 cards were kept as ordered, so their lands arrive tinned; @sec-modules covers both cases (decision of the technical lead, 13 Dec 2026).

## Incoming inspection {#sec-inspect}

Check each card before you fit the modules. Steps 1–9 follow stages 0 and 1 of INC-P4-TP and apply to every card; step 10 is for the first-article card only (stage 2).

1. **Count and identity.** Two assembled boards and three bare boards; top silkscreen “INCLUSIA P4 SLOT CARD” and “REV A 2026-12” [D]. The silkscreen “INCLUSIA P4 SLOT CARD / REV A 2026-12” on the ordered cards marks P4 Card v1.0.0-rc.1.
2. **Positions left empty (T0.6).** Q502, R517, C116, C146, R206, R207, R208 have no parts [D]. JP501 is open: an ohmmeter across its two pads reads open, and there is no solder bridge. The paste layer opens JP501's pads too, and they are only 0.27 mm apart [D, paste Gerber], so check this on every card. The module lands U201 and U301 are evenly tinned and without bridges: the factory paste layer opens all their pads, and v1.0.0-rc.1 was kept as ordered (@sec-order). If JP501 arrives bridged, remove the bridge with solder wick.
3. **Polarity (T0.1).** Check the pin-1 mark of each of the 43 polarised parts against @tab-polarity in the annex; look closely at the LEDs D101, D201, D301 and the diodes D111, D141, D142.
4. **Fine-pitch joints (T0.1).** No bridges on the USB hub U402 (QFN, 0.5 mm pitch), the bucks U111 and U141 (VSON) and the panel switch U601 (WSON) [D].
5. **Slot header J501.** The plastic body sits on the bottom edge; the 40 pins point straight down past the edge, all parallel; pin 1 at the front end (x 8.37 mm) [D].
6. **Connectors.** J401 (USB-C) on the top edge near the front; J603 (FPC) at the front edge near the top, its opening facing the front edge; J601, J602 and J604 seated flat [D].
7. **No shorts (T0.2, T0.3)** [D]:
   - slot 5 V, card 5 V, filtered VBUS, VMOD1, VMOD2, hub 3.3 V, slot 3.3 V, P7, panel 5 V and panel 3.3 V to ground, both meter polarities: none below 1 kΩ. The card 5 V reads about 26 kΩ (two 52 kΩ brown-out dividers in parallel) with the other loads [C];
   - adjacent pins of J501, J603, J601, J602 and J604: more than 1 MΩ, except between ground pins;
   - J501 pin 39 (PRES_N) to ground: tied on the card [D].
8. **Power without modules (stage 1 of INC-P4-TP: T1.1–T1.3, T2.6 and T5.6a)** [C]. Do this before fitting modules: a wrong rail then costs no module.
   - 5.00 V on J501 pins 2 and 4, current limit 100 mA: input 50 mA or less.
   - TP1 (VMOD1) and TP6 (VMOD2): 3.334–3.489 V. This is 3.334–3.449 V static plus up to 40 mV in power-save mode, which the bucks use at every normal module load; the limit is accepted for v1.0.0-rc.1 (decision of the technical lead, 13 Dec 2026).
   - Hub 3.3 V at C402: 3.267–3.333 V.
   - VMOD2 rises once, cleanly, 0.6–3.4 s after power; TP7 (M2 CHIP_PU) goes high 0.70–3.71 s after power.
   - TP2 (M1 CHIP_PU) goes high 121.7–353.2 ms after power; neither TP2 nor TP7 falls again (no repeated reset). R115 and R145 are 10 kΩ on v1.0.0-rc.1 (T0.7: 8–10.5 kΩ each). If a module keeps resetting here or in stage 3 of INC-P4-TP, change its R115 or R145 to 100 kΩ (LCSC C25741) and repeat.
9. **Back-feed (T1.4 of INC-P4-TP)** [D]: slot supply off and disconnected, 5 V from a bench USB-C supply on J401: the slot 5 V pins (TP11) stay at 0.1 V or less.
10. **First-article card only (stage 2 of INC-P4-TP)** [C]: the brown-out ramp T2.1, with the probes on pin 1 of the brown-out watches U113 and U143 (SOT-23-6; BO1_OUT, BO2_OUT): they trip at 3.847–4.200 V falling and release at 3.936–4.242 V rising. The same card runs the USB hot-plug test T3.1 and the capacitor check T2.7.
11. **USB to a PC.** Connect J401 of the other cards to a PC only after the first-article card has passed T3.1 and T2.7. The card then runs from USB-C alone, and the PC shows the USB hub. Use the port on the bench only (@sec-before).

## Hand assembly {#sec-modules}

### Fitting the modules

The Waveshare ESP32-P4-Core-32MB has 76 castellated pads at 1.0 mm pitch on its four edges and no pads underneath [D]. Every joint is at the module edge, where it can be seen.

1. **Chip revision.** Read the manufacturing-code letter on the ESP32-P4 chip: G is v3.1, H or J is v3.2; reject F (v3.0) [D]. The boot log confirms it later (T5.8, stage 3 of INC-P4-TP).
2. **Moisture.** Waveshare states no moisture level or bake rule in the sources used (OPEN). Keep the modules sealed until you fit them.
3. **Look at the lands.** The published paste layer opens all 76 pads of each land, and v1.0.0-rc.1 was kept as ordered, so expect tinned lands (@sec-order). Use no new paste and no stencil in either case (decision of the technical lead, 13 Dec 2026).
   - Lands tinned: wick each land flat first, so that every pad is level, with no dome or bridge left; then flux the lands.
   - Lands bare: flux the lands.
4. **Place.** Both sites use rotation 180°. Module pad 1 goes on the land's pad 1: on the land edge nearer the card centre, 2 mm above the module's lower corner (3 mm above the land's copper edge), towards the slot header, at x 32.5, y 16.5 mm (U201) and x 32.5, y 47.5 mm (U301) [D]. Align the module with the two alignment dots at opposite corners of each land: (5.5, 11.5) and (35.5, 37.5) for U201; (5.5, 42.5) and (35.5, 68.5) for U301 [D].
5. **Solder.** With a fine iron and solder wire, or with hot air, following the module maker's hand-soldering guidance; Waveshare publishes none in the sources used (OPEN). Solder each module once and do not reflow it again [D]. Keep the iron and the hot air off the nearby small parts; the slot header J501 is 6.16 mm from the U201 land [D]. Record the land state and the method in the unit record.
6. **Inspect and buzz before power.** Under magnification, check every castellation for a joint and for bridges, especially CHIP_PU (pad 1), the UART pads and the rail pads 74–76 [D]. Then measure VMOD1 and VMOD2 to ground, both meter polarities: no short, and close to the readings of the same card before fitting (@sec-inspect step 7). These are H.4 and H.5 of INC-P4-TP.

On the encoder, fit U201 and U301. On the screen variant, fit U201 only; U301's site stays empty, and its buck and supervisor run without a module [D].

### After fitting: what proves the joints

There is no X-ray check. The joints are proven by looking and by function.

- **Look.** Each module sits flat; every castellation shows a fillet; no bridge and no solder ball under magnification.
- **Short check.** Repeat @sec-inspect step 7.
- **Function (stage 3 of INC-P4-TP).**
  - Power from 5.00 V on J501 with a 0.6 A current limit (decision of the technical lead, 13 Dec 2026): steady 0.35 A or less after boot; start-up surges shorter than 1 ms, typical 0.18–0.27 A, at most about 0.48 A at the worst corner [C, simulation S1]; VMOD1 and VMOD2 3.334–3.489 V [C].
  - Boot log on TP4/TP5 (M1) and TP9/TP10 (M2), ground on TP14 or TP15, at 115200 baud [E]: chip revision v3.1 or later, 400 MHz; M2 starts 0.70–3.71 s after power and at least 343 ms after M1 [C].
  - A module that boots and answers on its UART is soldered on its power, reset and UART pins [D]. The USB, TDM, SPI and screen pads are proven by the later stages (3 to 5 and 7).

> [!CAUTION] The modules are soldered once, with no second reflow [D, order notes]. Removing a module with hot air is a repair, not a build step: it puts the module and the parts around it at risk. If a repair cannot be avoided, work on one module at a time and inspect the neighbouring parts afterwards.

### Building the screen variant

1. Fit U201 only (above).
2. **Check the flat cable first (T0.5 of INC-P4-TP), unpowered.** With a meter, check that J603 pins 1, 2, 3 and 22 reach the panel's pins 1, 2, 3 and 22 through the real cable. J603 has contacts on both sides, so the cable seats either way up at the card; the panel end sets which face of the cable is used. Keep the cable type that gives pin 1 to pin 1 [D].
3. Connect, with everything switched off:
   - the flat cable from J603 to the panel; close both locks;
   - the panel power lead from J602 (pin 1 = +5 V) to the panel's MX1.25 power socket;
   - the P7 lead from the motherboard's J102 to J601;
   - the infrared receiver lead to J604, if used (card pin 1 OUT, 2 GND, 3 VS) [D].
4. The panel stays dark until the Hub's “go” and M1's panel-enable (GPIO27) [D].
5. Screen tests (stage 7 of INC-P4-TP): panel 5 V 4.75–5.30 V at the panel end with a 1 A load; one hard short at J602 limits at 1.318–1.540 A with no trip of the P7 port; picture, touch and infrared work [C].

## Programming and identification {#sec-program}

The card firmware is still to be checked on this card (OPEN). The steps below put a module into its ROM loader so that firmware can be written over USB; they come from the bench test plan [D].

Both modules start on their own when the card has 5 V: no Hub and no slot signals are needed [D]. Power the card from 5 V on J501 pins 2 and 4, or from the USB-C port J401 on the bench; never connect a PC to J401 while the card is in a powered Hub (@sec-before). The PC sees the USB hub and one USB-Serial-JTAG port per fitted module.

Table: Entering the ROM loader {#tab-rom}

| Module | From the buttons | From the slot (breakout or Hub) |
|---|---|---|
| M1 (U201) | Hold SW202 (BOOT, at x 57.6, y 79.5 mm), press and release SW201 (RST, at x 48.0, y 79.5 mm), then release BOOT | AUX1 (pin 37) high or open; hold BOOT_N (pin 13) low while RESET_N (pin 11) goes low and back high |
| M2 (U301) | Hold SW302 (BOOT, at x 57.6, y 86.0 mm), press and release SW301 (RST, at x 48.0, y 86.0 mm), then release BOOT | AUX1 (pin 37) low; the same RESET_N and BOOT_N sequence. M1 keeps running |

The card has no DTR/RTS auto-reset circuit [D]. With AUX1 selecting a module, the slot UART (pins 8 and 10) reaches that module's UART0, for flashing from the Hub [D].

**ID record.** The slot ID memory (AT24CS02 at 0x50; serial number at 0x58) is written once per card [D]:

1. Power the memory from 3.3 V on J501 pins 1 and 17 (current limit 50 mA); connect the I²C master to pins 27 (SDA) and 28 (SCL) with its own pull-ups. The card has none [D].
2. With the power on, short the two pads of JP501 (at x 61.0, y 11.5 mm) with fine tweezers, only for the write. Do not solder them. The short pulls WP low; 0.33 mA flows through R512 [C].
3. Write the record; release the tweezers.
4. Check: a second write with JP501 open fails, and the read-back is unchanged with a correct CRC [D].

The record content (variant, currents, TDM formats) is in INC-P4-DS, firmware interface. The current fields take the values measured on the bench (OPEN until then).

## Per-unit production test {#sec-test}

Every card passes these checks before it goes into a Hub [D]. They are the production test of INC-P4-TP, about 5–10 minutes per card.

Table: Minimum test per card (limits from INC-P4-TP) {#tab-unittest}

| Step | Check | Pass |
|---|---|---|
| P1 | Rail resistances (@sec-inspect step 7) | none below 1 kΩ |
| P2 | Chip marking of each module | revision v3.1 or later |
| P3 | Slot 5 V current, modules fitted, before the “go” | 0.35 A or less |
| P4 | VMOD1, VMOD2; hub 3.3 V | 3.334–3.489 V; 3.267–3.333 V |
| P5 | M2 start time | 4 s or less |
| P6 | Flash every fitted module over USB-C; AUX1 select test from the slot breakout | OK |
| P7 | ID record written with JP501 shorted by tweezers, then read back with JP501 open | CRC correct; write protect holds |
| P8 | Screen variant: panel 5 V with a 1 A load; one hard short at J602 | 4.75–5.30 V; limit 1.318–1.540 A, no P7 trip |
| P9 | Screen variant: picture, touch, infrared | OK |
| P10 | Store the results with the serial number | done |

Record the results in the unit record (@sec-record).

## Installing into the Hub {#sec-install}

1. Switch the Hub off.
2. The encoder goes into slot S4, the screen variant into slot S3 [D]. Slide the card into the slot guides with pin 1 of J501 at the front, and press the header fully into the socket.
3. Screen variant: connect the P7 lead from the motherboard's J102 to J601, the panel power lead to J602, the flat cable to J603 and the infrared lead to J604 (@sec-modules, building the screen variant). Route the cable and leads clear of the front and rear 3 mm guide strips; the exact route is set by the enclosure design (OPEN).
4. Close the lid. The USB-C port J401 is a bench and service port: do not connect a PC to it while the card is in a powered Hub (@sec-before).
5. At power-up, check that the Hub reads the ID memory and sends the “go” (T11.1, stage 5 of INC-P4-TP) [D].

## Unit record {#sec-record}

Keep one record per card.

Table: Unit record (one row per card) {#tab-unitrec}

| Field | Entry |
|---|---|
| Card serial (from the ID memory) | (to fill in) |
| Order set and Gerber hash | 2075412589c3e0ee… |
| Variant (encoder or screen) | (to fill in) |
| Module M1: chip marking and revision | (to fill in) |
| Module M2: chip marking and revision (encoder) | (to fill in) |
| Modules fitted by, date; lands as delivered (bare or tinned); soldering method | (to fill in) |
| Flat cable type that gives pin 1 to pin 1 (screen variant) | (to fill in) |
| Results of stages 0–8 and H, and of P1–P10 (INC-P4-TP) | (to fill in) |
| Measured 5 V currents written to the ID record | (to fill in) |
| DNP parts fitted later, and why | (to fill in) |
| Firmware version | (to fill in) |
| Slot (S3 or S4) and Hub serial | (to fill in) |
| Notes | (to fill in) |

## Troubleshooting the build {#sec-trouble}

Table: Build faults and first checks {#tab-trouble}

| Symptom | First check |
|---|---|
| VMOD1 or VMOD2 missing | Short to ground on that rail (@sec-inspect step 7); the buck U111 or U141 (VSON) joints; the 0.47 µH inductor L111 or L141 |
| VMOD out of its window | Divider of that buck: R111/R112 or R141/R142 (221 kΩ and 47.5 kΩ, 0.1 %) [D] |
| VMOD2 never rises | Its delay network: R143 (1 MΩ), C150 (10 µF), D142 orientation [D] |
| A module stays in reset or keeps resetting | Its supervisor (U112 or U142) and TP2 or TP7; at the worst corner R115 or R145 at 10 kΩ can trip the supervisor again at each release: change it to 100 kΩ (INC-P4-DS limitation 30); the brown-out watch (U113 or U143) trips below 3.85–4.20 V and releases above 3.94–4.24 V on the card 5 V; RESET_N held low with that module selected [C] |
| A module always starts the ROM loader | GPIO35 at TP3 or TP8 must be high: pull-up R202 or R302; BOOT_N held low with that module selected; the BOOT button [D] |
| No USB devices on the PC | The USB-C cable carries data; the hub U402 joints and its 12 MHz crystal Y401; hub 3.3 V at C402 (LDO U403) |
| Only one module on USB | That module's 22 Ω resistors (R203/R204 for M1, R303/R304 for M2) and its pads 37 and 38 |
| USB plug-in resets the card | VBUS damping parts R102, R103 (0.1 Ω) and C103 (47 µF) [D] |
| Slot UART silent | AUX1 selects the wrong module; the UART gates (U521/U522 for M1, U541/U542 for M2); R511, R521 or R541 |
| No SPI data from a module | Its chip select (CE0 for M1, CE1 for M2); its MISO gate U527 or U547; R524 or R544 |
| Hub cannot read the ID memory | Slot 3.3 V on pins 1 and 17; U501 joints; the Hub's ID pull-ups |
| Panel dark (screen variant) | The Hub's “go” and GPIO27 (panel enable); P7 present on J601; PNL_FLT_N low means the switch U601 is in current limit; panel lead polarity (J602 pin 1 = +5 V); flat cable type (T0.5) |
| Touch does not work | Panel 3.3 V at C606: 3.267–3.333 V; pull-ups R604 and R605 (2.2 kΩ); flat cable type |
| Infrared does not work | Receiver supply on J604 pin 3; receiver pin order OUT, GND, VS |

## Annex: Polarity of the 43 polarised parts {-}

Pin-1 positions from the placement file and the PCB pad export, as seen on the component side with the front edge to the left and the slot header at the bottom (as in the outline figure of INC-P4-DS). “Offset” is pin 1 relative to the part centre, in mm [C]. Check JLCPCB's placement preview against this list.

The rotation is the placement-file value. It is counted from each footprint's own 0° position, so two parts with different rotations can still have pin 1 in the same corner.

Table: Polarised parts placed by the factory {#tab-polarity}

| Parts | Package | Rotation | Pin 1 | Offset x, y |
|---|---|---|---|---|
| D101, D201, D301 | LED 0603, red | 90° | upper pad = anode; cathode below | 0, +0.75 |
| D111, D141, D142 | 1N4148W, SOD-123F | 90° | lower pad = cathode (band) | 0, −1.73 |
| Q501 | 2N7002, SOT-23 | 0° | lower right | +1.00, −0.95 |
| U101, U102 | LM66100, SC-70-6 | 270° | upper left | −1.10, +0.65 |
| U111, U141 | TPS62825, VSON-6 1.5 × 1.5 mm | 180° | lower right | +0.58, −0.50 |
| U112, U142 | TPS3839G33, SOT-23 | 0° | lower right | +1.00, −0.95 |
| U113, U143 | TPS3700, SOT-23-6 | 0° | lower left | −0.95, −1.15 |
| U401, U603 | TPD4E05U06, USON-10 2.5 × 1.0 mm | 0° | lower left | −1.00, −0.40 |
| U402 | CH334F, QFN-24 4 × 4 mm | 0° | lower left, on the lower row | −1.25, −2.00 |
| U403, U602 | TLV75733P, SOT-23-5 | 0° | lower left | −0.95, −1.10 |
| U501 | AT24CS02, SOT-23-5 | 0° | upper left | −1.30, +0.95 |
| U521, U522, U524, U526, U527, U541, U542, U544, U546, U547 | SN74LVC1G125, SOT-23-5 | 0° | lower left | −0.95, −1.15 |
| U523, U525, U543, U545 | SN74LVC1G32, SOT-23-5 | 0° | lower right | +1.30, −0.95 |
| U601 | TPS2553, WSON-6 2 × 2 mm | 0° | upper left | −1.03, +0.65 |
| Y401 | Crystal 3.2 × 2.5 mm | 0° | lower left | −1.10, −0.85 |
| J501 | 2 × 20 right-angle header | 0° | front end (left), pin 1 at x 8.37, y 4.04 | −24.13, −1.27 |
| J601, J602 | JST XH 2-pin | 0° | right pin (towards the rear) | +1.25, 0 |
| J604 | XH 3-pin | 0° | left pin (towards the front) | −2.50, 0 |
| J603 | FPC 22-pin | 270° | upper end, pin 1 at x 8.38, y 97.15 | +1.57, +5.25 |
| J401 | USB-C | 180° | symmetric part; the opening faces out over the top edge | – |

Table: Polarised parts fitted by hand {#tab-polhand}

| Part | Rotation | Pin 1 |
|---|---|---|
| U201 (module M1) | 180° | on the land edge nearer the card centre, 2 mm above the module's lower corner (3 mm above the land's copper edge); pad 1 at x 32.5, y 16.5 |
| U301 (module M2) | 180° | the same corner of its land; pad 1 at x 32.5, y 47.5 |

The capacitors on the card are ceramic and have no polarity; the tact switches and inductors have none either [D]. Q502 (not fitted) has the same footprint and orientation as Q501.

## Colophon {-}

- **Document**: INC-P4-BG revision 1.7, Preliminary, 2026-12-18.
- **Source**: `docs_oshwlab/src/INC-P4-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT. The complete hardware source is the EasyEDA Pro project shared on the OSHWLab page.
- **How to cite**: EcoFrames (2026). *Inclusia Hub P4 Card v1.0.0-rc.1 - Build and Ordering Note* (INC-P4-BG, revision 1.7). EcoFrames non-profit organisation, Greece.
- **AI assistance**: The design, analysis and documentation of this card were carried out with the help of generative AI models (Anthropic Claude), working as design, review and documentation assistants under the direction of Kyriakos Liarakos. Kyriakos Liarakos reviewed and decided every design choice and takes responsibility for the content; he approves each release before it is published; this revision was approved on 18 Dec 2026. No measurements exist yet; values are calculated, estimated or from datasheets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
