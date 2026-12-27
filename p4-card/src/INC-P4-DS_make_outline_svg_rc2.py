# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""INC-P4-DS copy of make_outline_svg.py for P4 Card v1.0.0-rc.2. Inputs: the outline Gerber and drill files of
the rc.2 placement export (layout/rc2/snap/gerber_reopen2.zip, unzipped) and a CPL-like table made from the placement
snapshot (layout/rc2/snap/snap_reopen2_parts.json, see INC-P4-DS_snap2cpl.py). The drawing shows
placement only (no copper); the part positions are the same in the order files of 24 Dec 2026. The two module sites (U201, U301) are in the CPL but not placed by JLCPCB (hand-fitted).
Adapted from the S31 card script (which was adapted from the HALL board script).
Usage: py -3 make_outline_svg.py <gerber dir> <cpl csv> <out svg>"""
import csv, math, re, sys

gdir, cpl_path, out = sys.argv[1:4]
full_path = sys.argv[4] if len(sys.argv) > 4 else None

# outline: all D10 polygons of the outline layer (one rectangle, no cut-outs)
txt = open(f"{gdir}/Gerber_BoardOutlineLayer.GKO", encoding="utf-8").read()
segs, cur, ap = [], None, None
for line in txt.splitlines():
    m = re.match(r"G54D(\d+)\*", line)
    if m:
        ap = m.group(1); continue
    m = re.match(r"G01X(-?\d+)Y(-?\d+)D0([12])\*", line)
    if m:
        x, y = int(m.group(1)) / 1e5, int(m.group(2)) / 1e5
        if m.group(3) == "2":
            cur = [(x, y)]; segs.append((ap, cur))
        else:
            cur.append((x, y))
outline = [s for a, s in segs if a == "10"][0]
xs = [p[0] for p in outline]; ys = [p[1] for p in outline]
X0, X1, Y0, Y1 = min(xs), max(xs), min(ys), max(ys)
W, H = X1 - X0, Y1 - Y0


def drill(path):
    holes, tool, t = [], {}, None
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        m = re.match(r"T(\d+)C([\d.]+)", line)
        if m:
            tool[m.group(1)] = float(m.group(2)); continue
        m = re.match(r"T(\d+)$", line)
        if m:
            t = m.group(1); continue
        m = re.match(r"X([\d.]+)Y([\d.]+)(G85)?", line)
        if m and t:
            holes.append((float(m.group(1)), float(m.group(2)), tool[t], bool(m.group(3))))
    return holes


npth = drill(f"{gdir}/Drill_NPTH_Through.DRL")
pth = [h for h in drill(f"{gdir}/Drill_PTH_Through.DRL") if h[2] > 0.9 and not h[3]]   # header holes only


def load(p):
    return {r["Designator"]: r for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}


cpl = load(cpl_path)
full = load(full_path) if full_path else {}
mm = lambda s: float(s.rstrip("m"))

S = 4.6                      # px per mm
ML, MR, MT, MB = 64, 270, 72, 100
vw, vh = int(W * S + ML + MR), int(H * S + MT + MB)


def px(x, y):
    return ML + (x - X0) * S, MT + (Y1 - y) * S


o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" '
         'font-family="Noto Sans, Arial, sans-serif" font-size="10">')
o.append("<title>P4 Card v1.0.0-rc.2 outline, slot header, module sites and main parts (placement of 22 Dec 2026)</title>")
o.append(f'<rect x="0" y="0" width="{vw}" height="{vh}" fill="#ffffff"/>')
pts = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in outline)
o.append(f'<polygon points="{pts}" fill="#e3f1df" stroke="#2e6b2e" stroke-width="1.5"/>')

# guide strips (card rules: front x 0-3 and rear x 62-65, up to z 84): GND copper, no parts or tracks
for gx0, gx1 in ((0.0, 3.0), (62.0, 65.0)):
    a, b = px(gx0, 84.0), px(gx1, 0.0)
    o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" '
             'fill="#c9d6c4" stroke="#2e6b2e" stroke-width="0.6" stroke-dasharray="2,2"/>')

# module sites: Waveshare ESP32-P4-Core body 24 x 20 mm [D] centred on the part origin (rotation 180 or 0 keeps
# 24 mm along x); hand-fitted, not placed by JLCPCB
for ref, name in (("U201", "module M1"), ("U301", "module M2")):
    r = cpl.get(ref) or full.get(ref)
    if not r:
        continue
    cx, cy = mm(r["Mid X"]), mm(r["Mid Y"])
    a, b = px(cx - 12.0, cy + 10.0), px(cx + 12.0, cy - 10.0)
    o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="#fff6e0" stroke="#8a5a00" stroke-width="1.2" stroke-dasharray="4,2"/>')
    m = px(cx, cy)
    o.append(f'<text x="{m[0]:.1f}" y="{m[1] - 4:.1f}" text-anchor="middle" font-weight="bold" fill="#8a5a00">{ref}</text>')
    o.append(f'<text x="{m[0]:.1f}" y="{m[1] + 9:.1f}" text-anchor="middle" fill="#8a5a00">{name}</text>')
    o.append(f'<text x="{m[0]:.1f}" y="{m[1] + 21:.1f}" text-anchor="middle" fill="#8a5a00" font-size="9">(hand-fitted)</text>')

for x, y, d, _ in npth:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{max(d / 2 * S, 1.5):.1f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>')
for x, y, d, _ in pth:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{d / 2 * S:.1f}" fill="#ffffff" stroke="#555" stroke-width="0.7"/>')

# labelled parts: a box at the CPL centre (or around a group of parts), a leader line to a label column on the right.
# lane: the y (mm) where the leader runs right; None = the part's own y. Lanes keep leaders off other parts in the
# crowded top band (J401/J603 run above the board edge; J601/J602/U601 run below the buttons).
labels = [
    ("J603", "J603 22-pin 0.5 mm FPC (screen)", 103.4),
    ("J401", "J401 USB-C (bench use, lid off)", 102.2),
    ("J605", "J605 extra display, GH-type 10-pin", 101.0),
    ("J604", "J604 IR receiver lead, XH 3-pin (screen)", None),
    ("U402", "U402 USB hub CH334F", None),
    ("SW201 SW202 SW301 SW302 D101 D201 D301", "SW201–SW302 buttons, D101–D301 LEDs", None),
    ("U601", "U601 panel eFuse TPS259470A (screen)", 74.0),
    ("J601", "J601 P7 in, XH 2-pin (screen)", 72.5),
    ("J602", "J602 panel 5 V out, XH 2-pin (screen)", 71.0),
    ("U507", "U507 M2 input gate SN74LVC244A", None),
    ("U504", "U504 current monitor INA3221, 0x43", None),
    ("U141", "U141 buck for module M2", None),
    ("U505", "U505 temperature TMP112, 0x4B", None),
    ("U111", "U111 buck for module M1", 26.0),
    ("U101", "U101 slot-priority mux TPS2116", None),
    ("U501", "U501 ID EEPROM, 0x50", None),
    ("J501", "J501 slot header, 2 × 20", None),
]
lx = ML + W * S + 26
rows = []
for refs, lab, lane in labels:
    rs = [cpl.get(r) or full.get(r) for r in refs.split()]
    rs = [r for r in rs if r]
    if not rs:
        continue
    gx = [mm(r["Mid X"]) for r in rs]; gy = [mm(r["Mid Y"]) for r in rs]
    grp = len(rs) > 1
    ly = lane if lane is not None else ((min(gy) + max(gy)) / 2 if grp else gy[0])
    rows.append((ly, lab, min(gx), max(gx), min(gy), max(gy), grp))
rows.sort(key=lambda r: -r[0])
# label rows start at the leader's lane height and are pushed down to keep 17 px between labels
tys, last = [], MT - 30
for row in rows:
    t = max(px(0, row[0])[1] + 3, last + 17)
    tys.append(t); last = t
for i, (ly, lab, x0, x1, y0, y1, grp) in enumerate(rows):
    ty = tys[i]
    if grp:
        a, b = px(x0 - 1.4, y1 + 1.4), px(x1 + 1.4, y0 - 1.4)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.8"/>')
        sx, sy = b[0], (a[1] + b[1]) / 2
    else:
        c = px(x0, y0)
        o.append(f'<rect x="{c[0] - 3:.1f}" y="{c[1] - 3:.1f}" width="6" height="6" fill="#1f4e79" stroke="none"/>')
        sx, sy = c[0], c[1]
    lyp = px(0, ly)[1]
    pts_ = [(sx, sy)] if abs(lyp - sy) < 0.5 else [(sx, sy), (sx, lyp)]
    pts_ += [(lx - 26, lyp), (lx - 6, ty - 3)]
    o.append('<polyline points="' + " ".join(f"{a_:.1f},{b_:.1f}" for a_, b_ in pts_) + '" fill="none" stroke="#1f4e79" stroke-width="0.6"/>')
    o.append(f'<text x="{lx:.1f}" y="{ty:.1f}" fill="#1f4e79">{lab}</text>')

# pin-1 mark of J501 and front / rear words
j = cpl.get("J501")
if j:
    p1 = px(mm(j["Pad X"]), mm(j["Pad Y"]))
    o.append(f'<text x="{p1[0] - 6:.1f}" y="{p1[1] + 3:.1f}" font-size="9" text-anchor="end">pin 1</text>')
fb = px(X0, Y0)
rb = px(X1, Y0)
o.append(f'<text x="{fb[0]:.1f}" y="{fb[1] + 24:.1f}" font-size="9">FRONT edge</text>')
o.append(f'<text x="{rb[0]:.1f}" y="{rb[1] + 24:.1f}" font-size="9" text-anchor="end">REAR edge</text>')
o.append(f'<text x="{(fb[0] + rb[0]) / 2:.1f}" y="{fb[1] + 24:.1f}" font-size="9" text-anchor="middle">bottom edge: plugs into the motherboard</text>')

# dimensions
ax, ay = px(X0, Y0)
bx, _ = px(X1, Y0)
_, ty_ = px(X0, Y1)
o.append(f'<line x1="{ax:.1f}" y1="{ay + 34:.1f}" x2="{bx:.1f}" y2="{ay + 34:.1f}" stroke="#1a1a1a"/>')
o.append(f'<text x="{(ax + bx) / 2:.1f}" y="{ay + 48:.1f}" text-anchor="middle">{W:.1f} mm (x {X0:.1f}–{X1:.1f})</text>')
o.append(f'<line x1="{ax - 26:.1f}" y1="{ay:.1f}" x2="{ax - 26:.1f}" y2="{ty_:.1f}" stroke="#1a1a1a"/>')
o.append(f'<text x="{ax - 32:.1f}" y="{(ay + ty_) / 2:.1f}" transform="rotate(-90 {ax - 32:.1f} {(ay + ty_) / 2:.1f})" text-anchor="middle">{H:.1f} mm (y {Y0:.1f}–{Y1:.1f})</text>')
o.append(f'<text x="{ML - 40}" y="22" font-weight="bold">Component side, card coordinates in mm (origin at the front-bottom corner).</text>')
o.append(f'<text x="{ML - 40}" y="38">Bottom edge with the slot header J501 plugs into the motherboard; the top edge faces the lid.</text>')
o.append(f'<text x="{ML - 40}" y="{vh - 20}">Dashed brown: module bodies (24 × 20 mm, hand-fitted). Grey strips: guide zones (no parts).</text>')
o.append(f'<text x="{ML - 40}" y="{vh - 6}">Small circles: through-holes over 0.9 mm (slot header, XH connectors) and non-plated holes. No mounting holes.</text>')
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print("outline", (X0, Y0, X1, Y1), "npth", npth, "header holes", len(pth))
