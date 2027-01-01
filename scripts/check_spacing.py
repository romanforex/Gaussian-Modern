"""Check text pairs against compiled OpenType kerning and Type 1 AFM values.

Run inside a checkout with fonttools, skia-pathops and uharfbuzz installed.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
from unicodedata import category
import pathops
from fontTools.t1Lib import T1Font
from fontTools.ttLib import TTFont
import uharfbuzz as hb

ROOT = Path(__file__).resolve().parent.parent


def check(path):
    ps = path.suffix == '.pfb'
    if ps:
        otf = ROOT / 'fonts' / 'otf' / (path.stem + '.otf')
        cmap = TTFont(otf).getBestCmap()
        glyphs = T1Font(str(path)).getGlyphSet()
        kern = {}
        ligatures = {}
        for line in path.with_suffix('.afm').read_text().splitlines():
            if line.startswith('KPX '):
                _, a, b, k = line.split()
                kern[a, b] = int(k)
            if line.startswith('C ') and ' ; L ' in line:
                pieces = [part.strip() for part in line.split(';')]
                name = next(item[2:] for item in pieces if item.startswith('N '))
                for piece in pieces:
                    if piece.startswith('L '):
                        _, b, lig = piece.split()
                        ligatures[name, b] = lig
    else:
        f = TTFont(path)
        font = hb.Font(hb.Face(path.read_bytes()))
        cmap = f.getBestCmap()
        glyphs = f.getGlyphSet()

    @lru_cache(None)
    def outline(name):
        p = pathops.Path()
        glyphs[name].draw(p.getPen())
        return p

    chars = [c for c in cmap if category(chr(c))[0] in 'LN']
    failures = []
    ligs = 0
    for first, second in product(chars, repeat=2):
        if ps:
            a, b = cmap[first], cmap[second]
            if (a, b) in ligatures:
                ligs += 1
                continue
            left = outline(a)
            dx, dy = glyphs[a].width + kern.get((a, b), 0), 0
        else:
            buf = hb.Buffer()
            buf.add_str(chr(first) + chr(second))
            buf.guess_segment_properties()
            hb.shape(font, buf)
            if len(buf.glyph_infos) == 1:
                ligs += 1
                continue
            a, b = [f.getGlyphName(gi.codepoint) for gi in buf.glyph_infos]
            left = outline(a)
            p, q = buf.glyph_positions
            dx = p.x_advance + q.x_offset - p.x_offset
            dy = p.y_advance + q.y_offset - p.y_offset
        right = outline(b)
        if left.bounds[2] <= right.bounds[0]+dx or left.bounds[3] <= right.bounds[1]+dy or left.bounds[1] >= right.bounds[3]+dy:
            continue
        shifted = right.transform(1, 0, 0, 1, dx, dy)
        overlap = abs(pathops.op(left, shifted, pathops.PathOp.INTERSECTION).area)
        if overlap > 0.1:
            failures.append((a, b, round(overlap, 2)))
    print(path.name, len(chars)**2, 'pairs', ligs, 'ligatures', len(failures), 'overlaps', failures[:5], flush=True)
    return not failures


if __name__ == '__main__':
    paths = sorted((ROOT / 'fonts').glob('*/GaussianModern-*'))
    results = [check(p) for p in paths if p.suffix in ('.otf', '.ttf', '.pfb')]
    assert len(results) == 12 and all(results)
