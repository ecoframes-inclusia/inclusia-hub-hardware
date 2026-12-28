---
doc_id: INC-S31-TP
title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages from unpowered checks to radio, pass limits traced to their source, and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
board: "S31 Card (two-radio plug-in card for the Inclusia Hub)"
board_version: "v1.0.0-rc.1"
applies_to: "S31 Card v1.0.0-rc.1 (order files, layout route b19), with the Inclusia S31 module or the Espressif ESP32-S31-WROOM-3U fitted by hand"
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
source_location: "EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk"
summary: >-
  How to power and test the first S31 Cards one step at a time: unpowered checks, the power rails without
  modules, fitting the two radio modules by hand, the USB hub and flashing, the slot buses on the motherboard,
  and the radio checks for both module types. Every expected value is a prediction with its source; nothing is
  measured yet.
keywords: [test plan, bring-up, bench test, ESP32-S31, USB hub, hand soldering, radio, S31 Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-13, status: Preliminary, change: "Independent AI-assisted review r1.0 fixed: rail limits at light load and under load, joints proven by function, bench I²C adapter for module 2, load points, step 1.6b back-feed method (design team decision), abbreviations", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-13, status: Preliminary, change: "Two AI-assisted reviews (REVIEW_r1.2.md) applied: step 1.6b back-feed pass check moved to the slot and USB 5 V pins (design team decision), steps 1.6 and 1.7 per module with AUX1, step 1.6c probe point, step 2.1 removed, step 2.4a light-load corner, first power-up of an amplifier module with IO61 low, abbreviations, blank log cells", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "r1.3: names aligned to the Inclusia naming standard 2026-12-14 (former names: S31 card Rev A, rev A2, INC-S31C). No technical change; schematic PDF re-exported with the new names", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Power Board written as its official name; “next board version” as in the other boards; official titles in the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance renewed; order, review and approval dates and order status removed; safety notes added; one rule for fitting and removing the card. No change to the circuit or to any value", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-S31-DS, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-S31-AR, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.7"}
  - {id: INC-S31-BG, title: "Inclusia Hub S31 Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
  - {id: INC-S31M-RQ, title: "Inclusia S31 module requirements", rev: "0.3"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **Status: Preliminary. Release candidate v1.0.0-rc.1; under development; no measured values.** Every “expected” value in this plan is a prediction: [C] calculated, [E] estimated, [D] datasheet or design document, or [T] target. Results go into a separate test report (INC-S31-TR-001), never into this plan.

### Scope and objectives

This plan covers the first assembled S31 Cards v1.0.0-rc.1 (JLCPCB Economic assembly, 116 parts on the top side; the two radio modules U301 and U401 are fitted by hand). It answers four questions:

1. Do the power path, the two 3.3 V rails and the reset circuit work as calculated, before any module is fitted (stages 0 and 1)?
2. Are the hand-fitted modules soldered well, without X-ray (stage H)?
3. Do the USB hub, flashing and the slot buses work (stages 2 and 3)?
4. Does each module type transmit as planned, with the amplifier rules kept (stage 4)?

It collects the card's bench test plan (revision 0.2, 9 Dec 2026), the S31 part of the independent bench bring-up guide (11 Dec 2026, written by a separate AI-assisted reviewer), the bench notes in the order notes and the module requirements. @sec-tp-diffs lists where it differs from them.

### Test items and sample size

Table: Test items {#tab-items}

| Item | Quantity | Used for | Why this number |
|---|---|---|---|
| S31 Card v1.0.0-rc.1, assembled, modules not fitted | 5 | Stages 0 and 1 on every card | Every card is checked before its modules are fitted, because a fault found later costs two modules |
| Inclusia S31 module (with amplifier) | as fitted | Stages H to 4 | Its own bring-up comes first (module test plan) |
| Espressif ESP32-S31-WROOM-3U (no amplifier) | at least 1 | Stages H to 4 | Shows that the footprint and firmware work with both module types |
| Gates with temperature, hot-plug and radio set-ups | at least 1 card per gate | Bench gates (@sec-tp-gates) | They test the design, not each card |

### Order of work in the box

The motherboard and the Power Board are brought up first with their own test plans. Stages 0, 1, H and 2 of this plan need only the card, a bench supply and a PC. Stage 3 needs a motherboard slot (S5 or S7) and a test firmware. Stage 4 needs the module firmware with the transmit rules and the antenna kit.

### Rules for every stage

- Work through the stages in order. **A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.**
- Use a current-limited bench supply for every first power-up: 5 V, current limit 100 mA without modules and 0.35 A with modules, unless a step says otherwise.
- Record the card serial number, the module type and serial in each position, date, room temperature, instrument and settings for every reading.
- No transmission (stage 4) before the firmware with the module-type check and the transmit ceiling exists (@sec-tp-safety).

### Abbreviations

Table: Abbreviations used in this plan {#tab-tp-abbr}

| Term | Meaning |
|---|---|
| AUX1 | Slot pin 37; low selects module 2 |
| BOOT_N, IO61 | Boot-mode strap of the modules; low at reset enters the ROM loader |
| dBi | Antenna gain compared with an ideal antenna that radiates equally in all directions |
| dBm | Power in decibels relative to 1 mW |
| DTR, RTS | Control lines of a USB serial port; they can reset a module |
| EIRP | Effective isotropic radiated power (transmitter power plus antenna gain minus cable loss) |
| EN | Enable input of a module; low holds it in reset |
| eFuse | One-time programmable fuse bits inside the chip |
| I²C | Two-wire control bus of the slot |
| JTAG | Debug interface of the chip |
| MSL | Moisture sensitivity level of a part before reflow |
| RED | EU Radio Equipment Directive 2014/53/EU |
| ROM loader | The chip's built-in boot program used for flashing |
| RG1.13 | Thin 50 Ω coaxial cable, 1.13 mm across |
| SMA | Threaded coaxial connector on the Hub's rear panel |
| TDM | Time-division multiplexed audio bus |
| u.FL | Small coaxial antenna socket on the module |

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supply | 5 V, 2 A, with current limit and readout [D, card test plan] |
| Meters and scope | Digital multimeter with diode test; scope of at least 100 MHz, 2 channels, short ground springs [D] |
| Load | Electronic load, or switched 10 Ω and 22 Ω power resistors for the 0.35 A load step [D] |
| USB | USB-C cable to a PC with the Espressif flashing tool; a second PC that can be switched off (test 2.4d) |
| Slot | A motherboard slot (S5 or S7) or a slot adapter, with the motherboard test firmware [D] |
| Temperature | Heat gun or chamber (at least 70 °C), cold chamber or freezer (0 °C or below), thermocouple or infrared camera |
| Bench I²C adapter | USB-to-I²C adapter with 3.3 V logic and 4.7 kΩ pull-ups to 3.3 V (the card has no pull-ups on the slot side; the motherboard uses 4.7 kΩ [D, slot standard]); a 3.3 V supply for SLOT3V3. Needed to release module 2 without a motherboard (@sec-tp-stage2-bench) |
| Module fitting | Land-pattern stencil 0.10–0.12 mm, solder paste, hot-air station or hot plate, magnifier or stereo microscope [D, layout handover] |
| Radio | Antenna kit (1.9 dBi antenna, RG1.13 pigtail, SMA) or a 50 Ω load on every u.FL; RF power meter or spectrum analyser with a 20–30 dB attenuator; two or more smartphones with a broadcast audio receiver app |
| Safety | ESD wrist strap and grounded mat; heat-resistant mat |

Test points (plain pads, not fitted parts): TP101 ID write protect, TP110 SLOT5V, TP111 SLOT3V3, TP112 3V3_A, TP113 3V3_B, TP114/TP115 ID SDA/SCL, TP117 TDM B bit clock, TP118 UART_OUT, TP119 UART_IN; module 1: TP301 3V3_A, TP302 EN, TP303 IO61 (boot), TP304 TX, TP305 RX, TP306/TP307 USB D+/D−; module 2: TP401–TP407 in the same order. Ground: J101 pins 6, 9 and 14 (table on the back silk) [D, netlist].

## Safety during tests {#sec-tp-safety}

> [!WARNING] **Safety notes for the S31 Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - At the first power-up on the bench, use a current-limited 5 V supply: 100 mA without modules, 0.35 A with modules. The card has no fuse.
> - Never write module eFuses on this card (its rail is 3.35 V; the limit for eFuse writing is 3.3 V), and never burn EFUSE_JTAG_SEL_ENABLE.
> - Never transmit without an antenna or a 50 Ω load on each module, and not with an Inclusia S31 module before the firmware has its transmit-power ceiling: either can damage the module.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

- **Low voltage only.** Every voltage on the card is 5 V or less. The hazards are a short, hot parts and hot tools.
- **Fit or remove the card only with the box off and the power plug out.** [D, schematic]
- **Antenna or load first.** Never let a module transmit without an antenna or a 50 Ω load on its u.FL socket [D, bench guide].
- **Amplifier module: firmware first.** The SKY66112 amplifier input must stay at or below +5 dBm (absolute maximum), so the chip's transmit setting must stay at or below +3 dBm on the Inclusia S31 module. The module-type check and this ceiling must be in the firmware before the first power-up with an amplifier module [D, module risk analysis row 1; S31M-RQ-024]. Whether a power-up with the ROM loader only (no transmission) may come earlier is an open question of the module review (OPEN); until it is answered, do not power an amplifier module without that firmware ready to flash first. At the first power-up of an Inclusia S31 module (H.6, H.7), hold its IO61 pad (TP303 or TP403) low before the 5 V is applied, so the chip goes straight into the ROM loader and runs no code from its flash [E].
- **No eFuse writes.** Never burn the eFuse that selects JTAG, and write no eFuse while the rail is at 3.35 V [D, review F6/F7].
- **Hot work.** Hot air and hot plates reach several hundred °C; let the card cool before touching it. Keep hot air away from the USB-C socket (rated 80 °C in use) and the other module when fitting one module.
- **Cold tests.** After a cold test, let condensation dry before powering the card again.
- **ESD.** Wrist strap and grounded mat; the module pins and the USB lines are sensitive.

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks (as delivered, modules not fitted)

1. **Look.** Polarity and pin 1 as in JLCPCB's preview: LEDs D101/D202/D302/D402 anode on pad 1; pin-1 marks of U101–U105, U201–U204, U302/U402, U303/U403 and U501 at the drawn corner [D, AR S31-CHK-008]. No bridges at U501 (QFN-24), U103 (TSSOP-24) and U202 (SOT-583).
2. **CH334F (U501), assembled without a bake.** Under magnification: no cracked or bulged package, side fillets on all 24 pins [D, order notes].
3. **Underside near (38.5, 71) mm.** Small solder bumps under the bottom mask are possible (vias in U501's centre pad, review E6). Record them; they are not a failure on their own [D].
4. **Module lands.** Bare, flat and clean (ENIG); no paste or solder on them; the 40 gap vias per land tented [D, review S31-P2, E3].
5. **Connectors.** J101 (2 × 20) seated flat, all 40 pins soldered; J201 (USB-C) seated, shell tabs soldered.
6. **Resistance**, meter in both polarities:

Table: Stage 0 resistance checks {#tab-s0}

| Step | Between | Expected | Source |
|---|---|---|---|
| 0.1 | SLOT5V, CARD5V, 3V3_A, 3V3_B, SLOT3V3, each to GND | each above 1 kΩ (no short) | [D, card test plan 0.1] |
| 0.2 | J101 pin 1 and pin 17 (SLOT3V3) to 3V3_A and to 3V3_B | open | [D, card test plan 0.2; requirement R12, never feed back] |
| 0.3 | J101 pin 39 (PRES_N) to GND | below 1 Ω | [D, card test plan 0.3; slot standard v0.8] |

### Stage 1: power without modules

Card on the bench, modules not fitted, 5 V on J101 pins 2 and 4 (GND on pins 6, 9 or 14), limit 100 mA, unless stated.

Table: Stage 1 {#tab-s1}

| Step | Do | Expected | Source |
|---|---|---|---|
| 1.1 | Apply 5 V; scope TP112 and TP113 during the ramp; then meter both (no load: 3V3_B has almost none without its module) | 3.23–3.554 V static; never above 3.60 V at start-up (predicted at most 3.534 V) | [C, C1 + C2 light-load offset; C3; D, module absolute maximum] |
| 1.1b | Same, with the 10 Ω load of step 1.3 on each rail in turn (about 0.33 A) | 3.23–3.47 V | [C, C1; E, the buck leaves its power-save mode at this load] |
| 1.2 | 5 V current, no modules, no USB host | record only; stop above 100 mA | [E]; see @sec-tp-diffs |
| 1.3 | Load step 0 to 0.35 A on each rail (10 Ω switched), scope at the rail | dip at most 93 mV; settles within 2 ringing cycles | [C, C4, C13] |
| 1.3b | Load release 0.35 A to 0 on each rail | overshoot at most 3.60 V | [D, module absolute maximum; C2] |
| 1.4 | USB-C only (slot supply off) | both rails up; J101 pins 2/4 at most 0.1 V; reverse current into pins 2/4 below 1 µA | [C, C5; scenario 2] |
| 1.5 | Slot 5 V switched on while USB is in, then off, with the 10 Ω load on 3V3_A and the 22 Ω load on 3V3_B (about 0.48 A from the rails in total [C]) | no rail dip below 3.23 V; PWR_USB_N follows (high on the slot) | [C, scenario 3] |
| 1.6 | Hold RESET_N (J101 pin 11) low. (a) AUX1 open: meter TP302 (module 1); TP402 is low anyway, because Q401 holds module 2 while AUX1 is open. (b) AUX1 (pin 37) linked to GND (pin 39) through 1 kΩ: meter TP402 (module 2); TP302 now stays low (Q302) | EN at most 0.10 V on the module under test. The buffer sink peak (at most 15 mA per module) is calculated, not metered | [C, C7 with 220 Ω; netlist Q103, Q302, Q401, Q403] |
| 1.6b | Back-feed check from the module 2 rail, then EN hold when hot (method below) | With 3.35 V on TP113: SLOT5V (TP110, J101 pin 2) and VBUS each below 0.5 V; CARD5V, 3V3_A and the current recorded; hot: EN at most 0.3 V | [E, design team decision, revised after review r1.2]; [D, datasheet check] |
| 1.6c | Scope the Q301 gate (net M1_RST_G) during the 5 V ramp. Probe R303 pad 2 or R302 pad 1, not the small transistor pin. Q401 is not checked: its gate is meant to be high at power-up, to hold module 2 | at most 0.6 V at all times | [D, R302/R303 change; C, netlist] |
| 1.7 | Scope EN against the rail after the 5 V ramp: TP302 with AUX1 open, then TP402 with AUX1 linked to GND through 1 kΩ | EN rises 131–367 ms after the rail | [C, C6] |
| 1.8 | Card 5 V inrush with the motherboard slot switch (stage 3 set-up) | no trip of the slot soft start | [C, C12] |
| 1.9 | USB hot-plug: 1–2 m cable from a live 5 V source, scope U202 pin 6 (VBUS), 10 plugs | peak at most 5.8 V; otherwise fit R211 + C208 and repeat | [D, TPS2116 6 V absolute maximum] |
| 1.10 | Repeat 1.1 and 1.3b hot (60 °C or more) and cold (0 °C or below) | limits of 1.1 and 1.3b | [C, C1–C3; feedback tolerance given only at 25 °C] |

**Step 1.6b method** [E, design team decision, revised after review r1.2]. It feeds the module 2 rail 3V3_B at TP113 and checks that nothing reaches the card's 5 V inputs. Some voltage on CARD5V is expected: TP113 feeds the output of buck U204 through L202, and the body diode of U204's high-side switch passes it on to CARD5V, about one diode drop lower (about 2.5–2.8 V [E]). The barrier to the slot and to USB is the power multiplexer U202 [C, netlist]. CARD5V can then start buck U203, so 3V3_A, the power LED D202 and the hub draw current too.

1. Card unplugged: nothing on J101 or J201, so the 5 V inputs (J101 pins 2 and 4, USB-C VBUS) are open. Modules not fitted.
2. Lab supply set to 3.35 V (the rail nominal), current limit 10 mA, fed through a 100 Ω series resistor into TP113 (3V3_B); supply ground to J101 pin 6.
3. Ramp from 0 V to 3.35 V in steps of about 0.5 V. At each step record the supply current and, with the meter to GND, SLOT5V (TP110 or J101 pin 2), VBUS (U202 pin 6), CARD5V (positive pad of C203) and 3V3_A (TP112).
4. Pass at 3.35 V: SLOT5V and VBUS each below 0.5 V. CARD5V, 3V3_A and the current are recorded.
5. **Stop at once** if the supply reaches its 10 mA limit or any part warms; switch off and record the numbers. A hiccup or oscillation of U203 at the current limit is expected and harmless at 10 mA.
6. Hot EN hold: card at 70 °C or more; link AUX1 (J101 pin 37) to GND (pin 39) through 1 kΩ, so that Q401 no longer holds module 2 and only the supervisor U402 does; supply set so that TP113 reads 2.9 V (below the 3.003–3.126 V reset threshold of U402 [D]). TP402 (M2_EN) must read at most 0.3 V.
7. Repeat steps 2–5 with the feed on 3V3_A at TP112 instead of TP113. The power LED D202 (R210, 220 Ω) then draws about 5 mA by itself [E], and buck U203 back-feeds CARD5V through its body diode in the same way. Same pass: SLOT5V and VBUS each below 0.5 V; record CARD5V and the current [E, design team decision].

**Stop rule.** If 1.1, 1.1b, 1.3b or 1.6 fails, no module may be fitted on that card.

### Stage H: fitting the modules by hand

Only on a card that passed stages 0 and 1. The project lead fits the modules [D, order notes].

- **H.1 Paste.** Use the 0.10–0.12 mm land-pattern stencil, aligned on the two copper dots of each land. The two lands are 5.0 mm apart: print paste on both lands before placing either module [D, review S31-P1]. The centre pads are optional: paste the 9 diamond pads at 50–60 %, or leave them dry [D, layout handover; order notes].
- **H.2 Place and reflow.** Module pin 1 to the land's pin-1 corner (the cut corner of the first centre pad). Hot air from below or a hot plate with preheat. If the centre is soldered by hand afterwards, use a little more solder, because the mask ring of the gap vias is only 0.11–0.13 mm [D, review E3].
- **H.3 Look, without X-ray.** The module sits flat, not tilted; along all four edges, no bridge or solder ball under magnification.
- **H.4 Resistance before power.** 3V3_A and 3V3_B to GND: not a short. A limit is OPEN: record the first card's values as the reference.
- **H.5 Short check through the test pads.** Resistance and diode test from GND to each module test pad (TP302–TP307, TP402–TP407), compared with the same reading on a card without modules. This finds **shorts only**. It cannot prove that a module pad is soldered, because each pad's net also reaches other parts on the card: EN reaches C303, Q301 and Q302 (module 1); TX reaches the U104/U105 inputs; RX reaches R107, R108 and the other module; USB D+/D− reach R307/R308 (R407/R408) and the hub; IO61 reaches its pull-up [C, netlist]. The joints are proven by H.3 and by function (H.7 and stage 2).
- **H.6 First power with modules.** Inclusia S31 module: the capped firmware ready to flash and IO61 held low, as in @sec-tp-safety. 5 V, limit 0.35 A: current before the go at most 0.35 A, predicted 0.156 A [C, power script; slot standard pre-ID rule].
- **H.7 Functional proof of the joints.** For each module: EN rises 131–367 ms after the rail (TP302/TP402); the ROM boot text appears on the UART (TP118); the module enters the ROM loader when IO61 is held low during an EN pulse; and it enumerates on USB (step 2.4). A module that fails one of these has a suspect joint on that function: re-flow it before more tests. The ground and centre pads cannot be proven without X-ray; step 3.7 (heat) is the indirect check [E].

### Stage 2: modules fitted, card alone on the bench

Power from USB-C (slot off) unless stated. Inclusia S31 modules only with the firmware rules of @sec-tp-safety.

#### Running both modules without a motherboard {#sec-tp-stage2-bench}

At power-up module 2 is held in reset: R402 keeps Q401 on, and only the I/O expander U103 (address 0x24) can release it, through P0.1. U103 sits behind the I²C buffer U102, whose slot side is powered from SLOT3V3 [C, netlist]. Without a motherboard, use one of two methods:

- **Method A, bench I²C adapter.** Connect the adapter to J101: SLOT3V3 3.3 V on pins 1 and 17, SDA on pin 3, SCL on pin 5, GND on pin 6. With the card powered, write the TCA9555 output register 0x02 = 0xFC and then its configuration register 0x06 = 0xFC: P0.0 = 0 keeps module 1 running, P0.1 = 0 releases module 2 [D, TI TCA9555 register map]. Both modules then run. Steps 2.3, 2.4 (2 ports) and 2.7 need this method.
- **Method B, one module at a time with AUX1.** AUX1 open: module 1 runs, module 2 is held. AUX1 (pin 37) linked to GND (pin 39): module 2 runs, module 1 is held. Step 2.4 then shows one port at a time, and 2.8 and 2.9 run as written.

Table: Stage 2 {#tab-s2}

| Step | Do | Expected | Source |
|---|---|---|---|
| 2.0 | First flash without a motherboard (method B). Module 2: link J101 pin 37 (AUX1) to pin 39 (GND), so module 1 is held in reset and module 2 is released; hold TP403 (IO61) to GND while tapping TP402 (EN) to GND. Module 1: AUX1 open; hold TP303 (BOOT_N, IO61) to GND while tapping TP302 (EN) to GND. Each time, release EN first, then IO61 | each module enters the ROM loader and flashes over USB | [D, review S31-01] |
| 2.1 | Removed in revision 1.2: a test-pad reading cannot prove a module joint (see H.5); the joints are proven by function in H.7 | – | [D, review r1.2] |
| 2.2 | 5 V current with module 1 running and module 2 held | at most 0.35 A; predicted 0.156 A | [C, C8 re-run] |
| 2.3 | Method A: expander P0.1 low releases module 2; P0.0 high resets module 1 | as stated | [D, requirement R7] |
| 2.4 | USB-C to a PC: the modules enumerate through the hub | method A: 2 Espressif USB serial/JTAG ports; method B: 1 port, the running module | [D, requirement R11] |
| 2.4a | Meter the hub supply pins 19/20 of U501 (3V3_A) with module 1 running, idle and enumerated | 3.15–3.50 V; hub enumerates. A reading of 3.50–3.554 V is the accepted light-load corner (AR, C2): record it; it fails only if the hub does not enumerate | [D, WCH 3.3 V mode; C, C1 + C2] |
| 2.4b | UART_OUT (pin 10, TP118) rise time at 4 Mbaud | at most 60 ns (10–90 %) | [D, review F1] |
| 2.4c | Crystal Y501 cold start: 20 power cycles at 0 °C or below, scope the oscillator output | starts every time | [D, motherboard test copied] |
| 2.4d | Card on slot 5 V, USB cable to a PC that is off: current into the PC's D+ | record; fit R503–R505, Q501, Q502 (hub reset from VBUS) only if the hub reset then releases D+; R502 on the hub's self-power select pin is not part of this fix | [D, hub without VBUS detection] |
| 2.4e | Read the upstream link speed on the PC; copy a 10 MB file to each module 3 times | speed recorded (full or high); 0 errors | [T, AR S31-CHK-011] |
| 2.4f | U501 after 2.4 and 2.4e: side fillets; underside bumps from stage 0 look step 3 | hub works and fillets good: PASS for review E6 | [D, review E6] |
| 2.5 | ROM-loader flashing of each module over the UART with the other in reset | flashes, no bus jam | [C, scenario 9] |
| 2.6 | Open the USB console | no module reset | [D, firmware rule on DTR/RTS] |
| 2.7 | Method A, AUX1 open: RESET_N pulse and BOOT_N low with module 2 released and running | only module 1 resets and straps; module 2 keeps running | [D, slot standard 6.6] |
| 2.8 | AUX1 low: module 1 held (EN at most 0.1 V), module 2 released; RESET_N + BOOT_N enter module 2's ROM loader; UART reaches module 2 only | as stated | [D, slot standard 6.6] |
| 2.9 | AUX1 back high with BOOT_N released first | module 1 boots normally | [D, motherboard recovery order] |
| 2.10 | Ramp the slot 5 V down with USB in | change-over to USB between 3.65 and 4.42 V | [C, C5] |
| 2.11 | Module-type check: firmware reads IO2 with the internal pull-up, each position | low = Inclusia S31 module; high = Espressif module | [D, S31M-RQ-008] |

### Stage 3: in a motherboard slot

Card in slot S5 or S7. Fit or remove the card only with the box off and the power plug out. Motherboard test firmware.

Table: Stage 3 {#tab-s3}

| Step | Do | Expected | Source |
|---|---|---|---|
| 3.1 | Read the ID EEPROM at 0x50, at 100 kHz, at least 100 µs after SLOT3V3 is stable; try a write with TP101 open | record read; the write is refused (write protection) | [D, slot standard v0.8; AT24CS02] |
| 3.1b | Card I²C branch (TCA9517 to the TCA9555 at 0x24) at 100 kHz | 0 errors in 10^5 transfers | [D, datasheet check: 400 kHz not guaranteed] |
| 3.1c | INT_N low level with the motherboard's 10 kΩ pull-up | at most 0.3 V | [D, 2N7002 on-resistance not given at 3.3 V] |
| 3.2 | TDM A and B reception at 6.144 MHz (8 × 16) for hours; probe TDM A bit clock at R101 pin 2 and TDM B bit clock at TP117 | bit-exact; clean edges, ringing at most 10 % | [D, project-lead TDM decision; design decision] |
| 3.3 | TDM 8 × 24 at 9.216 MHz and 8 × 32 at 12.288 MHz | bit-exact for hours, or the format is not offered in the ID record | [D, card calculations, TDM formats] |
| 3.4 | 5 V current busy and peak at the transmit cap, both modules transmitting | record; predicted 0.425 A busy and 0.634 A peak; values go into the ID record (proposal 450 / 650 mA) | [C, C8 re-run] |
| 3.5 | Two cards in S5 and S7 at peak | total on the Power Board 5 V port shared by slots S5 to S7 (port P6) at most 1.59 A; predicted 1.267 A | [C, C9 re-run] |
| 3.6 | Hub-side dip (motherboard test): the card reboots | waits for “go”; no transmission before it | [D, slot standard 5.2] |
| 3.7 | 1 h at the transmit cap in a 35 °C room, fan on | buck case at most 105 °C; air at the card at most 66.9 °C | [C, C10; T, design ambient] |

### Stage 4: radio checks for both module types

Only after the firmware rules of @sec-tp-safety are in place. An antenna or a 50 Ω load is on every u.FL socket before power-up. Start every transmit test at the lowest setting.

Table: Stage 4 {#tab-s4}

| Step | Do | Expected, Inclusia S31 module (amplifier) | Expected, Espressif module (no amplifier) | Source |
|---|---|---|---|---|
| 4.1 | Read the module type at boot (as 2.11) | IO2 low; amplifier rules active | IO2 high | [D, S31M-RQ-008] |
| 4.2 | Hold EN low; look for any output at 2.4 GHz with the analyser | no output (amplifier asleep in reset) | no output | [T, S31M-RQ-007] |
| 4.3 | Conducted power at the u.FL through the attenuator, at the setting for the EU planning value | about 8.2 dBm (9.5 dBm EIRP minus 1.9 dBi plus about 0.6 dB cable) | about 8.2 dBm | [C, from RF study planning value and antenna kit] |
| 4.4 | Highest allowed setting, conducted, 1 minute | about +19 dBm; chip setting never above +3 dBm | record | [E, S31M-RQ-024] |
| 4.5 | 3.3 V current of the module at the highest setting (meter on the rail feed or 5 V current) | peak at most 0.35 A at 3.3 V (304 mA worst case predicted) | record | [T, S31M-RQ-050] |
| 4.6 | Harmonic pre-scan at the u.FL at the highest output | at most −32 dBm at 4.8–5.0 GHz and 7.2–7.5 GHz | record (OPEN: no target in the card sources) | [T, S31M-RQ-041] |
| 4.7 | Broadcast through the antenna kit in the hall; walk with smartphones | record the range at the planning value (study: about 50–130 m line of sight, 9–15 m for a smartphone in a pocket behind people) | record | [E, RF study] |
| 4.8 | Transmit-only use | no Wi-Fi, scanning or connection through the amplifier | not applicable | [T, S31M-RQ-027] |

> [!WARNING] **Radio conformity is OPEN.** The Inclusia S31 module is our own radio design with no module certificate (S31M-RQ-081). The Espressif ESP32-S31-WROOM-3U had no S31 certificate in Espressif's list when the module study was written, and a certificate covers only antennas of the tested type and gain. The conformity of the Hub under the EU Radio Equipment Directive relies on a test lab, which must also confirm the classification of the broadcast. Stage 4 is a pre-scan, not a conformity test; no box leaves the team before the lab result [D, module study §8; RF study §1].

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not (INC-S31-AR, “Open items and bench gates”). Each has a fallback.

Table: Bench gates {#tab-gates}

| Gate | Steps | Pass | Fallback |
|---|---|---|---|
| G-RAIL | 1.1, 1.1b, 1.10 | no load 3.23–3.554 V; under load 3.23–3.47 V; never above 3.60 V at start-up; hot and cold | 0.1 % divider resistors (BOM change) |
| G-STEP | 1.3, 1.3b | dip at most 93 mV, at most 2 ringing cycles; overshoot at most 3.60 V | 0.1 % divider or more output capacitance within TI's 2 × 22 µF cell [D, C4 note] |
| G-HOTPLUG | 1.9 | VBUS peak at most 5.8 V in 10 plugs | fit R211 + C208 and repeat |
| G-EN | 1.6, 1.6b, 1.7 | EN at most 0.10 V (0.3 V hot); release 131–367 ms | design team decision (none defined yet) |
| G-SWITCH | 1.4, 1.5, 2.10 | no reverse current into the slot; no dip below 3.23 V; change-over at 3.65–4.42 V | design team decision (none defined yet) |
| G-FIT | H.3–H.7 | flat, no bridges, no short on any test pad; each module boots, answers EN and BOOT, and enumerates | rework the module joints |
| G-HUB | 2.4, 2.4a, 2.4c, 2.4e, 2.4f | 2 ports; 3.15–3.50 V (3.50–3.554 V recorded as the accepted corner); 20 of 20 cold starts; 0 transfer errors; U501 fillets good | rework U501; paste windows of the next board version (E6); force the upstream link to full speed for now (a full-speed cable or port); next board version: ground on layer 3 under the pairs or a stitching capacitor [D, design team review] |
| G-BACKFEED | 2.4d | current recorded | fit R503–R505, Q501, Q502 |
| G-UART | 2.4b | at most 60 ns | lower R119 within the slot rules (design team decision) |
| G-I2C | 3.1b, 3.1c | 0 errors in 10^5; INT_N at most 0.3 V | stay at 100 kHz; design team decision for INT_N |
| G-TDM | 3.2, 3.3 | 8 × 16 bit-exact; higher formats only if bit-exact | do not offer the higher formats |
| G-POWER | 2.2, 3.4, 3.5 | before the go at most 0.35 A; busy and peak recorded; P6 at most 1.59 A | lower the transmit cap in firmware |
| G-HEAT | 3.7 | buck case at most 105 °C | lower the transmit cap; more copper in the next board version |
| G-RF | 4.1–4.8 | as @tab-s4, both module types | firmware power setting; Espressif module where the amplifier module fails |

## Coverage {#sec-tp-coverage}

Table: What each risk or requirement is tested by {#tab-coverage}

| Requirement or risk | Steps |
|---|---|
| Never feed the slot rails from the card | 0.2, 1.4 |
| Module rail inside 3.0–3.6 V, no nuisance reset | 1.1, 1.3, 1.3b, 1.10 |
| Reset and module selection from the slot | 1.6, 1.7, 2.3, 2.7–2.9 |
| USB flashing of both modules through the hub | 2.0, 2.4–2.4f |
| Unbaked CH334F and vias in its centre pad (E6) | stage 0 look steps 2 and 3, 2.4f |
| Hand-fitted module joints without X-ray | H.3 (look), H.5 (shorts), H.7 and 2.4 (function), 3.7 (heat, ground pads) |
| Slot I²C, ID EEPROM and expander | 3.1–3.1c |
| UART shared by two modules | 2.4b, 2.5, 2.6 |
| TDM at the first-release format and above | 3.2, 3.3 |
| Power budget and ID record | 2.2, 3.4, 3.5 |
| Heat at the design ambient | 3.7 |
| Amplifier input protection and module type | 2.11, 4.1, 4.4 |
| Radio output, harmonics and range | 4.3–4.7 |

## Record, data and pass decision {#sec-tp-record}

- **Entry.** A card enters stage 1 only after stage 0 passed, stage H only after stage 1 passed, and stage 4 only with the firmware rules in place.
- **Pass per card.** Every row of stages 0 to 3 inside its limit; rows marked “record” are kept for the test report and do not decide a pass.
- **Gates** are recorded per design on at least one card (@tab-items). A failed gate stops further cards of this revision until the design team decides the fallback.
- **Exit.** The design can be called released when all gates pass on at least one card with each module type, and the test report INC-S31-TR-001 is approved.
- **File names.** Keep scope captures and logs as `<test case ID>-<yyyymmdd>-<hhmm>-<serial>`, for example `1.3-20261220-1430-S31A-003`, with the test report.

## Differences from the card test plan and the bench guide {#sec-tp-diffs}

Table: Corrections against the card's bench test plan revision 0.2 and the bench bring-up guide of 11 Dec 2026 {#tab-diffs}

| Item in the earlier text | Value used here | Why |
|---|---|---|
| 1.2: 5 V current without modules at most 20 mA; the guide says “20 mA or about 85 mA” | record only, stop at 100 mA | The hub moved to 3V3_A after the test plan was written; its current depends on the USB host (sleep at most 0.4 mA, 85 mA in its highest row [D, WCH]) |
| Bench guide: slot switched off in the firmware before the card is plugged or unplugged | Box off and power plug out | One rule for the whole set, as in the safety notes of the schematic; stricter |
| 1.6: R310/R410 150 Ω, sink at most 25 mA | 220 Ω, sink at most 15 mA, EN at most 0.10 V | The resistors were changed to 220 Ω (Basic part swap); C7 gives at most 0.09 V |
| 2.2: expect about 0.08 A | predicted 0.156 A, limit 0.35 A | Power script re-run with the hub at 85 mA on 3V3_A |
| 3.2: probe point TP116 | R101 pin 2 | TP116 was removed |
| 3.4: at most 0.6 A peak, 0.4 A busy | record; predicted 0.634 A and 0.425 A | The re-run raised the prediction; the ID record takes the measured values |
| Stage 4: range check and harmonic pre-scan only | 8 steps for both module types | Module requirements and the two module types |
| 1.1: 3.23–3.47 V static with no module | no load 3.23–3.554 V (1.1); under load 3.23–3.47 V (1.1b) | The light-load offset (C2) applies when no module is fitted |
| 2.3, 2.4, 2.7 on the bench without a motherboard | bench I²C adapter (method A) or one module at a time (method B) | Module 2 is held by the expander until the slot I²C releases it |
| No hand-fit stage | stage H | Modules are fitted by hand; no X-ray (review S31-P1, S31-P2, E3) |
| No upstream-speed check | 2.4e, 2.4f | Layer-3 gaps under the USB pairs found for the analysis report (accepted for v1.0.0-rc.1 by the design team); review E6 |

## Annex A: Blank measurement log {-}

Copy one log per card. Write the card serial, the module type and serial in each position, date, room temperature and operator above the table. The cells “Measured”, “Pass” and “Instrument / file” show a dash (–) until they are filled in at the bench.

Table: Measurement log template {#tab-log}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 0.1 | SLOT5V, CARD5V, 3V3_A, 3V3_B, SLOT3V3 to GND | no short | above 1 kΩ each | – | – | – |
| 0.2 | J101 pins 1/17 to 3V3_A and 3V3_B | open | open | – | – | – |
| 0.3 | J101 pin 39 to GND | 0 Ω | below 1 Ω | – | – | – |
| 0-look | Polarity, U501 fillets, underside bumps, bare lands | as drawn | as drawn; bumps recorded | – | – | – |
| 1.1 | 3V3_A / 3V3_B static, no load | 3.35 V | 3.23–3.554 V | – | – | – |
| 1.1 | 3V3_A / 3V3_B start-up peak | at most 3.534 V | at most 3.60 V | – | – | – |
| 1.1b | 3V3_A / 3V3_B static, 10 Ω load | 3.35 V | 3.23–3.47 V | – | – | – |
| 1.2 | 5 V current, no modules | record | stop at 100 mA | – | – | – |
| 1.3 | Load-step dip, each rail | 60 mV [E] | at most 93 mV, at most 2 cycles | – | – | – |
| 1.3b | Release overshoot, each rail | below 3.60 V | at most 3.60 V | – | – | – |
| 1.4 | Pins 2/4 with USB only | 0 V | at most 0.1 V; below 1 µA | – | – | – |
| 1.5 | Rail during slot on/off at 0.5 A | no dip | not below 3.23 V | – | – | – |
| 1.6 | EN with RESET_N low: TP302 (AUX1 open), TP402 (AUX1 to GND via 1 kΩ) | at most 0.09 V | at most 0.10 V | – | – | – |
| 1.6b | Supply current, SLOT5V, VBUS, CARD5V and 3V3_A at each 0.5 V step (0 to 3.35 V into TP113) | small | record; stop at the 10 mA limit or any warm part | – | – | – |
| 1.6b | SLOT5V (TP110) at 3.35 V on TP113 | near 0 V | below 0.5 V | – | – | – |
| 1.6b | VBUS (U202 pin 6) at 3.35 V on TP113 | near 0 V | below 0.5 V | – | – | – |
| 1.6b | CARD5V and 3V3_A at 3.35 V on TP113 | about 2.5–2.8 V (CARD5V) | record | – | – | – |
| 1.6b | Feed on 3V3_A (TP112): SLOT5V and VBUS at 3.35 V; CARD5V and current recorded | near 0 V; about 5 mA (D202) | below 0.5 V; stop at 10 mA | – | – | – |
| 1.6b | M2_EN (TP402) hot, AUX1 to GND via 1 kΩ, TP113 at 2.9 V | low | at most 0.3 V | – | – | – |
| 1.6c | Q301 gate during the ramp | low | at most 0.6 V | – | – | – |
| 1.7 | EN release delay, TP302 then TP402 | 131–367 ms | 131–367 ms | – | – | – |
| 1.8 | Inrush with the slot switch | no trip | no trip | – | – | – |
| 1.9 | VBUS hot-plug peak, 10 plugs | below 5.8 V | at most 5.8 V | – | – | – |
| 1.10 | 1.1 and 1.3b hot and cold | as 1.1 / 1.3b | as 1.1 / 1.3b | – | – | – |
| H.3 | Modules flat, no bridges | yes | yes | – | – | – |
| H.4 | 3V3_A / 3V3_B to GND with modules | not a short | OPEN: record as reference | – | – | – |
| H.5 | Short check of TP302–TP307, TP402–TP407 | no short | no short; readings as on a card without modules | – | – | – |
| H.6 | 5 V current, first power with modules | 0.156 A | at most 0.35 A | – | – | – |
| H.7 | Each module: EN rises, boot text, ROM loader entry, USB enumeration | all four | all four, each module | – | – | – |
| 2.0 | First flash without a motherboard | flashes | flashes | – | – | – |
| 2.2 | 5 V current before the go | 0.156 A | at most 0.35 A | – | – | – |
| 2.3 | Expander P0.0 / P0.1 control | as stated | as stated | – | – | – |
| 2.4 | USB ports on the PC | 2 (method A) / 1 (method B) | 2 / 1 | – | – | – |
| 2.4a | Hub supply pins 19/20, module 1 running | 3.35 V | 3.15–3.50 V (up to 3.554 V recorded) | – | – | – |
| 2.4b | UART_OUT rise time at 4 Mbaud | below 60 ns | at most 60 ns | – | – | – |
| 2.4c | Crystal cold starts | 20 of 20 | 20 of 20 | – | – | – |
| 2.4d | Current into an off PC's D+ | record | record | – | – | – |
| 2.4e | Upstream speed; file copies | record; 0 errors | 0 errors | – | – | – |
| 2.4f | U501 after use (E6) | fillets good | hub works, fillets good | – | – | – |
| 2.5 | UART ROM-loader flashing, each module | flashes | no bus jam | – | – | – |
| 2.6 | Console open | no reset | no reset | – | – | – |
| 2.7–2.9 | AUX1 behaviour | as stated | as stated | – | – | – |
| 2.10 | Slot-to-USB change-over voltage | 3.65–4.42 V | 3.65–4.42 V | – | – | – |
| 2.11 | IO2 module type, positions 1 and 2 | low or high per type | matches the fitted type | – | – | – |
| 3.1 | ID EEPROM read; protected write | read; refused | read; refused | – | – | – |
| 3.1b | I²C transfers at 100 kHz | 0 errors | 0 in 10^5 | – | – | – |
| 3.1c | INT_N low level | low | at most 0.3 V | – | – | – |
| 3.2 | TDM 8 × 16 at 6.144 MHz; ringing | bit-exact | bit-exact; at most 10 % | – | – | – |
| 3.3 | TDM 8 × 24 and 8 × 32 | record | bit-exact or not offered | – | – | – |
| 3.4 | 5 V busy / peak | 0.425 A / 0.634 A | record into the ID record | – | – | – |
| 3.5 | P6 two cards at peak | 1.267 A | at most 1.59 A | – | – | – |
| 3.6 | Hub-side dip | waits for go | no transmission before go | – | – | – |
| 3.7 | Buck case / air temperature | record | at most 105 °C / 66.9 °C | – | – | – |
| 4.1 | Module type at boot | per type | matches the fitted type | – | – | – |
| 4.2 | Output with EN low | none | none | – | – | – |
| 4.3 | Conducted power at the planning setting | about 8.2 dBm | record | – | – | – |
| 4.4 | Conducted power, highest setting | about +19 dBm (amplifier) | chip setting at most +3 dBm | – | – | – |
| 4.5 | Module peak current at 3.3 V | 304 mA (amplifier) | at most 0.35 A | – | – | – |
| 4.6 | Harmonics at 4.8–5.0 / 7.2–7.5 GHz | below −32 dBm | at most −32 dBm (amplifier module) | – | – | – |
| 4.7 | Range with smartphones | 50–130 m line of sight | record | – | – | – |
| 4.8 | Transmit-only use (amplifier module) | yes | yes | – | – | – |

## Colophon {-}

- **Document**: INC-S31-TP revision 1.7, Preliminary, 2026-12-28.
- **Source**: `docs_oshwlab/src/INC-S31-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub S31 Card v1.0.0-rc.1 - Bring-up and Test Plan* (INC-S31-TP, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. Radio conformity is not established.
