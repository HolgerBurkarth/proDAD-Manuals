#!/usr/bin/env python3
"""Synthetische Bilder: Vitascene-Vorgaben im Effektfenster von Adobe Premiere Pro.

Aufruf:   python3 make_premiere_presets.py de
Texte:    strings/<sprache>.json, Abschnitt "premiere_presets" (Fenster- und Ordnernamen
          wie in der Premiere-Sprache, Vorlagennamen wie in Vitascene.prfpset)
Ergebnis: ../<sprache>/m/f-premiere-presets-filter.png, f-premiere-presets-transition.png
"""
import json
import subprocess
import sys
from pathlib import Path

from make_host_images import t, rect, marker, arrow, INK, MUT, ACC, RED, LINE, PANEL, PANEL2, BG, CLIP, CLIP2

W, H = 1200, 660
THUMB = [("#8a5a3c", "#e2b07a"), ("#6b2f3a", "#d98a6a"), ("#3a4a6b", "#c9b48a"),
         ("#2f5f6b", "#9fd3d6"), ("#7a4a2a", "#f2c890"), ("#4a4a4a", "#b0b0b0")]


def folder(x, y, open_, name, size=15, fill=MUT, weight=400, preset=False):
    sign = "▾" if open_ else "▸"
    ico = "★" if preset else "■"
    return t(x, y, f"{sign}  {ico}  {name}", size, fill, weight)


def thumb(x, y, w, h, i, name, sel=False):
    a, b = THUMB[i % len(THUMB)]
    g = f"g{i}"
    return (f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            + rect(x, y, w, h + 34, PANEL2, 6, ACC if sel else LINE, 3 if sel else 1)
            + f'<rect x="{x+6}" y="{y+6}" width="{w-12}" height="{h-6}" rx="4" fill="url(#{g})"/>'
            + t(x + 10, y + h + 22, name, 13, INK, 600))


def build(mode, p, common):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>',
           rect(0, 0, W, H, BG, 10),
           rect(0, 0, W, 40, "#0f1013", 10), f'<rect x="0" y="30" width="{W}" height="10" fill="#0f1013"/>',
           t(18, 26, "Adobe Premiere Pro", 16, MUT, 600)]
    # Effektfenster
    bx, by, bw, bh = 16, 56, 400, 588
    out += [rect(bx, by, bw, bh, PANEL, 8), t(bx + 16, by + 30, p["panel"], 17, INK, 700),
            f'<line x1="{bx}" y1="{by+44}" x2="{bx+bw}" y2="{by+44}" stroke="{LINE}"/>']
    y = by + 76
    steps = []
    out.append(folder(bx + 16, y, False, p["favorites"], preset=True)); y += 30
    out.append(folder(bx + 16, y, True, p["presets"], fill=INK, weight=600, preset=True)); y0 = y; y += 30
    out.append(folder(bx + 34, y, True, "Vitascene", fill=INK, weight=600, preset=True)); y += 30
    other = "transition" if mode == "filter" else "filter"
    kinds = [("filter", p["filter_folder"]), ("transition", p["transition_folder"])]
    for k, name in kinds:
        if k != mode:
            out.append(folder(bx + 52, y, False, name, preset=True)); y += 30
            continue
        out.append(folder(bx + 52, y, True, name, fill=INK, weight=600, preset=True)); y += 30
        groups = p[mode]["groups"]; sel = p[mode]["selected"]
        for g in groups:
            if g == sel:
                out.append(rect(bx + 64, y - 21, bw - 84, 30, PANEL2, 5, ACC, 2))
                out.append(folder(bx + 70, y, True, g, fill=INK, weight=700, preset=True))
                gy = y
            else:
                out.append(folder(bx + 70, y, False, g, size=14, preset=True))
            y += 28
        out.append(t(bx + 96, y - 6, "…", 15, MUT)); y += 22
    out.append(folder(bx + 16, y, False, p["lumetri"], preset=True)); y += 30
    out.append(folder(bx + 16, y, False, p["video_effects"])); y += 30
    out.append(folder(bx + 16, y, False, p["video_transitions"])); y += 30
    steps.append((bx + bw - 26, y0 - 6, 1))
    steps.append((bx + bw - 26, gy - 6, 2))
    # Vorlagen der Gruppe (rechts im Effektfenster bei Premiere; hier als eigene Fläche)
    gx, gy2, gw = 432, 56, 752
    out += [rect(gx, gy2, gw, 344, PANEL, 8), t(gx + 16, gy2 + 30, p[mode]["selected"], 17, INK, 700),
            f'<line x1="{gx}" y1="{gy2+44}" x2="{gx+gw}" y2="{gy2+44}" stroke="{LINE}"/>']
    names = p[mode]["items"]
    tw_, th_ = 170, 96
    for i, n in enumerate(names[:8]):
        cx = gx + 16 + (i % 4) * (tw_ + 12)
        cy = gy2 + 60 + (i // 4) * (th_ + 46)
        out.append(thumb(cx, cy, tw_, th_, i + (0 if mode == "filter" else 2), n, sel=(i == 5)))
    src = (gx + 16 + tw_ + 12 + tw_ / 2, gy2 + 60 + th_ + 46 + th_ + 20)
    # Zeitleiste
    tx, ty, tw, th = 432, 412, 752, 232
    out += [rect(tx, ty, tw, th, PANEL, 8), t(tx + 16, ty + 30, common["track"], 15, MUT, 700),
            f'<line x1="{tx}" y1="{ty+44}" x2="{tx+tw}" y2="{ty+44}" stroke="{LINE}"/>']
    cy = ty + 110
    if mode == "filter":
        out += [rect(tx + 60, cy, 560, 70, CLIP, 6), t(tx + 76, cy + 42, common["clip"], 15, "#fff", 600)]
        drop = (tx + 340, cy + 4)
    else:
        out += [rect(tx + 60, cy, 330, 70, CLIP, 6), t(tx + 76, cy + 42, common["clipA"], 15, "#fff", 600),
                rect(tx + 350, cy, 340, 70, CLIP2, 6), t(tx + 470, cy + 42, common["clipB"], 15, "#fff", 600),
                rect(tx + 336, cy - 6, 70, 82, ACC, 6), t(tx + 371, cy + 42, "V", 20, "#111", 800, "middle")]
        drop = (tx + 371, cy - 10)
    out.append(arrow(src[0], src[1], drop[0], drop[1], common["drag"]))
    steps.append((drop[0] + 60, drop[1] - 20, 3))
    for x, y_, n in steps:
        out.append(marker(x, y_, n))
    out.append("</svg>")
    return "\n".join(out)


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "de"
    here = Path(__file__).resolve().parent
    data = json.loads((here / "strings" / f"{lang}.json").read_text(encoding="utf-8"))
    if "premiere_presets" not in data:
        return
    dest = here.parent / lang / "m"
    files = []
    for mode in ("filter", "transition"):
        f = dest / f"f-premiere-presets-{mode}.svg"
        f.write_text(build(mode, data["premiere_presets"], data["common"]), encoding="utf-8")
        files.append(str(f))
    subprocess.run(["node", str(here / "render.js"), *files], check=True)
    for f in files:
        Path(f).unlink()


if __name__ == "__main__":
    main()
