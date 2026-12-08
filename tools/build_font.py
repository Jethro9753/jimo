"""Embed a subset of the brush font into index.html.

Usage: python build_font.py <index.html> <MaShanZheng-Regular.ttf>

Collects every CJK character the page uses (outside the font block itself),
subsets the font to those glyphs plus digits and a little punctuation, and
writes it as a base64 WOFF2 @font-face between /*FONT:BEGIN*/ and /*FONT:END*/.
Run it again whenever the page's Chinese text changes.
"""
import base64
import io
import pathlib
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

BEGIN, END = "/*FONT:BEGIN*/", "/*FONT:END*/"


def main() -> None:
    html_path = pathlib.Path(sys.argv[1])
    font_path = pathlib.Path(sys.argv[2])
    html = html_path.read_text(encoding="utf-8")
    i, j = html.index(BEGIN), html.index(END)
    page = html[:i] + html[j:]

    chars = {ch for ch in page if ord(ch) >= 0x2E80}
    chars |= set("0123456789/×·+-:!?,. ")
    text = "".join(sorted(chars))

    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    options.hinting = False
    options.desubroutinize = True
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]  # keep copyright + licence

    font = TTFont(str(font_path))
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text=text)
    subsetter.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    data = buf.getvalue()

    b64 = base64.b64encode(data).decode("ascii")
    css = (
        "@font-face{font-family:'MoBrush';font-display:block;"
        f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
    )
    html = html[: i + len(BEGIN)] + css + html[j:]
    html_path.write_text(html, encoding="utf-8")
    print(f"{len(chars)} chars -> {len(data)} bytes woff2")


if __name__ == "__main__":
    main()
