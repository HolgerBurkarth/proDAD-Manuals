#!/usr/bin/env python3
"""Synthetische Bilder des Vitascene-Fensters erzeugen (Hauptfenster, Ausschnitte, Workshops).

Aufruf:   python3 make_ui_images.py de
Texte:    strings/<sprache>.json, Abschnitt "ui"
Ergebnis: ../<sprache>/m/*.png
"""
import json
import subprocess
import sys
from pathlib import Path

from make_host_images import t, rect, marker, arrow, INK, MUT, ACC, RED, LINE, PANEL, PANEL2, FONT

W, H = 1600, 900
BG = "#16181c"
THUMB = [("#8a5a3c", "#e2b07a"), ("#6b2f3a", "#d98a6a"), ("#3a4a6b", "#c9b48a"),
         ("#2f5f6b", "#9fd3d6"), ("#7a4a2a", "#f2c890"), ("#4a4a4a", "#b0b0b0")]

def tw(s, size):
    """Geschaetzte Textbreite: CJK/Vollbreite = size, sonst ca. 0.57*size."""
    return sum(size if ord(c) >= 0x2E80 else size * 0.57 for c in s)


def fit(s, size, maxw):
    """Schriftgroesse so verkleinern, dass der Text in maxw passt."""
    w = tw(s, size)
    return size if w <= maxw else max(8, round(size * maxw / w, 1))



def letter(x, y, ch):
    return (f'<circle cx="{x}" cy="{y}" r="22" fill="{RED}" stroke="#fff" stroke-width="3"/>'
            + t(x, y + 8, ch, 22, "#fff", 800, "middle"))


def frame(x, y, w, h):
    return rect(x, y, w, h, "none", 8, RED, 4)


def scene(x, y, w, h, key="a"):
    """Einfaches gezeichnetes Bild statt eines Videos."""
    g = f"sky{key}"
    return (f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#2b4a7a"/><stop offset=".6" stop-color="#e8a86a"/>'
            f'<stop offset="1" stop-color="#5a3a2a"/></linearGradient></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{g})"/>'
            f'<circle cx="{x+w*0.7}" cy="{y+h*0.52}" r="{h*0.12}" fill="#ffd98a"/>'
            f'<path d="M{x},{y+h*0.75} L{x+w*0.2},{y+h*0.55} L{x+w*0.38},{y+h*0.7} L{x+w*0.55},{y+h*0.5} '
            f'L{x+w*0.8},{y+h*0.72} L{x+w},{y+h*0.6} L{x+w},{y+h} L{x},{y+h} z" fill="#2a2320"/>')


