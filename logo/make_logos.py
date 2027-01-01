"""Writes the Otium logo SVGs with the lettering converted to outlines.
Usage: python make_logos.py path/to/LibertinusSerif-Regular.ttf"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = Path(__file__).parent
MARK = ('<path d="M47 5A45 45 0 0 0 47 95A25 45 0 0 1 47 5Z" fill="{c}"/>'
        '<path d="M55 7.3A43 43 0 0 1 55 92.7" fill="none" stroke="{c}" stroke-width="3.6"/>')
SMALL = ('<path d="M45 8A42 42 0 0 0 45 92A22 42 0 0 1 45 8Z" fill="{c}"/>'
         '<path d="M57 11A40 40 0 0 1 57 89" fill="none" stroke="{c}" stroke-width="7"/>')

font = TTFont(sys.argv[1])
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()


def outline(text, x, y, size):
    k, pen = size / font["head"].unitsPerEm, SVGPathPen(glyphs, lambda v: f"{v:.2f}")
    for ch in text:
        g = glyphs[cmap[ord(ch)]]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return pen.getCommands(), x


def save(name, w, h, body, bg=None):
    rect = f'<rect width="{w:.0f}" height="{h}" fill="{bg}"/>' if bg else ""
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}">'
        f'<title>Otium</title>{rect}{body}</svg>', encoding="utf-8")


word, end = outline("Otium", 124, 78, 92)
for tone, c in (("black", "#202122"), ("white", "#ffffff")):
    save(f"otium-mark-{tone}.svg", 100, 100, MARK.format(c=c))
    save(f"otium-logo-{tone}.svg", end + 4, 100, MARK.format(c=c) + f'<path d="{word}" fill="{c}"/>')
save("otium-favicon.svg", 100, 100, SMALL.format(c="#202122"), "#ffffff")
pad = f'<g transform="translate(25 25)">{MARK.format(c="#ffffff")}</g>'
save("otium-avatar.svg", 150, 150, pad, "#202122")
