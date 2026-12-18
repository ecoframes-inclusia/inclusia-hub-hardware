# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""Make the HALL mechanical drawing (SVG, real text) from the order files: outline Gerber, NPTH drill, CPL.
Usage: py -3 make_outline_svg.py <gerber dir> <cpl csv> <out svg>"""
import csv, re, sys

gdir, cpl_path, out = sys.argv[1:4]
# outline: first polygon (D10) of the outline layer; cut-outs drawn with D11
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
cuts = [s for a, s in segs if a == "11"]

holes = []
tool = {}
t = None
for line in open(f"{gdir}/Drill_NPTH_Through.DRL", encoding="utf-8"):
    line = line.strip()
    m = re.match(r"T(\d+)C([\d.]+)", line)
    if m:
        tool[m.group(1)] = float(m.group(2)); continue
    m = re.match(r"T(\d+)$", line)
    if m:
        t = m.group(1); continue
    m = re.match(r"X([\d.]+)Y([\d.]+)", line)
    if m and t:
        holes.append((float(m.group(1)), float(m.group(2)), tool[t]))

cpl = {r["Designator"]: r for r in csv.DictReader(open(cpl_path, encoding="utf-8"))}

S = 6.4                     # px per mm
X0, Y0 = 62.0, 69.0         # board origin of the drawing (lower-left of the outline box)
W, H = 104.6, 56.3
ML, MT, MB = 60, 40, 70     # margins
vw, vh = int(W * S + ML + 40), int(H * S + MT + MB)


def px(x, y):
    return ML + (x - X0) * S, MT + (Y0 + H - y) * S


o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" '
         'font-family="Noto Sans, Arial, sans-serif" font-size="10">')
o.append("<title>HALL Board outline, mounting holes and connector positions</title>")
o.append(f'<rect x="0" y="0" width="{vw}" height="{vh}" fill="#ffffff"/>')
pts = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in outline)
o.append(f'<polygon points="{pts}" fill="#e3f1df" stroke="#2e6b2e" stroke-width="1.5"/>')
for c in cuts:
    p = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in c)
    o.append(f'<polygon points="{p}" fill="#ffffff" stroke="#2e6b2e" stroke-width="1"/>')
for x, y, d in holes:
    cx, cy = px(x, y)
    if d >= 2.0:
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 * S:.1f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.2"/>')
        o.append(f'<text x="{cx + 12:.1f}" y="{cy + 4:.1f}" font-size="9">Ø{d:.1f} ({x:.1f}, {y:.1f})</text>')
    else:
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{max(d / 2 * S, 1.5):.1f}" fill="#ffffff" stroke="#555" stroke-width="0.8"/>')
labels = {
    "J601": "J601 DMX", "J602": "J602 RS-232", "J603": "J603 inputs", "J604": "J604 relays",
    "J605": "J605 barrel IN1", "J606": "J606 to PB J1", "J607": "J607 USB-C IN2", "J608": "J608 to PB J2",
    "J611": "J611 (underside) to MB J610", "U602": "U602 isolator", "U605": "U605 PD", "U606": "U606 eFuse",
    "U601": "U601 0x76", "U604": "U604 0x4D", "K670": "K670", "K680": "K680",
}
for ref, lab in labels.items():
    r = cpl[ref]
    x, y = float(r["Mid X"].rstrip("mm")), float(r["Mid Y"].rstrip("mm"))
    cx, cy = px(x, y)
    bottom = r["Layer"] == "Bottom"
    col = "#8a5a00" if bottom else "#1f4e79"
    dash = ' stroke-dasharray="3,2"' if bottom else ""
    o.append(f'<rect x="{cx - 4:.1f}" y="{cy - 4:.1f}" width="8" height="8" fill="none" stroke="{col}" stroke-width="1.2"{dash}/>')
    o.append(f'<text x="{cx + 6:.1f}" y="{cy - 6:.1f}" fill="{col}">{lab}</text>')
# axes and dimensions
ax, ay = px(X0, Y0)
o.append(f'<line x1="{ax:.1f}" y1="{ay + 22:.1f}" x2="{px(X0 + W, Y0)[0]:.1f}" y2="{ay + 22:.1f}" stroke="#1a1a1a"/>')
o.append(f'<text x="{(ax + px(X0 + W, Y0)[0]) / 2 - 40:.1f}" y="{ay + 36:.1f}">104.6 mm (x 62.0–166.6)</text>')
o.append(f'<line x1="{ax - 22:.1f}" y1="{ay:.1f}" x2="{ax - 22:.1f}" y2="{px(X0, Y0 + H)[1]:.1f}" stroke="#1a1a1a"/>')
o.append(f'<text x="{ax - 30:.1f}" y="{(ay + px(X0, Y0 + H)[1]) / 2:.1f}" transform="rotate(-90 {ax - 30:.1f} {(ay + px(X0, Y0 + H)[1]) / 2:.1f})" text-anchor="middle">56.3 mm (y 69.0–125.3)</text>')
o.append(f'<text x="{ML}" y="{MT - 22}" font-weight="bold">Top view, motherboard coordinates in mm. Rear panel side at the top (y 120–125.3).</text>')
o.append(f'<text x="{ML}" y="{vh - 14}">Blue: top-side parts (centre points from the CPL). Dashed brown: J611 on the underside. White shapes: holes and milled cut-outs.</text>')
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print("outline points", len(outline), "cuts", len(cuts), "holes", holes)
