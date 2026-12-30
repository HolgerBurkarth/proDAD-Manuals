#!/usr/bin/env python3
"""Converts the product names to outlines (font Anna) for make_ui_images.py.

Usage:   python3 make_wordmarks.py <path to Anna.ttf>
Output:  assets/wordmarks.json (paths in font units, baseline at y = 0)
Anna is a commercial font: never add the font file to this repository.
Needs the Python package fonttools. Only run it again when a name is added.
"""
import json
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

NAMES = ["MERCALLI", "MERCALLI RT", "CMOS FIXR", "PIC ENHANZR", "DENOISR", "MERCALLI 7"]


def main():
    font = TTFont(sys.argv[1])
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    result = {"cap_height": 0, "names": {}}
    for name in NAMES:
        x, pen = 0, SVGPathPen(glyphs, lambda v: f"{v:.0f}")
        for char in name:
            glyph = glyphs[cmap[ord(char)]]
            glyph.draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
            x += glyph.width
        result["names"][name] = {"width": x, "path": pen.getCommands()}
    result["cap_height"] = font["glyf"][cmap[ord("E")]].yMax
    dest = Path(__file__).resolve().parent / "assets" / "wordmarks.json"
    dest.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
