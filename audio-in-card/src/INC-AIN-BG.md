---
doc_id: INC-AIN-BG
title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Build and Ordering Note"
subtitle: "Order files, JLCPCB options, parts left empty, reflow questions and checks on arrival"
doc_type: Build guide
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
  How the Audio IN Card v1.0.0-rc.1 is ordered and built: the three public order files with their SHA-256, how
  they were made, every JLCPCB option with its reason, the positions left empty,
  the reflow questions to ask the board maker, the checks on arrival and the polarity of the 77 polarised parts.
  Preliminary. Under development; no measured values.
keywords: [build guide, ordering, JLCPCB, PCBA, ENIG, Economic assembly, reflow, polarity, Audio IN Card, Inclusia]
revisions:
  - {rev: "1.0", date: 2026-12-13, status: Preliminary, change: "First issue for the OSHWLab release and EasyEDA Spark 2026, with two review rounds (AI-assisted; REVIEW_r1.0.md) applied", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.1", date: 2026-12-14, status: Preliminary, change: "Second round of the second-model review (AI-assisted, with the BOM and the netlist; REVIEW_r1.1.md): microphone load corrected to about 2.2 kΩ, the ID write-protect path documented, test limits for 4.1 and the production test, CMRR, fault and headset-detect steps, phantom wording after resets, registers and terms. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.2", date: 2026-12-14, status: Preliminary, change: "Parts change (decision IN-22, from the hardware inspector's finding F6 on revision 1.1): R206 is 10 kΩ instead of 100 kΩ and D402/D432/D462 are BAT46W (LCSC C7420332) instead of B5819W, so that diode leakage cannot hold the converter in shutdown. The order files are BOM_v3 and CPL_v3 (D402/D432/D462 at 180° for JLCPCB's part model); the Gerber is unchanged. Design source named: the board in the Inclusia Hub EasyEDA project", by: Inclusia Hub design team, ecn: "IN-22"}
  - {rev: "1.3", date: 2026-12-15, status: Preliminary, change: "Names aligned to the Inclusia naming standard 2026-12-14 (former names: Audio IN card Rev A, Audio IN card, Rev A, IN_card, PCB1_1, Board1, PCB1, EasyEDA project “Inclusia Audio IN card”, Audio_IN_card_RevA_y11_STEP.zip, SCH_Audio_IN_card_2026-12-14.pdf). The schematic PDF is a new export from the renamed design: title block and one note line per sheet only, no change to parts or connections. No change to the board.", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.4", date: 2026-12-15, status: Preliminary, change: "r1.4: naming corrections after r1.3 (former names: see 1.3): company name EcoFrames non-profit organisation; Audio OUT Card and Power Board written as their official names. No technical change", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.5", date: 2026-12-16, status: Preliminary, change: "Source line with the full project name and web address", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.6", date: 2026-12-18, status: Preliminary, change: "Related documents at their new revisions; wording of the status and of open checks", by: Inclusia Hub design team, ecn: "–"}
  - {rev: "1.7", date: 2026-12-28, status: Preliminary, change: "Author block and statement on AI assistance; order, review and approval dates removed; related documents at their new revisions; technical text changes: box with the safety notes of the README and the schematic; one file name, the inspector result for the v3 files and the relay DNP remark corrected. No change to the board", by: Inclusia Hub design team, ecn: "–"}
related:
  - {id: INC-AIN-PB, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Product Brief", rev: "1.7"}
  - {id: INC-AIN-DS, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Datasheet", rev: "1.7"}
  - {id: INC-AIN-AR, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Design Analysis and Verification Report (Annex A defines the evidence IDs cited here)", rev: "1.7"}
  - {id: INC-AIN-TP, title: "Inclusia Hub Audio IN Card v1.0.0-rc.1 - Bring-up and Test Plan", rev: "1.7"}
---

<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Before you start {#sec-before}

**Status: Preliminary. Under development; no measured values.** The order files carry the parts change IN-22 (BOM_v3 and CPL_v3, @sec-made) [D, AIN-JLC, AIN-DEC]. Check JLCPCB's file review and placement preview before production. Nothing in this note has been tried on a real card.

> [!WARNING] **Safety notes for the Audio IN Card v1.0.0-rc.1.**
>
> - Fit or remove the card only with the box off and the power plug out.
> - Phantom power (about 47 V) can harm unbalanced line equipment and some ribbon microphones. Switch it on only for a microphone that needs it.
> - The phantom lights show the command, not the voltage. After phantom is switched off, the XLR pins need about 11 to 13 s to fall below 5 V (calculated): wait 15 s and measure before you touch them or plug in other equipment.
> - Before the first power-up, measure TP1005 (V51) to GND without power: about 509 kΩ. Above 550 kΩ, do not apply 12 V (feedback resistor R319 open).
> - TP1007, the boost switch node, peaks at up to about 80 V: use a scope probe rated 100 V or more, never a meter lead. P48 can stay up for several seconds after power-off.
> - The numbers are calculated or come from datasheets and design files; there are no measured values yet.

The Inclusia Hub Audio IN Card v1.0.0-rc.1 brings microphones and line sound into the Inclusia Hub, an open-source box for accessible screenings: audio description, assistive listening and multilingual sound. This note tells a builder how the card is ordered, what the factory does, and what to check when the boards arrive.

Numbers are marked [D] datasheet or design document, [C] calculated, [E] estimated, [T] target; OPEN marks what the sources do not settle. Evidence IDs such as AIN-JLC point to the design records listed in Annex A of INC-AIN-AR. What the factory does and what you do:

- **The board maker (JLCPCB)** makes the 4-layer board and places all 295 parts of the bill of materials on the top side [D, AIN-JLC]. That includes the three pad relays K501, K601 and K701: ask the board maker to solder them by hand after reflow, or to confirm that reflow is fine for them (@sec-reflow). OPEN: no maker rating covers this profile (relays rated 250 °C at the terminals, 11 part types without a rating, profile 255 ± 5 °C); ask before production, or fit these parts by hand. The assembly also includes the five through-hole connectors J101, J501, J601, J701 and J801, which JLCPCB solders by hand after reflow [D, AIN-JLC].
- **You** check the boards on arrival (@sec-inspect), run the bring-up of INC-AIN-TP and fit the card into slot S1 of the Hub. No part is soldered by hand on the project's side: the project lead decided this for v1.0.0-rc.1 [D, AIN-ORD].

Skill: ordering is easy; the incoming inspection needs a magnifier or a microscope camera and a multimeter; the bring-up with 48 V phantom power is advanced work (INC-AIN-TP). Cost: not stated in this note. Prices, fees and coupons change from day to day; read them on the order page on the day.

> [!CAUTION] The card carries parts that static electricity can damage, among them the converter U801 and the eFuse U301. Work at an ESD-safe bench with a wrist strap, and keep the cards in their anti-static bags until you use them.

> [!WARNING] In the bring-up the card makes its own high voltages from the 12 V slot supply: about 51 V at the boost output (50.29–51.51 V by calculation) and 45.9–48.4 V of phantom power [C, AIN-TST]. Follow the safety notes and the current limits of INC-AIN-TP before you power a card.

### Abbreviations {#sec-abbr}

@tab-bgabbr lists the abbreviations used in this note. The full list is in INC-AIN-DS.

Table: Abbreviations used in this note {#tab-bgabbr}

| Abbreviation | Meaning |
|---|---|
| BOM, CPL | bill of materials; component placement list |
| DFM | design for manufacture: JLCPCB's own check of the files after the order |
| DNP | do not place: a footprint left empty |
| ENIG | electroless nickel immersion gold, a flat pad finish |
| ESD | electrostatic discharge |
| LCSC | the parts distributor whose part numbers (C…) JLCPCB uses |
| WQFN, VQFN, WSON | flat packages with pads underneath and no leads; most have a large exposed pad |
| SHA-256 | a checksum that proves a file is unchanged |
| TVS | transient voltage suppressor (surge protection diode) |
| XH, GH | JST connector series used for the input leads and the panel LED lead |

## What you need {#sec-need}

### Order files {#sec-files}

The public order files of the Audio IN Card v1.0.0-rc.1 are in the folder `order_files/` beside these documents. They keep their original names (Gerber zip `Gerber_PCB1_IN_card.zip`). Upload all three exactly as published. @tab-files says what each file is, and @tab-sha gives its SHA-256 checksum. The full placement list of all 316 positions, with the test pads and the parts not fitted, is `data/INC-AIN_CPL_full_all_316_parts.csv`; it helps to find parts on the board and is not uploaded to JLCPCB. Its rows for the fitted parts are generated from `CPL_v3.csv`, so they carry the same positions and rotations, including D402, D432 and D462 at 180° and the relays K501, K601 and K701 as fitted [D, AIN-ORD].

Table: Public order files {#tab-files}

| File | Size (bytes) | Content |
|---|---|---|
| `Gerber_PCB1_IN_card.zip` | 401 546 | Gerber and drill files of the board, EasyEDA Pro v4.1 one-click export; no impedance table |
| `BOM_v3.csv` | 6994 | Bill of materials in JLCPCB format: 80 lines, 295 parts, each with its LCSC part number |
| `CPL_v3.csv` | 8086 | Placement of the same 295 parts: centre in millimetres, side (all top) and rotation; D402, D432 and D462 at 180° for JLCPCB's part model (@sec-annex-a) |

Table: SHA-256 of the public order files {#tab-sha}

| File | SHA-256 |
|---|---|
| `Gerber_PCB1_IN_card.zip` | 0da7a179d60acac6f027d25555c0c136f12dd97b5b5af64a4cb4ae99cd126f99 |
| `BOM_v3.csv` | abe306892fc54eca3c291936d0ac7b10b4bb798301d3ae1ae3be0748355970fc |
| `CPL_v3.csv` | c3ae5090ad9237928d0ebb74e87ed581d7d600236ba6998d44d8c750e2501168 |

Check each file before you upload it, and compare the result with @tab-sha:

```text
sha256sum Gerber_PCB1_IN_card.zip BOM_v3.csv CPL_v3.csv    (Linux, macOS, Git Bash)
Get-FileHash -Algorithm SHA256 <file>                      (Windows PowerShell)
```

What is in the Gerber zip [D, AIN-GBR]:

- 4 copper layers: top (L1, signals and parts), inner 1 (L2, solid ground), inner 2 (L3, power pours and slow signals), bottom (L4, signals) [D, AIN-LAY];
- solder mask and silkscreen for both sides, paste for the top side only, the board outline (65.0 × 100.0 mm), a drill drawing and a document layer;
- two plated drill files and EasyEDA's flying-probe test file. There is no non-plated drill file: the board has no non-plated holes [C, drill files].

The drill files hold 592 plated holes [C, drill files]: 540 vias, of which 493 have a 0.30 mm hole and 0.60 mm pad and 47 a 0.20 mm hole and 0.45 mm pad [D, AIN-INS]; and 52 connector holes, 40 of 1.02 mm for J101 and 12 of 1.00 mm for J501, J601, J701 and J801 [C, drill files].

### How the order files were made {#sec-made}

1. **Gerber.** EasyEDA Pro v4.1 exported the zip with its one-click Gerber export, after the board was saved, closed and opened again. The design team then checked the exported files, not the editor view: outline, edge clearance of the copper pours, and the back silkscreen read from the back [D, AIN-ORD; C, AIN-GBR].
2. **BOM and CPL.** EasyEDA exported its BOM and placement file. A script of the design team converted them to JLCPCB's columns and left out every position that is not in the BOM, so the files hold only the parts that JLCPCB places (`BOM.csv`, 78 lines, 292 parts) [D, AIN-ORD].
3. **The v2 files.** The three relays were added so that JLCPCB fits them [D, AIN-ORD]:
   - `BOM_v2.csv` is the first BOM plus exactly one line: Omron G6K-2F-Y-TR DC5, K501, K601, K701, LCSC C47190, quantity 3 (79 lines, 295 parts);
   - `CPL_v2.csv` is the first CPL plus exactly three rows, copied from the full placement export with the DNP flag dropped: K501 at (29.51, 82.22) mm, K601 at (29.51, 59.22) mm, K701 at (29.51, 41.22) mm, top side, rotation 0° (295 rows);
   - the Gerber zip did not change.
4. **The v3 files.** They carry a parts change (decision IN-22; INC-AIN-AR, converter shutdown line) [D, AIN-DEC, AIN-ORD]:
   - `BOM_v3.csv` is `BOM_v2.csv` with three lines changed: R206 moves from the 100 kΩ line (C25741) to the 10 kΩ line (C25744); D402, D432 and D462 leave the B5819W line (C8598, now D303 only) for a new line, BAT46W, Hongjiacheng (R+O), LCSC C7420332, same SOD-123 footprint (80 lines, 295 parts);
   - `CPL_v3.csv` is `CPL_v2.csv` with the rotation of D402, D432 and D462 changed from 0° to 180°. JLCPCB's model of C7420332 is drawn the other way round from the B5819W's: at 0° its preview put the cathode mark on pad 2. At 180° the mark sits on pad 1, the cathode, at ADC_SHDNZ, as the board needs [C, AIN-JLC];
   - the Gerber zip did not change.
5. **Checks.** The design team compared the v2 files with the first pair line by line: one BOM line and three CPL rows more, nothing else, and the three rows equal to the full placement export [C, AIN-ORD]. The v3 files were compared with the v2 pair in the same way: three BOM lines and three CPL rotations changed, nothing else [C, AIN-ORD]. The BOM and the CPL hold the same 295 designators [C].

How to rebuild the files from the design source is in @sec-annex-b.

### Parts of the BOM {#sec-bomparts}

The 80 BOM lines are 40 JLCPCB Basic parts and 40 Extended parts [D, AIN-JLC; C]. JLCPCB matched all 80 lines to the same LCSC part numbers (79 of 79 with BOM_v2), with no substitution, and every line was in stock [D, AIN-JLC]. Each Extended part stays because no Basic part does the job; the reasons are in INC-AIN-AR.

### Parts you buy separately {#sec-separate}

None for the card itself: JLCPCB fits every part of the BOM, the relays by hand or by reflow (@sec-reflow) [D, AIN-JLC]. The leads that connect the card belong to the Hub enclosure and its harness, not to the card [D, AIN-ORD]. @tab-extra lists them so that a builder can plan them.

Table: Items that connect the card but are not in the order files {#tab-extra}

| Item | Where it plugs in | Notes |
|---|---|---|
| Three XLR leads | J501, J601, J701 (JST XH, 3 pins) | One shielded pair per XLR socket, 15 cm or shorter; pin 1 = hot (XLR pin 2), pin 2 = cold (XLR pin 3), pin 3 = shield. The shield and XLR pin 1 are bonded to the chassis at the XLR socket only [D, AIN-ORD]. Mating housing JST XHP-3 [D, JST XH catalogue; AIN-DSR]; crimp contacts of the JST XH range, for example SXH-001T-P0.6 for 28–22 AWG and 0.9–1.9 mm insulation [D, JST XH catalogue]. Whether the shielded pair and its drain wire suit these contacts: OPEN (harness list) |
| Headset microphone lead | J801 (JST XH, 3 pins) | From the headset jack board on the side wall of the Hub [D, AIN-REQ]. Housing JST XHP-3 with XH crimp contacts, as for the XLR leads [D, JST XH catalogue]; the lead itself: OPEN (harness list) |
| IN3 panel LED and lead | J902 (JST GH, 2 pins, side entry) | 3 mm diffused red LED on a 180 mm twisted lead of 26–28 AWG, from the enclosure kit. Housing JST GHR-02V-S with SSHL-002T-P0.2 contacts; pin 1 = +, pin 2 = − [D, AIN-ORD] |
| Two light-pipe fibres | In front of LED901 and LED902 at the rear edge | Enclosure parts. The fibre tips sit 1 mm behind the card's rear edge [D, AIN-ORD] |

### Tools {#sec-tools}

For the checks on arrival: an ESD-safe bench and wrist strap, a magnifier or microscope camera (10 times or more) and a multimeter. For the bring-up: the equipment list of INC-AIN-TP (current-limited bench supply, slot breakout, oscilloscope, phantom tester) [D, AIN-TST].

### Firmware images {#sec-fwimages}

Not applicable: the card has no processor. The Hub firmware sets up the card over the slot bus (@sec-program).

## Ordering the PCB and assembly {#sec-order}

This chapter gives the choice for each field of the order form [D, AIN-JLC]. Use the version 3 files of @sec-made step 4, and confirm the production files by hand [D, AIN-JLC]. The order page of JLCPCB changes. Read it again on the day you order, and note any field that has changed.

### PCB options {#sec-pcbopt}

@tab-pcbopt lists the PCB options with the reason for each.

Table: JLCPCB PCB options, with the reason for each {#tab-pcbopt}

| Option | Choice | Why |
|---|---|---|
| Base material, layers | FR-4, 4 layers | Card build standard: a solid ground plane (L2) under the signal layers and a power layer (L3) [D, AIN-DEC; AIN-LAY] |
| Size | 65 × 100 mm, read by JLCPCB from the outline Gerber | Card outline of the slot standard [D, AIN-DEC] |
| Quantity | 5 boards, 1 design | Prototype quantity: 2 of the 5 with assembly (@tab-pcbaopt), 3 bare [D, AIN-JLC]. Choose your own |
| Thickness | 1.6 mm | Slot guides and the slot header J101 [D, AIN-DEC] |
| Material type | FR-4 TG135 | JLCPCB's form offered TG135 for this build; the requirements and the slot standard ask for TG155 [D, AIN-REQ; slot standard v0.8.1]. The hottest estimated junction on the card is about 73 °C (the TPS7A2033 3.3 V regulator in a 5 V supply fault); the phantom regulator TPS7A4001 reaches about 68 °C with all phantom legs shorted [E, AIN-CALC; C, INC-AIN-AR]. Both are far below the 135 °C glass transition |
| Surface finish | ENIG, 1 µ″ gold | 0.5 mm WQFN-24 (TLV320ADC5140, U801) and 0.45 mm VQFN-10 (TPS259470, U301) need a flat finish [D, AIN-ORD] |
| Copper weight | 1 oz outer, 1 oz inner | The uniform card standard; the thermal check passed at 1.5 W with 1 oz inner copper [D, AIN-DEC] |
| Specify stack-up | Yes: JLC041611-7628 | The 4-layer 1.6 mm stack-up with **1 oz inner copper**. JLC04161H-7628 is the 0.5 oz variant and is not used [D, AIN-DEC; AIN-INS] |
| Impedance control | No requirement | The card has no impedance-controlled nets: the audio pairs are balanced low-frequency lines with no impedance rule [D, AIN-LAY]. The stack-up is fixed by the field above; JLCPCB's form lists stack-up and impedance separately [D, AIN-JLC] |
| Solder mask, silkscreen | Green mask, white silkscreen | The same on every project board [D, AIN-ORD] |
| Via covering | Plugged | Tented was not offered for this build; plugged is JLCPCB's free option [D, AIN-JLC]. The vias inside exposed pads are discussed under @sec-viaep |
| Minimum via hole / diameter | 0.3 mm / (0.4 / 0.45 mm) | The option without a surcharge. The board also has 47 vias with a 0.20 mm hole and 0.45 mm pad; JLCPCB charges extra only for a 0.20–0.25 mm hole with a pad under 0.45 mm, so none is expected [D, AIN-INS]. Whether JLCPCB's file review changes this field: OPEN. Its review may hold the order to ask about the 0.20 mm holes, because the form says 0.3 mm; answer with the hole and pad sizes above [E] |
| Board outline tolerance | ±0.2 mm (regular) | JLCPCB's regular option [D, AIN-JLC] |
| Confirm production file | Yes; with version 3 also with automatic confirmation off | To check JLCPCB's edited production files before manufacture, including the vias in the exposed pads (@sec-viaep) [D, AIN-JLC] |
| Mark on PCB | Remove mark | The card has no position reserved for JLCPCB's order number; without this option JLCPCB would place it where it likes [D, AIN-ORD] |
| Electrical test | Flying probe, fully tested | Bare-board test for opens and shorts; the zip carries EasyEDA's flying-probe file [D, AIN-JLC] |
| Other paid options (gold fingers, castellated holes, edge plating and similar) | None | Not used on the card [D, AIN-JLC] |
| PCB remark | The text below | Ties the order to the exact files and repeats the stack-up request [D, AIN-JLC] |

PCB remark ("y11" is the design team's name for this layout state):

```text
Stack-up JLC041611-7628 (1 oz inner) requested; no impedance control. ENIG.
Zip SHA-256 0da7a179d60acac6. Audio IN card y11.
```

### Vias in exposed pads {#sec-viaep}

By design, 13 ground vias sit inside exposed pads to carry heat away: 9 in U801 (a 3 × 3 grid), 3 in U303 (one at the pad edge) and 1 in U302 [D, AIN-ORD; AIN-INS]. They have no fill and no cap, are open in the pad and are tented on the bottom (decision IN-16) [D, AIN-DEC]. One more small via sits in the pad of R902 pin 1, because no free spot was left next to it [D, AIN-ORD]. The PCB remark does not mention these vias. How JLCPCB's "plugged" process treats them is OPEN; @sec-inspect lists what to check on arrival.

Two things can go wrong with these vias [E]. If they stay open, solder can drain from the exposed-pad joint into them. If the solder mask plugs them from the top, a bump inside the pad can lift the package off its side pads; this matters most for U801, with 0.5 mm pitch. So, when JLCPCB sends its edited production files for confirmation ("Confirm production file", @tab-pcbopt), check the top solder mask and paste at U801, U303 and U302: the vias in the exposed pads must not be covered by mask on the top side. Version v1.0.0-rc.1 cannot change the via treatment; the design decision for the next version is filled and capped vias [D, AIN-DEC IN-20].

### Assembly options {#sec-pcbaopt}

@tab-pcbaopt lists the assembly options with the reason for each.

Table: JLCPCB assembly options, with the reason for each {#tab-pcbaopt}

| Option | Choice | Why |
|---|---|---|
| Assembly type | Economic | Card build standard (decision IN-01): one-sided assembly, 2–50 boards, fixed reflow at 255 ± 5 °C [D, AIN-DEC] |
| Assembly side | Top side only | All parts are on the top side; the bottom side has no parts and carries the brand block in silkscreen [D, AIN-ORD; AIN-GBR] |
| Assembly quantity | 2 of the 5 boards | Prototype quantity, set by the project lead [D, AIN-JLC] |
| Tooling holes | Added by JLCPCB | The design has no holes of its own for this [C, drill files] |
| Confirm parts placement | No | It is a paid option on this build, and the project rule was to take it only if free. Instead, the design team checked JLCPCB's placement preview: 77 polarised parts, 63 correct, 14 without polarity, 0 wrong (@tab-polarity) [C, AIN-JLC] |
| Bake components | No | Project default for every JLCPCB order [D, AIN-ORD]. The TI parts are moisture level 1 or 2; level 2, with a one-year floor life: TPS259470A, TPS7A4001, TLV320ADC5140 [D, AIN-RFL] |
| Photo confirmation | No | Project default for every JLCPCB order [D, AIN-ORD] |
| Board cleaning, conformal coating | No | Not requested for the prototype [D, AIN-JLC] |
| Flying-probe test of the assembly, function test | No | Not requested; the first cards are tested on the bench with INC-AIN-TP [D, AIN-JLC] |
| Solder paste | High temperature (lead-free) | JLCPCB's default for this build, matched to the 255 ± 5 °C profile [D, AIN-JLC] |
| Nitrogen reflow | Yes | JLCPCB's default for this build, kept [D, AIN-JLC] |
| Through-hole parts | J101, J501, J601, J701, J801 soldered by JLCPCB by hand after reflow | Through-hole parts are not reflowed in Economic assembly [D, AIN-RFL; AIN-JLC] |
| Files | `BOM_v3.csv` and `CPL_v3.csv`; parts from JLCPCB stock, no substitutions | 80 of 80 lines matched [D, AIN-JLC] |
| Assembly remark | The requests listed below | The relays and the parts with no published reflow rating (@sec-reflow) [D, AIN-JLC] |

The assembly is priced after JLCPCB's review, because hand-soldering the relays may add a fee [D, AIN-JLC].

**Assembly remark, in short.** The remark asks JLCPCB for three things [D, AIN-JLC]:

1. **Relays K501, K601, K701** (Omron G6K, LCSC C47190, rated 250 °C at most): solder them by hand after reflow, or confirm that reflow is fine for them.
2. **Confirm that these parts are fine at 255 ± 5 °C.** Their makers publish no reflow rating:
   - U101 (Microchip AT24CS02 ID memory, C2060969);
   - C511, C541, C611, C641, C711, C741 (JIERR 47 µF 63 V aluminium capacitors, C48971005);
   - D302 (Nexperia BAT46WJ, C114696);
   - D303 (B5819W SL, C8598). D402, D432 and D462 were on this list as B5819W; as BAT46W (C7420332, rated 260 °C) they left it with version 3 [D, AIN-JLC; Hongjiacheng BAT46W];
   - D501, D601, D701 (1N4148W, C81598);
   - the 12 BAT54S dual diodes D512, D513, D542, D543, D612, D613, D642, D643, D712, D713, D742, D743 (Nexperia, C47546);
   - Q301 (FDV301N, C20069151);
   - Q402, Q432, Q462 (MMBT5551, C2145);
   - Q501, Q601, Q701 (MMBT3904, C20526);
   - the 6 ferrite beads FB510, FB540, FB610, FB640, FB710, FB740 (Sunlord GZ1608D601TF, C1002);
   - J902 (JST SM02B-GHS-TB, C189893).
3. **If a request cannot be met, contact the project before production.**

### Parts not fitted (DNP) {#sec-dnp}

The design has 316 positions; 295 are fitted by JLCPCB and 21 stay empty on purpose [D, AIN-NET; C]. @tab-dnp lists the empty positions.

Table: Positions left empty on purpose {#tab-dnp}

| Positions | What | Why it stays empty | When to fit |
|---|---|---|---|
| TP1001–TP1007, TP1009–TP1016 (15) | Bare test pads (Keystone 5017 land pattern, no part) | Probe points for the bring-up [D, AIN-TST] | Never: they are pads only. TP1008 was removed from the design (decision IN-17) [D, AIN-DEC] |
| C308 | Capacitor footprint on the UVLO pin of the boost controller U302 (0402) | Left empty as on TI's evaluation module [D, AIN-PRE] | Not planned; an option only |
| R317, C313 | RC snubber on the boost switch node (0805 each; C313 would be 470 pF 250 V C0G, LCSC C277525) | Not needed unless the switch node rings [D, AIN-CALC] | Only if the switch node rings above 80 V peak at full load (INC-AIN-TP, test 2.11) [D, AIN-TST]; then fitted by a third party or in the next version [D, AIN-DEC]. The value of R317 is set then: OPEN |
| R501, R601, R701 | 0 Ω links from each XLR cable shield (header pin 3 of J501/J601/J701 = XLR pin 1) to the card ground (0402) | The shield is bonded to the chassis at the XLR socket only. The 4.7 nF C0G capacitors C501, C601 and C701 stay fitted from shield to ground [D, AIN-CALC; AIN-LAY] | Only if a bench or EMC test asks for a direct shield bond at the card, by a third party or in the next version [D, AIN-DEC]: OPEN |

The relays K501, K601 and K701 were first planned as hand-fitted parts and marked "not in BOM". Since BOM_v2 they are in the order files and JLCPCB fits them; the EasyEDA project has them in the BOM (@tab-diff).

### Reflow and soldering notes {#sec-reflow}

- **Profile.** JLCPCB's Economic assembly reflows at a fixed 255 ± 5 °C, which cannot be changed [D, JLCPCB capabilities page, read 2026-12-10, AIN-RFL].
- **Rule.** So every reflowed part must be rated for a reflow peak of 260 °C or more (card build standard, decision IN-01). A part rated lower is fitted by hand or goes on the question list for JLCPCB (decision IN-05) [D, AIN-DEC].
- **Relays.** The Omron G6K is rated for a peak of 250 °C at the terminals and 255 °C at the top of the case (infrared reflow with lead-free solder) [D, Omron G6K datasheet, "Recommended Soldering Method"]. That is below the Economic profile. In the assembly remark, ask the board maker to solder them by hand after reflow or to confirm reflow (@sec-pcbaopt). **OPEN: no maker rating covers this profile** (relays rated 250 °C at the terminals, profile 255 ± 5 °C). Ask before production, or fit the relays by hand.
- **No alternative relay.** The design team looked for a relay with the same footprint and pinout, a 5 V coil and a published peak of 260 °C or more. None passed: the candidates with a published figure are rated 240–250 °C (Hongfa HFD4 and HFD3, TE IM, KEMET EE2, FCL FTR-B4) [D, AIN-RFL].
- **Relay land pattern.** The relay footprint is the LCSC/EasyEDA library land of C47190: 1.0 × 2.1 mm pads at 3.2 / 2.2 / 2.2 mm pitch, pad centres 7.02 mm apart across the body. Omron's recommended land is narrower across the body (pad centres about 5.2 mm) [C, AIN-RFL]. The relay feet reach ±3.9 mm [D], so they land on these pads [C, AIN-RFL], and JLCPCB's own model of the relay sat on all 8 pads in its preview [C, AIN-JLC]. A full check against Omron's drawing: OPEN, low risk.
- **Hand-soldering limit for the relays**, if a third party ever fits them by hand: 350 °C or less, 3 s or less per pin [D, AIN-ORD].
- **Parts with no published rating.** The 11 part types in the assembly remark (41 parts [C]) have no reflow rating in their makers' documents. In the assembly remark, ask the board maker to confirm each [D, AIN-RFL; AIN-JLC]. **OPEN: no maker rating covers this profile** (11 part types without a rating, profile 255 ± 5 °C). Ask before production, or fit these parts by hand. If the board maker says no for a part, a third party fits it with the same footprint, or it is swapped for a part with a published rating of 260 °C or more and the checks are run again; the project lead does not hand-solder [D, AIN-ORD; AIN-DEC].
- **All other reflowed parts** have a published rating of 260 °C or more [D, AIN-RFL].
- **Through-hole connectors** J101 and J501–J801 do not go through the reflow oven [D, AIN-RFL].

### Checks made on the order files {#sec-precheck}

- **Gerber** [C, AIN-GBR]:
  - outline 65.000 × 100.000 mm;
  - inner ground pours 0.350 mm from every edge (rule 0.30 mm);
  - back silkscreen read from the back: all texts correct, and the QR code decodes.
- **Design rule check** after the board was reopened: 0 connection errors; every remaining item triaged and accepted [D, AIN-ORD].
- **Hardware inspector (AI-assisted)** on the first file pair (`BOM.csv`, `CPL.csv` and the same Gerber zip) [D, AIN-INS]:
  - PASS, no severity-1 and no severity-2 findings;
  - 0 opens and 0 shorts in the net check;
  - no clock within 1 mm of any input pair;
  - no high-voltage gap under 0.20 mm.
- **v2 change** checked by comparison with the first pair (@sec-made) [C, AIN-ORD].
- **v3 change** checked by comparison with the v2 pair (@sec-made): three BOM lines and three CPL rotations [C, AIN-ORD]. The hardware inspector (AI-assisted) checked the v3 files: pass, no severity-1 or severity-2 finding.
- **EasyEDA project against the order files**, after the project's part data were set to BOM_v3: the same LCSC part for all 295 designators, the same positions and sides, the same rotations except the three 180° diodes, the same Gerber geometry and the same 188 nets [C, AIN-ORD].
- **Hardware inspector (AI-assisted)** on the filled JLCPCB order form and the full order set including the v2 change: SUBMIT-OK, no blocking finding. Its report is on file: inspector report AUDIO_IN_jlc-form_20261213-1713 [D, AIN-INS].
- **JLCPCB BOM match**: 79 of 79 lines with BOM_v2 and 80 of 80 with BOM_v3, all in stock, no substitution [D, AIN-JLC].
- **JLCPCB placement preview**: 77 polarised parts checked, 63 correct, 14 without polarity, 0 wrong (@sec-annex-a); the three BAT46W again, at 180° [C, AIN-JLC].

JLCPCB's preview is for reference only. Check its own placement result (DFM) too; no such result is recorded here (OPEN).

## Incoming inspection {#sec-inspect}

Check each assembled card before any power is applied. Judge the solder joints by IPC-A-610, class 2. A card that fails a check stays unpowered; write the fault into its unit record (@sec-record).

Positions are in millimetres from the bottom-left corner, top view: front edge (x = 0) on the left, rear edge with the input connectors (x = 65) on the right, slot header J101 at the bottom [D, AIN-LAY]. These are the x and y of `CPL_v3.csv`; INC-AIN-DS calls the same axes card y and card z, after the slot standard.

> [!NOTE] Most designators are not printed on the board: only 124 of the 316 are on the silkscreen [D, AIN-GBR]. Find a fitted part by its centre in `CPL_v3.csv`, and a test pad or an empty position in the full placement list `data/INC-AIN_CPL_full_all_316_parts.csv`. Some printed labels are hard to read: R441 and D701 overlap, about 15 % of the D742 label's ink lies on the pads of R719, the labels of the six TVS diodes D510, D540, D610, D640, D710 and D740 sit under their parts, and the U102 and U103 labels sit inside their IC outlines. These are legibility points only; the board was accepted with them [D, AIN-GBR].

1. **Count and identity.** The number of assembled and bare boards matches your order. The top carries no logo or brand text. The back silkscreen reads "INCLUSIA AUDIO IN CARD", "REV A  2026-12", "Designed in Dryopi 2026" and "CERN-OHL-S-2.0", with the EcoFrames gear mark and a QR code. The code opens the project's YouTube channel (https://www.youtube.com/@inclusiahub) [D, AIN-GBR].
2. **No order number.** There is no JLCPCB order number anywhere on the board ("Remove mark").
3. **Empty positions are empty.** The 15 test pads, C308, R317, C313, R501, R601 and R701 carry no part and no solder bridge (@tab-dnp).
4. **Relays K501, K601, K701.** All three fitted, at (29.51, 82.22), (29.51, 59.22) and (29.51, 41.22) mm. Each sits flat. Pin 1 (coil +) is at the lower left, at the silk dot. All 8 pins of each relay are soldered, with no bridge. If a relay is missing, check the board maker's messages about the assembly remark and record it as a deviation.
5. **Polarity.** Check every polarised part against @tab-polarity (@sec-annex-a). On the six 47 µF capacitors C511, C541, C611, C641, C711 and C741, pad 1 (+, silk "+") faces the input connectors (right) [D, AIN-TST].
6. **Slot header J101.** The plastic body sits on the bottom edge; the 40 pins point straight down past the edge, all parallel. Pin 1 is at the front end (left), pad 1 at (8.37, 4.04) mm [C, AIN-ORD].
7. **Input connectors J501, J601, J701, J801** (JST XH, side entry). Their openings face the rear edge [D, AIN-DEC]. Each housing sits flat, and each of the 3 pins shows a full solder fillet on the bottom side.
8. **Panel LED connector J902** (JST GH, side entry). The opening faces the rear edge [D, AIN-DEC]. Pin 1 (+) is at the lower left [C, AIN-ORD].
9. **Light-pipe LEDs LED901, LED902.** The side-view lenses face the rear edge [D, AIN-DEC].
10. **Exposed-pad parts.** U801 (WQFN-24, 0.5 mm pitch), U302 (WSON-12), U303 (MSOP-8 with exposed pad) and U202 (WSON-6) show solder fillets on their side pins and no bridges. U301 (VQFN-10, 0.45 mm pitch) the same. The exposed pads themselves cannot be checked without X-ray; the bring-up proves them by function. On the bottom side, note what you find at the via groups under U801, U302 and U303 (open, plugged or with small solder bumps); this tells how JLCPCB treated them (@sec-viaep). If U801 or U303 does not sit flat, or its side fillets are uneven, record it and do not power the card.
11. **R902 pin 1** (via in the pad, @sec-viaep). With the meter's + lead on R434 pin 1 and − on ground, read the resistance; then the same with + on R404 pin 1. Both read the 10 kΩ pull-down in parallel with a transistor's base path, so below 10 kΩ: do not judge by the value, only by the match. The two readings agree within 5 %; an open or a much higher reading at R434 means that the R902 joint is open [D, AIN-TST].
12. **Parts moved in the last layout pass** are present and not tombstoned: C105 (28.80, 13.22), R106 (27.76, 14.98), R801 (36.07, 11.00), C804 (39.50, 19.00) and R719 (36.58, 28.00) mm. Their labels are not printed [D, AIN-TST].
13. **No shorts.** Run stage 0 of INC-AIN-TP (resistances of the supply rails to ground, none below 1 kΩ; 3V3_SLOT may read open) before the first power-up [D, AIN-TST].

## Hand assembly {#sec-hand}

Not applicable: JLCPCB fits all 295 parts, including the through-hole connectors and the relays (by hand or by reflow, @sec-reflow); no part is soldered by hand on the project's side [D, AIN-JLC; AIN-ORD].

Ask the board maker to contact you before production if it cannot fit the relays. The fall-back is a third party that fits them [D, AIN-DEC]. The hand-soldering limit for the relays is in @sec-reflow.

## Programming and identification {#sec-program}

The card has no processor and no firmware of its own. The Hub firmware sets up the I/O expander, the converter and the phantom power over the slot bus [D, AIN-FW]; INC-AIN-DS describes this firmware interface.

- **ID record.** The Hub firmware writes the card's ID record into the AT24CS02 memory U101 (record at address 0x50). The expander's pin P1.6 releases the write protection; there is no solder jumper [D, AIN-ORD; AIN-FW].
- **Serial number.** The AT24CS02 holds a factory serial number of 16 bytes at device address 0x58 [D, AIN-FW]. Use it as the card serial in the unit record.
- **Label.** Not decided for this prototype run (OPEN).

## Per-unit production test {#sec-test}

Every card passes the short production test of INC-AIN-TP (stage 7, about 5 minutes per card [E, AIN-TST]) before it goes into a Hub. @tab-unittest lists its steps. The limits come from INC-AIN-TP; if they differ, INC-AIN-TP wins.

Table: Production test per card (steps and limits from INC-AIN-TP) {#tab-unittest}

| Step (INC-AIN-TP) | Check | Pass |
|---|---|---|
| 0.2 | Supply rails to ground, unpowered, meter + on the rail: 5V_SLOT, 3V3, P48, V51, 12V_SLOT, 12V_F, 5V_F, 3V3_SLOT | none below 1 kΩ; none open except 3V3_SLOT, which has no bleeder and may read open; V51 (TP1005) about 509 kΩ, stop above 550 kΩ [D, AIN-DEC IN-18] |
| 1.2 | 3.3 V rail at TP1002 | 3.24–3.36 V [D] |
| 1.7, 1.9 | After 5.1 and 1.3: bus scan and ID record | expander 0x24, converter 0x4E, ID memory 0x50 and 0x58; record checksum correct once the Hub firmware has written the record (a new memory reads 0xFF) |
| 2.3, 2.4 | Boost output (TP1005) and phantom supply (TP1006), no load | 50.2–51.6 V; 45.8–48.5 V [C] |
| 3.2 | Phantom per channel, one channel at a time, with three fixtures: open plug, 10 mA microphone simulator, each leg shorted to XLR pin 1 through the meter; phantom off and the 15 s wait before each lead change | XLR pins 45.8–48.5 V open; P48 45.8–48.5 V with the 10 mA simulator; 7.2 mA or less into each shorted leg [C] |
| 4.1 | One tone per input: +24 dBu at 1 kHz in pad mode; 0 dBu at 1 kHz, gain 0 dB, in microphone mode | pad mode −6 to −10 dBFS; microphone mode −8 to −12 dBFS; a silent or open channel fails [C] |
| 5.4 | eFuse trip with a 0.6 A load on 12V_F (TP1004, after the eFuse), supply limit 0.8–1.0 A, on the bench | all phantom off and reported; no automatic re-enable (the eFuse itself retries about every 110 ms) |

Store the results with the card serial (@sec-program) [D, AIN-TST].

## Installing into the Hub {#sec-install}

A user and integration guide for the card is not written yet (OPEN). Before a card goes in, it has passed @sec-test and its unit record is complete. The points that belong to the build [D, AIN-ORD]:

- The Audio IN Card goes into slot S1.
- Fit the 12 V jumper of that slot on the motherboard, or phantom power stays off.
- Plug the IN3 panel LED lead into J902 **before** the card for slot S2 goes in: the gap between the cards is only about 14 mm.
- The IN3 lead leaves J902 toward the rear edge in its own lane, above the input leads. Keep that lane free of other leads and parts. J902 is 4.35 mm high when mated, well inside the ≤ 12 mm component-side limit [D, slot standard v0.8.1 §3; AIN-DEC].

## Unit record {#sec-record}

Keep one record per card. @tab-unitrec is the form.

Table: Unit record (one copy per card) {#tab-unitrec}

| Field | Entry |
|---|---|
| Card serial (factory serial of U101 at 0x58) | (to fill in) |
| Board version | v1.0.0-rc.1. The silkscreen “INCLUSIA AUDIO IN CARD / REV A 2026-12” on the cards marks Audio IN Card v1.0.0-rc.1 (back side) |
| Order files | Gerber zip SHA-256 0da7a179d60acac6…, `BOM_v3.csv` abe306892fc54eca…, `CPL_v3.csv` c3ae5090ad923792… |
| Boards received | (date, condition) |
| Incoming inspection (@sec-inspect, steps 1–13) | (pass or fail per step, date, by whom) |
| Relays: fitted by JLCPCB, by hand or by reflow (board maker's answer) | (to fill in) |
| Board maker's answers on the parts with no published rating | (to fill in) |
| Stage 0–7 results (INC-AIN-TP) | (to fill in) |
| Rework, and empty positions fitted later with the reason | (what, by whom, date, or "–") |
| Slot and Hub serial | (to fill in) |
| Notes | (to fill in) |

## Troubleshooting the build {#sec-trouble}

@tab-trouble lists the build faults to look for first. Faults found in the bring-up are covered in INC-AIN-TP.

Table: Build faults and first checks {#tab-trouble}

| Symptom | Likely cause | First check |
|---|---|---|
| A relay is missing | The board maker declined the relays | The board maker's messages about the assembly remark; record the deviation; a third party fits the relays [D, AIN-DEC] |
| A relay or a polarised part sits turned | Placement error | @tab-polarity; do not power the card |
| R434 to ground reads open or much more than R404 | R902 pin-1 joint open: solder drawn into the via in its pad [D, AIN-ORD] | @sec-inspect step 11; PH2 then has no pull-down. A third party re-solders the R902 pin-1 joint [E]; the project lead does not hand-solder [D, AIN-DEC] |
| Converter not found at 0x4E | U801 joints (0.5 mm pitch, exposed pad) | Side fillets of U801; U801 supply pins |
| No phantom power at all | 12 V jumper of the slot not fitted | @sec-install |
| IN3 panel LED stays dark | J902 lead reversed or not plugged in | J902 pin 1 = + [D, AIN-ORD] |
| A rail reads below 1 kΩ to ground (stage 0) | Solder bridge or a reversed part | Inspect the parts on that rail before any power |

## Annex A: Polarity of the 77 polarised parts {#sec-annex-a} {-}

@tab-polarity lists the polarised parts placed by JLCPCB. Positions are seen from the top, front edge on the left, rear edge (input connectors) on the right, slot header J101 at the bottom. "Rot." is the rotation in `CPL_v3.csv`. The pin-1 positions come from the pad positions of the order-set export [C, AIN-ORD]. For the two-pin diodes and the LEDs, pad 1 is the cathode; for the 47 µF capacitors, pad 1 is "+".

The preview check compares JLCPCB's polarity mark in its placement preview with pad 1 of the design [C, AIN-JLC]:

- For parts with three or more pins, JLCPCB's pin-1 dot must be nearer to pad 1 than to the spot where pin 1 would be if the part were turned by 180°. The table gives both distances.
- For two-pin parts, JLCPCB's "−" or "+" mark must sit on the right pad.
- JLCPCB draws no pin-1 dot for the through-hole headers; they were checked by eye. A turned header would put its housing over the board, where it would be plain to see.

Result: 77 polarised parts checked, 63 correct, 14 without polarity, 0 wrong [C, AIN-JLC]. A first run of the checking script read the "−" bar of four diodes as a "+"; a check by hand showed all four correct, and the rule was fixed and run again [C, AIN-JLC]. The three BAT46W of version 3 were checked again: at 0° JLCPCB's model showed the cathode on pad 2, so CPL_v3 places them at 180°, where the mark sits on pad 1 [C, AIN-JLC].

Table: Polarised parts and the placement preview check (77 parts) {#tab-polarity}

| Designators | Part | Rot. | How polarity is marked and where pin 1 sits | Preview check | Result |
|---|---|---|---|---|---|
| C511, C541, C611, C641, C711, C741 | JIERR RV63V47M6X8, 47 µF 63 V aluminium | 180° | "+" (pad 1) on the right, towards the input connectors; silk "+" | JLCPCB "−" 0.10–0.16 mm from pad 2 | Correct (6) |
| D301 | Vishay SS1H10, Schottky, SMA | 180° | Cathode band on the right | "−" 0.57 mm from pad 1 | Correct |
| D302 | Nexperia BAT46WJ, SOD-323F | 270° | Cathode band at the top | "−" 0.17 mm from pad 1 | Correct |
| D303 | B5819W SL, SOD-123 | 270° | Cathode band at the top | "−" 0.09 mm from pad 1 | Correct |
| D401, D431, D461 | BZT52C12 zener, SOD-123 | 0° | Cathode band on the left | "−" 0.89 mm from pad 1 | Correct (3) |
| D402, D432, D462 | BAT46W (Hongjiacheng, C7420332), SOD-123 | 180° | Cathode band on the left (pad 1, at ADC_SHDNZ) | "−" and band on pad 1 at 180°, checked by eye; at 0° JLCPCB's model put them on pad 2 | Correct (3) |
| D501 | 1N4148W, SOD-123F | 180° | Cathode band on the right | "−" 0.18 mm from pad 1 | Correct |
| D601 | 1N4148W, SOD-123F | 270° | Cathode band at the top | "−" 0.04 mm from pad 1 | Correct |
| D701 | 1N4148W, SOD-123F | 0° | Cathode band on the left | "−" 0.09 mm from pad 1 | Correct |
| D512, D543, D612, D742, D743 | Nexperia BAT54S, SOT-23 | 180° | Pin 1 upper left; the single pin (3) on the right | Dot 0.58–0.60 mm from pin 1, 3.41–3.44 mm from the 180° spot | Correct (5) |
| D513, D613, D642, D643, D713 | Nexperia BAT54S, SOT-23 | 90° | Pin 1 upper right; the single pin (3) at the bottom | Dot 0.60–0.69 mm / 3.37–3.44 mm | Correct (5) |
| D542 | Nexperia BAT54S, SOT-23 | 270° | Pin 1 lower left; the single pin (3) at the top | Dot 0.40 mm / 3.24 mm | Correct |
| D712 | Nexperia BAT54S, SOT-23 | 0° | Pin 1 lower right; the single pin (3) on the left | Dot 0.52 mm / 3.28 mm | Correct |
| D510, D540, D610, D640, D710, D740 | SMBJ58CA bidirectional TVS, SMB | 90° | No polarity | – | Not applicable (6) |
| D511, D541, D611, D641, D711, D741 | SMF5.0CA bidirectional TVS, SOD-123FL | 0°, 90°, 270° | No polarity | – | Not applicable (6) |
| D801, D802 | H5VND5B bidirectional ESD diode, SOD-523F | 90°, 270° | No polarity | – | Not applicable (2) |
| LED901, LED902 | Lite-On LTST-S270KRKT side-view red LED | 270° | Cathode (pad 1, ground) at the top, anode at the bottom; lens towards the rear edge | "−" on pad 1, "+" on pad 2 (0.14–0.16 mm) | Correct (2) |
| Q301 | FDV301N N-channel MOSFET, SOT-23 | 90° | Pin 1 upper right; the single pin (3) at the bottom | Dot 0.77 mm / 3.58 mm | Correct |
| Q302 | Infineon IRLML0100 N-channel MOSFET, SOT-23 | 270° | Pin 1 lower left; the single pin (3) at the top | Dot 0.48 mm / 3.39 mm | Correct |
| Q401, Q431, Q461 | Diodes ZXMP10A13F P-channel MOSFET, SOT-23 | 180° | Pin 1 upper left; the single pin (3) on the right | Dot 0.46–0.48 mm / 3.51–3.54 mm | Correct (3) |
| Q402, Q432, Q462 | MMBT5551, SOT-23 | 0° | Pin 1 lower right; the single pin (3) on the left | Dot 0.41–0.43 mm / 3.12–3.14 mm | Correct (3) |
| Q501, Q701 | MMBT3904, SOT-23 | 0° | Pin 1 lower right; the single pin (3) on the left | Dot 0.43 mm / 3.07–3.13 mm | Correct (2) |
| Q601 | MMBT3904, SOT-23 | 90° | Pin 1 upper right; the single pin (3) at the bottom | Dot 0.59 mm / 3.27 mm | Correct |
| U101 | Microchip AT24CS02, SOT-23-5 | 90° | Pin 1 lower left (package pin-1 mark) | Dot 0.71 mm / 3.86 mm | Correct |
| U102 | TI TCA9517A, VSSOP-8 | 0° | Pin 1 lower left | Dot 0.69 mm / 5.33 mm | Correct |
| U103 | TI SN74LVC1G07, SOT-23-5 | 180° | Pin 1 upper left | Dot 0.17 mm / 3.39 mm | Correct |
| U104 | TI SN74LVC2G34, SOT-23-6 | 0° | Pin 1 lower left | Dot 0.52 mm / 3.39 mm | Correct |
| U201 | TI TPS7A2033, SOT-23-5 | 0° | Pin 1 lower right | Dot 0.25 mm / 3.05 mm | Correct |
| U202 | TI TPS3808G01, WSON-6 | 0° | Pin 1 lower left | Dot 0.28 mm / 2.59 mm | Correct |
| U301 | TI TPS259470A, VQFN-10 | 0° | Pin 1 upper left | Dot 0.18 mm / 2.71 mm | Correct |
| U302 | TI LM51551, WSON-12 | 180° | Pin 1 upper right | Dot 0.41 mm / 3.36 mm | Correct |
| U303 | TI TPS7A4001, MSOP-8 with exposed pad | 0° | Pin 1 lower left | Dot 0.62 mm / 5.28 mm | Correct |
| U801 | TI TLV320ADC5140, WQFN-24 | 180° | Pin 1 lower right | Dot 0.38 mm / 5.13 mm | Correct |
| U901 | TI TCA9535, TSSOP-24 | 0° | Pin 1 lower left | Dot 0.38 mm / 9.71 mm | Correct |
| J101 | 2 × 20 right-angle header, LCSC C124369 | 0° | Body on the bottom edge, pins past the edge; pin 1 at the front end (left) | By eye: JLCPCB's body and pins overhang the bottom edge, as the footprint does | Correct |
| J501, J601, J701, J801 | JST S3B-XH-A, side entry | 270° | Opening towards the rear edge; pin 1 is the lowest of the three pins | By eye: housing drawn on the rear-edge side, as the footprint; no pin-1 dot drawn | Correct (4) |
| J902 | JST SM02B-GHS-TB, side entry | 90° | Pin 1 (+) lower left; opening towards the rear edge | Dot 0.12 mm / 3.49 mm | Correct |
| K501, K601, K701 | Omron G6K-2F-Y-TR DC5 relay | 0° | Pin 1 (coil +) lower left, at the silk dot | Dot 0.96–1.07 mm / 11.05–11.13 mm; all 8 JLCPCB pads on the design's pads | Correct (3) |

Totals: 63 correct and 14 without polarity, 77 in all. The ceramic capacitors and the resistors have no polarity and are not listed.

## Annex B: Rebuilding the order files from source {#sec-annex-b} {-}

The source is the EasyEDA Pro project “EcoFrames Inclusia Hub — One Screening for Everyone”, board “Audio IN Card v1.0.0-rc.1” (schematic INC-AIN-SCH, PCB INC-AIN-PCB), a copy of the released design, https://oshwlab.com/info765/project_vvfmarmk. To make a new order set:

1. Open the project in EasyEDA Pro (the order set was made with v4.1). Open INC-AIN-PCB. Save it, close it and open it again, so that the export comes from the saved state.
2. Run the design rule check. The connection count must be 0 [D, AIN-ORD].
3. Export the Gerber with the one-click Gerber export. Check the outline (65.0 × 100.0 mm), the four copper layers and the back silkscreen read from the back.
4. Export the BOM and the placement file in JLCPCB format. Keep only the positions that are in the BOM (295, the relays included). Columns: BOM `Comment, Designator, Footprint, LCSC Part #, Quantity, Manufacturer Part, Manufacturer`; CPL `Designator, Mid X, Mid Y, Layer, Rotation`, in millimetres.
5. Set the rotation of D402, D432 and D462 to 180° in the CPL, as in the published CPL_v3, because JLCPCB's model of the BAT46W (C7420332) is drawn the other way round (@tab-diff). Check in JLCPCB's placement preview that their cathode mark sits on pad 1, the ADC_SHDNZ side [C, AIN-JLC].
6. Compare the new files with the published ones. The BOM must give the same LCSC part for every designator, and the CPL the same position, side and rotation for every part (after step 5); the footprint names in the BOM may differ (@tab-diff). The Gerber files will not have the same SHA-256: each file carries the export date and time in its header [D, Gerber file headers]. Compare them layer by layer instead.
7. Fill in the order form as in @tab-pcbopt and @tab-pcbaopt, with the remarks of @sec-pcbopt and @sec-pcbaopt. Check JLCPCB's BOM match, and its placement preview against @tab-polarity, before you order; check its placement result (DFM) after.

## Annex C: Differences between the order set and the design source {#sec-annex-c} {-}

@tab-diff lists where the order set differs from the design source or from earlier design notes. In each case the order set is what counts.

Table: Differences between the order set and the design source {#tab-diff}

| Item | Design source or earlier notes | Order set | Effect |
|---|---|---|---|
| Relays K501, K601, K701 | Earlier schematic PDFs showed the “DNP” mark of the earlier hand-fit plan (decision IN-05) [D, AIN-DEC]; the present one does not; the EasyEDA project has them in the BOM | In `BOM_v3.csv` and `CPL_v3.csv`, fitted by JLCPCB; the assembly remark asks for hand-soldering after reflow or a reflow confirmation [D, AIN-ORD] | The project lead does no hand soldering. The bench test notes still list a step "fit the relays after stage C"; it does not apply to v1.0.0-rc.1 [D, AIN-TST] |
| Relay footprint name | The board's footprint is named `RELAY-SMD_G6K-2F-X-XX` [D, AIN-NET] | The added BOM line names it `SMD-8_G6K-2F-Y` [D, AIN-ORD] | Text only: JLCPCB places from the CPL position and its own part model, which sat on all 8 pads in the preview [C, AIN-JLC] |
| D402, D432, D462 rotation | 0° in the EasyEDA project and in a CPL exported from it; pad 1 is the cathode, at ADC_SHDNZ [D, AIN-NET] | 180° in `CPL_v3.csv` [D, AIN-ORD] | JLCPCB's model of the BAT46W (C7420332) is drawn the other way round; at 0° JLCPCB would fit the diodes the wrong way. Correct a CPL exported straight from EasyEDA before ordering with this part [C, AIN-JLC] |
| Impedance control | Earlier design notes said "impedance control on" [D, AIN-DEC] | "No requirement", with the stack-up specified on its own [D, AIN-JLC] | None expected: the card has no impedance-controlled nets [D, AIN-LAY] |
| Via covering | The order plan said tented, and the small vias are drawn tented [D, AIN-JLC; AIN-ORD] | Plugged: tented was not offered for this build [D, AIN-JLC] | Effect on the vias in the exposed pads: OPEN (@sec-viaep) |
| Material | Requirements and slot standard: TG155 [D, AIN-REQ; slot standard v0.8.1] | TG135 [D, AIN-JLC] | None expected (@tab-pcbopt) |
| Through-hole soldering | Earlier notes: by hand or by wave soldering, JLCPCB's pages disagree [D, AIN-RFL] | Hand-soldered by JLCPCB after reflow, with its hand-soldering and manual-assembly fees [D, AIN-JLC] | None |

Two known points are in the design source and in the order set alike, and were accepted as they are for v1.0.0-rc.1:

- **A dead-end 3V3 track.** About 6.3 mm of 3V3 copper near R804, on L1 and L4, ends in nothing [C, AIN-ORD]. It is not an open: every 3V3 pad is connected. It is harmless at audio frequencies [E, AIN-ORD].
- **Silkscreen legibility.** The points listed in @sec-inspect [D, AIN-GBR].

## Colophon {-}

- **Document**: INC-AIN-BG revision 1.7. Status: Preliminary. Under development; no measured values.
- **Source**: `src/INC-AIN-BG.md`, built with `tools/docbuild.py` of the Inclusia documentation standard INC-STD-DOC rev 0.2. The order files are in `order_files/`.
- **Tool versions**: Markdown with markdown-it-py on Python 3.12; printed by Microsoft Edge in headless mode; finished by `tools/pdf_finish.py` with PyMuPDF; checked with veraPDF 1.30.3 for PDF/UA-1 and PDF/A-2a; EDA tool EasyEDA Pro v4.1.
- **Licence**: © 2026 EcoFrames non-profit organisation and contributors. This document is licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). The hardware design files are licensed under CERN-OHL-S-2.0; the scripts under MIT.
- **How to cite**: EcoFrames (2026). *Inclusia Hub Audio IN Card v1.0.0-rc.1 - Build and Ordering Note* (INC-AIN-BG, revision 1.7). EcoFrames non-profit organisation, Greece.
- **Disclaimer**: Provided without warranty. The card is a prototype for use inside the Inclusia Hub.

### Statement on AI assistance {-}

The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. This document was compiled with AI assistance from the project's own records. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

**Values:** No measurements of this card exist yet; values are calculated, estimated or from datasheets, as marked.
