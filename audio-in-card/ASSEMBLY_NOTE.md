# Audio IN Card: assembly note

DRAFT 2026-12-16. Wording checked against `order_files/CPL_v3.csv` of the ordered set (rows D402, D432, D462: rotation 180).

**For assembly use the supplied placement file (`CPL_v3.csv`).** D402, D432 and D462 are rotated by 180° in it compared with the EasyEDA project: the manufacturer's part model for BAT46W needs that rotation. A placement file made again from the EasyEDA project source can put these three diodes the wrong way round.

Also: in the schematic, relays K501, K601 and K701 still carry the "DNP" mark of an earlier plan. The order BOM and placement file include them, so the manufacturer fits them. The order files win.
