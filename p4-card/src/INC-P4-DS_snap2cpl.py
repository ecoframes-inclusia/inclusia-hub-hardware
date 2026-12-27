# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""INC-P4-DS helper: turn the rc.2 placement snapshot (EasyEDA export, mil) into the tab-separated CPL-like table
that INC-P4-DS_make_outline_svg_rc2.py reads (Designator, Mid X, Mid Y, Pad X, Pad Y in mm, pad 1 for Pad X/Y).
Usage: py -3 INC-P4-DS_snap2cpl.py <snap_parts.json> <out.tsv>"""
import json, sys
parts = json.load(open(sys.argv[1], encoding='utf-8'))
MIL = 0.0254
with open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
    f.write('Designator\tMid X\tMid Y\tPad X\tPad Y\n')
    for p in parts:
        p1 = next((q for q in p.get('pads', []) if q.get('n') == '1'), None) or {'x': p['x'], 'y': p['y']}
        f.write(f"{p['ref']}\t{p['x']*MIL:.3f}mm\t{p['y']*MIL:.3f}mm\t{p1['x']*MIL:.3f}mm\t{p1['y']*MIL:.3f}mm\n")
print(len(parts), 'rows')
