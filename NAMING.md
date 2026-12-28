# Names and file naming

The project's naming standard.

## Boards and cards
A **Board** is fixed in the box. A **Card** plugs into a slot.

| Official name | Code | File stem |
|---|---|---|
| Power Board v1.0.0-rc.1 | INC-PWR | Inclusia_Power_Board_v1.0.0-rc.1 |
| HALL Board v1.0.0-rc.2 | INC-HALL | Inclusia_HALL_Board_v1.0.0-rc.2 |
| S31 Card v1.0.0-rc.1 | INC-S31 | Inclusia_S31_Card_v1.0.0-rc.1 |
| P4 Card v1.0.0-rc.2 (encoder build, slot S4; screen build, slot S3; combined build, slot S4) | INC-P4 | Inclusia_P4_Card_v1.0.0-rc.2 |
| Audio IN Card v1.0.0-rc.1 | INC-AIN | Inclusia_Audio_IN_Card_v1.0.0-rc.1 |
| Audio OUT Card v1.0.0-rc.1 | INC-AOUT | Inclusia_Audio_OUT_Card_v1.0.0-rc.1 |
| Motherboard v1.0.0-rc.3 | INC-MB | Inclusia_Motherboard_v1.0.0-rc.3 |

"rc" means release candidate: a design document, not a finished or certified product.

## The case
The case set and each of its parts have their own version.

| Official name | Code | Folder |
|---|---|---|
| Case set v1.0.0-rc.3 (8-inch screen; Motherboard v1.0.0-rc.2 and v1.0.0-rc.3) | CASE | [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure) |
| Case part, for example CASE-FP-8IN v1.0.0-rc.5 (front panel) | CASE-<PART> | `parts/<group>/CASE-<PART>_v<version>/` in inclusia-hub-enclosure; the groups are front, sides, top-and-bottom, inside and back |

The list of the parts and their versions is in the README of [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure).

## Rules
- The first mention in a text uses the full name with the version; after that the short form, for example "S31 Card".
- Schematic and PCB documents: `INC-<CODE>-SCH` and `INC-<CODE>-PCB`. Schematic sheets: `NN_FUNCTION`, at most 15 characters.
- Documents: `INC-<CODE>-<PB|DS|AR|TP|BG>_r<rev>_EN.pdf`.

| Type | Meaning |
|---|---|
| PB | product brief |
| DS | datasheet-style summary |
| AR | analysis report (design report) |
| TP | test plan |
| BG | build guide |

- Write the organisation as "EcoFrames non-profit organisation".
- All documents, code and comments are in English.

## Names we no longer use
mezzanine, slot card, AIN card, AOUT card, Encoder S4 card, PCB1, IN_card, OUT_card, S31_card, Board1, "rev A", "V1.0".
Old names can still appear where a manufacturer's file or a printed mark carries them; those are quoted with their original file name.

## Never changed
Silkscreen and copper of a released board version, and its Gerber, BOM and CPL files. A change needs a new revision.
