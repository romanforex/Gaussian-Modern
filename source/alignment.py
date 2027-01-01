"""Regression tests for level edges in the exported Gaussian Modern outlines."""
from unicodedata import normalize

from fontTools.agl import toUnicode
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen


def straight_edges(glyph, name):
    """Yield straight segments, including the implicit closing edge of a contour."""
    pen = RecordingPen()
    glyph.draw(pen)
    first = current = None
    for op, pts in pen.value:
        if op == 'moveTo':
            first = current = pts[0]
        elif op == 'closePath':
            if first != current:
                yield current, first
        elif pts:
            if op == 'lineTo':
                yield current, pts[0]
            elif op in ('curveTo', 'qCurveTo') and pts[-1] == current:
                # A doubled-back bracket can have the right bounds but print a loop.
                assert all(p == current for p in pts), (name, 'loop at', current)
            current = pts[-1]


def check_rounded_edges(glyph, name, level, expected):
    """Check the actual turns into a horizontal stroke, in either winding.

    The contact must be flat, and its two ends must continue into curves
    with horizontal tangents. A square replacement has the same bounds
    but fails this test. Include the implicit closing edge in Type 1.
    """
    pen = RecordingPen()
    glyph.draw(pen)
    found = 0
    for op, points in pen.value:
        if op == 'moveTo':
            start = current = points[0]
            segments = []
        elif op == 'closePath':
            if current != start:
                segments.append((current, start))
            for i, seg in enumerate(segments):
                if len(seg) != 2 or abs(seg[0][0] - seg[1][0]) < 85:
                    continue
                if seg[0][1] != level or seg[1][1] != level:
                    continue
                before, after = segments[i - 1], segments[(i + 1) % len(segments)]
                assert len(before) > 2 and len(after) > 2, (name, 'square corner', seg)
                assert before[-2][1] == after[1][1] == level, (name, 'uneven join', seg)
                assert before[-3][1] != level and after[2][1] != level, (name, 'flat turn', seg)
                found += 1
        elif points:
            segments.append((current, *points))
            current = points[-1]
    assert found == expected, (name, 'rounded contacts', level, found, expected)


def text_rules(style):
    """Each (height, minimum length, count) tests continuous edges in font units."""
    italic = 'Italic' in style
    xheight = 521 if 'Semibold' in style else 515
    rules = {
        'A': [(0, 150 if italic else 110, 2)], 'AE': [(0, 150, 2)],
        'D': [(710, 300, 1)], 'Eth': [(710, 300, 1)],
        'P': [(710, 290, 1)], 'R': [(710, 260, 1)],
        'one': [(0, 300, 1)], 'w': [(xheight, 100, 2)],
        'k': [(745, 150, 1), (xheight, 90, 1), (0, 85, 2)],
        'i': [(xheight, 140, 1), (0, 150, 1)],
        'dcroat': [(745, 150, 1), (0, 150, 1)],
        'blank': [(-137, 350, 1), (194, 35, 2)],
        'visiblespace': [(-137, 350, 1), (194, 35, 2)],
    }
    for name in 'pq':
        rules[name] = [(-220, 85, 1)] if italic else [(-228, 200, 1)]
    for name in ('threesuperior', 'threequarters'):
        rules[name] = [(436 if 'Semibold' in style else 432, 50, 1)]
    if style == 'SemiboldItalic':
        rules['dcroat'] += [(624, 330, 1), (676, 330, 1)]
    if not italic:
        rules['b'] = [(0, 65, 1), (745, 150, 1)]
        rules['l'] = [(730 if style == 'Semibold' else 745, 130, 1), (0, 200, 1)]
        for name, count in [('d', 1), ('f', 1), ('h', 2), ('m', 3), ('n', 2),
                            ('r', 1), ('u', 1), ('T_h', 3), ('ff', 2), ('fi', 2),
                            ('fl', 2), ('ffi', 3), ('ffl', 3), ('ij', 1)]:
            minimum = 135 if name in ('d', 'u') else 150
            rules[name] = [(0, minimum, count)]
        rules['f'].append((xheight, 50, 2))
        rules['T_h'] += [(710, 700, 1), (661 if style == 'Semibold' else 670, 350, 1)]
    return rules


