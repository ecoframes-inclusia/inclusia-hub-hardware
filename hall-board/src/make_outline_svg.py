# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""Make the HALL Board v1.0.0-rc.2 mechanical drawing (SVG, real text) from the design files: outline Gerber,
NPTH and PTH drill files, pick-and-place.
Usage: py -3 make_outline_svg.py <gerber zip or dir> <pick-and-place> <out svg>
  <gerber zip or dir>: e.g. rc2_check_2026-12-21/Gerber_HALL_rc2_2026-12-21_silk.zip
  <pick-and-place>: EasyEDA CPL csv (Designator, Mid X, Mid Y, Layer) or the compact text
                    (REF Xmm Ymm ROT T|B per line), e.g. PickAndPlace_HALL_rc2_2026-12-21_compact.txt
                    (the compact file includes J611; the JLC CPL check copy leaves it out)."""
import csv, os, re, sys, zipfile

gsrc, cpl_path, out = sys.argv[1:4]


def gread(name):
    if os.path.isdir(gsrc):
        return open(os.path.join(gsrc, name), encoding="utf-8").read()
    with zipfile.ZipFile(gsrc) as z:
        return z.read(name).decode("utf-8")


# outline: first polygon (D10) of the outline layer; cut-outs drawn with D11
segs, cur, ap = [], None, None
for line in gread("Gerber_BoardOutlineLayer.GKO").splitlines():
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


def drill(name):
    holes, tool, t = [], {}, None
    for line in gread(name).splitlines():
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
    return holes


npth = drill("Drill_NPTH_Through.DRL")
pth_big = [h for h in drill("Drill_PTH_Through.DRL") if h[2] >= 3.0]   # DE-9 board locks

cpl = {}
txt = open(cpl_path, encoding="utf-8").read()
if txt.lstrip().startswith("Designator"):
    for r in csv.DictReader(txt.splitlines()):
        cpl[r["Designator"]] = (float(r["Mid X"].rstrip("mm")), float(r["Mid Y"].rstrip("mm")), r["Layer"] == "Bottom")
else:
    for line in txt.splitlines():
        p = line.split()
        if len(p) == 5:
            cpl[p[0]] = (float(p[1].rstrip("mm")), float(p[2].rstrip("mm")), p[4] == "B")

xs, ys = [p[0] for p in outline], [p[1] for p in outline]
X0, X1, Y0, Y1 = min(xs), max(xs), min(ys), max(ys)
W, H = X1 - X0, Y1 - Y0
# rear edge of the main board (the y of the longest top segment below the tab)
tab = [p for p in outline if p[1] == Y1]
tab_x0, tab_x1 = min(p[0] for p in tab), max(p[0] for p in tab)
Y_REAR = max(y for y in ys if y < Y1)

S = 8.0                      # px per mm
ML, MR, MT, MB = 90, 150, 48, 78
vw, vh = int(W * S + ML + MR), int(H * S + MT + MB)


def px(x, y):
    return ML + (x - X0) * S, MT + (Y1 - y) * S


o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" '
         'font-family="Noto Sans, Arial, sans-serif" font-size="10">')
o.append("<title>HALL Board v1.0.0-rc.2 outline, mounting holes and connector positions</title>")
o.append(f'<rect x="0" y="0" width="{vw}" height="{vh}" fill="#ffffff"/>')
pts = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in outline)
o.append(f'<polygon points="{pts}" fill="#e3f1df" stroke="#2e6b2e" stroke-width="1.5"/>')
for c in cuts:
    p = " ".join(f"{px(x, y)[0]:.1f},{px(x, y)[1]:.1f}" for x, y in c)
    o.append(f'<polygon points="{p}" fill="#ffffff" stroke="#2e6b2e" stroke-width="1"/>')
for x, y, d in npth:
    cx, cy = px(x, y)
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 * S:.1f}" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.2"/>')
    lab = f"Ø{d:.1f} ({x:.1f}, {y:.1f})"
    if x > 120 and y > 90:      # keep the label clear of the U601 group
        o.append(f'<text x="{cx - 14:.1f}" y="{cy + 4:.1f}" font-size="9" text-anchor="end">{lab}</text>')
    else:
        o.append(f'<text x="{cx + 14:.1f}" y="{cy + 4:.1f}" font-size="9">{lab}</text>')
for x, y, d in pth_big:
    cx, cy = px(x, y)
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 * S:.1f}" fill="#ffffff" stroke="#1f4e79" stroke-width="1"/>')
# labels: ref -> (text, dx, dy, anchor)
labels = {
    "J601": ("J601 DMX", 7, -7, "start"),
    "U602": ("U602 isolator", 7, 16, "start"),
    "J602": ("J602 DE-9 RS-232", 0, 24, "middle"),
    "J603": ("J603 inputs", 7, -7, "start"),
    "J604": ("J604 relays", 7, -7, "start"),
    "K670": ("K670", 7, -7, "start"),
    "K680": ("K680", 7, -7, "start"),
    "J611": ("J611 (underside) to MB J610", 0, -10, "middle"),
    "U601": ("U601 0x76", 7, -7, "start"),
    "U604": ("U604 0x4D", 7, -7, "start"),
}
for ref, (lab, dx, dy, anchor) in labels.items():
    x, y, bottom = cpl[ref]
    cx, cy = px(x, y)
    col = "#8a5a00" if bottom else "#1f4e79"
    dash = ' stroke-dasharray="3,2"' if bottom else ""
    o.append(f'<rect x="{cx - 4:.1f}" y="{cy - 4:.1f}" width="8" height="8" fill="none" stroke="{col}" stroke-width="1.2"{dash}/>')
    o.append(f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" fill="{col}" text-anchor="{anchor}">{lab}</text>')
# rear-panel line of the motherboard (front face of the DE-9)
rx0, ry = px(X0 - 4, Y1)
rx1, _ = px(X1 + 4, Y1)
o.append(f'<line x1="{rx0:.1f}" y1="{ry:.1f}" x2="{rx1:.1f}" y2="{ry:.1f}" stroke="#8a5a00" stroke-dasharray="6,3"/>')
o.append(f'<text x="{rx1 + 4:.1f}" y="{ry + 4:.1f}" fill="#8a5a00" font-size="9">MB rear line y {Y1:.2f}</text>')
# dimensions
ax, ay = px(X0, Y0)
bx, _ = px(X1, Y0)
o.append(f'<line x1="{ax:.1f}" y1="{ay + 24:.1f}" x2="{bx:.1f}" y2="{ay + 24:.1f}" stroke="#1a1a1a"/>')
o.append(f'<text x="{(ax + bx) / 2:.1f}" y="{ay + 38:.1f}" text-anchor="middle">{W:.1f} mm (x {X0:.1f}–{X1:.1f})</text>')
_, ty = px(X0, Y1)
o.append(f'<line x1="{ax - 24:.1f}" y1="{ay:.1f}" x2="{ax - 24:.1f}" y2="{ty:.1f}" stroke="#1a1a1a"/>')
mid = (ay + ty) / 2
o.append(f'<text x="{ax - 32:.1f}" y="{mid:.1f}" transform="rotate(-90 {ax - 32:.1f} {mid:.1f})" text-anchor="middle">'
         f'{H:.2f} mm overall (y {Y0:.1f}–{Y1:.2f})</text>')
_, ry2 = px(X1, Y_REAR)
o.append(f'<line x1="{bx + 24:.1f}" y1="{ay:.1f}" x2="{bx + 24:.1f}" y2="{ry2:.1f}" stroke="#1a1a1a"/>')
mid2 = (ay + ry2) / 2
o.append(f'<text x="{bx + 40:.1f}" y="{mid2:.1f}" transform="rotate(-90 {bx + 40:.1f} {mid2:.1f})" text-anchor="middle">'
         f'{Y_REAR - Y0:.1f} mm (y {Y0:.1f}–{Y_REAR:.1f})</text>')
tx0, _ = px(tab_x0, Y1)
tx1, _ = px(tab_x1, Y1)
o.append(f'<text x="{(tx0 + tx1) / 2:.1f}" y="{ty - 8:.1f}" text-anchor="middle" font-size="9">DE-9 tab '
         f'{tab_x1 - tab_x0:.1f} mm (x {tab_x0:.1f}–{tab_x1:.1f}), {Y1 - Y_REAR:.2f} mm deep</text>')
o.append(f'<text x="{ML - 60}" y="{MT - 30}" font-weight="bold">Top view, motherboard coordinates in mm. '
         f'Rear panel side at the top (y {Y_REAR:.0f}–{Y1:.2f}).</text>')
o.append(f'<text x="{ML - 60}" y="{vh - 26}">Blue: top-side parts (centre points from the pick-and-place). Dashed brown: J611 on the underside.</text>')
o.append(f'<text x="{ML - 60}" y="{vh - 12}">White shapes: holes and milled cut-outs; blue circles: the two DE-9 board-lock holes (plated).</text>')
o.append("</svg>")
open(out, "w", encoding="utf-8").write("\n".join(o))
print("outline", outline, "\ncuts", len(cuts), "\nnpth", npth, "\nboard locks", pth_big, f"\nW {W:.2f} H {H:.2f} rear {Y_REAR}")
