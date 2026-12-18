# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""Make the S31 Card mechanical drawing (SVG, real text) from the order files: outline Gerber, NPTH and PTH drill
files, CPL. The two module positions (U301, U401) are not in the order CPL (hand-fitted, not placed by JLCPCB), so
they are read from the full placement export of the same order set when it is given.
Adapted from the HALL board script (src/make_outline_svg.py of the HALL documents).
Usage: py -3 make_outline_svg.py <gerber dir> <cpl csv> <out svg> [<full cpl csv>]"""
import csv, math, re, sys

gdir, cpl_path, out = sys.argv[1:4]
full_path = sys.argv[4] if len(sys.argv) > 4 else None

# outline: all D10 polygons of the outline layer (the S31 Card has one rectangle and no cut-outs)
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
ML, MR, MT, MB = 64, 250, 56, 100
vw, vh = int(W * S + ML + MR), int(H * S + MT + MB)


def px(x, y):
    return ML + (x - X0) * S, MT + (Y1 - y) * S


o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" '
         'font-family="Noto Sans, Arial, sans-serif" font-size="10">')
o.append("<title>S31 Card outline, slot header, module positions and main parts</title>")
o.append(f'<rect x="0" y="0" width="{vw}" height="{vh}" fill="#ffffff"/>')
pts = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in outline)
o.append(f'<polygon points="{pts}" fill="#e3f1df" stroke="#2e6b2e" stroke-width="1.5"/>')

# guide strips (card rules: front x 0-3 and rear x 62-65, up to z 84): GND copper, no parts or tracks
for gx0, gx1 in ((0.0, 3.0), (62.0, 65.0)):
    a, b = px(gx0, 84.0), px(gx1, 0.0)
    o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" '
             'fill="#c9d6c4" stroke="#2e6b2e" stroke-width="0.6" stroke-dasharray="2,2"/>')

# module bodies (22 x 24 mm, from the full placement export) and u.FL centres (module drawing: 2.0 mm / 2.3 mm
# from the pin-1 corner; the pin-1 corner is the corner nearest pad 1)
ufl = []
for ref in ("U301", "U401"):
    r = full.get(ref)
    if not r:
        continue
    cx, cy, rot = mm(r["Mid X"]), mm(r["Mid Y"]), float(r["Rotation"])
    # module frame: x right, y down, origin pin-1 corner, centre (11, 12); u.FL at (2.0, 2.3)
    th = math.radians(rot)
    def tf(mx, my):
        ux, uy = mx - 11.0, -(my - 12.0)
        return cx + ux * math.cos(th) - uy * math.sin(th), cy + ux * math.sin(th) + uy * math.cos(th)
    corners = [tf(0, 0), tf(22, 0), tf(22, 24), tf(0, 24)]
    p = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in corners)
    o.append(f'<polygon points="{p}" fill="#fff6e0" stroke="#8a5a00" stroke-width="1.2" stroke-dasharray="4,2"/>')
    ux, uy = tf(2.0, 2.3)
    ufl.append((ref, ux, uy))
    c = px(ux, uy)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{1.3 * S:.1f}" fill="#ffffff" stroke="#b00020" stroke-width="1.4"/>')
    m = px(cx, cy)
    o.append(f'<text x="{m[0]:.1f}" y="{m[1] - 4:.1f}" text-anchor="middle" font-weight="bold" fill="#8a5a00">{ref}</text>')
    o.append(f'<text x="{m[0]:.1f}" y="{m[1] + 9:.1f}" text-anchor="middle" fill="#8a5a00">module {1 if ref == "U301" else 2}</text>')
    o.append(f'<text x="{m[0]:.1f}" y="{m[1] + 21:.1f}" text-anchor="middle" fill="#8a5a00" font-size="9">(hand-fitted)</text>')

for x, y, d, _ in npth:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{max(d / 2 * S, 1.5):.1f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>')
for x, y, d, _ in pth:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{d / 2 * S:.1f}" fill="#ffffff" stroke="#555" stroke-width="0.7"/>')

# labelled parts: a box at the CPL centre (or around a group of parts), a leader line to a label column on the right
labels = [
    ("J201", "J201 USB-C (bench use, lid off)"),
    ("U501", "U501 USB hub CH334F"),
    ("D101 D202 D302 D402", "D101, D202, D302, D402 LEDs"),
    ("TP101 TP110 TP111 TP112 TP113 TP114 TP115 TP117 TP118 TP119", "TP101–TP119 card test pads"),
    ("U204", "U204 buck for module 2"),
    ("U202", "U202 power mux TPS2116"),
    ("U103", "U103 expander, 0x24"),
    ("U203", "U203 buck for module 1"),
    ("U102", "U102 I²C buffer TCA9517"),
    ("U101", "U101 ID EEPROM, 0x50"),
    ("J101", "J101 slot header, 2 × 20"),
]
lx = ML + W * S + 26
rows = []
for refs, lab in labels:
    rs = [cpl.get(r) or full.get(r) for r in refs.split()]
    rs = [r for r in rs if r]
    if not rs:
        continue
    gx = [mm(r["Mid X"]) for r in rs]; gy = [mm(r["Mid Y"]) for r in rs]
    rows.append((max(gy) if len(rs) > 1 else gy[0], lab, min(gx), max(gx), min(gy), max(gy), len(rs) > 1))
rows.sort(key=lambda r: -r[0])
# label rows start at the part's own height and are pushed down to keep 17 px between labels
tys, last = [], MT - 20
for row in rows:
    yy = (row[4] + row[5]) / 2
    t = max(px(0, yy)[1] + 3, last + 17)
    tys.append(t); last = t
for i, (_, lab, x0, x1, y0, y1, grp) in enumerate(rows):
    ty = tys[i]
    if grp:
        a, b = px(x0 - 1.4, y1 + 1.4), px(x1 + 1.4, y0 - 1.4)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.8"/>')
        sx, sy = b[0], (a[1] + b[1]) / 2
    else:
        c = px(x0, y0)
        o.append(f'<rect x="{c[0] - 3:.1f}" y="{c[1] - 3:.1f}" width="6" height="6" fill="#1f4e79" stroke="none"/>')
        sx, sy = c[0] + 3, c[1]
    o.append(f'<polyline points="{sx:.1f},{sy:.1f} {lx - 26:.1f},{sy:.1f} {lx - 6:.1f},{ty - 3:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.6"/>')
    o.append(f'<text x="{lx:.1f}" y="{ty:.1f}" fill="#1f4e79">{lab}</text>')

# module test pads block (TP301-TP407) and u.FL legend
tp = [full[k] for k in full if re.match(r"TP[34]\d\d$", k)]
if tp:
    xs_ = [mm(r["Mid X"]) for r in tp]; ys_ = [mm(r["Mid Y"]) for r in tp]
    a, b = px(min(xs_) - 1.8, max(ys_) + 1.8), px(max(xs_) + 1.8, min(ys_) - 1.8)
    o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.8"/>')
    o.append(f'<text x="{a[0] + 2:.1f}" y="{a[1] - 4:.1f}" fill="#1f4e79" font-size="9">TP301–TP407 module test pads</text>')

# pin-1 mark of J101 and front / rear words
j = cpl.get("J101")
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
o.append(f'<text x="{ML - 40}" y="38">Bottom edge with the slot header J101 plugs into the motherboard; the top edge faces the lid.</text>')
o.append(f'<text x="{ML - 40}" y="{vh - 20}">Dashed brown: module outlines. Red circles: u.FL sockets on the modules. Grey strips: guide zones (no parts).</text>')
o.append(f'<text x="{ML - 40}" y="{vh - 6}">Small circles: header holes (Ø1.02) and the two USB-C locating holes (Ø0.6, non-plated). No mounting holes.</text>')
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print("outline", (X0, Y0, X1, Y1), "npth", npth, "header holes", len(pth))
for ref, x, y in ufl:
    print("u.FL", ref, round(x, 2), round(y, 2))
