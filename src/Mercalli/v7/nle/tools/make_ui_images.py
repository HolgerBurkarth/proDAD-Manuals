#!/usr/bin/env python3
"""Draws the synthetic images of the Mercalli 7 plug-in manual.

Usage:   python3 make_ui_images.py de
Texts:   strings/<lang>.json
Output:  ../<lang>/m/*.png
"""
import base64
import json
import math
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

FONT = "Inter, 'DejaVu Sans', 'Noto Sans CJK JP', sans-serif"
BG, CARD, LINE = "#101010", "#1a1a1a", "#2e2e2e"
FIELD, BUTTON, ACTIVE = "#2a2a2a", "#424242", "#5a5a5a"
INK, MUTED, DIM = "#ececec", "#b4b4b4", "#6c6c6c"
GOLD, RED, GREEN = "#fdbd00", "#e0322b", "#90e08f"
ASSETS = Path(__file__).resolve().parent / "assets"
LOGO = "data:image/svg+xml;base64," + base64.b64encode((ASSETS / "prodad.svg").read_bytes()).decode()
WORDMARKS = json.loads((ASSETS / "wordmarks.json").read_text(encoding="utf-8"))


def text_width(s, size):
    """Rough text width; CJK glyphs are as wide as the font size."""
    return sum(size if ord(c) >= 0x2E80 else size * 0.56 for c in s)


def fit(s, size, width):
    w = text_width(s, size)
    return size if w <= width else round(max(7, size * width / w), 1)


def text(x, y, s, size=12, fill=INK, weight=400, anchor="start", width=None):
    if width:
        size = fit(s, size, width)
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def rect(x, y, w, h, fill, r=5, stroke=None, sw=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}/>'


def card(x, y, w, h):
    return rect(x, y, w, h, CARD, 6, LINE)


def label(x, y, s, width=None):
    return text(x, y, s, 12.5, INK, 700, width=width)


def button(x, y, w, s, style="normal", h=25):
    fill, ink = {"normal": (BUTTON, INK), "gold": (GOLD, "#111"), "off": ("#212121", DIM), "active": (ACTIVE, INK)}[style]
    return rect(x, y, w, h, fill, 6) + text(x + w / 2, y + h / 2 + 4.5, s, 12, ink, 500, "middle", w - 12)


def combo(x, y, w, s, center=False, active=False):
    c = x + w - 14
    out = rect(x, y, w, 23, ACTIVE if active else (BUTTON if center else FIELD), 5)
    out += (text(x + w / 2 - 6, y + 16, s, 12, INK, 400, "middle", w - 44) if center
            else text(x + 9, y + 16, s, 12, INK, 400, width=w - 38))
    return out + f'<path d="M{c-4},{y+14} l4,-4 l4,4" stroke="{INK}" fill="none" stroke-width="1.3"/>'


def toggle(x, y, on, s="", disabled=False, width=None):
    fill = ("#5c4a10" if on else "#333") if disabled else (GOLD if on else "#444")
    knob = "#777" if disabled else ("#111" if on else "#ddd")
    return (rect(x, y, 23, 13, fill, 6.5) + f'<circle cx="{x + (16.5 if on else 6.5)}" cy="{y+6.5}" r="4.6" fill="{knob}"/>'
            + text(x + 29, y + 11, s, 12, DIM if disabled else INK, width=width))


def slider(x, y, w, pos, value, unit="%", disabled=False):
    k = x + w * pos
    c = DIM if disabled else GOLD
    return (rect(x, y - 2, w, 4, "#444", 2) + rect(x, y - 2, w * pos, 4, c, 2)
            + f'<circle cx="{k}" cy="{y}" r="7" fill="{"#999" if disabled else "#fff"}"/>'
            + rect(x + w + 14, y - 10, 38, 20, FIELD, 4) + text(x + w + 33, y + 4, value, 11.5, DIM if disabled else INK, 400, "middle")
            + text(x + w + 58, y + 4, unit, 12, MUTED))


def letter(x, y, ch):
    return (f'<circle cx="{x}" cy="{y}" r="16" fill="{RED}" stroke="#fff" stroke-width="2"/>'
            + text(x, y + 6, ch, 17, "#fff", 800, "middle"))


def step(x, y, n):
    return rect(x - 14, y - 14, 28, 28, RED, 4, "#fff", 2) + text(x, y + 6, f"{n}.", 16, "#fff", 800, "middle")


def frame(x, y, w, h):
    return rect(x, y, w, h, "none", 7, RED, 3)


def logo(x, y, w):
    """Original proDAD logo."""
    return f'<image x="{x}" y="{y}" width="{w}" height="{w * 2330 / 3550}" href="{LOGO}"/>'


def wordmark_width(name, cap):
    return WORDMARKS["names"][name]["width"] * cap / WORDMARKS["cap_height"]


def wordmark(x, base, name, cap=35, line=3):
    """Product name in Anna (outlines) with the grey underline of the plug-in banners."""
    k = cap / WORDMARKS["cap_height"]
    return (f'<path transform="translate({x} {base}) scale({k})" fill="{GOLD}" d="{WORDMARKS["names"][name]["path"]}"/>'
            + rect(x, base + line * .6, wordmark_width(name, cap), line, "#d9dadb", 0))


