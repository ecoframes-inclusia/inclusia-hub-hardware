# Names and file naming

The project's naming standard (of 14 Dec 2026, with the changes of 15 Dec 2026).

## Boards and cards
A **Board** is fixed in the box. A **Card** plugs into a slot.

| Official name | Code | File stem |
|---|---|---|
| Power Board v1.0.0-rc.1 | INC-PWR | Inclusia_Power_Board_v1.0.0-rc.1 |
| HALL Board v1.0.0-rc.2 | INC-HALL | Inclusia_HALL_Board_v1.0.0-rc.2 |
| S31 Card v1.0.0-rc.1 | INC-S31 | Inclusia_S31_Card_v1.0.0-rc.1 |
| P4 Card v1.0.0-rc.1 (encoder variant, slot S4; screen variant, slot S3) | INC-P4 | Inclusia_P4_Card_v1.0.0-rc.1 |
| Audio IN Card v1.0.0-rc.1 | INC-AIN | Inclusia_Audio_IN_Card_v1.0.0-rc.1 |
| Audio OUT Card v1.0.0-rc.1 | INC-AOUT | Inclusia_Audio_OUT_Card_v1.0.0-rc.1 |
| Motherboard v1.0.0-rc.1 (planned, not in this release) | INC-MB | Inclusia_Motherboard_v1.0.0-rc.1 |

"rc" means release candidate: a design document, not a finished or certified product.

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
Old names can still appear where a manufacturer's file or a printed mark carries them; those are quoted as "ordered as <file name>".

## Never changed
Silkscreen and copper of ordered boards, and the Gerber, BOM and CPL files of placed orders. A change needs a new revision.
