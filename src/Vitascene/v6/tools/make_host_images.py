#!/usr/bin/env python3
"""Synthetische Bilder "Vitascene im Schnittprogramm" erzeugen.

Die Bilder sind schematische Nachbauten der Schnittprogramme (keine Screenshots),
damit sie sich je Sprache allein über eine Texttabelle neu erzeugen lassen.

Aufruf:   python3 make_host_images.py de
Ergebnis: ../<sprache>/m/f-<host>-<filter|transition>.png  (und .svg)

Zum Rendern wird Node.js mit Playwright (Chromium) verwendet (render.js).
"""
import json
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

W, H = 1200, 640
BG = "#16181c"
PANEL = "#23262c"
PANEL2 = "#2c3038"
LINE = "#3a3f48"
INK = "#e6e8eb"
MUT = "#9aa1ab"
ACC = "#f2c14e"      # Vitascene-Gelb
RED = "#e0322b"      # Schrittmarken wie in den alten Anleitungen
CLIP = "#3d6fa8"
CLIP2 = "#4f8a5b"
FONT = "Inter, 'DejaVu Sans', sans-serif"


def t(x, y, s, size=15, fill=INK, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def rect(x, y, w, h, fill, r=6, stroke=None, sw=2, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}{d}/>'


def marker(x, y, n):
    return (f'<rect x="{x-17}" y="{y-17}" width="34" height="34" rx="4" fill="{RED}" stroke="#fff" stroke-width="2"/>'
            + t(x, y + 7, f"{n}.", 20, "#fff", 800, "middle"))


def arrow(x1, y1, x2, y2, label=None):
    s = (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="4" '
         f'marker-end="url(#ah)"/>')
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        s += rect(mx - 50, my - 15, 100, 26, RED, 4) + t(mx, my + 4, label, 14, "#fff", 700, "middle")
    return s


def build(host_key, mode, host, common):
    spec = host[mode]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>',
           rect(0, 0, W, H, BG, 10),
           rect(0, 0, W, 40, "#0f1013", 10), f'<rect x="0" y="30" width="{W}" height="10" fill="#0f1013"/>',
           t(18, 26, host["title"], 16, MUT, 600)]

    # Linkes Feld: Effektbrowser
    bx, by, bw, bh = 16, 56, 380, 568
    out += [rect(bx, by, bw, bh, PANEL, 8), t(bx + 16, by + 30, spec["browser"], 17, INK, 700),
            f'<line x1="{bx}" y1="{by+44}" x2="{bx+bw}" y2="{by+44}" stroke="{LINE}"/>']
    tree = spec["tree"]
    ry = by + 80
    rows = []
    for i, item in enumerate(tree):
        last = i == len(tree) - 1
        ind = bx + 18 + min(i, 3) * 18
        if last:
            out.append(rect(ind - 8, ry - 22, bx + bw - ind - 50, 34, PANEL2, 5, ACC, 2))
            out.append(t(ind + 4, ry, item, 15 if len(item) < 28 else 13, INK, 600))
        else:
            out.append(t(ind, ry, "▾  " + item, 15, INK if i == 0 else MUT, 500))
        rows.append((ind, ry))
        ry += 44
    first = rows[0]
    entry = rows[-1]
    steps = [(bx + bw - 28, first[1] - 6, 1)]
    overlay = []

    # Zeitleiste
    tx, ty, tw, th = 412, 430, 772, 194
    out += [rect(tx, ty, tw, th, PANEL, 8), t(tx + 16, ty + 30, common["track"], 15, MUT, 700),
            f'<line x1="{tx}" y1="{ty+44}" x2="{tx+tw}" y2="{ty+44}" stroke="{LINE}"/>']
    cy = ty + 80
    if mode == "filter":
        out += [rect(tx + 70, cy, 520, 70, CLIP, 6), t(tx + 86, cy + 42, common["clip"], 15, "#fff", 600)]
        drop = (tx + 330, cy + 35)
    else:
        out += [rect(tx + 70, cy, 320, 70, CLIP, 6), t(tx + 86, cy + 42, common["clipA"], 15, "#fff", 600),
                rect(tx + 350, cy, 340, 70, CLIP2, 6), t(tx + 470, cy + 42, common["clipB"], 15, "#fff", 600),
                rect(tx + 340, cy - 6, 70, 82, ACC, 6), t(tx + 375, cy + 42, "V", 20, "#111", 800, "middle")]
        drop = (tx + 375, cy + 35)

    if spec.get("click_only"):
        out.append(rect(tx + 66, cy - 4, 528, 78, "none", 8, RED, 3, "8 6"))
    else:
        overlay.append(arrow(entry[0] + 120, entry[1] + 14, drop[0] - 10, drop[1] - 34, common["drag"]))
    steps.append((bx + bw - 28, entry[1] - 6, 2))

    # Rechtes Feld: Einstellungen / Öffnen
    if spec.get("panel"):
        px, py, pw, ph = 412, 56, 772, 358
        out += [rect(px, py, pw, ph, PANEL, 8), t(px + 16, py + 30, spec["panel"], 17, INK, 700),
                f'<line x1="{px}" y1="{py+44}" x2="{px+pw}" y2="{py+44}" stroke="{LINE}"/>']
        yy = py + 84
        if spec.get("menu"):
            mx, mw = px + 40, 300
            n = len(spec["rows"]) + len(spec["buttons"])
            out.append(rect(mx, yy - 26, mw, n * 38 + 12, "#30343c", 6, LINE, 1))
            for r in spec["rows"]:
                out.append(t(mx + 18, yy, r, 15, MUT)); yy += 38
            for b in spec["buttons"]:
                out.append(rect(mx + 6, yy - 24, mw - 12, 34, PANEL2, 4, ACC, 2))
                out.append(t(mx + 18, yy, b, 15, INK, 600))
                steps.append((mx + mw + 30, yy - 7, 3)); yy += 38
            out.append(t(mx, yy + 4, common["rightclick"] + " › " + spec["buttons"][-1], 14, MUT))
        else:
            for r in spec.get("rows", []):
                out.append(t(px + 24, yy, r, 16, "#ff6b5b" if spec.get("no_open") else INK, 600)); yy += 42
            if spec.get("open_row"):
                out.append(rect(px + 16, yy - 26, 360, 38, PANEL2, 5, ACC, 2))
                out.append(t(px + 32, yy, spec["open_row"], 16, INK, 600))
                out.append(t(px + 400, yy, common["doubleclick"], 14, MUT))
                steps.append((px + 540, yy - 7, 3)); yy += 46
            if spec.get("combo"):
                out.append(rect(px + 24, yy - 26, 420, 38, PANEL2, 5, ACC, 2))
                out.append(t(px + 40, yy, spec["combo"] + "  ▾", 15, INK, 600))
                steps.append((px + 480, yy - 7, 3)); yy += 52
            for b in spec.get("buttons", []):
                hl = not spec.get("no_open")
                out.append(rect(px + 24, yy - 26, 330, 38, PANEL2, 19, ACC if hl else LINE, 2))
                out.append(t(px + 189, yy, b, 15, INK, 600, "middle"))
                if hl:
                    steps.append((px + 390, yy - 7, 3))
                yy += 50
            if spec.get("check"):
                out.append(rect(px + 24, yy - 18, 20, 20, ACC, 3))
                out.append(t(px + 30, yy - 3, "✓", 14, "#111", 800))
                out.append(t(px + 56, yy - 2, spec["check"], 15, INK)); yy += 40
            if spec.get("open_hint") == "doubleclick":
                out.append(t(tx + 70, cy + 104, common["doubleclick"] + " › " + spec["panel"], 14, MUT))

    out += overlay
    for x, y, n in steps:
        out.append(marker(x, y, n))
    out.append("</svg>")
    return "\n".join(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    lang = args[0] if args else "de"
    here = Path(__file__).resolve().parent
    data = json.loads((here / "strings" / f"{lang}.json").read_text(encoding="utf-8"))
    dest = here.parent / lang / "m"
    dest.mkdir(parents=True, exist_ok=True)
    svgs = []
    # Standard: ein allgemeines Bild je Modus (f-filter, f-transition).
    # Mit --hosts zusaetzlich je Schnittprogramm (f-<host>-<modus>).
    jobs = [("generic", "", data["generic"])]
    if "--hosts" in sys.argv:
        jobs += [(k, f"{k}-", h) for k, h in data["hosts"].items()]
    for key, prefix, host in jobs:
        for mode in ("filter", "transition"):
            p = dest / f"f-{prefix}{mode}.svg"
            p.write_text(build(key, mode, host, data["common"]), encoding="utf-8")
            svgs.append(str(p))
    subprocess.run(["node", str(here / "render.js"), *svgs], check=True)
    for p in svgs:
        Path(p).unlink()


if __name__ == "__main__":
    main()