def window(w, h, title, name, footer=True):
    """Window with title bar, gold frame, brand and green menu button."""
    end = 109 + wordmark_width(name, 35)
    return [rect(0, 0, w, h, BG, 0), rect(0, 0, w, 33, "#1b1f27", 0), text(18, 21, title, 12.5, INK),
            text(w - 80, 22, "?", 14, INK), text(w - 34, 22, "✕", 13, INK),
            rect(1.5, 35, w - 3, h - 37, "none", 3, GOLD, 3),
            logo(27, 46, 67), wordmark(109, 83, name),
            rect(end + 14, 45, 16, 46, GREEN, 5),
            f'<path d="M{end+17},71 l5,-5 l5,5" stroke="#111" fill="none" stroke-width="1.4"/>']


def left_column(s, analyzed=True, compact=False):
    """Cards "Camera" and "Stabilization"."""
    o = [label(26, 119, s["camera"]), card(24, 126, 287, 160 if not compact else 128),
         combo(39, 135, 252, "Turbo", active=True), text(39, 176, s["optics"], 11.5, MUTED, width=250),
         combo(39, 182, 252, s["no_fisheye"], center=True),
         toggle(41, 214, True, s["rs1"], width=215), text(88, 241, s["rs2"], 12)]
    y = 0
    if compact:
        y = -32
    else:
        o.append(toggle(41, 257, False, s["keep_dynamic"], width=215))
    o += [label(26, 306 + y, s["stabilization"]),
          text(311, 306 + y, s["analyzed" if analyzed else "required"], 12, INK, 400, "end", 185),
          card(24, 313 + y, 287, 134),
          button(39, 321 + y, 223, s["analyze_again" if analyzed else "analyze"], "normal" if analyzed else "gold"),
          text(279, 339 + y, "↺", 15, DIM, 400, "middle"),
          button(39, 354 + y, 57, "+", "normal" if analyzed else "off", 29), button(233, 354 + y, 57, "−", "normal" if analyzed else "off", 29),
          text(165, 376 + y, "72%" if analyzed else "42%", 21, MUTED, 600, "middle"),
          text(39, 399 + y, s["steadier"], 11.5, MUTED), text(290, 399 + y, s["less_zoom"], 11.5, MUTED, 400, "end"),
          text(167, 417 + y, s["no_border"], 11.5, MUTED, 400, "middle")]
    if analyzed:
        o.append(text(167, 434 + y, s["current_zoom"], 11.5, MUTED, 400, "middle", 270))
    return o


def view_column(s):
    return [label(346, 119, s["view"]), card(344, 126, 273, 165), combo(361, 135, 238, s["view_result"]),
            toggle(363, 173, True, s["logo"], True), combo(438, 167, 161, s["chart_off"], center=True),
            text(361, 212, s["remap"], 11.5, MUTED), combo(361, 216, 238, s["cubic"]),
            text(361, 259, s["processing"], 11.5, MUTED, width=240)]


def tab_panel(s, active):
    """Tab strip and the content of one tab."""
    o, x = [], 654
    widths = [text_width(n, 11.8) + 16 for n in s["tabs"]]
    k = min(1, 320 / sum(widths))
    for i, name in enumerate(s["tabs"]):
        w = widths[i] * k
        if i == active:
            o += [rect(x, 50, w, 20, "#2b2b2b", 3), rect(x, 68, w, 2, GOLD, 0)]
        o.append(text(x + w / 2, 64, name, 11.8 * k, INK, 400, "middle"))
        x += w
    o.append(rect(650, 70, 324, 1, "#555", 0))

    def group(y, name, pos, value, unit="%", switch=None):
        off = switch is False
        head = label(656, y, name) if switch is None else toggle(656, y - 11, switch) + label(686, y, name, 280)
        return [head, card(654, y + 9, 316, 46), slider(676, y + 32, 208, pos, value, unit, off)]

    if active == 0:
        o += group(94, s["pan"], .7, "70") + group(174, s["roll"], .7, "70", switch=True)
    elif active == 1:
        o += [label(656, 94, s["border_mode"]), card(654, 101, 316, 86), combo(667, 111, 290, s["no_border"]),
              toggle(669, 153, True, s["fill"], width=260)]
        o += group(210, s["hide_zoom"], .7, "70") + group(290, s["dyn_scale"], 0, "0")
    elif active == 2:
        o += group(94, s["x_axis"], .95, "95", switch=False) + group(174, s["y_axis"], .95, "95", switch=False)
        o += group(254, s["zoom_comp"], .5, "50", switch=False)
    elif active == 3:
        o += group(94, s["rotation"], .5, "0", "°") + group(174, s["image_size"], .38, "100")
    else:
        o.append(card(654, 80, 316, 220))
        o += [text(666, 104 + i * 15, line, 11.5, MUTED) for i, line in enumerate(s["info"])]
    return o


