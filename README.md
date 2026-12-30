<p align="center"><img src="images/inclusia-hub-cover.jpg" alt="Inclusia Hub, cinema accessibility, one screening for everyone. A black box with an 8-inch screen showing live sound levels for 16 channels and four upright antennas. Six icons on the right: smartphone, headphones, hearing, subtitles, audio description and braille." width="100%"></p>

# Inclusia Hub: open hardware

[![Checks](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/actions/workflows/checks.yml/badge.svg)](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/actions/workflows/checks.yml)

**An open-source, modular audio-routing and wireless broadcast hub that makes a single cinema screening accessible at the same time to blind, Deaf, neurodivergent, multilingual, and older audiences. The idea was field-tested over 10 days at the 12th Peloponnisos International Documentary Film Festival across 137 films for a hall of up to 250 people. A world first: one open-source box in the projection booth that serves every audience in the same screening and runs the hall too.**

By [EcoFrames non-profit organisation](https://ecoframes.gr), Greece. Made for EasyEDA Spark 2027.

**Website:** [inclusia.ecoframes.gr](https://inclusia.ecoframes.gr/): the whole project, every board with its documents, and the firmware, in your browser.

**Video:** [Inclusia Hub: one screening, for every person](https://www.youtube.com/watch?v=hlHL67SGR10&list=PLKTj6hUsmWjo) (6:43), in our EasyEDA Spark playlist on YouTube. Spoken in 14 languages: English, Arabic, Chinese, French, German, Greek, Hindi, Italian, Japanese, Korean, Portuguese (Brazil), Russian, Spanish (Latin America) and Turkish, each also with audio description. Captions in 25 languages.

> ## WARNING: project under development. Release candidates
> This project is **under development**. Files, documents and numbers can still change.
> All six boards are **release candidates** (v1.0.0-rc.1; the HALL Board and the P4 Card v1.0.0-rc.2); the Motherboard is a release candidate
> v1.0.0-rc.3; its schematic and manufacturing files are in [`motherboard/`](motherboard/). **None is CE-marked or
> certified.** The numbers given for the custom boards are calculated or come from datasheets and design files; there are no measured values of them yet. The Hub runs on 12–24 V DC from an external, certified power adapter (24 V recommended); no board takes mains voltage. Never connect mains voltage to any board or relay.
> We make no claim of Bluetooth or Auracast certification. You use these files at your own risk (see the licence).

## At a Glance

- **What it is:** one open-source box in the projection booth. The film plays once; every person chooses their own audio or subtitle version on their own smartphone, Auracast™-ready earbuds or hearing aids, at their own volume and in sync with the picture.
- **Who it serves:** blind and low-vision, Deaf and hard-of-hearing, Deafblind, neurodivergent, multilingual and older audience members, all in the same screening.
- **Measured on the Inclusia Hub development prototype:** 4 sound versions at once from one ESP32-S31 radio, in 2 Bluetooth® LE Audio broadcasts; audio within about 20 ms of the hall sound (bench test).
- **Designed for Spark 2027:** custom boards in EasyEDA Pro for **JLCPCB** factory assembly (**PCBA**) with **LCSC** parts, release candidates (the HALL Board and the P4 Card at v1.0.0-rc.2, the Motherboard at v1.0.0-rc.3, the others at v1.0.0-rc.1): Power Board, HALL Board (hall control), S31 Card (two ESP32-S31 radios), P4 Card (encoder and screen), Audio IN Card and Audio OUT Card, on an ESP32-P4 Motherboard in a CNC-machined aluminium case (**JLCCNC**). Capacity: 16 USB audio channels, 8 named Bluetooth® LE Audio broadcasts, up to 16 smartphone streams.
- **Open source:** hardware under CERN-OHL-S-2.0. Each board folder in this repository holds the schematic PDF and the order files; all but the Motherboard folder also hold the product brief and the 3D model.
- **Follow the project:** [YouTube @inclusiahub](https://www.youtube.com/@inclusiahub)

## A World First: One Screening for Everyone

We compared the Hub with the cinema accessibility systems on the market and with open-source and research projects. Each part exists somewhere on its own, but no other system brings them together. The Inclusia Hub is the world's first open-source hardware that serves every audience in the same screening, from one box in the projection booth. What makes it one of a kind:

- **Every audience in the same screening.** Systems on the market each serve one or two needs: caption or description receivers on loan, smartphone apps for description and subtitles, Wi-Fi listening servers, or Auracast™ assistive listening. The Hub serves all of them at once: up to 16 sound versions to smartphones, 8 named broadcasts for earbuds and hearing aids, subtitles on smartphones, braille displays and the big screen, and the hall speakers.
- **Deafblind audience members are included.** Subtitles and description text go line by line to refreshable braille displays. We found no cinema system designed for this.
- **It runs the hall too.** The same box fades the house lights slowly, controls the projector and takes the venue's fire-alarm input. We found no cinema accessibility system that does this.
- **Open, low-cost and off-grid.** Open-source hardware under CERN-OHL-S-2.0, built on low-cost ESP32 chips, running on 12–24 V DC from a battery or solar system. Festivals, cinema clubs, schools and solar cinemas can build, repair and adapt it. We found no other cinema accessibility hardware that is open source or runs off-grid.
- **Tested at a real festival.** The Inclusia Hub development prototype served 137 films over 10 days in a hall of up to 250 people.

## The Problem: Why Separate Screenings—and Standard DCPs—Leave People Out

Worldwide, **1 in 6 people** (about 1.3 billion) live with a significant disability ([WHO](https://www.who.int/news-room/fact-sheets/detail/disability-and-health)), including about **430 million** with disabling hearing loss ([WHO](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)) and **338 million** who are blind or have moderate-to-severe vision impairment ([Lancet Global Health](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7820390/)). Under [Article 30 of the UN Convention on the Rights of Persons with Disabilities](https://www.un.org/development/desa/disabilities/convention-on-the-rights-of-persons-with-disabilities/article-30-participation-in-cultural-life-recreation-leisure-and-sport.html) (ratified by Greece under Law 4074/2012), cultural activities and films must be accessible—yet accessible screenings remain rare, and usually serve only one group at a time.

Even in commercial cinemas, the standard Digital Cinema Package (DCP) carries at most two fixed assistive audio channels (one for hearing-impaired audio, one for audio description) and closed captions for special seat displays or caption glasses. It has no way to send several dubbed languages, plain-language or children's versions, spoken subtitles, or braille feeds to people's own devices.

Independent festivals, small cinemas, and outdoor screenings rarely receive DCPs with these assistive channels filled—or DCPs at all. The access systems on the market each solve only one part of this, so a venue that wants to serve every audience has to combine several of them, and many still depend on borrowed receivers.

![Eight accessibility tools, each crossed out with a red X: no SDH subtitles, no audio description, no link to hearing aids, no devices to borrow, no dubbing in your language, no subtitles read aloud, no easier version, no volume of your own](images/missing-tools-1row-white.png)

**Inclusia Hub solves this from the projection booth.** The film plays **once** for the whole hall. Every person sits wherever they want with friends and family, picks the audio or subtitle version they need on their own smartphone or Bluetooth® LE Audio earbuds and hearing aids (Auracast™-ready), and listens at their own volume, in sync with the picture.

---

## Who Benefits

- **Blind and low-vision people:** audio description in their own headphones, through the app or over the hall speakers; dubbing; and the EcoFrames Listen Android app, which works with Android TalkBack and has a high-contrast mode (≥ 7:1).
- **Deafblind people:** subtitles and description text, line by line, on a **refreshable braille display** through Android's TalkBack.
- **Deaf and hard-of-hearing people:** SDH subtitles on the big screen or on their smartphone; a clearer "clean audio" dialogue mix; mono downmix for single-sided hearing; personal volume; and Bluetooth® LE Audio broadcasts designed for Auracast™-ready hearing aids and cochlear-implant sound processors.
- **Older people and people with dyslexia:** spoken subtitles read aloud in the ear, dubbing, large-print subtitles on the smartphone, and clearer dialogue.
- **People with intellectual or learning disabilities:** an easy-to-understand version in plain language with shorter sentences, slower delivery, and simplified audio description based on European easy-to-read guidelines.
- **Neurodivergent people and people with sensory sensitivity, photosensitivity or epilepsy:** personal volume in headphones (allowing a quieter hall), house lights that only fade slowly, never in steps or flashes, a calm dark app screen with no blinking elements, and freedom to step out and return while keeping the audio playing.
- **People who speak another language, children and families:** the original sound alongside dubbed tracks (up to 16 sound versions per film; our demo film has 13 versions in 10 languages), bilingual subtitles, and simplified children's dubs.

> “I was incredibly moved … It brought me to tears.”
>
> — **Nikos Zoiopoulos**, director of the film *Mato*, after its accessible screening at the 12th Peloponnisos International Documentary Film Festival. Translated from Greek.

![Audience members with headphones: headphones handed out before the film; two people with headphones on before the film starts; applause in the hall](images/people-strip.jpg)

## Where It Works

- **Film festivals:** makes every film in the programme accessible rather than a handful of one-off screenings, while keeping the director's original mix in the hall.
- **Small cinemas, cinema clubs, and municipal halls:** portable, open-source accessibility with no fixed transmitters, no loan receivers to charge, and local track preparation without waiting on distributors.
- **Open-air, mobile, and solar cinemas:** runs on 12–24 V DC from a battery or solar system (such as EcoFrames' Solar Cinema van), giving outdoor audiences clear dialogue over wind and traffic—with far more channels than 2–3 channel "silent cinema" rentals.
- **Schools and special-education units:** one portable box lets an entire mixed-needs class share the same film from a teacher's laptop.
- **Theatres, conferences, museums, and Q&A sessions:** balanced XLR inputs let the hub broadcast live audio description, live interpretation, or exhibition audio straight to audience earbuds and hearing aids.

---

## How a Screening Runs

1. **Prepare the master file:** each film arrives as one Matroska (MKV) file that carries every access version side by side—up to 16 audio tracks in any common codec (resampled to 48 kHz by the player) or a single 16-channel, 24-bit master track—with audio description, dubs, easy-language and children's versions, spoken subtitles, and a clean-audio dialogue mix as separate versions, plus SRT, WebVTT or ASS subtitles and an audio-description script for screen readers. Each track is tagged with its language and role (e.g. "EL - AD"), mastered to −27 LUFS.
2. **Connect & check:** connect the laptop (USB), hall sound (XLR), power (12–24 V DC), and optionally DMX lights and projector. Show Player verifies all tracks while the hub's routing test checks every audio path before doors open.
3. **Open the doors:** audience members scan a QR code in EcoFrames Listen over the venue's 5 GHz Wi-Fi, or select a named broadcast directly on Auracast™-ready earbuds or hearing aids.
4. **Live show:** the operator starts playback, and the house lights fade slowly at the start and end of the film, controlled by the Show Player or by the Hub over DMX512 and smart-home systems. The hub routes the main mix (or an AD/dub mix) to the hall speakers while broadcasting every other track and subtitle sync in real time, displaying live meters, silence detection, and transmitter health on the 8" screen or a remote browser.
5. **After the show:** house lights fade back up and the hub saves the session log to microSD.

---

## System Architecture

![Block diagram of the Inclusia Hub. In: a laptop running the Show Player sends the film and 16 audio tracks over USB to the Motherboard; the cinema sound system sends 3 XLR inputs, at mic or line level, to the Audio IN Card; two 12–24 V DC inputs feed the Power Board, which powers the Motherboard with 5 V and 12 V rails. Inside the Hub, the Motherboard with its central ESP32-P4 runs the live routing matrix, any input to any output, and controls the 7 card slots; it works both ways with the P4 Card screen variant (slot S3, 8-inch touch screen) and the P4 Card encoder variant (slot S4, two ESP32-P4, Opus). Out: the S31 Cards send Bluetooth LE Audio to earbuds, hearing aids and implants; Ethernet sends Opus audio and subtitles through the venue's 5 GHz Wi-Fi access point to smartphones, with no internal Wi-Fi radio; the Audio OUT Card sends 8 XLR outputs to the cinema sound processor, a mixer or amplifiers; the HALL Board works both ways with the house lights, the projector and the fire alarm through DMX512, RS-232, relays and a fire-alarm input.](images/inclusia-hub-block-diagram.png)

*Block diagram of the Inclusia Hub: what comes in, the boards inside, and what goes out to every person and the hall. Green: audio in. Blue: audio and data out. Amber: hall and booth control. Red: power.*

### Software Ecosystem

![Software, drawn by the apps' own test programs and the firmware's PC preview with invented films, not photographs: the Show Player Windows software on a laptop (the Show layout with a film playing, the playlist and live levels of the film's versions), the hub's screen (the Overview page with live levels for all 16 USB channels), and the EcoFrames Listen Android app on three smartphones (start, the Greek audio description playing, subtitles)](images/software.jpg)

*Drawn by the programs' own test tools with invented films, not photographs. The three screens are separate examples
with example numbers.*

- **Show Player Windows software (laptop; [ecoframes-show-player](https://github.com/ecoframes-inclusia/ecoframes-show-player), alpha 0.57.8):** our open-source professional screening solution: playlists with timed starts and end actions; pre-show checks of every film and track (e.g. a programme that promises audio description but a file without it); crash-safe resume; 16-channel, 24-bit USB audio to the hub; picture-to-sound sync with projector-lag compensation; captions and spoken subtitles to smartphones; programme import; conversion of unencrypted DCPs before the show day; and lighting control via OSC, sACN, Art-Net, USB-DMX (ENTTEC DMX USB Pro), Shelly, Home Assistant or a Hue bridge.
- **Hub Screen & Web UI:** live 16-channel level meters, stream health, QR codes, and booth control on the hub's touch screen or remotely from any browser. The Hub has two screen options, 7-inch and 8-inch. The firmware has settings for two 7-inch panels today; the 8-inch panel needs its own setting.
- **EcoFrames Listen Android app (smartphones; [ecoframes-listen](https://github.com/ecoframes-inclusia/ecoframes-listen), alpha 1.0.0):** our open-source listener app; joins the venue's 5 GHz Wi-Fi via QR code; works with wired headphones (lowest delay), and screen readers (TalkBack), which can also drive a braille display; keeps audio playing with the screen locked; and provides fine sync adjustment, a dark "Cinema" theme and a high-contrast theme (text at least 7:1).

---

## Design Details: Modular Hardware (Designed in EasyEDA Pro)

![Three computer images made from the case's design files, not photographs: the open case with its boards and cards; an exploded view that names the front panel, the 8-inch screen, the base plate, the lid with two buttons, both side walls, the back panel and the Motherboard with cards; and the closed case from behind, with four antennas and two rows of round sockets.](images/inclusia-hub-case.jpg)

*The Inclusia Hub in the case set v1.0.0-rc.2 with the 8-inch screen, computer images made from its design files, not photographs: open with its boards and cards, exploded view, and closed from behind.*

Every circuit board in the Hub is a custom EasyEDA Pro design. The boards sit in a compact CNC-machined aluminium case (**JLCCNC**) with an 8" front touch screen, lid buttons, and rear XLR, control and antenna connectors; the finned side wall is the Power Board's heatsink, the airflow is checked with CFD, and the internal brackets are 3D-printed (**JLC3DP**). At the centre, the **ESP32-P4 Motherboard** (8 layers) runs the live routing matrix and controls seven plug-in card slots. The whole Hub runs on microcontrollers rather than Linux processors, so a restart during a screening is short: on the bench a radio chip was back on air in under 2 s and the encoder in about 2–5 s.

**Key Specifications of the Whole Hub**

- **USB audio input:** up to 16 channels, 48 kHz, USB 2.0 High-Speed (USB Audio Class 2, driverless on Windows, macOS, and Linux; hub acts as master clock).
- **Audio routing:** live matrix routing any input to any broadcast, smartphone stream, hall output, or local monitor, with mono downmix for single-sided hearing.
- **Versions per film:** each film can carry 16 versions: 8 as Bluetooth® LE Audio broadcasts and all 16 to smartphones.
- **Sync:** every output—hall speakers, Auracast™-ready earbuds and hearing aids, and smartphones—plays to one shared presentation time, so the Bluetooth and Wi-Fi delays are buffered and absorbed instead of heard.
- **Ethernet (RJ45):** the smartphone streams leave the Hub over wired Ethernet to the venue's 5 GHz Wi-Fi AP (no internal Wi-Fi radio).
- **Operator interface:** 8" front touch screen, remote browser UI, HTTP control API, local stream monitoring, and microSD storage for show profiles and logs.
- **Live-show resilience:** continuous silence transmission if the laptop sleeps or USB disconnects; watchdogs and persistent broadcast names/IDs across reboots; confirmation lock against accidental mid-film restarts; rollback-capable frozen festival firmware images.

[![Moving preview of the video Meet the seven boards: the closed Inclusia Hub with its four antennas opens, the cards rise out of their slots and every part floats apart, ending on an exploded view of the whole Hub. Opens the video on YouTube.](images/meet-the-seven-boards.gif)](https://www.youtube.com/watch?v=qJ97qKoPXL4&list=PLKTj6hUsmWjo)

**Video:** [Meet the seven boards](https://www.youtube.com/watch?v=qJ97qKoPXL4&list=PLKTj6hUsmWjo) (2:44), in our EasyEDA Spark playlist on YouTube. Spoken in the same 14 languages as the main video, each also with audio description. Captions in 25 languages.

### Power Board v1.0.0-rc.1

**Key Specifications**

- A safeguard for uninterrupted screenings, built to professional broadcast-equipment practice
- Dual redundant 12–24 V DC inputs, with ride-through capacitors
- Protected rails of 5 V / 5 A and 12 V / 1 A continuous, with eFuse isolation per card, designed so that a fault on one card does not stop the show
- Adapter: 24 V / 60 W recommended for this board alone; for the whole Hub at full load, 24 V and 75 W or more (calculated)

The Power Board gives every board in the Inclusia Hub clean, protected power. If a card has a short circuit, only that card is switched off and the rest of the Hub keeps playing (calculated).

- Board: 100 × 100 mm, **4 layers**, **lead-free HASL**, **JLCPCB PCBA**; mounts on the finned aluminium side wall of the case; one 2 × 20 header carries all power rails and control lines to the Motherboard
- Each DC input has a 7 A fuse, a 36 V surge-protection diode and an ideal-diode controller (TI LM74800-Q1): safe against reversed polarity and back-feed, without a diode's voltage loss
- 5 V rail: TI LM61460-Q1 buck converter for the Motherboard and the P4, S31 and audio cards; both inputs switch off if the rail rises to about 5.6 V
- 12 V rail: TI TPS552872-Q1 buck-boost converter that holds 12.0 V from any 12–24 V input, for the analogue audio cards and the fan
- The two converters switch in step at about 400 kHz: no beat tones, and the switching noise stays far above the audio band
- Ride-through: three 470 µF capacitors keep the Hub running for about 16 ms on a 24 V adapter at typical load, about 11 ms when busy and 1.2–2.1 ms on 12 V (simulated)
- 9 outputs, each with its own electronic fuse (TI TPS259470A), current limit, over-voltage cut-off and fault flag, for the Motherboard, the card slots, the 8-inch screen, the audio cards and the fan
- Lid power button with a latch, standby regulator and power-on reset; the Hub reads port faults, card presence and 4 temperature sensors, and can switch any output off
- Cooling: a 0.8 mm gap pad to the finned side wall, six heatsinks and a 92 mm fan, checked with CFD simulation
- Design checks: 305 automated checks; a mutation test caught 8 of 8 deliberate faults; schematic matches the expected netlist (421 parts, 207 nets); 0 DRC errors; the order Gerbers show 0 opens and 0 shorts; simulated with full Motherboard loads (phase margin at least 41.8° on 5 V and 68.9° on 12 V); input filter stable with a 16.1 dB margin

**Documents:** [product brief](power-board/docs/INC-PWR-PB_r1.4_EN.pdf), [datasheet](power-board/docs/INC-PWR-DS_r1.7_EN.pdf), [design report](power-board/docs/INC-PWR-AR_r1.5_EN.pdf), [test plan](power-board/docs/INC-PWR-TP_r1.9_EN.pdf), [build guide](power-board/docs/INC-PWR-BG_r1.6_EN.pdf), [schematic](power-board/schematic/Inclusia_Power_Board_v1.0.0-rc.1_SCH.pdf) and [3D model](power-board/3d/) (STEP in a zip). Order files (Gerber, BOM, placement) are in [`power-board/manufacturing/`](power-board/manufacturing/).

**Clickable parts list:** [Inclusia_Power_Board_v1.0.0-rc.1_iBOM.html.zip](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/download/v1.0.0-rc.1/Inclusia_Power_Board_v1.0.0-rc.1_iBOM.html.zip) (26.4 MB, attached to release v1.0.0-rc.1): unzip it and open the page in a desktop browser to find each part on the board.

![Four labelled views of the Power Board, a square green circuit board 100 by 100 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. Power Board v1.0.0-rc.1, the top side from above, at a slight angle: 100 × 100 mm, 4 layers, every part on the top side. Labels: “12 V converter” at a small grey coil at the lower left and “5 V converter” at the large square coil in the upper half. 2. From the front, at an angle: one 40-pin socket carries all power and control lines to the Motherboard. Labels: “Power button and its light” at a white connector on the left edge and “To the Motherboard” at the long black socket along the front edge. 3. Converter and capacitors, close up: three large capacitors are there to bridge short power dips. Labels: “5 V converter” at the square inductor and “Capacitors for short power dips” at the round silver capacitors. 4. Two power inputs, close up: two black connectors labelled “Two 12–24 V inputs”, each with its own fuse and reverse protection.](images/power-board.jpg)

*Power Board v1.0.0-rc.1, a computer image made from its design files, not a photograph.*

### HALL Board v1.0.0-rc.2

**Key Specifications**

- Isolated DMX512 for the house lights (XLR-5) and RS-232 for the projector (DE-9 socket on the board)
- 2 relays for control signals, for example a "show running" lamp
- 2 contact inputs, one of them for the venue's fire alarm

The HALL Board links the Inclusia Hub to the cinema hall. It lets the Hub dim and raise the house lights with the film and talk to the projector. It also lets the Hub react to the venue's fire alarm, so that everyone in the hall is told at once, including people listening on headphones and Deaf and hard-of-hearing people.

- Board: 79.4 × 51.0 mm plus a 34 mm wide DE-9 tab at the rear edge (79.4 × 56.78 mm overall), **4 layers**, 67 parts assembled on the top side (**JLCPCB PCBA**, Economic assembly); the 2 × 8 socket on the underside is fitted by hand. It sits 11.04 mm above the Motherboard and joins it through that socket
- No power entry on the board: it takes 5 V, 3.3 V and 12 V from the Motherboard (v1.0.0-rc.2 or v1.0.0-rc.3) through the 2 × 8 socket. The Hub's power input (DC barrel jack, USB-C Power Delivery, eFuse) is on that Motherboard
- DMX512 isolation: the isolator chip is rated 5 kVrms for one minute; the rating belongs to the chip, not to the board
- RS-232: DE-9 male socket on the board (DTE), not isolated
- Each contact input takes a volt-free contact or an isolated 5–24 V signal
- The relays switch control signals only (max. 30 V DC, 1 A, safety extra-low voltage); never connect 230 V mains
- Designed to react to the fire alarm (an open contact is an alarm, after about 200 ms; it stays on until staff reset it): mute the film sound, bring the house lights to full, pause the film, show a message on the screen and on every smartphone, and play a short recorded message on every LE Audio broadcast and in the smartphone app. It works alongside the venue's own fire safety and never replaces it
- No processor and no software on the board: the Hub's main processor runs everything
- Pairs with Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same circuit), not with v1.0.0-rc.1; in the case it takes the back panel CASE-BP-DE9C-MP of the case set v1.0.0-rc.3 in [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure). What changed since v1.0.0-rc.1 is in the [changelog](hall-board/CHANGELOG.md)

**Documents:** [product brief](hall-board/docs/INC-HALL-PB_r3.1_EN.pdf), [datasheet](hall-board/docs/INC-HALL-DS_r3.1_EN.pdf), [design report](hall-board/docs/INC-HALL-AR_r3.1_EN.pdf), [test plan](hall-board/docs/INC-HALL-TP_r3.1_EN.pdf), [build guide](hall-board/docs/INC-HALL-BG_r3.1_EN.pdf), [schematic](hall-board/schematic/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_SCH.pdf) and [3D model](hall-board/3d/) (STEP in a zip). Order files (Gerber, BOM, placement) are in [`hall-board/manufacturing/`](hall-board/manufacturing/).

**Clickable parts list:** [Inclusia_HALL_Board_v1.0.0-rc.2_20261224_iBOM.html.zip](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/download/hall-board-v1.0.0-rc.2/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_iBOM.html.zip) (23.6 MB, attached to release hall-board-v1.0.0-rc.2): unzip it and open the page in a desktop browser to find each part on the board.

**Version v1.0.0-rc.1:** its files, and its clickable parts list, stay in [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1).

![Four labelled views of the HALL Board, a green circuit board 79.4 by 56.78 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. HALL Board v1.0.0-rc.2, the top side from above, at a slight angle: isolated DMX512 out, RS-232 on a DE-9 connector, two relays. Labels: “DMX512 out, venue lights” at a white connector and “RS-232, projector” at the metal DE-9 socket. 2. Venue connectors, at an angle: relay contacts, RS-232 and alarm inputs at the rear, DMX512 out at the side. Labels: “Contact inputs, e.g. fire alarm” and “Relay contacts” at two green screw-terminal blocks, “RS-232” at the DE-9 socket and “DMX512 out” at the white connector. 3. Two relays, close up: two white relays that switch venue signals, such as a “show running” lamp; extra-low voltage only. 4. Contact inputs, close up: “Mode headers”, gold pin headers that set each input to a dry contact or an outside voltage of 5 to 24 V, next to the green “Contact inputs” terminal block.](images/hall-board.jpg)

*HALL Board v1.0.0-rc.2, a computer image made from its order files, not a photograph. The small jumper caps for the pin headers are not shown. The contact inputs work alongside the venue's own fire safety and never replace it.*

### S31 Card v1.0.0-rc.1

**Key Specifications**

- Bluetooth® LE Audio broadcast for Auracast™-ready receivers: **8 named broadcasts with the standard two S31 Cards (calculated); more S31 Cards add more**
- 2 named broadcasts per ESP32-S31, 2 S31 modules per S31 Card, LC3 24 kHz mono, individual QR codes
- Measured on the Inclusia Hub development prototype (Waveshare ESP32-P4-Module-DEV-KIT and Espressif ESP32-S31 boards): 4 versions as Bluetooth® LE Audio broadcasts at the same time (international mix, Greek dub, audio description, children's version) from a single ESP32-S31 radio, in 2 broadcasts with 2 versions each

The S31 Card is the radio card of the Inclusia Hub. It sends the film's sound to the audience's own earbuds, hearing aids and smartphones, so that each person chooses their own language or the audio description track, or hears the film more clearly without the echo of the hall. There is no pairing and no limit on listeners.

- Board: 65.0 × 100.0 × 1.6 mm, **4 layers**, **ENIG**, 116 parts placed by **JLCPCB PCBA** plus 2 radio modules; plugs into a Hub slot
- Radio band: 2402–2480 MHz, for Auracast™-ready earbuds, hearing aids and smartphones
- The 2 radio modules are fitted by hand: the Inclusia S31 module (with a 2.4 GHz amplifier) or the Espressif ESP32-S31-WROOM-3U, with the same footprint and pins
- Each module has its own u.FL antenna socket; a thin cable runs to an antenna socket on the back of the Hub
- Audio from the Hub over two TDM buses; 8 channels × 16 bit, 6.144 MHz bit clock
- Power from the slot's 5 V: 0.425 A busy, 0.634 A peak per card (calculated); the USB-C port is for bench work only
- Keeps the radios quiet after every start until the Hub says "go"

**Documents:** [product brief](s31-card/docs/INC-S31-PB_r1.7_EN.pdf), [datasheet](s31-card/docs/INC-S31-DS_r1.7_EN.pdf), [design report](s31-card/docs/INC-S31-AR_r1.7_EN.pdf), [test plan](s31-card/docs/INC-S31-TP_r1.7_EN.pdf), [build guide](s31-card/docs/INC-S31-BG_r1.7_EN.pdf), [schematic](s31-card/schematic/Inclusia_S31_Card_v1.0.0-rc.1_SCH.pdf) and [3D model](s31-card/3d/) (STEP in a zip). Order files (Gerber, BOM, placement) are in [`s31-card/manufacturing/`](s31-card/manufacturing/).

**Clickable parts list:** [Inclusia_S31_Card_v1.0.0-rc.1_iBOM.html.zip](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/download/v1.0.0-rc.1/Inclusia_S31_Card_v1.0.0-rc.1_iBOM.html.zip) (21.4 MB, attached to release v1.0.0-rc.1): unzip it and open the page in a desktop browser to find each part on the board.

![Four labelled views of the S31 Card, a green circuit board 65 by 100 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. S31 Card v1.0.0-rc.1, at an angle: a plug-in card with two ESP32-S31 radios for LE Audio broadcast. Labels: “USB-C service port” at the far end and “Slot connector to the Motherboard” at the row of 40 gold pins. 2. Top side, from above at a slight angle: the two square silver modules one above the other; the modules are shown as ESP32-S31-WROOM-3U, and the card also takes the Inclusia S31 module. 3. Two radio modules, close up: “Radio modules, fitted by hand”, and “Antenna outputs (u.FL)” at a small socket on each module; short cables lead from there to the back panel (SMA). 4. Underside: no parts, white printed text, a QR code and a test-point table; the 2 × 20 slot connector carries 5 V, two TDM audio buses and the serial link.](images/s31-card.jpg)

*S31 Card v1.0.0-rc.1 with Espressif ESP32-S31-WROOM-3U modules, a computer image made from its design files, not a photograph.*

### P4 Card v1.0.0-rc.2

**Key Specifications**

- Encoder build (two ESP32-P4 modules, slot S4): compresses up to 16 audio streams to Opus for listening on smartphones
- Screen build (one module, slot S3): designed to drive the 8-inch DSI touch screen and to read the infrared receiver
- Combined build (slot S4): the screen on module 1 and up to 16 streams on module 2 (designed for this; offered only after the bench heat runs)

The P4 Card is one plug-in card design with three uses in the Inclusia Hub. As the encoder, it prepares the film's sound, every language and audio description track, for the audience's smartphones. As the screen build, it runs the Hub's 8-inch touch screen and reads the infrared remote receiver. The combined build does both on one card.

- Board: 65.0 × 100.0 × 1.6 mm, **6 layers**, **ENIG**, **controlled impedance** (DSI and USB pairs), **via-in-pad (POFV)**, 228 parts fitted by **JLCPCB PCBA**, all on the top side (59 BOM lines, 27 JLCPCB Extended part codes); plugs into a Hub slot
- One bare board and one parts list for all three builds. One or two Waveshare ESP32-P4-Core-32MB modules (U201, U301; ESP32-P4 chip revision v3.1 or later) are fitted by hand, with solder paste on every pad of the bare gold lands
- New in rc.2: extra display connector J605; card monitors on the slot ID bus (current per module, panel feed voltage, temperature); panel eFuse with a backup over-voltage cut-off; slot 5 V priority over the bench USB-C; a gate that keeps the slot lines away from an unpowered module 2; a ready line (INT_N) from both modules. What changed since v1.0.0-rc.1 is in the [changelog](p4-card/CHANGELOG.md)
- Power from the slot's 5 V: encoder build about 0.53 A busy and 0.7 A peak (estimated); lasting current at most 0.56 A by a firmware heat rule, with the card pressed by its spring strip and the faster fan (calculated). Combined build: peak about 0.7 to 0.75 A or more (estimated) against the slot's 0.85 to 1.17 A current limit; card heat about 3.5 to 3.8 W (estimated)
- Panel feed from the P7 lead (J601): at most 0.8 A in total in normal use, a firmware budget rule; eFuse limit 1.31 to 1.69 A (calculated)
- Fit or remove the card only with the box off and the power plug out. Bench supply on J601: 5.0 V with a 5.5 V limit; the card's own cut-off (6.07 to 6.63 V, calculated) is only a backup above the panel regulator's 6.0 V rating
- J605 pin 1 carries 5 V: connect only a display that takes 5 V and 3.3 V signals, at most 0.23 A (calculated)
- No PC on the bench USB-C port J401 while the card is in a powered Hub until bench step T12.3 has passed. Check + and − of the P7 lead and the screen lead with a meter
- Pairs with Motherboard v1.0.0-rc.2 and v1.0.0-rc.3; fits every card slot S1 to S7. On these Motherboards the P7 port also feeds the HALL Board and the front board: a screen overload (about 2.09 A against the port's 1.91 A minimum, calculated and estimated) can switch the port off
- No radio on this card

**Documents:** [product brief](p4-card/docs/INC-P4-PB_r2.2_EN.pdf), [datasheet](p4-card/docs/INC-P4-DS_r2.2_EN.pdf), [design report](p4-card/docs/INC-P4-AR_r2.2_EN.pdf), [test plan](p4-card/docs/INC-P4-TP_r2.2_EN.pdf), [build guide](p4-card/docs/INC-P4-BG_r2.2_EN.pdf), [schematic](p4-card/schematic/Inclusia_P4_Card_v1.0.0-rc.2_SCH.pdf) and [3D model](p4-card/3d/) (STEP in a zip, without the two modules). Order files (Gerber, BOM, placement) are in [`p4-card/manufacturing/`](p4-card/manufacturing/).

**Version v1.0.0-rc.1:** its files stay in [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1), with its clickable parts list [Inclusia_P4_Card_v1.0.0-rc.1_iBOM.html.zip](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/download/v1.0.0-rc.1/Inclusia_P4_Card_v1.0.0-rc.1_iBOM.html.zip) (21.3 MB), which shows the v1.0.0-rc.1 board only: unzip it and open the page in a desktop browser.

![Four labelled views of the P4 Card, a green circuit board 65 by 100 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. P4 Card v1.0.0-rc.2, at an angle: 6 layers, one design for encoder, screen and combined builds. Labels: “Two ESP32-P4 modules, fitted by hand” at two square silver modules on blue carrier boards, and “Slot connector to the Motherboard” at the row of gold pins. 2. Screen and service end, close up: “Extra small display” at a white connector, “USB-C service port”, and “Screen cable” at a flat-cable connector; in the screen build, one module drives the 8-inch touch screen. 3. Two processor modules, close up, labelled “ESP32-P4 modules”: in the encoder build they prepare up to 16 audio streams for smartphones (planned). 4. Slot connector, close up: the “40-pin slot connector”, whose gold pins carry power, sound and control to and from the Motherboard.](images/p4-card.jpg)

*P4 Card v1.0.0-rc.2, a computer image made from its design files, not a photograph.*

### Audio IN Card v1.0.0-rc.1

**Key Specifications**

- 3 balanced XLR inputs with 48 V phantom power

The Audio IN Card brings live voices and line sound into the Inclusia Hub. An audio describer for blind and partially sighted people, an interpreter or a presenter speaks into a microphone, or a mixing desk sends its sound; the card passes it to the Hub, which sends it to every listener's headphones, hearing aids or earbuds.

- Board: 65.0 × 100.0 × 1.6 mm, **4 layers**, **ENIG**, top-side **JLCPCB PCBA**, plugs vertically into a motherboard slot
- The XLR inputs are on the back panel, for microphones or line sound up to +24 dBu, with a relay-switched pad per input
- Phantom power is switched on per input, one input at a time, by the Hub; the firmware turns it off after any reset
- 1 headset microphone input with microphone bias
- TI TLV320ADC5140 four-channel converter; TDM digital audio out to the motherboard
- Power from the slot: 5 V, plus 12 V for phantom power only, behind its own electronic fuse
- Phantom-power lights next to the XLR sockets

**Documents:** [product brief](audio-in-card/docs/INC-AIN-PB_r1.7_EN.pdf), [datasheet](audio-in-card/docs/INC-AIN-DS_r1.7_EN.pdf), [design report](audio-in-card/docs/INC-AIN-AR_r1.7_EN.pdf), [test plan](audio-in-card/docs/INC-AIN-TP_r1.7_EN.pdf), [build guide](audio-in-card/docs/INC-AIN-BG_r1.7_EN.pdf), [schematic](audio-in-card/schematic/Inclusia_Audio_IN_Card_v1.0.0-rc.1_SCH.pdf) and [3D model](audio-in-card/3d/) (STEP in a zip). Order files (Gerber, BOM, placement) are in [`audio-in-card/manufacturing/`](audio-in-card/manufacturing/).

**Clickable parts list:** [Inclusia_Audio_IN_Card_v1.0.0-rc.1_iBOM.html.zip](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/download/v1.0.0-rc.1/Inclusia_Audio_IN_Card_v1.0.0-rc.1_iBOM.html.zip) (25.8 MB, attached to release v1.0.0-rc.1): unzip it and open the page in a desktop browser to find each part on the board.

![Four labelled views of the Audio IN Card, a green circuit board 65 by 100 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. Audio IN Card v1.0.0-rc.1, at an angle: 65 × 100 mm, 4 layers; it brings live voices and line sound into the Hub. Labels: “48 V phantom supply” at a large black coil and “Slot connector to the Motherboard” at the row of gold pins. 2. Inputs and pads, close up: “Headset microphone” and “Three XLR inputs (back panel)” at white connectors, and “Pad relays” at black relays behind them; for microphones or a mixing desk, a relay lowers the level of loud line sound. 3. Converter, close up: “4-channel converter (TI TLV320ADC5140)” at a small square chip and “Slot connector” at the gold pins; it turns the four inputs into digital sound for the Motherboard (TDM). 4. Top side, from above at a slight angle: every part is on this side; the 12 V supply is used only for phantom power.](images/audio-in-card.jpg)

*Audio IN Card v1.0.0-rc.1, a computer image made from its design files, not a photograph.*

### Audio OUT Card v1.0.0-rc.1

**Key Specifications**

- 8 balanced XLR outputs

The Audio OUT Card sends the sound of the Inclusia Hub out of the box. It turns eight channels from the Hub into eight balanced line outputs for amplifiers, hearing-loop drivers, assistive-listening transmitters or a mixing desk, so audio description, interpretation and the film sound each reach the people who use them; the operator checks the sound on headphones. Every output stays muted by hardware until the Hub switches it on, and the Hub also mutes digitally for full silence.

- Board: 65.0 × 100.0 × 1.6 mm, **6 layers**, gold-flash (**ENIG**) finish, **via-in-pad (POFV)**, 422 parts, top-side **JLCPCB PCBA**, plugs vertically into motherboard slot S2 (default); S4 or S6 also work once their 12 V jumper is fitted
- Line outputs on the back panel: target +15 dBu at full digital level into a 10 kΩ line input (calculated +15.24 dBu into 10 kΩ, +15.39 dBu unloaded)
- 1 operator headphone output to the headset jack on the left wall, same sound as outputs 7 and 8; volume set by the Hub: starts at −12 dB and stays at −12 dB or lower until the temperature of the headphone amplifier is measured
- TI PCM1690 eight-channel digital-to-analogue converter; TDM digital audio in from the motherboard (8 channels, 24-bit, 48 kHz)
- Muted by hardware: 18 photorelay switches, open (muted) without power; all outputs mute again if the 12 V supply falls below 9.80–10.60 V
- Designed to survive 48 V phantom power plugged into an output by mistake (calculated)
- Power from the slot: 12 V, about 212 mA busy and 343 mA worst case (calculated), and 5 V; an ID memory tells the Hub what the card needs

**Documents:** [product brief](audio-out-card/docs/INC-AOUT-PB_r1.5_EN.pdf), [datasheet](audio-out-card/docs/INC-AOUT-DS_r1.5_EN.pdf), [design report](audio-out-card/docs/INC-AOUT-AR_r1.5_EN.pdf), [test plan](audio-out-card/docs/INC-AOUT-TP_r1.5_EN.pdf), [build guide](audio-out-card/docs/INC-AOUT-BG_r1.5_EN.pdf), [schematic](audio-out-card/schematic/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_SCH.pdf) and [3D model](audio-out-card/3d/) (STEP in a zip). Order files (Gerber, BOM, placement) are in [`audio-out-card/manufacturing/`](audio-out-card/manufacturing/).

**Clickable parts list:** [Inclusia_Audio_OUT_Card_v1.0.0-rc.1_iBOM.html.zip](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/download/v1.0.0-rc.1/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_iBOM.html.zip) (23.8 MB, attached to release v1.0.0-rc.1): unzip it and open the page in a desktop browser to find each part on the board.

![Four labelled views of the Audio OUT Card, a green circuit board 65 by 100 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. Audio OUT Card v1.0.0-rc.1, at an angle: 65 × 100 mm, 6 layers; eight balanced line outputs and a headphone output. Labels: “Eight outputs to the XLR sockets” at white connectors along the far edge and “Slot connector to the Motherboard” at the row of gold pins. 2. Eight-channel converter, close up: “Converter (TI PCM1690)” at a black chip and “Slot connector” at the gold pins; it turns eight digital channels from the Hub into analogue sound. 3. Output channels, close up: “Mute switches (photorelays)” and “Line driver, one per channel” at rows of small black parts; every output stays muted by hardware until the Hub switches it on. 4. Operator headphones, close up: “Headphone amplifier” at a small chip, and “To the headset jack” at a white connector near two silver capacitors; the operator can listen to outputs 7 and 8.](images/audio-out-card.jpg)

*Audio OUT Card v1.0.0-rc.1, a computer image made from its design files, not a photograph.*

### Motherboard v1.0.0-rc.3

**Key Specifications**

- One processor for the whole Hub: an ESP32-P4 module (Waveshare ESP32-P4-Core-32MB), fitted by hand after assembly
- 7 card slots in the Raspberry Pi 40-pin order, all with the same signals, each with its own switched 5 V, 3.3 V and 12 V
- 3 digital audio buses (TDM A, B and C) to the cards
- 2 power inputs: a DC barrel jack and USB-C Power Delivery (20 V)
- Ethernet 10/100 (RJ45), 3 USB-A ports, USB-C service port and microSD

The Motherboard is the main board of the Inclusia Hub and joins all the other boards and cards. It lies at the bottom of the box: the Power Board plugs into its side, the cards stand in its seven slots, and the HALL Board sits above its rear part. It carries the sound between the cards, so one soundtrack can go to many listeners at once, and it powers and watches every card.

- Board: 185.2 × 125.78 × 1.6 mm, **8 layers**, **ENIG**, **via-in-pad (POFV)**, 1,009 part positions, 942 parts placed by **JLCPCB PCBA** on the top side
- The two power inputs feed the Power Board, which returns eight 5 V ports and one 12 V port through a 40-pin header
- A card's signal lines stay switched off until the processor has read what the card is; five current and voltage monitors watch the supplies
- 3.3 V per slot: up to 0.5 A in slots 4 and 6, up to 0.1 A in the others, including the board's own buffers in that slot; 12 V goes to a card only when its jumper is fitted
- 3 USB-A ports with their own 5 V converter: 2.5 A in all for long use, up to 2 A on port 1
- 3-port network switch: the network socket at the back, a second socket inside the box and the processor
- USB-C service port at the back: a laptop reaches the processor's console and its USB port through a USB hub on the board
- Fan controller with temperature sensors; a front-panel header; a plug for extra I²C sensors
- Works with the HALL Board v1.0.0-rc.2. The case set v1.0.0-rc.3 in [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure) fits it
- Status: release candidate v1.0.0-rc.3

**Files:** [schematic](motherboard/schematic/Inclusia_Motherboard_v1.0.0-rc.3_SCH.pdf), manufacturing files (Gerber, BOM, placement) in [`motherboard/manufacturing/`](motherboard/manufacturing/), [what to know before you order or fit parts](motherboard/README.md#before-you-order-or-fit-parts) and the [changelog](motherboard/CHANGELOG.md). The documents and the 3D model of the earlier Motherboard are in [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/motherboard) and describe that board only.

![Four labelled views of the Motherboard, a green circuit board 185.2 by 125.78 millimetres, in a row, each on a light grey table, with a title and a two-line caption. 1. Motherboard v1.0.0-rc.3, the top side from above at a slight angle, with “Seven card slots”, long black sockets side by side, and the “ESP32-P4 module”; the caption reads: 24 V jack or USB-C 20 V input; full load needs a 24 V supply of 75 W or more. 2. Rear sockets, close up: “Ethernet”, “microSD” and “USB-A”; the rear edge holds Ethernet, microSD, three USB-A, two USB-C and the 24 V input. 3. Card slots, close up: “40-pin card slots”; every slot has its own switched 5 V, 3.3 V and 12 V supply. 4. Power Board connector, close up: “ESP32-P4 module”, and “To Power Board” at a row of 40 gold pins that link the Motherboard to the Power Board.](images/motherboard.jpg)

*Motherboard v1.0.0-rc.3 (185.2 × 125.78 mm, 8 layers), a computer image made from its design files, not a photograph. The processor module is fitted by hand.*

### Synchronisation and Latency

Over a two-hour film, an uncorrected 20–50 ppm crystal mismatch drifts by 140–360 ms—easily noticeable on lip-sync. Inclusia handles every clock boundary explicitly:

- **Laptop → Hub (USB):** USB Audio Class 2 asynchronous feedback makes the laptop track the hub's master clock.
- **Hub → Radios (I²S):** the central ESP32-P4 drives I²S from its audio PLL and inserts digital silence if USB drops.
- **Radios → Listeners (Bluetooth):** each ESP32-S31 runs a drift controller on its input buffer, measuring the hub-to-Bluetooth clock offset and slipping single samples with a crossfade.
- **Hub → Smartphones (Ethernet → 5 GHz Wi-Fi AP):** EcoFrames Listen plays each packet at the shared presentation time minus its own output latency and corrects its own clock drift.

**One presentation time:** every output is held to one shared presentation time (800 ms). The hub delays the LE Audio broadcast feed by that time minus its own path latency (USB buffer, I²S DMA, drift buffer, LC3 frame and look-ahead, encoding and radio slot, RF transmission and presentation delay: **135.5 ms, a fixed set value**), smartphones play at the same moment minus their own output latency, and Show Player shows the picture in step. Bench result: listeners within about 20 ms of the hall sound (LE Audio broadcast +12 to +21 ms; Bluetooth headset +17 to +19 ms with Sound timing set to Earlier −40); over a 2-hour film the smartphone-stream delay moved by only 0.26 ms.

### Radio Architecture & Coexistence

- **Separate named broadcasts:** each S31 module transmits 2 named broadcasts with one version each (e.g., `"Cinema EL"`, `"Cinema AD"`). Testing on the Inclusia Hub development prototype revealed that some smartphones collapse nested multi-stream broadcasts under one name and play only one track, making separate named broadcasts essential.
- **Hearing-aid compatibility:** LC3 at 24 kHz mono is the mandatory baseline every Auracast™ receiver—including hearing aids—must decode, and it keeps 2.4 GHz airtime comfortable in crowded auditoriums.
- **Clean 2.4 GHz coexistence:** the hub has no internal Wi-Fi radio (smartphone streams exit over wired Ethernet to the venue's 5 GHz AP), the S31 Cards sit physically separated from processors and DC-DC converters, and external rear-panel antennas can be mounted above head height (≥ 1.8 m) via extension cables.

*Bluetooth® and Auracast™ are trademarks of Bluetooth SIG, Inc. This open-source project is not qualified or licensed by the Bluetooth SIG.*

---

## Field Test: 12th Peloponnisos International Documentary Film Festival

![Photos from the 12th Peloponnisos International Documentary Film Festival: a full hall of about 250 people; audience members putting on headphones to choose their own sound; the screen and antennas of the development prototype on the balcony above the hall; and the projection booth with the Show Player Windows software on a laptop next to the projector and mixer](images/festival-field-test.jpg)

Lab tests prove timing; a full hall is the real test. From **20 to 29 November 2026**, the Inclusia Hub development prototype, with the Show Player Windows software and the EcoFrames Listen Android app, ran live at the **12th Peloponnisos International Documentary Film Festival**—**137 films**, **up to 250 people** in the hall, with Greek dubbing and audio description prepared locally. The problems the daily show logs recorded were analysed, and the fixes went into new Show Player versions between festival days; the field records are in our [test report](docs/INC-HUB-TR-001_r1.1_EN.pdf) (pages 185–186). The Rev 1 custom boards turn that development prototype into a rugged, replicable booth unit.

---

## How We Used AI, and How We Check It

EcoFrames is a small non-profit organisation, and we say openly how this work was made. The design, testing, analysis and documentation of the Inclusia Hub were carried out with the help of generative AI models (Anthropic Claude; Google Gemini for some reviews), working as design, test, review and documentation assistants under the direction of Kyriakos Liarakos, who decided every design choice and takes responsibility for the content. Bench measurements were made on the Inclusia Hub development prototype; each record says how.

| Role | Who |
|---|---|
| Authors (creator) | Inclusia Hub design team (AI-assisted, see the statement above) |
| Reviewers | Sophia Papachristou, independent review (AI-assisted, see the statement above) |
| Approved by | Kyriakos Liarakos (project owner) |
| Legal owner | EcoFrames non-profit organisation (Greece) |

How we check the work:

- **Checked by tools, not by trust:** scripts recalculate each design from its own files. On the Power Board, 305 automated checks ran, and a mutation test proved the checks work: all 8 deliberately planted faults were caught.
- **Inspected separately:** each of the six boards had its design files inspected against the Motherboard and the datasheets by a separate inspector, also AI-assisted, that works apart from the design and only from its files; the findings and fixes are in each board's design report.
- **Open for anyone to check:** the schematics, order files, parts lists, design reports and test plans of the six boards are public (linked under each board above).
- **Proof on the bench:** each of the six boards has a published step-by-step test plan whose pass limits trace back to a calculation, a simulation or a datasheet. No custom board has been measured on the bench yet. Our [test report](docs/INC-HUB-TR-001_r1.1_EN.pdf) describes these checks in section 3.5 (page 12). So far it holds 159 bench tests on the Inclusia Hub development prototype, 41 automated checks on a PC, 31 simulations and calculations, 29 design reviews and inspections, 29 app tests and 6 records from festival screenings; 125 checks are still to run.

---

## Manufacturing: The JLC Ecosystem (Rev 1, for Spark 2027)

Every part of the Hub, from the circuit boards to the case, is designed to be made with JLC services. The six released boards and the case can be ordered from the open files listed under [Open Source](#open-source-replicability--licence).

- **Circuit boards (JLCPCB):** seven board designs with 4 to 8 layers; ENIG gold finish for the fine-pitch chips, lead-free HASL on the Power Board, via-in-pad filled and capped (POFV) on the dense 6-layer cards, and controlled impedance for the P4 Card's screen and USB lines.
- **Assembly (JLCPCB PCBA):** parts from **LCSC**, fitted in the factory with Economic or Standard assembly; the 2 × 8 socket under the HALL Board is fitted by hand.
- **Case (JLCCNC):** CNC-machined aluminium, black anodised.
- **Inside parts (JLC3DP):** 3D-printed brackets, clips, light-pipe holders and screen clamps.

The layers, finish and parts of each board are under [Design Details](#design-details-modular-hardware-designed-in-easyeda-pro).

### How to Order

> **Before you order:** every board and the case are release candidates (v1.0.0-rc.1; the HALL Board and the P4 Card v1.0.0-rc.2; the Motherboard and the case set v1.0.0-rc.3),
> under development. For the Motherboard, first read
> [what to know before you order or fit parts](motherboard/README.md#before-you-order-or-fit-parts). The HALL Board v1.0.0-rc.2
> pairs with Motherboard v1.0.0-rc.2 and v1.0.0-rc.3 (same circuit); the v1.0.0-rc.1 HALL files stay in
> [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/hall-board). The P4 Card v1.0.0-rc.2 pairs with Motherboard
> v1.0.0-rc.2 and v1.0.0-rc.3; its two modules are fitted by hand, with solder paste on every pad (see its
> [build guide](p4-card/docs/INC-P4-BG_r2.2_EN.pdf)); the v1.0.0-rc.1 P4 files stay in
> [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/p4-card). You order at your own risk (see the [licence](LICENSE)).

**Boards, at JLCPCB (PCB and assembly):**

1. Open the [JLCPCB quote page](https://cart.jlcpcb.com/quote) and upload the board's Gerber zip.
2. Set the layers, thickness and surface finish that the board's section under [Design Details](#design-details-modular-hardware-designed-in-easyeda-pro) and its datasheet give.
3. Turn on PCB Assembly, upload the board's BOM and CPL, and click "Process BOM&CPL".
4. Before you pay, check that every part matched its LCSC number and that every part sits and turns right in the placement preview.

<a id="what-each-board-folder-holds"></a>In the table, each board turns once in about 8 seconds; if your system asks
for reduced motion, you see a still picture instead. The pictures are computer images made from the boards'
design files, not photographs; colour is approximate, some part shapes are simplified, and each board is scaled
to fill its picture. A click on a picture or on a board's name opens the board's folder. Every folder holds
the board's schematic and order files; every folder but `motherboard/` also holds its five documents and its 3D
model (STEP, in a zip in its `3d/` folder).

<table>
<tr><th width="150">Turning picture</th><th>Board</th><th width="110">Code</th><th>Gerber</th><th>Parts list (BOM)</th><th>Placement (CPL)</th></tr>
<tr><td><a href="power-board/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/power-board.jpg"><img src="images/turning/power-board.gif" width="120" alt="Power Board v1.0.0-rc.1, a square green board full of small parts, with a long black socket on one edge, two black power connectors at a corner and several round silver capacitors. Opens the board's folder."></picture></a></td><td><a href="power-board/">Power Board</a><br>v1.0.0-rc.1</td><td>INC-PWR</td><td><a href="power-board/manufacturing/Inclusia_Power_Board_v1.0.0-rc.1_GERBER.zip">Gerber</a></td><td><a href="power-board/manufacturing/jlcpcb/Inclusia_Power_Board_v1.0.0-rc.1_JLCPCB-BOM.csv">BOM</a></td><td><a href="power-board/manufacturing/jlcpcb/Inclusia_Power_Board_v1.0.0-rc.1_JLCPCB-CPL.csv">CPL</a></td></tr>
<tr><td><a href="hall-board/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/hall-board.jpg"><img src="images/turning/hall-board.gif" width="120" alt="HALL Board v1.0.0-rc.2, a small green board with a nine-pin metal socket between two green screw-terminal blocks along one edge, and two white relays behind them. Opens the board's folder."></picture></a></td><td><a href="hall-board/">HALL Board</a><br>v1.0.0-rc.2</td><td>INC-HALL</td><td><a href="hall-board/manufacturing/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_GERBER.zip">Gerber</a></td><td><a href="hall-board/manufacturing/jlcpcb/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_JLCPCB-BOM.csv">BOM</a></td><td><a href="hall-board/manufacturing/jlcpcb/Inclusia_HALL_Board_v1.0.0-rc.2_20261224_JLCPCB-CPL.csv">CPL</a></td></tr>
<tr><td><a href="s31-card/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/s31-card.jpg"><img src="images/turning/s31-card.gif" width="120" alt="S31 Card v1.0.0-rc.1, a green card with two large metal-covered modules next to a double row of gold pins, and one USB-C socket at the other end. Opens the board's folder."></picture></a></td><td><a href="s31-card/">S31 Card</a><br>v1.0.0-rc.1</td><td>INC-S31</td><td><a href="s31-card/manufacturing/Inclusia_S31_Card_v1.0.0-rc.1_GERBER.zip">Gerber</a></td><td><a href="s31-card/manufacturing/jlcpcb/Inclusia_S31_Card_v1.0.0-rc.1_JLCPCB-BOM.csv">BOM</a></td><td><a href="s31-card/manufacturing/jlcpcb/Inclusia_S31_Card_v1.0.0-rc.1_JLCPCB-CPL.csv">CPL</a></td></tr>
<tr><td><a href="p4-card/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/p4-card.jpg"><img src="images/turning/p4-card.gif" width="120" alt="P4 Card v1.0.0-rc.2, a green card with two square metal-covered modules, a double row of gold pins at one end and small sockets at the other end. Opens the board's folder."></picture></a></td><td><a href="p4-card/">P4 Card</a><br>v1.0.0-rc.2</td><td>INC-P4</td><td><a href="p4-card/manufacturing/Inclusia_P4_Card_v1.0.0-rc.2_GERBER.zip">Gerber</a></td><td><a href="p4-card/manufacturing/jlcpcb/Inclusia_P4_Card_v1.0.0-rc.2_JLCPCB-BOM.csv">BOM</a></td><td><a href="p4-card/manufacturing/jlcpcb/Inclusia_P4_Card_v1.0.0-rc.2_JLCPCB-CPL.csv">CPL</a></td></tr>
<tr><td><a href="audio-in-card/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/audio-in-card.jpg"><img src="images/turning/audio-in-card.gif" width="120" alt="Audio IN Card v1.0.0-rc.1, a green card full of small parts, with a row of white sockets along one long edge, black square parts, round silver capacitors and gold pins at one end. Opens the board's folder."></picture></a></td><td><a href="audio-in-card/">Audio IN Card</a><br>v1.0.0-rc.1</td><td>INC-AIN</td><td><a href="audio-in-card/manufacturing/Inclusia_Audio_IN_Card_v1.0.0-rc.1_GERBER.zip">Gerber</a></td><td><a href="audio-in-card/manufacturing/jlcpcb/Inclusia_Audio_IN_Card_v1.0.0-rc.1_JLCPCB-BOM.csv">BOM</a></td><td><a href="audio-in-card/manufacturing/jlcpcb/Inclusia_Audio_IN_Card_v1.0.0-rc.1_JLCPCB-CPL.csv">CPL</a></td></tr>
<tr><td><a href="audio-out-card/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/audio-out-card.jpg"><img src="images/turning/audio-out-card.gif" width="120" alt="Audio OUT Card v1.0.0-rc.1, a green card with long rows of small black chips, a row of white sockets along one long edge and gold pins at one end. Opens the board's folder."></picture></a></td><td><a href="audio-out-card/">Audio OUT Card</a><br>v1.0.0-rc.1</td><td>INC-AOUT</td><td><a href="audio-out-card/manufacturing/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_GERBER.zip">Gerber</a></td><td><a href="audio-out-card/manufacturing/jlcpcb/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_JLCPCB-BOM.csv">BOM</a></td><td><a href="audio-out-card/manufacturing/jlcpcb/Inclusia_Audio_OUT_Card_v1.0.0-rc.1_JLCPCB-CPL.csv">CPL</a></td></tr>
<tr><td><a href="motherboard/"><picture><source media="(prefers-reduced-motion: reduce)" srcset="images/turning/motherboard.jpg"><img src="images/turning/motherboard.gif" width="120" alt="Motherboard v1.0.0-rc.3, a wide green board with seven long black card slots side by side, a square metal-covered module, and sockets for network, USB and power along one edge. Opens the board's folder."></picture></a></td><td><a href="motherboard/">Motherboard</a><br>v1.0.0-rc.3<br>README, schematic PDF, BOM, CPL and Gerber files only.<br><a href="motherboard/README.md#before-you-order-or-fit-parts">Read before you order</a></td><td>INC-MB</td><td><a href="motherboard/manufacturing/Inclusia_Motherboard_v1.0.0-rc.3_GERBER.zip">Gerber</a></td><td><a href="motherboard/manufacturing/jlcpcb/Inclusia_Motherboard_v1.0.0-rc.3_JLCPCB-BOM.csv">BOM</a></td><td><a href="motherboard/manufacturing/jlcpcb/Inclusia_Motherboard_v1.0.0-rc.3_JLCPCB-CPL.csv">CPL</a></td></tr>
</table>

The BOM and CPL files in each `manufacturing/jlcpcb/` folder hold the same data as the order files one folder up, in one
format for every board: UTF-8 CSV with JLCPCB's column names. [`tools/make_jlcpcb_files.py`](tools/make_jlcpcb_files.py)
writes them, and the automatic checks keep them in step with the order files.

**Case, at JLCCNC and JLC3DP:** read the README of [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure) first: it lists the 18 parts of the
case set v1.0.0-rc.3, their material and the back panel your HALL Board needs. Each part has its own folder in
[`parts/`](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/tree/main/parts) there, with its STEP file, its drawing (PDF) and, for the printed parts, an STL file.
With the 7-inch screen, take the flat front [CASE-FP-7IN-FLAT v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/releases/tag/case-front-7in-flat-v1.0.0-rc.1) instead of the 8-inch front and its four clamps.
Machined parts: [JLCCNC quote page](https://jlccnc.com/cnc-machining-quote); printed parts:
[JLC3DP quote page](https://jlc3dp.com/3d-printing-quote).

---

## How to Join

- **Follow the project** on YouTube: [@inclusiahub](https://www.youtube.com/@inclusiahub), with captions and audio description.
- **Build, repair or adapt a Hub:** every file is open, here in this repository.
- **Tell us what your audience needs:** festivals, cinema clubs, schools, and organisations of disabled people are welcome to open an issue in this repository or write to info@ecoframes.gr.

---

## Open Source, Replicability & Licence

Inclusia Hub is released so any festival, cinema club, school, or municipality can build, repair, and adapt its own unit:

- **Hardware (schematics, PCBs; the case in its own repository):** CERN-OHL-S-2.0
- **Firmware:** Apache-2.0, on GitHub: [github.com/ecoframes-inclusia/inclusia-hub-firmware](https://github.com/ecoframes-inclusia/inclusia-hub-firmware)
- **Apps & tools:** MIT
- **Documentation & build guides:** CC BY-SA 4.0
- **Multilingual build videos (with audio description):** YouTube [@inclusiahub](https://www.youtube.com/@inclusiahub)

### Project Files

Every board folder except `motherboard/` holds the order files (Gerber, BOM, placement), the schematic, five documents (product brief, datasheet, design report, test plan, build guide) and the 3D model of the board. The table under [How to Order](#how-to-order) shows every board turning, with links to its folder and its order files.

- **Case:** in its own repository, [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure): the case set v1.0.0-rc.3 for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3, with the 8-inch screen. 18 parts, each in its own folder with its STEP file, drawing (PDF), STL file for the printed parts and description; the list of parts to buy, assembly notes, safety and mounting notes and pictures. Two back panels: one for the HALL Board v1.0.0-rc.2, one for v1.0.0-rc.1. For the 7-inch screen (Waveshare 7inch DSI LCD (H)) there is a separate flat front, [CASE-FP-7IN-FLAT v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/releases/tag/case-front-7in-flat-v1.0.0-rc.1). It takes the place of the 8-inch front and its four screen clamps. The fit comes from drawings; it was not measured on a real screen. Release candidate, under development. The earlier case (Rev O) for the Motherboard v1.0.0-rc.1, with its assembly guide, is its release [enclosure-v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/releases/tag/enclosure-v1.0.0-rc.1).
- **Changelog:** [CHANGELOG.md](CHANGELOG.md): what changed in this repository, and in which release.
- **Test report:** [INC-HUB-TR-001](docs/INC-HUB-TR-001_r1.1_EN.pdf) (PDF, 7.2 MB, 192 pages): every test, simulation and measurement record with its method and result; section 3.5 (page 12) explains how the results are checked.
- **Motherboard:** [`motherboard/`](motherboard/): the schematic (PDF), the order files (Gerber, BOM, placement) and what to know before you order. Release candidate v1.0.0-rc.3. The documents and the 3D model of the earlier version are in [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/tree/v1.0.0-rc.1/motherboard).
- **Clickable parts lists:** one per board, attached to [release v1.0.0-rc.1](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/v1.0.0-rc.1) (for the HALL Board v1.0.0-rc.2, to [release hall-board-v1.0.0-rc.2](https://github.com/ecoframes-inclusia/inclusia-hub-hardware/releases/tag/hall-board-v1.0.0-rc.2); the one for the P4 Card shows v1.0.0-rc.1) and linked under each board above. Each zip holds one HTML page made by EasyEDA's soldering-assistant viewer. Open it in a browser; it needs no installation. When opened, EasyEDA's viewer may try to contact EasyEDA servers (lceda.cn) to look up parts; the page works without them, also offline. The 3D shapes of purchased parts come from the EasyEDA/LCSC library and remain the property of their owners; our licence does not cover them. About 90–120 MB unpacked; best in a desktop browser.

**Schematics, Gerber files and parts lists** of each board are in its folder in this repository; the editable design is an EasyEDA Pro project that belongs to our OSHWLab project page.

### Hardware Licence Notice

© 2026 EcoFrames non-profit organisation and contributors. The board design files in this project are licensed under [CERN-OHL-S-2.0](https://ohwr.org/cern_ohl_s_v2.txt) (CERN Open Hardware Licence v2, Strongly Reciprocal); commercial use is allowed, and these terms apply where OSHWLab's standard statement on this page differs.

- **Source Location:** https://github.com/ecoframes-inclusia/inclusia-hub-hardware. Modified designs, and products made from them, must be released under the same licence with their complete source.
- **Names and logos:** "Inclusia", "Inclusia Hub" and "EcoFrames" and their logos are not licensed.

## Licences

| What | Licence |
|---|---|
| Hardware design files (schematics, PCB, BOM) | CERN-OHL-S-2.0 |
| Documents, images, videos | CC BY-SA 4.0 |
| Scripts in this repository | MIT |

Details: [LICENSES.md](LICENSES.md). Names and logo: [TRADEMARKS.md](TRADEMARKS.md). Credit: [ATTRIBUTION.md](ATTRIBUTION.md).
Vendor models and datasheets are not included; each board README lists where to get them.

## EasyEDA

Design professional PCBs directly in your browser with EasyEDA! https://easyeda.com/

EasyEDA Spark, PCB design competition: https://oshwlab.com/activities/easyeda-spark-2026

## Related
The firmware (Apache-2.0) is in a separate repository: [inclusia-hub-firmware](https://github.com/ecoframes-inclusia/inclusia-hub-firmware).

## Help and contact
[CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [CITATION.cff](CITATION.cff).

*EcoFrames is a non-profit organisation in Greece that runs an environmental, solar-powered cinema festival. Inclusia is our answer to one simple question: how can every person share the same film, together?*
