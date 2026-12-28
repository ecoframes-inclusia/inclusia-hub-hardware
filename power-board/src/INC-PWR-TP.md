---
doc_id: INC-PWR-TP
title: "Inclusia Hub Power Board v1.0.0-rc.1 - Bring-up and Test Plan"
subtitle: "Bench stages, pass limits traced to their calculations, bench gates and a blank measurement log for v1.0.0-rc.1"
doc_type: Test plan
board: "Power Board"
board_version: "v1.0.0-rc.1"
applies_to: "Inclusia Hub Power Board v1.0.0-rc.1"
revision: "1.9"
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
  How to power up the first Power Boards safely, step by step, and decide whether each one passes. Every
  limit comes from a calculation, a simulation or a datasheet, named next to it. The board is under
  development, so this plan has no results yet; the log at the end is blank.
keywords: [test plan, bring-up, bench test, pass criteria, measurement log, Power Board, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-06, status: Preliminary, change: "First issue: working plan pcb/TEST_PLAN.md brought up to the 6 Dec 2026 design values", by: Power Board documentation session, ecn: "–"}
  - {rev: "1.1", date: 2026-12-07, status: Preliminary, change: "Port clamps D28–D35 now B5819W SL (C8598)", by: Power Board design session, ecn: "–"}
  - {rev: "1.2", date: 2026-12-07, status: Preliminary, change: "Two gates added: G-P1OV (P1 peak during an over-voltage cut-off with the motherboard load) and G-PEAKS (all loads at their peaks together)", by: Power Board design session, ecn: "–"}
  - {rev: "1.3", date: 2026-12-10, status: Preliminary, change: "Stage 0: buzz-out of the J1/J2 input cables (pin 1 to pin 1) and an inspection of the parts rated below the reflow peak; safety: adapter at most 5 A per input (inspector findings P-05, P-06)", by: Power Board design session, ecn: "–"}
  - {rev: "1.4", date: 2026-12-11, status: Preliminary, change: "Stage 0 step 0: replace C139 (16 V part on VIN_BUCK) and C140 with 100 nF 50 V X7R before any power-up above 12 V; until then 12 V bench supply only (inspector finding PWR-V1)", by: Power Board design session, ecn: "–"}
  - {rev: "1.5", date: 2026-12-15, status: Preliminary, change: "r1.5: names aligned to the Inclusia naming standard 2026-12-14 (former names: Power board, PWR Power Board; files Power_Board_v1.0.0-rc.1_schematic_A3.pdf, power_board_v1.0.0-rc.1_20261206_final6.step, Power_board_v1.0.0-rc.1_STEP.zip); official titles; company name EcoFrames non-profit organisation; related documents at their current revisions. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-15, status: Preliminary, change: "r1.6: Stage 0 step 0 changed from a rework to a parts check; not released", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-15, status: Preliminary, change: "r1.7: Stage 0 step 0 is now a parts check on delivery: C139 and C140 are replaced if the final parts list does not show the 50 V parts; log row S0 added; the 12 V bench supply limit is unchanged", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.8", date: 2026-12-18, status: Preliminary, change: "Source line with the full project name and web address; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.9", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order events, promises and the dates of orders, checks, reviews and approvals removed; related documents at their new revisions. Technical text change: warning about the over-voltage trip; stage 5 note after a real trip; gate G-P8 (1.10 A test load) instead of G-HDD; G-LOOP5 and G-PEAKS with the load on P8 (slot S6)", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-STD-DOC, title: "Inclusia board documentation standard", rev: "0.1"}
  - {id: INC-PWR-DS, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-PWR-AR, title: "Inclusia Hub Power Board v1.0.0-rc.1 - Design Analysis and Verification Report", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Introduction {#sec-tp-intro}

> [!IMPORTANT] **No measurements exist yet.** Every “expected” value in this plan is a prediction: [C] calculated, [E] simulated, [D] datasheet or [T] target. Results go into a separate test report (INC-PWR-TR-001), never into this plan.

### Scope and objectives

This plan covers the first five boards of v1.0.0-rc.1, all assembled by JLCPCB. It answers three questions:

1. Does each board work as designed (stages 0–9)?
2. Do the thirteen bench gates and the review checks confirm the points the models could not settle (@sec-tp-gates)?
3. Is the design ready to be called v1.0.0, or does it need a change?

The working plan in the design folder is `pcb/TEST_PLAN.md`. This document follows it, with the values of 6 Dec 2026. Where the two differ, this document is the newer one; @sec-tp-diffs lists the differences.

### Rules for every stage

- Work through the stages in order. Do not connect a real hub, card or screen until stage 6 passes on dummy loads.
- A step fails if a reading is outside its limit. Stop, record, and find the cause before going on.
- Use a current-limited bench supply for every first power-up of a stage.
- Record the board serial number, date, room temperature, instrument and settings for every reading.

## Equipment {#sec-tp-equipment}

Table: Instruments and set-ups {#tab-equip}

| Item | Need |
|---|---|
| Bench supply | 0–32 V, 5 A, current limit; a second channel for the dual-input and back-feed tests |
| Electronic load | 0–6 A constant current with transient mode, or power resistors 2 Ω / 20 W and 1 Ω / 50 W |
| Meters and scope | Digital multimeter; 4-channel scope, ≥ 100 MHz (≥ 50 MHz for the clamp test), current probe or 10 mΩ shunt, short ground springs |
| Loop analyser | Frequency-response analyser or Bode box; injection across R52 (49.9 Ω) between TP6 and TP5 |
| Temperature | Thermocouples and an infrared camera |
| I²C master | The P4 motherboard with test firmware, or a 3.3 V USB-I²C adapter on a J4 breakout: SDA pin 37, SCL pin 39, 3V3_HUB pin 35, GND pins 36/38/40 |
| J4 breakout | 2 × 20 male header board with MB_PRES_N (pin 29) tied to GND and the port loads on the port pins (INC-PWR-DS, table “J4 pin map”) |
| Button | Schurter CPS22 on J3, or a push button and three LEDs wired the same way |

Test points and their positions are in INC-PWR-DS (table “Test pads”). GND is any mounting hole.

## Safety during tests {#sec-tp-safety}

> [!WARNING] **Known limit of v1.0.0-rc.1.** The 5 V over-voltage trip does not act during the first 0.17 to 0.39 s after plug-in [C]. Unplugging the adapter clears a trip. If the 5 V converter has failed, plugging in again at 24 V can put more than 16 V on the 5 V bus for up to about 1.5 s [E]. After a trip (red light) do not plug the adapter in again: check the 5 V converter first. The next revision will let the trip act during the reset too.

- Every voltage on the board is below 32 V, so there is no shock hazard. The hazard is stored energy: a short across a charged capacitor makes sparks and can burn skin or damage parts.
- The bank (3 × 470 µF, TP3) is charged to about the input voltage. When unplugged it bleeds through 100 kΩ, a time constant of about 141 s [C: 100 kΩ × 1410 µF], so it needs about 12 minutes to fall below 1 % of its voltage. Measure TP3 with a meter before working near the bank; discharge it through a power resistor if you cannot wait.
- Current limits on the bench supply: 100 mA for stage 1, 0.5 A for the reverse-polarity test, 3 A for stage 2, and the stage's load plus a margin for the later stages.
- The 5 V converter U1 can reach about 100–120 °C in the 6 A and heated-box runs [E, PWR-SIM-011]. Use thermocouples, not fingers.
- Short-circuit and clamp tests put large current pulses into the ports. Use a relay or a shorting FET, never a hand-held wire, and wear eye protection.
- Never plug or unplug J4 with power on.
- Do not apply more than 12 V to a board until Stage 0 step 0 is done and recorded for it (C139 and C140 confirmed as the 50 V parts in the board maker's final parts list, or replaced).
- Use one adapter of at most 5 A per input, a limited power source (LPS) to IEC 62368-1: the input fuses F1/F2 are 7 A and protect the board wiring, while the HALL barrel jack J605 is rated 5 A, so the adapter itself must stay at or below 5 A.
- Handle the boards at an ESD-safe bench (wrist strap, grounded mat). During the ±8 kV ESD test, disconnect the scope and computer from the board, and keep people clear of the discharge tip.

## Bring-up stages {#sec-tp-stages}

### Stage 0: unpowered checks

**Step 0, parts check on delivery, before any power-up above 12 V (inspector finding PWR-V1).** C139 and C140 must be 50 V parts: **100 nF 0402 X7R 50 V, Samsung CL05B104KB54PNC, LCSC C307331**. The BOM of this release has C307331 (50 V) for both. Check the parts on the boards you receive, before any input above 12 V; until then 12 V bench supply only. On every board, check that both are fitted and that neither has a short to GND. Record this for each board in the measurement log (row S0). The parts carry no marking, so looking at the board does not show which part is fitted. Until this check is recorded for a board, power it from a bench supply at **12 V only**; no 24 V adapter. The reason: the **16 V** part of the same size (100 nF 0402, CL05B104KO5NNNC, LCSC C1525) [D: Samsung code “O” = 16 V] fits the same footprint, so every batch of boards needs its own parts-list check. C139 is on VIN_BUCK, the TPS552872 input. A 24 V adapter puts a 16 V part at 150 % of its rating and the 30.2 V over-voltage cut-off at 189 % [C]. Its twin C140 on VOUT12 would run at 75 % (12 V), more in a fault.

**Fallback, if the final parts list does not show C307331 for both, or if one of them was replaced by hand with an unknown part:** treat C139 and C140 as 16 V parts. On every board, replace both with the 50 V part above (JLC Basic; checked on lcsc.com and jlcpcb.com) using an iron or hot tweezers, then check both pads for shorts to GND. Net source: netlist 2026-12-07 (C139.1 on VIN_BUCK, C140.1 on VOUT12, pin 2 on GND).

1. Visual check against the 3D view and the assembly drawing: the silkscreen polarity marks at J1, J2 and J3 (on J1 and J2, pin 1 is + and pin 2 is GND), diode bars, and the polarity of the SMD bank capacitors C24, C15 and C45 (“+” on the chamfered side).
2. Resistance to GND with a multimeter, both polarities. Each reading must be above the value in @tab-s0.
3. No short between neighbouring J4 pins.
4. Input cables (owner-made, Micro-Fit 43650-0215 on both ends): buzz each cable before first use. Pin 1 (+) of J1/J2 must reach pin 1 of HALL J606/J608, and pin 2 must reach pin 2; no continuity between the two wires. A crossed J2 cable shorts the USB-C PD source through HALL D691/D692 and the J611 ground pins.
5. Parts rated below the JLC Economic reflow peak (255 ± 5 °C), assembled anyway: C8 (235 °C), C15/C24/C45 (245 °C), D2 and R133/R140 (250 °C), L1/L2/L4 (255 °C). Under a magnifier: no bulged top vent, no lifted or leaking seal and no tilt on the four electrolytics; full, shiny fillets on every joint; no crack or discolouration on the inductor bodies. Measure C8 (100 µF) and each bank capacitor (470 µF) with an LCR meter if it has a capacitance range: within −20/+20 %. R133 = 6.8 kΩ and R140 = 1.8 kΩ within 0.2 % (in circuit, the reading may be lower). Any bad part: replace it (electrolytics with an iron; L1/L2/L4 with hot air or a hot plate, bottom preheat about 150 °C, then local hot air until the pads reflow) before stage 1. Source: `bom/REFLOW_TABLE_2026-12-10.md`.

Table: Stage 0 resistance limits (from `pcb/TEST_PLAN.md` stage 0) {#tab-s0}

| Net | Must be above |
|---|---|
| VIN_J1, VIN_J2 | 100 kΩ |
| VIN_PROT | 10 kΩ (over-voltage dividers) |
| +5V | 500 Ω (eFuse and logic dividers) |
| 5V_SB, 3V3_HUB | 1 kΩ |
| Each PORTn | about 10 kΩ (bleeder) |

### Stage 1: standby, input 1 only

Supply 12 V, limit 100 mA, on J1 (pin 1 +).

Table: Stage 1 {#tab-s1}

| Check | Expected | Source |
|---|---|---|
| Box turns on by itself (AUTO-ON), then off after a 2 s hold | On at plug-in; off after 1.36–3.36 s | [C] PWR-CALC-001 #87–#89 |
| Input power, box off, no motherboard | ≤ 0.5 W (≤ 42 mA at 12 V, ≤ 21 mA at 24 V); board alone predicted 8–13 mA | [T] TEST_PLAN; [E] schematic page 9 |
| 5V_SB | 4.85–5.15 V | [D] LM2936 |
| TP2 (VIN_A1) ≈ VIN; TP1 (VIN_A2) ≈ 0 V | No back-feed into input 2 | [D] LM74800 |

Repeat on J2 alone (TP1 and TP2 swap roles). Then reverse the polarity on each input at 24 V, limit 0.5 A: no current, no warm part.

### Stage 2: 5 V converter

Limit 3 A. No breakout on J4, so every port stays off.

Table: Stage 2 {#tab-s2}

| Check | Expected | Source |
|---|---|---|
| Ramp VIN slowly: converter starts | 9.0–10.5 V (9.85 V nominal); stops at about 7.1 V | [C] #7, #8 |
| +5V at TP4, 12–24 V in | 4.975–5.025 V | [C] #1 |
| PGOOD, and PGOOD on the expander | High; reads 1 | design |
| Switch node | About 402.5 kHz, spread spectrum (smeared spectrum), no audible noise | [C] #6 |
| Load at TP4: 1 / 3 / 5 A, at 12 V and 24 V | Record efficiency; predicted loss about 2.7 W at 5 A, 24 V | [E] PWR-SIM-006 |
| Load step 0 → 2 A at 1 A/µs | Record dip and overshoot (working plan expects about 30 mV dip) | [E] TEST_PLAN stage 2 |
| Output ripple at 12 V and 24 V in, full load | about 5–8 mV peak to peak (L2 ripple current 2.09 A p-p at 24 V in, 1.54 A p-p at 12 V; 4 × 47 µF with 105–158 µF effective at 5 V; switching spikes not modelled). Measure with a 20 MHz bandwidth limit and a tip-and-barrel probe at C32–C35 | [C] Power Board design session, 6 Dec 2026 |
| Loop (injection across R52) at 12 / 24 V, 0 / 5 A | Phase margin ≥ 45°, gain margin ≥ 6 dB on dummy loads | [T] TEST_PLAN; see gate G-LOOP5 for the real-load case |

### Stage 3: inputs and protection

Table: Stage 3 {#tab-s3}

| Test | Method | Expected | Source |
|---|---|---|---|
| Over-voltage cut-off, each input | Ramp 24 → 32 V | Input opens at 29.0–31.5 V and closes below; +5V stays ≤ 5.1 V | [C] #14, #15 |
| Dual input | 24 V on J1, 12 V on J2 | 24 V carries the load; the other side < 1 mA | [D] LM74800 |
| Input swap under load | Remove the active input at 2 A | +5V stays up, no reset | [E] PWR-SIM-007 |
| In-rush | Hot-plug 24 V, scope VIN_PROT and current | Ramp 6.7–15.6 ms; peak ≤ 0.6 A; fuses intact | [C] PWR-CALC-003 |
| TVS | Thermal camera in normal operation | D1, D3, D4 cold | design |

### Stage 4: ports on dummy loads

One port at a time, then all, through the J4 breakout (MB_PRES_N grounded).

Table: Stage 4 {#tab-s4}

| Test | Expected | Source |
|---|---|---|
| Output at a load below the port's lowest limit (P1/P6 1.5 A, P7 1.8 A, P2–P5 0.8 A, P8 0.5 A) | 4.9–5.05 V at the socket; P8 ≥ 4.85 V | [T] TEST_PLAN stage 4; loads chosen under the limits of INC-PWR-DS |
| Current limit | P1/P6 1.59–2.15 A; P7 1.91–2.58 A; P2–P5 0.85–1.17 A; P8 1.30–1.76 A. Overloads below 2 × limit pass for 1.02–3.51 ms first | [C] INC-PWR-DS port table; [D] TPS25947 |
| Short circuit | Auto-retry; bus ≥ 4.75 V; other ports stay on; FLTn low | [C] PWR-CALC-001 |
| Presence | Port on 73–193 ms after MB_PRES_N goes low; off within about 10 ms when opened | [C] #22, #23 |
| Start delay after RUN | P1 0, P7 7.5, P2 16, P3 35, P4 75, P5 160, P6 350 ms (±5 %); P8 0 | [C] #66–#73 |
| All ports loaded together, 5 A in total, each port below its lowest limit (for example P1, P6, P7 1.0 A each; P2–P5 0.4 A each; P8 0.4 A) | Bus ≥ 4.75 V while the ports start in sequence | [C] #74 |

### Stage 5: protection and button logic

Table: Stage 5 {#tab-s5}

| Test | Method | Expected | Source |
|---|---|---|---|
| eFuse lock-out | Drive TP9 above 1.25 V through 1 kΩ | All eight ports off; back on when released | design |
| Bus trip | Drive TP8 (TRIP_SENSE) with 3.3 V through 1 kΩ | Both inputs off within 100 µs, latched; red light; first touch clears, second turns on. In a real trip do not turn on and do not plug in again: check the 5 V converter first | [T] TEST_PLAN. A direct drive skips the bus rise and the trip filter is the main delay; the 30–105 µs of PWR-CALC-004 is for a real converter fault |
| Button on / short touch / hold | Touch; short touch while on; hold | On at the touch; hub pulse only; off after 1.36–3.36 s, and stays off on release (repeat 10 ×) | [C] #87–#99 |
| Hub off request | OFF_REQ (P2.4) high | Box off | [C] #99 |
| Indicator colours | Off / on / fault | Blue / green / pure red | [C] #106 |
| Button supply | 5V_SB at J3 pin 1 | ≥ 4.85 V; the CPS22 still lights and switches there | [C] #101 note |
| Hub unpowered | Box off, hub absent | BTN_N idles above 4.5 V (R35) | TEST_PLAN |

### Stage 6: hub interface (I²C through J4)

1. I²C scan: 0x23 (TCA6424A) and 0x48, 0x49, 0x4A, 0x4B (TMP112).
2. Configure as the firmware does: write the output registers to 0 first, then configuration port 0 = **0xEF**, port 1 = 0x00, port 2 = 0xEF.
3. Overload each port in turn; only its own fault bit may go to 0 (bit map in INC-PWR-DS, “Firmware interface”).
4. Set each kill bit in turn; the right port turns off (P1, the hub, last).
5. Port 2: PGOOD = 1, BTN_N follows the touch, IN1_N/IN2_N show the inputs, OFF_REQ is the only output, THERM_N.
6. I²C soak: poll every 50 ms for ≥ 30 min, all ports loaded, converter at full load part of the time. Pass: 0 NAK, 0 bus errors, no false fault or button changes.
7. Temperature sensors within ±2 °C of a thermocouple at the sensor.

### Stage 7: ride-through bank

Table: Stage 7 {#tab-s7}

| Check | Expected | Source |
|---|---|---|
| Bank charge at 24 V (TP3) | To about VIN − 1 V in about 1 s; charge current ≤ 0.13 A | [C] schematic page 4 |
| Cut the 24 V input at busy load | Bus ≥ 4.75 V for ≥ 8.7 ms to the converter stop (model 10.6–11.5 ms new); 5V_SB ≥ 4.5 V | [E] PWR-SIM-007; TEST_PLAN |
| Cut the 12 V input at busy load | Record; model 1.2–2.1 ms | [E] PWR-SIM-007 |
| Box off | Bank does not discharge into VIN_PROT | design |

### Stage 8: 12 V converter and sync

Table: Stage 8 {#tab-s8}

| Check | Expected | Source |
|---|---|---|
| P9 output, no load | 12.0 V (up to 12.34 V at the tolerance corner) | [C] #236, #237 |
| Start / stop | Starts at 9.73 V; stops at 7.38 V; off whenever RUN is off | [C] #240, #241, #243 |
| Ripple at 9, 12 and 24 V in, and just below the board's own input cut-off measured in stage 3 (the working plan's 30 V is above the 29.0 V lowest cut-off) | ≤ 5 mV p-p after the ferrite; ≤ 25 mV before it | [T] TEST_PLAN v2 additions |
| P9 current limit | About 1.05–1.39 A. Ramp an electronic load slowly. Do not hard-short P9 in this stage: it has no output clamp; the short test is gate G-P9NEG | [C] #265; INC-PWR-DS known limitations |
| P9 lock-out | Opens at 15.66 V. Preconditions: check the TPS552872 VOUT, ISP and ISN absolute maximum ratings in its datasheet first; the 12 V converter disabled (box off, RUN_OFF active). Back-drive the eFuse input side (this tests the real divider tolerance) through 10 Ω, supply current limit ≤ 0.2 A, ramp to 17 V at most. Do not drive the OVLO node directly | [C] #267; Power Board design session, 6 Dec 2026 |
| Load step 0.1 → 0.5 A at 12 and 24 V, and at the lowest input at which the board still runs (ramp down from 12 V to just above the 7.38 V stop of the 12 V converter) | One overshoot, settles within 0.5 ms | [T] TEST_PLAN |

### Stage 9: thermal and EMC pre-scan

- Thermal: see gate G-THERM.
- EMC: near-field probe over L2/U1, inputs and cables; 400 kHz harmonics and 30–200 MHz. With a LISN, conducted emissions against EN 55032 class B. Fit the snubber R163/C148 only if switch-node peaks appear at 50–200 MHz.
- ESD: ±8 kV air on the button and connector shells. No latch-up; an “off” is acceptable only if one touch recovers.

## Bench gates {#sec-tp-gates}

These thirteen gates answer what the models could not (INC-PWR-AR, “Open items”). Each has a fallback.

Table: Bench gates {#tab-gates}

| Gate | Set-up | Pass | Fallback |
|---|---|---|---|
| G-LOOP5 | 5 V loop with the motherboard and real cards, load on P8 (slot S6), at 12 and 24 V | Phase margin ≥ 45°, gain margin ≥ 6 dB [T]; model worst case 41.8–42.4° / 10.2–11.3 dB [E] | Change the value of the fitted feed-forward capacitor C1 (18 pF) to 15 or 22 pF |
| G-SYNC | Scope TRIG (U8.2), U8 OUT, DITH/SYNC at 12 and 24 V, at the lowest running input (ramp down from 12 V) and just below the board's measured input cut-off (the 7 V and 30.2 V of the working plan are outside what every board can run at); 5 V at 0 and 4.5 A | DITH/SYNC high 30–70 % (model 34–63 %); TPS552872 locked; no divide-by-2 or divide-by-3 locking | Leave U8 unfitted (free-run 395 kHz) and repeat the audio beat check |
| G-VIA | 12 V in, 5 V at 4.5 A, 10 min; infrared camera on L1/C23 | The 2 vias at L1.1 ≤ 15 °C above the board next to them | Owner decision at the bench (none defined yet) |
| G-OVLO | Raise +5V with a lab supply on TP4, converter off | Ports open at 5.64–5.86 V and close at ≥ 5.13 V; note whether all close at once and any bus dip | Owner decision at the bench (none defined yet) |
| G-SYNC400 | Audio board fitted; ports off | Phantom boost locked to 400 kHz; current into J4 pin 6 ≤ 1.1 mA | Owner decision with the audio board design (none defined yet) |
| G-P8 | Load on P8 (slot S6): step from 0 to 1.10 A with an electronic load | The port starts and holds 10 of 10. 1.10 A is a test value, 15 % under the lowest limit of 1.30 A [C #144]; it is not a measured need of a card [E]. Then raise the load slowly and write down where the port limits; expected not below 1.30 A [C]; information, not a pass mark | Owner decision (none defined yet) |
| G-HOTSTART | Board at 85 °C; plug 25.2 V in 10 times | Ramp 6–16 ms; in-rush ≤ 0.6 A; Q3/Q5 on-resistance unchanged | Owner decision (none defined yet) |
| G-CLAMP | Hard short (relay or FET) at the socket pin of P1, P6, P7 at full load; scope OUTn, short ground spring | Negative peak never below −1.5 V (expected about −1.0 to −1.2 V); eFuse restarts normally | Owner decision (none defined yet) |
| G-BROWN | Ramp the input 24 → 2.0 V over 3 s, hold 10 s, back over 3 s; box on, and box switched off | POR_RC low while 5V_SB < 3.0–3.15 V; released 130–270 ms after; box back on with no fault | Document “touch the button after a deep brown-out” (the option before the supervisor) |
| G-THERM | Closed box at 40 °C ambient (harsher than the 35 °C room of the model) or a heated box, fan at its firmware speed (the product state): 5 A for 1 h, then 6 A for 1 h (the cards' coincident radio peaks can reach about 6.2 A, and the 5 V average with two S31 Cards is estimated at 4.3–4.8 A [E]). One extra 5 A run with the fan unplugged, for information (pass: no shutdown or reset). Thermocouples on the top copper 1 mm from the U1 package (the glued heatsink covers the case top), on the heatsink base (for model correlation), on L2 and on C24/C15/C45 | No shutdown or reset; U1 junction ≤ 125 °C, estimated as Tj = T(board, 1 mm from U1) + 17 °C/W × U1 loss, with the loss from the measured efficiency (ψJB method, TI SPRA953; ψJB 15–19 °C/W) [C/D]. Fan at its firmware speed for the pass/fail runs. Judge the bank life on the busy closed-box run, not on the 6 A or heated-box runs (in a 70 °C box the cans sit at about 70 °C by construction). Model, 40 °C room: 6 A fan on 98 °C (pessimistic 129 °C); 6 A fan failed 109 °C (140 °C); 5 A fan failed 96 °C (120 °C); 70 °C heated box, 6 A, fan off 120 °C (up to 151 °C). All below the 158 °C shutdown [E, PWR-SIM-011]. The TMP112 next to U1 (U5) reads 11–47 K below the U1 junction; fit the model to the measurement | More copper or gap pad, bigger converter, or a second 5 V converter |
| G-P9NEG | After stage 8: a relay- or FET-switched short at the far end of the P9 motherboard copper (or a hot unplug of the 12 V load), at about 1 A; scope OUT9 at the eFuse pin, ≥ 50 MHz, short ground spring | Record the negative peak and duration; the eFuse restarts normally and nothing else resets. Compare with the 5 V clamp results of G-CLAMP | A clamp on the motherboard side |
| G-P1OV | Motherboard fitted on J4, its P1 at the busy load; converter off; +5V fed on TP4 from a lab supply through a switch that steps it from 5.5 V to 7 V as fast as the set-up allows; scope P1_MB at the motherboard's TPS62825 input pins, ≥ 200 MHz, short ground spring | Peak at P1_MB, ringing included, below 6.0 V (TPS62825 absolute maximum [D]); model 5.79–5.89 V for 25–8 µF on P1_MB, without ringing [C] | Owner decision with the motherboard design (more capacitance or a clamp on P1_MB); the same step is in the motherboard test plan |
| G-PEAKS | Motherboard and real cards, S31 Cards at full radio power, P8 (slot S6) at 1.10 A [E], P1 at its peak (DMX sending into 54 Ω); 12 and 24 V in; scope +5V | No port trips, no reset, +5V recovers without a converter hiccup. All peaks together are 6.56 A against the converter's guaranteed 6.55 A [C]; this check is waived on paper (owner) and decided here | No pass: a rule for the number of cards at full power together, set from the measured value |

The heated-box gate is **must-pass**: its result decides whether the cards may use full radio power.

### Review checks (planned tests)

The design review (Power Board design session, with an AI second opinion) added these planned tests. They are not yet run.

Table: Review checks {#tab-review}

| ID | Test | Method | Pass |
|---|---|---|---|
| R-HOTPLUG | 24 V hot-plug with a long adapter cable | Scope VIN_A1/VIN_A2 and VIN_PROT/VBANK while plugging in | The bank stays below 35 V (the LM74800 cut-off at about 30 V sits upstream of the bank) |
| R-SYNCEDGE | Sync clock edge cases | Scope SYNC and the TPS552872 SW during the LM61460 start-up, during a 5 V overcurrent (hiccup), and with U8 unfitted | Record the waveforms; compare with gate G-SYNC (no pass limit set yet) |
| R-SHORT | One port hard-shorted while the others run; all ports switching on together at full load | Relay- or FET-switched short on one port; then start all ports at full load | The +5V droop does not reset the other ports or trip anything else |
| R-SWITCH | Dual-adapter switchover between 12 V and 24 V at full load | Plug and unplug the second adapter in both directions | Clean LM74800 reverse blocking; no reset |
| R-P9SAFE | P9 far-end short and hot-unplug, done carefully | Start at a low current with a scope on P9 OUT for the negative swing, before any full-current short (then gate G-P9NEG) | Record the negative peak at low current before the full-current short |

## Record per board and pass decision {#sec-tp-record}

A board passes when every row of stages 0–8 is inside its limit. Gates are recorded per design, on at least one board. Keep scope screenshots for: stage 2 load step, stage 3 cut-off, stage 4 short circuit, stage 7 ride-through and every gate. Name raw files `PWR-<serial>-<stage or gate>-<yyyymmdd>-<n>` and keep them with the test report.

## Differences from the working plan {#sec-tp-diffs}

The working plan `pcb/TEST_PLAN.md` grew from rev I. These items in it are older than the 6 Dec 2026 design; this document uses the newer value.

Table: Corrections against `pcb/TEST_PLAN.md` {#tab-diffs}

| Item in the working plan | Value used here | Why |
|---|---|---|
| Port-0 configuration 0xE7 (stage 6) | 0xEF | 0xE7 hides FLT9 (VERIFICATION_REPORT, item H) |
| I²C on J1101 | Through J4 pins 35/37/39 | J1101 was removed in v2 |
| P8 limit 1.20–1.61 A (R99 2.4 kΩ) | 1.30–1.76 A (2.2 kΩ) | Decision D9 |
| Loop: “design predicts PM 52–67°, GM ≥ 8.5 dB” | Worst case 41.8–42.4° / 10.2–11.3 dB | 7-slot loads and 16 V capacitors |
| OVLO cut 5.60–5.90 V | 5.64–5.86 V | 0.1 % divider (decision D6) |
| Hold-up “≥ 19 ms at 2 A” (rev I bank) | ≥ 8.7 ms at busy load on 24 V | 7-slot model; the 2 A figure was not re-derived for v2 |
| Standby “≤ 10 mA at 12 V” | ≤ 0.5 W; predicted 8–13 mA board-only | The board-only estimate can exceed 10 mA |
| S31 expander at 0x20 in the scan | Not on this board | Belongs to the card test |

## Annex A: Blank measurement log {-}

Copy one log per board. Write the board serial number, date, room temperature and operator above the table. “Measured”, “Pass” and “Instrument / file” say “pending” until the test is done.

Table: Measurement log template {#tab-log}

| Step | Quantity | Predicted | Limit | Measured | Pass | Instrument / file |
|---|---|---|---|---|---|---|
| S0 | C139 and C140: C307331 in the final parts list, both fitted, no short to GND; or both replaced | yes | yes, before any input above 12 V | pending | pending | pending |
| S1 | Input power, box off, 24 V | 8–13 mA (board) | ≤ 21 mA | pending | pending | pending |
| S1 | 5V_SB | 5.0 V | 4.85–5.15 V | pending | pending | pending |
| S2 | Converter start voltage | 9.85 V | 9.0–10.5 V | pending | pending | pending |
| S2 | +5V at 12 V and 24 V | 5.000 V | 4.975–5.025 V | pending | pending | pending |
| S2 | Phase / gain margin, dummy load | not modelled | ≥ 45° / ≥ 6 dB | pending | pending | pending |
| S3 | Input cut-off, J1 / J2 | 30.1 V | 29.0–31.5 V | pending | pending | pending |
| S3 | In-rush ramp / peak | 10.1 ms / not modelled | 6.7–15.6 ms / ≤ 0.6 A | pending | pending | pending |
| S4 | Current limit P1 | 1.85 A | 1.59–2.15 A | pending | pending | pending |
| S4 | Current limit P2 | 1.01 A | 0.85–1.17 A | pending | pending | pending |
| S4 | Current limit P3 | 1.01 A | 0.85–1.17 A | pending | pending | pending |
| S4 | Current limit P4 | 1.01 A | 0.85–1.17 A | pending | pending | pending |
| S4 | Current limit P5 | 1.01 A | 0.85–1.17 A | pending | pending | pending |
| S4 | Current limit P6 | 1.85 A | 1.59–2.15 A | pending | pending | pending |
| S4 | Current limit P7 | 2.22 A | 1.91–2.58 A | pending | pending | pending |
| S4 | Current limit P8 | 1.52 A | 1.30–1.76 A | pending | pending | pending |
| S4 | Start delay P1 | 0 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P2 | 16 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P3 | 35 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P4 | 75 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P5 | 160 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P6 | 350 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P7 | 7.5 ms | ±5 % | pending | pending | pending |
| S4 | Start delay P8 | 0 ms | ±5 % | pending | pending | pending |
| S5 | Hold-to-off time | 1.93 s | 1.36–3.36 s | pending | pending | pending |
| S5 | Trip: inputs off after TP8 drive | not modelled for a direct drive (30–105 µs in a real converter fault) | ≤ 100 µs | pending | pending | pending |
| S6 | I²C soak errors | 0 | 0 | pending | pending | pending |
| S7 | Ride-through, 24 V, busy | 10.6–11.5 ms | ≥ 8.7 ms | pending | pending | pending |
| S8 | P9 voltage, no load | 12.0 V | ≤ 12.34 V | pending | pending | pending |
| S8 | 12 V ripple after the ferrite | not modelled | ≤ 5 mV p-p | pending | pending | pending |
| G-LOOP5 | Phase / gain margin, real loads | 41.8–42.4° / 10.2–11.3 dB | ≥ 45° / ≥ 6 dB | pending | pending | pending |
| G-SYNC | DITH/SYNC duty | 34–63 % | 30–70 %, locked | pending | pending | pending |
| G-VIA | L1.1 via rise over board | not modelled | ≤ 15 °C | pending | pending | pending |
| G-OVLO | Ports open / close | 5.733 V / ≥ 5.133 V | 5.64–5.86 V / ≥ 5.13 V | pending | pending | pending |
| G-SYNC400 | Current into J4 pin 6 | ≤ 1.06 mA | ≤ 1.1 mA | pending | pending | pending |
| G-P8 | Load on P8 (slot S6), step 0 to 1.10 A | 10 of 10 | 10 of 10 | pending | pending | pending |
| G-HOTSTART | Ramp / in-rush at 85 °C | 6.7–15.6 ms | 6–16 ms / ≤ 0.6 A | pending | pending | pending |
| G-CLAMP | Negative peak at OUTn | about −1.0 to −1.2 V | not below −1.5 V | pending | pending | pending |
| G-BROWN | Box state after the sag | running, no fault | running, no fault | pending | pending | pending |
| G-P9NEG | Negative peak at OUT9 on a far-end short | not modelled | record; eFuse restarts | pending | pending | pending |
| G-THERM | U1 junction (board 1 mm from U1 + ψJB × loss), 6 A, fan at firmware speed | 98 °C (box air 55 °C, fan on); 109 °C (fan failed, 40 °C room); 120 °C (70 °C heated box, fan off) | ≤ 125 °C, no reset | pending | pending | pending |

## Colophon {-}

- **Document**: INC-PWR-TP revision 1.9, Preliminary.
- **Source**: `docs_oshwlab/src/INC-PWR-TP.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Power Board v1.0.0-rc.1 - Bring-up and Test Plan* (INC-PWR-TP, revision 1.9). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The board is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements exist yet; values are calculated, simulated or from datasheets, as marked.