def main_dialog(s, tab=0, analyzed=True):
    return (window(991, 528, "proDAD Mercalli Pro 7.0  -- High accuracy video stabilizer", "MERCALLI")
            + left_column(s, analyzed) + view_column(s) + tab_panel(s, tab)
            + [toggle(26, 462, True, s["enlarge"]),
               button(343, 487, 108, s["reset"]), button(463, 487, 177, s["revert"], "off"),
               button(747, 487, 108, s["ok"], "gold"), button(867, 487, 107, s["cancel"])])


def compact_dialog(s):
    return (window(335, 500, "proDAD Mercalli Pro 7.0", "MERCALLI") + left_column(s, compact=True)
            + [toggle(26, 432, False, s["enlarge"]), button(100, 460, 105, s["ok"], "gold"), button(213, 460, 105, s["cancel"])])


def number(x, y, value, unit="%"):
    return (rect(x, y, 46, 22, FIELD, 4) + text(x + 23, y + 15, value, 11.5, INK, 400, "middle")
            + text(x + 52, y + 15, unit, 12, MUTED))


def rt_dialog(s):
    r = s["rt"]
    o = window(900, 462, "proDAD Mercalli RT 7.0  -- Real-time video stabilizer", "MERCALLI RT")
    o += [text(450, 58, r["score"], 11.5, MUTED, 400, "middle"), text(410, 78, "57", 12, INK, 600, "middle"),
          text(500, 78, "-65", 12, INK, 600, "middle"), text(410, 96, r["stability"], 11, MUTED, 400, "middle"),
          text(500, 96, r["realtime"], 11, MUTED, 400, "middle", 110)]
    o += [label(26, 130, s["camera"]), card(24, 138, 270, 246), combo(36, 146, 246, r["camera"], active=True),
          text(36, 193, r["improve"], 11.5, MUTED, width=246)]
    for i, name in enumerate(r["options"]):
        o.append(toggle(38, 206 + i * 28, i == 2, name, width=212))
    o += [text(36, 336, r["smoothing"], 11.5, MUTED), slider(44, 360, 156, .9, "90"), toggle(26, 396, True, s["enlarge"])]
    o += [label(322, 130, s["view"]), card(320, 138, 266, 82), combo(332, 146, 242, s["view_result"]),
          toggle(334, 178, True, s["logo"], True), toggle(456, 178, False, r["cross"]),
          toggle(334, 199, False, r["diagnosis"]), toggle(456, 199, False, r["limits"]),
          text(332, 242, s["remap"], 11.5, MUTED), combo(332, 248, 242, s["cubic"]),
          text(332, 294, r["border"], 11.5, MUTED), combo(332, 300, 242, r["border_value"], active=True),
          text(332, 346, r["scale"], 11.5, MUTED), slider(340, 366, 156, .3, "103")]
    x = 612
    o += [toggle(x, 58, True, r["rs"], True, 230), card(x, 76, 262, 32), text(x + 14, 96, r["sensor"], 11.5, MUTED), number(x + 186, 81, "100"),
          toggle(x, 118, True, s["dyn_scale"], width=230), card(x, 136, 262, 62), text(x + 14, 156, r["latency"], 11.5, MUTED), number(x + 186, 141, "60"),
          text(x + 14, 185, r["max_scale"], 11.5, MUTED), number(x + 186, 170, "130"),
          label(x + 2, 220, r["max_border"], 256), card(x, 228, 262, 32), number(x + 186, 233, "15"),
          label(x + 2, 282, r["aware"], 256), card(x, 290, 262, 62), text(x + 14, 310, r["prev"], 11.5, MUTED, width=165), number(x + 186, 295, "6", ""),
          text(x + 14, 339, r["next"], 11.5, MUTED, width=165), number(x + 186, 324, "0", "")]
    return o + [button(332, 420, 108, s["reset"]), button(452, 420, 174, s["revert"], "off"), button(766, 420, 108, s["close"], "gold")]


def cmos_dialog(s):
    c = s["cf"]
    return window(580, 386, "proDAD CMOS Fixr Pro 7.0", "CMOS FIXR") + [
        label(26, 122, s["presets"]), card(24, 130, 256, 42), button(36, 138, 110, c["precise"], "active"), button(158, 138, 110, c["fast"]),
        label(26, 196, c["method"]), card(24, 204, 256, 112), combo(36, 212, 232, c["method_value"], active=True),
        toggle(38, 246, False, c["faster"], True, 200), text(36, 279, c["avoid"], 11.5, MUTED), combo(36, 285, 232, c["mirror"], active=True),
        label(304, 122, s["view"]), card(302, 130, 256, 108), combo(314, 138, 232, s["view_result"]),
        text(314, 179, s["remap"], 11.5, MUTED), combo(314, 185, 232, s["cubic"]), toggle(316, 216, True, s["logo"], True),
        label(304, 262, c["sensor"]), card(302, 270, 256, 46), number(314, 282, "100"), button(404, 281, 142, c["estimate"]),
        button(99, 340, 168, s["revert"], "off"), button(450, 340, 108, s["close"], "gold")]


