#!/usr/bin/env python3
"""Drop the Indic glyphs from a bundled font, in place.

Baloo 2 from Google Fonts is Latin + Vietnamese + Devanagari; the Devanagari
half (and its conjunct glyphs) was three quarters of the file, loaded by every
first visit on web. Everything else stays: all other characters, the weight
axis (AppText sets weights through FontVariation), kerning, names.

Run it again after replacing the font with a fresh download; running it on an
already cut font changes nothing.

  tool/voice/.venv/bin/python tool/subset_font.py assets/fonts/Baloo2.ttf
"""
from __future__ import annotations

import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

# Devanagari, Devanagari Extended, Vedic Extensions
INDIC = ((0x0900, 0x097F), (0xA8E0, 0xA8FF), (0x1CD0, 0x1CFF))


def main() -> int:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])
    before = path.stat().st_size
    font = TTFont(path)
    codepoints = font.getBestCmap()
    keep = [c for c in codepoints if not any(lo <= c <= hi for lo, hi in INDIC)]
    if len(keep) == len(codepoints):
        print(f'{path}: no Indic glyphs, nothing to do.')
        return 0
    options = subset.Options()
    options.layout_features = ['*']
    options.name_IDs = ['*']
    options.name_languages = ['*']
    options.notdef_outline = True
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=keep)
    cutter.subset(font)
    font.save(path)
    print(f'{path}: {len(codepoints) - len(keep)} characters dropped, {len(keep)} kept, '
          f'{before // 1024} KB -> {path.stat().st_size // 1024} KB')
    return 0


if __name__ == '__main__':
    sys.exit(main())
