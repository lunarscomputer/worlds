#!/usr/bin/env python3
"""Add ASCII quote mappings to the Worldly Neue VF cmap.

ufo2ft's variable-font path keeps only one unicode per glyph in cmap, so
U+0027/U+0022 (also mapped in the UFO sources alongside U+2032/U+2033)
are dropped. This patches the compiled VF after fontmake.
Usage: patch-neue-cmap.py <font.ttf> [...]
"""
import sys
from fontTools.ttLib import TTFont

FIXES = {0x0027: "quotesingle", 0x0022: "quotedbl"}

for path in sys.argv[1:]:
    font = TTFont(path)
    changed = 0
    for table in font["cmap"].tables:
        if table.format == 4 or table.format == 12:
            for cp, glyph in FIXES.items():
                if table.cmap.get(cp) != glyph:
                    table.cmap[cp] = glyph
                    changed += 1
    if changed:
        font.save(path)
    cm = font.getBestCmap()
    print(path, "0027->", cm.get(0x27), "0022->", cm.get(0x22))
