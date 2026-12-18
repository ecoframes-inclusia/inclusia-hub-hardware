# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""Make the Audio OUT Card mechanical drawing (SVG, real text) from the order files: outline Gerber, PTH drill file,
top solder-mask Gerber (fiducial openings), the full placement list of all 434 positions (the 422 fitted parts plus
R102 and the 11 bare test pads, which are not fitted), and a part export of the same design (pcb_parts.json: part
boxes in mil) for the connector and capacitor bodies, whose positions did not change after that export.
IC bodies are drawn from the body size in the footprint name (for example SOIC-8_L5.0-W4.0) at the placement-file
centre and rotation. The order set has no NPTH drill file: the card has no mounting holes and no non-plated holes.
Adapted from the Audio IN Card script (src/make_outline_svg.py of the Audio IN documents).
Usage: py -3 make_outline_svg.py <gerber dir> <full cpl csv> <out svg> <pcb_parts.json>"""
import csv, json, os, re, sys, textwrap

gdir, cpl_path, out, parts_path = sys.argv[1:5]

# outline: the D10 polygon of the outline layer (one rectangle, no cut-outs)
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
    if not os.path.exists(path):
        return holes
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        m = re.match(r"T(\d+)C([\d.]+)", line)
        if m:
            tool[m.group(1)] = float(m.group(2)); continue
        m = re.match(r"T(\d+)$", line)
        if m:
            t = m.group(1); continue
        m = re.match(r"X(-?[\d.]+)Y(-?[\d.]+)(G85)?", line)
        if m and t:
            holes.append((float(m.group(1)), float(m.group(2)), tool[t], bool(m.group(3))))
    return holes


npth = drill(f"{gdir}/Drill_NPTH_Through.DRL")        # not in this order set: stays empty
pth = [h for h in drill(f"{gdir}/Drill_PTH_Through.DRL") if h[2] > 0.9 and not h[3]]   # header holes only


def fiducials(path):
    """Flashes of the 2.0 mm round aperture on the top solder mask = the fiducial openings."""
    aps, cur, fl = {}, None, []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        m = re.match(r"%ADD(\d+)C,([\d.]+)\*%", line)
        if m:
            aps[m.group(1)] = float(m.group(2)); continue
        m = re.match(r"G54D(\d+)\*$", line) or re.match(r"D(\d+)\*$", line)
        if m:
            cur = m.group(1); continue
        m = re.match(r"(?:G01)?X(-?\d+)Y(-?\d+)D03\*", line)
        if m and cur in aps and abs(aps[cur] - 2.0) < 0.01:
            fl.append((int(m.group(1)) / 1e5, int(m.group(2)) / 1e5))
    return fl


fids = fiducials(f"{gdir}/Gerber_TopSolderMaskLayer.GTS")

cpl = {r["Designator"]: r for r in csv.DictReader(open(cpl_path, encoding="utf-8-sig"))}
mm = lambda s: float(s.strip().rstrip("m"))
parts = {p["ref"]: p for p in json.load(open(parts_path, encoding="utf-8"))}
MIL = 0.0254


def body(ref):
    """Part body box in card mm: the export box for connectors and capacitors, the footprint-name size for ICs."""
    r = cpl[ref]
    cx, cy, rot = mm(r["Mid X"]), mm(r["Mid Y"]), float(r["Rotation"]) % 180
    m = re.search(r"[_-]L([\d.]+)-W([\d.]+)", r["Footprint"])
    if m and not ref.startswith(("J", "C")):
        lx, wy = float(m.group(1)), float(m.group(2))
        if rot == 90:
            lx, wy = wy, lx
        return cx - lx / 2, cy - wy / 2, cx + lx / 2, cy + wy / 2
    b = parts[ref]["bbox"]
    return b["minX"] * MIL, b["minY"] * MIL, b["maxX"] * MIL, b["maxY"] * MIL


# Print size: the PDF scales the figure to 178 mm wide, so text of FS px prints at FS * 178 / vw mm.
# FS 11 at vw about 697 gives about 7.9 pt (the documentation standard asks for at least 7.5 pt).
S = 4.2                      # px per mm
FS = 11                      # one text size for every label
ML, MR, MT = 212, 212, 76
vw = int(W * S + ML + MR)
WRAP = 100                   # characters per line for the notes above and below the drawing


def px(x, y):
    return ML + (x - X0) * S, MT + (Y1 - y) * S


def rect(x0, y0, x1, y1, style):
    a, b = px(x0, y1), px(x1, y0)
    return f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" {style}/>'


o = []
pts = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in outline)
o.append(f'<polygon points="{pts}" fill="#e3f1df" stroke="#2e6b2e" stroke-width="1.5"/>')

# guide contact zones, 3 mm deep (slot standard v0.8.1 section 9). Heights from the slot S2 guide fingers in the
# layout notes and the routing plan: front edge up to card z 84, rear edge up to card z 26. GND copper and stitching
# vias only, no parts or tracks.
for gx0, gx1, gz in ((0.0, 3.0, 84.0), (62.0, 65.0, 26.0)):
    o.append(rect(gx0, 0.0, gx1, gz, 'fill="#c9d6c4" stroke="#2e6b2e" stroke-width="0.6" stroke-dasharray="2,2"'))

ops = [f"U{n}01" for n in range(4, 12)]
ks = [f"K{n}0{k}" for n in range(4, 12) for k in (1, 2)]
bodies = (["J101", "J1401", "J1402", "J1403", "J1404", "J1201", "C1204", "C1205", "U301", "U202", "U201",
           "U1201", "U1301", "U204", "U203", "U101", "U102", "K1201", "K1202"] + ops + ks)
for ref in bodies:
    if ref in cpl:
        x0, y0, x1, y1 = body(ref)
        st = ('fill="#fff6e0" stroke="#8a5a00" stroke-width="0.9" stroke-dasharray="4,2"' if ref == "J101"
              else 'fill="#f4f4f4" stroke="#555555" stroke-width="0.7"')
        o.append(rect(x0, y0, x1, y1, st))

for x, y, d, _ in npth:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{max(d / 2 * S, 1.5):.1f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="0.8"/>')
for x, y, d, _ in pth:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{d / 2 * S:.1f}" fill="#ffffff" stroke="#555555" stroke-width="0.7"/>')
for x, y in fids:
    c = px(x, y)
    o.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="2.1" fill="#1a1a1a" stroke="none"/>')

# bare test pads (not fitted): hollow squares
tps = sorted(k for k in cpl if re.match(r"TP\d+$", k))
for k in tps:
    c = px(mm(cpl[k]["Mid X"]), mm(cpl[k]["Mid Y"]))
    o.append(f'<rect x="{c[0] - 3.5:.1f}" y="{c[1] - 3.5:.1f}" width="7" height="7" fill="#ffffff" stroke="#8a1240" stroke-width="1.3"/>')

# labelled parts: a marker at the CPL centre (or a box around a group), a leader to a label column
# (refs, label, [fraction along the group box where the leader leaves, jog in mm, group box margin in mm])
labels = [
    ("J1201", "J1201 headphone lead"),
    ("C1204 C1205", "C1204, C1205 220 µF (tallest)", 0.5, 0.0, 0.6),
    ("J1404", "J1404 OUT7, OUT8"),
    ("J1403", "J1403 OUT5, OUT6"),
    ("J1402", "J1402 OUT3, OUT4"),
    ("J1401", "J1401 OUT1, OUT2"),
    ("U101", "U101 ID EEPROM AT24CS02"),
    ("U102", "U102 I²C buffer TCA9517A"),
    ("U1301", "U1301 I/O expander TCA9535", 0.5, -3.5),
    ("U204", "U204 VMID buffer OPA1612", 0.5, 3.0),
    ("U203", "U203 12 V supervisor TPS3808"),
    ("U201", "U201 3.3 V regulator AMS1117"),
    ("J101", "J101 slot header, 2 × 20"),
    ("U1201", "U1201 headphone amp NJM4556A"),
    ("K1201 K1202", "K1201, K1202 headphone mutes", 0.5, 0.0, 0.6),
    (" ".join(ks), "K401–K1102 photorelay mutes", 0.5, 0.0, 0.6),
    (" ".join(ops), "U401–U1101 output op amps", 0.5, 0.0, 0.6),
    ("U301", "U301 DAC PCM1690"),
    ("U202", "U202 DAC supply LDO TPS7A4901"),
]
rows = {"L": [], "R": []}
for refs, lab, *opt in labels:
    frac = opt[0] if opt else 0.5
    jog = opt[1] if len(opt) > 1 else 0.0
    pad = opt[2] if len(opt) > 2 else 1.6
    rs = [cpl.get(r) for r in refs.split()]
    rs = [r for r in rs if r]
    if not rs:
        continue
    gx = [mm(r["Mid X"]) for r in rs]; gy = [mm(r["Mid Y"]) for r in rs]
    side = "R" if sum(gx) / len(gx) > W / 2 + 1 else "L"
    if len(rs) > 1:   # group: a box around the part bodies
        bb = [body(r) for r in refs.split() if r in cpl]
        gx = [min(b[0] for b in bb) + 0.8, max(b[2] for b in bb) - 0.8]
        gy = [min(b[1] for b in bb) + 0.8, max(b[3] for b in bb) - 0.8]
    rows[side].append((min(gy) + frac * (max(gy) - min(gy)) + jog, lab, min(gx), max(gx), min(gy), max(gy), len(rs) > 1, jog, pad))
for side, rr in rows.items():
    rr.sort(key=lambda r: -r[0])
    lx = ML + W * S + 30 if side == "R" else ML - 30
    tys, last = [], MT - 20
    for row in rr:
        t = max(px(0, row[0])[1] + 3, last + 17)
        tys.append(t); last = t
    for i, (yy, lab, x0, x1, y0, y1, grp, jog, pad) in enumerate(rr):
        ty = tys[i]
        if grp:
            a, b = px(x0 - pad, y1 + pad), px(x1 + pad, y0 - pad)
            o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.9"/>')
            sy = px(0, yy)[1]
            sx = b[0] if side == "R" else a[0]
        else:
            c = px(x0, y0)
            o.append(f'<rect x="{c[0] - 3:.1f}" y="{c[1] - 3:.1f}" width="6" height="6" fill="#1f4e79" stroke="none"/>')
            sx, sy = (c[0] + 3, c[1]) if side == "R" else (c[0] - 3, c[1])
            if jog:   # the leader leaves vertically first, to pass a nearer part on the same row
                j = px(x0, y0 + jog)[1]
                o.append(f'<line x1="{c[0]:.1f}" y1="{c[1]:.1f}" x2="{c[0]:.1f}" y2="{j:.1f}" stroke="#1f4e79" stroke-width="0.6"/>')
                sx, sy = c[0], j
        if side == "R":
            edge = ML + W * S + 8
            o.append(f'<polyline points="{sx:.1f},{sy:.1f} {edge:.1f},{sy:.1f} {lx - 4:.1f},{ty - 3:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.6"/>')
            o.append(f'<text x="{lx:.1f}" y="{ty:.1f}" fill="#1f4e79">{lab}</text>')
        else:
            edge = ML - 8
            o.append(f'<polyline points="{sx:.1f},{sy:.1f} {edge:.1f},{sy:.1f} {lx + 4:.1f},{ty - 3:.1f}" fill="none" stroke="#1f4e79" stroke-width="0.6"/>')
            o.append(f'<text x="{lx:.1f}" y="{ty:.1f}" fill="#1f4e79" text-anchor="end">{lab}</text>')

# pin 1 of J101: the square pad, the header hole nearest the front edge in the odd row (lowest z)
jh = [h for h in pth if abs(h[2] - 1.02) < 0.01]
p1 = None
if jh:
    zmin = min(h[1] for h in jh)
    p1 = min((h for h in jh if abs(h[1] - zmin) < 0.01), key=lambda h: h[0])[:2]
    c = px(*p1)
    bot = px(0, body("J101")[1])[1]
    o.append(f'<line x1="{c[0]:.1f}" y1="{c[1] + 3:.1f}" x2="{c[0]:.1f}" y2="{bot + 4:.1f}" stroke="#8a1240" stroke-width="1"/>')
    o.append(f'<text x="{c[0]:.1f}" y="{bot + 13:.1f}" fill="#8a1240" font-weight="bold" text-anchor="middle">pin 1</text>')

# front / rear words and dimensions (below the header pins, which reach card z -6.3)
fb, rb = px(X0, Y0), px(X1, Y0)
base = fb[1] + 6.4 * S + 14
o.append(f'<text x="{fb[0]:.1f}" y="{base + 14:.1f}" text-anchor="end">FRONT edge (y 0)</text>')
o.append(f'<text x="{rb[0]:.1f}" y="{base + 14:.1f}">REAR edge (y 65)</text>')
o.append(f'<line x1="{fb[0]:.1f}" y1="{base + 26:.1f}" x2="{rb[0]:.1f}" y2="{base + 26:.1f}" stroke="#1a1a1a"/>')
for xx in (fb[0], rb[0]):
    o.append(f'<line x1="{xx:.1f}" y1="{base + 21:.1f}" x2="{xx:.1f}" y2="{base + 31:.1f}" stroke="#1a1a1a"/>')
o.append(f'<text x="{(fb[0] + rb[0]) / 2:.1f}" y="{base + 42:.1f}" text-anchor="middle">{W:.1f} mm (card y {X0:.1f}–{X1:.1f})</text>')

LX = 16                      # left start of the note lines
head = [("Component side. Card coordinates in mm: y from the front edge, z from the header edge.", True),
        ("The bottom edge with the slot header J101 plugs into the motherboard; the top edge faces the lid.", False)]
k = 0
for para, isbold in head:
    for line in textwrap.wrap(para, WRAP):
        bold = ' font-weight="bold"' if isbold else ""
        o.append(f'<text x="{LX}" y="{20 + 15 * k}"{bold}>{line}</text>')
        k += 1
notes = (f"Card height {H:.1f} mm (card z {Y0:.1f} at the header edge to {Y1:.1f} at the top edge). "
         "Grey strips: guide contact zones, 3 mm deep (front edge to z 84, rear edge to z 26; GND copper only, no parts). "
         "Dashed brown: J101 body (its pins pass the bottom edge). Grey boxes: part bodies; the XH headers J1401–J1404 "
         "and J1201 open toward the rear edge. "
         f"Hollow red squares: the {len(tps)} bare test pads TP1501 and TP1505–TP1514 (not fitted). "
         f"Small circles: header holes Ø1.02 (J101) and Ø1.0 (XH). Black dots: the {len(fids)} fiducials. "
         "No mounting holes and no non-plated holes.")
y = base + 64
for line in textwrap.wrap(notes, WRAP):
    o.append(f'<text x="{LX}" y="{y:.0f}">{line}</text>')
    y += 15
vh = int(y + 2)
o[:0] = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" '
         f'font-family="Noto Sans, Arial, sans-serif" font-size="{FS}">',
         "<title>Audio OUT Card outline, slot header, output and headphone connectors, keep-out zones, test pads and main parts</title>",
         f'<rect x="0" y="0" width="{vw}" height="{vh}" fill="#ffffff"/>']
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print("outline", (X0, Y0, X1, Y1), "npth", len(npth), "header holes", len(pth), "test pads", len(tps),
      "fiducials", fids, "J101 pin 1", tuple(round(v, 3) for v in p1) if p1 else None, "size", (vw, vh))
