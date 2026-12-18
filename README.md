# Inclusia Hub: open hardware

Open hardware for a multilingual film-screening system: one film, several language versions, each listener hears the
one they need, on a headset or a smartphone. By EcoFrames non-profit organisation, for the festival's accessible screenings.

> ## WARNING: project under development. Release candidates, not yet delivered
> This project is **under development**. Files, documents and numbers can still change.
> All six boards are **release candidates (v1.0.0-rc.1)**. The Power Board and HALL Board are in production at the manufacturer; the S31, P4,
> Audio IN and Audio OUT cards are in file review. **None has been delivered. None is CE-marked or
> certified.** The Power Board is connected to mains power: do not build or power it without qualified supervision.
> We make no claim of Bluetooth or Auracast certification. You use these files at your own risk (see the licence).

## Boards (all v1.0.0-rc.1)
| Board | Code | What it does | Folder |
|---|---|---|---|
| Power Board | INC-PWR | power input, protection and rails for the box | `power-board/` |
| HALL Board | INC-HALL | fixed board with the connectors and sensors | `hall-board/` |
| S31 Card | INC-S31 | ESP32-S31 card: Auracast broadcasts | `s31-card/` |
| P4 Card | INC-P4 | ESP32-P4 card (encoder variant, screen variant) | `p4-card/` |
| Audio IN Card | INC-AIN | 3 XLR microphone inputs, phantom power | `audio-in-card/` |
| Audio OUT Card | INC-AOUT | 8 XLR line outputs | `audio-out-card/` |

The enclosure files follow later. The Motherboard is in development and not part of this release.

## What each board folder holds
README, product brief (PB), design report (AR), datasheet-style summary (DS), test plan (TP), build guide (BG), schematic PDF,
BOM, placement file (CPL), Gerber files, 3D model (STEP). The editable EasyEDA project follows in a later update.

## Licences
| What | Licence |
|---|---|
| Hardware design files (schematics, PCB, BOM) | CERN-OHL-S-2.0 |
| Documents, images, videos | CC BY-SA 4.0 |
| Scripts in this repository | MIT |

Details: [LICENSES.md](LICENSES.md). Names and logo: [TRADEMARKS.md](TRADEMARKS.md). Credit: [ATTRIBUTION.md](ATTRIBUTION.md).
Vendor models and datasheets are not included; each board README lists where to get them.

## Related
The firmware (Apache-2.0) follows in a separate repository.

## Help and contact
[CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [CITATION.cff](CITATION.cff).