def enhanzr_dialog(s):
    p = s["pe"]

    def group(x, y, name, pos, value):
        return [label(x + 2, y, name), card(x, y + 8, 256, 42), rect(x + 14, y + 19, 50, 20, FIELD, 4),
                text(x + 39, y + 33, value, 11.5, INK, 400, "middle"), rect(x + 78, y + 27, 160, 4, "#444", 2),
                rect(x + 78, y + 27, 160 * pos, 4, GOLD, 2), f'<circle cx="{x+78+160*pos}" cy="{y+29}" r="7" fill="#fff"/>']
    return (window(580, 386, "proDAD Picture Enhanzr 7.0", "PIC ENHANZR")
            + [label(334, 52, s["presets"]), card(332, 60, 226, 40), button(342, 67, 100, p["intensive"]), button(450, 67, 100, p["normal"])]
            + group(24, 140, p["dynamics"], .5, "100 %") + group(302, 140, p["brightness"], .5, "100 %")
            + [label(26, 212, p["tiles"]), card(24, 220, 256, 42), combo(38, 229, 228, "6 x 6", active=True)]
            + group(302, 212, p["saturation"], .5, "0 %")
            + [combo(38, 280, 228, s["view_result"]), toggle(40, 314, True, s["logo"], True), toggle(316, 284, False, p["safe"]),
               button(27, 344, 102, s["reset"]), button(141, 344, 168, s["revert"], "off"), button(450, 344, 108, s["close"], "gold")])


def denoisr_dialog(s):
    d = s["dn"]
    o = window(700, 400, "proDAD Denoisr 7.0  -- Reducing noise in video", "DENOISR")
    o = [part for part in o if ">?</text>" not in part]  # Denoisr has no help button in its title bar
    o += [label(362, 56, s["presets"]), card(360, 64, 314, 40)]
    o += [button(376 + i * 74, 71, 62, n, "active" if i == 1 else "normal") for i, n in enumerate(["I", "II", "III", "IV"])]
    for x, title, rows in [(26, d["luma"], [(d["luma_image"], .22, "40.0"), (d["luma_motion"], .17, "30.0")]),
                           (360, d["chroma"], [(d["chroma_image"], .27, "50.0"), (d["chroma_motion"], .22, "40.0")])]:
        o += [label(x + 2, 140, title), card(x, 148, 314, 190)]
        for i, (name, pos, value) in enumerate(rows):
            y = 176 + i * 84
            o += [label(x + 18, y, name, 285), card(x + 16, y + 8, 282, 44), slider(x + 36, y + 30, 160, pos, value)]
    return o + [button(182, 356, 168, s["revert"], "off"), button(566, 356, 108, s["close"], "gold")]


def scene(x, y, w, h, key, zoom=1.0, angle=0, dx=0, dy=0, edge="#000"):
    """Simple drawn landscape, clipped to a frame; can be zoomed, moved and rotated."""
    cx, cy = x + w / 2, y + h / 2
    smear = ""
    if edge == "replicate":  # repeat the outermost pixels: rows to the left and right, columns up and down
        edge, far = "#000", w
        for side, ridge, field in [(x - far, .62, .7), (x + w - 1, .46, .72)]:
            smear += (f'<rect x="{side}" y="{y}" width="{far + 1}" height="{h}" fill="url(#sky{key})"/>'
                      f'<rect x="{side}" y="{y+h*ridge}" width="{far + 1}" height="{h*(1-ridge)}" fill="#48607a"/>'
                      f'<rect x="{side}" y="{y+h*field}" width="{far + 1}" height="{h*(1-field)}" fill="#4f7a4a"/>')
        smear += (f'<rect x="{x-far}" y="{y-h}" width="{w+2*far}" height="{h+1}" fill="#4f86c0"/>'
                  f'<rect x="{x-far}" y="{y+h-1}" width="{w+2*far}" height="{h}" fill="#4f7a4a"/>'
                  f'<rect x="{x+w*.44}" y="{y+h-1}" width="{w*.22}" height="{h}" fill="#c9bfa8"/>')
    art = smear + (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sky{key})"/>'
           f'<circle cx="{x+w*.72}" cy="{y+h*.36}" r="{h*.09}" fill="#fff3c4"/>'
           f'<path d="M{x},{y+h*.62} L{x+w*.22},{y+h*.34} L{x+w*.4},{y+h*.56} L{x+w*.58},{y+h*.3} L{x+w*.82},{y+h*.58} '
           f'L{x+w},{y+h*.46} V{y+h} H{x} z" fill="#48607a"/>'
           f'<path d="M{x},{y+h*.7} Q{x+w*.5},{y+h*.58} {x+w},{y+h*.72} V{y+h} H{x} z" fill="#4f7a4a"/>'
           f'<path d="M{x+w*.44},{y+h} L{x+w*.51},{y+h*.66} L{x+w*.54},{y+h*.66} L{x+w*.66},{y+h} z" fill="#c9bfa8"/>')
    return (f'<defs><linearGradient id="sky{key}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f86c0"/>'
            f'<stop offset="1" stop-color="#dbe8f0"/></linearGradient><clipPath id="clip{key}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#clip{key})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{edge}"/>'
            f'<g transform="translate({dx},{dy}) rotate({angle},{cx},{cy}) translate({cx},{cy}) scale({zoom}) translate({-cx},{-cy})">{art}</g></g>')


