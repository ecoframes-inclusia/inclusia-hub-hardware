---
doc_id: INC-AOUT-TP
title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages from unpowered checks to 12 V, the TDM clocks, the mute sequence, audio per channel, phantom power fed back, the headphone output, fault cases and heat, with every pass limit traced to its source and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
board: "Audio OUT Card (eight balanced XLR line outputs, operator headphone output, TDM input)"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Audio OUT Card v1.0.0-rc.1"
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
  How to power and test the first Audio OUT Cards one step at a time: unpowered checks, 5 V alone, the ID memory
  and the I²C bus, 12 V and the analogue rails, the TDM clocks and the converter set-up, the mute and unmute
  sequence, audio performance on each of the eight outputs, phantom power fed back into an output, the headphone
  output, fault cases and heat at a 35 °C room. Every limit has its source.
  Preliminary. Under development; no measured values.
keywords: [test plan, bring-up, bench test, line output, XLR, PCM1690, TDM, photorelay mute, phantom power, headphone, Audio OUT Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-14, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, built from the card's bench test plan revision 0.1 and the design files", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio OUT card Rev A, AOUT card, OUT_card, PCB1); PhotoMOS changed to photorelay (Toshiba's term for the TLP172AM); the schematic, 3D model, placement list and assembly drawing files renamed to match; the schematic re-exported from the renamed project with the standard title block and a name line on every sheet, and two outdated sheet notes corrected (headphone gain −0.513; CS2100 note); the printed mark quoted with single spaces. No design, value or order change.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-15, status: Preliminary, change: "r1.2: naming corrections after r1.1 (former names: see 1.1): company name EcoFrames non-profit organisation; the printed mark quoted in full; official titles in the citation and the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance in the form used for all Inclusia Hub documents; order, review and approval dates and statements removed; safety notes of the README added as a box; related documents at revision 1.5. No change to the board", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical change: the firmware cap of the headphone level is −12 dB, not −3 dB, until the temperature of the headphone amplifier U1201 is measured (INC-AOUT-TP step 10.4), because U1201 is close to its 300 mW package rating at full scale (calculated 277 mW); the values that depend on the cap follow", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Technical text change: new step 10.8 measures the body temperature of the X5R capacitors C205 and C208, with the pad and spring strip fitted", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AOUT-PB, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief", rev: "1.5"}
  - {id: INC-AOUT-DS, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Datasheet", rev: "1.5"}
  - {id: INC-AOUT-AR, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report (Annex A defines the evidence IDs cited here)", rev: "1.5"}
  - {id: INC-AOUT-BG, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **Status: Preliminary. Under development; no measured values.** No measurement of this card exists yet. Every expected value and every limit in this plan is a prediction or a target with its source: [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN where no source settles it. Results go into a separate test report (INC-AOUT-TR-001), never into this plan.

The Audio OUT Card v1.0.0-rc.1 (INC-AOUT) takes eight channels of digital audio from the Inclusia Hub motherboard over TDM and turns them into eight balanced line outputs on XLR sockets on the back panel, for amplifiers, hearing-loop drivers, assistive-listening transmitters or a mixing desk. It also has an operator headphone output. The outputs are muted by hardware until the Hub unmutes them, and they mute again when the 12 V supply is missing. Before a card is used at a screening, this plan checks that it is safe, that the mute works, and that the audio is clean on every channel.

> [!WARNING] **Safety notes for the Audio OUT Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Take the headset off before the box is switched on or off: at power-off a step of up to about 5.4 V (calculated) can reach the headphones even when they are muted (to be measured).
> - XLR outputs 7 and 8 and the headphones share one digital level: raising one raises the other, and muting XLR 7 and 8 does not mute the headset.
> - Never feed phantom power into the outputs: that the card survives it, powered or not, is not proven yet.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

The phantom-power tests of stage 7 are the only exception to the fourth note; they follow the rules of @sec-tp-safety.

### Scope and objectives

This plan covers the first assembled Audio OUT Cards v1.0.0-rc.1: JLCPCB Economic assembly, 422 parts on the top side; R102 and the 11 bare test pads are not fitted [D, AOUT-ORD]. It answers seven questions:

1. Is the card built correctly and free of shorts before power is applied (stage 0)?
2. On 5 V alone, do the 3.3 V rail, the ID memory, the I²C bus and the muted default state work (stages 1 and 2)?
3. With 12 V, are the analogue rails right, and does the 12 V supervisor mute the outputs below its threshold (stage 3)?
4. Do the TDM clocks reach the converter, and does it run in single rate with all eight channels (stage 4)?
5. Do mute and unmute work in the firmware order, with steps inside their limits (stage 5)?
6. Do level, frequency response, distortion, noise, crosstalk and DC offset meet their limits on all eight channels, and does the headphone output work (stages 6 and 8)?
7. Does the card survive phantom power fed back into an output, the fault cases and heat at a 35 °C room (stages 7, 9 and 10)?

It collects the card's bench test plan (revision 0.1, with its later changes) [AOUT-TST], the calculations and design-rule tests [AOUT-CALC], the firmware brief [AOUT-FW], the reviews [AOUT-REV], the design decisions [AOUT-DEC], the datasheet facts [AOUT-DSR], the netlist [AOUT-NET] and the order set [AOUT-ORD]. @tab-evid lists the evidence IDs; INC-AOUT-AR, Annex A, describes each of them. @sec-tp-diffs lists where this plan differs from the sources.

Table: Evidence IDs cited in this plan {#tab-evid}

| ID | What it is |
|---|---|
| AOUT-TST | The card's bench test plan, revision 0.1, with its test-point map. Its row numbers are given as “row n” |
| AOUT-FW | Firmware brief revision 0.2: I²C addresses, ID record, start and mute sequence, timers |
| AOUT-CALC | Design calculations and the design-rule tests DR1–DR14 on the drawn values |
| AOUT-REV | The independent schematic review (AI-assisted; findings A, B, C), the second-model design review (AI-assisted; items A1–A15) and the list of items for the next board version |
| AOUT-DEC | Design team decisions, dated (including the rulings P1–P9) |
| AOUT-NET | The netlist of the order set |
| AOUT-ORD | Parts list (BOM), placement file (CPL) and assembly notes of the order set |
| AOUT-DSR | Datasheet facts collected for the design |
| AOUT-INS | Reports of the hardware inspector (order gate) |
| AOUT-LAY | Layout notes and the accepted layout exceptions |
| AOUT-REQ | The project lead's requirements for the card |

### Test numbers

Steps are numbered stage.step, for example 3.2. The stages follow the bring-up order: 0 unpowered, 1 5 V alone, 2 I²C and ID memory, 3 12 V, 4 TDM clocks, 5 mute and unmute, 6 audio per channel, 7 phantom fed back, 8 headphones, 9 fault cases, 10 thermal, 11 production test. The Source column names the row of the bench test plan a step comes from (for example [AOUT-TST row 7]). Steps that the bench test plan does not have are marked “(new)”.

### Test items and sample size

Table: Test items {#tab-items}

| Item | Quantity | Used for | Why this number |
|---|---|---|---|
| Audio OUT Card v1.0.0-rc.1, assembled by JLCPCB | 2 [D, AOUT-ORD] | Card 1: every stage in the order of @tab-order. Card 2: stages 0–6, 8 and 11 after card 1 has passed stage 5 | Only two assembled cards exist. Card 1 finds the faults before card 2 is powered |
| Bare Audio OUT Card PCB v1.0.0-rc.1 | 3 [D, AOUT-ORD] | Reference for land patterns and the vias in pads (look only) | No parts fitted |
| Engineering card (card 1 or card 2) | 1 | Tests that stress the card or need rework: 6.11 (R304 lifted), 7.2, 7.3, 9.6, 9.7 and stage 10 | These tests are run once per design, not per card |
| XH-to-XLR leads of the Hub and the headphone lead | 1 set | Stages 5–9 | Outputs are measured at the XLR, as in use |

### Order of work {#sec-tp-order}

The motherboard and the Power Board of the Hub are brought up first, with their own test plans. Stages 0–3 run on the bench with a slot breakout (@sec-tp-equipment); stages 4–10 need TDM clocks and test tones, from the Hub through a motherboard slot or from a TDM source on the breakout. On the first card, run the phases of @tab-order in order and stop at the first failed limit [D, AOUT-TST].

Table: Bring-up order for the first card {#tab-order}

| Phase | Power | Steps | Stop if |
|---|---|---|---|
| A. Unpowered | none | 0.1–0.9 | a bridge at U301, a turned polarised part, or any rail below 1 kΩ to GND [D, AOUT-TST rows 0, 1] |
| B. 5 V alone | 3V3_SLOT, then 5 V with a 0.30 A limit; 12 V off | 1.1–1.6, 2.1–2.6 | PS1 enters its current limit, 5 V current above 0.24 A, or 3V3 outside 3.23–3.37 V [D, AOUT-TST row 3] |
| C. 12 V | 5 V on; 12 V at 12.0 V with a 0.30 A limit, ramped slowly from 0 V | 3.1–3.9 | PS2 enters its current limit (0.30 A), the muted current above 0.25 A (3.1), VCC_A outside 4.92–5.23 V, or any output unmuted before the firmware go [D, AOUT-TST rows 6, 7, 19] |
| D. Clocks and mute | as C, TDM running | in this order: 4.1–4.4, 4.6, 5.1–5.3, 3.10, 4.5, 4.7, 4.8, 5.4–5.9 | dual-rate operation (channels 5–8 silent), a channel missing in 4.5, or an output that does not mute [D, AOUT-TST rows 5, 9] |
| E. Audio and headphones | as C; 0.45 A limit for rows with 600 Ω loads | 6.1–6.10, 8.1–8.7 | level outside the 6.1 window, or clipping [C, AOUT-TST row 10; INC-AOUT-AR] |
| F. Stress, last | as each row | 7.1–7.3, 9.1–9.9, stage 10, then 6.11 | as each row |

### Rules for every stage

- **A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.**
- Every supply has a current limit. Watch the current while each rail comes up.
- **One power-down order, everywhere:** DAC soft mute on → CHn_ON = 0 and HP_ON = 0 → TDM clocks off → 12 V off → 5 V off → 3V3_SLOT off. Power-up is the reverse: 3V3_SLOT → 5 V → 12 V → clocks → set-up → unmute by the firmware order [D, AOUT-FW; AOUT-DEC ruling P8; slot standard v0.8.1 §5.5]. Row 9.5 is the only deliberate exception and says so.
- **Bench switch-on edge.** The slot ramps 5 V and 12 V in about 10–18 ms [D, slot standard v0.8.1]. On the bench, ramp each supply over at least 10 ms (the programmable ramp of PS1/PS2 or the soft-start switch of SB1); for the first 12 V power-up of a card, ramp over a few seconds. An in-rush limit (1.2, the 12 V surge of 3.1) is only valid with the slot ramp: in a Hub slot, or with a bench ramp of 10–18 ms; a hard switch-on is recorded, not judged.
- **Meters.** Use DMM1's A range for currents up to 0.45 A, and move its leads back to the V jack after every current row.
- **Unmute only with the firmware order** of @sec-tp-mute: DAC soft mute first, CHn_ON at least 16 s after 12 V came up, HP_ON at least 20 s after 12 V came up [D, AOUT-FW]. Host scripts that drive the expander directly follow the same order.
- **Before any change at an output** (a lead, load, probe or the phantom tester at J1401–J1404 or J1201): mute that output (CHn_ON = 0, or HP_ON = 0) and switch phantom off.
- Rows that say “record” are kept for the test report and the ID record; they do not decide a pass.
- Record the card label, the ID serial (step 2.2), date, room temperature, operator, instrument and settings for every reading.
- Rework is done by a rework technician, never as part of a routine bring-up. The project side does no hand soldering for this board version [D, AOUT-DEC].

### Signal names used in this plan

Each channel n (1–8) has the same circuit, with designators in the hundreds block b = 100 × (n + 3): channel 1 uses 401–420, channel 8 uses 1101–1120 [D, AOUT-NET]. Per leg (hot and cold), from the op amp to the connector:

op-amp output (CHn_HOT or CHn_COLD) → 22 Ω build-out → photorelay mute switch (Kb01 hot, Kb02 cold) → **node X** (CHn_XH, CHn_XC: 100 kΩ to VMID, BAV99 clamp to GND and 12V_A) → 47 Ω surge resistor → DC block 2 × 4.7 µF 100 V → **node Y** (CHn_YH, CHn_YC: 22 kΩ to GND) → ferrite and 1 nF → header pin [D, AOUT-NET].

Header J1401 carries channels 1 and 2, J1402 channels 3 and 4, J1403 channels 5 and 6, J1404 channels 7 and 8: pin 1 hot and pin 2 cold of the odd channel, pin 3 hot and pin 4 cold of the even channel [D, AOUT-NET]. On the XLR lead, the hot leg is XLR pin 2 and the cold leg XLR pin 3. XLR pin 1 (shield) does not reach the card: in the Hub it is bonded to the chassis at the panel [D, AOUT-REV, finding C7]. On the bench the harness XL1 wires it to card GND, so “to pin 1” in this plan means to card GND. The headphone amplifier U1201 takes the hot legs of channels 7 (left) and 8 (right) before their mute switches, so the headphone output has its own mute (HP_ON) [D, AOUT-NET].

### Abbreviations

Table: Abbreviations used in this plan {#tab-tp-abbr}

| Term | Meaning |
|---|---|
| 0 dBFS | Digital full scale of the converter |
| BCK, LRCK, DIN | Bit clock, frame (word) clock and data of the TDM bus at the converter (DAC_BCK, DAC_LRCK, DAC_DIN) |
| CHn_ON | Expander output P0.(n−1): 1 = unmute channel n |
| DAC | The 8-channel converter U301 (TI PCM1690) |
| dBu | Voltage level relative to 0.775 Vrms |
| DNP | Do not populate: a position left empty on purpose |
| HP_ON | Expander output P1.4: 1 = unmute the headphone output |
| ID record | Card identity data in the ID memory U101 (Microchip AT24CS02) |
| MUTE_ALL_N | Expander output P1.0: 1 = global enable; 0 forces the 12 V supervisor output low and mutes all outputs |
| P1.1 (12V_SENSE) | Expander input P1.1: 1 = 12 V present |
| Photorelay | Toshiba TLP172AM photorelay; one per leg, open (muted) when its LED is off |
| SCKI | System clock input of the DAC; on v1.0.0-rc.1 it is the TDM bit clock (R304, 0 Ω) |
| SUP_OK | Output of the 12 V supervisor U203 (TI TPS3808G01): high = 12 V above the threshold and MUTE_ALL_N = 1 |
| TDM | Time-division multiplexed audio bus; here 8 slots × 32 bits at 12.288 MHz |
| THD+N | Total harmonic distortion plus noise |
| VCC_A | 5 V analogue supply of the DAC from U202 (TI TPS7A4901) |
| VMID | Mid-rail reference of the op amps, half of 12V_A |
| 12V_A, 12V_PRE, 12V_LED | 12 V after the ferrite FB201; input of U202 after the three 100 Ω resistors; supply of the photorelay LED strings after Q202 |
| TP15xx | Bare test pad (no part fitted) |

## Equipment {#sec-tp-equipment}

The bench test plan lists a multimeter, a bench supply for 12 V and 5 V with a current limit, the Hub or a slot test jig, and a laptop audio interface; it notes that no oscilloscope is on the bench yet [D, AOUT-TST]. The steps that need SC1 (stage 4, the transient rows of stages 5, 8 and 9) wait until one is available.

Table: Instruments and set-ups {#tab-equip}

| ID | Item | Need | Accuracy and calibration [T] | Source |
|---|---|---|---|---|
| PS1 | Bench supply, 5 V | Current limit and readout; 0.30 A limit for the first power-up (above the 0.24 A declared peak, below the 0.35 A pre-ID allowance of the slot); slow ramp and dips for 9.5 | readout for monitoring; limits read on DMM1 | [D, AOUT-TST; AOUT-FW; slot standard v0.8.1 §5.2] |
| PS2 | Bench supply, 12 V | 12.0 V; 0.30 A limit; 0.45 A for the rows with 600 Ω loads and stage 10; slow ramp from 12 V down to 8 V and back for 3.7 | readout for monitoring; currents read on DMM1 or a calibrated readout (±1 %) | [D, AOUT-TST rows 6, 8]; 0.45 A [D, slot standard v0.8.1 §10] |
| SB1 | Slot breakout or a Hub slot (S2 by default) | 3V3_SLOT; 5 V and 12 V with switches and a 10–18 ms soft-start ramp; ID bus and slot I²C at 100 kHz with 4.7 kΩ pull-ups to 3V3_SLOT (never to a USB adapter's own rail); INT_N with a 10 kΩ pull-up; a keyed connector so that a supply cannot be reversed; screw terminals for the J101 GND pins | — | [D, AOUT-REQ; AOUT-FW; slot standard v0.8.1 §6.4]; pull-ups to 3V3_SLOT [D, INC-AOUT-AR] |
| HOST | I²C host and tone source | The Hub firmware, or a USB-to-I²C adapter at 3.3 V that writes the expander and the DAC as in the firmware brief; test tones sent as TDM on bus C | — | [D, AOUT-FW] |
| TDM1 | TDM clock source | TDM C clock source (controller): BCLK 12.288 MHz, WS 48 kHz, 8 slots × 32 bits, 24-bit data, the format the DAC is set to (left-justified TDM or I²S TDM) | frequency from the Hub's audio clock | [D, AOUT-FW; AOUT-DSR] |
| DMM1 | Multimeter, floating inputs | DC voltage, mA range, Ω | at least 4½ digits; DC V ±0.1 %, in calibration | [D, AOUT-TST] |
| SC1 | Oscilloscope | 2 channels or more, 100 MHz or more, probes with short ground springs for TP1509–TP1511 (ground at C307 pin 2, 4.6–7.3 mm away); DC coupling for the transients; a DC current probe, or a 0.5 Ω 1 % shunt read as CH1 − CH2, for the in-rush rows | vertical ±2 %, timebase ±0.01 %, in calibration | [D, AOUT-TST rows 9, 21, 24]; C307 pin 2 = GND [D, AOUT-NET; AOUT-ORD] |
| AA1 | Audio analyser | A laptop audio interface with balanced inputs and analysis software, or a stand-alone analyser; input that takes at least +18 dBu without clipping (use a calibrated pad otherwise); not assumed to be rated for phantom power, so it is connected only while phantom is off; residual THD+N −95 dB or better and noise floor −100 dBu A-weighted or better for stage 6; level ±0.1 dB | calibrated against DMM1 at 1 kHz before each session | [D, AOUT-TST]; residuals [T, this plan] |
| LD1 | Loads | 10 kΩ and 600 Ω balanced, 1 %, one per output; 32 Ω, 0.25 W or more, per headphone channel | 1 % | [D, AOUT-TST rows 10, 15, 22] |
| XL1 | Bench XLR harness | The XH-to-XLR leads with **XLR pin 1 of every lead wired to card GND**, taken from a GND terminal of SB1 (J101 GND pins 6, 9, 14, 20, 25, 30, 34, 39) or from J1201 pin 3 or 4 through a mating XH plug; never soldered to the bare pad TP1514. XLR pin 1 does not reach the card (in the Hub it is bonded at the panel), so without this link every “to pin 1” reading of stages 5–9 floats. Before stage 5, card unpowered: DMM1 reads below 1 Ω from each XLR pin 1 to TP1514, and about 22 kΩ from XLR pins 2 and 3 to TP1514 (the node Y bleeder; a different value means a mis-wired lead) | — | [D, AOUT-NET; AOUT-REV finding C7; AOUT-DEC: no project-side soldering] |
| PH1 | Phantom fixture | A 48 V phantom supply or 48 V through two 6.81 kΩ resistors per output to IEC 61938, never a raw 48 V bench supply; resistors rated 0.6 W or more (1 W preferred), because a 7.2 short puts 48–52 V across one of them, 0.34–0.40 W [C]; a switch that shorts XLR pin 2 or pin 3 to pin 1 for less than 1 s | resistors 1 %, matched per pair | [D, AOUT-TST rows 13, 20; IEC 61938]; rating [C, this plan] |
| TH1 | Heat | Thermocouples or an infrared camera; the closed Hub box in a 35 °C room, or a heated box | ±1 K (thermocouple) or ±2 K (camera, emissivity set) | [D, AOUT-TST row 16] |
| LOOK | Inspection | Magnifier or stereo microscope, 10× or more; the assembly drawing, because 92 of the 434 designators are printed on the top silkscreen and the rest are in the drawing | — | [D, AOUT-TST row 0; AOUT-ORD] |

Write the model, serial number and calibration date of each instrument used for a limit (DMM1, SC1, AA1, TH1) in the log header. Part positions come from the full placement file of this release, `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` (all 434 positions, including the test pads and R102), and from the assembly drawing `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf`.

@fig-setup shows the bench set-up. In words: PS1 (5 V, 0.30 A limit) and PS2 (12.0 V, 0.30 A limit; 0.45 A for the 600 Ω rows) feed SB1, which powers the card through J101 and carries the ID bus and the slot I²C bus with 4.7 kΩ pull-ups, INT_N with a 10 kΩ pull-up and the TDM C bus (BCLK 12.288 MHz, WS 48 kHz, data 8 × 32) as the clock source. HOST, the Hub firmware or a USB-to-I²C adapter, writes the expander and the converter and sends the test tones. The eight outputs leave the card at J1401–J1404 through the XH-to-XLR leads; LD1 loads them, AA1 measures them and PH1 feeds phantom power into them. The headphone output J1201 goes to the 32 Ω load. DMM1, SC1 and TH1 connect at the test pads. Set each current limit before you connect the card. All readings use one ground point: card GND at TP1514, with XLR pin 1 of each lead wired to card GND by the harness XL1 (at a GND terminal of SB1, never soldered to the pad).

![Block diagram of the bench set-up: two bench supplies feed the slot breakout, which powers the card and carries I²C and TDM; loads, the audio analyser and the phantom fixture connect at the outputs; meters, scope and thermocouples connect at the test pads; the text before the figure gives the same content](figures/tp_setup.svg)

Figure: Bench set-up with the slot breakout {#fig-setup}

### Where to probe {#sec-tp-probe}

The card has 11 bare test pads on the top side: TP1501 and TP1505–TP1514; TP1502–TP1504 and TP1515 were removed during layout [D, AOUT-TST]. All 11 are bare pads, not fitted. TP1509–TP1511 are 1.10 mm round pads; the other eight use the Keystone 5017 land [D, AOUT-ORD; AOUT-REV, next-version list]. The back silkscreen carries a table of the test points with their expected values and a “TPxxxx SIGNAL” label at every test pad except TP1507, which has no free spot for one [D, AOUT-ORD]. The back silk is the same as @tab-probe in short form; this plan wins where they differ. **Axis convention.** All positions in this plan are in mm in the placement-file frame: x from the left edge and y from the J101 (bottom) edge, top view. INC-AOUT-DS names the same two axes y and z (card frame); the numbers are the same. @tab-probe lists the pads: x and y are the Mid X and Mid Y columns of the placement file, which for a bare pad is also its pad 1 [D, AOUT-ORD]. @tab-probe-pins lists the probe points that have no pad. @fig-probe shows where they are.

Table: Test pads (bare pads, no part fitted) {#tab-probe}

| Pad | Net | Position x, y (mm) | Use |
|---|---|---|---|
| TP1514 | GND | (58.60, 26.67) | Ground reference for every reading |
| TP1501 | 5V_SLOT | (1.57, 87.46) | 5 V from the slot (stages 0, 1) |
| TP1505 | VCC_A | (50.67, 45.46) | Analogue 5 V of the DAC from U202 (3.3) |
| TP1506 | VMID | (50.67, 53.66) | Op-amp mid-rail reference (3.4) |
| TP1507 | 12V_LED | (50.67, 61.96) | Photorelay LED supply, switched by the 12 V supervisor (3.6, 3.7); no silkscreen label |
| TP1508 | SUP_OK | (50.67, 70.16) | 12 V supervisor output (U203 RESET) |
| TP1509 | DAC_BCK | (26.40, 9.88) | TDM bit clock at the DAC, = SCKI (stage 4) |
| TP1510 | DAC_LRCK | (17.28, 9.88) | TDM frame clock at the DAC |
| TP1511 | DAC_DIN | (29.05, 9.88) | TDM data into the DAC |
| TP1512 | SDA | (60.80, 21.80) | Card-side I²C data (expander and DAC) |
| TP1513 | SCL | (58.81, 97.97) | Card-side I²C clock |

Table: Probe points without a test pad (part pins from the netlist; positions are pad 1 from the “Pad X/Y” columns of the placement file, or the pad named) {#tab-probe-pins}

| Signal | Probe at | Source |
|---|---|---|
| 3V3 (card 3.3 V) | C307 pin 1, (19.79, 9.98) mm | [D, AOUT-NET; AOUT-ORD] |
| GND near the clock pads TP1509–TP1511 (scope ground spring) | C307 pin 2, (21.79, 9.98) mm. Pin 1 of the same part (3V3) is 2 mm away: put the spring on pin 2 only; a slip shorts 3V3 to GND | [D, AOUT-NET; AOUT-ORD] |
| 3V3_SLOT | C101 pin 1, (35.78, 22.23) mm | [D, AOUT-NET; AOUT-ORD] |
| 12V_A | C207 pin 1, (7.81, 20.69) mm; or C401 pin 1, (16.68, 27.53) mm | [D, AOUT-TST; AOUT-ORD] |
| 12V_SLOT (before FB201) | C205 pin 1, (7.81, 18.27) mm | [D, AOUT-NET; AOUT-ORD] |
| 12V_PRE (U202 input) | C209 pin 1, or U202 pin 8 | [D, AOUT-NET] |
| VMID_RAW (divider node) | C216 pin 1 or C217 pin 1 | [D, AOUT-NET] |
| SUP_SENSE (supervisor input) | C214 pin 1 | [D, AOUT-NET] |
| MUTE_ALL_N (expander P1.0, supervisor MR) | R211 pin 1 | [D, AOUT-NET] |
| 12V_SENSE (expander P1.1) | R219 pin 1 | [D, AOUT-NET] |
| CHn_ON (expander P0.0–P0.7) | Rb20 pin 1 (R420 for channel 1 … R1120 for channel 8) | [D, AOUT-NET] |
| HP_ON (expander P1.4) | R1214 pin 1 | [D, AOUT-NET] |
| Photorelay LED current, channel n | across Rb15 (1.5 kΩ, R415 … R1115); headphones across R1213 | [D, AOUT-NET] |
| Op-amp outputs, channel n | CHn_HOT at Rb09 pin 1, CHn_COLD at Rb10 pin 1 | [D, AOUT-NET] |
| Node X, channel n | CHn_XH at Rb11 pin 1, CHn_XC at Rb12 pin 1 | [D, AOUT-NET] |
| Node Y, channel n | CHn_YH at Rb13 pin 1, CHn_YC at Rb14 pin 1 | [D, AOUT-NET] |
| DAC common-mode voltage VCOM | U301 pin 26 or C310 pin 1 | [D, AOUT-NET] |
| DAC reset RST; SCKI | U301 pin 15; U301 pin 14 (R304 pin 2) | [D, AOUT-NET] |
| INT_N to the slot | U103 pin 4 | [D, AOUT-NET] |
| Slot-side SDA, SCL | U102 pin 3, pin 2 (J101 pins 3, 5) | [D, AOUT-NET] |
| ID bus SDA, SCL; ID_WP | U101 pin 3, pin 1 (J101 pins 27, 28); ID_WP at R102 pad 1 | [D, AOUT-NET] |
| Headphone nodes, left (right) | amplifier output HP_LO at R1203 pin 1 (HP_RO, R1207 pin 1); amplifier-side node HP_LB at R1211 pin 1 (HP_RB, R1212 pin 1); jack side HP_L at J1201 pin 1 (HP_R, pin 2); GND at J1201 pins 3, 4 | [D, AOUT-NET] |
| Slot ground | J101 pins 6, 9, 14, 20, 25, 30, 34 and 39 | [D, AOUT-NET] |

![Top-view map of the Audio OUT Card, 65 by 100 mm, with the 11 test pads as numbered dots and a square, the four part pins without a pad as diamonds, and the main parts as outlines; the key on the left and the tables before the figure give the same content](figures/tp_probe_map.svg)

Figure: Test pads, probe pins and main parts, top view, drawn from the positions in the placement file of this release {#fig-probe}

In words: the slot header J101 runs along the bottom edge. Above it, from left to right, sit U202, the converter U301 with TP1510, TP1509 and TP1511 just below it at y 9.9 mm, the expander U1301, U204, the supervisor U203 and U201. TP1512 (SDA) and TP1514 (GND) are near the right edge at y 22–27 mm. The eight op amps form a column at the left edge (x 5.8 mm, channel 1 at the bottom, channel 8 at the top), the 16 channel photorelays two columns at x 20–25 mm, and the four output headers J1401–J1404 a column at the right edge; TP1505–TP1508 form a column at x 50.7 mm between y 45 and y 70 mm. The headphone section (U1201, K1201, K1202, C1204, C1205, J1201) is along the top edge, with TP1513 (SCL) in the top-right corner and TP1501 (5V_SLOT) at the left edge at y 87.5 mm.

## Safety during tests {#sec-tp-safety}

- **First power-up with current limits.** 5 V at 0.30 A and 12 V at 0.30 A, raised to 0.45 A only for the rows that say so [D, AOUT-TST; this plan]. In the Hub the motherboard switches a slot off when it draws more than its declared peak, 380 mA at 12 V for this card [D, AOUT-FW; slot standard v0.8.1 §5.5].
- **No supply protection on the card.** 12V_SLOT reaches the op amps through the ferrite FB201 only, and 5V_SLOT goes straight to U201; there is no reverse-polarity or over-voltage protection on the card [D, AOUT-NET]. Use a keyed slot breakout, check the polarity of every bench lead before switching on, and never exceed 12.6 V on the bench (the motherboard's over-voltage lock-out, 15.7 V, is the design limit [D, AOUT-CALC]).
- **12 V and the 220 µF and 10 µF capacitors.** The card stores little energy, but a short across 12V_A at a bench supply with no current limit can burn a trace. Switch off before moving a probe on the 12 V side.
- **Phantom power.** 48 V phantom power is fed into the outputs only through 6.81 kΩ per leg, from a phantom supply or IEC 61938 resistors, never from a raw 48 V bench supply [D, AOUT-TST row 20]. Before applying it, disconnect the headphones, the audio analyser AA1 and the loads LD1 (a load referred to pin 1 or centre-tapped would take the phantom current; only a floating differential load may stay) [D, AOUT-TST row 20; this plan]. AA1's own phantom switch stays OFF throughout this plan; check it before every session. Node Y sits at about 37–40 V while phantom is on [C, AOUT-CALC]; treat the XLR pins and nodes Y as live. **Before AA1 is connected again:** switch phantom off, unplug PH1 (its own supply capacitance keeps the lead charged while it is connected), wait 5 s, and check with DMM1 that XLR pins 2 and 3 read below 1 V to pin 1. Node Y itself decays through its 22 kΩ bleeder with a time constant of about 0.2 s [C, 22 kΩ × 9.4 µF].
- **Hearing.** Never wear headphones during a test. At 0 dBFS the headphone output gives about 0.46 Vrms, about 6.6 mW, into 32 Ω [C, AOUT-DEC; INC-AOUT-AR]; the Hub caps it at −12 dB, but the bench host can set 0 dB. Use the 32 Ω load. Line outputs at +15 dBu are far too loud for headphones or small speakers.
- **Probe grounds.** A scope probe's ground clip is earthed through the scope and the mains. Clip it only to card GND: TP1514, C307 pin 2 (beside the clock pads), XLR pin 1 of the harness XL1, or a GND pin named in the row. Never to VMID, 12V_A, 12V_LED, a node X or Y, or an XLR pin 2 or 3. Scope rows are written “SC1: CH1 on A, CH2 on B, grounds to GND”; a two-point reading is taken as CH1 − CH2 on the scope, never by clipping a ground to the second point. A row that reads “A against B” means a floating meter: “(DMM1, floating; never a scope ground clip)”. The audio interface and the PC behind the USB-to-I²C adapter also earth the card GND; the rule holds either way.
- **Clocks into the DAC and 5 V.** On the slot breakout the TDM source keeps driving BCK, LRCK and DIN into the DAC through only 100 Ω when the card's 3V3 is gone; that can push about 27 mA into an unpowered DAC, against its ±10 mA input rating [D, TI SBAS448B §6.1; AOUT-REV finding B7]. The rule covers every clock into U301, including the external SCKI clock of 6.11: **stop (or disconnect) every clock before 5 V is removed or ramped down, and start it only after 3V3 is up** [D, AOUT-DEC ruling P8]. Any clock into U301 stays between −0.3 V and 3V3 + 0.3 V (3.3 V CMOS level) [D, TI SBAS448B §6.1]. Follow the power-down order of the rules above: 12 V off before 5 V is cycled.
- **ESD.** Wear a wrist strap on a grounded mat. The DAC, the expander and the photorelays are sensitive parts.
- **No live insertion.** Never plug a card into, or pull it from, a powered slot or breakout. In a Hub, 3V3_SLOT and the ID bus stay on while the Hub runs, even when the slot's 5 V and 12 V are off, so inserting into a “switched-off” slot of a running Hub is still live insertion: switch the whole Hub off first. The slot standard does not describe live insertion, and this plan has no step for it (OPEN, @sec-tp-faults).
- **Heat.** In stage 10 the air at the card is expected at about 70 °C and the op-amp and regulator cases up to about 90 °C [E, AOUT-CALC; C, INC-AOUT-AR]. Let the card cool before you touch it.

## Bring-up: build, 5 V and the I²C bus {#sec-tp-stages-a}

### Stage 0: unpowered checks {#sec-tp-s0}

Card as delivered, no power. Readings to GND are taken at TP1514, with the meter's + lead on the rail or pin and − on GND. The expected values hold for this polarity only; with the leads reversed, diodes in the ICs conduct and a few hundred ohms is normal, so a reversed reading is not used [C]. Readings on rails with 10 µF capacitors rise while the meter charges them: read after the value settles.

Table: Stage 0 unpowered checks {#tab-s0}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 0.1 | Look at U301 (PCM1690, HTSSOP-48, 0.5 mm pitch) under 10× magnification or more: all 48 pins and the exposed pad edge. JLCPCB may have opened the solder mask between the pins (mask dam 0.092 mm, below its 0.10 mm minimum) | 0 bridges, 0 lifted pins | U301 | [D, AOUT-TST row 0; AOUT-INS; AOUT-DEC] |
| 0.2 | Look at all 0402 parts with a via in one pad: the 13 with the via fully in the pad (C401, C501, C601, C801, C901, C1101, C105, C1301, R101, R511, R512, R712, R1005) and the 15 with a via partly in one pad (C202, C206, C211, C214, C219, C302, C303, C306, C309, R207, R210, R214, R215, R216, R219): 28 parts. The hardware inspector's order-gate count agrees (27 plane-net parts plus R101 = 28); the earlier count of 29 was made before C1001 and R411 were moved [D, AOUT-INS] | 0 tombstones; both ends soldered | assembly drawing | [D, AOUT-TST row 0; AOUT-LAY; AOUT-DEC; AOUT-INS]; list as in INC-AOUT-BG and INC-AOUT-AR |
| 0.3 | Polarity and pin 1 against the assembly drawing: C203 and C220 (tantalum, + band toward the right), C1204 and C1205 (black band = −; pad 1 = + on the left), D203 and D204 (cathode band on pad 1, 12V_A), the 18 BAV99 and 10 MMBT3904 and Q202, LED1301 and LED1302, the 18 photorelay (K401–K1102 pin 1 down, K1201 and K1202 pin 1 right), the SOIC and TSSOP ICs, U203 (WSON-6) | every part as drawn; 0 fail | assembly drawing; `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` | [D, AOUT-ORD pin-1 table; AOUT-REV item A11] |
| 0.4 | 5V_SLOT to GND | ≈ 2.2 kΩ (bleeder R201) in parallel with the loads; not below 1 kΩ, not open | TP1501 | [D, AOUT-TST row 1] |
| 0.5 | 3V3 to GND | ≈ 6.8 kΩ (bleeder R202) or a little lower; not below 1 kΩ, not open | C307 pin 1 | [D, AOUT-TST row 1] |
| 0.6 | 12V_SLOT and 12V_A to GND (one node through FB201: both read the same) | not below 1 kΩ. Expected about 59 kΩ from the three dividers R208 + R209, R215 + R216 and R218 + R219, or lower through the IC supply pins [C, AOUT-NET; E]; record | C205 pin 1; C207 pin 1 | [D, AOUT-TST row 1] |
| 0.7 | VCC_A to GND | not below 1 kΩ; expected about 51 kΩ (R206 + R207) or lower through U301 [C, AOUT-NET]; record | TP1505 | [D, AOUT-TST row 1] |
| 0.8 (new) | VMID, 12V_PRE, 12V_LED, 3V3_SLOT to GND | not below 1 kΩ; record. 3V3_SLOT has no bleeder (only U101, U102, R101 and their capacitors), so it may read very high or open; this passes [C, AOUT-NET] | TP1506; C209 pin 1; TP1507; C101 pin 1 | rule of phase A [D, AOUT-TST]; expected [C, AOUT-NET] |
| 0.9 | J101 pin map against slot standard v0.8: continuity from the pin to the net | pins 1 and 17 → 3V3_SLOT; 2 and 4 → 5V_SLOT; 3, 5 → slot SDA, SCL (U102 pins 3, 2); 15 → 12V_SLOT; 16 → INT_N (U103 pin 4); 27, 28 → ID SDA, SCL (U101 pins 3, 1); 31, 32, 33 → TDM BCLK, WS, data (R106, R107, R108 pin 1); 6, 9, 14, 20, 25, 30, 34, 39 → GND; all others open | J101 pins (from the bottom side) | [D, AOUT-TST row 2; AOUT-NET] |

### Stage 1: 5 V alone {#sec-tp-s1}

SB1 gives 3V3_SLOT first, then 5 V from PS1 with a 0.30 A limit. 12 V is off: on the motherboard the slot's 12 V jumper is open; on the bench PS2 is off [D, AOUT-TST row 3]. With 12 V off, VCC_A and the op amps are not powered; only the logic side runs.

Table: Stage 1, 5 V alone {#tab-s1}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 1.1 (new) | 3V3_SLOT current from the slot | ≤ 5 mA | SB1 meter; C101 pin 1 | [D, slot standard v0.8.1 §5.3] |
| 1.2 | 5 V current: in-rush at switch-on with the slot ramp (Hub slot, or a bench ramp of 10–18 ms; see the rules), then steady | in-rush ≤ 0.24 A peak (predicted 0.232 A [C]); steady about 0.07 A (predicted 0.067 A busy [C]). A hard switch-on: record only | in-rush: SC1 with a DC current probe on the 5 V lead; or a 0.5 Ω shunt in the 5 V return (GND) lead, read single-ended with the probe ground at the card-GND end, PS1 floating and every other earthed instrument (HOST, AA1) unplugged while reading, since they would bypass the shunt; never a two-probe high-side reading (its common-mode error swamps the signal). Steady: DMM1 in the 5 V lead | limit [D, AOUT-FW ID record 240 mA]; predicted [C, AOUT-CALC; INC-AOUT-AR]; [AOUT-TST row 3] |
| 1.3 | 3V3 rail | 3.23–3.37 V [T]; the regulator's own window is 3.201–3.399 V over load and temperature [D] | C307 pin 1 | [T, AOUT-TST row 3]; [D, AMS1117 data sheet] |
| 1.4 (new) | 3V3 with no clocks and the DAC in reset (light load) | ≤ 3.6 V, the DAC's VDD maximum; record the value | C307 pin 1 | [D, TI PCM1690 SBAS448B §6.3]; risk [D, AOUT-REV finding C4] |
| 1.5 | P1.1 (12V_SENSE) with 12 V off | P1.1 reads 0 (12 V missing); 12V_SENSE below 0.99 V | R219 pin 1; expander input register | [D, AOUT-TST rows 5, 18; AOUT-FW] |
| 1.6 | Muted default: expander not yet written | all CHn_ON and HP_ON low (pull-downs); MUTE_ALL_N ≤ 0.99 V (predicted 0.42 V) | Rb20 pin 1; R1214 pin 1; R211 pin 1 | [C, AOUT-CALC DR12; AOUT-TST row 19] |

### Stage 2: ID memory and I²C {#sec-tp-id}

The ID memory U101 sits on the separate ID bus (J101 pins 27 and 28), powered from 3V3_SLOT. The expander U1301 and the DAC U301 sit on the card-side bus behind the I²C buffer U102 (J101 pins 3 and 5), which the Hub runs at 100 kHz at most [D, AOUT-NET; AOUT-FW].

Table: ID memory and I²C bus {#tab-s2}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 2.1 (new) | Scan the ID bus | 0x50 (memory) and 0x58 (serial number) answer, nothing else | SB1 ID bus | [D, Microchip AT24CS02 DS20006330A, device addressing; AOUT-NET] |
| 2.2 (new) | Read the 128-bit serial at device 0x58, word address 0x80; read the record area at 0x50 | serial reads; a new memory reads 0xFF before the record is written | SB1 ID bus | [D, Microchip AT24CS02 DS20006330A] |
| 2.3 | Scan the card bus at 100 kHz | 0x24 (expander) answers; 0x4E (DAC) answers; no other address (no 0x4F on v1.0.0-rc.1). If 0x4E does not answer with no clocks, repeat after 4.1: the DAC's internal reset waits for SCKI (OPEN whether its control port answers before that) | TP1512, TP1513 | [D, AOUT-TST row 4; AOUT-FW]; reset [D, TI SBAS448B §7.3.5] |
| 2.4 | Write the expander in the firmware order: output registers 0x02 = 0x00 and 0x03 = 0x00 first, then configuration 0x06 = 0x00 and 0x07 = 0xE2; read back | read-back 0x00 and 0xE2; P1.0, P1.2, P1.3, P1.4 and P0.0–P0.7 are outputs, all low; no output unmutes | HOST; Rb20 pin 1, R211 pin 1 | [D, AOUT-FW start sequence step 2] |
| 2.5 (new) | Read the expander input port 1 | P1.1 = 0 (12 V off); the joined spare pins P1.5 and P1.6 and P1.7 read 0 (pull-downs); they stay inputs | HOST | [D, AOUT-FW] |
| 2.6 (new) | Write-protect check with a test payload: save the record area; hold a temporary short across the two R102 pads (a 2-pin spring probe or tweezers; no soldering) while the Hub's `id write <slot>` command (or HOST) writes a test payload, under 1 s with CRC and read-back; release the short and try one more write; then restore the saved content the same way. The final record is written the same way, once per card, only when its OPEN fields (@tab-diffs) are settled | test payload read back as written; the write with the short released is refused (R101 holds WP high); saved content restored and read back | ID bus; R102 pads | [D, AOUT-DEC ruling P7; AOUT-FW ID record; AOUT-NET] |

> [!NOTE] **ID record values.** The firmware brief gives TDM formats 0x0004 (8 × 32 at 12.288 MHz on bus C), 5 V peak/busy 240/80 mA, 12 V peak/busy 380/250 mA, auxiliary 5 V 0/0, I²C addresses 4E 24 00 00 00 00 00 00, and flag bit 3 = 1 (slot I²C 100 kHz at most) [D, AOUT-FW]. Other fields of the record (card type, hardware version, pin mask, text) are still OPEN, which is why 2.6 uses a test payload. If a card reaches the Hub with a blank record, a bench-only service command, run only by the project lead and logged, lets it act as an Audio OUT Card v1.0.0-rc.1 in its slot until the write is done [D, AOUT-DEC ruling P7]. After stage 11, the measured currents may replace the predicted ones if the design team agrees (@sec-tp-data).

## Bring-up: 12 V, clocks and mute {#sec-tp-stages-b}

### Stage 3: 12 V and the analogue rails {#sec-tp-s3}

5 V on and the expander written as in 2.4 (all muted). PS2 at 12.0 V with a 0.30 A limit; ramp it from 0 V to 12.0 V over a few seconds for the first power-up. VMID needs about 15 s to settle (time constant 2.2 s) [C, AOUT-CALC DR7].

Table: Stage 3, 12 V and analogue rails {#tab-s3}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 3.1 | 12 V current: muted, no clocks; then busy with clocks and tones at 10 kΩ (after stage 5). Start-up surge: only in a Hub slot, or with a 10–18 ms bench ramp and PS2 at 0.45 A | muted ≤ 0.25 A (worst about 0.22 A with maximum op-amp and DAC currents [C]); busy record, predicted about 0.21 A [C]. Surge: muted current plus the surge ≤ 0.38 A, the declared peak (predicted surge 75–90 mA [C], so up to about 0.31 A, which is why the first slow power-up keeps the 0.30 A limit and the surge row uses 0.45 A). The 600 Ω peak is 6.10 | DMM1 in the 12 V lead; the surge with SC1 and a current probe or a return-lead shunt, as in 1.2 | muted limit [D, AOUT-FW ID record 250 mA busy]; surge limit [D, AOUT-FW 380 mA]; predictions [C, INC-AOUT-AR]; [AOUT-TST row 6] |
| 3.2 (new) | 12V_A | PS2 voltage minus the FB201 drop; record | C207 pin 1 | [D, AOUT-NET] |
| 3.3 | VCC_A | 4.92–5.23 V (worst case of the TPS7A4901 reference with 1 % resistors) | TP1505 | [C, AOUT-CALC DR4; AOUT-TST row 7] |
| 3.4 | VMID, 15 s or more after 12 V came up | half of 12V_A ± 0.2 V (6.0 ± 0.2 V at 12.0 V) | TP1506; 12V_A at C207 pin 1 | [C, AOUT-TST row 7] |
| 3.5 | 12V_PRE | ≥ 7.7 V (worst case at 11.4 V input; at 12.0 V it reads higher) | C209 pin 1 | [C, AOUT-CALC; AOUT-TST row 7] |
| 3.6 | Review B1 case, expander unconfigured: switch 12 V off, power-cycle 5 V (clocks stopped), do not write the expander, then switch 12 V on again | MUTE_ALL_N ≤ 0.99 V; SUP_OK low; 12V_LED off: TP1507 below 0.5 V to GND [E]; all outputs muted | R211 pin 1; TP1508; TP1507 (DMM1 to GND) | [C, AOUT-CALC DR12; AOUT-TST row 19] |
| 3.7 | Supervisor threshold: first configure the expander as in 2.4 (after 3.6 its pins are still inputs); then write MUTE_ALL_N = 1 (all CHn_ON = 0); SUP_OK goes high and 12V_LED comes on; ramp 12 V slowly down, then up | 12V_LED switches off (and SUP_OK goes low) between 9.8 and 10.6 V falling; on again at ≤ 10.92 V rising (3 % hysteresis at most) | TP1507, TP1508; 12V_A at C207 pin 1 (DMM1 to GND) | [C, AOUT-CALC DR5; AOUT-TST row 8]; rising [C, AOUT-REV] |
| 3.8 (new) | Supervisor delay: with 12 V on, step MUTE_ALL_N from 0 to 1 | SUP_OK rises 12–28 ms after MUTE_ALL_N (CT open, 20 ms typical) | SC1: CH1 on R211 pin 1, CH2 on TP1508, both grounds to GND (TP1514) | [D, TI TPS3808 SBVS050N §6.6; AOUT-NET] |
| 3.9 | P1.1 (12V_SENSE) with 12 V on, muted and unmuted; and with the 12 V jumper open | P1.1 = 1 with 12 V on (12V_SENSE ≈ 2.98 V at 12.0 V [C]; ≥ 2.44 V at 10 V), independent of MUTE_ALL_N; 0 with 12 V off | R219 pin 1; expander input register | [C, AOUT-CALC DR11; AOUT-TST row 18] |
| 3.10 (new) | Photorelay LED current. **Run in phase D, after 4.4 and 5.1–5.3** (clocks running, DAC set up with soft mute on, digital silence): MUTE_ALL_N = 1 first, then CHn_ON = 1 one channel at a time after the 16 s wait, then HP_ON = 1 after 20 s | 5.3–6.6 mA per string, read as 7.9–9.9 V across the 1.5 kΩ resistor | across R415 … R1115; across R1213 (DMM1, floating; never a scope ground clip) | [C, AOUT-CALC DR6; INC-AOUT-AR]; [D, Toshiba TLP172AM IFT ≤ 3 mA]; [D, AOUT-DEC ruling P1] |

### Stage 4: TDM clocks and the converter {#sec-tp-tdm}

The Hub (or TDM1) starts bus C: BCLK 12.288 MHz, WS 48 kHz, 8 slots of 32 bits with 24-bit data. On v1.0.0-rc.1 the bit clock is also the DAC's system clock (SCKI = BCK through R304), which works only in software control, single rate [D, AOUT-DSR; AOUT-FW]. The set-up follows the firmware brief step 3 as corrected by the design team's ruling: register 0x40 = 0xED (MRST = 1, SRST = 1, AMUTE[3:0] = 1011, SRDA = 01 single rate), register 0x41 = 0x80 + FMTDA (PSMDA = 1, with FMTDA the 24-bit TDM format that matches the Hub: left-justified TDM or I²S TDM), DAC soft mute on, then a resync, and a wait of at least 3846 SCKI cycles (313 µs) [D, AOUT-DEC PCM1690 ruling; AOUT-FW; TI SBAS448B §7.5]. AMUTE = 1011 leaves the zero detect off, so digital silence does not mute the outputs. PSMDA = 1 makes the output power-down control (OPEDA, register 0x42 bits 7:4) go to VCOM instead of AGND, so it does not thump through the DC block; the firmware uses OPEDA = 1111 as a fast mute on a slot power warning when soft mute (about 21 ms) has too little time [D, AOUT-DEC]. The motherboard's TDM C source is the ESP32-P4 I²S controller; the firmware takes BCLK from an even divider of MCLK, so the duty cycle should be 50 % nominal and about 47.5–52.5 % with buffer and track asymmetry [E, AOUT-DEC ruling P6]. The motherboard guarantees 40–60 % by firmware rule; 4.3 verifies it at the card.

Table: Stage 4, TDM clocks and converter set-up {#tab-s4}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 4.1 (new) | Clock frequencies at the DAC | BCK 12.288 MHz; LRCK 48 kHz = BCK / 256; DIN toggles | SC1: CH1 on TP1509, CH2 on TP1510 (then TP1511); short ground springs on both probes to C307 pin 2 (GND, 4.6–7.3 mm away) | [D, AOUT-FW] |
| 4.2 (new) | Clock levels and edges at the DAC | high ≥ 2.0 V, low ≤ 0.8 V; overshoot ≤ 3V3 + 0.3 V and undershoot ≥ −0.3 V (BCK, LRCK, DIN absolute maximum) | SC1 as in 4.1 | [D, TI SBAS448B §6.1, §6.5] |
| 4.3 (new) | Bit-clock timing; BCK is also SCKI | period ≥ 40 ns (81.4 ns at 12.288 MHz); **duty cycle 40–60 %: high and low each 32.6–48.8 ns** (expected about 47.5–52.5 % [E]); LRCK and DIN set-up and hold ≥ 10 ns to the rising BCK edge | SC1: CH1 on TP1509, CH2 on TP1510 (then TP1511), ground springs to C307 pin 2 | [D, TI SBAS448B §6.8 (SCKI duty cycle), §6.10 (TDM timing)]; [D, AOUT-DEC ruling P6] |
| 4.4 | Write the set-up registers; read back 0x40 and 0x41 | read-back 0x40 = 0xED; 0x41 = 0x80 + FMTDA of the chosen TDM format | HOST | [D, AOUT-TST row 9; AOUT-DEC PCM1690 ruling] |
| 4.5 | DAC out of reset; a tone in each of the 8 slots (different frequencies), outputs unmuted as in stage 5. **Run after 5.1–5.3 have passed** | tone n appears only at output n, for all 8 (dual rate would lose outputs 5–8) | AA1 at each XLR | [D, AOUT-TST row 9 (test T7); AOUT-DSR] |
| 4.6 (new) | VCOM of the DAC | about 2.52 V (0.5 × VCC_A at 5.04 V); record | U301 pin 26 | [D, TI SBAS448B §7.3.2]; [C, INC-AOUT-AR] |
| 4.7 (new) | Silence does not mute (zero detect off). Run after 5.3: one channel unmuted; send digital silence for 5 s, then a 1 kHz tone burst at −20 dBFS | the burst appears at full level from its first cycles, with no fade-in or delay of the kind an automatic zero-mute would give | SC1: CH1 on XLR pin 2, CH2 on XLR pin 3, grounds to XLR pin 1 (harness XL1); AA1 | [D, AOUT-DEC PCM1690 ruling (AMUTE = 1011)] |
| 4.8 (new) | Fast mute to VCOM. Run after 4.7: channel unmuted, digital silence; write OPEDA = 1111 (register 0x42 bits 7:4), wait 1 s, write OPEDA = 0000 | step at the XLR ≤ 50 mV peak, differential and on each leg [T]; predicted near 0 V, because the outputs already sit at VCOM in silence and PSMDA = 1 keeps them there [C] | SC1 as in 4.7 | [D, AOUT-DEC PCM1690 ruling]; limit [T, this plan, as 5.3] |

### Stage 5: mute and unmute {#sec-tp-mute}

The firmware order is [D, AOUT-FW]:

1. After any reset all expander pins are inputs and the pull-downs keep every output muted.
2. Write the output registers, then the configuration (2.4); read P1.1; if it is 0, report “12 V missing” and stop.
3. Start the clocks and set up the DAC (stage 4), with DAC soft mute on.
4. Wait until at least 16 s after the card's 12 V came up before any CHn_ON; HP_ON only at least 20 s after 12V_A came up, and the 20 s timer restarts after any 12 V dip.
5. Unmute: MUTE_ALL_N = 1, then CHn_ON = 1 for the channels in use (HP_ON = 1 for the headphones), then DAC soft mute off.
6. Mute: DAC soft mute on, then CHn_ON = 0 and HP_ON = 0, then (optional) MUTE_ALL_N = 0.

The DAC's analogue mute pin is tied high on v1.0.0-rc.1, so mute inside the DAC is by I²C only [D, AOUT-FW]. A muted output is not silent at high frequencies: the photorelay has about 20 pF across its open switch, which leaks into node X [D, AOUT-DSR; AOUT-REV finding C1]. Steps 5.5 and 5.6 therefore measure the mute alone and the full firmware mute separately. Loads 10 kΩ balanced unless the row says otherwise.

Table: Stage 5, mute and unmute {#tab-s5}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 5.1 | Power-up bump while muted: card muted; 12 V off for at least 15 s (VMID discharged; the DAC set-up and the firmware timers start again), then 12 V on with the slot ramp or the bench ramp; record which | ≤ 0.45 V peak on each leg at the XLR, subsonic. Predicted 0.28 V nominal, 0.32–0.41 V with the VMID capacitors at their low tolerance and DC bias [C]; a reading above 0.41 V is referred to the design team | SC1 (DC): CH1 on XLR pin 2, CH2 on XLR pin 3, grounds to XLR pin 1 (harness XL1) | [C, INC-AOUT-AR; AOUT-CALC DR7]; [AOUT-TST row 12]; limit [T, this plan, worst case plus 10 %] |
| 5.2 (new) | Node X while muted, 15 s after 12 V | equal to VMID within 0.1 V [E]; record | Rb11 pin 1, Rb12 pin 1 against TP1506 (DMM1, floating; never a scope ground clip) | [D, AOUT-NET] |
| 5.3 | Unmute with the firmware order at 16 s, one channel at a time, digital silence | step ≤ 50 mV peak on each leg and differential (CH1 − CH2) [T]; predicted below 10 mV [C]; AA1 captures the event (peak level, 20 Hz–20 kHz) for the record. A listening check is optional and does not decide the pass | SC1 as in 5.1; AA1 | [D, AOUT-TST row 12; AOUT-FW]; prediction [C, INC-AOUT-AR]; limit [T, this plan] |
| 5.4 | Mute with the firmware order while a 1 kHz tone at 0 dBFS plays | the tone fades with the DAC soft mute (about 21 ms) before the switch opens; after the fade, step ≤ 50 mV peak on each leg and differential [T]; AA1 capture recorded | SC1 as in 5.1; AA1 | [D, AOUT-TST row 12; AOUT-FW; AOUT-DEC PCM1690 ruling]; limit [T, this plan] |
| 5.5 | Mute switch alone: 1 kHz, 10 kHz and 20 kHz at 0 dBFS playing, DAC soft mute off, CHn_ON = 0 with MUTE_ALL_N = 1 | at 1 kHz ≥ 60 dB below the unmuted level (predicted about 66 dB [C]); 10 kHz and 20 kHz record (predicted about 46 dB and 40 dB [C]) | AA1 at the XLR | [C, AOUT-REV finding C1, COFF 20 pF typical; AOUT-TST row 5] |
| 5.6 | Full firmware mute (DAC soft mute on and CHn_ON = 0), same tone sent | ≥ 80 dB below the unmuted level at 1 kHz | AA1 at the XLR | [T, AOUT-TST row 5] |
| 5.7 (new) | MUTE_ALL_N = 0 with CHn_ON = 1 and a tone playing | all outputs mute (as 5.5); SUP_OK low; 12V_LED off | AA1; TP1508; TP1507 (DMM1 to GND) | [D, AOUT-FW; AOUT-NET] |
| 5.8 (new) | Switch times: CHn_ON 0 → 1 and 1 → 0 with a 10 kHz tone at 0 dBFS (DAC soft mute off) | from the CHn_ON edge to 90 % of the final output envelope: on ≤ 2.5 ms, off ≤ 1 ms, drive path included [T]; the photorelay alone is 2 ms on, 0.5 ms off at most [D] | SC1: CH1 on Rb20 pin 1, CH2 on XLR pin 2, grounds to GND (TP1514 and XLR pin 1) | [D, Toshiba TLP172AM §13 at IF = 5 mA]; limit [T, this plan] |
| 5.9 (new) | The off-isolation stays per channel: one channel muted, the other seven playing 0 dBFS 1 kHz | muted channel as 5.5 or better; record | AA1 | [C, AOUT-REV finding C1] |

> [!NOTE] **Tests 5.5 and 5.6.** The bench test plan asks for a muted output at least 80 dB below the unmuted level [AOUT-TST row 5]. The photorelay alone cannot do that at high frequencies: its typical 20 pF across the open switch, against node X with 100 kΩ ∥ 22 kΩ ∥ the 5 kΩ per leg of a 10 kΩ balanced load, gives about −66 dB at 1 kHz, −60 dB at 2 kHz and −40 dB at 20 kHz [C, AOUT-REV finding C1]; the datasheet gives no maximum for this capacitance [D, AOUT-DSR]. The firmware therefore mutes the DAC first (soft mute), and this plan applies the 80 dB to the full firmware mute (5.6). For the mute switch alone (5.5), the plan sets ≥ 60 dB at 1 kHz, which a card with up to about twice the typical capacitance still meets [C]. A true hardware safety mute at 20 kHz would need a shunt switch at node X (next-version option) [D, AOUT-REV finding C1].

## Audio performance per channel {#sec-tp-audio}

Stage 6. All eight channels, one at a time; 1 kHz; balanced 10 kΩ load; unmuted by the firmware order; TDM 8 × 32; levels read at the XLR, pin 2 against pin 3, unless the row says otherwise. The design target is 0 dBFS = +15 dBu [D, AOUT-REQ]. Steps 6.5, 6.7, 6.8 and 6.9 have no limit in the design files; this plan sets targets [T] from the converter's datasheet and the layout rule, to be confirmed by the design team (OPEN, @sec-tp-diffs).

Table: Stage 6, audio performance {#tab-audio}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 6.1 | Level: 1 kHz at 0 dBFS, balanced into 10 kΩ | **+14.33 to +16.26 dBu** (design window with the converter's gain error); all channels within 0.7 dB of each other (converter mismatch ±6 % at most, about 0.5 dB, plus R2/R1 ±2 %). Predicted +15.24 dBu nominal; +14.87 to +15.75 dBu without the converter's gain error. Record which window the card is in | XLR pins 2–3 (AA1) | [C, INC-AOUT-AR; D, TI SBAS448B §6.6]; [AOUT-TST row 10] |
| 6.2 (new) | Level into 600 Ω balanced | record; predicted about +13.5 dBu (build-out 22 + 47 Ω and up to 2 Ω photorelay per leg, −1.87 dB from the unloaded level) | XLR pins 2–3 (AA1) | [C, INC-AOUT-AR; AOUT-REV item A5] |
| 6.3 (new) | Polarity and leg balance: a positive-going test signal; hot and cold each against pin 1 | pin 2 goes positive for a positive sample; hot and cold levels within 0.3 dB of each other [T] | SC1: CH1 on XLR pin 2, CH2 on XLR pin 3, grounds to XLR pin 1 (XL1); AA1 | polarity [C, AOUT-REV]; balance [T, this plan] |
| 6.4 | Frequency response 20 Hz–20 kHz into 10 kΩ, relative to 1 kHz | −0.5 to +0.1 dB (predicted −0.24 dB at 20 Hz with the worst-case corner; −0.16 dB at 20 kHz: −0.12 dB from the output filter and −0.04 dB from the converter) | AA1 | [C, AOUT-TST row 11; INC-AOUT-AR: LF −3 dB 4.1 Hz nominal, 4.8 Hz worst; filter f0 51 kHz]; [D, TI SBAS448B §6.6] |
| 6.4b (new) | Frequency response into 600 Ω | record; LF −3 dB predicted about 46 Hz nominal, 54 Hz worst case (−10 % capacitance and DC bias) | AA1 | [C, INC-AOUT-AR] |
| 6.5 (new) | THD+N at 1 kHz, −1 dBFS and 0 dBFS, 20 Hz–20 kHz bandwidth, 10 kΩ | ≤ −85 dB [T]; the converter alone is −94 dB typical, −88 dB maximum at 0 dBFS [D]. A result much worse than the datasheet is referred to the design team (DC sink into the DAC outputs, review finding C6) | AA1 | target [T, this plan, from TI SBAS448B §6.6]; risk [D, AOUT-REV finding C6] |
| 6.6 (new) | THD at 20 Hz and 50 Hz into 600 Ω, 0 dBFS | record (class-2 DC block, review finding C11) | AA1 | [D, AOUT-REV finding C11] |
| 6.7 (new) | Noise: digital silence, unmuted, A-weighted and 20 Hz–20 kHz unweighted | ≤ −88 dBu A-weighted [T]; predicted about −93.9 dBu typical [E] and −89.6 dBu in the worst case (the converter's 106 dB minimum dynamic range plus the output stages' own noise) [E]; unweighted record | AA1 | target [T, this plan]; predictions [E, INC-AOUT-AR]; [D, TI SBAS448B §6.6] |
| 6.8 (new) | Crosstalk: one channel at 0 dBFS, 1 kHz and 10 kHz; read the other seven (digital silence, unmuted). Check every pair on a common header (1–2, 3–4, 5–6, 7–8) and the neighbours on the board | ≤ −80 dB at 1 kHz and 10 kHz [T]; the converter alone gives ≥ 103 dB [D] | AA1 | target [T, from the layout rule −80 dB at 10 kHz, AOUT-LAY]; [D, TI SBAS448B §6.6] |
| 6.9 (new) | DC offset: digital silence, unmuted, 60 s after unmute | each XLR pin to pin 1: within ±20 mV [T] (only capacitor leakage flows through the 22 kΩ to GND [C]); op-amp outputs CHn_HOT and CHn_COLD against VMID: record (the DAC's bipolar zero error, ±1 % of full scale typical, gives about ±64 mV [C]) | XLR pins 2, 3 to XLR pin 1 (DMM1); Rb09 pin 1, Rb10 pin 1 against TP1506 (DMM1, floating; never a scope ground clip) | [T, this plan]; [D, TI SBAS448B §6.6] |
| 6.10 | 12 V worst-case current: all eight channels at 0 dBFS, 1 kHz, into 600 Ω (PS2 limit 0.45 A), headphones at 0 dBFS into 32 Ω (bench only: the Hub caps the headphones at −12 dB) | ≤ 0.38 A as an average (DC) reading; predicted about 0.34 A [C] | DMM1 in the 12 V lead, DC current (average, not peak mode) | limit [D, AOUT-FW ID record 380 mA]; predicted [C, INC-AOUT-AR]; [AOUT-TST rows 6, 22; AOUT-REV finding B6] |
| 6.11 | Clock check, engineering card, last: THD+N at 1 kHz, −1 dBFS on channels 1 and 8 with SCKI = BCK (as designed), then with R304 lifted by a rework technician and a clean 12.288 MHz clock into SCKI that is frequency-locked to the same BCK and WS source. Before connecting it, check the clean clock on SC1 (ground to GND): 3.3 V CMOS, high ≥ 2.0 V, overshoot ≤ 3V3 + 0.3 V, undershoot ≥ −0.3 V, duty cycle 40–60 %; it follows the clock rule of @sec-tp-safety (off before 5 V goes, on only after 3V3 is up) | clean clock inside its level and duty limits; THD+N difference ≤ 3 dB, and both within the 6.5 target; if worse, the next board version restores the clock cleaner (CS2100) | AA1; U301 pin 14; SC1 | [D, AOUT-TST row 23]; locking [D, TI SBAS448B §7.3.5, §7.4.3]; levels [D, TI SBAS448B §6.1, §6.5, §6.8] |

> [!NOTE] **Test 6.1.** The pass window +14.33 to +16.26 dBu is the design window into 10 kΩ including the converter's gain error (±6 % of full scale at most, about ±0.5 dB) [C, INC-AOUT-AR; D, TI SBAS448B §6.6]. The bench test plan's older window, +14.9 to +15.7 dBu with channels within 0.3 dB [AOUT-TST row 10], left the gain error out, so a good card could fail it. A card inside +14.87 to +15.75 dBu is as the design expects without the converter's error; a card outside that but inside the pass window is not a build fault: record it for the test report.

> [!NOTE] **Test 6.11.** The DAC needs a fixed frequency ratio between SCKI and BCK/LRCK; if the clocks drift against each other, its internal reset is held and the outputs stay silent [D, TI SBAS448B §7.3.5, §7.4.3]. A free-running lab generator therefore cannot be used: the clean clock must come from the same source as the TDM clocks, for example an audio interface or analyser that is the TDM clock source and also gives its 256 × fs clock.

## Phantom power fed back {#sec-tp-phantom}

Stage 7, engineering card. A console or stage box with phantom power on may be patched to an output by mistake. The DC block (2 × 4.7 µF, 100 V) keeps the phantom voltage off the op amps; the 22 kΩ at node Y holds it at about 37 V at 48 V phantom (39.8 V at 52 V) [C, AOUT-CALC]; the 47 Ω surge resistors limit the discharge into the BAV99 clamps when a leg is shorted [D, AOUT-REV finding B2]. Follow the phantom safety rules of @sec-tp-safety: AA1, LD1 and the headphones off the outputs while phantom is on (a floating differential load only), AA1's own phantom off, and the discharge check before AA1 is connected again.

Table: Stage 7, phantom power fed back {#tab-s7}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 7.1 | AA1, LD1 and the headphones disconnected; AA1's own phantom off. 48 V phantom through 6.81 kΩ per leg into each output in turn, 10 min, muted and then unmuted with a 1 kHz tone. Then phantom off, unplug PH1, wait 5 s, check XLR pins 2 and 3 below 1 V to pin 1 (DMM1), connect AA1 and LD1 and repeat 6.1 | no damage; node Y about 37 V at 48 V (≤ 40 V at 52 V); node X stays at VMID (muted) or carries the signal (unmuted); 6.1 passes after phantom off | node Y at Rb13 pin 1, Rb14 pin 1 (DMM1 to GND); node X at Rb11 pin 1, Rb12 pin 1 (DMM1 to GND, or SC1 with its ground at TP1514); AA1 only after the discharge check | [C, AOUT-TST row 13; AOUT-CALC; INC-AOUT-AR] |
| 7.2 | AA1 and LD1 disconnected. Hot leg shorted to XLR pin 1 with phantom applied: momentary short < 1 s, ≥ 2 s between shorts, 20 times in each of three conditions (unpowered card; powered and muted; powered and unmuted), so 60 pulses per 47 Ω resistor; then the same for the cold leg. After each condition: discharge check as in 7.1, AA1 connected, 6.1 re-measured | no BAV99 or resistor damage; before and after: 12V_A to GND resistance (0.6) and node X to GND resistance unchanged; 6.1 passes after each condition | PH1 short switch; DMM1; AA1 between conditions | [D, AOUT-TST row 20]; [C, INC-AOUT-AR; AOUT-CALC DR13: 0.83 A peak per leg, τ 0.44 ms] |
| 7.3 (new) | Card unpowered: TDM off, PS1 and PS2 disconnected from SB1, AA1 and LD1 disconnected. Phantom on **one output first**, with SC1 on C207 pin 1 (ground at TP1514); switch phantom off at once if 12V_A passes 13.2 V. Phantom on all eight outputs only if one output raised 12V_A by less than 2 V | 12V_A never above 13.2 V (abort limit); record its rise and decay for one and for eight outputs; refer a rise above 5 V to the design team. Back-feed through the BAV99 upper diodes is up to about 113–122 mA into a rail with only about 20–40 µF [C/E] | SC1 on C207 pin 1 | [C, AOUT-REV finding C9]; abort limit [T, this plan] |

> [!NOTE] **Pulse rating.** The 1206 47 Ω surge resistors take about 7.4 mJ and about 33 W peak per short [C, INC-AOUT-AR; AOUT-REV item A9]; the maker's pulse curve has not been checked (OPEN). Test 7.2 shows whether they drift: compare the 6.1 level before and after.

## Headphone output {#sec-tp-hp}

Stage 8. The headphone amplifier U1201 (NJM4556A) has a gain of −0.513 (20 kΩ / 39 kΩ, R1202 / R1201 and R1206 / R1205) from the single-ended hot legs of channels 7 and 8, and a 47 Ω build-out per side; 0 dBFS gives about 1.16 Vrms open circuit and about 0.46 Vrms, 6.6 mW, into 32 Ω [C, AOUT-DEC; INC-AOUT-AR]. Each coupling capacitor (C1204 left, C1205 right, 220 µF) is pre-charged to VMID through 10 kΩ + 10 kΩ in series: R1211 (amplifier side to VMID) and R1204 (jack side to GND) on the left, R1212 and R1208 on the right; time constant 20 kΩ × 220 µF = 4.4 s [C, AOUT-DEC; AOUT-NET]. **Firmware cap.** The Hub limits the headphone output to −12 dB digital at most (converter attenuation 0xE7 on channels 7 and 8), on top of the user maximum, until the temperature of U1201 is measured: U1201 is close to its 300 mW package rating at full scale (calculated 277 mW) [D, AOUT-DEC ruling P2]. The 0 dBFS rows of this stage and of stage 10 are bench rows: HOST sets the attenuation to 0 dB, and the thermal result of 10.4 (bench row 22) is the basis for the ruling whether the cap can be raised. 32 Ω load on each side, never a person's ears.

Table: Stage 8, headphone output {#tab-hp}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 8.1 | 1 kHz at 0 dBFS on channels 7 and 8 (attenuation 0 dB, bench only), HP_ON = 1, into 32 Ω | 0.46 Vrms ± 10 % per side; no clipping; open-circuit record (predicted 1.16 Vrms) | J1201 pin 1 (left), pin 2 (right) to pin 3 (AA1) | [C, AOUT-TST row 15; AOUT-DEC; INC-AOUT-AR] |
| 8.2 | HP_ON = 0 with the tone playing | muted: ≥ 80 dB below the 8.1 level [T]; predicted about 100 dB [C] | J1201 | [D, AOUT-TST row 15]; target [T, this plan] |
| 8.3 | Unmute step: HP_ON = 1 at 20 s after 12V_A came up, digital silence | < 0.1 V peak across 32 Ω (predicted about 0.03 V; the review gave 0.03–0.08 V) | SC1: CH1 on J1201 pin 1, CH2 on pin 2, grounds to J1201 pin 3 (GND) | [D, AOUT-TST row 24; AOUT-DEC]; prediction [C, INC-AOUT-AR] |
| 8.4 (new) | Frequency response 20 Hz–20 kHz into 32 Ω | record; LF −3 dB about 9 Hz (220 µF into 79 Ω) [C] | AA1 at J1201 | [C, this plan] |
| 8.5 (new) | Noise and low-frequency crosstalk: headphones at digital silence while the line channels play 0 dBFS at 20–100 Hz, one channel then all | record; predicted about −47 dB for one channel at 20–100 Hz [E] (VMID shared, review item A3; next-version fix) | AA1 at J1201 | [E, AOUT-REV item A3] |
| 8.6 | Power-off transient: 12 V switched off while the headphones are unmuted and silent | ≤ 0.3 V peak across 32 Ω; record the waveform (clamp path to 12V_A, review item A2) | SC1 as in 8.3 | [D, AOUT-TST rows 21, 24; AOUT-REV item A2] |
| 8.7 (new) | Firmware default volume | the Hub's default is −12 dB (digital): about 0.12 Vrms into 32 Ω at a 0 dBFS source [C]; the user maximum is settable and never above the −12 dB cap, which is the same level: the user can only turn the volume down from the start level | J1201 (AA1) | [D, AOUT-FW; AOUT-DEC ruling P2] |

## Fault cases {#sec-tp-faults}

Stage 9. Loads 10 kΩ, headphones 32 Ω, a 1 kHz tone on all channels at the level the row gives (0 dBFS where it gives none). The slot standard does not describe live insertion of a card: the Hub switches a slot on after it has found the card and read its ID [D, slot standard v0.8.1 §5.5, §6.6]. In a running Hub, 3V3_SLOT and the ID bus are on even when a slot's 5 V and 12 V are off, so this plan treats every insertion into a running Hub as live insertion: not allowed, and this plan has no step for it (9.8 inserts with the Hub off). Whether the Hub ever allows live insertion is OPEN. On a slot power warning the Hub soft-mutes the card before the hardware mute trips (firmware rule) [D, AOUT-DEC ruling P4]; a bench supply switched off gives no warning, so 9.1 and 9.2 test the hardware mute alone.

Table: Stage 9, fault cases {#tab-faults}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 9.1 | 12 V removed while playing (PS2 output switched off): first with all channels at −6 dBFS, then at 0 dBFS | at −6 dBFS: no clipping before the mute, and after the mute ≤ 0.3 V peak **differential** (pin 2 − pin 3) at each XLR; common mode on each leg recorded against the prediction (about −1.1 V per leg, time constant 1.15 s [C]); headphones ≤ 0.3 V peak across 32 Ω. At 0 dBFS: record only; a short clipped burst before the mute is an expected finding, because the op amps run out of swing at about 9.8 V (10 kΩ) inside the 9.80–10.60 V trip window [C] | SC1: CH1 on XLR pin 2, CH2 on XLR pin 3, grounds to XLR pin 1 (XL1), read as CH1 − CH2 and each channel alone; then SC1 as in 8.3 at J1201 | [D, AOUT-TST rows 14, 21]; [C, INC-AOUT-AR; AOUT-CALC DR5]; [D, AOUT-DEC ruling P4] |
| 9.2 (new) | 12 V ramped slowly down from 12.0 V to 8 V while playing: first −6 dBFS, then 0 dBFS | the outputs mute at 9.8–10.6 V (3.7). At −6 dBFS: no clipping before the mute (the op amps need only about 8.1 V) [C]. At 0 dBFS: record the level at which clipping starts (predicted about 9.8 V into 10 kΩ) | SC1 as in 9.1; TP1507 (DMM1 to GND) | [C, INC-AOUT-AR: headroom about 1.3 V at 11.4 V; AOUT-CALC DR5] |
| 9.3 (new) | 12 V back after 9.1: the card stays muted until the Hub runs the start sequence again; the 16 s and 20 s timers restart | no output before the firmware go; P1.1 back to 1 | AA1; HOST | [D, AOUT-FW reset detection] |
| 9.4 (new) | Hub slot only (the motherboard's per-slot buffer isolates the TDM bus): slot switched off by the Hub while playing (its switch-off order, with the firmware's soft mute on a power warning) | muted; ≤ 0.3 V peak differential at the XLR, common mode recorded as in 9.1; no back-feed damage | SC1 as in 9.1 | [D, slot standard v0.8.1 §5.5; AOUT-TST row 21; AOUT-DEC ruling P4] |
| 9.5 (new) | 5 V loss: **the one deliberate exception to the power-down order** (5 V goes while 12 V stays on). **Stop the TDM clocks first** (DAC soft mute on, then clocks off; see @sec-tp-safety). Then remove 5 V with 12 V on; switch 5 V back on, then restart the clocks. Second part: clocks stopped, one channel unmuted, ramp 5 V slowly from 5.0 V to 3.0 V and back | 5 V off: all outputs mute (the expander resets) and stay muted when 5 V returns; ≤ 0.3 V peak differential. Slow ramp: record any noise at the unmuted output while 3V3 is below the DAC's 3.0 V minimum (known limitation, review finding C10). With 3V3 off, 12V_SENSE feeds P1.1 through R218 (100 kΩ), about 0.12 mA, inside the expander's ±20 mA clamp rating [C] | SC1 as in 9.1; C307 pin 1 (DMM1 to GND) | [D, AOUT-FW; AOUT-REV finding C10; AOUT-DEC ruling P8]; clamp [C, INC-AOUT-AR; D, TI TCA9535 data sheet] |
| 9.6 (new) | Line output short without phantom, engineering card, at a room of 35 °C or less: hot to XLR pin 1 for 10 s, then hot to cold for 10 s, at 0 dBFS. Read the case of that channel's OPA1612 with TH1 right after each short | no damage; 6.1 passes afterwards; case temperature recorded. Predicted: 48 mA peak per leg [C], against the OPA1612's typical 55 mA short-circuit current (no minimum is published, so the op amp may current-limit) [D]; hot to cold loads both halves of one package: about 0.35 W, junction about 87 °C at a 35 °C room [C]. Not run in the heated box: at 70 °C local air the junction would reach about 122 °C [C] | AA1; TH1 | [C, INC-AOUT-AR]; [D, TI OPA1612 SBOS450C §6.5, typical values] |
| 9.7 (new) | Headphone output short, engineering card: J1201 pin 1 (then pin 2) to pin 3 for 10 s at 0 dBFS (attenuation 0 dB, bench only) | no damage; peak current about 35 mA [C], inside the NJM4556A's ±70 mA [D]; 8.1 passes afterwards; record U1201 case temperature | J1201; TH1 | [C, INC-AOUT-AR]; [D, AOUT-DSR] |
| 9.8 (new) | Insertion with everything off: the whole Hub switched off (3V3_SLOT off too), card inserted, Hub switched on | no damage; the Hub reads the ID; all outputs muted when the slot powers up | Hub log; AA1 | [D, slot standard v0.8.1 §6.6] |
| 9.9 (new) | Clocks stopped while unmuted (the Hub stops bus C) | outputs go to VCOM (AMUTE = 1011 includes the SCKI-halt detect) without a loud tone; record the transient | SC1 as in 9.1 | [D, TI SBAS448B §7.3.5; AOUT-DEC PCM1690 ruling] |

## Thermal soak {#sec-tp-heat}

Stage 10, engineering card. Closed Hub box in a 35 °C room, fan on, 1 hour; all channels at −10 dBFS into 600 Ω (the heavier load), headphones at −10 dBFS into 32 Ω; then 0 dBFS sine on both headphone channels for 10 min (attenuation 0 dB, bench only) [D, AOUT-TST rows 16, 22]. The rule is that every part stays at least 10 °C below its rating [D, AOUT-REQ].

**Two kinds of limit.** (1) **Local air**: parts rated by ambient temperature (PCM1690, TCA9535 and the other logic ICs, −40 to +85 °C) pass when the air beside them stays at or below 75 °C. (2) **Junction or case**: parts with a junction or case rating pass on the estimated junction temperature, Tj = Tcase + P × θ, with the dissipation P and the thermal resistance θ of INC-AOUT-AR. Where the datasheet gives only θJA (OPA1612, TPS7A4901, AMS1117), Tcase + P × θJA overstates Tj, so the check is on the safe side [C]. **Ambient.** The 35 °C room in the closed box is the worst room of the bench plan [D, AOUT-TST row 16]. INC-AOUT-AR's junction estimates assume 70 °C local air at the card [E, AOUT-CALC]; 10.0 measures that local air, and the test report compares each estimate with the reading. Predicted values come from INC-AOUT-AR, never from local air alone.

Table: Stage 10, thermal {#tab-heat}

| Step | Part | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 10.0 (new) | Local air at the card, about 5 mm above the board beside U301, the op-amp column, U202 and U1201, after 1 hour | record; predicted about 70 °C [E]; beside U301 and the logic ICs ≤ 75 °C (limit kind 1) | TH1 thermocouples in air | [E, AOUT-CALC; INC-AOUT-AR]; rule [D, AOUT-REQ] |
| 10.1 | U202 TPS7A4901; U201 AMS1117-3.3 | Tj ≤ 115 °C (125 °C − 10 °C): U202 Tcase + 0.41 W × 63.4 K/W, U201 Tcase + 0.18 W × 90 K/W. Predicted 96 °C and 86 °C at 70 °C local air [C] | case of each | [C, INC-AOUT-AR]; [D, TI SBVS121E; AMS1117 data sheet] |
| 10.2 | U401–U1101, U204 OPA1612 (×9) | Tj ≤ 115 °C (operating range to 125 °C, − 10 °C): Tcase + 0.176 W × 150 K/W, the full-scale 600 Ω dissipation used as an upper bound. Predicted Tj 90–96 °C at 70 °C local air [C/E] | case of each | [C/E, INC-AOUT-AR]; [D, TI SBOS450C §6.4, operating range] |
| 10.3 | U301 PCM1690 | local air ≤ 75 °C (ambient rating −40 to +85 °C, limit kind 1, from 10.0); Tj = Tcase + ψJT × P with ψJT 0.3 K/W (the junction-to-top parameter, used for a top-case reading) recorded, ≤ 140 °C (150 °C − 10 °C). Predicted Tj 95 °C [C] | U301 case; 10.0 | [D, TI SBAS448B §6.1, §6.4]; [C, INC-AOUT-AR] |
| 10.4 | U1201 NJM4556A, including the 10 min at 0 dBFS (bench row 22) | record the case temperature and its rise during the 10 min; no pass limit, because the maker publishes neither a thermal resistance nor a junction limit (OPEN, review finding B5). Estimated Tj 103–114 °C at 0 dBFS and 92–100 °C at the −12 dB firmware cap, at 70 °C local air [E]. The pass limit is OPEN. The −12 dB cap may only be raised after a ruling of the design team on this result | U1201 case | [E, INC-AOUT-AR]; [D, AOUT-DSR; AOUT-TST row 22; AOUT-REV finding B5; AOUT-DEC ruling P2] |
| 10.5 | U1301 TCA9535 and the other logic ICs (U101, U102, U103, U203) | local air ≤ 75 °C beside them (ambient rating 85 °C, limit kind 1); case recorded | 10.0; case of each | [D, TI TCA9535 data sheet; AOUT-TST row 16] |
| 10.6 (new) | C1204, C1205 (rated 105 °C); photorelay (rated −40 to 110 °C); JST XH headers (85 °C); X5R capacitors near U202 (85 °C) | body or case ≤ 95 °C; ≤ 100 °C; ≤ 75 °C; ≤ 75 °C. Predicted C1204/C1205 body about 70 °C [E] | case of each | [D, AOUT-DSR; Toshiba TLP172AM §6]; X5R [D, AOUT-REV item A13]; prediction [E, INC-AOUT-AR] |
| 10.7 (new) | Every other part, by infrared scan; R203–R205 (1206, 134 mW each) | at least 10 °C below its datasheet rating; record | whole card | [D, AOUT-REQ]; [C, AOUT-CALC] |
| 10.8 (new) | X5R capacitors C205 and C208 (rated 85 °C), after the 1 hour at −10 dBFS and before the 10 min at 0 dBFS. **Do this step with the pad and the spring strip fitted** at the front guide, never with the pad alone | body ≤ 75 °C (85 °C − 10 °C). Calculated 71 °C at the usual load [C]. A value over 75 °C means that the card is not pressed well or runs hotter than calculated: stop heavy use and tell the design team | body of C205 and of C208, thermocouple | limit [D, AOUT-REQ]; prediction [C, INC-AOUT-AR]; condition [D, AOUT-DEC] |

> [!NOTE] **12 V near the upper limit.** With the slot 12 V near the 15.7 V over-voltage cut-off (U202 input 12.0–13.2 V after the pre-drop), U202 dissipates about 0.79 W and its junction is estimated at about 120 °C, over the 115 °C rule; at a normal 12.3 V it is 96 °C (10.1). This is a fault state only, accepted in review finding C3 [C, INC-AOUT-AR; AOUT-REV finding C3]. This plan has no step for it on v1.0.0-rc.1.

## Production test, every card (stage 11) {#sec-tp-production}

Every card gets the steps of @tab-prod: the look at U301 (0.1), the rail checks 0.4–0.7, 5 V current and 3V3 (1.2, 1.3), the two bus scans (2.1, 2.3), the muted 12 V current (3.1), the analogue rails (3.3–3.5), the mute check (5.5), the level of every channel (6.1) and the headphone level (8.1) [D, AOUT-TST row 17; this plan]. About 15 minutes per card [E]. Log each card on one line of @tab-log11. INC-AOUT-BG points to this table and does not keep its own limits.

Table: Production test per card {#tab-prod}

| Step | Check | Pass limit | Source |
|---|---|---|---|
| 0.1 | U301 under 10× magnification | 0 bridges | [D, AOUT-TST row 0] |
| 0.4–0.7 | Supply rails to GND, unpowered, meter + on the rail: 5V_SLOT, 3V3, 12V_SLOT, 12V_A, VCC_A | none below 1 kΩ; 5V_SLOT ≈ 2.2 kΩ, 3V3 ≈ 6.8 kΩ | [D, AOUT-TST row 1] |
| 1.2, 1.3 | 5 V current (DMM1, steady); 3V3 at C307 pin 1 | steady about 0.07 A and below the 0.24 A declared peak; 3.23–3.37 V [T] | [C, AOUT-TST row 3]; [D, AOUT-FW]; [T, AOUT-TST row 3] |
| 2.1, 2.3 | Bus scans | ID bus 0x50 and 0x58; card bus 0x24, and 0x4E (read 0x4E after the clocks start, until 2.3 shows whether the DAC answers without them: OPEN) | [D, AOUT-TST row 4; AOUT-FW] |
| 3.1 | 12 V current, muted (PS2 limit 0.30 A) | ≤ 0.25 A | [D, AOUT-FW ID record]; [C, INC-AOUT-AR] |
| 3.3–3.5 | VCC_A; VMID after 15 s; 12V_PRE | 4.92–5.23 V; half of 12V_A ± 0.2 V; ≥ 7.7 V | [C, AOUT-TST row 7; AOUT-CALC DR4] |
| 5.5 | One channel with CHn_ON = 0 and a 1 kHz tone, clocks running | ≥ 60 dB below unmuted | [C, this plan; AOUT-REV finding C1] |
| 6.1 | 1 kHz at 0 dBFS on each channel, balanced into 10 kΩ | +14.33 to +16.26 dBu; all within 0.7 dB | [C, INC-AOUT-AR; D, TI SBAS448B §6.6] |
| 8.1 | Headphones, 0 dBFS (attenuation 0 dB) into 32 Ω | 0.46 Vrms ± 10 % | [C, AOUT-TST row 15; INC-AOUT-AR] |

Store the results with the ID serial read at 0x58 [D, AOUT-TST].

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not. They are run once per design, on at least one card. Each has a fall-back.

Table: Bench gates {#tab-gates}

| Gate | Steps | Pass | Fall-back |
|---|---|---|---|
| G-BUILD | 0.1, 0.2, 0.3 | no bridge at U301, no tombstone | rework by a third party [D, AOUT-DEC]; next board version: U301 mask expansion 0.03 mm [D, AOUT-REV, next-version list] |
| G-CLOCK | 4.1–4.8, 6.11 | single rate, all 8 channels; SCKI duty cycle 40–60 %; silence does not mute; clean-clock difference ≤ 3 dB | The next board version restores the CS2100 clock cleaner [D, AOUT-TST row 23] |
| G-MUTE | 5.5, 5.6, 5.9, 8.2 | as the rows | firmware keeps the DAC soft mute as the first step; next board version shunt switch at node X [D, AOUT-REV finding C1] |
| G-POP | 4.8, 5.1, 5.3, 5.4, 8.3, 8.6, 9.1 | as the rows | longer firmware timers; next board version: VMID capacitor change (review item A7), series resistor before the headphone clamp (item A2) [D, AOUT-REV, next-version list] |
| G-PHANTOM | 7.1, 7.2 | no damage, level unchanged | Next board version: TVS or pulse-rated resistors (review findings C8, item A9) |
| G-POWER | 3.1, 6.10 | muted ≤ 0.25 A; worst case ≤ 0.38 A average at 12 V | the ID record and the motherboard's 12 V budget are revised by the design team [D, AOUT-FW] |
| G-HEAT | stage 10, 9.6, 9.7 | as the rows | design team decision; review finding B5 stays OPEN until 10.4, whose result is also the basis for the ruling on the −12 dB headphone cap [D, AOUT-DEC ruling P2] |
| G-AUDIO | 6.5, 6.7, 6.8, 6.9 | the targets of this plan | design team decision (the targets are not requirements yet) |

## Coverage {#sec-tp-coverage}

Table: What each requirement or risk is tested by {#tab-coverage}

| Requirement or risk | Steps |
|---|---|
| Built as designed: U301 joints, vias in pads, polarity, slot pin map | 0.1–0.3, 0.9 |
| No shorts on the rails | 0.4–0.8 |
| 5 V budget, 3V3_SLOT ≤ 5 mA, 3.3 V rail | 1.1–1.4 |
| ID memory, serial, write protection | 2.1, 2.2, 2.6 |
| Card I²C bus, addresses and expander set-up | 2.3–2.5 |
| Muted after any reset; 12 V present bit | 1.5, 1.6, 3.6, 3.9, 9.3, 9.5 |
| Analogue rails | 3.2–3.5 |
| 12 V supervisor mute and photorelay drive | 3.7, 3.8, 3.10, 5.7 |
| TDM clocks, SCKI duty cycle, single rate, all 8 channels, DAC set-up | 4.1–4.8 |
| Mute and unmute without clicks; mute attenuation | 5.1–5.9 |
| Level +15 dBu, response, THD+N, noise, crosstalk, DC offset | 6.1–6.9, 6.11 |
| 12 V budget 380 mA | 3.1, 6.10 |
| Phantom fed back into an output | 7.1–7.3 |
| Headphone level, mute, pops and noise | 8.1–8.7 |
| Fault cases: 12 V loss, slot off, 5 V loss, shorts, insertion, clock loss | 9.1–9.9 |
| Every part 10 °C below its rating at a 35 °C room | 10.0–10.7 |

Not applicable on v1.0.0-rc.1: EMC pre-scan and ESD at the XLR pins are not part of this plan (OPEN; the review lists ESD at the XLR as a risk, finding C8); there is no radio function.

## Characterisation plan {#sec-tp-charac}

Most rows are pass or fail. A few quantities are measured over a range on card 1, and again on card 2 where marked, because they decide a design question rather than a single card.

Table: Characterisation on the first cards {#tab-charac}

| Quantity | Steps | Conditions | Repeats | What it decides |
|---|---|---|---|---|
| Mute attenuation against frequency | 5.5 | 100 Hz to 20 kHz, 10 kΩ and no load; each channel | 1 sweep per channel, both cards | the next-version shunt switch |
| Power-up bump and unmute steps | 5.1, 5.3, 8.3 | 12 V ramp of the Hub; timers 16 s and 20 s, also 10 s | 3 each, both cards | the firmware timers; the VMID capacitor (review item A7) |
| 12 V current | 3.1, 6.10 | muted, busy, 600 Ω at 0 dBFS | 3 readings, both cards | the ID record values |
| Level and channel match | 6.1 | 11.4, 12.0 and 12.6 V; room and stage 10 | 3 readings, both cards | the output-level tolerance |
| THD+N with both clock options | 6.5, 6.11 | −1 dBFS, 0 dBFS; channels 1 and 8 | 3 readings | whether the next board version needs the clock cleaner |
| Headphone heat | 10.4, 9.7 | 10 min at 0 dBFS into 32 Ω; short | 1 run | review finding B5 |

A reading that is repeated is reported as the mean with the lowest and highest value.

## Data management {#sec-tp-data}

- **No results here.** No measurement exists yet. Results go into the test report INC-AOUT-TR-001 and into the logs of Annex A.
- **File names.** Keep scope captures, analyser files and logs as `<step>-<yyyymmdd>-<hhmm>-<card label>`, for example `5.5-20261220-1430-AOUT-1`, with the test report.
- **Sidecar.** Each capture has a short text file with the same name: card label, ID serial, step, instrument model and serial, calibration date, settings (range, probe, weighting, bandwidth), room temperature and the tester's initials.
- **Raw data.** Keep the raw export (CSV or the instrument's own format) as well as any picture; the test report quotes the values from the raw data, not from a picture.
- **Scripts.** Any script that records or analyses data is kept with the test report and named in its sidecar files, with its version.
- **Headphone level after the bench.** The −12 dB headphone cap is a firmware setting only. After any bench row with the attenuation at 0 dB, set the converter attenuation of channels 7 and 8 back to the firmware default before the card leaves the bench, and say so in the test report.
- **ID record.** After stage 11, the measured 5 V and 12 V currents may be written into the power fields of the ID record, if the design team agrees [D, AOUT-FW].

## Entry and exit criteria, deviations, responsibilities {#sec-tp-exit}

- **Entry.** A card enters stage 1 only after stage 0 has passed; phase C only after phase B; phase D only after phase C; phase F only after all other phases.
- **Pass per card.** Every row of the phases A–E and of stage 11 inside its limit; rows marked “record” do not decide a pass.
- **Gates** are recorded once per design (@tab-gates). A failed gate stops further cards of this revision until the design team decides the fall-back.
- **Exit.** The design can be called released when all gates pass and the test report is approved by the project lead. The known limitations accepted for v1.0.0-rc.1 (@sec-tp-diffs; INC-AOUT-AR) do not block the exit; their bench results are reported.
- **Deviations.** A changed limit, a skipped step or a changed order is a deviation: write it in the test report with the reason and the design team's agreement before the result is used.
- **Responsibilities.** The tester runs the steps and fills in the logs. The design team reviews every failed row, every deviation and every gate, and confirms the targets this plan set. Kyriakos Liarakos (project lead) approves the test report. Rework is done only by a rework technician.

## Differences from the earlier sources {#sec-tp-diffs}

Table: Corrections against the bench test plan revision 0.1 and the other sources {#tab-diffs}

| Item in the earlier text | Value used here | Why |
|---|---|---|
| Bench test plan: probe 3V3 at C307-1, “x 49.04, y 9.98” | C307 pin 1 at (19.79, 9.98) mm | The placement file of this release puts C307 at x 20.79 mm, pad 1 at 19.79 mm [D, AOUT-ORD]; the bench plan's position was written before the last placement pass |
| Bench test plan: probe 12V_A at C207-1, “x 4.25, y 19.77” | C207 pin 1 at (7.81, 20.69) mm; C401 pin 1 at (16.68, 27.53) mm as the alternative | Placement file of this release [D, AOUT-ORD]; the C401 position of the bench plan agrees |
| Test-point map: TP1512 SDA for “expander, DAC, EEPROM” | TP1512 serves the expander and the DAC; the ID memory is read on the ID bus (U101 pins 3 and 1, J101 pins 27 and 28) | The netlist puts U101 on ID_SDA and ID_SCL, not on SDA [D, AOUT-NET] |
| Row 5: muted output ≥ 80 dB below unmuted | 5.5: mute switch alone ≥ 60 dB at 1 kHz, 10 and 20 kHz recorded; 5.6: full firmware mute ≥ 80 dB | The photorelay off-capacitance gives about 66 dB at 1 kHz and 40 dB at 20 kHz into 10 kΩ [C, AOUT-REV finding C1] |
| Row 23: clean MCLK from a lab generator into SCKI | a clean clock frequency-locked to the TDM source | The DAC needs a fixed ratio between SCKI and BCK/LRCK [D, TI SBAS448B §7.3.5, §7.4.3] |
| Row 4: 0x4E expected in the 5 V-only stage | 0x4E expected; if it does not answer, repeat after the clocks start | The DAC's internal reset is released only after 3846 SCKI cycles; the datasheet does not say whether the control port answers before that (OPEN) [D, TI SBAS448B §7.3.5] |
| Row 7: VMID 6.0 ± 0.2 V | half of 12V_A ± 0.2 V (6.0 V at 12.0 V) | VMID is a divider of 12V_A [D, AOUT-NET] |
| Row 10: +14.9 to +15.7 dBu, channels within 0.3 dB | +14.33 to +16.26 dBu into 10 kΩ, channels within 0.7 dB; +14.87 to +15.75 dBu recorded as the window without the converter's error | The older window left out the converter's gain error and mismatch (±6 % at most), so a good card could fail [C, INC-AOUT-AR; D, TI SBAS448B §6.6] |
| Row 13: node Y “≈ 40 V” | about 37 V at 48 V; 39.8 V at 52 V | 22 kΩ against 6.81 kΩ [C, AOUT-CALC] |
| Design-rule test DR14: headphone gain 0.20–0.30 | gain −0.513, 0.46 Vrms into 32 Ω | R1202 and R1206 changed to 20 kΩ before manufacture [D, AOUT-DEC; AOUT-ORD]; DR14 still names the old range |
| Netlist values R1202/R1206 10 kΩ, R1211/R1212 100 kΩ | 20 kΩ and 10 kΩ | The BOM of this release wins; the connections did not change [D, AOUT-ORD] |
| Schematic review: expander configuration 0x07 = 0xF2 | 0x07 = 0xE2 | HP_ON (P1.4) became an output with the headphone mute [D, AOUT-FW revision 0.2] |
| Slot standard: Audio OUT 12 V worst 0.45 A | limit 0.38 A; 0.45 A only as the bench current limit | The ID record declares 380 mA, and the Hub switches a slot off above its declared peak [D, AOUT-FW; slot standard v0.8.1 §5.5] |
| Back silkscreen: “SUP_OK high = 12 V present” | high only with 12 V above the threshold and MUTE_ALL_N = 1 | MUTE_ALL_N drives the supervisor's MR input [D, AOUT-NET] |
| Bench test plan row 1 lists 12V_SLOT and 12V_A | both, with one expected value | They are one node through FB201 for a DC reading [D, AOUT-NET] |
| Bench test plan: no oscilloscope on the bench | SC1 required for stage 4 and the transient rows | Clock levels, timing and pops cannot be read with a meter |
| Row 6: 12 V ≈ 0.24 A busy, ≤ 0.38 A peak | busy about 0.21 A, worst about 0.34 A (average); muted ≤ 0.25 A below the 0.30 A PS2 limit | Recalculated with nine op amps, the headphone string and the doubled headphone gain [C, INC-AOUT-AR]; no limit may sit above the supply's current limit |
| Row 3: 3V3 3.23–3.37 V marked as a datasheet value | 3.23–3.37 V marked [T]; the AMS1117 window is 3.201–3.399 V [D] | The narrower window is the bench plan's target, not the datasheet's |
| DR6: LED string 5.3–6.9 mA | 5.3–6.6 mA (7.9–9.9 V across 1.5 kΩ) | 6.9 mA needs about 12.6 V; at 11.4–12.3 V the string carries 5.3–6.6 mA [C, INC-AOUT-AR] |
| Row 12: power-up drift ≤ 0.3 V; “no audible click” | 5.1 ≤ 0.45 V per leg; 5.3 and 5.4 ≤ 50 mV step [T], with an analyser capture | 0.28 V nominal rises to 0.32–0.41 V with the VMID capacitor tolerance [C, INC-AOUT-AR]; a pass must not rest on hearing |
| Firmware brief: PCM1690 register 0x40 = 0xC1, 0x41 = format | 0x40 = 0xED, 0x41 = 0x80 + FMTDA; checks 4.7 and 4.8 added | Design team ruling: zero detect off, and PSMDA = 1 so that the output power-down goes to VCOM [D, AOUT-DEC] |
| Rows 14, 21: ≤ 0.3 V at each XLR pin on 12 V loss, at 0 dBFS | ≤ 0.3 V differential at −6 dBFS; common mode per leg and 0 dBFS recorded | The common-mode step (about −1.1 V per leg) and a clipped burst at full scale are expected by calculation [C, INC-AOUT-AR] |
| Rows 16, 22: “≥ 10 K below its rating” on case temperatures | local-air limits for ambient-rated parts; junction estimates from the case for the others; NJM4556A recorded (OPEN) | The 85 °C figures are ambient ratings, not case limits [D, data sheets; INC-AOUT-AR] |
| Bench plan: ID record written with WP held low | test payload, written and restored with a temporary short across the R102 pads; the final record waits for its OPEN fields | Design team ruling P7 [D, AOUT-DEC] |
| Bench test plan: no power-down order; in-rush limits without a stated switch-on edge | one power-down order (rules), 9.5 the only exception; in-rush limits valid only with the 10–18 ms slot ramp | A hard bench edge gives a higher, meaningless peak; at 12 V the muted current plus the surge (up to about 0.31 A [C]) would exceed a 0.30 A bench limit |
| Row 20: phantom resistors “1 %” | 0.6 W or more (1 W preferred), matched per pair; LD1 and AA1 off the outputs; discharge checked below 1 V before AA1 returns | A short puts 48–52 V across one 6.81 kΩ resistor: 0.34–0.40 W [C] |
| No limits for THD+N, noise, crosstalk, DC offset, leg balance, headphone mute | targets [T] in 6.3, 6.5, 6.7–6.9, 8.2 | Derived from the converter datasheet and the layout rule; to be confirmed by the design team (OPEN) |

## Annex A: Blank measurement logs {-}

Copy one set of logs per card (stages 0–10); the production test of every card goes on one line of @tab-log11. Write the card label, the ID serial, date, room temperature and operator above each table. “Measured”, “Pass” and “Instrument / file” say “pending” until the test is done. For per-channel rows, fill in one line per channel (CH1–CH8) in the copy.

Table: Log, stage 0 unpowered {#tab-log0}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 0.1 | U301 bridges, lifted pins | none | 0 | pending | pending | pending |
| 0.2 | Tombstones (28 parts with a via in a pad) | none | 0 | pending | pending | pending |
| 0.3 | Polarity, pin 1 | as drawn | 0 fail | pending | pending | pending |
| 0.4 | 5V_SLOT to GND | ≈ 2.2 kΩ ∥ loads | ≥ 1 kΩ, not open | pending | pending | pending |
| 0.5 | 3V3 to GND | ≈ 6.8 kΩ | ≥ 1 kΩ, not open | pending | pending | pending |
| 0.6 | 12V_SLOT, 12V_A to GND | ≈ 59 kΩ or lower [C, E] | ≥ 1 kΩ | pending | pending | pending |
| 0.7 | VCC_A to GND | ≈ 51 kΩ or lower [C] | ≥ 1 kΩ | pending | pending | pending |
| 0.8 | VMID, 12V_PRE, 12V_LED, 3V3_SLOT | record; 3V3_SLOT may be open | ≥ 1 kΩ | pending | pending | pending |
| 0.9 | J101 pin map | as listed | exact | pending | pending | pending |

Table: Log, stages 1 and 2: 5 V alone, ID memory and I²C {#tab-log1}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 1.1 | 3V3_SLOT current | below 5 mA | ≤ 5 mA | pending | pending | pending |
| 1.2 | 5 V in-rush with the slot ramp (SC1) / steady | 0.232 A / 0.067 A [C] | ≤ 0.24 A | pending | pending | pending |
| 1.3 | 3V3 | 3.3 V | 3.23–3.37 V [T] | pending | pending | pending |
| 1.4 | 3V3, no clocks | 3.3 V | ≤ 3.6 V | pending | pending | pending |
| 1.5 | P1.1; 12V_SENSE | 0; 0 V | 0; < 0.99 V | pending | pending | pending |
| 1.6 | CHn_ON, HP_ON; MUTE_ALL_N | low; 0.42 V | low; ≤ 0.99 V | pending | pending | pending |
| 2.1 | ID bus addresses | 0x50, 0x58 | both, nothing else | pending | pending | pending |
| 2.2 | Serial; record area | 16 bytes; 0xFF | reads | pending | pending | pending |
| 2.3 | Card bus addresses | 0x24, 0x4E | both, nothing else | pending | pending | pending |
| 2.4 | Expander read-back | 0x00 / 0xE2 | as written, no unmute | pending | pending | pending |
| 2.5 | Input port 1 | P1.1 = 0, spares 0 | as predicted | pending | pending | pending |
| 2.6 | Test payload with R102 shorted / released; restored | works / refused; restored | works / refused; restored | pending | pending | pending |

Table: Log, stage 3: 12 V and analogue rails {#tab-log3}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 3.1 | 12 V muted / busy; muted + surge (ramped) | ≤ 0.22 A / ≈ 0.21 A; ≤ 0.31 A [C] | muted ≤ 0.25 A; busy record; ≤ 0.38 A | pending | pending | pending |
| 3.2 | 12V_A | PS2 − FB201 drop | record | pending | pending | pending |
| 3.3 | VCC_A | 5.04 V [C] | 4.92–5.23 V | pending | pending | pending |
| 3.4 | VMID; 12V_A | 6.0 V at 12.0 V | 12V_A / 2 ± 0.2 V | pending | pending | pending |
| 3.5 | 12V_PRE | above 7.7 V | ≥ 7.7 V | pending | pending | pending |
| 3.6 | MR; SUP_OK; TP1507, unconfigured | 0.42 V; low; ≈ 0 V | ≤ 0.99 V; low; < 0.5 V | pending | pending | pending |
| 3.7 | 12V_LED off falling / on rising | 9.8–10.6 V / ≤ 10.92 V | as predicted | pending | pending | pending |
| 3.8 | SUP_OK delay | 20 ms | 12–28 ms | pending | pending | pending |
| 3.9 | P1.1 on / off; 12V_SENSE | 1 / 0; 2.98 V | as predicted | pending | pending | pending |
| 3.10 | LED current (×9), run in phase D | 5.3–6.6 mA [C] | 7.9–9.9 V across 1.5 kΩ | pending | pending | pending |

Table: Log, stages 4 and 5: clocks, mute and unmute {#tab-log4}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 4.1 | BCK / LRCK | 12.288 MHz / 48 kHz | as predicted | pending | pending | pending |
| 4.2 | High / low; overshoot | 3.3 V / 0 V | ≥ 2.0 V / ≤ 0.8 V; ≤ 3V3 + 0.3 V | pending | pending | pending |
| 4.3 | Period; high, low (duty cycle); set-up, hold | 81.4 ns; ≈ 40.7 ns (47.5–52.5 % [E]) | ≥ 40 ns; 32.6–48.8 ns each (40–60 %); ≥ 10 ns | pending | pending | pending |
| 4.4 | 0x40 / 0x41 read-back | 0xED / 0x80 + FMTDA | as written | pending | pending | pending |
| 4.5 | Tone n at output n (×8) | all 8 | all 8 | pending | pending | pending |
| 4.6 | VCOM | ≈ 2.52 V | record | pending | pending | pending |
| 4.7 | Burst after 5 s of silence | full level at once | no fade-in | pending | pending | pending |
| 4.8 | Step at OPEDA = 1111 / 0000 | ≈ 0 V [C] | ≤ 50 mV [T] | pending | pending | pending |
| 5.1 | Power-up bump, each leg | 0.28 V (0.32–0.41 V) [C] | ≤ 0.45 V | pending | pending | pending |
| 5.2 | Node X − VMID, muted | 0 V | record | pending | pending | pending |
| 5.3 | Unmute step, each leg / differential | < 10 mV [C] | ≤ 50 mV [T] | pending | pending | pending |
| 5.4 | Mute step after the soft-mute fade | – | ≤ 50 mV [T] | pending | pending | pending |
| 5.5 | Mute switch alone, 1 / 10 / 20 kHz | 66 / 46 / 40 dB [C] | ≥ 60 dB at 1 kHz; record | pending | pending | pending |
| 5.6 | Full firmware mute, 1 kHz | – | ≥ 80 dB | pending | pending | pending |
| 5.7 | MUTE_ALL_N = 0 | all muted | as 5.5 | pending | pending | pending |
| 5.8 | Switch on / off time, 10 kHz tone | ≤ 2 ms / ≤ 0.5 ms [D] | ≤ 2.5 ms / ≤ 1 ms [T] | pending | pending | pending |
| 5.9 | Muted channel among 7 playing | as 5.5 | as 5.5 | pending | pending | pending |

Table: Log, stage 6: audio per channel (one line per channel) {#tab-log6}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 6.1 | Level 0 dBFS into 10 kΩ; match | +15.24 dBu (+14.87 to +15.75) [C] | +14.33 to +16.26 dBu; 0.7 dB | pending | pending | pending |
| 6.2 | Level into 600 Ω | ≈ +13.5 dBu | record | pending | pending | pending |
| 6.3 | Polarity; leg balance | pin 2 +; equal | pin 2 +; ≤ 0.3 dB [T] | pending | pending | pending |
| 6.4 | Response 20 Hz / 20 kHz | −0.24 / −0.16 dB [C] | −0.5 to +0.1 dB | pending | pending | pending |
| 6.4b | Response into 600 Ω | −3 dB at 46 Hz (54 Hz worst) [C] | record | pending | pending | pending |
| 6.5 | THD+N −1 dBFS / 0 dBFS | about −88 to −94 dB [D] | ≤ −85 dB [T] | pending | pending | pending |
| 6.6 | THD 20 / 50 Hz, 600 Ω | – | record | pending | pending | pending |
| 6.7 | Noise A-weighted; unweighted | −93.9 dBu typical, −89.6 dBu worst [E] | ≤ −88 dBu [T]; record | pending | pending | pending |
| 6.8 | Crosstalk 1 kHz / 10 kHz | converter ≤ −103 dB [D] | ≤ −80 dB [T] | pending | pending | pending |
| 6.9 | DC at XLR pins; op-amp outputs − VMID | ≈ 0 mV; about ±64 mV [C] | ±20 mV [T]; record | pending | pending | pending |
| 6.10 | 12 V average, 600 Ω, all at 0 dBFS | ≈ 0.34 A [C] | ≤ 0.38 A | pending | pending | pending |
| 6.11 | Clean clock level, duty; THD+N, SCKI = BCK / clean clock | 3.3 V CMOS, 50 %; – | −0.3 V to 3V3 + 0.3 V, 40–60 %; difference ≤ 3 dB | pending | pending | pending |

Table: Log, stages 7 and 8: phantom fed back and headphones {#tab-log7}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 7.1 | Node Y with phantom; recovery | ≈ 37 V at 48 V | ≤ 40 V; 6.1 passes | pending | pending | pending |
| 7.2 | 60 shorts per 47 Ω (3 × 20); level after each condition | 0.83 A, 0.44 ms per short [C] | no damage; 6.1 passes; resistances unchanged | pending | pending | pending |
| 7.3 | 12V_A rise, unpowered card: one output / eight | up to ≈ 113–122 mA back-feed [C/E] | ≤ 13.2 V abort; > 5 V referred | pending | pending | pending |
| 8.1 | Headphone level L / R, 32 Ω; open circuit | 0.46 Vrms; 1.16 Vrms | 0.46 Vrms ± 10 % | pending | pending | pending |
| 8.2 | Headphone mute | ≈ 100 dB [C] | ≥ 80 dB [T] | pending | pending | pending |
| 8.3 | Unmute step at 20 s | ≈ 0.03 V [C] | < 0.1 V peak | pending | pending | pending |
| 8.4 | Response; LF −3 dB | ≈ 9 Hz | record | pending | pending | pending |
| 8.5 | LF crosstalk from line channels | ≈ −47 dB [E] | record | pending | pending | pending |
| 8.6 | Power-off transient | – | ≤ 0.3 V peak | pending | pending | pending |
| 8.7 | Default volume; cap | both −12 dB, ≈ 0.12 Vrms | record | pending | pending | pending |

Table: Log, stages 9 and 10: fault cases and heat {#tab-log9}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 9.1 | 12 V removed at −6 dBFS: differential peak; common mode per leg; headphones; 0 dBFS record | –; ≈ −1.1 V [C]; – | ≤ 0.3 V; record; ≤ 0.3 V | pending | pending | pending |
| 9.2 | Mute point on a slow ramp; clipping onset at 0 dBFS | 9.8–10.6 V; ≈ 9.8 V [C] | no clipping at −6 dBFS; record | pending | pending | pending |
| 9.3 | Muted after 12 V returns | muted | until the firmware go | pending | pending | pending |
| 9.4 | Slot switched off (Hub): differential peak | – | ≤ 0.3 V | pending | pending | pending |
| 9.5 | 5 V off, clocks stopped: muted, peak; slow ramp noise | muted | ≤ 0.3 V; record | pending | pending | pending |
| 9.6 | Line short; OPA1612 case; level after | 48 mA peak; Tj ≈ 87 °C [C] | no damage; 6.1 passes | pending | pending | pending |
| 9.7 | Headphone short; U1201 case | 35 mA peak [C] | no damage; 8.1 passes | pending | pending | pending |
| 9.8 | Insertion with the Hub off, then Hub on | muted at power-up | no damage | pending | pending | pending |
| 9.9 | Clocks stopped: transient | to VCOM | record | pending | pending | pending |
| 10.0 | Local air beside U301, op amps, U202, U1201 | ≈ 70 °C [E] | ≤ 75 °C beside U301 and logic | pending | pending | pending |
| 10.1 | U202 Tj; U201 Tj (from the case) | 96 °C; 86 °C [C] | ≤ 115 °C | pending | pending | pending |
| 10.2 | OPA1612 Tj from the case (×9) | 90–96 °C [C/E] | ≤ 115 °C | pending | pending | pending |
| 10.3 | U301: local air; Tj | –; 95 °C [C] | ≤ 75 °C; ≤ 140 °C | pending | pending | pending |
| 10.4 | U1201 case; rise at 0 dBFS | Tj 103–114 °C [E] | record (OPEN) | pending | pending | pending |
| 10.5 | Logic ICs: local air; case | ≈ 70 °C [E] | ≤ 75 °C air; record | pending | pending | pending |
| 10.6 | C1204/C1205; photorelay; XH; X5R | ≈ 70 °C body [E]; – | ≤ 95 / 100 / 75 / 75 °C | pending | pending | pending |
| 10.7 | Other parts | – | 10 °C below rating | pending | pending | pending |
| 10.8 | C205 body; C208 body; pad and strip fitted | 71 °C [C] | ≤ 75 °C | pending | pending | pending |

Table: Log, stage 11 production test (one line per card) {#tab-log11}

| Card label | ID serial | 0.1 | 0.4–0.7 | 1.2, 1.3 | 2.1, 2.3 | 3.1 | 3.3–3.5 | 5.5 | 6.1 (CH1–CH8) | 8.1 | Pass | Tester, date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pending | pending | pending | pending | pending | pending | pending | pending | pending | pending | pending | pending | pending |
| pending | pending | pending | pending | pending | pending | pending | pending | pending | pending | pending | pending | pending |

## Colophon {-}

- **Document**: INC-AOUT-TP revision 1.5, Preliminary, 2026-12-28.
- **Source**: `docs_oshwlab/src/INC-AOUT-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. Figure 1 is drawn from the equipment list; Figure 2 from the placement file of this release, `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` (all 434 positions).
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan* (INC-AOUT-TP, revision 1.5). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated, from datasheets or design documents, or targets, as marked.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. Tests with phantom power fed back into an output need care (@sec-tp-safety).
