---
doc_id: INC-AOUT-BG
title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, parts left empty, reflow questions, checks on arrival and the pin-1 table"
doc_type: Build guide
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
  How the Audio OUT Card v1.0.0-rc.1 is ordered and built: the three public order files with their SHA-256, every
  JLCPCB board and assembly option with its reason, the two order remarks, the 12 positions
  left empty, the through-hole parts that JLCPCB solders by hand, the reflow questions to ask JLCPCB, the checks on
  arrival and the pin-1 and polarity table of all 79 polarised parts.
  Preliminary. Under development; no measured values.
keywords: [build guide, ordering, JLCPCB, PCBA, ENIG, POFV, Economic assembly, reflow, polarity, pin 1, Audio OUT Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-14, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, written from the order files", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio OUT card Rev A, AOUT card, OUT_card, PCB1); PhotoMOS changed to photorelay (Toshiba's term for the TLP172AM); the schematic, 3D model, placement list and assembly drawing files renamed to match; the schematic re-exported from the renamed project with the standard title block and a name line on every sheet, and two outdated sheet notes corrected (headphone gain −0.513; CS2100 note); the printed mark quoted with single spaces. No design, value or order change.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-15, status: Preliminary, change: "r1.2: naming corrections after r1.1 (former names: see 1.1): company name EcoFrames non-profit organisation; the printed mark quoted in full; official titles in the citation and the related documents. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.3", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance in the form used for all Inclusia Hub documents; order, review and approval dates and statements removed; safety notes of the README added as a box; related documents at revision 1.5. No change to the board. Technical text change: the card fits every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3; the pad and spring strip at the front guide are a condition for use", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AOUT-PB, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Product Brief", rev: "1.5"}
  - {id: INC-AOUT-DS, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Datasheet", rev: "1.5"}
  - {id: INC-AOUT-AR, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Design Analysis and Verification Report (Annex A defines the evidence IDs cited here)", rev: "1.5"}
  - {id: INC-AOUT-TP, title: "Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.5"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Before you start {#sec-before}

**Status: Preliminary. Under development; no measured values.** The reflow points of the assembly remark are OPEN (@sec-reflow). The fitted WSON version of the TPS3808 (U203) is rated 260 °C, MSL 1 (@sec-reflow). Nothing in this note has been tried on a real card yet.

> [!IMPORTANT] **If a part changes, the BOM changes.** Check on the day that every BOM line is matched and in stock, U201 (the AMS1117-3.3 regulator, LCSC C6186) among them. If a part changes, the BOM file changes, and with it its SHA-256. All checksums are kept in one place, @sec-sha, so that they can be updated in the next revision.

> [!WARNING] **Safety notes for the Audio OUT Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Take the headset off before the box is switched on or off: at power-off a step of up to about 5.4 V (calculated) can reach the headphones even when they are muted (to be measured).
> - XLR outputs 7 and 8 and the headphones share one digital level: raising one raises the other, and muting XLR 7 and 8 does not mute the headset.
> - Never feed phantom power into the outputs: that the card survives it, powered or not, is not proven yet.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

The Inclusia Hub is an open-source box for accessible screenings: film sound, audio description and interpretation. The motherboard sends eight channels of digital audio to the Audio OUT Card v1.0.0-rc.1 over TDM. The card turns them into eight balanced analogue line outputs on XLR sockets on the back panel, for amplifiers, hearing-loop drivers, assistive-listening transmitters or a mixing desk, plus an operator headphone output so that the operator can listen in. The outputs are muted by hardware until the Hub unmutes them, and they mute again if the 12 V supply is missing. This note tells a builder how the card is ordered, what the factory does and what to check when the boards arrive.

Numbers are marked [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN marks what the sources do not settle. Evidence IDs such as AOUT-JLC point to the design records listed in Annex A of INC-AOUT-AR. What the factory does and what you do:

- **JLCPCB** is specified to make the 6-layer board and to place all 422 parts of the bill of materials on the top side [D, AOUT-JLC]. That includes the six through-hole connectors J101, J1201 and J1401–J1404, which JLCPCB solders by hand, as the assembly remark asks (@sec-tht) [D, AOUT-JLC].
- **You** check the boards on arrival (@sec-inspect), run the bring-up of INC-AOUT-TP and fit the card into an audio slot of the Hub. No part is soldered by hand on the project's side: the project lead decided this [D, AOUT-DEC].

Skill: ordering is easy; the incoming inspection needs a magnifier or a microscope camera (10 times or more) and a multimeter; the bring-up needs a bench supply with a current limit and audio test equipment (INC-AOUT-TP). Cost: not stated in this note. Prices, fees and coupons change from day to day; read them on the order page on the day.

> [!CAUTION] The card carries parts that static electricity can damage, among them the converter U301 (PCM1690) and the op amps U204 and U401–U1101. Work at an ESD-safe bench with a wrist strap, and keep the cards in their anti-static bags until you use them.

> [!NOTE] Before the first power-up, look at the converter U301 under magnification. Its 48 pins sit only 0.5 mm apart [D], and its solder mask has no dam between the pins (@sec-u301). A solder bridge there is the most likely build fault [E, AOUT-DEC].

### Abbreviations {#sec-abbr}

@tab-bgabbr lists the abbreviations used in this note. The full list is in INC-AOUT-DS.

Table: Abbreviations used in this note {#tab-bgabbr}

| Abbreviation | Meaning |
|---|---|
| BOM, CPL | bill of materials; component placement list |
| DFM | design for manufacture: JLCPCB's own check of the files after the order |
| DNP | do not place: a footprint left empty |
| ENIG | electroless nickel immersion gold, a flat pad finish |
| ESD | electrostatic discharge |
| HTSSOP, TSSOP, VSSOP, HVSSOP | small-outline IC packages with leads on two sides; "H" packages have an exposed pad underneath |
| LCSC | the parts distributor whose part numbers (C…) JLCPCB uses |
| MSL | moisture sensitivity level: how long a part may be out of its dry pack before reflow |
| POFV | plated over filled via: a via filled with epoxy and capped with copper, so that a pad can sit on it |
| SHA-256 | a checksum that proves a file is unchanged |
| TDM | time-division multiplex: several audio channels on one data line |
| THT | through-hole technology: parts with pins that go through the board |
| XH | JST connector series used for the output leads and the headphone lead |

## What you need {#sec-need}

### Order files {#sec-files}

The public order files of v1.0.0-rc.1 are in the folder `order_files/` beside these documents. Upload all three exactly as published. @tab-files says what each file is; their SHA-256 checksums are in @sec-sha. The file names carry the design team's names for the layout states (“apO9c”, “apO9e”, @sec-made).

Table: Public order files {#tab-files}

| File | Size (bytes) | Content |
|---|---|---|
| `apO9e_gerber__Gerber_PCB1_2026-12-14.zip` | 996 434 [C] | Gerber and drill files of the board, EasyEDA Pro v4.1 one-click export |
| `apO9c_bom__Export_BOM.xlsx` | 11 877 [C] | Bill of materials in EasyEDA's export format: 59 lines, 422 parts, each with its LCSC part number [C] |
| `apO9e_CPL.xlsx` | 40 963 [C] | Placement of all 434 positions: centre and pad-1 position in millimetres, side (all top) and rotation. It includes the 12 positions that are not fitted; JLCPCB lists exactly those 12 as “not assembled”, because they are not in the BOM [D, AOUT-JLC] |

Two more files in `data/` help to find parts on the board; they are not uploaded to JLCPCB:

- `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv`: the placement file as a CSV, all 434 positions, the same content as `apO9e_CPL.xlsx` [C].
- `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf`: the assembly drawing (@sec-asmdrawing).

### Order-file checksums (update point) {#sec-sha}

> [!IMPORTANT] **Update point.** This is the only place in this note where the SHA-256 checksums of the order files are given. If a file changes, for example a BOM line (@sec-before), this table and @tab-files are updated together in a new revision of this note, and the change is listed in its revision history.

Table: SHA-256 of the public files {#tab-sha}

| File | SHA-256 | State |
|---|---|---|
| `order_files/apO9e_gerber__Gerber_PCB1_2026-12-14.zip` | e23468e6fc848c3b074dbeec8c5c5db99f122e33a65fba550458324e5b34b116 | File of this release [C] |
| `order_files/apO9c_bom__Export_BOM.xlsx` | 31906bd62643c5804448372600c63bf68c82a1fb3d13d20bf42167bfd9694355 | File of this release [C] |
| `order_files/apO9e_CPL.xlsx` | 206a7b0f8a71317abe629cb62c864a9d0b9aff75e1411298c74d169c1337e85f | File of this release [C] |
| `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv` | 2dd7eb4dbc2186b8144a9596f059badf9be7e5ea8ee93f11cb8c2bfe2b409f10 | Reference only, not uploaded [C] |
| `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf` | dd362ba639c6933a6a6cd769e2977130efc888fdd981cd2736dcec31c6b54565 | Reference only, not uploaded [C] |

Check each file before you upload it, and compare the result with @tab-sha:

```text
sha256sum apO9e_gerber__Gerber_PCB1_2026-12-14.zip apO9c_bom__Export_BOM.xlsx apO9e_CPL.xlsx   (Linux, macOS, Git Bash)
Get-FileHash -Algorithm SHA256 <file>                                                          (Windows PowerShell)
```

The two spreadsheet files carry their export time inside them. A new export of the same data gives a different checksum, even when every cell is the same: the placement file of the earlier state “apO9c” has a different SHA-256 from `apO9e_CPL.xlsx`, but all 435 rows (header and 434 positions) are identical [C, AOUT-ORD].

### What is in the Gerber zip {#sec-gerber}

The zip holds 18 files [C, AOUT-GBR]:

- **6 copper layers** [D, AOUT-LAY; C, AOUT-GBR]: top (L1, parts and signals), inner 1 (L2, solid ground), inner 2 (L3, signals), inner 3 (L4, ground), inner 4 (L5, ground fill with 12V_A strips, a 3.3 V island and VMID pieces), bottom (L6, signals, among them channel audio over the L5 ground);
- solder mask and silkscreen for both sides, paste for the top side only, the board outline (65.0 × 100.0 mm [C, outline Gerber]), a drill drawing and a document layer;
- two plated drill files, EasyEDA's flying-probe test file and a short how-to text from EasyEDA. There is no non-plated drill file: the board has no non-plated holes [C, drill files].

The plated drill file `Drill_PTH_Through.DRL` holds 1458 holes [C, drill files]: 1398 vias with a 0.2032 mm hole, 20 holes of 1.00 mm for the five XH connectors J1201 and J1401–J1404 (4 pins each), and 40 holes of 1.02 mm for the slot header J101. The second file, `Drill_PTH_Through_Via.DRL`, repeats the same 1398 vias; EasyEDA writes both files [C, drill files]. The vias have a 0.457 mm pad [D, AOUT-DEC].

The top side carries three fiducial marks of its own [D, AOUT-INS].

### How the order files were made {#sec-made}

1. **Design state.** The routed board was imported into EasyEDA Pro v4.1, checked there (design rule check after a reload: 0 connection errors [D, AOUT-DEC]) and passed the hardware inspector's order gate (@sec-precheck). The design team calls this state “apO9b”.
2. **Value changes (“apO9c”).** Before manufacture, after a second-model design review (AI-assisted), four resistor values were changed (design team decision) [D, AOUT-DEC; AOUT-REV]:
   - **R1211 and R1212: 10 kΩ** (were 100 kΩ). They pre-charge the headphone coupling capacitors C1204 and C1205; the time constant drops from about 24 s to about 4.4 s [C, AOUT-CALC].
   - **R1202 and R1206: 20 kΩ** (were 10 kΩ). They set the headphone gain, which rises from −0.256 to −0.513 [C, AOUT-CALC].
   - Same 0402 footprint, same nets and positions. The Gerber and drill files did not change [C, AOUT-GBR].
3. **Silkscreen only (“apO9d”, “apO9e”).** The top designators were moved or hidden where they could not fit (92 of 434 stay visible [D, AOUT-GBR]); then the test-point table and the test-point labels were added to the back silkscreen. Only the two silkscreen layers changed: copper, drills, mask, paste, BOM and CPL stayed as in apO9c [C, AOUT-GBR].
4. **Export.** EasyEDA Pro v4.1 exported the Gerber zip (one-click export, after save and reload), the BOM and the placement file. The files were uploaded as exported [D, AOUT-ORD].

How to rebuild the files from the design source is in @sec-annex-b.

### Parts of the BOM {#sec-bomparts}

The 59 BOM lines are 42 JLCPCB Basic parts and 17 Extended parts [C, AOUT-NET]. The project rule is “JLCPCB Basic parts first”; the 17 Extended lines are the ICs other than the AMS1117 regulator (the ID memory among them), the photorelays, the connectors, the 220 µF capacitors, the 4.7 µF 1210 and the 1 nF and 1.5 nF 0603 capacitors and the 47 Ω 1206 resistors, for which the design uses a part that is not in JLCPCB's Basic range [C, AOUT-NET]. JLCPCB matched all 59 lines to the same LCSC part numbers, with no stock warning [D, AOUT-JLC].

> [!NOTE] The placement file names the parts in its “Device” column too. For R1202, R1206, R1211 and R1212 that column still names the parts of the old values (0402WGF1002TCE and 0402WGF1003TCE), while its “Comment” and “Value” columns give the new values, 20 kΩ and 10 kΩ [C, AOUT-ORD]. JLCPCB takes the parts from the BOM and only the position, side and rotation from the placement file. The BOM is right: 20 kΩ (C25765) and 10 kΩ (C25744) [D, AOUT-DEC].

### Parts you buy separately {#sec-separate}

None for the card itself: JLCPCB fits every part of the BOM, the through-hole connectors included [D, AOUT-JLC]. The leads that connect the card belong to the Hub enclosure and its harness, not to this order [D, AOUT-ORD]. @tab-extra lists them so that a builder can plan them.

Table: Items that connect the card but are not in this order {#tab-extra}

| Item | Where it plugs in | Notes |
|---|---|---|
| Four XLR output leads | J1401, J1402, J1403, J1404 (JST XH, 4 pins, side entry) | Two channels per lead: pin 1 = hot and pin 2 = cold of the odd channel, pin 3 = hot and pin 4 = cold of the even channel (J1401: CH1 and CH2; J1402: CH3 and CH4; J1403: CH5 and CH6; J1404: CH7 and CH8) [D, AOUT-NET]. The back silkscreen labels each pin (“CH1 H”, “CH1 C” …) [D, AOUT-GBR]. Mating housing JST XHP-4 with XH crimp contacts [D, JST XH catalogue]. The lead itself and the XLR ground connection: INC-AOUT-DS and the harness list (OPEN) |
| Headphone lead | J1201 (JST XH, 4 pins, side entry) | Pin 1 = left, pin 2 = right, pins 3 and 4 = ground [D, AOUT-NET]; back silkscreen “HP L”, “HP R”, “GND”, “GND” [D, AOUT-GBR]. To the operator headphone jack of the enclosure; housing JST XHP-4 [D, JST XH catalogue] |

### Tools {#sec-tools}

For the checks on arrival: an ESD-safe bench and wrist strap, a magnifier or microscope camera (10 times or more [D, AOUT-TST]) and a multimeter. For the bring-up: the equipment list of INC-AOUT-TP (bench supply for 12 V and 5 V with a current limit, the Hub or a slot test jig, an audio interface) [D, AOUT-TST].

### Firmware images {#sec-fwimages}

Not applicable: the card has no processor. The Hub firmware sets up the card over the slot bus (@sec-program).

## Ordering the PCB and assembly {#sec-order}

This chapter records the order form as it was filled in [D, AOUT-JLC]. The order page of JLCPCB changes. Read it again on the day you order, and note any field that has changed.

### PCB options {#sec-pcbopt}

@tab-pcbopt lists the board options with the reason for each.

Table: JLCPCB PCB options, with the reason for each {#tab-pcbopt}

| Option | Setting | Why |
|---|---|---|
| Base material, layers | FR-4, 6 layers | The project lead chose 6 layers (design decision): solid ground layers L2 and L4 next to the signal layers, and L5 for the 12V_A strips, so that eight channel strips and the converter fit on 65 × 100 mm [D, AOUT-DEC; AOUT-LAY] |
| Size | 65 × 100 mm, read by JLCPCB from the outline Gerber | Card outline of the slot standard [D, AOUT-DEC] |
| Quantity | 5 boards, 1 design | Suggested for a prototype run: 2 of the 5 assembled (@tab-pcbaopt), 3 bare [D, AOUT-JLC] |
| Thickness | 1.6 mm | Slot guides and the slot header J101 [D, AOUT-DEC]. JLCPCB's form gives 1.538 mm as the nominal thickness of this stack-up (JLC06161H-3313); the note was accepted [D, AOUT-JLC] |
| Material type | FR-4 TG155 | Set by JLCPCB's form: the 0.2 mm via option forces TG155 [D, AOUT-JLC]. TG155 is also what the slot standard asks for [D, AOUT-DEC] |
| Specify stack-up | Yes: JLC06161H-3313 | The 6-layer 1.6 mm stack-up chosen for the card (design team decision) [D, AOUT-DEC] |
| Impedance control | No requirement | The card has no impedance-controlled nets: audio, slow control and a 12.288 MHz TDM clock over short runs on L1 above the L2 ground [D, AOUT-LAY] |
| Copper weight | 1 oz outer, 0.5 oz inner | The copper of stack-up JLC06161H-3313 [D, AOUT-JLC] |
| Surface finish | ENIG, 1 µ″ gold | Project decision: ENIG on all boards. The 0.5 mm pitch converter U301 and the 0.65 mm pitch TSSOP and VSSOP parts need a flat finish [D, AOUT-DEC] |
| Solder mask, silkscreen | Green mask, white silkscreen | The same on every project board [D, AOUT-ORD] |
| Via covering | Epoxy filled & capped (POFV) | The board has vias inside pads (@sec-viaep); a via in a pad must be filled and capped, so that solder does not drain into it (project decision) [D, AOUT-DEC] |
| Minimum via hole / diameter | 0.2 mm / (0.3 / 0.35 mm) | The board's vias have a 0.2032 mm hole and a 0.457 mm pad [C, drill files; D, AOUT-DEC]; the 0.2 mm option is the one that covers them. JLCPCB's form then forces TG155 and the 4-wire Kelvin test [D, AOUT-JLC] |
| Board outline tolerance | ±0.2 mm (regular) | JLCPCB's regular option [D, AOUT-JLC] |
| Confirm production file | No | The files were checked layer by layer before upload (@sec-precheck); JLCPCB's edited production files are not reviewed for this order [D, AOUT-JLC] |
| Mark on PCB | Remove mark | The card has no position reserved for JLCPCB's order number; without this option JLCPCB would place it where it likes [D, AOUT-ORD] |
| Electrical test | Flying probe, fully tested, plus the 4-wire Kelvin test | Bare-board test for opens and shorts; the zip carries EasyEDA's flying-probe file. The Kelvin test comes with the 0.2 mm via option [D, AOUT-JLC] |
| Quality standard | IPC Class 2 | The standard class for this kind of product [D, AOUT-JLC] |
| Other paid options (gold fingers, castellated holes, edge plating and similar) | None | Not used on the card [D, AOUT-JLC] |
| PCB remark | The text below | States the via treatment in words [D, AOUT-JLC] |

**PCB remark to enter** (one line, 105 characters [C]):

```text
Epoxy filled & capped (POFV) for all 0.20 mm drill vias, including via-in-pad; no component holes filled.
```

In plain words: every small via is filled and capped, also the vias that sit inside a pad; the 60 component holes [C] stay open, because pins go through them.

### Vias in pads {#sec-viaep}

By design, many vias sit inside pads or touch them, to free room for routing and to reach the power layers by the shortest path [D, AOUT-DEC]. They are all filled and capped (POFV, @tab-pcbopt). The design records list [D, AOUT-DEC; AOUT-INS]:

- **0402 capacitors and resistors on a supply net with a via in one pad**: C401, C501, C601, C801, C901, C1101 (12V_A); C105, C1301 (3V3); R101 (3V3_SLOT); R511, R512, R712, R1005 (VMID); and 15 parts with a via partly in one pad: C202, C206, C211, C214, C219, C302, C303, C306, C309, R207, R210, R214, R215, R216, R219. That is 28 parts, as in the hardware inspector's order-gate count. Small parts with a via in one pad can stand up on end during reflow (tombstone); the incoming inspection looks for this (@sec-inspect).
- **Small-pitch ICs**: U102 pins 1, 5, 6 and 8; U202 pins 4, 5, 6 and 8; U203 pins 1 and 5 and its exposed pad; U1301 pins 1, 3, 7, 9, 11, 15, 16, 22 and 24. On the 0.65 mm pitch parts the via ring is a little wider than the pad; at least 0.10 mm of copper is left to the next pad [C, AOUT-DEC].
- **U301 (PCM1690)**: on pins 1, 9, 24, 28, 46 and 48 the via drill lies 25–47 % inside the pad [C, AOUT-INS].

If a via were not filled and capped, solder could drain from the joint into it. The order relies on JLCPCB's POFV process for all of them; the PCB remark repeats this.

### Assembly options {#sec-pcbaopt}

@tab-pcbaopt lists the assembly options with the reason for each.

Table: JLCPCB assembly options, with the reason for each {#tab-pcbaopt}

| Option | Setting | Why |
|---|---|---|
| Assembly type | Economic | Card build standard: one-sided assembly in small numbers, fixed reflow at 255 ± 5 °C [D, AOUT-DEC]. JLCPCB's form offered it for this 6-layer board [D, AOUT-JLC] |
| Assembly side | Top side only | All parts are on the top side; the bottom side has no parts and carries the brand block, the connector pin labels and the test-point table in silkscreen [D, AOUT-ORD; AOUT-GBR] |
| Assembly quantity | 2 of the 5 boards | Suggested prototype quantity [D, AOUT-JLC] |
| Tooling holes | Added by JLCPCB | The design has no holes of its own for this [C, drill files] |
| Confirm parts placement | Yes | After payment JLCPCB shows its placement for approval, with 72 hours to answer before it goes ahead on its own [D, AOUT-JLC]. It is the last chance to catch a turned part (@sec-annex-a) |
| Parts selection | By customer | The parts are the LCSC part numbers of the BOM, chosen by the design team [D, AOUT-JLC] |
| Bake components | No | Project default for every JLCPCB order [D, AOUT-ORD]. The TPS7A4901 (U202) is moisture level 2 with a one-year floor life [D, AOUT-DSR] |
| Photo confirmation | No | Project default for every JLCPCB order [D, AOUT-ORD] |
| Board cleaning, conformal coating | No | Not requested for this prototype run [D, AOUT-JLC] |
| Flying-probe test of the assembly, function test | No | Not requested; the first cards are tested on the bench with INC-AOUT-TP [D, AOUT-JLC] |
| Solder paste | High temperature (lead-free) | JLCPCB's default for this build, matched to the 255 ± 5 °C profile [D, AOUT-JLC] |
| Nitrogen reflow | Yes | JLCPCB's default for Economic assembly, kept [D, AOUT-JLC] |
| Packaging | Anti-static | JLCPCB's default [D, AOUT-JLC] |
| Through-hole parts | J101, J1201, J1401–J1404 soldered by JLCPCB by hand | Through-hole parts are not reflowed in Economic assembly; the XH connectors have no reflow rating (@sec-tht) [D, AOUT-DSR; AOUT-JLC] |
| Files | `apO9c_bom__Export_BOM.xlsx` and `apO9e_CPL.xlsx` | 59 of 59 lines matched at the quote [D, AOUT-JLC]; U201: OPEN (@sec-before) |
| Assembly remark | The text below | The U301 mask, the through-hole parts and the reflow questions (@sec-reflow) [D, AOUT-JLC] |

JLCPCB reviews the assembly remark before it confirms the assembly; any extra work it asks for is agreed then [D, AOUT-JLC].

**Assembly remark to enter** (475 characters [C]):

```text
1) U301 HTSSOP-48, 0.5 mm pitch: solder-mask gang relief (no dam between pins) is acceptable.
2) THT J101, J1201, J1401-J1404: hand solder, not reflow.
3) Reflow 255+/-5 C: please confirm OK for these parts with no published >=260 C rating:
   C2152276 (no MSL), C970695 (260 C 5 s, 1 reflow), C7171, C8598, C2500, C20526, C8542,
   C2060969, C1002, C1015, C2286, C385986, C1555, C1567, C43847, C107039, C6186, C94590,
   C181276. If not possible, please contact us before production.
```

(The remark is three lines; item 3 is wrapped here to fit the page.) In plain words, the remark asks JLCPCB for three things [D, AOUT-JLC]:

1. **U301 mask.** JLCPCB may open the solder mask of each pin row of U301 as one window, with no mask dam between the pins (@sec-u301).
2. **Through-hole connectors.** Solder J101, J1201 and J1401–J1404 by hand, not in the reflow oven (@sec-tht).
3. **Reflow confirmation.** Confirm that the 19 part types of @tab-reflowlist are fine at 255 ± 5 °C, and contact the project before production if not.

### Shipping, customs and payment {#sec-ship}

These are the project lead's steps and are not recorded in this note.

### Parts not fitted (DNP) {#sec-dnp}

The design has 434 positions; 422 are fitted by JLCPCB and 12 stay empty on purpose [D, AOUT-NET; C]. They are in the placement file but not in the BOM, and JLCPCB's order page listed exactly these 12 as “not assembled” [D, AOUT-JLC]. @tab-dnp lists them. Positions are in millimetres from the lower-left corner, top view, slot header J101 at the bottom [D, AOUT-LAY].

Table: Positions left empty on purpose (12) {#tab-dnp}

| Position | Net | Centre (x, y) mm | What | When to fit |
|---|---|---|---|---|
| R102 | ID_WP to GND | (37.52, 22.28) [D] | 0 Ω link, 0402 (it would be LCSC C17168) | Never. With R102 open, R101 pulls the write-protect pin high and the memory cannot be written [D, AOUT-NET]. To write the ID record, the two pads are shorted for a moment with a spring probe or tweezers, with no soldering (@sec-program) [D, AOUT-DEC] |
| TP1501 | 5V_SLOT | (1.57, 87.46) [D] | Bare test pad, Keystone 5017 land pattern | Never: a pad only |
| TP1505 | VCC_A | (50.67, 45.46) [D] | Bare test pad, Keystone 5017 land | Never |
| TP1506 | VMID | (50.67, 53.66) [D] | Bare test pad, Keystone 5017 land | Never |
| TP1507 | 12V_LED | (50.67, 61.96) [D] | Bare test pad, Keystone 5017 land; no silkscreen label (no free spot) | Never |
| TP1508 | SUP_OK | (50.67, 70.16) [D] | Bare test pad, Keystone 5017 land | Never |
| TP1509 | DAC_BCK | (26.40, 9.88) [D] | Bare round test pad, 1.10 mm [D, AOUT-DEC] | Never |
| TP1510 | DAC_LRCK | (17.28, 9.88) [D] | Bare round test pad, 1.10 mm | Never |
| TP1511 | DAC_DIN | (29.05, 9.88) [D] | Bare round test pad, 1.10 mm | Never |
| TP1512 | SDA | (60.80, 21.80) [D] | Bare test pad, Keystone 5017 land | Never |
| TP1513 | SCL | (58.81, 97.97) [D] | Bare test pad, Keystone 5017 land | Never |
| TP1514 | GND | (58.60, 26.67) [D] | Bare test pad, Keystone 5017 land; the ground reference for every measurement | Never |

The paste layer has paste on R102 and on the test pads [D, AOUT-INS]. They may come back with a thin layer of solder on them; this is normal and was accepted [D, AOUT-DEC].

There is no test pad for 3V3, 3V3_SLOT or 12V_A. Probe them at a capacitor pad instead (@tab-rails) [D, AOUT-TST].

Parts that appear in early design notes but were **deleted from the design** (they are not DNP and have no footprint on the board): the CS2100 clock chip and its crystal and parts (Y301, C311–C313, R305, R306), R302, R1304 and C314 [D, AOUT-DEC].

### Through-hole parts soldered by JLCPCB {#sec-tht}

Six parts have pins that go through the board. JLCPCB solders them by hand after reflow, as item 2 of the assembly remark asks [D, AOUT-JLC]. @tab-tht lists them.

Table: Through-hole parts, soldered by hand by JLCPCB {#tab-tht}

| Part | What | Holes | Soldering facts |
|---|---|---|---|
| J101 | 2 × 20 right-angle pin header, 2.54 mm, Ckmtw B-2100R40P-B110 (LCSC C124369) | 40 × 1.02 mm [C, drill files] | Through-hole; the slot connector. Its body sits on the bottom edge and the pins point down past the edge into the motherboard slot [D, AOUT-DEC] |
| J1201, J1401, J1402, J1403, J1404 | JST S4B-XH-A(LF)(SN), 4 pins, 2.5 mm, side entry (LCSC C157925) | 5 × 4 × 1.00 mm [C, drill files] | Rated for wave or dip soldering at 260 ± 5 °C for 5 ± 0.5 s; JST publishes no reflow or pin-in-paste rating, so they are not reflowed [D, AOUT-DSR, JST XH product specification §4.3.5.2] |

Some tracks pass the through-hole pads of J101 and of the XH connectors at 0.15–0.26 mm, under solder mask [D, AOUT-ORD]. A fine soldering tip and little solder keep the joints clear of them; this applies to any later rework too.

### Reflow and soldering notes {#sec-reflow}

- **Profile.** JLCPCB's Economic assembly reflows at a fixed 255 ± 5 °C, which cannot be changed [D, AOUT-DSR].
- **Rule.** So every reflowed part should have a published reflow rating of 260 °C or more (card build standard). A part without one goes on the question list for JLCPCB [D, AOUT-DEC].
- **The question list.** For the 19 part types of @tab-reflowlist (150 parts [C]) the design team did not find a published rating of 260 °C or more in the makers' documents on file, or found one with no margin [D, AOUT-DSR]. **OPEN: the documents on file do not fully cover this profile for these parts.** In the assembly remark, ask JLCPCB to confirm each of them (item 3). The list is a precaution: none of these parts is known to be unsuitable.
- **TLP172AM (K401–K1202).** Toshiba publishes a 260 °C peak for at most 30 s within 5 °C of the peak, one or two reflows; it publishes no moisture level [D, Toshiba TLP172AM data sheet §15.1; AOUT-DSR]. Ask JLCPCB how it stores and handles a part without a moisture level (OPEN).
- **RVT1C221M0607 220 µF (C1204, C1205).** Rated for 260 °C for at most 5 s at the peak, at most 90 s above 217 °C, one reflow only [D, DMBJ RVT series specification §10; AOUT-DSR]. That is exactly the top of the Economic profile, with no margin. The card has one assembled side, so there is only one reflow pass [D].
- **If JLCPCB says no** for a part, a third party fits it after reflow with the same footprint, or it is replaced by a part with a published rating of 260 °C or more and the checks are run again; the project lead does not hand-solder [D, AOUT-DEC].
- **U203 (TPS3808G01DRVR, WSON-6, LCSC C477447)** is not on the question list: the fitted WSON version is rated Level-1-260C-UNLIM (260 °C peak, moisture level 1) in TI's Package Option Addendum [D, AOUT-DSR].
- **All other reflowed parts**, U203 included, have a published rating of 260 °C or more [D, AOUT-DSR].
- **Through-hole connectors** do not go through the reflow oven (@sec-tht).

Table: Parts for which to ask JLCPCB for a reflow confirmation (assembly remark item 3) {#tab-reflowlist}

| LCSC | Part | Designators | Qty |
|---|---|---|---|
| C2152276 | Toshiba TLP172AM photorelay, SO-6 (no moisture level published) | K401, K402, K501, K502, K601, K602, K701, K702, K801, K802, K901, K902, K1001, K1002, K1101, K1102, K1201, K1202 | 18 [C] |
| C970695 | DMBJ RVT1C221M0607, 220 µF 16 V aluminium (260 °C for 5 s, one reflow) | C1204, C1205 | 2 [C] |
| C7171 | Kyocera AVX TAJA106K016RNJ, 10 µF 16 V tantalum | C203, C220 | 2 [C] |
| C8598 | CJ B5819W SL Schottky diode, SOD-123 | D203, D204 | 2 [C] |
| C2500 | Nexperia BAV99 dual diode, SOT-23 | D401–D1202 (18 parts: two per channel and two for the headphones) | 18 [C] |
| C20526 | CJ MMBT3904 NPN transistor, SOT-23 | Q201, Q401, Q501, Q601, Q701, Q801, Q901, Q1001, Q1101, Q1201 | 10 [C] |
| C8542 | CJ SS8550 PNP transistor, SOT-23 | Q202 | 1 [C] |
| C2060969 | Microchip AT24CS02 ID memory, SOT-23-5 | U101 | 1 [C] |
| C1002 | Sunlord GZ1608D601TF ferrite bead, 0603 | FB401, FB402, FB501, FB502, FB601, FB602, FB701, FB702, FB801, FB802, FB901, FB902, FB1001, FB1002, FB1101, FB1102 | 16 [C] |
| C1015 | Sunlord GZ2012D101TF ferrite bead, 0805 | FB201 | 1 [C] |
| C2286 | KENTO KT-0603R red LED | LED1301, LED1302 | 2 [C] |
| C385986 | Taiyo Yuden HMK325C7475KMHPE, 4.7 µF, 1210 | 4 per channel: C406–C409, C506–C509 … C1106–C1109 | 32 [C] |
| C1555 | FH 22 pF C0G, 0402 | C405, C505, C605, C705, C805, C905, C1005, C1105 | 8 [C] |
| C1567 | FH 47 pF C0G, 0402 | C1202, C1203 | 2 [C] |
| C43847 | FH 1 nF, 0603 | C410, C411, C510, C511 … C1110, C1111 (2 per channel) | 16 [C] |
| C107039 | Yageo 1.5 nF C0G, 0603 | C404, C504, C604, C704, C804, C904, C1004, C1104 | 8 [C] |
| C6186 | AMS1117-3.3 regulator, SOT-223 | U201 | 1 [C] |
| C94590 | TI OPA1612AIDR dual op amp, SOIC-8 | U204, U401, U501, U601, U701, U801, U901, U1001, U1101 | 9 [C] |
| C181276 | TI PCM1690DCAR eight-channel converter, HTSSOP-48 | U301 | 1 [C] |

Total: 19 part types, 150 parts [C].

### U301 solder mask (gang relief) {#sec-u301}

U301, the PCM1690 converter, comes in an HTSSOP-48 package with 0.5 mm pin pitch and an exposed pad [D, TI PCM1690 data sheet]. With the footprint as drawn, the solder mask between two pins would be 0.092 mm wide, below JLCPCB's 0.10 mm minimum for green mask [C, AOUT-INS]. JLCPCB will therefore open each pin row as one window (gang relief). The design team accepted this for v1.0.0-rc.1, on three conditions [D, AOUT-DEC]:

- the assembly remark tells JLCPCB that gang relief is acceptable (item 1);
- every card gets a magnified check of all U301 pins for solder bridges before it is powered (@sec-inspect, step 5);
- The next board version sets a mask expansion that gives a dam of about 0.13 mm [C, AOUT-DEC].

Without a mask dam a solder bridge between two pins is more likely [E].

### Assembly drawing {#sec-asmdrawing}

Only 92 of the 434 designators fit on the top silkscreen [D, AOUT-GBR]. The others are in the assembly drawing `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_assembly_drawing.pdf` (4 pages, A3 [C]):

- page 1: the whole top side with every designator;
- pages 2–4: enlarged bands, from the top down: the headphone stage and channels 6–8 (y 66–101 mm), channels 1–5 (y 33–68 mm), and the converter, power and slot header J101 (y −1 to 35 mm) [D, assembly drawing].

The drawing is a top view made from the placement file. A red dot marks pad 1 of each part, grey dashed outlines with an asterisk mark the positions that are not fitted, and yellow marks the pads [D, assembly drawing]. Its legend calls pad 1 “pin 1 / + / cathode”; for the two LEDs pad 1 is the **anode** (@sec-annex-a). The drawing was made from layout state “apO9d”; the top side did not change in the released state “apO9e” [D, AOUT-ORD].

### Checks made on the order files {#sec-precheck}

- **Gerber** [C, AOUT-GBR]:
  - outline 65.0 × 100.0 mm;
  - the copper, drill, mask and paste files of the release zip are identical to those the hardware inspector checked at the order gate; apO9d changed only the top silkscreen and apO9e only the bottom silkscreen, with no ink lost and at least 2.0 mm from any mask opening;
  - net check of the Gerber against the netlist: 0 opens [D, AOUT-INS].
- **Design rule check** in EasyEDA after the board was reloaded: 0 connection errors; every remaining item triaged and accepted by the design team [D, AOUT-DEC].
- **Hardware inspector (AI-assisted)** [D, AOUT-INS]:
  - order gate: PASS, no severity-1 finding; its points G1–G7 were ruled on by the design team (among them the U301 gang relief, @sec-u301);
  - BOM rows after the value changes: PASS;
  - top silkscreen after apO9d: PASS; back silkscreen after apO9e: PASS;
  - the filled JLCPCB order form and the full order set: SUBMIT-OK.
- **JLCPCB BOM match** at the quote: 59 of 59 lines confirmed, all with the BOM's LCSC part numbers, no stock warning [D, AOUT-JLC].
- **JLCPCB “not assembled” list**: exactly the 12 positions of @tab-dnp [D, AOUT-JLC].
- **JLCPCB placement preview**: pad 1 or polarity of all 79 polarised parts checked by eye against the expected direction from the placement file: 79 as expected, 0 wrong (@sec-annex-a) [C, AOUT-JLC]. No part was moved or rotated in the viewer [D, AOUT-JLC].
- **Back silkscreen** in JLCPCB's preview: the new test-point table and labels are present. JLCPCB's bottom view shows the back as seen through the board from the top, so its text looks mirrored there; that is normal [D, AOUT-JLC].

JLCPCB's preview is for reference only. Its own placement result comes after payment (“Confirm parts placement”, @tab-pcbaopt) and has to be checked then.

## Incoming inspection {#sec-inspect}

Check each assembled card before any power is applied. Judge the solder joints by IPC-A-610, class 2. A card that fails a check stays unpowered; write the fault into its unit record (@sec-record).

Positions are in millimetres from the lower-left corner, top view: front edge (x = 0) on the left, rear edge with the output connectors (x = 65) on the right, slot header J101 at the bottom (y = 0) [D, AOUT-LAY]. These are the x and y of the placement file. INC-AOUT-DS calls the same axes card y and card z, after the slot standard.

> [!NOTE] Most designators are not printed on the board: only 92 of the 434 [D, AOUT-GBR]. Find a part by its centre in `data/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_CPL_full_434_parts.csv`, or in the assembly drawing (@sec-asmdrawing). The Name/Rev/Date text near the top edge (y 99–100.6 mm) is small and may be clipped at the edge; this was accepted [D, AOUT-DEC].

1. **Count and identity.** Count the assembled and the bare boards against your order. The back silkscreen reads “INCLUSIA AUDIO OUT CARD”, “REV A 2026-12”, “Designed in Dryopi 2026” and “CERN-OHL-S-2.0”, with the EcoFrames mark, the open-hardware gear and a QR code that opens the project's YouTube channel (https://www.youtube.com/@inclusiahub). The silkscreen “INCLUSIA AUDIO OUT CARD / REV A 2026-12” on the cards marks Audio OUT Card v1.0.0-rc.1. It also carries the pin labels of J1401–J1404 and J1201, the test-point table and a label at each test pad except TP1507 [D, AOUT-GBR].
2. **No order number.** There is no JLCPCB order number anywhere on the board (“Remove mark”).
3. **Empty positions are empty.** R102 and the 11 test pads carry no part (@tab-dnp). A thin layer of solder on them is normal; a solder bridge to a neighbouring pad is not.
4. **Polarity and pin 1.** Check every polarised part against @tab-polarity (@sec-annex-a). The quickest groups to check: the 16 channel BAV99 at x 37.5–41.4 mm (D1201 and D1202 at x ≈ 29 mm) and the 16 photorelays in two columns at x ≈ 20.2 and 24.7 mm all sit the same way [C]; C1204 and C1205 have their black (negative) band on the right; C203 and C220 have their tantalum band (positive) on the right [D, AOUT-DSR; C].
5. **U301 (PCM1690, 0.5 mm pitch).** Under 10 times magnification or more: all 48 pins soldered, no solder bridge, no lifted pin [D, AOUT-TST]. The mask between the pins is open (@sec-u301), so look closely. The exposed pad cannot be checked without X-ray; the bring-up proves it by function. A bridge means: do not power the card; a third party reworks it [D, AOUT-DEC].
6. **Other fine-pitch ICs.** U1301 (TSSOP-24), U102 (VSSOP-8), U202 (HVSSOP-8 with exposed pad) and U203 (WSON-6): side fillets on every pin, no bridges. These parts have filled vias in some pads (@sec-viaep); the joints there should look like the others.
7. **No tombstones.** The 0402 parts with a via in a pad (@sec-viaep) lie flat with both ends soldered [D, AOUT-TST].
8. **Slot header J101.** The plastic body sits on the bottom edge; the 40 pins point straight down past the edge, all parallel. Pin 1 is at the left end of the row next to the board, pad 1 at (8.37, 4.04) mm [C, AOUT-ORD]. All 40 joints are filled.
9. **Output and headphone connectors J1401–J1404, J1201** (JST XH, side entry). Their openings face the rear edge [D, AOUT-DEC]. Each housing sits flat, and each of the 4 pins shows a full solder fillet on the bottom side. Pin 1 is the pin nearest the slot header (@tab-polarity).
10. **Photorelays K1201 and K1202** (headphone mute, near the top-left corner) are turned by 90° against the 16 channel relays; pin 1 is on the right, lower pad [C, AOUT-ORD].
11. **No shorts.** Measure the resistance from each supply rail to ground, with the card unpowered, the meter's + lead on the rail and − on TP1514 (@tab-rails). Any reading below 1 kΩ: do not power the card; look for a solder bridge or a turned part on that rail [D, AOUT-TST].

Table: Supply rails to ground before the first power-up {#tab-rails}

| Rail | Probe at | Position (x, y) mm | Pass |
|---|---|---|---|
| 12V_SLOT | C205 pad 1 | (7.81, 18.27) [D] | above 1 kΩ [D, AOUT-TST] |
| 12V_A | C207 pad 1 | (7.81, 20.69) [D] | above 1 kΩ [D, AOUT-TST] |
| 5V_SLOT | TP1501 | (1.57, 87.46) [D] | above 1 kΩ; about 2.2 kΩ, the bleeder R201 [E, AOUT-TST] |
| 3V3 | C307 pad 1 | (19.79, 9.98) [D] | above 1 kΩ; about 6.8 kΩ, the bleeder R202 [E, AOUT-TST] |
| 3V3_SLOT | C101 pad 1 | (35.78, 22.23) [D] | above 1 kΩ; it has no bleeder and may read very high [E] |
| VCC_A | TP1505 | (50.67, 45.46) [D] | above 1 kΩ [D, AOUT-TST] |

The unpowered checks of INC-AOUT-TP repeat these readings and add the pin map of J101 [D, AOUT-TST]. If INC-AOUT-TP gives other limits, INC-AOUT-TP wins.

## Hand assembly {#sec-hand}

Not applicable: JLCPCB fits all 422 parts, including the six through-hole connectors; no part is soldered by hand on the project's side [D, AOUT-JLC; AOUT-DEC].

The assembly remark asks JLCPCB to contact you before production if it cannot fit a part of @tab-reflowlist. The fall-back is a third party that fits the part [D, AOUT-DEC].

## Programming and identification {#sec-program}

The card has no processor and no firmware of its own. The Hub firmware sets up the I/O expander U1301 (address 0x24) and the converter U301 (address 0x4E) over the slot bus, and unmutes the outputs in a fixed order [D, AOUT-FW]; INC-AOUT-DS describes this interface.

- **ID record.** The card's ID record goes into the AT24CS02 memory U101 at address 0x50 [D, AOUT-NET; AOUT-FW]. R101 holds the memory's write-protect pin high, so the memory cannot be written while R102 is empty [D, AOUT-NET]. To write the record, no soldering is needed and R102 stays empty: at the bench bring-up, a temporary short across the two R102 pads (a 2-pin spring probe or tweezers) is held while the Hub's `id write <slot>` command runs. The write takes under 1 s [D] and is checked by CRC and read-back; it is done once per card [D, AOUT-DEC]. If a card's ID memory is still blank, a bench-only service command of the Hub, run only by the project lead and logged, lets it act as an Audio OUT Card v1.0.0-rc.1 in its slot [D, AOUT-DEC]. The next board version releases the write protection through the slot expander instead [D, AOUT-DEC].
- **Serial number.** The AT24CS02 holds a factory serial number of 128 bits (16 bytes). It is read at device address 0x58, starting at word address 0x80, all 16 bytes in one read [D, Microchip AT24CS02 data sheet]. Use it as the card serial in the unit record.
- **Label.** Not decided for this prototype run (OPEN).

## Per-unit production test {#sec-test}

Every card passes the short production test of INC-AOUT-TP before it goes into a Hub. The steps and their pass limits are in INC-AOUT-TP, section “Production test, every card (stage 11)”, table “Production test per card” (`#tab-prod`). This note does not repeat the limits, so that there is only one copy of them.

The production test covers [D, AOUT-TST]:

- the look at U301 under magnification;
- the supply rails to ground, unpowered (as in @tab-rails);
- the 5 V current and the 3.3 V rail;
- the bus scans: the ID memory, the expander and the converter. The converter (0x4E) is read after the TDM clocks start, because whether it answers before that is OPEN;
- the 12 V current, muted;
- the analogue rails VCC_A, VMID and 12V_PRE. VMID is checked as half of 12V_A, within ± 0.2 V, so the limit follows the slot's 12 V;
- a mute check on one channel;
- the output level of every channel, and the headphone level.

Store the results with the card serial (@sec-program) [D, AOUT-TST].

## Installing into the Hub {#sec-install}

A user and integration guide for the card is not written yet (OPEN). Before a card goes in, it has passed @sec-test and its unit record is complete. The points that belong to the build:

- **Slot.** The card fits every slot S1 to S7 of the Motherboard v1.0.0-rc.2 or v1.0.0-rc.3, once that slot's 12 V jumper is fitted; usual place S2 [D, AOUT-DEC; AOUT-FW]. Condition for use: the card is pressed to the front guide with the pad and the spring strip, never with the pad alone [D, AOUT-DEC]. **Never run the card at heavy load without the pad and the spring strip.**
- **12 V.** Fit the 12 V jumper of that slot on the motherboard. Without it the expander's 12 V input reads 0, the firmware reports “12 V missing” and the outputs stay muted [D, AOUT-FW].
- **Leads.** Dress the XH leads downward. The headphone lead on J1201 reaches above the level where the IN1 light fibre crosses behind the card; bend its wires down, away from the fibre, and do not press the fibre [D, AOUT-ORD].
- **Order of unmuting.** The firmware waits at least 16 s after the card's 12 V comes up before it unmutes a line output, and at least 20 s before it unmutes the headphones [D, AOUT-FW]. A card that stays muted for the first seconds is working as designed.

## Unit record {#sec-record}

Keep one record per card. @tab-unitrec is the form.

Table: Unit record (one copy per card) {#tab-unitrec}

| Field | Entry |
|---|---|
| Card serial (factory serial of U101 at 0x58) | (to fill in) |
| Board version | v1.0.0-rc.1 (silkscreen “INCLUSIA AUDIO OUT CARD / REV A 2026-12”) |
| Order files | SHA-256 as in @tab-sha of the revision of this note that matches the order; note the revision |
| Boards received | (date, condition) |
| Incoming inspection (@sec-inspect, steps 1–11) | (pass or fail per step, date, by whom) |
| JLCPCB answers on the parts of @tab-reflowlist | (to fill in) |
| U203 (WSON-6) joints and function of the 12 V supervisor | (to fill in) |
| JLCPCB placement result checked (date) | (to fill in) |
| BOM line of U201 as fitted (AMS1117-3.3 or a replacement) | (to fill in) |
| ID record written (date; R102 pads shorted during `id write`, CRC and read-back passed) | (to fill in) |
| Production test results (INC-AOUT-TP) | (to fill in) |
| Rework, and empty positions fitted later with the reason | (what, by whom, date, or “–”) |
| Slot and Hub serial | (to fill in) |
| Notes | (to fill in) |

## Troubleshooting the build {#sec-trouble}

@tab-trouble lists the build faults to look for first. Faults found in the bring-up are covered in INC-AOUT-TP.

Table: Build faults and first checks {#tab-trouble}

| Symptom | Likely cause | First check |
|---|---|---|
| A part is missing | JLCPCB declined a part of @tab-reflowlist, or a part had no stock | JLCPCB's messages about the order and the assembly remark; record the deviation; a third party fits the part [D, AOUT-DEC] |
| A polarised part sits turned | Placement error | @tab-polarity; do not power the card |
| A rail reads below 1 kΩ to ground | Solder bridge or a turned part | U301 pins first (@sec-u301), then the parts on that rail |
| Converter not found at 0x4E, with the TDM clocks running | U301 joints (0.5 mm pitch, exposed pad) | Side joints of U301 under magnification; VCC_A at TP1505. Whether the converter answers before its clocks run is OPEN, so read it after the clocks start [D, AOUT-TST] |
| Outputs stay muted | Slot 12 V jumper not fitted; or the firmware's 16 s wait | @sec-install |
| One channel silent, the others work | A joint in that channel strip (op amp, photorelay pair, XH pin) | Compare the strip with a working one; the parts of a channel strip repeat every 8.2–8.3 mm in y [C] |
| An ID record cannot be written | The R102 pads were not shorted during the write: the memory is write-protected | @sec-program |

## Annex A: Polarity and pin 1 of the 79 polarised parts {#sec-annex-a} {-}

@tab-polarity lists every polarised part that JLCPCB places. Positions are seen from the top, front edge on the left, rear edge (output connectors) on the right, slot header J101 at the bottom. “Rot.” is the rotation in `apO9e_CPL.xlsx`. The pad-1 direction and its offset from the part centre (Δx, Δy in mm) come from the pad-1 position in the same file [C, AOUT-ORD]; the net at pad 1 comes from the netlist [D, AOUT-NET]. For the two Schottky diodes pad 1 is the cathode; for the LEDs pad 1 is the **anode**; for the four polarised capacitors pad 1 is “+”.

The preview check compares JLCPCB's mark in its 2D placement viewer (the pad-1 dot, or the “+” or “−” mark of two-pin parts) with the expected corner. It was done by eye, part group by part group [C, AOUT-JLC]. The groups marked “apO9c quote” were checked in the quote of the earlier state; the placement file did not change after it [C, AOUT-ORD]. JLCPCB draws no pin-1 dot for the through-hole connectors; they were checked by their outline: a turned connector would put its housing on the wrong side, which is obvious on inspection.

Result: 79 polarised parts checked, 79 as expected, 0 wrong [C, AOUT-JLC]. JLCPCB's own placement result after payment has to be checked for each order.

Table: Polarised parts, pad 1 and the placement preview check (79 parts) {#tab-polarity}

| Designators | Part (LCSC) | Rot. | Pad 1 / polarity on the board (Δx, Δy mm) | Net at pad 1 | Preview check |
|---|---|---|---|---|---|
| C203, C220 | Kyocera AVX TAJA106K016RNJ, 10 µF 16 V tantalum, case A (C7171) | 180° | Pad 1 (+) on the right (+1.53, 0.00); the tantalum band marks “+” | 3V3 | “+” on the right: as expected (2) |
| C1204, C1205 | DMBJ RVT1C221M0607, 220 µF 16 V aluminium (C970695) | 0° | Pad 1 (+) on the left (−2.67, 0.00); the black band on the top marks “−”, on the right [D, AOUT-DSR] | HP_LB, HP_RB | “+” on the left: as expected (2) |
| D203, D204 | CJ B5819W SL Schottky, SOD-123 (C8598) | 0° | Cathode (pad 1) on the left (−1.70, 0.00); cathode band on the left | 12V_A | “−” and bar on the left: as expected (2) |
| D401, D402, D501, D502, D601, D602, D701, D702, D801, D802, D901, D902, D1001, D1002, D1101, D1102, D1201, D1202 | Nexperia BAV99 dual diode, SOT-23 (C2500) | 0° | Pin 1 lower right (+1.24, −0.95; D402, D1201, D1202: +1.23); the single pin 3 on the left | Pin 1 GND, pin 2 12V_A, pin 3 the protected node | Dot lower right: as expected (18) |
| LED1301, LED1302 | KENTO KT-0603R red LED, 0603 (C2286) | 0° | **Anode** (pad 1) on the right (+0.75, 0.00); cathode (pad 2, ground) on the left | LED1_A, LED2_A | “+” on the right: as expected (2) |
| Q201, Q401, Q501, Q601, Q701, Q801, Q901, Q1001, Q1101 | CJ MMBT3904 NPN, SOT-23 (C20526) | 0° | Pin 1 (base) lower right (+1.00, −0.95); the single pin 3 (collector) on the left | LEDSW_NB; CH1_QB … CH8_QB | Dot lower right, Q901 zoomed: as expected (9) |
| Q202 | CJ SS8550 PNP, SOT-23 (C8542) | 0° | Pin 1 (base) lower right (+1.00, −0.95); pin 3 on the left | LEDSW_B | As expected (apO9c quote) |
| Q1201 | CJ MMBT3904 NPN, SOT-23 (C20526) | 90° | Pin 1 upper right (+0.95, +1.00); the single pin 3 at the bottom | HP_QB | Dot upper right: as expected |
| K401, K402, K501, K502, K601, K602, K701, K702, K801, K802, K901, K902, K1001, K1002, K1101, K1102 | Toshiba TLP172AM photorelay, SO-6 with 4 pins (C2152276) | 0° | Pin 1 (LED anode) lower left (−1.27, −3.20); LED pins 1 and 3 in the lower row, switch pins 4 and 6 in the upper row [D, AOUT-DSR] | CHn_LA (Kn01), CHn_LM (Kn02) | Pin dot and body dot lower left: as expected (16) |
| K1201, K1202 | Toshiba TLP172AM photorelay (C2152276) | 90° | Pin 1 on the right, lower pad (+3.20, −1.27) | HP_LA, HP_LM2 | Right, lower pad: as expected (2) |
| U101 | Microchip AT24CS02, SOT-23-5 (C2060969) | 0° | Pin 1 upper left (−1.30, +0.95) | ID_SCL | Dot upper left: as expected |
| U102 | TI TCA9517A, VSSOP-8 (C201698) | 0° | Pin 1 lower left (−0.97, −2.13) | 3V3_SLOT | Dot lower left: as expected |
| U103 | TI SN74LVC1G07, SOT-23-5 (C7829) | 0° | Pin 1 lower right (+1.30, −0.95) | not connected | Dot lower right: as expected |
| U201 | AMS1117-3.3, SOT-223 (C6186) | 90° | Pins 1–3 in the upper row, pin 1 at the right end (+2.30, +2.97); the tab (pin 4, 3V3) at the bottom | GND | Dot upper right: as expected. Part: OPEN (@sec-before) |
| U202 | TI TPS7A4901, HVSSOP-8 with exposed pad (C16430) | 0° | Pin 1 lower left (−0.98, −2.20) | VCC_A | Dot lower left: as expected |
| U203 | TI TPS3808G01, WSON-6 with exposed pad (C477447) | 180° | Pin 1 upper right (+0.65, +0.98) | 3V3 | As expected (apO9c quote) |
| U204, U401, U501, U601, U701, U801, U901, U1001, U1101 | TI OPA1612AIDR dual op amp, SOIC-8 (C94590) | 0° | Pin 1 lower left (−1.91, −2.70; U204: −2.71) | VMID_O; CH1_HOT … CH8_HOT | Dot lower left on every one: as expected (9) |
| U301 | TI PCM1690, HTSSOP-48 with exposed pad, 0.5 mm pitch (C181276) | 0° | Pin 1 lower left (−5.75, −3.80) | GND | Dot lower left: as expected |
| U1201 | Nisshinbo (formerly JRC) NJM4556AM dual op amp, DMP-8 (C3018893) | 90° | Pin 1 lower right (+3.05, −1.91) | HP_LO | Dot lower right: as expected |
| U1301 | TI TCA9535 I/O expander, TSSOP-24 (C130204) | 0° | Pin 1 lower left (−3.58, −3.02) | EXP_INT_N | Dot lower left: as expected |
| J101 | Ckmtw B-2100R40P-B110, 2 × 20 right-angle header (C124369), through-hole | 0° | Body on the bottom edge, pins past the edge; pad 1 at the left end of the row next to the board (−24.13, −1.27), at (8.37, 4.04) mm | 3V3_SLOT (slot pin 1) | By outline: body off the bottom edge, towards the motherboard: as expected |
| J1201, J1401, J1402, J1403, J1404 | JST S4B-XH-A, 4 pins, side entry (C157925), through-hole | 270° | Opening towards the rear edge; pin 1 is the lowest pin, nearest J101 (0.00, −3.75). JST: pin 1 is the right-hand hole seen from the part side with the opening up [D, AOUT-DSR] | HP_L; CH1_OH, CH3_OH, CH5_OH, CH7_OH | By outline: housing opening to the board edge, as designed (5) |

Totals: 79 polarised parts, 79 as expected [C]. The ferrite beads, the ceramic capacitors and the resistors have no polarity and are not listed.

## Annex B: Rebuilding the order files from source {#sec-annex-b} {-}

The source is the EasyEDA Pro / OSHWLab project “EcoFrames Inclusia Hub — One Screening for Everyone”, https://oshwlab.com/info765/project_vvfmarmk. To make a new order set:

1. Open the project in EasyEDA Pro (the order set was made with v4.1). Open the Audio OUT Card board. Save it, close it and open it again, so that the export comes from the saved state.
2. Run the design rule check. The connection count must be 0 [D, AOUT-DEC].
3. Export the Gerber with the one-click Gerber export. Check the outline (65.0 × 100.0 mm), the six copper layers, the two drill files and the back silkscreen read from the back.
4. Export the BOM and the placement file. The BOM must have 59 lines and 422 parts, the placement file 434 positions, of which the 12 of @tab-dnp are not in the BOM [D, AOUT-ORD].
5. Check the four changed resistors in the BOM: R1211 and R1212 10 kΩ (C25744), R1202 and R1206 20 kΩ (C25765) [D, AOUT-DEC].
6. Compare the new files with the published ones. The BOM must give the same LCSC part for every designator, and the placement file the same position, side and rotation for every part. The Gerber files will not have the same SHA-256: each file carries the export date and time in its header [D, Gerber file headers]; the spreadsheets carry their export time too (@sec-sha). Compare layer by layer and cell by cell instead.
7. Fill in the order form as in @tab-pcbopt and @tab-pcbaopt, with the remarks of @sec-pcbopt and @sec-pcbaopt. Check JLCPCB's BOM match, its “not assembled” list (12 positions) and its placement preview against @tab-polarity before you order; check and approve its placement result after payment.

## Annex C: Differences and known points {#sec-annex-c} {-}

@tab-diff lists where the order set differs from earlier design notes or from other files. In each case the order set is right.

Table: Differences between the order set and earlier notes {#tab-diff}

| Item | Earlier notes or other files | Order set | Effect |
|---|---|---|---|
| R1211, R1212, R1202, R1206 | Older schematic prints show 100 kΩ and 10 kΩ [D] | 10 kΩ and 20 kΩ in the BOM (@sec-made) [D, AOUT-DEC] | The order files win; the reasons are in INC-AOUT-AR |
| “Device” column of the placement file for the same four resistors | Names the parts of the old values [C, AOUT-ORD] | The BOM names the new parts | None: JLCPCB takes parts from the BOM (@sec-bomparts) |
| Through-hole connectors | Early order notes planned to fit J101 and the XH connectors by hand on the project's side [D, AOUT-ORD] | Soldered by hand by JLCPCB (assembly remark item 2) [D, AOUT-DEC] | The project lead does no hand soldering |
| Assembly type | Early order notes expected that a 6-layer board with through-hole parts would need JLCPCB's Standard assembly [D, AOUT-ORD] | Economic assembly, which JLCPCB's form offered for this board [D, AOUT-JLC] | The 255 ± 5 °C rule and its question list apply (@sec-reflow) |
| Test-pad land patterns | The bench test plan describes all test pads as 1.10 mm pads [D, AOUT-TST] | TP1509–TP1511 are 1.10 mm round pads; the other eight use the Keystone 5017 land pattern [D, placement file] | None for the build; the probe tip finds either |
| Probe positions for 12V_A and 3V3 | The bench test plan gives older positions for C207 pad 1 and C307 pad 1 [D, AOUT-TST] | C207 pad 1 at (7.81, 20.69) mm, C307 pad 1 at (19.79, 9.98) mm [D, placement file] | Use the positions of @tab-rails |

Known points that are in the design and the order set alike, and were accepted as they are; all are on the next-version list [D, AOUT-DEC]:

- **U301 mask.** Gang relief instead of mask dams (@sec-u301). Next board version: mask expansion for a dam of about 0.13 mm [C].
- **Silkscreen.** Only 92 of 434 designators fit on the top [D, AOUT-GBR]. The next board version leaves room for designators at placement time, or keeps the assembly drawing as the reference.
- **Test pads TP1509–TP1511.** A 1.10 mm system pad instead of a 1.0 mm pad; TP1511 sits 0.132 mm from a ground via [D, AOUT-DEC].
- **Fiducial FP_1.** One via sits about 0.14 mm inside its 1 mm clear ring; the board has two other fiducials [D, AOUT-DEC].
- **Small and clipped silkscreen text** near the top edge (y 99–100.6 mm) [D, AOUT-DEC].

## Colophon {-}

- **Document**: INC-AOUT-BG revision 1.5, 2026-12-28. Status: Preliminary. Under development; no measured values.
- **Source**: `docs_oshwlab/src/INC-AOUT-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.1. The order files are in `docs_oshwlab/order_files/`, the full placement list and the assembly drawing in `docs_oshwlab/data/`.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio OUT Card v1.0.0-rc.1 - Build and Ordering Note* (INC-AOUT-BG, revision 1.5). EcoFrames non-profit organisation, Greece.
- **Statement on AI assistance**: The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.
- **Values**: No measurements of this card exist yet; values are calculated, estimated, from datasheets or targets, as marked.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.
