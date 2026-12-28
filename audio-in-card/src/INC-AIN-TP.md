---
doc_id: INC-AIN-TP
title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages from unpowered checks to 48 V phantom power, audio, fault cases and heat, with every pass limit traced to its source and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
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
  How to power and test the first Audio IN Cards one step at a time: unpowered checks, logic power, the ID memory
  and the I²C bus, the default-OFF states, the 12 V eFuse, the 51 V boost with and without the sync clock, 48 V
  phantom power per channel, the supply-sense flags, the pad relays, the converter set-up and the TDM output,
  audio performance, fault cases, heat at a 35 °C room and the light-pipe LEDs. Every limit has its source.
  Preliminary. Under development; no measured values.
keywords: [test plan, bring-up, bench test, phantom power, P48, XLR, TLV320ADC5140, eFuse, boost converter, TDM, Audio IN Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, with two review rounds (AI-assisted; REVIEW_r1.0.md) applied", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Second round of the second-model review (AI-assisted, with the BOM and the netlist; REVIEW_r1.1.md): microphone load corrected to about 2.2 kΩ, the ID write-protect path documented, test limits for 4.1 and the production test, CMRR, fault and headset-detect steps, phantom wording after resets, registers and terms. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Parts change (decision IN-22, from the hardware inspector's finding F6 on revision 1.1): R206 is 10 kΩ instead of 100 kΩ and D402/D432/D462 are BAT46W (LCSC C7420332) instead of B5819W, so that diode leakage cannot hold the converter in shutdown. The order files are BOM_v3 and CPL_v3 (D402/D432/D462 at 180° for JLCPCB's part model); the Gerber is unchanged. Design source named: the board in the Inclusia Hub EasyEDA project", by: Inclusia Hub design team, ecn: "IN-22"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, Audio IN card, Rev A, IN_card, PCB1_1, Board1, PCB1, EasyEDA project “Inclusia Audio IN card”, Audio_IN_card_RevA_y11_STEP.zip, SCH_Audio_IN_card_2026-12-14.pdf). The schematic PDF is a new export from the renamed design: title block and one note line per sheet only, no change to parts or connections. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Audio OUT Card and Power Board written as their official names. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order, review and approval dates removed; related documents at their new revisions; technical text changes: box with the safety notes of the README and the schematic. No change to the board", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AIN-PB, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-AIN-DS, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-AIN-AR, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Design Analysis and Verification Report (Annex A defines the evidence IDs cited here)", rev: "1.7"}
  - {id: INC-AIN-BG, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Build and Ordering Note", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **Status: Preliminary. Under development; no measured values.** No measurement of this card exists yet. Every expected value and every limit in this plan is a prediction or a target with its source: [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN where no source settles it. Results go into a separate test report (INC-AIN-TR-001), never into this plan.

> [!WARNING] **Safety notes for the Audio IN Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Phantom power (about 47 V) can harm unbalanced line equipment and some ribbon microphones. Switch it on only for a microphone that needs it.
> - The phantom lights show the command, not the voltage. After phantom is switched off, the XLR pins need about 11 to 13 s to fall below 5 V (calculated): wait 15 s and measure before you touch them or plug in other equipment.
> - Before the first power-up, measure TP1005 (V51) to GND without power: about 509 kΩ. Above 550 kΩ, do not apply 12 V (feedback resistor R319 open).
> - TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. P48 can stay up for several seconds after power-off.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

The Inclusia Hub Audio IN Card v1.0.0-rc.1 brings microphones and line sources into the Inclusia Hub, for audio description, assistive listening and multilingual sound at accessible screenings. Before a card is used at a screening, this plan checks that it is safe, that phantom power behaves, and that the audio is clean.

### Scope and objectives

This plan covers the first assembled Audio IN Cards v1.0.0-rc.1: JLCPCB Economic assembly, 295 parts on the top side, including the three pad relays K501, K601 and K701 of the revised parts list [D, AIN-ORD]. It answers six questions:

1. Is the card built correctly and free of shorts before power is applied (stage 0)?
2. On 5 V alone, do the 3.3 V rail, the ID memory, the I²C bus and the safe default states work (stage 1)?
3. Do the 12 V eFuse, the 51 V boost converter and the 48 V phantom rail work, with and without the sync clock (stage 2)?
4. Does phantom power switch per channel to 48 ± 4 V through its 6.78 kΩ feed resistors, report supply faults and switch off safely (stages 2, 3 and 5)?
5. Do the pad relays, the converter set-up, the TDM output and the audio meet their limits and targets (stages 4 and 5)?
6. Does the card survive the fault cases, heat at a 35 °C room and ESD at the connectors (stages 3, 5 and 6)?

It collects the card's bench test plan (revision 0.2) [AIN-TST], the requirements [AIN-REQ], the calculations [AIN-CALC], the pre-layout verification [AIN-PRE], the schematic review findings [AIN-REV], the firmware brief [AIN-FW], the order notes and order-set changes [AIN-ORD] and the netlist [AIN-NET]. INC-AIN-AR, Annex A, describes each evidence ID. @sec-tp-diffs lists where this plan differs from them.

### Test numbers

Test numbers are those of the bench test plan revision 0.2 [AIN-TST], so that INC-AIN-BG, INC-AIN-AR and the test report can cite them. The first digit is the stage of that plan: 0 unpowered, 1 logic power, 2 phantom supply, 3 inputs and protection, 4 audio, 5 firmware and fault policy, 6 thermal, 7 production test. The chapters below follow the bring-up order, so a few numbers appear outside their stage. Tests added by this plan carry the next free number of their stage and are marked “(new)”.

### Test items and sample size

Table: Test items {#tab-items}

| Item | Quantity | Used for | Why this number |
|---|---|---|---|
| Audio IN Card v1.0.0-rc.1, assembled by JLCPCB | 2 [D, AIN-JLC] | Card 1: every stage in the order of @tab-order. Card 2: stages 0–5 and 7 after card 1 has passed stage 3 | Only two assembled cards exist. Card 1 finds the faults before card 2 is powered |
| Bare Audio IN Card PCB, v1.0.0-rc.1 | 3 [D, AIN-JLC] | Reference for land patterns and the via in the pad of R902 (look only) | No parts fitted |
| Engineering card (card 1 or card 2) | 1 | Tests that stress the card or may need rework: 2.11 snubber if needed, 3.10, stage 6, 3.8. Tests 2.10b and 2.20 are dropped for v1.0.0-rc.1 (@sec-tp-diffs) | These tests are run once per design, not per card |
| Panel XLR leads and headset jack board of the Hub | 1 set | Stages 3–5 and ESD (3.8) | ESD and live plugging are applied at the panel connectors |

### Order of work {#sec-tp-order}

The motherboard and the Power Board of the Hub are brought up first, with their own test plans. Stages 0–4 of this plan run on the bench with a slot breakout (@sec-tp-equipment). Tests marked “in the Hub” need a motherboard slot and the Hub firmware. On the first card, run the phases of @tab-order in order and stop at the first failed limit [D, AIN-TST].

Table: Bring-up order for the first card {#tab-order}

| Phase | Power | Tests | Stop if |
|---|---|---|---|
| A. Unpowered | none | 0.1–0.7 | any rail below 1 kΩ to GND, or the R434 pin 1 reading not within 5 % of R404 pin 1 (0.4) [D, AIN-TST] |
| B. Logic power | 3V3_SLOT first, then 5 V with a 200 mA limit; 12 V off | 1.5, 1.1, 1.2, 1.4, 1.7, 1.9, 1.8, 5.1, 1.3, 1.7b again (0x4E must now answer), 5.6 | 5 V steady above 60 mA, or 3V3 outside 3.24–3.36 V [D, AIN-TST] |
| C. Boost, no phantom load | 12 V with a 0.3 A limit, ramped slowly, all phantom off; SC1 on V51 (TP1005) during the first ramp | 2.0 with 2.2 (first ramp, to 12.0 V only), 2.3 (no load), 2.4; only then 2.1 (ramp to 17.5 V), 2.5, 2.6, 2.7, 2.18 | V51 above 53 V at any time: switch 12 V off at once [D, AIN-DEC IN-18]; steady 12 V current above 100 mA at no load [E, AIN-TST]; V51 or P48 outside its limit |
| D. Phantom, one channel at a time | as C | 3.1, 3.2, 3.6, 2.15 on IN1, then IN2, then IN3; then 2.9 with all three | a leg above 7.2 mA, an ADC pin outside 0.97–2.0 V during the ramp, or 12 V above 0.25 A [D, AIN-TST; C, INC-AIN-AR] |
| E. First audio | as C; phantom off for line tests | 4.10, 5.5 (8 × 16 only), 4.1, 4.6, 4.7 | wrong slot or channel, clipping, or a 400 kHz tone in band [D, AIN-TST] |
| F. The rest | as needed | the rest of stages 2–6, in order; 4.2 and 4.3 only with TDM at 8 × 32, after 5.5a has passed at 8 × 32 (@sec-tp-audio); ESD (3.8) last | as each row |

OPEN: no maker rating covers this profile (relays rated 250 °C at the terminals, 11 part types without a rating, profile 255 ± 5 °C): ask the board maker before production, or fit these parts by hand. If the board maker did not fit the relays (@sec-tp-s0), phases A–C still run. The relays are then fitted by a rework technician after phase C, and 0.6 is repeated before phase D.

### Rules for every stage

- **A step fails if a reading is outside its limit: stop, switch off, record, and find the cause before going on.**
- Every supply has a current limit. Watch the current while each rail comes up.
- **Before any change at the inputs** (a lead, plug, test load or probe at J501, J601 or J701): switch phantom off on that channel, wait at least 15 s, and measure below 5 V on XLR pins 2 and 3 (@sec-tp-safety). Test 3.9 is the only exception; it plugs leads live on purpose.
- **Phantom on several channels:** one channel at a time, the next only after the previous one has settled, at least 1.5 s apart. This is a mandatory firmware requirement [D, AIN-DEC IN-18; AIN-FW §4]; host scripts that set PH1–PH3 directly follow it too.
- Rows that say “record” are kept for the test report and the ID record; they do not decide a pass.
- Record the card label, the ID serial (test 1.9), date, room temperature, operator, instrument and settings for every reading.
- Rework is done by a rework technician, never as part of a routine bring-up. The project side does no hand soldering for v1.0.0-rc.1 [D, AIN-ORD].

### Modes used in this plan

- **Line mode** is the pad-IN state: relay off, the default after any reset. It takes up to +24 dBu [D, AIN-FW].
- **Mic mode** is the pad-OUT state: relay on, the direct path [D, AIN-FW].
- The ADC gain is 0 dB in line mode and 42 dB in mic mode, unless a row says otherwise. Record the gain with every audio reading.

### Abbreviations

Table: Abbreviations used in this plan {#tab-tp-abbr}

| Term | Meaning |
|---|---|
| ADC | The 4-channel audio converter U801 (TI TLV320ADC5140) |
| AREG, VREF | Internal 1.8 V regulator and 2.75 V reference of the ADC |
| BCLK, WS | Bit clock and word (frame) clock of the TDM bus |
| CMRR | Common-mode rejection ratio |
| CTIA | The usual wiring of a four-contact (TRRS) 3.5 mm headset plug, with the microphone on the sleeve |
| dBFS | Level relative to the ADC full scale |
| dBu | Voltage level relative to 0.775 Vrms |
| DNP | Do not populate: a position left empty on purpose |
| eFuse | Electronic fuse U301 (TI TPS259470) on the 12 V input |
| EIN | Equivalent input noise |
| ESD | Electrostatic discharge |
| FLT | Fault output of the eFuse (EFUSE_FLT_N, low = fault) |
| ID record | Card identity data in the ID memory U101 (Microchip AT24CS02) |
| MICBIAS | Bias supply of the ADC for the headset microphone |
| P48 | The 48 V phantom rail after the post-regulator U303 |
| PH1–PH3, MIC1–MIC3, LED1–LED3 | Expander outputs: phantom on, relay on (pad OUT), indicator LED on |
| SHDNZ | Shutdown input of the ADC (ADC_SHDNZ, low = shutdown) |
| SYNC | The 400 kHz sync clock from the slot (SYNC_400K) |
| TDM | Time-division multiplexed audio bus to the Hub |
| THD, THD+N | Total harmonic distortion, without and with noise |
| Tj | Junction temperature |
| TP10xx | Bare test pad (no part fitted) |
| UVLO, OVLO | Under-voltage and over-voltage lock-out of the eFuse |
| V51 | The 51 V boost converter output |
| XLR pins 1, 2, 3 | Shield, hot, cold |
| Card headers J501, J601, J701, pins 1, 2, 3 | Hot, cold, shield: header pins 1 / 2 / 3 = XLR pins 2 / 3 / 1 [D, AIN-NET]. In this plan “pin” means the XLR pin unless the row says “header pin” |

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| ID | Item | Need | Accuracy and calibration [T] | Source |
|---|---|---|---|---|
| PS1 | Bench supply, 5 V | Current limit and readout; 200 mA limit for the first power-up; slow ramp down and up for 1.4; dips for 5.3 (or on SB1) | readout for monitoring; limits are read on DMM1 or SC1 | [D, AIN-TST] |
| PS2 | Bench supply, 12 V | 0.8–1.0 A, only for 2.12, 5.4a and stage 7 (so the eFuse, not the supply, limits first); 0.3 A limit otherwise; slow ramp from 0 V to 17.5 V for 2.1 | readout for monitoring; the 2.9 currents are read on DMM1 or a calibrated readout (±1 %) | [D, AIN-TST]; 17.5 V from the 17.0 V OVLO maximum [C, INC-AIN-AR] |
| SB1 | Slot breakout (stands in for the motherboard slot) | 3V3_SLOT; 5 V through a soft-start switch like the TPS22953; 12 V ramp of 10 ms or more; ID and slot I²C with 4.7 kΩ pull-ups; INT_N with a 10 kΩ pull-up; SYNC_400K at 3.3 V, 400 kHz, with an enable, also 360 and 440 kHz and 37 % and 65 % duty for 2.19 | SYNC frequency ±0.1 % | [D, AIN-TST; AIN-REQ] |
| HOST | I²C host | USB-to-I²C adapter at 3.3 V, to write the expander and the ADC as in the firmware brief | — | [D, AIN-FW] |
| TDM1 | TDM clocks and capture | The Hub through a motherboard slot, or a TDM interface on SB1 that drives BCLK and WS as the clock source and captures DIN | — | [D, AIN-TST] |
| DMM1 | Multimeter, floating inputs (handheld or bench) | DC voltage, mA range for the leg currents, Ω; a 4-wire low-ohms range for the relay contacts with a test current of 10 mA or less and an open-circuit voltage of 1 V or less, the relay maker's own test condition (a dry-circuit or low-power mode, where the meter has one) [D, Omron G6K] | at least 4½ digits; DC V ±0.1 %, DC mA ±0.2 %, in calibration. For the 0.4 % match in 3.2c: read both legs on the same mA range with the same leads (1 µA resolution or better) | [D, AIN-TST] |
| SC1 | Oscilloscope | 4 channels, 100 MHz or more, current probe; a probe rated 100 V or more for TP1007; a differential probe rated 100 V or more for 2.13. Its probe grounds are earthed: clip them only to card GND (@sec-tp-safety) | vertical ±2 %, timebase ±0.01 %, in calibration | [D, AIN-TST]; FET rating [D, Infineon IRLML0100] |
| EL1 | Electronic load | 51 V / 50 mA for the steady loads (2.3, 2.8); 0.6 A at 12 V for 2.12, 5.4a and stage 7. Not for the stability rows 2.10a, 2.10c and 2.17, unless its input capacitance is stated and below 0.1 µF: a load with microfarads of input capacitance would hide ringing on V51 or P48 [E] | set point ±1 %; the current is confirmed on DMM1 | [D, AIN-TST] |
| SL1 (new) | Switched resistive loads | A MOSFET switch and a resistor, wired at the test pad and its nearest GND with leads of 50 mm or less: V51 step 0 → 45 mA, 1.13 kΩ; V51 step 40 → 46 mA, 1.27 kΩ fixed with 8.5 kΩ switched in; P48 step 1 → 40 mA, 1.2 kΩ switched (the 47 kΩ bleeder R323 gives the 1 mA). Resistors rated 5 W or more (about 2.3 W at 51 V) | resistors ±1 %; fixture capacitance below 0.1 µF | values [C, this plan] |
| AA1 | Audio analyser | Balanced generator up to +24 dBu; THD+N, level, frequency response, CMRR and noise; or capture through the Hub with analysis software | residual THD+N ≤ −90 dB; level ±0.1 dB; in calibration | [D, AIN-TST] |
| PT1 | Phantom tester | Open plug (3.2a); 10 mA microphone simulator from XLR pins 2 and 3 together to XLR pin 1: a 10 mA current sink, or about 1.3 kΩ (10 mA at P48 47.15 V [C]) (3.2b, 2.9); leads that short one leg at a time to XLR pin 1 through DMM1 (3.2c); 150 Ω and 200 Ω terminations | simulator current read on DMM1; termination resistors 1 % | [D, AIN-TST; AIN-REV B1] |
| XL1 | XLR test leads | Switch that shorts hot (XLR pin 2) to XLR pin 1; XLR pin 1 linked to card GND on the bench (@sec-tp-safety) | — | [D, AIN-TST; AIN-ORD] |
| MIC1 | Microphones | Condenser microphone of about 10 mV/Pa with a 94 dB SPL calibrator; CTIA TRRS headset | calibrator class 1, in calibration | [D, AIN-TST] |
| TH1 | Heat | Thermocouples or an infrared camera; the closed Hub box in a 35 °C room, or a heated box | ±1 K (thermocouple) or ±2 K (camera, emissivity set) | [D, AIN-TST] |
| ESD1 | ESD generator | ±8 kV air, ±4 kV contact | to IEC 61000-4-2, in calibration | [D, AIN-REQ] |
| LOOK | Inspection | Magnifier or stereo microscope; the part positions, because 192 of 316 designators are not printed on the silkscreen [D, AIN-GBR] | — | [D, AIN-TST] |

Write the model, serial number and calibration date of each instrument used for a limit (DMM1, SC1, AA1, MIC1's calibrator, ESD1) in the log header. Part positions come from CPL_v3 for fitted parts, and from the full placement file of this release, `data/INC-AIN_CPL_full_all_316_parts.csv` (all 316 positions, including the test pads and the parts not fitted), for the bare test pads. Its rows for the fitted parts are generated from CPL_v3, so the two agree.

@fig-setup shows the bench set-up. In words: PS1 (5 V, 200 mA limit, slow ramp and dips) and PS2 (12 V, 0.3 A limit; 0.8–1.0 A only for 2.12, 5.4a and stage 7) feed SB1, which powers the card through J101: 3V3_SLOT, 5 V through a soft start, and 12 V with a ramp of 10 ms or more. SB1 also carries the ID and slot I²C buses with 4.7 kΩ pull-ups, INT_N with a 10 kΩ pull-up, SYNC_400K with an enable, and the TDM clocks BCLK and WS as the clock source. The card's TDM output (DIN) goes to TDM1, the Hub or a breakout with an analyser. The generator of AA1, PT1 with its microphone simulator, and XL1 with its short switch and XLR pin 1 to GND connect at the XLR leads of J501, J601 and J701; the headset connects at J801. DMM1, SC1, EL1, the switched loads SL1 and TH1 connect at the test pads. Set each current limit before you connect the card. All readings use one ground point: card GND at TP1010 or TP1011.

![Block diagram of the bench set-up: two bench supplies feed the slot breakout, which powers the card and carries I²C, SYNC and TDM; the generator, phantom tester and XLR leads connect at the inputs; meters and scope connect at the test pads; the text before the figure gives the same content](figures/tp_setup.svg)

Figure: Bench set-up with the slot breakout {#fig-setup}

### Where to probe {#sec-tp-probe}

The card has 15 bare test pads: TP1001–TP1016 without TP1008, which was removed [D, AIN-DEC IN-17]. @tab-probe lists them, with positions in mm from the bottom-left corner, top view: x and y are the Mid X and Mid Y columns of the placement files, which INC-AIN-DS calls card y and card z after the slot standard [D, AIN-TST; full placement file `data/INC-AIN_CPL_full_all_316_parts.csv`]. @tab-probe-pins lists the probe points that have no pad. @fig-probe shows where the pads are.

Table: Test pads (bare pads, no part fitted) {#tab-probe}

| Pad | Net | Position x, y (mm) | Use |
|---|---|---|---|
| TP1001 | 5V_SLOT | (26.75, 88.50) | 5 V from the slot; relay coil supply |
| TP1002 | 3V3 | (4.75, 61.50) | Card 3.3 V rail |
| TP1003 | 3V3_SLOT | (53.50, 12.00) | 3.3 V from the slot (ID memory, I²C buffer side A) |
| TP1004 | 12V_F | (8.25, 97.25) | 12 V after the eFuse |
| TP1005 | V51 | (26.75, 91.50) | Boost output; load point for 2.10 |
| TP1006 | P48 | (25.75, 95.50) | Phantom rail |
| TP1007 | BST_SW | (18.90, 81.00) | Boost switch node; scope only, up to 80 V peak |
| TP1009 | SYNC_400K | (57.50, 9.25) | Sync clock from the slot |
| TP1010, TP1011 | GND | (49.75, 76.25), (49.75, 81.25) | Ground reference for all readings |
| TP1012 | 12V_SLOT | (59.50, 13.25) | 12 V from the slot, before the eFuse |
| TP1013 | 5V_F | (59.25, 19.00) | Filtered 5 V |
| TP1014 | 12V_OK | (31.75, 88.50) | 12 V sense to the expander |
| TP1015 | P48_OK | (30.75, 92.50) | Phantom-rail sense to the expander |
| TP1016 | EFUSE_FLT_N | (34.75, 91.50) | eFuse fault, low = fault |

Table: Probe points without a test pad (part pins from the netlist) {#tab-probe-pins}

| Signal | Probe at | Source |
|---|---|---|
| ADC_SHDNZ (TP1008 removed) | R206 pin 1 or U202 pin 6 | [D, AIN-TST; AIN-NET] |
| SUP_SENSE (supervisor input) | C205, the pad that is not GND | [D, AIN-TST] |
| INT_N | U103 pin 4 | [D, AIN-TST] |
| Card-side SDA, SCL | R103 (SDA end), R104 (SCL end) | [D, AIN-TST] |
| ADC inputs IN1, IN2, IN3 (+, −) | R519.2 / R549.2, R619.2 / R649.2, R719.2 / R749.2 | [D, AIN-NET] |
| Node A of IN1, IN2, IN3 (hot, cold) | D511.1 / D541.1, D611.1 / D641.1, D711.1 / D741.1 | [D, AIN-NET] |
| Phantom switch Q401, Q431, Q461 | pin 1 gate, pin 2 source (P48), pin 3 drain (PH_SWx, also R411.1, R441.1, R471.1) | [D, AIN-NET] |
| PH1, PH2, PH3 (expander outputs) | R404.1, R434.1, R464.1 | [D, AIN-NET] |
| MIC1, MIC2, MIC3; relay drive | R502.1, R602.1, R702.1; K501, K601, K701 pin 8 | [D, AIN-NET] |
| Relay pins (each of K501, K601, K701) | 1 coil + (5V_SLOT); 8 coil −; hot pole: 6 common (node A), 5 direct, 7 padded; cold pole: 3 common, 4 direct, 2 padded | [D, AIN-NET; AIN-CALC] |
| LED1, LED2, LED3 drive | across R921, R922, R923 (470 Ω); IN3 panel LED at J902 (pin 1 = +, pin 2 = GND) | [D, AIN-NET; AIN-ORD] |
| MICBIAS; headset plug | R802.1 or C806.1; J801 pin 1 (mic), pin 2 (mic ground), pin 3 (detect) | [D, AIN-NET] |
| ADC AREG, VREF | U801 pin 2, pin 3 | [D, AIN-NET] |
| TDM on the card side | ADC_BCLK R106.2, ADC_WS R107.2, ADC_DOUT R108.1; at the slot: J101 pins 12 (BCLK), 35 (WS), 38 (DIN) | [D, AIN-NET] |
| Post-regulator U303 | pin 1 OUT (P48); pin 8 IN (V51); pin 5 EN, tied to V51 | [D, AIN-NET; TI TPS7A4001] |
| eFuse U301 | pin 5 IN (12V_SLOT), pin 6 OUT (12V_F), pin 4 FLT | [D, AIN-NET] |
| Slot ground | J101 pins 6, 9, 14, 20, 25, 30, 34 and 39 (pin 39 also works as the presence pin) | [D, AIN-NET] |

![Top-view map of the Audio IN Card, 65 by 100 mm, with the 15 test pads as numbered dots and squares and the main parts as outlines; the key on the left and the table before the figure give the same content](figures/tp_probe_map.svg)

Figure: Test pads and main parts, top view, drawn from the positions in the full placement file of this release {#fig-probe}

## Safety during tests {#sec-tp-safety}

- **High voltage on the card.** The boost converter makes about 51 V (window 50.29–51.51 V; test limit 50.2–51.6 V) and the phantom rail 47.15 V nominal (window 45.9–48.4 V; test limit 45.8–48.5 V) [C, INC-AIN-AR]. Both are below 60 V DC in normal operation, but they can drive a pulse into a short: each XLR leg stores about 52 mJ on its 47 µF capacitor, and a 50–100 Ω source draws a 0.47–0.94 A peak [C, AIN-REV B2]. Use insulated probes.
- **Open boost feedback.** If R319 (the top of the V51 feedback divider) is open, the boost converter runs open-loop and V51 can rise above 60 V within milliseconds, faster than the PS2 current limit acts [E, INC-AIN-AR]. That is why 0.2d checks the divider before any power, and why phase C watches V51 on SC1 at the first 12 V power-up and switches 12 V off at once above 53 V [D, AIN-DEC IN-18]. Never lift or rework R319 or R320 on a powered card.
- **Wait and measure before you touch the input side.** After phantom off, the XLR pins need about 11–13 s to fall below 5 V [C, INC-AIN-AR], not the 10 s of the target. Wait at least 15 s, then measure below 5 V on XLR pins 2 and 3 before you touch a lead or move a probe. If a pin still reads above 5 V, wait longer, or discharge it through about 2.2 kΩ, rated 0.5 W or more, on insulated leads, the value of the review's discharge option [D, AIN-REV B2]. Before any rework near the boost converter or its snubber, measure V51 at TP1005 below 5 V (low energy, about 9 mJ, but measure anyway). After 12 V is removed, P48 falls below 5 V in about 1 s if all phantom is off, but needs about 5–7 s if channels are on [C, INC-AIN-AR] (2.14).
- **Switch node.** TP1007 rings up to 80 V peak [D, AIN-TST]. Use only a scope probe rated 100 V or more there, never a meter lead.
- **Probe grounds.** A scope probe's ground clip is earthed through the scope and the mains. Clip it only to card GND: TP1010, TP1011 or a GND pad named in the row. A row that reads “pin 1 to pin 2” or “X against Y” with neither point at GND means a floating meter (DMM1) or a differential probe. Never put a scope ground clip on V51, P48, PH_SWx or a switch pin: it shorts that rail to earth, a fault that v1.0.0-rc.1 is not designed to survive (@sec-tp-diffs). On the bench, PS1 and PS2 have floating outputs, but the card GND is earthed through the scope and often also through the PC behind the USB-I²C adapter, the audio analyser and the TDM interface; the rule holds either way.
- **Phantom into other equipment.** Phantom power can harm some unbalanced line equipment [D, INC-AIN-PB]. Keep phantom off when AA1 drives an input, unless the row says otherwise. Test 3.7 applies phantom to a line output on purpose: use a source that is rated for it, or one you can lose.
- **XLR pin 1 on the bench.** In the Hub, pin 1 is bonded to the chassis at the XLR, and the card has only a capacitor from the shield pin to GND (R501, R601, R701 not fitted) [D, AIN-ORD; AIN-NET]. On the bench, link XLR pin 1 of each XLR lead to card GND (TP1010 or TP1011) so that phantom current has its return path. This is the XLR's pin 1 (shield), not header pin 1 of J501/J601/J701, which is hot: linking header pin 1 to GND shorts the hot leg.
- **Supply limits.** First power-up: 5 V at a 200 mA limit, 12 V at a 0.3 A limit, which is below the eFuse's 0.42 A [D, AIN-TST]. Raise the 12 V limit to 0.8–1.0 A only for 2.12, 5.4a and the stage 7 fault trip: at 0.6 A the supply could limit before the eFuse (0.56 A maximum) trips.
- **Hot-plug.** Never plug the card into a powered slot or breakout. XLR leads may be plugged with phantom on, because that is a design case; outside test 3.9, switch phantom off first.
- **ESD.** Wear a wrist strap on a grounded mat. Run the ESD test 3.8 last, on the engineering card only, and repeat stage 7 on that card afterwards.
- **Heat.** In stage 6, parts reach about 60–70 °C [C, AIN-TST]. Let the card cool before you touch it.
- **Relay fall-back.** If a relay must be fitted by hand: coil + is pin 1 (silk dot); solder at 350 °C or less, 3 s or less per pin [D, AIN-ORD; Omron G6K]. Only a rework technician does this.

## Bring-up: build, logic power and the I²C bus {#sec-tp-stages-a}

### Stage 0: unpowered checks {#sec-tp-s0}

Card as delivered, no power. Readings to GND are taken at TP1010 or TP1011, with the meter's + lead on the rail or pin and − on GND. The expected values hold for this polarity only; with the leads reversed, diodes in the ICs and the boost path conduct and a few hundred ohms is normal, so a reversed reading is not used [C].

Table: Stage 0 unpowered checks {#tab-s0}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 0.1 | Look under magnification. Six 47 µF capacitors C511, C541, C611, C641, C711, C741: pad 1 (+, silk “+”) toward the input connectors at the right edge. Diode and LED bands; U801 pin 1; J101 pin 1 at the front end; no bridges at U801 (WQFN-24, 0.5 mm) and U301 (VQFN-10, 0.45 mm) | as the placement preview: 77 polarised parts, 0 fail | CPL_v3 positions | [D, AIN-TST 0.1; AIN-JLC] |
| 0.2a | 5V_SLOT to GND | ≈ 2.2 kΩ in parallel with the loads; not below 1 kΩ, not open | TP1001 | [D, AIN-TST] |
| 0.2b | 3V3 to GND | ≈ 6.8 kΩ; not below 1 kΩ, not open | TP1002 | [D, AIN-TST] |
| 0.2c | P48 to GND | ≈ 28–30 kΩ [C] (47 kΩ bleeder ∥ 107.5 kΩ P48_OK divider ∥ 402 kΩ regulator divider, a little lower through D302); not below 1 kΩ | TP1006 | [D, AIN-TST]; value [C, INC-AIN-AR] |
| 0.2d | V51 to GND | ≈ 509 kΩ (the R319 / R320 feedback divider); not below 1 kΩ. **Above about 550 kΩ or open: stop, apply no 12 V** (R319 open, @sec-tp-safety) | TP1005 | [D, AIN-TST]; guard [D, AIN-DEC IN-18] |
| 0.2e (new) | 12V_SLOT, 12V_F, 5V_F, 3V3_SLOT to GND | record; not below 1 kΩ. Expected: 12V_SLOT about 530 kΩ (R301 + R302 + R303); 12V_F about 11 kΩ (the 12 kΩ boost UVLO divider R308–R310 in parallel with the 139 kΩ of R306 + R307 and the V51 path); 5V_F about 2.2 kΩ (through R202 to the 5V_SLOT bleeder); 3V3_SLOT very high or open, because it has no bleeder (only U101, U102 and their capacitors), so an open reading passes here | TP1012, TP1004, TP1013, TP1003 | rule of phase A [D, AIN-TST]; expected values [C, AIN-NET; BOM_v3] |
| 0.3 | XLR hot and cold to GND, phantom off | starts at about 4.3 kΩ and rises while the meter charges the 47 µF capacitor; read after it settles (about 25–54 kΩ, depending on the meter); never below 2 kΩ | header pins 1 (hot) and 2 (cold) of J501, J601, J701, = XLR pins 2 and 3 | [C, AIN-TST; INC-AIN-AR] |
| 0.4 | Via in the pad of R902: R434 pin 1 (PH2) to GND, against R404 pin 1 (PH1, same circuit without a via in the pad) | PH2 within 5 % of PH1. Both read the 10 kΩ pull-down in parallel with the transistor's base path, so below 10 kΩ: compare the two, do not use an absolute value. Open or much higher at PH2 means the R902 pin 1 joint is open. Repeat as part of 1.8 | R434.1, R404.1 | [D, AIN-TST; AIN-INS] |
| 0.5 | Parts moved in the last layout pass are present and not tombstoned: C105 (28.80, 13.22), R106 (27.76, 14.98), R801 (36.07, 11.00), C804 (39.50, 19.00), R719 (36.58, 28.00) mm | present, flat | positions shown | [D, AIN-TST; CPL_v3] |
| 0.6 (new) | Relays K501, K601, K701: fitted, flat, all 8 pins soldered; pin 1 (silk dot) is coil + | fitted and soldered; continuity from pin 1 of each relay to TP1001 (5V_SLOT) | relay pin 1, TP1001 | [D, AIN-ORD; AIN-NET] |
| 0.7 (new) | Rating of the six 47 µF capacitors as fitted | the JIERR RV63V47M6X8 of the BOM, a 105 °C part (datasheet: 105 °C, 2000 h) | can marking or the assembler's part record | [D, AIN-INS; JIERR RV series data sheet] |

> [!NOTE] **Relays.** With the revised parts list and placement file (BOM_v3, CPL_v3), JLCPCB fits K501, K601 and K701, either by reflow or by hand after reflow, as the assembly remark asks [D, AIN-ORD]. The bench step is therefore 0.6: check that the relays are fitted, oriented and soldered. The older step “fit the relays by hand after the boost stage” in the bench test plan revision 0.2 no longer applies. A hand fit is a fall-back only, if the board maker declined the relays (@sec-tp-order).

### Stage 1: 5 V and 3.3 V {#sec-tp-s1}

SB1 gives 3V3_SLOT first, then 5 V from PS1 with a 200 mA limit. 12 V is off: on the motherboard the 12 V jumper is open; on the bench PS2 is off [D, AIN-TST].

Table: Stage 1 logic power {#tab-s1}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 1.5 | 3V3_SLOT current from the slot | ≤ 5 mA | SB1 meter; TP1003 | [D, slot standard; AIN-REQ] |
| 1.1 | 5 V current: in-rush and steady, before any write | ≤ 166 mA including in-rush; steady ≤ 50 mA; stop above 60 mA steady. Slot rule: ≤ 0.35 A before the Hub's go | PS1 readout; SC1 current probe on the 5 V lead | [C, AIN-TST 1.1; AIN-CALC]; slot rule [D, AIN-REQ] |
| 1.2 | 3V3 rail | 3.24–3.36 V | TP1002 | [D, TI TPS7A2033; AIN-TST] |
| 1.4 | Supervisor: ramp 5 V slowly down, then up; watch RESET | trips falling at 4.11–4.44 V; releases rising at ≤ 4.57 V | 5 V at TP1001; RESET at R206.1 | [C, INC-AIN-AR: TI ±2 % threshold with the 1 % resistors; AIN-PRE DR4] |

### ID memory and I²C {#sec-tp-id}

Table: ID memory and I²C bus {#tab-s1-id}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 1.7a | Scan the ID bus (J101 pins 27 and 28) | 0x50 (record) and 0x58 (serial) answer | SB1 ID bus | [D, AIN-FW; AIN-TST] |
| 1.7b | Scan the card bus through the I²C buffer U102 (J101 pins 3 and 5) | 0x24 answers (expander: A2 high, A1 and A0 low [C, AIN-NET]); nothing at 0x4C. 0x4E (ADC) answers only after ADC_SHDNZ is released (1.3) | SDA at R103, SCL at R104 | [D, AIN-FW; AIN-TST] |
| 1.9 (new) | Read the 16-byte serial at device 0x58, word address 0x80, and the record area at 0x50; set the word address with an address-only write when changing regions | serial reads; record area as shipped (5.6 restores the byte it tests) | SB1 ID bus | [D, AIN-FW] |
| 5.6 | Last step of phase B, after 5.1 and 1.3. Read one byte of the record area at 0x50 and note it. Write output register 0x03 with bit 6 = 0 first (0x10, as after 1.3), then configuration register 0x07 with bit 6 = 0 (0xAE), so that P1.6 drives low; write the complement of the byte, read it back, then write the noted value back and read it again; set 0x07 back to 0xEE (P1.6 input); try to write the complement again | the write and the restore work only while P1.6 is low; the last write leaves the noted value in place; no other expander output changes | SB1 ID bus | [D, AIN-TST; AIN-DEC IN-07] |

### Expander and default-OFF states {#sec-tp-default}

Table: Expander and default-OFF states {#tab-s1-exp}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 1.8 | Before any write: all expander outputs | PH1–PH3, MIC1–MIC3 and LED1–LED3 low (phantom off, pad IN, LEDs off); PH2 low also confirms the R902 joint (0.4) | PH1–PH3 at R404.1, R434.1, R464.1; MIC1–MIC3 at R502.1, R602.1, R702.1; LED1–LED3 at R921.1, R922.1, R923.1 | design decision D2 of the project lead [D, AIN-REQ; AIN-FW] |
| 5.1 | Write the output registers 0x02 = 0x00 and 0x03 = 0x00 first, then the configuration registers 0x06 = 0x00 and 0x07 = 0xEE (P0.0–P1.0 and P1.4 outputs, the rest inputs [C, AIN-FW pin list]); scope PH1 and K501 pin 8 during the writes; read 0x06 and 0x07 back | no phantom pulse and no relay click at configuration; read-back 0x00 and 0xEE. After a 5 V power cycle they read 0xFF (expander reset) | PH1 at R404.1; K501 pin 8 | [D, AIN-FW §3 and §6; AIN-TST] |
| 1.3 | Set P1.4 high (0x03 = 0x10 [C]); time ADC_SHDNZ | ADC_SHDNZ low while P1.4 is low; rises 12–28 ms after P1.4 goes high | R206.1 or U202.6 | [D, TI TPS3808; AIN-TST] |

## Bring-up: 12 V, boost and phantom {#sec-tp-stages-b}

### 12 V and the eFuse {#sec-tp-efuse}

PS2 at a 0.3 A limit, all phantom off, unless stated.

Table: 12 V input and eFuse {#tab-s2-efuse}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 2.0 (new) | First 12 V power-up: ramp slowly from 0 V to 12.0 V only, SC1 on V51 (TP1005); 5 V on, all phantom off | eFuse turns on at 10.1–10.8 V; V51 never above 53 V (switch 12 V off at once); steady 12 V current at no load ≤ 100 mA, record | TP1012, TP1004, TP1005; PS2 readout | [C, INC-AIN-AR]; 53 V watch [D, AIN-DEC IN-18]; current [E, AIN-TST] |
| 2.1 | Only after 2.3 and 2.4 have passed at 12.0 V: ramp 12 V slowly from 0 V to 17.5 V and back, 5 V on | eFuse turns on at 10.1–10.8 V and turns off for over-voltage at 15.8–17.0 V; record both (nominal 10.45 V and 16.3 V). 12V_OK (TP1014) stays at 5.0 V or less (at most 4.84 V at 17.0 V [C], inside the expander's 5.5 V input rating [D, TI TCA9535]) | 12V_SLOT at TP1012; 12V_F at TP1004; TP1014 | [C, INC-AIN-AR: TI thresholds with the 1 % resistors]; every part on 12V_SLOT and 12V_F is rated above 17.5 V [C, INC-AIN-AR Annex B] |
| 2.2 | Boost start voltage during the ramp | 8.4–9.6 V; hidden by the eFuse UVLO, so V51 rises when 12V_F turns on | TP1005 | [C, AIN-PRE DR3; AIN-CALC §9] |
| 2.12 | PS2 limit 0.8–1.0 A; EL1 on 12V_F, stepped past the eFuse limit | limit 0.42–0.56 A; EFUSE_FLT_N low; retries after ≈ 110 ms; in the Hub, the other slot's 12 V is not affected | TP1004; TP1016; SC1 current probe | [C, AIN-PRE DR5; AIN-CALC §9]; retry [D, AIN-FW] |
| 2.13 | With P48 charged, remove 12 V (boost stops) | V(OUT) − V(IN) of U303 ≤ 0.3 V (D302 conducts) | U303 pin 1 (OUT, P48) against pin 8 (IN, V51): DMM1 (floating) in min/max mode, or the SC1 differential probe; never a scope ground clip on either pin, and not two ground-referenced channels subtracted (their ±2 % gain error is about ±1 V at 47 V) [C] | [D, AIN-DSR; AIN-TST] |

### Phantom boost with and without SYNC {#sec-tp-boost}

Table: Boost converter and phantom rail {#tab-s2-boost}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 2.3 | V51 with no load, then with EL1 at 46 mA | 50.2–51.6 V (window 50.29–51.51 V [C]) | TP1005 | [C, AIN-PRE DR1; INC-AIN-AR] |
| 2.4 | P48, open circuit; record V51 − P48, the regulator headroom | 45.8–48.5 V (window 45.9–48.4 V, 47.15 V nominal [C]); headroom record (at least 1.9 V predicted) | TP1006; TP1005 | [C, INC-AIN-AR]; headroom accepted [D, AIN-DEC IN-18] |
| 2.5 | SYNC off: switching frequency | 325–450 kHz (388 kHz nominal) | TP1007 (scope only) | [C, INC-AIN-AR: TI ±15 % with RT at 1 %] |
| 2.6 | SYNC_400K on; repeat with SYNC enabled before 12 V | locks at 400 kHz; starts in either order | TP1007, TP1009 | [D, AIN-TST; AIN-FW] |
| 2.19 (new) | SYNC at 360 kHz and 440 kHz; duty 37 % and 65 % | locks in each case; P48 45.8–48.5 V | TP1007, TP1006 | slot SYNC range [D, AIN-REQ]; window [C, AIN-CALC §9] |
| 2.7 | Hold SYNC_400K high for 1 s, then low for 1 s | boost free-runs at 325–450 kHz; P48 stays 45.8–48.5 V | TP1007, TP1006 | [D, AIN-TST; AIN-REV B8] |
| 2.8 | Efficiency at 11.7 V input, 46 mA on V51 | ≥ 85 % (calculated 91 %) | PS2 readout; TP1005 and EL1 | [C, AIN-TST; AIN-CALC §8.2] |
| 2.10a1 | SL1 on TP1005, 0 → 45 mA → 0, at 11.7 V and 12.3 V, phantom off; scope AC, averaged over about 10 cycles | dip ≤ 1.5 V; overshoot at release ≤ 1.0 V (1.5 × 0.65 V = 0.98 V, rounded); back within ±0.25 V in ≤ 4.7 ms (computed 1.01 V, 0.65 V, 3.1 ms) | TP1005 | [C, AIN-TST; AIN-CALC boost step model] |
| 2.10a2 | SL1 40 → 46 mA | dip ≤ 0.11 V (computed 71 mV); no more than 1 overshoot ring | TP1005 | [C, AIN-TST; AIN-CALC] |
| 2.10c | Light load 0–15 mA on V51 (fixed resistors at TP1005, rated 2 W or more, or SL1) | no tone in the audio band (listen, or use AA1) and no instability | TP1005; AA1 | [D, AIN-TST] |
| 2.11 | Switch-node ringing at full load | ≤ 80 V peak (FET rated 100 V); if above, fit the snubber R317 + C313 | TP1007 | [D, AIN-TST; Infineon IRLML0100] |
| 2.14 | All phantom off: remove 12 V and time P48 to below 5 V. Then repeat with all three channels on | phantom off: below 5 V within 1.5 s (predicted about 1.0 s); channels on: record (predicted about 5–7 s) | TP1006 | [C, AIN-TST, 47 kΩ bleeder]; predictions [C, INC-AIN-AR] |
| 2.16 | Phantom on, 200 Ω termination (PT1) on the XLR, 20 Hz–20 kHz: P48 noise at the XLR pins | ≤ 30 µVrms common mode; ≤ 10 µVrms differential [T] | XLR pins 2 and 3 to pin 1 | [D, AIN-TST; AIN-REV B1]; differential [T, AIN-REQ] |
| 2.17 | Post-regulator stability: P48 load step 1 → 40 mA with SL1 at TP1006 | no ringing; recovers in < 1 ms | TP1006 | [D, AIN-TST; AIN-REV A1]; fall-back [D, AIN-DEC IN-18] (gate G-REG) |

### Phantom per channel at the XLR {#sec-tp-phantom}

One channel at a time: IN1, then IN2, then IN3. XL1 with pin 1 linked to card GND. Before a channel is switched, its relay is off (line mode) and its ADC channel is powered down [D, AIN-FW §4].

Table: Phantom switching per channel {#tab-s3-phantom}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 3.1 | Set PHx; scope the XLR pins and the ADC pins of that channel | ramp τ ≈ 1.07 s, no overshoot; ADC pins stay 0.97–2.0 V | XLR pins 2 and 3; ADC pins (@tab-probe-pins) | [C, AIN-CALC simulation S1, S2; AIN-TST] |
| 3.2a | Open circuit (PT1 open plug): XLR pin 2 and XLR pin 3 to XLR pin 1 | 45.8–48.5 V, inside 48 ± 4 V of IEC 61938 | XLR pins | [C, INC-AIN-AR]; [D, IEC 61938] |
| 3.2b | 10 mA microphone simulator (PT1) on the channel | P48 rail 45.8–48.5 V; record the XLR pin voltage (about 12–14 V expected [C]) | TP1006; XLR pins | [D, AIN-TST short-form list]; limit [C, INC-AIN-AR; D, TI TPS7A4001] |
| 3.2c | Short each leg to XLR pin 1 in turn, DMM1 in series, the same range and leads for both legs | ≤ 7.2 mA per leg (at most 7.15 mA predicted); hot and cold currents within 0.4 % of each other | DMM1 | [C, AIN-PRE DR8; INC-AIN-AR]; matching [D, AIN-REQ; IEC 61938] |
| 3.6 | Gate-source voltage of the phantom switch when on | −9.4 V to −10.4 V (calculated −9.5 to −10.4 V over the P48 window) | Q401, Q431, Q461 pin 1 to pin 2, with DMM1 (floating) only: pin 2 is P48, so never a scope ground clip | [C, AIN-PRE DR7; INC-AIN-AR] |
| 3.5 | Phantom off with a microphone connected | ADC pins 1.1–1.5 V. At these voltages the BAT54S clamps (to GND and to 3.3 V) are far from conducting, so this reading also shows that no clamp current flows | ADC pins | [C, AIN-CALC simulation S4] |
| 2.15 | Phantom off, lead open: time for XLR pins 2 and 3 to fall below 5 V; record the decay curve | below 5 V within 14 s; target 10 s [T]; predicted 11–13 s [C] | XLR pins 2 and 3 | [C, INC-AIN-AR]; target [T, AIN-REV B2]; accepted [D, AIN-DEC IN-18] |
| 2.9 | 12 V current with all three channels on, switched as in 5.2: into 10 mA microphone simulators; then into shorted legs | ≤ 0.25 A in both cases, the slot budget; record both (predicted about 0.179 A and about 0.242 A with the R411, R441, R471 bleeders). Refer a reading above 0.18 A with the simulators to the design team: it is above the ID-record busy value | DMM1 in the 12 V lead, or a calibrated PS2 readout | budget [D, AIN-REQ]; predictions [C, INC-AIN-AR]; ID record [D, AIN-CALC §8.4] |
| 5.2 | Firmware switches PH1, PH2, PH3 one at a time, the next only after the previous one has settled (at least 1.5 s apart), into shorted legs | 12 V peak ≤ 0.25 A; firmware keeps the order and spacing (a mandatory requirement) | SC1 current probe on the 12 V lead | [D, AIN-REQ; AIN-FW §4; AIN-DEC IN-18] |

> [!NOTE] **Test 2.10b is not run on v1.0.0-rc.1.** The Bode plot needs R319 lifted, which recreates the open-loop case of the review (B7); with only two cards it was dropped [D, AIN-DEC IN-18]. The load steps of 2.10a are the loop evidence for v1.0.0-rc.1.

> [!NOTE] **Test 3.2b.** The bench test plan puts “≥ 40 V at 10 mA” beside the XLR readings, but its short-form pass list places the 40 V on P48. At the XLR pins the limit cannot hold: the feed pair is about 3.39 kΩ per channel, so 10 mA gives about 12–14 V there [C]. On the P48 rail, 40 V would pass a regulator that has dropped out. At about 12 mA in all (the simulator, the channel bleeder and the dividers) the regulator is far inside its 50 mA range, where TI's 2.5 % accuracy holds over line, load and temperature [D, TI TPS7A4001], so this plan applies the regulated window, 45.8–48.5 V, to P48 and records the pin voltage [C].

> [!NOTE] **Test 2.15.** Each XLR pin discharges through its 47 µF capacitor, the 47 kΩ bleeder, the feed pair and the input network: the time constant is 4.8–5.0 s with nominal capacitors, so the pins need about 11 s to fall below 5 V, and up to about 13 s with capacitors at +20 % [C, INC-AIN-AR]. The 10 s target [T] is not met by the calculation. This was accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18]: the pass limit is 14 s, so that a good card passes, and the safety rule is to wait 15 s and measure (@sec-tp-safety). The next version lowers the bleeders to about 33 kΩ.

> [!NOTE] **Test 2.9.** The three channel bleeders draw about 1 mA each from P48 whenever a channel is on, which adds about 15 mA at 12 V in both cases [C, INC-AIN-AR]. The prediction for all legs shorted, about 0.242 A, leaves about 3 % to the 0.25 A budget; the margin was accepted for v1.0.0-rc.1, with the staggered phantom start as a mandatory firmware requirement [D, AIN-DEC IN-18]. The measured values go into the ID record (@sec-tp-data).

### Supply-sense flags and the rail-sense fault {#sec-tp-sense}

Table: Supply-sense flags and fault response {#tab-sense}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 2.18a (new) | 12 V in range: 12V_OK | 3.23–3.51 V at 11.7–12.3 V (3.37 V at 12.0 V); reads 1 at the expander (logic high from 2.31 V) | TP1014; expander input port P1.1 | [C, INC-AIN-AR: 1 % resistors] |
| 2.18b (new) | P48 in range: P48_OK | 3.14–3.45 V (3.29 V nominal); reads 1 at P1.2 | TP1015 | [C, INC-AIN-AR] |
| 2.18c (new) | eFuse not tripped: EFUSE_FLT_N | high; reads 1 at P1.5 | TP1016 | [D, AIN-FW] |
| 2.18d (new) | Toggle 12 V: INT_N | low while an input change is unread; releases after the input port is read | U103 pin 4 | [D, AIN-REQ; TI TCA9535] |
| 5.4a | Phantom on, PS2 limit raised to 0.8–1.0 A: a 0.6 A load (EL1) on 12V_F at TP1004, after the eFuse, trips the eFuse | firmware switches all phantom off and reports a phantom supply fault; no automatic re-enable after the eFuse retries | TP1016; PH1–PH3 at R404.1, R434.1, R464.1 | [D, AIN-FW §4; AIN-TST] |
| 5.4b | Phantom on, P48_OK pulled to GND: link TP1015 to TP1010 (R324, 100 kΩ, limits the current to about 0.47 mA [C]). Fit the link only with 12 V off and after TP1005 (V51) and TP1006 (P48) both read below 5 V (they take seconds to discharge; @sec-tp-safety), with an insulated micro-hook lead; remove it the same way. TP1015 is 4–6 mm from TP1005 and TP1006 [D, CPL_full], and a slipped hook would put 47–51 V on an expander pin | same response as 5.4a | TP1015; PH1–PH3 | [D, AIN-FW §4] |
| 5.4c | 12 V removed (12V_OK low) | phantom reported unavailable; it stays off when 12 V returns, until the user re-enables it | TP1014; PH1–PH3 | [D, AIN-FW §2, §4] |

> [!NOTE] P48_OK reads “OK” from about 33 V, because the expander's input threshold is 0.7 × 3.3 V. A sagging rail between 33 V and 44 V is not detected [C, AIN-REV Q8]. The design team accepted this for v1.0.0-rc.1.

## Bring-up: relays, converter, TDM and audio {#sec-tp-stages-c}

### Pad relays {#sec-tp-relay}

Table: Pad relays {#tab-relay}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 4.9a (new) | Set MIC1, MIC2, MIC3 high one at a time | relay pulls in; 5 V current rises by about 21.1 mA (coil 237 Ω); must-operate voltage ≤ 4.0 V | PS1 readout; K501, K601, K701 pin 8 low | [D, Omron G6K; AIN-DSR] |
| 4.9b (new) | Contact resistance, phantom off and the 15 s wait: first read DC volts across each contact pair (below 0.1 V), then ohms. Common to padded (pins 6–7, 3–2) with the relay off; common to direct (pins 6–5, 3–4) with it on. DMM1 4-wire at 10 mA or less and 1 V or less open circuit. Keep the clips off pin 1 (coil +, 5V_SLOT), which sits next to pin 2 | ≤ 100 mΩ each (the maker's rating, measured at 10 mA, 1 V DC). The pairs closed at rest come from Omron's G6K drawing; the netlist confirms 7/2 = padded and 5/4 = direct, and this step shows which pair is closed at rest [E] | relay pins, 4-wire | [D, Omron G6K; AIN-DSR; AIN-NET] |
| 4.8 | Pad switching with signal present, using the firmware sequence: channel off, relay, gain, channel on | no click above −60 dBFS; mute ≤ 60 ms | TDM capture | [C, AIN-FW §5; AIN-TST] |

### ADC set-up and TDM output {#sec-tp-tdm}

The set-up follows the firmware brief: P1.4 high, wait 2 ms or more, wake write P0_R2 = 0x81, wait 10 ms or more, then the set-up registers with TX_FILL Hi-Z, input impedance 10 kΩ and INCAP_QCHG 50 ms, and PWR_CFG last [D, AIN-FW §3].

Table: ADC set-up and TDM output {#tab-tdm}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 4.10a (new) | After the wake write: AREG and VREF | record; nominal 1.8 V and 2.75 V; tolerance OPEN | U801 pin 2, pin 3 | [D, TI TLV320ADC5140] |
| 4.10b (new) | Read back the set-up registers | as written | HOST | [D, AIN-FW §3] |
| 5.5a | TDM 8 × 16 bits at BCLK 6.144 MHz, then 8 × 32 bits at 12.288 MHz, a known tone on each input | 0 bit errors in 30 min; DOUT Hi-Z outside slots 0–3 | R108.1; J101 pin 38 | [D, AIN-TST; AIN-FW]; error-count method OPEN |
| 5.5b (new) | At 12.288 MHz: DOUT output delay after the launching BCLK edge, at the slot pins | ≤ ≈ 49 ns (predicted about 33 ns or less [C]) | J101 pin 38 against pin 12 | [D, AIN-REQ, slot standard]; prediction [C, INC-AIN-AR] |

> [!NOTE] **Test 5.5b.** The motherboard design gives its DIN load at the slot pin as about 10 pF [E, AIN-DEC IN-18]. With the card's own pin and trace the analysis report computes about 33 ns or less against the 49 ns budget [C, INC-AIN-AR], so 12.288 MHz is expected to work. Measure in the Hub; 5.5b stays the check before the ID record offers 12.288 MHz. If it fails, the card offers only 8 × 16 at 6.144 MHz (gate G-TDM).

### Audio performance {#sec-tp-audio}

Phantom off, line mode, 1 kHz, ADC gain 0 dB, unless the row says otherwise. Levels are read from the TDM capture.

Table: Audio performance {#tab-audio}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 4.1 | AA1 source 50 Ω or less. +24 dBu at 1 kHz in line mode (pad IN); then a 0 dBu tone at 1 kHz, gain 0 dB, read in both modes | +24 dBu reads −6 to −10 dBFS (calculated −7.4 to −8.6 dBFS [C]); the mic-mode reading minus the line-mode reading is 21.4–22.1 dB [C]. The pad divider alone gives 21.9–22.0 dB; the input loads the source more in mic mode, so the source impedance lowers the difference a little (about 21.65–21.8 dB with a 50 Ω source), and a higher source impedance can fail this step. The loss of about 1.5–2.5 dB into the converter pin (as in 4.16) is common to both modes; the −23.2 to −24.4 dB figure is the line-mode loss from the XLR to the pin | TDM capture | [C, AIN-PRE DR11; AIN-CALC §9]; mode difference [C, INC-AIN-AR, from the BOM values] |
| 4.16 (new) | Mic mode, gain 0 dB, AA1 source 50 Ω or less: input level at the XLR for 0 dBFS | record; expected about +9.7 to +10.7 dBu [C]: the ADC full scale, 2 Vrms = +8.2 dBu at the pins, plus 1.5–2.5 dB loss in the input chain (R2 into the converter input of 7–13 kΩ per pin). The target is at least +6 dBu before clipping [T] | TDM capture | [T, AIN-REQ]; [C, INC-AIN-AR] |
| 4.2 | THD+N at 1 kHz, +4 dBu, line mode, 20 Hz–20 kHz bandwidth, TDM at 8 × 32, AA1 source 50 Ω or less; repeat at a 600 Ω source and record | ≤ −70 dB at the low-impedance source; 600 Ω record. Then one reading at TDM 8 × 16 (6.144 MHz), the release-1 format, at the 50 Ω source: record it as the release figure; expected about −69.5 to −70.7 dB, at the target with no margin [C] | AA1 | [D, AIN-REQ, Phase 2 gate]; method [C, this plan] |
| 4.3 | THD at 20 Hz; THD at 1 kHz with the card at 55 °C; TDM at 8 × 32 as 4.2 | record 20 Hz (predicted −73 dB [C]); ≤ −70 dB at 55 °C (predicted −87 dB [C]) | AA1; TH1 | [D, AIN-REQ]; predictions [C, AIN-CALC §8.6] |
| 4.4 | Low-frequency response | −3 dB point ≤ 20 Hz; ≥ −0.8 dB at 40 Hz (predicted about −2.4 dB to −2.6 dB at 20 Hz) | AA1 | [C, AIN-TST; AIN-CALC §3, §8.2] |
| 4.12 (new) | High-frequency response, relative to 1 kHz | within ±0.5 dB up to 20 kHz | AA1 | [T, AIN-REQ] |
| 4.11 (new) | Gain 0–42 dB in 1 dB steps, each channel | record each step; channel-to-channel match record (0.1 dB typical [D]); step tolerance OPEN | TDM capture | [D, TI TLV320ADC5140] |
| 4.13 (new) | CMRR: 1 Vrms common mode at 50 Hz and 1 kHz, in both modes, converter gain 0 dB in both and TDM 8 × 32 (at the mic-mode default of 42 dB the 50 Hz residue could clip the converter) | mic mode ≥ 60 dB at 1 kHz [T]; line mode ≥ 50 dB at 1 kHz [T]; record 50 Hz (worst case 34 dB in mic mode [C]) | AA1; TDM capture | targets [T, AIN-REQ; AIN-DEC IN-07]; method and 50 Hz [C, AIN-REV B3] |
| 4.14 (new) | Crosstalk: drive one input, read the other three | ≤ −80 dB; test frequency OPEN (record 1 kHz) | TDM capture | [T, AIN-REQ] |
| 4.5 | Noise: inputs terminated with 150 Ω, gain 42 dB, phantom on and synced, then off | phantom adds ≤ 1 dB; no 400 kHz products in band | TDM capture | [C, AIN-CALC §8.3; AIN-TST] |
| 4.15 (new) | Equivalent input noise at 42 dB, A-weighted | record; expected about −111 dBu | TDM capture | [D, AIN-REQ decision D1] |
| 4.6 | Mic mode, phantom on, condenser microphone of 10 mV/Pa at 94 dB SPL | ≈ −6 dBFS at 42 dB; tolerance OPEN | TDM capture | [C, AIN-TST] |
| 4.7 | Headset input IN4 with MICBIAS on; then short the mic contact to its ground and release; then read the plug-detect bit HS_DET (expander P1.3) with no plug, and with J801 pin 3 linked to pin 2 | bias at the plug 2.2–2.6 V; audio present; no damage, bias returns after the short; HS_DET reads 1 with nothing on pin 3 (R804 pull-up) and 0 with the link; its meaning with a plug depends on the socket wiring (OPEN) | J801 pin 1 to pin 2; MICBIAS at R802.1 | [D, AIN-TST; AIN-REQ use case 10] |

> [!NOTE] **Test 4.2.** In line mode a +4 dBu tone reaches the converter at about −27.4 to −28.6 dBFS (pad −23.2 to −24.4 dB, full scale +8.2 dBu) [C]. With 16-bit samples the quantisation noise alone is about −98 dBFS, so THD+N could not be better than about −69.5 to −70.7 dB, the limit itself [C]. 4.2 and 4.3 are therefore run with TDM at 8 × 32, where the converter's own noise sets the floor: SNR 102 dB minimum, 107 dB typical, A-weighted, at 0 dB gain [D, TI TLV320ADC5140], which gives about −71 to −78 dB THD+N from noise alone [C; about 2 dB added for the unweighted band, E]. The TVS distortion estimate, about −75 dB, holds for a 600 Ω source [C, AIN-CALC §8.6]; a line source of 50 Ω or less is the pass case, and 600 Ω is recorded. The requirement names THD (INC-AIN-DS); this plan keeps the stricter THD+N.

> [!NOTE] **Test 4.13.** The analysis report's worst case for line mode (pad IN) is about 40 dB (39.1–40.5 dB) with the fitted parts [C, INC-AIN-AR], below the ≥ 50 dB target [T]. The target stays, and the gap was accepted for v1.0.0-rc.1 [D, AIN-DEC IN-18]. A typical card is expected to do about 10 dB better than the worst case [E, AIN-REV B3]. Record the result on both cards; it sets the next-version pad retune (gate G-CMRR).

## Bring-up: fault cases, heat, LEDs and ESD {#sec-tp-stages-d}

### Fault cases {#sec-tp-faults}

Table: Fault cases {#tab-faults}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 3.3 | Mic mode, phantom on: XL1 shorts hot (XLR pin 2) to XLR pin 1, then releases | ADC pin ≥ −0.30 V at all times (simulated −0.218 V); on release, record the highest value: no higher than the measured 3V3 at TP1002 + 0.3 V, the converter's absolute maximum (3.6 V at a 3.30 V rail; by calculation the clamp can reach about 3.54 V at 25 °C, INC-AIN-DS limitation 9) | ADC pins of that channel; probe ground on a short spring to pin 1 (GND) of the BAT54S at that pin (D513 / D543 for IN1, D613 / D643, D713 / D743), not a long lead to TP1010: the 82 mV margin is smaller than the bounce of a long ground lead | [D, TI absolute maximum; C, AIN-CALC simulation S3] |
| 3.4 | Same in line mode (pad IN) | ADC pin ≥ −0.30 V, and on release no higher than the measured 3V3 + 0.3 V; node A: record the lowest value | ADC pins, with the short ground spring of 3.3; node A (@tab-probe-pins) | [D, AIN-TST; AIN-CALC §9]; node A limit OPEN |
| 3.7 | Phantom into a line output, in line mode (pad IN): +24 dBu sine at 1 kHz from a phantom-tolerant source, phantom on; then the same with phantom off. Never in mic mode: +24 dBu would drive the input clamps continuously | no damage; level as in 4.1; record THD+N in both cases: a rise with phantom on points to TVS leakage (the SMBJ58CA sees about 98 % of its standoff [C, INC-AIN-AR]) | TDM capture; AA1 | [D, AIN-REQ use case 7; AIN-TST]; leakage check [D, AIN-DEC IN-18] |
| 3.9 (new) | Phantom on: plug and unplug, live at the XLR, an open lead, a shorted lead and a lead that shorts XLR pin 2 or 3 to XLR pin 1 | no damage; the other channels stay inside their limits; 12 V ≤ 0.25 A | PS2 readout; TDM capture | [D, AIN-REQ use case 6] |
| 3.10 (new) | Engineering card: 1,000 hot-to-pin-1 short events in mic mode, at least 3 s apart so that the 47 µF capacitor recharges each time (about five time constants through the feed and the input network, about 2 s [C]), then 4.9b again, with the method of 4.9b | contacts still ≤ 100 mΩ; pulse rating not published by the relay maker (OPEN) | relay pins, 4-wire | [D, Omron G6K]; method [D, AIN-REV Q4] |
| 1.6 | Slot power removed while the clocks run: 3V3_SLOT on, 5 V off with 5V_SLOT left open (SB1 switch off, no discharge path: the worst case for back-feed), 12 V off, BCLK at 12.288 MHz and WS clocking; INT_N, SYNC and slot I²C driven | back-feed ≤ 0.5 mA; card 3V3 stays below 0.3 V; record ID_WP: the slot 3.3 V reaches the unpowered expander through R101 + R102, at most about 0.3 mA [C] | TP1002; current into each line; ID_WP at R102 pad 2 | [D, AIN-TST; slot standard; AIN-REV B4] |
| 1.6b (new) | As 1.6, with 12 V on and all phantom off (a 5 V fault while 12 V stays on) | record the card 3V3, 12V_OK and P48_OK; refer a 3V3 above 0.3 V to the design team. The two sense dividers can push at most about 0.12 mA and 0.48 mA into the unpowered expander [C]; TI gives no input rating at VCC = 0 (OPEN) | TP1002, TP1014, TP1015 | [C, INC-AIN-AR]; [D, TI TCA9535] |
| 5.3 | Phantom on one channel, off on the others: 5 V dips of 4 ms, 50 ms and 110 ms to 0 V (also to 1 V, 2 V and 3 V); then 5 V off for 3 s | During each dip: ADC held in shutdown (RESET low); the channel that was on stays on, because its switch gate discharges with a time constant of about 1.1 s (PH_SWx stays at P48 [C]); the channels that were off stay off. With the Hub firmware running: within one poll period it detects the converter reset, switches every phantom channel off, sets the converter up again and switches the channel back on from the stored settings with the staggered start; record the time [D, AIN-DEC IN-20]. After each dip, record the card 3V3 minimum, whether the expander was reset (0x06/0x07 read 0xFF) and the state of each channel. With 5 V off for 3 s: phantom off within about 2 s, and it stays off when 5 V returns, until the user re-enables it | R206.1; R404.1, R434.1, R464.1; R411.1; TP1002 | [D, AIN-TST]; depths [D, AIN-REV B5]; gate time constant [C, INC-AIN-AR]; expander reset [D, TI TCA9535] |
| 5.3b (new) | All three channels on, in the order of 5.2. Lower the 5 V slowly to 4.0 V, below the supervisor's lowest trip of 4.11 V, and hold it for 20 s. Then switch PH1–PH3 off through the expander, and only then restore 5.0 V, so that the three channels do not restart together | while held: RESET low; phantom off on all three channels: XLR pins 2 and 3 below 5 V at the end of the 20 s (the decay takes 11–13 s [C]). Record the base of Q402, Q432 and Q462 (about 0.3 V expected: the supervisor's low output plus the BAT46W drop [E]) and the bench temperature, and again with the card at 55 °C if the 4.3 run is done; refer any base above 0.45 V to the design team | base at R404, R434, R464 pin 2; RESET at R206.1; XLR pins 2 and 3 | [D, AIN-DEC IN-21]; decay [C, INC-AIN-AR] |
| 5.8 (new) | Fast 5 V loss (SB1 switch off, or the port eFuse trip in the Hub) | ADC_SHDNZ low at least 100 µs before 3V3 starts to fall | R206.1 against TP1002 | [D, TI TLV320ADC5140; AIN-REV Q1] |

### Thermal at a 35 °C room {#sec-tp-heat}

Closed Hub box in a 35 °C room, fan on, 1 hour, all phantom legs shorted and all relays on [D, AIN-TST]. Take case temperatures with TH1; estimate junction temperatures from the case temperature and the power, with the datasheet's thermal data.

Table: Stage 6 thermal {#tab-heat}

| Step | Part | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 6.1 | U303 TPS7A4001 post-regulator | Tj ≤ 115 °C (calculated 68 °C) | U303 case | [C, AIN-TST]; rule [D, AIN-REQ use case 11] |
| 6.2 | Boost FET Q302, diode D301, inductor L301 | at least 10 K below each rating (calculated ≤ 60 °C case) | case of each | [C, AIN-TST]; rule [D, AIN-REQ] |
| 6.3 | 47 µF capacitors C511, C541, C611, C641, C711, C741 | ≤ 55 °C case (life ≥ 14.6 years at 12 h a day [C]) | case of each | [C, AIN-TST] |
| 6.4 | U201 TPS7A2033 3.3 V regulator | Tj ≤ 115 °C | U201 case | [C, AIN-TST] |
| 6.5 (new) | Every other part, by infrared scan | at least 10 K below its datasheet rating | whole card | [D, AIN-REQ use case 11] |

### Light-pipe LEDs {#sec-tp-led}

Table: Light-pipe LEDs {#tab-led}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 5.7 | Set LED1, LED2, LED3 with phantom on each channel; in the Hub, check the panel | the light of LED901 and LED902 reaches the panel through the light pipes; the IN3 panel LED on J902 lights, + on pin 1 | panel; J902 | [D, AIN-TST; AIN-DEC IN-11; AIN-ORD] |
| 5.9 (new) | LED current from the voltage across the 470 Ω resistors; for R923, the IN3 panel LED must be plugged into J902 (pin 1 = +), or R923 reads 0 V | 2–5 mA (the design rule); predicted 2.3–3.2 mA, a little lower (down to about 2.0 mA) with the expander's output drop | across R921, R922, R923 | [C, AIN-PRE DR9]; output drop [E, TI TCA9535] |

The LEDs show the phantom command, not the measured voltage [D, AIN-PRE]. A phantom supply fault is reported by the firmware (5.4).

### ESD, last {#sec-tp-esd}

Table: ESD {#tab-esd}

| Step | Do | Pass limit | Where to probe | Source |
|---|---|---|---|---|
| 3.8 | Engineering card in the Hub, after every other test: ±8 kV air and ±4 kV contact on the XLR pins and shells and on the headset jack | no damage, no latch-up; audio recovers; stage 7 passes afterwards | ESD1 at the panel connectors | [D, AIN-REQ; AIN-TST] |

## Production test, every card (stage 7) {#sec-tp-production}

About 5 minutes per card [E, AIN-TST]. INC-AIN-BG cites this table.

Table: Production test per card {#tab-prod}

| Step | Check | Pass limit | Source |
|---|---|---|---|
| 0.2 | Supply rails to GND, unpowered, meter + on the rail: 5V_SLOT, 3V3, P48, V51, 12V_SLOT, 12V_F, 5V_F, 3V3_SLOT | none below 1 kΩ; none open except 3V3_SLOT, which has no bleeder and may read open; V51 (TP1005) about 509 kΩ, stop above 550 kΩ | [D, AIN-TST]; V51 guard [D, AIN-DEC IN-18]; 3V3_SLOT [C, AIN-NET] |
| 1.2 | 3V3 at TP1002 | 3.24–3.36 V | [D, TI TPS7A2033] |
| 1.7, 1.9 | After 5.1 and 1.3 (0x03 = 0x10): bus scan; ID record checksum | 0x24, 0x4E, 0x50, 0x58 answer; checksum correct once the Hub firmware has written the record (a new memory reads 0xFF: write the record first, INC-AIN-BG) | [D, AIN-FW] |
| 2.3, 2.4 | V51 at TP1005; P48 at TP1006, no load | 50.2–51.6 V; 45.8–48.5 V | [C, INC-AIN-AR] |
| 3.2 | Phantom per channel, one channel at a time, with the three PT1 fixtures of 3.2a–c: open plug, 10 mA microphone simulator, each leg shorted to XLR pin 1 through DMM1; phantom off and the 15 s wait before each lead change | XLR pins 45.8–48.5 V open; P48 45.8–48.5 V with the 10 mA simulator; ≤ 7.2 mA into each shorted leg | [C, INC-AIN-AR; D, AIN-TST] |
| 4.1 | One tone per input: +24 dBu at 1 kHz in line mode; 0 dBu at 1 kHz, gain 0 dB, in mic mode | line mode −6 to −10 dBFS (calculated −7.4 to −8.6 dBFS [C], with about ±1.5 dB for the generator and the converter gain [E]); mic mode −8 to −12 dBFS (calculated −9.6 to −10.6 dBFS [C]); a silent or open channel fails | [C, AIN-PRE DR11; INC-AIN-AR] |
| 5.4 | eFuse trip with a 0.6 A load on 12V_F (TP1004, after the eFuse), PS2 limit 0.8–1.0 A, on the bench | all phantom off and reported; no automatic re-enable | [D, AIN-FW] |

Store the results with the ID serial read at 0x58 [D, AIN-TST], and write the measured 5 V and 12 V currents into the ID record (@sec-tp-data).

## Bench gates {#sec-tp-gates}

These gates answer what the design files could not. They are run once per design, on at least one card. Each has a fall-back.

Table: Bench gates {#tab-gates}

| Gate | Steps | Pass | Fall-back |
|---|---|---|---|
| G-BUILD | 0.4, 0.6, 1.8 | R902 joint good; relays fitted and oriented | rework the joint or fit the relays by hand (rework technician) [D, AIN-ORD] |
| G-BOOST | 2.3–2.8, 2.10a, 2.10c, 2.11 | as the rows | snubber R317 + C313 (470 pF 250 V [D, AIN-DEC IN-15]; R317 value OPEN), fitted by a rework technician; compensation change by the design team (next version) |
| G-REG | 2.4, 2.13, 2.17 | as the rows | a card that rings in 2.17 waits for the next version, or a third party fits more output capacitance; the project does no hand rework [D, AIN-DEC IN-18]. Next version: 390 kΩ top resistor or a higher V51, and the reverse diode across U303 (D302) sized for a V51 short [D, AIN-DEC IN-18] |
| G-SYNC | 2.6, 2.7, 2.19 | locks; free-runs when stuck | card asks for no SYNC in its ID record; it works without SYNC [D, AIN-FW] |
| G-EFUSE | 2.12 | limit 0.42–0.56 A; the other slot's 12 V not affected | lower the eFuse limit to about 0.30–0.35 A [T, AIN-REV B9] |
| G-PHANTOM | 3.1, 3.2, 2.9, 2.15, 5.2 | as the rows | Next version: bleeders of about 33 kΩ for 2.15, with the 12 V budget checked again [D, AIN-DEC IN-18]; the others by design team decision |
| G-NOISE | 2.16, 4.5 | as the rows | RC filter per channel at PH_SWx, for example 100 Ω + 10 µF 63 V (next version) [D, AIN-REV B1] |
| G-THD | 4.2, 4.3, 3.7 | ≤ −70 dB; no THD+N rise with phantom on in 3.7 | node A clamp SMF6.5CA or SMF7.0CA with lower leakage [D, AIN-REV Q2]; next version: 64 V standoff TVS at the connector [D, AIN-DEC IN-18] |
| G-CMRR | 4.13 | targets met | record the measured value; the next version retunes the pad network [D, AIN-DEC IN-18]; the review's options were a 10–22 kΩ discharge resistor and tighter coupling capacitors [D, AIN-REV B3] |
| G-RELAY | 4.9, 3.10 | ≤ 100 mΩ after 1,000 events | ask the relay maker; design team decision [D, AIN-REV Q4] |
| G-TDM | 5.5 | 0 errors; delay ≤ 49 ns | motherboard DIN load about 10 pF [E, AIN-DEC IN-18], so 12.288 MHz is expected to work; 5.5b stays the check before the ID record offers 12.288 MHz. Fall-back, as a note: offer only 8 × 16 at 6.144 MHz (format mask bit 0, not bit 2) [D, AIN-FW] |
| G-BROWN | 1.6, 1.6b, 5.3, 5.3b, 5.8 | as the rows | larger 3V3 hold-up or a higher supervisor threshold, which must stay ≤ 4.73 V rising [D, AIN-REV Q1] |
| G-HEAT | 6.1–6.5 | as the rows | design team decision (none defined yet) |
| G-ESD | 3.8 | no damage | design team decision (none defined yet) |

## Coverage {#sec-tp-coverage}

Table: What each requirement or risk is tested by {#tab-coverage}

| Requirement or risk | Steps |
|---|---|
| Built as designed: polarity, relays, R902 via in the pad, moved parts | 0.1, 0.4, 0.5, 0.6, 0.7, 1.8 |
| 5 V budget before the go; 3V3_SLOT ≤ 5 mA | 1.1, 1.5 |
| 3.3 V rail and supervisor | 1.2, 1.4, 1.3, 5.3b |
| ID memory and write protection | 1.7a, 1.9, 5.6 |
| Card I²C bus and addresses | 1.7b, 5.1 |
| Phantom OFF, pad IN and LEDs off after any reset | 1.8, 5.1, 5.3, 5.3b, 5.4 |
| 12 V input protection (a V51 short is not part of this plan for v1.0.0-rc.1: known limitation) | 2.0, 2.1, 2.12, 2.13 |
| Boost and post-regulator: voltage, headroom, sync, load step, ringing | 2.2–2.11 (without 2.10b), 2.14, 2.17, 2.19 |
| P48 to IEC 61938 at the XLR, ≤ 10 mA per microphone | 3.1, 3.2, 3.6 |
| 12 V budget 0.25 A with staggered phantom | 2.9, 5.2, 3.9 |
| Phantom supply faults reported, no automatic re-enable | 2.18, 5.4 |
| Phantom noise and the 400 kHz boost | 2.16, 4.5 |
| Pad relays | 4.8, 4.9, 3.10 |
| TDM formats and timing | 5.5 |
| Audio: level, gain, response, distortion, CMRR, crosstalk, noise | 4.1–4.7, 4.11–4.16 |
| Fault cases: short, line source and TVS leakage, live plugging, brown-out, back-feed | 3.3, 3.4, 3.7, 3.9, 1.6, 1.6b, 5.3, 5.8 |
| Every part 10 K below its rating at a 35 °C room | 6.1–6.5 |
| Panel indication of phantom | 5.7, 5.9 |
| ESD at the XLR and the headset jack | 3.8 |

## Characterisation plan {#sec-tp-charac}

Most rows are pass or fail. A few quantities are measured over a range on card 1, and again on card 2 where marked, because they decide a design question rather than a single card. @tab-charac lists them.

Table: Characterisation on the first cards {#tab-charac}

| Quantity | Steps | Conditions | Repeats | What it decides |
|---|---|---|---|---|
| P48, V51 and the regulator headroom | 2.3, 2.4 | 12 V at 11.7, 12.0 and 12.3 V; no load and 46 mA; room and stage 6 | 3 readings each, both cards | the next-version setpoint (390 kΩ or a higher V51) [D, AIN-DEC IN-18] |
| Boost load step | 2.10a1, 2.10a2 | 11.7 V and 12.3 V; scope averaged over about 10 cycles | 3 steps each | the loop evidence for v1.0.0-rc.1, without a Bode plot |
| Discharge curves | 2.14, 2.15 | phantom off and channels on; each channel | 1 curve per case, both cards | the next-version bleeder value |
| 12 V current | 2.9, 5.2 | microphone simulators and shorts; staggered start | 3 readings, both cards | the ID-record busy and peak values |
| CMRR | 4.13 | 50 Hz, 1 kHz and 10 kHz; both modes; each channel | 3 readings, both cards | the next-version pad retune |
| THD+N with phantom | 3.7, 4.2, 4.3 | phantom on and off; 20 Hz, 1 kHz; 25 °C and 55 °C | 3 readings | TVS leakage; the next-version TVS |
| TDM delay | 5.5b | 12.288 MHz, in the Hub | 1 reading per slot | whether the ID record offers 12.288 MHz |

A reading that is repeated is reported as the mean with the lowest and highest value.

## Data management {#sec-tp-data}

- **No results here.** No measurement exists yet. Results go into the test report INC-AIN-TR-001 and into the logs of Annex A.
- **File names.** Keep scope captures, analyser files and logs as `<test number>-<yyyymmdd>-<hhmm>-<card label>`, for example `2.10a1-20261220-1430-AIN-1`, with the test report.
- **Sidecar.** Each capture has a short text file with the same name: card label, ID serial, step, instrument model and serial, calibration date, settings (range, probe, averaging, bandwidth), room temperature and the tester's initials.
- **Raw data.** Keep the raw export (CSV or the instrument's own format) as well as any picture; the test report quotes the values from the raw data, not from a picture.
- **Scripts.** Any script that records or analyses data is kept with the test report and named in its sidecar files, with its version.
- **ID record.** After stage 7, write the measured 5 V and 12 V currents into the power fields of the ID record [D, AIN-FW §7].

## Entry and exit criteria, deviations, responsibilities {#sec-tp-exit}

- **Entry.** A card enters stage 1 only after stage 0 has passed, including 0.2d; phase C only after phase B; phase D only after phase C; stage 3.8 only after all other tests.
- **Pass per card.** Every row of the phases A–E and of stage 7 inside its limit; rows marked “record” do not decide a pass.
- **Gates** are recorded once per design (@tab-gates). A failed gate stops further cards of this revision until the design team decides the fall-back.
- **Exit.** The design can be called released when all gates pass and the test report is approved by the project lead. The known limitations accepted for v1.0.0-rc.1 (@sec-tp-diffs; INC-AIN-AR) do not block the exit; their bench results are reported.
- **Deviations.** A changed limit, a skipped step or a changed order is a deviation: write it in the test report with the reason and the design team's agreement before the result is used.
- **Responsibilities.** The tester runs the steps and fills in the logs. The design team reviews every failed row, every deviation and every gate. Kyriakos Liarakos (project lead) approves the test report. Rework is done only by a rework technician.

## Differences from the earlier sources {#sec-tp-diffs}

Table: Corrections against the bench test plan revision 0.2 and the other sources {#tab-diffs}

| Item in the earlier text | Value used here | Why |
|---|---|---|
| Relays fitted by hand after the boost stage (bench test plan 0.1 and phase “hand-fit” [AIN-TST]; order notes §2 [AIN-ORD]; decision IN-05 [AIN-DEC]) | 0.6: check that JLCPCB fitted them; a hand fit is a fall-back only | BOM_v3 and CPL_v3 (as from version 2) add the relays for JLCPCB to fit [D, AIN-ORD] |
| 3.2: “≥ 40 V at 10 mA” next to the XLR readings | P48 rail 45.8–48.5 V at 10 mA; the XLR pin voltage is recorded | The bench plan's short-form list puts the 40 V on P48; at the pins only about 12–14 V is possible [C]. On P48, 40 V would pass a dropped-out regulator; at 10 mA the regulated window holds [C] |
| Bench test plan PT1: “6.81 kΩ shorting plug”; stage 7 3.2 with that plug only | PT1: open plug, 10 mA microphone simulator, leg-short leads through DMM1; stage 7 names all three | A 6.81 kΩ plug draws only about 3.5–7 mA, neither the 10 mA of 3.2b nor a short; no row uses it [C] |
| Bench test plan 2.1 before 2.3 and 2.4 | 2.0 and 2.2 at 12.0 V, then 2.3 and 2.4, then the 17.5 V ramp of 2.1 | The boost stage is proved at its working voltage before the over-voltage ramp [C] |
| Bench test plan 4.2 in the first audio phase, at 8 × 16 | 4.2 and 4.3 at 8 × 32 | The 16-bit floor sets THD+N at about the −70 dB limit for a +4 dBu line [C] |
| Bench test plan 5.3: in every dip, phantom forced off and kept off until the user re-enables it | short dips: the on channel stays on and the ADC is reset; a 3 s 5 V loss is added for the off case | Each switch gate discharges with a time constant of about 1.1 s (R401 + R403 into C401), so the supervisor gate turns phantom off only after about 1–2 s; the expander keeps its state through a dip that leaves 3V3 above about 1.5 V [C, INC-AIN-AR; D, TI TCA9535] |
| Firmware brief §4 [AIN-FW]: SYNC stuck high puts the boost in standby | 2.7: the boost free-runs | The sync is AC-coupled since the review (B8) [D, AIN-TST] |
| Layout notes [AIN-LAY]: loop injection at R318 | 2.10a on every card; no loop injection on v1.0.0-rc.1 | R318 was removed in the review (B7) [D, AIN-TST]; see 2.10b below |
| Bench test plan 2.10b: Bode plot on an engineering card, R319 lifted, 20 Ω inserted | dropped for v1.0.0-rc.1 | Lifting R319 recreates the open-loop case of review B7, and only two cards exist. The guard is 0.2d and the V51 watch at the first power-up [D, AIN-DEC IN-18] |
| Review B9: V51 short to GND in the Hub (2.20 in the first draft of this plan) | dropped for v1.0.0-rc.1 | Version v1.0.0-rc.1 need not survive a V51 short: P48 would discharge through D302, the reverse diode already across U303, into the short, with U303's output above its input; D302's rating for that current is not checked. Known limitation; the next version sizes the reverse diode across U303 for this case [D, AIN-DEC IN-18] |
| Bench test plan 2.9: ≤ 0.18 A with 10 mA loads, ≤ 0.24 A into shorts | ≤ 0.25 A in both cases; record | The channel bleeders add about 15 mA in both cases; the old limits sat on the prediction [C, INC-AIN-AR] |
| Bench test plan 2.15: below 5 V within 10 s | below 5 V within 14 s; 10 s kept as the target | Calculated 11–13 s; accepted for v1.0.0-rc.1 with the 15 s wait-and-measure rule [D, AIN-DEC IN-18] |
| Bench test plan 2.14: P48 below 5 V within 1.5 s | the same with all phantom off; channels on recorded | With channels on, the coupling capacitors hold P48 up for about 5–7 s [C, INC-AIN-AR] |
| Bench test plan 2.1: 10.3–10.6 V and 16.0–16.7 V, ramp to 17 V | 10.1–10.8 V and 15.8–17.0 V, ramp to 17.5 V | TI's threshold tolerance with the 1 % resistors [C, INC-AIN-AR] |
| Bench test plan 2.3 and 2.5: 50.3–51.5 V; 388 kHz ± 10 % | 50.2–51.6 V; 325–450 kHz | The 50.29–51.51 V window rounded outward; TI's ±15 % frequency tolerance [C, INC-AIN-AR] |
| Bench test plan 1.4 and review Q1: 4.11–4.41 V | 4.11–4.44 V | One tolerance set: TI's ±2 % threshold with the 1 % resistors [C, INC-AIN-AR] |
| Layout notes [AIN-LAY] list TP1001–TP1011 | 15 pads, TP1001–TP1016 without TP1008 | The order set also has TP1012–TP1016 as bare pads; TP1008 was removed (IN-17), and TP1017–TP1020 too (IN-14) [D, AIN-DEC] |
| Requirements use case 7: ≤ 14 mA per leg | ≤ 7.2 mA per leg | 48.4 V across 6.77 kΩ is at most 7.15 mA per leg [C, INC-AIN-AR]; about 14 mA is the total of both legs |
| Requirements §4: response 20 Hz–20 kHz ±0.5 dB | −3 dB point ≤ 20 Hz (4.4); ±0.5 dB to 20 kHz kept as a target (4.12) | The low-frequency requirement was amended in the calculations (§3) |
| Review B5: dips of 1, 5, 50 and 110 ms | 4, 50 and 110 ms (bench test plan), at the review's depths of 0–3 V | The order-set bench plan is the newer source |
| Review Q2: THD at 60 °C | 55 °C | The order-set bench plan is the newer source |
| Calculations §3: condenser microphone at −4 dBFS | ≈ −6 dBFS; tolerance OPEN | The order-set bench plan is the newer source |
| Calculations §4: INCAP_QCHG 12.5 ms | 50 ms | The firmware brief sets the value the bench set-up uses |
| Requirements: eFuse about 0.43–0.58 A | 0.42–0.56 A | Calculated for the fitted 6.8 kΩ limit resistor [C, AIN-CALC §9] |
| IEC 61938 window 44–52 V (review B8); bench test plan 45.4–47.9 V | 45.8–48.5 V | The design window is 45.9–48.4 V, 47.15 V nominal, on TI's typical reference; the bench plan took the minimum reference as the nominal. The pass limit is the design window rounded outward, so a good card passes; it lies inside the IEC window [C, INC-AIN-AR] |
| Review A1: P48 step 1 → 45 mA | 1 → 40 mA | The order-set bench plan is the newer source |
| Bench test plan 1.7: one scan for all four addresses | 1.7a ID bus; 1.7b card bus, ADC only after 1.3 | The ID memory is on the ID bus, not behind the buffer [D, AIN-FW] |
| Bench test plan: 3.4 | kept, with a note | The meaning of “node A ≤ −4 V” is not stated (OPEN) |
| No CMRR, crosstalk, gain-step or high-frequency test | 4.11–4.16 added | Requirements §4 and review B3 |

## Annex A: Blank measurement logs {-}

Copy one set of logs per card. Write the card label, the ID serial, date, room temperature and operator above each table. “Measured”, “Pass” and “Instrument / file” say “pending” until the test is done.

Table: Log, stage 0 unpowered {#tab-log0}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 0.1 | Polarity, pin 1, bridges | as drawn | 0 fail | pending | pending | pending |
| 0.2a | 5V_SLOT to GND | ≈ 2.2 kΩ ∥ loads | ≥ 1 kΩ, not open | pending | pending | pending |
| 0.2b | 3V3 to GND | ≈ 6.8 kΩ | ≥ 1 kΩ, not open | pending | pending | pending |
| 0.2c | P48 to GND (+ on the rail) | ≈ 28–30 kΩ [C] | ≥ 1 kΩ | pending | pending | pending |
| 0.2d | V51 to GND (+ on the rail) | ≈ 509 kΩ | ≥ 1 kΩ; stop above 550 kΩ | pending | pending | pending |
| 0.2e | 12V_SLOT, 12V_F, 5V_F, 3V3_SLOT to GND | ≈ 530 kΩ, ≈ 11 kΩ, ≈ 2.2 kΩ, open [C] | ≥ 1 kΩ (3V3_SLOT may read open) | pending | pending | pending |
| 0.3 | XLR hot, cold to GND (×3), settled | 25–54 kΩ [C] | never below 2 kΩ | pending | pending | pending |
| 0.4 | R434.1 against R404.1 | equal, below 10 kΩ | within 5 % of each other | pending | pending | pending |
| 0.5 | Moved parts | present | present, flat | pending | pending | pending |
| 0.6 | Relays fitted, pin 1 to 5V_SLOT | yes | yes | pending | pending | pending |
| 0.7 | 47 µF rating | 105 °C | 105 °C | pending | pending | pending |

Table: Log, stage 1 logic power, ID memory and expander {#tab-log1}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 1.5 | 3V3_SLOT current | below 5 mA | ≤ 5 mA | pending | pending | pending |
| 1.1 | 5 V in-rush / steady | ≤ 166 mA / ≤ 50 mA | ≤ 166 mA / ≤ 50 mA | pending | pending | pending |
| 1.2 | 3V3 | 3.3 V | 3.24–3.36 V | pending | pending | pending |
| 1.4 | Supervisor falling / rising | 4.27 V nominal | 4.11–4.44 V / ≤ 4.57 V | pending | pending | pending |
| 1.7a | ID bus addresses | 0x50, 0x58 | both answer | pending | pending | pending |
| 1.7b | Card bus addresses | 0x24 (0x4E after 1.3) | as predicted; none at 0x4C | pending | pending | pending |
| 1.9 | Serial at 0x58 | 16 bytes | reads | pending | pending | pending |
| 5.6 | ID write with P1.6 low / input | works / refused | works / refused | pending | pending | pending |
| 1.8 | Expander outputs at reset | all low | all low | pending | pending | pending |
| 5.1 | Write order; read-back | no pulse; 0x00 / 0xEE | no pulse, no click | pending | pending | pending |
| 1.3 | ADC_SHDNZ delay | 12–28 ms | 12–28 ms | pending | pending | pending |

Table: Log, stage 2 12 V, eFuse and boost {#tab-log2}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 2.0 | First ramp to 12.0 V: eFuse on; V51 peak; 12 V current, no load | 10.45 V [C]; 50.9 V; tens of mA [E] | 10.1–10.8 V; ≤ 53 V; stop above 100 mA | pending | pending | pending |
| 2.1 | eFuse on / OV off; 12V_OK at the top of the ramp | 10.45 V / 16.3 V [C]; ≤ 4.84 V | 10.1–10.8 V / 15.8–17.0 V; ≤ 5.0 V | pending | pending | pending |
| 2.2 | Boost start | 8.4–9.6 V | hidden by UVLO | pending | pending | pending |
| 2.12 | eFuse limit; FLT; retry | 0.42–0.56 A; low; ≈ 110 ms | same | pending | pending | pending |
| 2.13 | U303 V(OUT) − V(IN) | ≤ 0.3 V | ≤ 0.3 V | pending | pending | pending |
| 2.3 | V51 no load / 46 mA | 50.9 V [C] | 50.2–51.6 V | pending | pending | pending |
| 2.4 | P48 open circuit; V51 − P48 | 47.15 V [C]; ≥ 1.9 V | 45.8–48.5 V; record | pending | pending | pending |
| 2.5 | Free-run frequency | 388 kHz | 325–450 kHz | pending | pending | pending |
| 2.6 | Lock at 400 kHz, both orders | locks | locks | pending | pending | pending |
| 2.19 | Lock at 360 / 440 kHz, 37 / 65 % | locks | locks; P48 in range | pending | pending | pending |
| 2.7 | SYNC stuck high / low | free-run | P48 45.8–48.5 V | pending | pending | pending |
| 2.8 | Efficiency | 91 % | ≥ 85 % | pending | pending | pending |
| 2.10a1 | Dip / overshoot / settle | 1.01 V / 0.65 V / 3.1 ms | ≤ 1.5 V / ≤ 1.0 V (0.98 V rounded) / ≤ 4.7 ms | pending | pending | pending |
| 2.10a2 | Dip; rings | 71 mV; monotonic | ≤ 0.11 V; ≤ 1 ring | pending | pending | pending |
| 2.10c | Light-load tone | none | none | pending | pending | pending |
| 2.11 | BST_SW peak | below 80 V | ≤ 80 V | pending | pending | pending |
| 2.14 | P48 to below 5 V: phantom off / channels on | about 1.0 s / about 5–7 s [C] | ≤ 1.5 s / record | pending | pending | pending |
| 2.16 | Noise common mode / differential | – | ≤ 30 µVrms / ≤ 10 µVrms [T] | pending | pending | pending |
| 2.17 | P48 step 1 → 40 mA | no ringing | < 1 ms | pending | pending | pending |

Table: Log, phantom per channel (fill in for IN1, IN2, IN3) {#tab-log3}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 3.1 | Ramp τ; ADC pins | 1.07 s; in range | no overshoot; 0.97–2.0 V | pending | pending | pending |
| 3.2a | Open-circuit hot / cold | 47.15 V [C] | 45.8–48.5 V | pending | pending | pending |
| 3.2b | P48 at 10 mA; XLR pins | 47.15 V; 12–14 V [C] | P48 45.8–48.5 V; pins record | pending | pending | pending |
| 3.2c | Shorted leg hot / cold; match | ≤ 7.15 mA; ≤ 0.2 % | ≤ 7.2 mA; ≤ 0.4 % | pending | pending | pending |
| 3.6 | VGS | −9.5 to −10.4 V [C] | −9.4 to −10.4 V | pending | pending | pending |
| 3.5 | ADC pins, phantom off, mic on | 1.1–1.5 V | 1.1–1.5 V | pending | pending | pending |
| 2.15 | Time for the XLR pins to fall below 5 V; volts at 10 s | 11–13 s; about 6 V [C] | ≤ 14 s (target 10 s [T]); record | pending | pending | pending |
| 2.9 | 12 V, three simulators / three shorts | about 0.179 A / about 0.242 A [C] | ≤ 0.25 A / ≤ 0.25 A; record | pending | pending | pending |
| 5.2 | 12 V peak, staggered | – | ≤ 0.25 A | pending | pending | pending |

Table: Log, supply-sense flags and relays {#tab-log4}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 2.18a | 12V_OK | 3.37 V [C] | 3.23–3.51 V | pending | pending | pending |
| 2.18b | P48_OK | 3.29 V [C] | 3.14–3.45 V | pending | pending | pending |
| 2.18c | EFUSE_FLT_N | high | high | pending | pending | pending |
| 2.18d | INT_N on a change | low, then released | as predicted | pending | pending | pending |
| 5.4a | eFuse trip response | all off, reported | no re-enable | pending | pending | pending |
| 5.4b | P48_OK low response | all off, reported | no re-enable | pending | pending | pending |
| 5.4c | 12V_OK low response | unavailable | stays off | pending | pending | pending |
| 4.9a | Coil current (×3) | 21.1 mA | pulls in | pending | pending | pending |
| 4.9b | Contact resistance (×12) | – | ≤ 100 mΩ | pending | pending | pending |
| 4.8 | Click; mute time | – | ≤ −60 dBFS; ≤ 60 ms | pending | pending | pending |

Table: Log, ADC set-up, TDM and audio (fill in per channel) {#tab-log5}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 4.10a | AREG / VREF | 1.8 V / 2.75 V | record | pending | pending | pending |
| 4.10b | Register read-back | as written | as written | pending | pending | pending |
| 5.5a | Bit errors, 8 × 16 / 8 × 32 | 0 | 0 in 30 min | pending | pending | pending |
| 5.5b | DOUT delay at 12.288 MHz | about 33 ns or less [C] | ≤ 49 ns | pending | pending | pending |
| 4.1 | +24 dBu level; mode difference at 0 dBu (source ≤ 50 Ω) | −7.4 to −8.6 dBFS; about 21.65–21.8 dB | −6 to −10 dBFS; 21.4–22.1 dB | pending | pending | pending |
| 4.16 | Level for 0 dBFS at the XLR, mic mode | +9.7 to +10.7 dBu [C]; target ≥ +6 dBu [T] | record | pending | pending | pending |
| 4.2 | THD+N, +4 dBu, 8 × 32; 600 Ω source; 8 × 16 release figure | about −71 to −78 dB from noise [C]; –; about −70 dB [C] | ≤ −70 dB; record; record | pending | pending | pending |
| 4.3 | THD 20 Hz / at 55 °C | −73 dB / −87 dB | record / ≤ −70 dB | pending | pending | pending |
| 4.4 | −3 dB point; 40 Hz | −2.4 to −2.6 dB at 20 Hz | ≤ 20 Hz; ≥ −0.8 dB | pending | pending | pending |
| 4.12 | 20 kHz relative to 1 kHz | – | ±0.5 dB [T] | pending | pending | pending |
| 4.11 | Gain steps; match | 1 dB; 0.1 dB | record | pending | pending | pending |
| 4.13 | CMRR mic / line, 1 kHz; 50 Hz | line about 40 dB worst case [C]; typical about 10 dB better [E] | ≥ 60 dB / ≥ 50 dB [T]; record | pending | pending | pending |
| 4.14 | Crosstalk | – | ≤ −80 dB [T] | pending | pending | pending |
| 4.5 | Noise phantom on / off | – | ≤ 1 dB more; no 400 kHz | pending | pending | pending |
| 4.15 | EIN, A-weighted | about −111 dBu | record | pending | pending | pending |
| 4.6 | Condenser at 94 dB SPL | ≈ −6 dBFS | tolerance OPEN | pending | pending | pending |
| 4.7 | IN4 bias; short; HS_DET | 2.2–2.6 V; 1 / 0 | no damage; 1 open, 0 linked | pending | pending | pending |

Table: Log, fault cases, heat, LEDs and ESD {#tab-log6}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| 3.3 | ADC pin minimum; maximum on release, mic mode | −0.218 V; about 3.54 V | ≥ −0.30 V; ≤ 3V3 + 0.3 V | pending | pending | pending |
| 3.4 | ADC pin minimum and maximum; node A minimum | – | ≥ −0.30 V; ≤ 3V3 + 0.3 V; node A record | pending | pending | pending |
| 3.7 | Phantom into a line output; THD+N phantom on / off | no damage; no rise | as 4.1; record | pending | pending | pending |
| 3.9 | Live plugging, 12 V peak | – | no damage; ≤ 0.25 A | pending | pending | pending |
| 3.10 | Contacts after 1,000 events | – | ≤ 100 mΩ | pending | pending | pending |
| 1.6 | Back-feed; card 3V3; ID_WP | – | ≤ 0.5 mA; < 0.3 V; ID_WP record | pending | pending | pending |
| 1.6b | As 1.6 with 12 V on: 3V3, 12V_OK, P48_OK | OPEN | record | pending | pending | pending |
| 5.3 | Dips 4 / 50 / 110 ms; 5 V off for 3 s | short dips: the on channel stays on, ADC reset [C]; 3 s: off within about 2 s | ADC held; off channels stay off; after a dip: record; 3 s: off, stays off | pending | pending | pending |
| 5.3b | Supervisor held at 4.0 V: phantom; Q402/Q432/Q462 base; bench temperature | about 0.3 V [E] | XLR < 5 V after 20 s; base recorded, > 0.45 V referred | pending | pending | pending |
| 5.8 | SHDNZ lead over 3V3 fall | – | ≥ 100 µs | pending | pending | pending |
| 6.1 | U303 Tj | 68 °C | ≤ 115 °C | pending | pending | pending |
| 6.2 | Q302, D301, L301 case | ≤ 60 °C | 10 K below rating | pending | pending | pending |
| 6.3 | 47 µF case | – | ≤ 55 °C | pending | pending | pending |
| 6.4 | U201 Tj | – | ≤ 115 °C | pending | pending | pending |
| 6.5 | Other parts | – | 10 K below rating | pending | pending | pending |
| 5.7 | LEDs at the panel; J902 polarity | lit; pin 1 + | as predicted | pending | pending | pending |
| 5.9 | LED current (×3; IN3 LED plugged in) | 2.3–3.2 mA (about 2.0 mA with the output drop [E]) | 2–5 mA | pending | pending | pending |
| 3.8 | ESD air / contact | no damage | no latch-up; stage 7 passes | pending | pending | pending |

## Colophon {-}

- **Document**: INC-AIN-TP revision 1.7, Preliminary.
- **Source**: `src/INC-AIN-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2. Figure 1 is drawn from the equipment list; Figure 2 from the full placement file of this release, `data/INC-AIN_CPL_full_all_316_parts.csv` (all 316 positions).
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan* (INC-AIN-TP, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub. The card makes up to about 51 V DC; tests with phantom power need care (@sec-tp-safety).

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements of this card exist yet; values are calculated, estimated, from datasheets or design documents, or targets, as marked.