def chart_menu(s):
    items = s["chart_menu"]
    o = [rect(0, 0, 330, sum(11 if i == "-" else 27 for i in items) + 14, "#202020", 6, "#444")]
    y = 7
    for i, item in enumerate(items):
        if item == "-":
            o.append(rect(16, y + 5, 298, 1, "#444", 0))
            y += 11
            continue
        if i == 0:
            o += [rect(6, y, 318, 26, GOLD, 5), text(20, y + 18, "✓", 13, "#111", 700)]
        o.append(text(48, y + 18, item, 12.5, "#111" if i == 0 else INK))
        y += 27
    return o, (0, 0, 330, y + 7)


def border_samples(s):
    names, o = s["border_samples"], [rect(0, 0, 900, 176, "#fff", 0)]
    args = [dict(angle=0), dict(zoom=1.25, angle=4), dict(angle=5, dx=14, dy=-14), dict(angle=5, dx=14, dy=-14, edge="replicate")]
    for i, name in enumerate(names):
        x = 6 + i * 224
        o += [scene(x, 6, 214, 134, f"b{i}", **args[i]), rect(x, 6, 214, 134, "none", 0, "#444", 1),
              text(x + 107, 162, name, 13, "#222", 600, "middle", 214)]
        if i == 3:  # outline of the real picture
            o.append(f'<clipPath id="edge"><rect x="{x}" y="6" width="214" height="134"/></clipPath><g clip-path="url(#edge)">'
                     f'<rect x="{x}" y="6" width="214" height="134" transform="translate(14,-14) rotate(5,{x+107},73)" '
                     f'fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="5 4"/></g>')
    return o, (0, 0, 900, 176)


def overlay(s):
    a, b, c = s["overlay"]
    return [scene(0, 0, 800, 400, "o"), rect(215, 100, 370, 200, "#141414", 12),
            wordmark(400 - wordmark_width("MERCALLI", 38) / 2, 152, "MERCALLI", 38), text(400, 200, a, 22, "#fff", 600, "middle", 340), text(400, 226, b, 13, MUTED, 400, "middle"),
            text(400, 264, c, 14, GOLD, 600, "middle", 340)], (0, 0, 800, 400)


def compare(s):
    return [scene(0, 0, 400, 260, "c1", angle=-5, dx=6, dy=8), scene(400, 0, 400, 260, "c2", zoom=1.12),
            rect(399, 0, 2, 260, GOLD, 0),
            rect(12, 12, 130, 26, "#000a", 4), text(77, 30, s["compare"][0], 13, "#fff", 600, "middle"),
            rect(658, 12, 130, 26, "#000a", 4), text(723, 30, s["compare"][1], 13, "#fff", 600, "middle")], (0, 0, 800, 260)


def host(s):
    h = s["host"]
    o = [rect(0, 0, 1000, 540, "#16181c", 8), text(16, 23, h["title"], 14, MUTED, 600)]
    o += [rect(12, 38, 270, 490, "#23262c", 6), text(26, 64, h["browser"], 15, INK, 700)]
    for i, name in enumerate(h["tree"]):
        last = i == len(h["tree"]) - 1
        if last:
            o.append(rect(56, 160, 170, 28, "#2c3038", 5, GOLD, 2))
        o.append(text(28 + i * 18 + (4 if last else 0), 100 + i * 39, ("" if last else "▾  ") + name, 13.5, INK, 600 if last else 400))
    o += [rect(294, 38, 330, 310, "#23262c", 6), text(308, 64, h["panel"], 15, INK, 700), text(312, 104, h["effect"], 14, INK, 600),
          button(312, 122, 200, h["button"], "gold", 30)]
    o += [rect(636, 38, 352, 310, "#23262c", 6), text(650, 64, h["preview"], 15, INK, 700), scene(650, 88, 324, 200, "h", zoom=1.1)]
    o += [rect(294, 360, 694, 168, "#23262c", 6), text(308, 386, h["track"], 14, MUTED, 700), rect(350, 416, 470, 64, "#3d6fa8", 5),
          text(364, 453, h["clip"], 14, "#fff", 600)]
    o += [f'<line x1="170" y1="194" x2="470" y2="410" stroke="{RED}" stroke-width="3.5" marker-end="url(#arrow)"/>',
          rect(280, 290, 80, 24, RED, 4), text(320, 307, h["drag"], 13, "#fff", 700, "middle"),
          step(260, 62, 1), step(256, 174, 2), step(540, 137, 3)]
    return o, (0, 0, 1000, 540)


