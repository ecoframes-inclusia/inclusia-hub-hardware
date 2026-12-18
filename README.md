<p align="center"><img src="images/inclusia-hub-cover.jpg" alt="Inclusia Hub, cinema accessibility, one screening for everyone. A black box with an 8-inch screen showing live sound levels for 16 channels and four upright antennas. Six icons on the right: smartphone, headphones, hearing, subtitles, audio description and braille." width="100%"></p>

# Inclusia Hub: open hardware

**An open-source, modular audio-routing and wireless broadcast hub that makes a single cinema screening accessible at the same time to blind, Deaf, neurodivergent, multilingual and older audiences.** The prototype was field-tested over 10 days at the 12th Peloponnisos International Documentary Film Festival: 137 films, a hall of up to 250 people.

By [EcoFrames non-profit organisation](https://ecoframes.gr), Greece. Made for EasyEDA Spark 2026.

> ## WARNING: project under development. Release candidates, not yet delivered
> This project is **under development**. Files, documents and numbers can still change.
> All six boards are **release candidates (v1.0.0-rc.1)**. The Power Board and HALL Board are in production at the manufacturer; the S31, P4,
> Audio IN and Audio OUT cards are in file review. **None has been delivered. None is CE-marked or
> certified.** The Power Board is connected to mains power: do not build or power it without qualified supervision.
> We make no claim of Bluetooth or Auracast certification. You use these files at your own risk (see the licence).

## At a glance

- **What it is:** one open-source box in the projection booth. The film plays once. Every person chooses their own audio or subtitle version on their own smartphone, on Auracast™-ready earbuds or on hearing aids, at their own volume and in sync with the picture.
- **Who it serves:** blind and low-vision, Deaf and hard-of-hearing, Deafblind, neurodivergent, multilingual and older audience members, all in the same screening.
- **Field test of the prototype:** 10 days, 137 films, up to 250 people, zero technical failures (ESP32 development boards, November 2026).
- **Measured on the prototype:** 4 sound versions at once from one ESP32-S31 radio, in 2 Auracast™ broadcasts; audio within about 20 ms of the hall sound (bench, 12 Nov 2026).
- **Checked so far:** smartphones over Wi-Fi with our app, and an Auracast™ speaker. Still to be checked: Auracast™ earbuds, hearing aids, cochlear implants, a real braille display and real venue lights. The fire-alarm functions are designed for, and under development.
- **Design targets:** 16 USB audio channels, 8 named Auracast™ broadcasts, up to 16 smartphone streams.
- **Open source:** hardware CERN-OHL-S-2.0, firmware Apache-2.0, apps and tools MIT, documents CC BY-SA 4.0.
- **Follow the project:** [YouTube @inclusiahub](https://www.youtube.com/@inclusiahub)

## Who benefits

- **Blind and low-vision people:** audio description in their own headphones, through the app or over the hall speakers.
- **Deaf and hard-of-hearing people:** subtitles (SDH) on a smartphone or the big screen, clearer dialogue, and sound designed for Auracast™-ready hearing aids and cochlear-implant sound processors.
- **Deafblind people:** subtitles and description text, line by line, on a refreshable braille display.
- **People who speak another language:** the original sound plus dubbed tracks. A film can carry up to 16 sound versions.
- **Older people, people with dyslexia, intellectual or learning disabilities, and neurodivergent people:** subtitles read aloud, an easy-to-understand version, personal volume and a calm hall.
- **Festivals, cinema clubs, schools and municipalities:** every film can be accessible, without separate screenings, fixed transmitters or loan receivers. The hardware is open, so anyone can build, repair and adapt it. It runs on 12-24 V DC, also from a battery or solar system.

## The boards (all v1.0.0-rc.1)

Every board is a design made in EasyEDA Pro for JLCPCB assembly with LCSC parts. Each folder has the order files, schematic, five documents and a 3D model of the board.

| Board | Code | What it does | Folder |
|---|---|---|---|
| Power Board | INC-PWR | two redundant 12-24 V inputs, protected 5 V and 12 V rails, nine eFuse outputs | [`power-board/`](power-board/) |
| HALL Board | INC-HALL | isolated DMX512, RS-232, two relays, two contact inputs (fire alarm), power entry | [`hall-board/`](hall-board/) |
| S31 Card | INC-S31 | two ESP32-S31 radio modules for Auracast™ broadcasts | [`s31-card/`](s31-card/) |
| P4 Card | INC-P4 | ESP32-P4 card: Opus encoder for smartphone streams, or the touch-screen driver | [`p4-card/`](p4-card/) |
| Audio IN Card | INC-AIN | 3 balanced XLR inputs with 48 V phantom power, headset microphone input | [`audio-in-card/`](audio-in-card/) |
| Audio OUT Card | INC-AOUT | 8 balanced XLR line outputs, operator headphones, hardware mute | [`audio-out-card/`](audio-out-card/) |

The Motherboard is under development and not part of this release.

**Enclosure:** the case (Rev O, release candidate v1.0.0-rc.1, under development) has its own folder with drawings, CAD files, print files, bill of purchased parts and assembly guide: [`enclosure/`](enclosure/).

### Power Board
![Two labelled views of the Power Board, shown from its order files (December 2026)](images/power-board.jpg)

### HALL Board
![Four labelled views of the HALL Board, shown from its order files (December 2026)](images/hall-board.jpg)

### S31 Card
![Four labelled views of the S31 Card, shown from its order files (December 2026)](images/s31-card.jpg)

### P4 Card
![Four labelled views of the P4 Card, encoder variant, shown from its order files (December 2026)](images/p4-card.jpg)

### Audio IN Card
![Four labelled views of the Audio IN Card, shown from its design files (December 2026)](images/audio-in-card.jpg)

### Audio OUT Card
![Four labelled views of the Audio OUT Card, shown from its order files (December 2026)](images/audio-out-card.jpg)

The pictures are shown from the design and order files. Parts that are not fitted, and the hand-fitted modules, are left out or simplified; part markings are examples. Details can differ from the boards.

## Field test of the prototype

![Photos from the 12th Peloponnisos International Documentary Film Festival: a full hall of about 250 people; audience members putting on headphones to choose their own sound; the prototype screen and antennas on the balcony above the hall; and the projection booth with the Show Player on a laptop next to the projector and mixer](images/festival-field-test.jpg)

From **20 to 29 November 2026** the prototype (Show Player, EcoFrames Listen and ESP32 development boards) ran live at the **12th Peloponnisos International Documentary Film Festival**: **137 films**, **up to 250 people** in the hall, with Greek dubbing and audio description prepared locally. The festival was completed with zero technical failures. The boards in this repository turn that prototype into a rugged, replicable booth unit.

## How a screening runs

1. **Prepare the master file:** each film is one Matroska (MKV) file with every access version side by side: up to 16 audio tracks, with audio description, dubs, easy-language and children's versions, plus subtitles. Each track is tagged with its language and role.
2. **Connect and check:** laptop (USB), hall sound (XLR), power (12-24 V DC), optionally DMX lights and projector. The Show Player checks all tracks before the doors open.
3. **Open the doors:** audience members scan a QR code in the EcoFrames Listen app over the venue's 5 GHz Wi-Fi, or pick a named broadcast on Auracast™-ready earbuds or hearing aids.
4. **Live show:** the hub sends the main mix to the hall speakers and every other track to the listeners, in sync, with live meters on its 8" screen.
5. **After the show:** the house lights fade back up and the hub saves the session log.

## The case

![Three views of the Inclusia Hub in a row, on white: the black case open from behind with six green circuit cards standing on the Motherboard; the parts floating apart in an exploded view, with labels for the boards, front panel, covers and back panel; and the closed case from behind with four upright antennas and the rear connectors](images/inclusia-hub-case.jpg)

*The Inclusia Hub, shown from its design files: open from behind, exploded view, and closed from behind. Card guides, rods, cables, spacers and small screws are left out of the exploded view. In the open view, the rear card guide is hidden and the cables are not shown. The case is under development (release candidate v1.0.0-rc.1); details can differ from the boards.*

## How it is built

```text
Laptop · Show Player  ── film + 16 audio tracks over USB ──┐
Cinema sound system   ── 3x XLR in ────────────────────────┤
12-24 V DC (x2)       ── Power Board (5 V & 12 V rails) ───┤
                                                           ▼
           Motherboard: central ESP32-P4 (routing matrix, control)
  + P4 Cards: encoder S4 (2x ESP32-P4, Opus) + screen S3 (ESP32-P4, 8" touch)
                               │
     ├──► S31 Cards (ESP32-S31) ── Bluetooth® LE Audio → earbuds, hearing aids, implants
     ├──► Ethernet (RJ45)       ── Opus audio + subtitles → venue 5 GHz Wi-Fi AP → smartphones
     ├──► Audio OUT Card       ── 8x XLR out → cinema sound processor / mixer / amps
     └──► HALL Board           ── DMX512, RS-232 (DE-9), relays, fire-alarm input
```

- **Synchronisation:** every output (hall speakers, Auracast™ earbuds and hearing aids, smartphones) plays to one shared presentation time, so the Bluetooth and Wi-Fi delays are buffered and absorbed instead of heard.
- **No Wi-Fi radio in the hub:** smartphone streams leave over wired Ethernet to the venue's 5 GHz access point; the 2.4 GHz radios sit on plug-in S31 Cards, away from digital noise, with external antennas that can be moved into the hall.
![Software: the Show Player on a laptop, the hub's 8-inch screen with live levels for 16 channels, and the EcoFrames Listen Android app on three smartphones](images/software.jpg)

- **Software:** the Show Player (laptop), the hub's screen and web interface, and the EcoFrames Listen Android app. The firmware follows in a separate repository.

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

*Bluetooth® and Auracast™ are trademarks of Bluetooth SIG, Inc. This open-source project is not qualified or licensed by the Bluetooth SIG.*

## EasyEDA

Design professional PCBs directly in your browser with EasyEDA! https://easyeda.com/

EasyEDA Spark: $85,000 PCB Design Competition: https://oshwlab.com/activities/easyeda-spark-2026

## Related
The firmware (Apache-2.0) follows in a separate repository.

## Help and contact
[CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [CITATION.cff](CITATION.cff).

*EcoFrames is a non-profit organisation in Greece that runs an environmental, solar-powered cinema festival. Inclusia is our answer to one simple question: how can every person share the same film, together?*