def check_alignment(glyphs, style):
    """Check flats independently of round extrema, accent height and italic angle."""
    math = style == 'Math'
    rules = text_rules('Regular' if math else style)
    if math:
        del rules['T_h']
        rules.update({'mb.' + n: r for n, r in text_rules('Semibold').items()
                      if len(n) == 1 or n == 'one'})
        rules['up.uni0391'] = rules['A']
        rules['up.uni03A1'] = rules['P']
        rules['am.Supset'] = [(375, 275, 1)]
        for prefix, top, bottom in [('mi.', 703, 0), ('mbi.', 726, -23)]:
            for letter in ['D', 'P', 'R', 'GreekRHO']:
                rules[prefix + letter] = [(top, 270, 1)]
            rules[prefix + 'k'] = [(bottom, 85, 2)]
        for prefix in ('mi.', 'gr.', 'up.', 'mbi.'):
            rules[prefix + 'Delta'] = [(733 if prefix == 'mbi.' else 710, 30, 1)]

    # Keep the contact tests separate from the length checks. In particular
    # the original three feet of m have different widths and curvature.
    rounded = {}
    if 'Italic' not in style:
        prefixes = ('', 'mb.') if math else ('',)
        for prefix in prefixes:
            for letter, count in [('m', 3), ('n', 2), ('h', 2), ('k', 2), ('r', 1),
                                  ('p', 1), ('q', 1), ('d', 1), ('u', 1), ('A', 2)]:
                rounded[prefix + letter] = [(-228 if letter in 'pq' else 0, count)]
            rounded[prefix + 'k'].append((521 if prefix or style == 'Semibold' else 515, 1))
        if style != 'Semibold':
            rounded['i'] = [(515, 1), (0, 1)]
            rounded['f'] = [(0, 1)]
            rounded['ij'] = [(0, 1)]
        if math:
            rounded['up.uni0391'] = rounded['A']

    # Include precomposed accents and the wider math script-size variants.
    for name in glyphs.keys():
        base = name.removesuffix('.ssty1').removesuffix('.ssty2')
        if base not in rules and '.' not in base:
            chars = normalize('NFD', toUnicode(base))
            if len(chars) > 1 and chars[0] in 'ADRhknru':
                base = chars[0]
        if base in rules and name not in rules:
            rules[name] = rules[base]
            # Aring is a separate drawing, with its own original serif construction.
            if base in rounded and name.split('.')[0] != 'Aring':
                rounded[name] = rounded[base]

    # These angled strokes belong to the script and Fraktur alphabets or to
    # the matching bevels of the summation signs. Keep the exceptions local.
    angled = {
        'ex.summationdisplay', 'ex.summationtext', 'op.summation', 'native.u23B2',
        'sy.calB', 'sy.calI', 'sy.calL', 'sy.calP', 'sy.calR', 'sy.calT',
        'native.u1D4D1', 'native.u1D4D8', 'native.u1D4DB', 'native.u1D4DF',
        'native.u1D4E1', 'native.u1D4E3', 'native.u1D504', 'native.u1D509',
        'native.u1D50D', 'native.u1D517', 'native.u1D56C', 'native.u1D57F',
    }
    missing = rules.keys() - glyphs.keys()
    assert not missing, (style, 'missing outlines', sorted(missing))
    for name in glyphs.keys():
        base = name.removesuffix('.ssty1').removesuffix('.ssty2')
        edges = []
        diagonals = []
        for (x0, y0), (x1, y1) in straight_edges(glyphs[name], name):
            dx, dy = abs(x1 - x0), abs(y1 - y0)
            if dy == 0:
                edges.append((dx, y0))
            elif dx >= 55 and dy <= min(6, 0.08 * dx):
                assert math and base in angled, (style, name, 'shallow line', (x0, y0), (x1, y1))
            if base in ('Lslash', 'lslash') and dx >= 65 and 180 < min(y0, y1) and max(y0, y1) < 530:
                diagonals.append((y1 - y0) / (x1 - x0))
        if base in ('Lslash', 'lslash'):
            # Two parallel edges emerge on either side of the stem.
            assert len(diagonals) == 4 and all(0.37 < m < 0.53 for m in diagonals), (
                style, name, 'missing or misaligned stroke', diagonals)
            assert max(diagonals) - min(diagonals) < 0.03, (style, name, 'uneven stroke')
        if 'Italic' not in style and base in ('IJ', 'ij', 'Germandbls'):
            pen = BoundsPen(None)
            glyphs[name].draw(pen)
            bearing = glyphs[name].width - pen.bounds[2]
            assert 25 <= bearing <= 110, (style, name, 'right side bearing', bearing)
        if name in rounded and base in ('m', 'mb.m'):
            # Flat sections alone would miss a curve dipping below the baseline.
            bounds = BoundsPen(glyphs)
            glyphs[name].draw(bounds)
            assert bounds.bounds[1] == 0, (name, 'foot below baseline', bounds.bounds)
        for y, count in rounded.get(name, ()):
            check_rounded_edges(glyphs[name], name, y, count)
        for y, length, count in rules.get(name, ()):
            found = sum(dx >= length and abs(level - y) <= 0.5 for dx, level in edges)
            assert found == count, (style, name, 'level edges', y, length, found, count)
    return len(rules)
