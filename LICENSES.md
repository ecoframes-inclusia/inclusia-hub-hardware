# Licence map

How each part of this repository is licensed.

| Path | Licence | Licence text |
|---|---|---|
| `*/manufacturing`, `*/schematic`, `*/3d` (design files we made: Gerber, BOM, CPL, schematics, STEP of our boards; the case is in [inclusia-hub-enclosure](https://github.com/ecoframes-inclusia/inclusia-hub-enclosure), under the same licence) | CERN-OHL-S-2.0 | `LICENSE` in each board folder (official text) |
| `*.md`, PDFs and images | CC BY-SA 4.0 | `LICENSES/CC-BY-SA-4.0.txt` (official text from creativecommons.org) |
| scripts in `*/src` | MIT | `LICENSES/MIT.txt` |

<!-- REUSE-IgnoreStart -->
Every board README carries the CERN-OHL-S "Source Location" line (this repository's URL) and the SPDX identifier,
for example `SPDX-License-Identifier: CERN-OHL-S-2.0` in text sources.
<!-- REUSE-IgnoreEnd -->

The same map, machine-readable, is in `REUSE.toml` ([REUSE](https://reuse.software)); the licence texts are in `LICENSES/`.

## Not covered by our licences (not in this repository)
Vendor 3D models, datasheets, module drawings and footprints made by others: see ATTRIBUTION.md. Names and logo: TRADEMARKS.md.

## Library parts
The 3D models (and the EasyEDA project, when it is added) contain symbols, footprints and part shapes from the EasyEDA/LCSC library. They keep
their own terms; our licence does not cover them (see ATTRIBUTION.md).