def fisheye(s):
    """House and fence, once bent by a fisheye lens and once straight."""
    w, h = 390, 250

    def bend(px, py, k):
        u, v = (px - w / 2) / (w / 2), (py - h / 2) / (w / 2)
        f = (1 + k) / (1 + k * (u * u + v * v) * 1.6)
        return w / 2 + u * f * w / 2, h / 2 + v * f * w / 2

    def shape(points, k, x0, fill="none", stroke="none", sw=2):
        out = []
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            for i in range(25):
                px, py = bend(ax + (bx - ax) * i / 24, ay + (by - ay) * i / 24, k)
                out.append(f"{px + x0:.1f},{py + 32:.1f}")
        return f'<polyline points="{" ".join(out)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

    def box(x1, y1, x2, y2):
        return [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]

    o = [rect(0, 0, 800, 316, "#fff", 0)]
    for n, k in enumerate([.42, 0]):
        x0 = 4 + n * 402
        o += [f'<clipPath id="fe{n}"><rect x="{x0}" y="32" width="{w}" height="{h}"/></clipPath><g clip-path="url(#fe{n})">',
              rect(x0, 32, w, h, "#a9c8e6", 0), rect(x0, 206, w, h, "#6f9a63", 0),
              shape(box(42, 34, 348, 200), k, x0, "#d8c7a4", "#8a7650")]
        o += [shape([(42, y), (348, y)], k, x0, stroke="#bba679", sw=1.5) for y in (62, 90, 118, 146, 174)]
        o += [shape(box(a, b, a + 42, b + 40), k, x0, "#54718f", "#fff", 3) for a in (66, 138, 210, 282) for b in (50, 116)]
        o += [shape([(10, y), (380, y)], k, x0, stroke="#5b4632", sw=6) for y in (208, 228)]
        o += [shape([(a, 200), (a, 240)], k, x0, stroke="#5b4632", sw=6) for a in range(27, 380, 42)]
        o += ["</g>", rect(x0, 32, w, h, "none", 0, "#444", 1), text(x0 + w / 2, 21, s["fisheye"][n], 15, "#222", 700, "middle", w)]
    # the corner of the house shows the difference
    for n, k in enumerate([.42, 0]):
        x0 = 4 + n * 402
        o.append(shape([(42, 34), (348, 34)], k, x0, stroke=RED, sw=4))
    o += [text(4 + w / 2, 304, s["fisheye"][2], 13, "#444", 400, "middle", w), text(406 + w / 2, 304, s["fisheye"][3], 13, "#444", 400, "middle", w)]
    return o, (0, 0, 800, 316)


def rolling_shutter(s):
    """The three kinds of rolling-shutter faults; the dashed outline shows the undistorted house."""
    w, h = 290, 200
    faults = [lambda y: (34 * (y / h - .5), 0),
              lambda y: (17 * math.sin(y / h * 2 * math.pi * 1.1), 11 * math.sin(y / h * 2 * math.pi * 1.1 + 1.2)),
              lambda y: (4.5 * math.sin(y / h * 2 * math.pi * 9), 2.5 * math.sin(y / h * 2 * math.pi * 7))]

    def shape(points, x0, fault, fill="none", stroke="none", sw=2):
        out = []
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            for i in range(61):
                px, py = ax + (bx - ax) * i / 60, ay + (by - ay) * i / 60
                dx, dy = fault(py)
                out.append(f"{x0 + px + dx:.1f},{32 + py + dy:.1f}")
        return f'<polyline points="{" ".join(out)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

    def box(x1, y1, x2, y2):
        return [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]

    o = [rect(0, 0, 900, 262, "#fff", 0)]
    for n, fault in enumerate(faults):
        x0 = 5 + n * 300
        o += [f'<clipPath id="rs{n}"><rect x="{x0}" y="32" width="{w}" height="{h}"/></clipPath><g clip-path="url(#rs{n})">',
              rect(x0, 32, w, h, "#a9c8e6", 0), rect(x0, 192, w, h, "#6f9a63", 0), shape(box(75, 22, 215, 172), x0, fault, "#d8c7a4", "#8a7650")]
        o += [shape([(75, y), (215, y)], x0, fault, stroke="#bba679", sw=1.2) for y in range(40, 172, 18)]
        o += [shape(box(a, b, a + 26, b + 34), x0, fault, "#54718f", "#fff", 2) for a in (88, 132, 176) for b in (36, 88)]
        o += [shape([(a, 22), (a, 172)], x0, fault, stroke=RED, sw=3.5) for a in (75, 215)]
        o += [f'<rect x="{x0 + 75}" y="54" width="140" height="150" fill="none" stroke="#fff" stroke-width="1.6" stroke-dasharray="6 4"/>', "</g>",
              rect(x0, 32, w, h, "none", 0, "#444", 1), text(x0 + w / 2, 21, s["rolling_shutter"][n], 15, "#222", 700, "middle", w),
              text(x0 + w / 2, 252, s["rolling_shutter"][n + 3], 13, "#444", 400, "middle", w)]
    return o, (0, 0, 900, 262)


