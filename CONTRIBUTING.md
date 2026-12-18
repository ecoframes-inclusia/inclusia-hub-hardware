# Contributing

Thank you for helping. This project is run by EcoFrames non-profit organisation for accessible film screenings. The boards are
**release candidates, not yet delivered**; the project is under development: please read the README warning first.

## How to help
- **Questions, bugs, ideas:** open an issue. Say which board and which document revision (for example "Power Board v1.0.0-rc.1, AR r1.3").
- **Fixes to documents or files:** open a pull request. Keep it small: one topic per pull request.
- **Design review:** findings are very welcome. Please give the reference designator, the page or section, and the reasoning.
- **Safety problems** (mains, battery, heat, ESD): do not open a public issue first; follow [SECURITY.md](SECURITY.md).

## Rules for files
- English only in documents, code and comments.
- Use the official names: Power Board, HALL Board, S31 Card, P4 Card, Audio IN Card, Audio OUT Card, Motherboard (see NAMING.md).
- Never change ordered releases (Gerber, BOM, CPL of a placed order). Make a new revision instead.
- No third-party files you may not share: vendor models, datasheets, film clips, voice or music files, keys, passwords, tokens.
- No personal data, order numbers, prices or local file paths.

## Licence of your contribution (DCO)
You keep your copyright. By contributing you agree that your work is licensed under the licence of the part you change
(hardware CERN-OHL-S-2.0, firmware Apache-2.0, apps and tools MIT, documents CC BY-SA 4.0), and you confirm the
[Developer Certificate of Origin 1.1](https://developercertificate.org/). Add a sign-off to each commit:

    git commit -s -m "power-board: fix label of J3"

which adds `Signed-off-by: Your Name <you@example.org>`.

## Review
A maintainer of EcoFrames non-profit organisation reviews each pull request. Hardware changes also need a check by the board's maintainer.
Be kind: see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
