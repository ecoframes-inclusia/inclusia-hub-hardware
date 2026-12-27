#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""Write one JLCPCB-ready parts list (BOM) and placement file (CPL) per board.

The files in each board's manufacturing/ folder are kept exactly as they were released. They come in three forms
(JLCPCB-style CSV, EasyEDA Pro's tab-separated export in UTF-8 or UTF-16, and Excel). This script reads them and writes
the same data in one form, UTF-8 CSV with JLCPCB's column names, to manufacturing/jlcpcb/:

  <name>_JLCPCB-BOM.csv  Comment, Designator, Footprint, LCSC Part #, Quantity, Manufacturer Part, Manufacturer
  <name>_JLCPCB-CPL.csv  Designator, Mid X, Mid Y, Layer, Rotation

Values are copied, never recalculated: only the encoding, the separator, the column names and the layer words
(T/B -> Top/Bottom) change. A missing Quantity is the number of designators. Run with --check to compare the files
in manufacturing/jlcpcb/ with what this script would write (the exit code is 1 if they differ).

Usage: python tools/make_jlcpcb_files.py [--check]   (from the root of the repository)
"""
import csv
import io
import re
import sys
import zipfile
from pathlib import Path

BOARDS = ["power-board", "hall-board", "s31-card", "p4-card", "audio-in-card", "audio-out-card",
          "motherboard"]
BOM_COLS = ["Comment", "Designator", "Footprint", "LCSC Part #", "Quantity", "Manufacturer Part", "Manufacturer"]
CPL_COLS = ["Designator", "Mid X", "Mid Y", "Layer", "Rotation"]


def col_index(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    """The first sheet of a simple .xlsx file as a list of rows of strings."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        x = z.read("xl/sharedStrings.xml").decode("utf-8")
        for si in re.findall(r"<si>(.*?)</si>", x, re.S):
            shared.append(unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, re.S))))
    sheet = sorted(n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n))[0]
    x = z.read(sheet).decode("utf-8")
    rows = []
    for row in re.findall(r"<row[^>]*>(.*?)</row>", x, re.S):
        cells = {}
        for attrs, body in re.findall(r"<c ([^>]*?)(?:/>|>(.*?)</c>)", row, re.S):
            ref = re.search(r'r="([A-Z]+)\d+"', attrs).group(1)
            kind = re.search(r't="(\w+)"', attrs)
            kind = kind.group(1) if kind else "n"
            if kind == "s":
                val = shared[int(re.search(r"<v>(.*?)</v>", body).group(1))]
            elif kind == "inlineStr":
                val = unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", body, re.S)))
            else:
                v = re.search(r"<v>(.*?)</v>", body or "")
                val = unescape(v.group(1)) if v else ""
                if kind == "n" and re.fullmatch(r"-?\d+\.0", val):
                    val = val[:-2]
            cells[col_index(ref)] = val
        rows.append([cells.get(i, "") for i in range(max(cells) + 1)] if cells else [])
    return [r for r in rows if any(c.strip() for c in r)]


def unescape(s):
    return (s.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")
            .replace("&amp;", "&"))


def read_table(path):
    if path.suffix == ".xlsx":
        return read_xlsx(path)
    raw = path.read_bytes()
    text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
    first = text.splitlines()[0]
    delim = "\t" if first.count("\t") > first.count(",") else ","
    return [r for r in csv.reader(io.StringIO(text), delimiter=delim) if any(c.strip() for c in r)]


def as_dicts(rows):
    head = [h.strip() for h in rows[0]]
    return [dict(zip(head, r + [""] * (len(head) - len(r)))) for r in rows[1:]]


def bom_rows(path):
    out = []
    for d in as_dicts(read_table(path)):
        lcsc = d.get("LCSC Part #", "")
        if not lcsc and d.get("Supplier", "").strip().upper() == "LCSC":
            lcsc = d.get("Supplier Part", "")
        designators = d["Designator"].strip()
        qty = d.get("Quantity", "").strip() or str(len([x for x in re.split(r"[,\s]+", designators) if x]))
        out.append([d["Comment"].strip(), designators, d["Footprint"].strip(), lcsc.strip(), qty,
                    d.get("Manufacturer Part", "").strip(), d.get("Manufacturer", "").strip()])
    return out


def cpl_rows(path):
    layers = {"T": "Top", "B": "Bottom", "TOP": "Top", "BOTTOM": "Bottom"}
    out = []
    for d in as_dicts(read_table(path)):
        layer = d["Layer"].strip()
        out.append([d["Designator"].strip(), d["Mid X"].strip(), d["Mid Y"].strip(),
                    layers.get(layer.upper(), layer), d["Rotation"].strip()])
    return out


def to_csv(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(header)
    w.writerows(rows)
    return ("\ufeff" + buf.getvalue()).encode("utf-8")


def main():
    check = "--check" in sys.argv[1:]
    root = Path(__file__).resolve().parent.parent
    differ = 0
    for board in BOARDS:
        man = root / board / "manufacturing"
        bom = next(p for p in man.iterdir() if re.search(r"_BOM\.(csv|xlsx)$", p.name))
        cpl = next(p for p in man.iterdir() if re.search(r"_CPL\.(csv|xlsx)$", p.name))
        stem = re.sub(r"_BOM\.(csv|xlsx)$", "", bom.name)
        files = {man / "jlcpcb" / f"{stem}_JLCPCB-BOM.csv": to_csv(BOM_COLS, bom_rows(bom)),
                 man / "jlcpcb" / f"{stem}_JLCPCB-CPL.csv": to_csv(CPL_COLS, cpl_rows(cpl))}
        for path, data in files.items():
            rel = path.relative_to(root).as_posix()
            if check:
                ok = path.exists() and path.read_bytes() == data
                differ += not ok
                print(("ok      " if ok else "DIFFERS ") + rel)
            else:
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(data)
                print("wrote   " + rel)
    return 1 if differ else 0


if __name__ == "__main__":
    sys.exit(main())