def chart(s):
    """Example of the pan chart in the preview (colours and layout as in the plug-in)."""
    w, top, height = 900, 250, 150
    mid = top + height / 2

    def shake(t, a, b):  # strong shaking in the second quarter, calm afterwards
        return (.16 + .84 * math.exp(-((t - .36) / .11) ** 2)) * (math.sin(t * a) + .55 * math.sin(t * b + 1)) / 1.55

    curves = []
    for a, b, size, fill, line in [(61, 143, 62, "#006e28", "#00d264"), (83, 171, 40, "#14328c", "#0078f0")]:
        points = " ".join(f"{x},{mid - size * shake(x / w, a, b):.1f}" for x in range(0, w + 1, 2))
        curves.append((f'<polygon points="0,{mid} {points} {w},{mid}" fill="{fill}"/>', f'<polyline points="{points}" fill="none" stroke="{line}" stroke-width="1.8"/>'))
    o = [scene(0, 0, w, 400, "ch"), rect(0, top, w, height, "#141414", 0)]
    o += [rect(0, y, w, 1, "#282828", 0) for y in range(int(mid) - 60, int(mid) + 61, 15)]
    o += [rect(0, mid - 1, w, 2, "#5a5a5a", 0)] + [c[0] for c in curves] + [c[1] for c in curves]
    o += [rect(0, top, w, 3, "#f7a519", 0), rect(620, top + 3, 2, height - 3, "#f00000", 0)]
    o += [step(324, top - 22, 1), step(480, top - 22, 2), step(621, top - 22, 3)]
    return o, (0, 0, w, 400)


def tray_window(s, x, y, state):
    """Status window of the automatic analysis (360 px wide, as in the plug-in)."""
    t = s["tray"]
    title, status, buttons = {"run": (t["running"], t["progress"], ["hide", "cancel"]),
                              "canceled": (t["canceled"], t["export_ends"], ["close"])}[state]
    h = 244 if state == "run" else 268
    o = [rect(x, y, 360, h, "#0e0e10", 8, "#f2b600", 1.5), wordmark(x + 12, y + 32, "MERCALLI", 19, 2),
         text(x + 12, y + 58, title, 13.5, "#f3f3f3", 700, width=336), text(x + 12, y + 77, status, 12, "#b4b4bc", width=336)]
    ty = y + 90
    if state == "run":
        o += [rect(x + 12, ty, 336, 4, "#34343b", 0), rect(x + 12, ty, 239, 4, "#f2b600", 0)]
    else:
        ty += 16
        o.append(text(x + 12, ty, t["question"], 12, "#f3f3f3", width=336))
    ty += 12
    for i, (on, name) in enumerate([(True, t["auto"]), (False, t["only_export"])]):
        sx, sy = x + 12 + i * 20, ty + 8 + i * 30
        o += [rect(sx, sy, 28, 14, "#f2b600" if on else "#0e0e10", 7, "#f2b600" if on else "#b4b4bc", 1),
              f'<circle cx="{sx + (21 if on else 7)}" cy="{sy + 7}" r="4" fill="{"#0e0e10" if on else "#b4b4bc"}"/>',
              text(sx + 36, sy + 11.5, name, 12, "#f3f3f3", width=270)]
    ty += 76
    words, line = t["always"].split(" "), ""
    if len(words) == 1:  # no spaces (Japanese, Chinese)
        words = [t["always"][:26], t["always"][26:]]
    for word in words:
        if text_width(f"{line} {word}", 12) > 380:
            o.append(text(x + 12, ty, line, 12, "#b4b4bc", width=336))
            ty, line = ty + 16, ""
        line = f"{line} {word}".strip()
    o.append(text(x + 12, ty, line, 12, "#b4b4bc", width=336))
    bx = x + 348
    for key in reversed(buttons):
        w = max(80, text_width(t[key], 12) + 24)
        bx -= w
        c = "#ff6b6b" if key == "cancel" else "#8a8a93"
        o += [rect(bx, y + h - 40, w, 28, "none", 0, c, 1), text(bx + w / 2, y + h - 21.5, t[key], 12, "#ff6b6b" if key == "cancel" else "#f3f3f3", 400, "middle", w - 10)]
        bx -= 8
    return o


def tray_icon(x, y, size=20):
    """Symbol "M" of the notification area."""
    k = size / 16
    m = "M3,12 V3 Q3,1.6 4.4,1.6 H11.6 Q13,1.6 13,3 V12 H11 V3.4 H9 V12 H7 V3.4 H5 V12 z"
    return rect(x, y, size, size, "#111", 2) + f'<g transform="translate({x},{y}) scale({k})"><path d="{m}" fill="#fbbe00"/><rect x="3" y="13" width="10" height="1.2" fill="#d9dadb"/></g>'


def taskbar(y, w):
    return [rect(0, y, w, 42, "#dfe7f0", 0), f'<path d="M{w-172},{y+24} l5,-5 l5,5" stroke="#333" fill="none" stroke-width="1.5"/>',
            tray_icon(w - 148, y + 11), rect(w - 114, y + 15, 14, 11, "none", 1, "#333", 1.4), rect(w - 100, y + 18, 2, 5, "#333", 0),
            text(w - 14, y + 18, "10:15", 11, "#222", 400, "end"), text(w - 14, y + 33, "15.01.2027", 11, "#222", 400, "end")]


