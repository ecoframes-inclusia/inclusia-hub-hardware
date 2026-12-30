#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors
# SPDX-License-Identifier: MIT
"""Builds the project website, https://inclusia.ecoframes.gr/ (GitHub Pages, served from this repository).

    index.html     Home: the README of this repository (inclusia-hub-hardware)
    boards.html    every board, the case and the test report, with their documents
    firmware.html  the README of inclusia-hub-firmware

The README files are the only source: edit them, then build the pages again. GitHub's own Markdown renderer turns
them into HTML, so the pages read like the README files on GitHub (this needs access to api.github.com).

    python tools/make_site.py --firmware <folder of an inclusia-hub-firmware checkout>
    python tools/make_site.py --check [--firmware <folder>]   # are the pages built from the current README files?
"""
import argparse
import hashlib
import html
import json
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ORG = "ecoframes-inclusia"
HW = f"https://github.com/{ORG}/inclusia-hub-hardware"
FW = f"https://github.com/{ORG}/inclusia-hub-firmware"
SITE = "https://inclusia.ecoframes.gr/"
SPARK = "https://oshwlab.com/info765/project_vvfmarmk"
VIDEOS = "https://www.youtube.com/@inclusiahub"
E = html.escape


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def render(md):
    """Markdown -> HTML with GitHub's renderer, in the mode GitHub uses for README files."""
    req = urllib.request.Request(
        "https://api.github.com/markdown", data=json.dumps({"text": md, "mode": "markdown"}).encode("utf-8"),
        headers={"Accept": "application/vnd.github+json", "User-Agent": "inclusia-site-builder",
                 "X-GitHub-Api-Version": "2022-11-28"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8")


def slug(text):
    """The anchor GitHub gives a heading."""
    t = html.unescape(re.sub(r"<[^>]+>", "", text)).strip().lower()
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def tidy(body, fix_link):
    """Heading anchors, links that work on the website, plain images, scrollable tables."""
    body = body.replace("<markdown-accessiblity-table>", '<div class="table">')
    body = body.replace("</markdown-accessiblity-table>", "</div>")
    # GitHub's README mode no longer marks tables: give every bare table the scrolling box too,
    # one that a keyboard can reach and scroll
    body = re.sub(r"<table>(.*?)</table>", r'<div class="table" tabindex="0" role="group" '
                  r'aria-label="Table, scrolls sideways"><table>\1</table></div>', body, flags=re.S)
    # GitHub wraps every image in a link to itself: keep the image only
    body = re.sub(r'<a target="_blank" rel="noopener noreferrer" href="([^"]+)">(<img src="\1"[^>]*>)</a>', r"\2", body)
    # In a linked <picture>, GitHub moves the image out of the picture and the link: put it back
    body = re.sub(r'(<a href="[^"]*">)<themed-picture data-catalyst-inline="true"><picture>((?:<source [^>]*>)+)'
                  r'</picture></themed-picture></a>(<img [^>]*>)', r"\1<picture>\2\3</picture></a>", body)
    body = body.replace(' style="max-width: 100%;"', "")
    # GitHub's heading with its anchor: keep GitHub's anchor name as the heading's id
    body = re.sub(r'<div class="markdown-heading"><h([1-6]) class="heading-element">(.*?)</h\1>'
                  r'<a id="user-content-([^"]+)" class="anchor"[^>]*>.*?</a></div>',
                  r'<h\1 id="\3">\2</h\1>', body, flags=re.S)
    # An anchor of its own in the README (<a id="name"></a>): GitHub calls it user-content-name, the website name
    body = re.sub(r'<a id="user-content-([^"]+)"></a>', r'<a id="\1"></a>', body)
    seen = {}

    def head(m):
        s = slug(m.group(2))
        n = seen.get(s, 0)
        seen[s] = n + 1
        return f'<h{m.group(1)} id="{s if n == 0 else f"{s}-{n}"}">{m.group(2)}</h{m.group(1)}>'
    body = re.sub(r"<h([1-6])>(.*?)</h\1>", head, body, flags=re.S)

    def attr(m):
        url = html.unescape(m.group(2))
        if re.match(r"^([a-z][a-z0-9+.-]*:|#|/)", url, re.I):
            return m.group(0)
        return f'{m.group(1)}="{E(fix_link(url))}"'
    body = re.sub(r'\b(href|src)="([^"]*)"', attr, body)
    first = [True]

    def lazy(m):
        if first[0]:
            first[0] = False
            return m.group(0)
        return m.group(0)[:-1] + ' loading="lazy">'
    body = re.sub(r"<img [^>]*>", lazy, body)
    # the warning at the top of each README
    body = re.sub(r'<blockquote>(\s*<h2 id="warning)', r'<blockquote class="warn">\1', body)
    return body


def toc(body):
    """'On this page' list of the main sections, placed before the first one."""
    items, first = [], None
    for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', body, re.S):
        before = body[:m.start()]
        if before.count("<blockquote") > before.count("</blockquote>"):
            continue
        first = m.start() if first is None else first
        items.append(f'<li><a href="#{m.group(1)}">{re.sub(r"<[^>]+>", "", m.group(2))}</a></li>')
    nav = f'<nav class="toc" aria-label="On this page"><h2 class="toc-title">On this page</h2><ul>{"".join(items)}</ul></nav>\n'
    return body[:first] + nav + body[first:] if first is not None else body


def hw_link(url):
    """Links of this repository's README: documents, pictures and order files open on the website; folders and
    text files open on GitHub."""
    path, _, frag = url.partition("#")
    p = urllib.parse.unquote(path)
    target = ROOT / p
    if not target.exists():
        sys.exit(f"README link points to a missing file: {url}")
    frag = "#" + frag if frag else ""
    if target.is_dir():
        return f"{HW}/tree/main/{p.rstrip('/')}{frag}"
    if target.suffix.lower() in (".md", ".cff", ".py", ".toml", ".yml", ".yaml") or target.name == "LICENSE":
        return f"{HW}/blob/main/{p}{frag}"
    return url


def fw_link_maker(fw_root):
    def fw_link(url):
        path, _, frag = url.partition("#")
        p = urllib.parse.unquote(path)
        target = fw_root / p
        if not target.exists():
            sys.exit(f"firmware README link points to a missing file: {url}")
        frag = "#" + frag if frag else ""
        if p.startswith("images/") and (ROOT / p).is_file() and (ROOT / p).read_bytes() == target.read_bytes():
            return p  # the same picture is on the website
        if target.is_dir():
            return f"{FW}/tree/main/{p.rstrip('/')}{frag}"
        return f"{FW}/blob/main/{p}{frag}"
    return fw_link


def strip_readme(md):
    """Lines that belong to GitHub only: the checks badge and the link to this website."""
    md = re.sub(r"^\[!\[Checks\]\([^)]*\)\]\([^)]*\)\n\n?", "", md, flags=re.M)
    return re.sub(r"^\*\*Website:\*\* .*\n\n?", "", md, flags=re.M)


CSS = """
:root { --ink:#14213d; --muted:#4a5568; --line:#d9dee7; --bg:#ffffff; --soft:#f4f6f9; --link:#0b5cad; --warn:#fff4d6;
  --warnline:#b7791f; --code:#eef1f5; }
* { box-sizing:border-box; }
html { scroll-padding-top:4.5rem; }
body { margin:0; font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; color:var(--ink); background:var(--bg); }
a { color:var(--link); } a:focus-visible, summary:focus-visible { outline:3px solid #f6ad55; outline-offset:2px; }
.skip { position:absolute; left:-9999px; } .skip:focus { left:1rem; top:1rem; background:var(--bg); padding:.5rem 1rem; z-index:9; }
.bar { position:sticky; top:0; z-index:5; background:var(--bg); border-bottom:1px solid var(--line); }
.bar div { max-width:980px; margin:0 auto; padding:.5rem 1.25rem; display:flex; flex-wrap:wrap; align-items:baseline; gap:.25rem 1.25rem; }
.brand { font-weight:700; color:var(--ink); text-decoration:none; margin-right:.5rem; }
.bar nav ul { list-style:none; margin:0; padding:0; display:flex; flex-wrap:wrap; gap:.25rem 1rem; }
.bar nav a { text-decoration:none; } .bar nav a:hover { text-decoration:underline; }
.bar nav a[aria-current="page"] { color:var(--ink); font-weight:700; border-bottom:3px solid var(--link); }
main, footer { max-width:980px; margin:0 auto; padding:0 1.25rem; }
main img { max-width:100%; height:auto; }
h1 { font-size:2rem; line-height:1.25; margin:1rem 0 .5rem; }
h2 { margin-top:2.5rem; border-bottom:2px solid var(--line); padding-bottom:.3rem; line-height:1.3; }
h3 { margin:2rem 0 .5rem; font-size:1.35rem; }
blockquote { margin:1.25rem 0; padding:.5rem 1rem; border-left:6px solid var(--line); color:var(--muted); }
blockquote.warn { background:var(--warn); border-left-color:var(--warnline); color:var(--ink); }
blockquote.warn h2 { margin:.4rem 0; border:0; font-size:1.2rem; }
.toc { background:var(--soft); border:1px solid var(--line); border-radius:10px; padding:.25rem 1.25rem .75rem; margin:1.5rem 0; }
.toc .toc-title { font-size:1.1rem; border:0; margin:.5rem 0; }
.toc ul { margin:0; padding-left:1.25rem; columns:2 18rem; column-gap:2.5rem; }
.toc li { break-inside:avoid; }
.table { overflow-x:auto; margin:1rem 0; }
table { border-collapse:collapse; } th, td { border:1px solid var(--line); padding:.35rem .7rem; text-align:left; vertical-align:top; }
th { background:var(--soft); }
code { background:var(--code); padding:.1rem .3rem; border-radius:4px; font-size:.9em; }
pre { background:var(--code); padding:.8rem 1rem; border-radius:8px; overflow-x:auto; line-height:1.45; }
pre code { padding:0; background:none; }
hr { border:0; border-top:1px solid var(--line); margin:2rem 0; }
.lead { font-size:1.05rem; }
.warnbox { background:var(--warn); border-left:6px solid var(--warnline); padding:.8rem 1rem; margin:1.25rem 0; }
section.board { border:1px solid var(--line); border-radius:10px; padding:1.25rem; margin:1.25rem 0; background:var(--soft); }
section.board h3 { margin-top:0; } .rc { font-weight:400; color:var(--muted); font-size:1rem; }
ul.docs { display:flex; flex-wrap:wrap; gap:.5rem 1.25rem; padding:0; list-style:none; }
.rev { color:var(--muted); font-size:.9rem; }
figure { margin:1rem 0 0; } figure img { width:100%; height:auto; background:#fff; border-radius:6px; }
figcaption { color:var(--muted); font-size:.95rem; }
footer { border-top:1px solid var(--line); margin-top:3rem; padding-bottom:2rem; color:var(--muted); font-size:.95rem; }
@media (prefers-color-scheme: dark) { :root { --ink:#e8edf5; --muted:#b4bfcf; --line:#3a4557; --bg:#10151f; --soft:#18202d;
  --link:#8cc4ff; --warn:#3a2f12; --warnline:#f6c453; --code:#1f2937; } }
"""

NAV = [("./", "Home"), ("boards.html", "Boards and documents"), ("firmware.html", "Firmware"),
       ("./#how-to-order", "How to order"), (f"https://github.com/{ORG}", "GitHub"),
       (SPARK, "Spark project page"), (VIDEOS, "Videos")]


def page(file, title, description, body, sources):
    here = "./" if file == "index.html" else file
    current = ' aria-current="page"'
    links = "".join(f'<li><a href="{E(h)}"{current if h == here else ""}>{E(t)}</a></li>' for h, t in NAV)
    url = SITE + ("" if file == "index.html" else file)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- SPDX-FileCopyrightText: 2026 EcoFrames non-profit organisation and contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- Built by tools/make_site.py from the README files: edit those, not this page. -->
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
<meta name="inclusia-sources" content="{E(sources)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Inclusia Hub">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}images/inclusia-hub-cover.jpg">
<meta property="og:image:alt" content="Inclusia Hub, cinema accessibility, one screening for everyone: a black box with an 8-inch screen and four antennas.">
<meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<header class="bar"><div><a class="brand" href="./">Inclusia Hub</a>
<nav aria-label="Website"><ul>{links}</ul></nav></div></header>
<main id="main">
{body}
</main>
<footer>
<p>This website is built from the README files on GitHub: <a href="{HW}">inclusia-hub-hardware</a> (Home, Boards and
documents) and <a href="{FW}">inclusia-hub-firmware</a> (Firmware). Where a page says "this repository", it means that
repository on GitHub.</p>
<p>Hardware: CERN-OHL-S-2.0. Firmware: Apache-2.0. Apps and tools: MIT. Documents and pictures: CC BY-SA 4.0. See
<a href="{HW}/blob/main/LICENSES.md">the licence map</a>. Project page: <a href="{SPARK}">EasyEDA Spark 2027</a>.
Videos: <a href="{VIDEOS}">YouTube @inclusiahub</a>. Questions: <a href="https://github.com/orgs/{ORG}/discussions">Discussions</a>
or info@ecoframes.gr.</p>
<p>Bluetooth® and Auracast™ are trademarks of Bluetooth SIG, Inc. This open-source project is not qualified or licensed by
the Bluetooth SIG. "Inclusia", "Inclusia Hub" and "EcoFrames" and their logos are not licensed for use by others.</p>
<p>© 2026 <a href="https://ecoframes.gr">EcoFrames non-profit organisation</a>, Greece, and contributors.</p>
</footer>
</body>
</html>
"""


def inline(t):
    """Minimal Markdown -> HTML for one line of the README (boards page)."""
    t = E(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)


BOARDS = [("Power Board", "power-board", "power-board.jpg"), ("HALL Board", "hall-board", "hall-board.jpg"),
          ("S31 Card", "s31-card", "s31-card.jpg"), ("P4 Card", "p4-card", "p4-card.jpg"),
          ("Audio IN Card", "audio-in-card", "audio-in-card.jpg"),
          ("Audio OUT Card", "audio-out-card", "audio-out-card.jpg"), ("Motherboard", "motherboard", "motherboard.jpg")]
# Clickable parts lists (EasyEDA viewer page in a zip), attached to a GitHub release, not kept in the repository:
# board folder -> (board version, release, file name, size in MB). Shown only while the board is at that version.
IBOM = {d: ("v1.0.0-rc.1", "v1.0.0-rc.1", f"Inclusia_{n}_v1.0.0-rc.1_iBOM.html.zip", mb) for d, n, mb in [
    ("power-board", "Power_Board", 26.4), ("hall-board", "HALL_Board", 26.4), ("s31-card", "S31_Card", 21.4),
    ("p4-card", "P4_Card", 21.3), ("audio-in-card", "Audio_IN_Card", 25.8), ("audio-out-card", "Audio_OUT_Card", 23.8)]}
IBOM["hall-board"] = ("v1.0.0-rc.2", "hall-board-v1.0.0-rc.2", "Inclusia_HALL_Board_v1.0.0-rc.2_20261224_iBOM.html.zip", 23.6)
KIND = [("PB", "Product brief"), ("DS", "Datasheet"), ("AR", "Design report"), ("TP", "Test plan"),
        ("BG", "Build guide")]


def boards_body(md):
    secs, vers = [], {}
    for name, d, img in BOARDS:
        m = re.search(rf"^### {re.escape(name)} (v\d+\.\d+\.\d+(?:-rc\.\d+)?)\n(.*?)(?=^### |\Z)", md, re.S | re.M)
        ver, body = m.group(1), m.group(2)
        vers[name] = ver
        para = next(ln for ln in body.split("\n")
                    if ln.strip() and not re.match(r"^(- |\*\*|!\[|\*|\[!)", ln.strip()))
        alt = cap = None
        mi = re.search(r"!\[([^\]]*)\]\(images/" + re.escape(img or "-") + r"\)", body)
        if mi:
            alt = mi.group(1)
            mc = re.search(r"^\*([^*].*?)\*\s*$", body[mi.end():], re.M)
            cap = mc.group(1) if mc else None
        docs = sorted((ROOT / d / "docs").glob("*.pdf"))
        links = []
        for code, label in KIND:
            # When a folder holds more than one revision of a document, link only the newest one.
            revs = [p for p in docs if re.search(rf"-{code}_r[\d.]+_EN\.pdf$", p.name)]
            f = max(revs, key=lambda p: tuple(int(x) for x in re.search(r"_r([\d.]+)_EN", p.name)
                                              .group(1).split("."))) if revs else None
            if f:
                rev = re.search(r"_r([\d.]+)_EN", f.name).group(1)
                links.append(f'<a href="{d}/docs/{f.name}">{label}</a> <span class="rev">r{rev}, PDF</span>')
        sch = next((ROOT / d / "schematic").glob("*.pdf"))
        links.append(f'<a href="{d}/schematic/{sch.name}">Schematic</a> <span class="rev">PDF</span>')
        z = next((ROOT / d / "3d").glob("*.zip"), None)  # a board can be published without a 3D model
        if z:
            links.append(f'<a href="{d}/3d/{z.name}">3D model</a> '
                         f'<span class="rev">STEP in a zip, {z.stat().st_size / 1e6:.1f} MB</span>')
        if d in IBOM and IBOM[d][0] == ver:
            _, rel, f, mb = IBOM[d]
            links.append(f'<a href="{HW}/releases/download/{rel}/{f}">Clickable parts list</a> '
                         f'<span class="rev">one page in a zip, {mb} MB, open it in a desktop browser</span>')
        man = ROOT / d / "manufacturing"
        if man.is_dir():
            def label(p):
                if "VIAS" in p.name:
                    return "list of vias to fill and cap (CSV)"
                return "Gerber" if "GERBER" in p.name else p.suffix[1:].upper() + (" BOM" if "BOM" in p.name else " CPL")
            files = ", ".join(f'<a href="{d}/manufacturing/{p.name}">{label(p)}</a>'
                              for p in sorted(man.iterdir()) if p.is_file())
            order = f"<p>Order files: {files}.</p>"
            jl = sorted((man / "jlcpcb").glob("*.csv")) if (man / "jlcpcb").is_dir() else []
            if jl:
                jfiles = ", ".join(f'<a href="{d}/manufacturing/jlcpcb/{p.name}">{"BOM" if "BOM" in p.name else "CPL"}</a>'
                                   for p in jl)
                order += (f"<p>Ready for JLCPCB assembly, one format for every board: {jfiles} "
                          f'(<a href="./#how-to-order">how to order</a>).</p>')
        else:
            order = "<p>The order files are not in this repository.</p>"
        fig = (f'<figure><img src="images/{img}" alt="{E(alt)}" loading="lazy">'
               f"<figcaption>{inline(cap)}</figcaption></figure>") if alt else ""
        secs.append(f"""<section class="board" aria-labelledby="{d}"><h3 id="{d}">{E(name)} <span class="rc">{ver}</span></h3>
<p>{inline(para)}</p>
<ul class="docs">{"".join(f"<li>{x}</li>" for x in links)}</ul>
{order}
<p><a href="{HW}/tree/main/{d}">All files of the {E(name)} on GitHub</a></p>
{fig}</section>
""")
    tr = next((ROOT / "docs").glob("INC-HUB-TR-*.pdf"))
    common = max(set(vers.values()), key=list(vers.values()).count)
    other = [f"the {n} {v}" for n, v in vers.items() if v != common]
    versions = (f"({common})" if not other else f"({', '.join(other)}; the others {common})")
    return f"""<h1>Boards and documents</h1>
<p class="lead">Every board of the Inclusia Hub, the case and the test report, with their documents. Every document opens
in your browser. The story of the project, the specifications and how to order are on the <a href="./">Home</a> page.</p>
<div class="warnbox" role="note"><strong>Project under development.</strong> All boards are release candidates {versions}.
None is CE-marked or certified. The numbers given for the custom boards are calculated or come from datasheets and design files; there are no measured values of them yet. The Hub runs on 12–24 V DC from an external, certified power
adapter; no board takes mains voltage. Never connect mains voltage to any board or relay.</div>
<nav class="toc" aria-label="On this page"><h2 class="toc-title">On this page</h2><ul>
{"".join(f'<li><a href="#{d}">{E(n)}</a></li>' for n, d, _ in BOARDS)}<li><a href="#enclosure">The case</a></li>
<li><a href="#report">Test report</a></li></ul></nav>
<h2 id="the-boards">The boards</h2>
<p>Each clickable parts list is one HTML page made by EasyEDA's soldering-assistant viewer, in a zip. Open it in a
browser; it needs no installation. When opened, EasyEDA's viewer may try to contact EasyEDA servers (lceda.cn) to look up
parts; the page works without them, also offline. The 3D shapes of purchased parts come from the EasyEDA/LCSC library and
remain the property of their owners; our licence does not cover them. About 90–120 MB unpacked; best in a desktop
browser.</p>
{"".join(secs)}
<h2 id="the-case">The case</h2>
<section class="board" aria-labelledby="enclosure"><h3 id="enclosure">Case set <span class="rc">v1.0.0-rc.3</span></h3>
<p>The case for the Motherboard v1.0.0-rc.2 and v1.0.0-rc.3, with the 8-inch touch screen: 18 parts, most of them CNC-machined aluminium, some 3D-printed nylon, each with its own version, STEP file, drawing and description. There are two back panels, one for each HALL Board version. Every fit and heat statement comes from the 3D model or from calculation; there are no measured values yet.</p>
<p>For the 7-inch screen (Waveshare 7inch DSI LCD (H)) there is a separate flat front, <a href="https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/releases/tag/case-front-7in-flat-v1.0.0-rc.1">CASE-FP-7IN-FLAT v1.0.0-rc.1</a>. It takes the place of the 8-inch front and its four screen clamps. The fit comes from drawings; it was not measured on a real screen.</p>
<ul class="docs"><li><a href="https://github.com/ecoframes-inclusia/inclusia-hub-enclosure#readme">Overview and list of parts</a></li><li><a href="https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/blob/main/PURCHASED_PARTS.md">Parts to buy</a></li><li><a href="https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/blob/main/ASSEMBLY_NOTES.md">Assembly notes</a></li><li><a href="https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/blob/main/SAFETY_AND_MOUNTING.md">Safety and mounting</a></li><li><a href="https://github.com/ecoframes-inclusia/inclusia-hub-enclosure/tree/main/parts">The parts (STEP, STL, drawings)</a></li></ul>
<p>The earlier case (Rev O) for the Motherboard v1.0.0-rc.1, with its assembly guide, stays in <a href="{HW}/tree/v1.0.0-rc.1/enclosure">release v1.0.0-rc.1</a>.</p>
<figure><img src="images/inclusia-hub-case.jpg" alt="Three computer images made from the case's design files, not photographs: the open case with its boards and cards; an exploded view that names the front panel, the 8-inch screen, the base plate, the lid with two buttons, both side walls, the back panel and the Motherboard with cards; and the closed case from behind, with four antennas and two rows of round sockets." loading="lazy"><figcaption>Case set v1.0.0-rc.2, computer images made from its design files, not photographs.</figcaption></figure></section>
<h2 id="tests-and-measurements">Tests and measurements</h2>
<section class="board" aria-labelledby="report"><h3 id="report">Test, simulation and measurement report</h3>
<p><a href="docs/{tr.name}">{tr.stem.replace("_EN", "").replace("_r", " r")}</a> <span class="rev">PDF, {tr.stat().st_size / 1e6:.1f} MB</span>: the tests, simulations and measurements made so far, on the Inclusia Hub development prototype.</p></section>
"""


def first_sentence(md):
    m = re.search(r"^\*\*(.+?)\*\*\s*$", md, re.M)
    return re.split(r"(?<=\.) ", m.group(1))[0]


def sources_of(text):
    m = re.search(r'<meta name="inclusia-sources" content="([^"]*)">', text)
    return html.unescape(m.group(1)) if m else ""


def broken(text):
    """An empty link, or a <picture> without its image: GitHub has changed the HTML that tidy() repairs."""
    for m in re.finditer(r"<a\b[^>]*\bhref=[^>]*>\s*</a>|<picture\b(?:(?!</picture>).)*</picture>", text, re.S):
        if m.group(0).startswith("<a") or "<img " not in m.group(0):
            return m.group(0)[:120]
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--firmware", type=pathlib.Path, help="folder of an inclusia-hub-firmware checkout")
    ap.add_argument("--check", action="store_true", help="only check that the pages match the README files")
    a = ap.parse_args()
    md = (ROOT / "README.md").read_text(encoding="utf-8")
    hw_src = f"inclusia-hub-hardware/README.md sha256={sha(md)}"
    fw_md = (a.firmware / "README.md").read_text(encoding="utf-8") if a.firmware else None
    fw_src = f"inclusia-hub-firmware/README.md sha256={sha(fw_md)}" if fw_md else None

    if a.check:
        bad = [f for f in ("index.html", "boards.html")
               if sources_of((ROOT / f).read_text(encoding="utf-8")) != hw_src]
        if fw_src and sources_of((ROOT / "firmware.html").read_text(encoding="utf-8")) != fw_src:
            bad.append("firmware.html")
        for f in bad:
            print(f"{f} was made from an older README: run python tools/make_site.py --firmware <folder>")
        broke = [(f, broken((ROOT / f).read_text(encoding="utf-8")))
                 for f in ("index.html", "boards.html", "firmware.html")]
        broke = [(f, b) for f, b in broke if b]
        for f, b in broke:
            print(f"{f} holds an empty link or a picture without its image: {b}")
        print("ok" if not bad and not broke else "out of date" if bad else "broken page")
        return 1 if bad or broke else 0

    if not fw_md:
        sys.exit("give --firmware <folder of an inclusia-hub-firmware checkout>")
    home = toc(tidy(render(strip_readme(md)), hw_link))
    fw = toc(tidy(render(strip_readme(fw_md)), fw_link_maker(a.firmware)))
    out = {
        "index.html": page("index.html", "Inclusia Hub: one screening for everyone, open hardware and firmware",
                           first_sentence(md), home, hw_src),
        "boards.html": page("boards.html", "Boards and documents | Inclusia Hub",
                            "Every board of the Inclusia Hub, the case and the test report, with their documents. "
                            "Release candidates, under development.", boards_body(md), hw_src),
        "firmware.html": page("firmware.html", "Firmware | Inclusia Hub", first_sentence(fw_md), fw, fw_src),
    }
    for f, text in out.items():
        b = broken(text)
        if b:
            sys.exit(f"{f} would hold an empty link or a picture without its image, so no page was written: {b}\n"
                     "GitHub has changed its HTML: adjust tidy() in tools/make_site.py")
    for f, text in out.items():
        (ROOT / f).write_text(text, encoding="utf-8", newline="\n")
        print(f, len(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