def window(u, group, presets, sliders, sel=1, preset_name="Basic #324", kf=False, kfs=()):
    o = [rect(0, 0, W, H, BG, 0)]
    # Menü
    o.append(f'<rect x="0" y="0" width="{W}" height="30" fill="#f3f3f3"/>')
    mx = 14
    for m in u["menu"]:
        o.append(t(mx, 21, m, 14, "#111"))
        mx += tw(m, 14) + 26
    # Symbolleiste
    o.append(f'<rect x="0" y="30" width="{W}" height="40" fill="#0f1013"/>')
    for i in range(5):
        o.append(rect(12 + i * 34, 38, 24, 24, PANEL2, 4))
    o.append(rect(190, 38, 64, 24, PANEL2, 4) + t(222, 55, u["zoom"], 13, INK, 600, "middle"))
    o.append(rect(700, 37, 170, 26, PANEL2, 4, LINE, 1) + t(785, 55, u["suspend"], fit(u["suspend"], 13, 160), INK, 600, "middle"))
    o.append(rect(1340, 37, 248, 26, ACC, 4) + t(1464, 55, u["back"] + "  (F12)", fit(u["back"] + "  (F12)", 13, 238), "#111", 700, "middle"))
    # Navigation
    o.append(rect(6, 76, 214, 818, PANEL, 6))
    ny = 104
    for i, n in enumerate(u["nav"]):
        ind = 18 if i == 0 else 34
        o.append(t(ind, ny, n, fit(n, 14, 214 - ind), INK if i in (0, 1) else MUT, 600 if i == 0 else 400))
        ny += 30
    o.append(rect(14, 852, 96, 30, PANEL2, 4, ACC, 1) + t(62, 872, u["nav_tabs"][0], fit(u["nav_tabs"][0], 13, 88), INK, 600, "middle"))
    o.append(t(160, 872, u["nav_tabs"][1], fit(u["nav_tabs"][1], 13, 96), MUT, 400, "middle"))
    # Vorlagen
    o.append(rect(226, 76, 534, 478, PANEL, 6))
    o.append(t(240, 102, u["presets"], 14, INK, 700))
    o.append(rect(316, 86, 330, 26, PANEL2, 4, LINE, 1) + t(328, 104, "⌂  " + group + "   ▾", 13, INK))
    o.append(t(664, 104, "↑", 16, INK) + t(694, 104, "✓", 14, INK) + t(724, 104, "☷", 16, INK))
    o.append(rect(240, 122, 506, 28, "#1b1d22", 4, LINE, 1) + t(254, 141, "⌕  " + u["search"], 13, MUT))
    for i, name in enumerate(presets):
        cx, cy = 246 + (i % 3) * 168, 166 + (i // 3) * 186
        c1, c2 = THUMB[i % len(THUMB)]
        o.append(f'<defs><linearGradient id="th{i}{group[:2]}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/>'
                 f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs>')
        o.append(f'<rect x="{cx}" y="{cy}" width="150" height="130" rx="4" fill="url(#th{i}{group[:2]})"/>')
        if i == sel:
            o.append(rect(cx - 4, cy - 4, 158, 138, "none", 5, ACC, 3))
            o.append(rect(cx + 20, cy + 140, 110, 22, ACC, 3) + t(cx + 75, cy + 156, name, 13, "#111", 700, "middle"))
        else:
            o.append(t(cx + 75, cy + 156, name, 13, INK, 400, "middle"))
    # Regler
    o.append(rect(226, 560, 534, 334, PANEL, 6))
    o.append(t(240, 590, u["specialisation"], fit(u["specialisation"], 13, 132), MUT))
    o.append(f'<line x1="380" y1="586" x2="740" y2="586" stroke="{MUT}" stroke-width="3"/><circle cx="560" cy="586" r="8" fill="{INK}"/>')
    sy = 640
    for name, lo, mid, hi, val in sliders:
        o.append(t(308, sy + 26, name, fit(name, 13, 74), INK, 600, "end"))
        for j, lab in enumerate((lo, mid, hi)):
            o.append(rect(320 + j * 110, sy, 70, 24, PANEL2, 4) + t(355 + j * 110, sy + 17, lab, 12, INK, 400, "middle"))
        o.append(rect(650, sy, 80, 24, "#1b1d22", 4, LINE, 1) + t(690, sy + 17, val, 12, INK, 600, "middle"))
        o.append(f'<line x1="320" y1="{sy+44}" x2="730" y2="{sy+44}" stroke="{ACC}" stroke-width="4"/>'
                 f'<circle cx="480" cy="{sy+44}" r="9" fill="{INK}"/>')
        sy += 80
    # Vorschau
    o.append(rect(766, 76, 828, 640, "#000", 0))
    o.append(t(830, 150, u["status"], 14, INK) + t(1010, 150, "⚡ " + u["preset_label"].format(preset_name), 14, INK))
    o.append(scene(830, 162, 700, 394))
    # Wiedergabe und Zeitleiste
    o.append(rect(766, 716, 828, 178, "#121316", 0))
    o.append(t(1140, 760, "◀|", 20, INK, 700, "middle") + rect(1160, 738, 44, 36, ACC, 6)
             + t(1182, 763, "❚❚", 16, "#111", 800, "middle") + t(1226, 760, "|▶", 20, INK, 700, "middle"))
    o.append(rect(1060, 784, 246, 22, PANEL2, 4) + t(1183, 800, u["playline"], 12, INK, 400, "middle"))
    o.append(f'<line x1="780" y1="826" x2="1580" y2="826" stroke="{ACC}" stroke-width="4"/>')
    for k in range(0, 33):
        x = 780 + k * 25
        o.append(f'<line x1="{x}" y1="816" x2="{x}" y2="{822 if k % 4 else 812}" stroke="{MUT}"/>')
    o.append(f'<line x1="1240" y1="808" x2="1240" y2="852" stroke="{RED}" stroke-width="3"/>')
    for x in kfs:
        o.append(f'<path d="M{x},834 l8,8 l-8,8 l-8,-8 z" fill="{ACC}" stroke="#111"/>')
    o.append(rect(772, 862, max(104, tw(u["keyframes"], 13) + 40), 26, ACC if kf else PANEL2, 4) + t(786, 880, ("☑ " if kf else "☐ ") + u["keyframes"], 13, "#111" if kf else INK, 700))
    return o


def svg(parts, vb=(0, 0, W, H)):
    x, y, w, h = vb
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">'
            f'<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>' + "".join(parts) + "</svg>")


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "de"
    here = Path(__file__).resolve().parent
    u = json.loads((here / "strings" / f"{lang}.json").read_text(encoding="utf-8"))["ui"]
    dest = here.parent / lang / "m"
    dest.mkdir(parents=True, exist_ok=True)
    base = lambda **k: window(u, u["filter_group"], u["filter_presets"], u["sliders"], **k)
    L = u["letters"]
    imgs = {}

    # Hauptfenster mit Kennbuchstaben
    # G: um den letzten Menuepunkt (Hilfe), Position wie in window() berechnet
    hx = 14 + sum(tw(m, 14) + 26 for m in u["menu"][:-1])
    hw = tw(u["menu"][-1], 14) + 14
    o = base()
    o += [frame(6, 76, 214, 818), letter(196, 100, "A"),
          frame(226, 76, 534, 818), letter(736, 100, "B"),
          frame(766, 76, 828, 640), letter(1570, 100, "C"),
          frame(766, 716, 828, 178), letter(1570, 740, "D"),
          frame(2, 2, hx - 12, 66), letter(300, 50, "E"),
          frame(1336, 34, 256, 32), letter(1310, 50, "F")]
    o += [frame(hx - 6, 3, hw, 25), letter(hx - 6 + hw + 30, 16, "G")]
    imgs["mainui"] = svg(o)

    # Ausschnitte
    # Navigation kompakt: nur die Eintraege, Reiter direkt darunter
    n = len(u["nav"])
    tab_y = 104 + n * 30
    nav = [rect(0, 0, 226, tab_y + 50, BG), rect(6, 76, 214, tab_y - 30, PANEL, 6)]
    ny = 104
    for i, name in enumerate(u["nav"]):
        nav.append(t(18 if i == 0 else 34, ny, name, fit(name, 14, 214 - (18 if i == 0 else 34)), INK if i in (0, 1) else MUT, 600 if i == 0 else 400))
        ny += 30
    nav.append(rect(14, tab_y - 18, 96, 30, PANEL2, 4, ACC, 1) + t(62, tab_y + 2, u["nav_tabs"][0], fit(u["nav_tabs"][0], 13, 88), INK, 600, "middle"))
    nav.append(t(160, tab_y + 2, u["nav_tabs"][1], fit(u["nav_tabs"][1], 13, 96), MUT, 400, "middle"))
    imgs["ui-a"] = svg(nav, (0, 70, 226, tab_y - 30))
    imgs["ui-b"] = svg(base(), (220, 70, 546, 830))
    imgs["ui-c"] = svg(base(), (760, 70, 840, 650))
    imgs["ui-d"] = svg(base(kfs=(1000, 1300), kf=True), (760, 710, 840, 190))
    imgs["ui-e"] = svg(base(), (0, 0, W, 72))

    # Ein Regler mit Erklärung
    o = base()
    parts = u["slider_parts"]
    o += [marker(520, 684, 1), marker(355, 616, 2), marker(465, 616, 3), marker(575, 616, 4), marker(690, 616, 5)]
    lab = "   ".join(f"{i+1}. {p}" for i, p in enumerate(parts))
    o.append(rect(222, 712, 542, 44, "#000", 0) + t(236, 740, lab, 13, INK, 600))
    imgs["slider"] = svg(o, (220, 596, 546, 162))

    # Workshop Schnellstart: Gruppe und Vorlage wählen
    o = base()
    o += [marker(620, 99, 3), marker(400, 230, 3)]
    imgs["workshop-quickstart-2"] = svg(o, (220, 70, 1380, 660))
    # Zurück zum Schnittprogramm
    o = base()
    o += [frame(1336, 34, 256, 32), marker(1300, 50, 5)]
    imgs["workshop-quickstart-3"] = svg(o, (760, 0, 840, 120))
    # Keyframes einschalten
    o = base(kf=True)
    kw = max(104, tw(u["keyframes"], 13) + 40)
    o += [frame(770, 860, kw + 4, 30), marker(kw + 806, 875, 2)]
    imgs["workshop-keyframes-1"] = svg(o, (760, 710, 840, 190))
    # Zwei Keyframes und Regler
    o = window(u, u["rays_group"], u["rays_presets"], u["rays_sliders"], sel=0, preset_name=u["rays_presets"][0],
               kf=True, kfs=(780, 1240))
    o += [frame(236, 634, 512, 62), marker(260, 616, 3), marker(788, 800, 3), marker(1240, 796, 4)]
    imgs["workshop-keyframes-2"] = svg(o, (220, 560, 1380, 340))
    # Übergang wählen
    o = window(u, u["transition_group"], u["transition_presets"], u["sliders"], sel=2,
               preset_name=u["transition_presets"][2])
    o += [marker(620, 99, 3), marker(760, 230, 3)]
    imgs["workshop-transition-1"] = svg(o, (220, 70, 1380, 660))

    # Menü Hilfe geöffnet, "Aktivieren..." markiert (nur wenn die Sprache die Texte hat)
    if "help_menu" in u:
        o = base()
        items = u["help_menu"]
        mw = max(tw(i, 14) for i in items if i != "-") + 60
        mh = sum(10 if i == "-" else 28 for i in items) + 12
        mx0 = min(hx - 6, W - mw - 10)
        o.append(rect(hx - 6, 3, hw, 25, "#cce4f7", 2))
        o.append(t(hx, 21, u["menu"][-1], 14, "#111"))
        o.append(f'<rect x="{mx0+4}" y="34" width="{mw}" height="{mh}" fill="#000" opacity=".35"/>')
        o.append(rect(mx0, 30, mw, mh, "#f7f7f7", 0, "#a0a0a0", 1))
        y = 36
        for k, it in enumerate(items):
            if it == "-":
                o.append(f'<line x1="{mx0+8}" y1="{y+5}" x2="{mx0+mw-8}" y2="{y+5}" stroke="#ccc"/>')
                y += 10
                continue
            if k == u["help_activate"]:
                o.append(rect(mx0 + 2, y, mw - 4, 26, "#cce4f7", 2))
                o.append(frame(mx0 - 2, y - 2, mw + 4, 30))
                o.append(marker(mx0 + mw + 28, y + 13, 2))
            o.append(t(mx0 + 28, y + 18, it, 14, "#111"))
            y += 28
        right = max(mx0 + mw + 60, hx + hw + 40)
        imgs["activate-menu"] = svg(o, (0, 0, min(W, max(right, 640)), mh + 44))

    # Startbild
    o = [rect(0, 0, 1200, 500, "#0f1013", 0), scene(0, 0, 1200, 500, "s"),
         f'<rect x="0" y="300" width="1200" height="200" fill="#000" opacity=".55"/>',
         t(60, 400, "proDAD " + u["title"] + " 6", 64, "#fff", 800), t(64, 450, u["splash_sub"], 24, ACC, 600)]
    imgs["splash"] = svg(o, (0, 0, 1200, 500))

    files = []
    for name, s in imgs.items():
        p = dest / f"{name}.svg"
        p.write_text(s, encoding="utf-8")
        files.append(str(p))
    subprocess.run(["node", str(here / "render.js"), *files], check=True)
    for p in files:
        Path(p).unlink()


if __name__ == "__main__":
    main()