def tray_progress(s):
    o = [rect(0, 0, 620, 330, "#24272d", 0), rect(0, 0, 212, 288, "#1a1c21", 0), rect(20, 24, 172, 97, "#000", 0), scene(20, 24, 172, 97, "t", zoom=1.1)]
    for i, c in enumerate(["#3d6fa8", "#3d6fa8", "#4c7d57"]):
        o.append(rect(20, 160 + i * 36, [150, 172, 120][i], 26, c, 3))
    o += taskbar(288, 620) + tray_window(s, 248, 34, "run")
    o += [step(232, 82, 1), step(232, 158, 2), step(232, 252, 3), rect(467, 294, 30, 30, "none", 5, RED, 3), step(418, 309, 4)]
    return o, (0, 0, 620, 330)


def tray_menu(s):
    t, w = s["tray"], 460
    o = [rect(0, 0, w, 190, "#24272d", 0)] + taskbar(148, w)
    o += [rect(120, 12, 260, 126, "#202020", 6, "#4a4a4a"), text(152, 38, t["show"], 12.5, INK, 700, width=218), rect(130, 50, 240, 1, "#444", 0),
          text(130, 76, "✓", 13, GOLD, 700), text(152, 76, t["auto"], 12.5, INK, width=218), text(172, 106, t["only_export"], 12.5, INK, width=198),
          f'<path d="M322,150 L322,141" stroke="{RED}" stroke-width="3"/>', rect(307, 154, 30, 30, "none", 5, RED, 3)]
    return o, (0, 0, w, 190)


def svg(parts, box):
    x, y, w, h = box
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}"><defs>'
            f'<marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker>'
            f'</defs>{"".join(parts)}</svg>')


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "de"
    here = Path(__file__).resolve().parent
    s = json.loads((here / "strings" / f"{lang}.json").read_text(encoding="utf-8"))
    dest = here.parent / lang / "m"
    dest.mkdir(parents=True, exist_ok=True)
    full = (0, 0, 991, 528)
    images = {}

    marked = main_dialog(s) + [frame(18, 104, 299, 186), letter(300, 106, "A"), frame(18, 293, 299, 160), letter(326, 372, "B"),
                               frame(338, 104, 285, 193), letter(606, 106, "C"), frame(646, 44, 332, 196), letter(812, 236, "D"),
                               frame(238, 40, 28, 56), letter(284, 62, "G")]
    images["mainui"] = marked, full
    images["ui-a"] = main_dialog(s), (14, 102, 308, 190)
    images["ui-b"] = main_dialog(s), (14, 290, 308, 164)
    images["ui-c"] = main_dialog(s), (334, 102, 294, 196)
    for i, (name, height) in enumerate([("movement", 200), ("border", 312), ("perspective", 278), ("image", 200)]):
        images[f"tab-{name}"] = main_dialog(s, i), (644, 42, 336, height)
    images["analysis-required"] = main_dialog(s, analyzed=False), (14, 290, 308, 164)
    images["compact"] = compact_dialog(s), (0, 0, 335, 500)
    images["mercalli-rt"] = rt_dialog(s), (0, 0, 900, 462)
    images["cmos-fixr"] = cmos_dialog(s), (0, 0, 580, 386)
    images["picture-enhanzr"] = enhanzr_dialog(s), (0, 0, 580, 386)
    images["denoisr"] = denoisr_dialog(s), (0, 0, 700, 400)
    images["workshop-steps"] = main_dialog(s) + [step(330, 146, 1), step(330, 333, 2), step(330, 368, 3), step(801, 470, 4)], full
    images["chart-menu"] = chart_menu(s)
    images["border-modes"] = border_samples(s)
    images["overlay"] = overlay(s)
    images["compare"] = compare(s)
    images["host-filter"] = host(s)
    images["fisheye"] = fisheye(s)
    images["rolling-shutter"] = rolling_shutter(s)
    images["chart"] = chart(s)
    images["tray-progress"] = tray_progress(s)
    images["tray-menu"] = tray_menu(s)
    images["tray-canceled"] = tray_window(s, 4, 4, "canceled"), (0, 0, 368, 276)
    images["splash"] = [scene(0, 0, 1200, 460, "s"), rect(0, 280, 1200, 180, "#000b", 0), logo(44, 310, 180), wordmark(250, 378, "MERCALLI 7", 62, 5),
                        text(252, 420, s["splash_sub"], 23, "#fff", 600, width=900)], (0, 0, 1200, 460)

    files = []
    for name, (parts, box) in images.items():
        p = dest / f"{name}.svg"
        p.write_text(svg(parts, box), encoding="utf-8")
        files.append(p)
    subprocess.run(["node", str(here / "render.js"), *map(str, files)], check=True)
    for p in files:
        p.unlink()


if __name__ == "__main__":
    main()
