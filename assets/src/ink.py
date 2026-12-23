"""What every drawing shares: colors, fonts turned into outlines, and motion."""

import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.misc.transform import Transform
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
REPOS = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
FONTS = REPOS / 'portfolio/assets/fonts'

LIGHT = dict(
    ink='#101010', soft='#6b6059', accent='#c4360b', on_accent='#ffffff', mark='#f9cfc1', rule='#f3ebe5',
    margin='#f4b9a4', sheet='#fffdfb', card='#ffffff', line='#d8ccc5', border='#eee6e1',
    phone='#101010', ok='#0a6640', ok_soft='#e6f5ec', warn='#7a5300', warn_soft='#fff0c2',
    tape='#e04010', tape_alpha='.3', logo='#101010',
)
DARK = dict(
    ink='#f6f2ef', soft='#a89d96', accent='#ff7048', on_accent='#101010', mark='#5a2a1b', rule='#1d2026',
    margin='#6b2a15', sheet='#141210', card='#1f1c1a', line='#4a413d', border='#2e2826',
    phone='#05070a', ok='#6fd3a2', ok_soft='#11301f', warn='#f3c35b', warn_soft='#3a2d10',
    tape='#ff7048', tape_alpha='.42', logo='#eceef0',
)


# --------------------------------------------------------------------- text


class Face:
    """A font that turns strings into SVG outlines."""

    def __init__(self, file, weight=None):
        face = hb.Face(hb.Blob.from_file_path(str(FONTS / file)))
        self.upem = face.upem
        self.font = hb.Font(face)
        if weight:
            self.font.set_variations({'wght': weight})

    def shape(self, text, size, track=0):
        """The (glyph id, x) pairs of a line, in pixels, and its total width."""
        if not text:
            return [], 0
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.font, buffer)
        scale = size / self.upem
        x = 0
        glyphs = []
        for info, at in zip(buffer.glyph_infos, buffer.glyph_positions):
            if not info.codepoint:
                raise ValueError(f'a character of {text!r} is missing from the font')
            glyphs.append((info.codepoint, (x + at.x_offset) * scale))
            x += at.x_advance + track / scale
        return glyphs, x * scale

    def width(self, text, size, track=0):
        return self.shape(text, size, track)[1]

    def outlines(self, text, size, x, y, track=0):
        """One path per visible glyph, with the baseline starting at (x, y)."""
        scale = size / self.upem
        for glyph, dx in self.shape(text, size, track)[0]:
            pen = SVGPathPen(None, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
            self.font.draw_glyph_with_pen(
                glyph, TransformPen(pen, Transform(scale, 0, 0, -scale, x + dx, y))
            )
            if path := pen.getCommands():
                yield path

    def text(self, text, size, x, y, fill, anchor='start', attrs='', track=0):
        if anchor != 'start':
            x -= self.width(text, size, track) / (2 if anchor == 'middle' else 1)
        path = ''.join(self.outlines(text, size, x, y, track))
        return f'<path fill="{fill}"{attrs} d="{path}"/>'


# ------------------------------------------------------------------- motion


STILL = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'


class Loop:
    """Animations written in seconds that share one clock.

    A drawing must make sense without them: that is what readers who ask for
    less motion see. So everything is drawn where it ends up, and the loop only
    says where it was before that.
    """

    def __init__(self, seconds, times='infinite'):
        self.seconds, self.times = seconds, times
        self.css = ''

    def move(self, name, prop, *points, ease='ease-in-out'):
        """Keyframes from (second, value) pairs. Equal neighbors are a hold."""
        points = list(points)
        if points[0][0] > 0:
            points.insert(0, (0, points[0][1]))
        if points[-1][0] < self.seconds:
            points.append((self.seconds, points[-1][1]))
        frames = ''.join(
            f'{t / self.seconds * 100:.1f}%{{{prop}:{value}}}' for t, value in points
        )
        self.css += (
            f'@keyframes {name}{{{frames}}}'
            f'.{name}{{animation:{name} {self.seconds}s {ease} {self.times}}}'
        )

    def show(self, name, *spans, fade=0.25, rest=1):
        """Visible inside each (from, to) span, hidden outside them."""
        points = []
        for start, end in spans:
            points += [(start, 0), (start + fade, 1)] if start > 0 else [(0, 1)]
            points += [(end, 1), (end + fade, 0)] if end < self.seconds else [(self.seconds, 1)]
        self.move(name, 'opacity', *points)
        if not rest:
            self.css += f'.{name}{{opacity:0}}'

    def travel(self, name, rest, *stops, ease='ease-in-out'):
        """Carries a drawing that ends at `rest` through (second, x, y) stops."""
        self.move(name, 'transform', *(
            (t, f'translate({x - rest[0]:g}px,{y - rest[1]:g}px)') for t, x, y in stops
        ), ease=ease)

    def pop(self, name, at, second):
        """Lands on the paper at `second`, growing from the point `at`."""
        self.move(name, 'transform', (second, 'scale(0)'), (second + 0.22, 'scale(1.18)'), (second + 0.36, 'none'))
        self.css += f'.{name}{{transform-origin:{at[0]:g}px {at[1]:g}px}}'


# ------------------------------------------------------------------ drawing


def svg(width, height, label, body, style=''):
    style = f'<style>{style}{STILL}</style>' if style else ''
    label = label.replace('&', '&amp;').replace('"', '&quot;')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{label}">'
        f'{style}{body}</svg>\n'
    )


def write(name, content):
    (OUT / name).write_text(content)
    print(f'{name}: {len(content) / 1024:.1f} KB')


def group(body, *classes, at=None):
    """Wraps a drawing, one <g> per moving part, optionally placed at a point."""
    for name in classes:
        body = f'<g class="{name}">{body}</g>'
    return f'<g transform="translate({at[0]:g} {at[1]:g})">{body}</g>' if at else body


def line(d, color, width=2.2, attrs=''):
    """A pen stroke."""
    return (
        f'<path fill="none" stroke="{color}" stroke-width="{width:g}" stroke-linecap="round" '
        f'stroke-linejoin="round"{attrs} d="{d}"/>'
    )


def box(x, y, width, height, radius, fill, stroke=None, weight=1.5, attrs=''):
    edge = f' stroke="{stroke}" stroke-width="{weight:g}"' if stroke else ''
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" rx="{radius:g}" '
        f'fill="{fill}"{edge}{attrs}/>'
    )


def dot(x, y, radius, fill, edge=None, weight=2):
    stroke = f' stroke="{edge}" stroke-width="{weight:g}"' if edge else ''
    return f'<circle cx="{x:g}" cy="{y:g}" r="{radius:g}" fill="{fill}"{stroke}/>'


def shape(d, fill, edge, weight=2):
    """A filled outline."""
    return f'<path fill="{fill}" stroke="{edge}" stroke-width="{weight:g}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'


def cross(c, x, y, size=1):
    """An X centered on (x, y)."""
    r = 5 * size
    return line(f'M{x - r:g} {y - r:g}l{2 * r:g} {2 * r:g}M{x + r:g} {y - r:g}l{-2 * r:g} {2 * r:g}', c['accent'], 2.6 * size)


def tick(c, x, y, size=1):
    """A check mark centered on (x, y)."""
    return line(f'M{x - 5 * size:g} {y + .5 * size:g}l{3.6 * size:g} {4 * size:g}l{7 * size:g} {-8.6 * size:g}', c['ok'], 2.4 * size)


def sheet(c, width, height, body):
    """A page of dotted paper with a drawing on it."""
    return (
        f'<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">'
        f'<circle cx="10" cy="10" r="1" fill="{c["line"]}" fill-opacity=".55"/></pattern></defs>'
        + box(1, 1, width - 2, height - 2, 12, c['sheet'], c['border'])
        + f'<rect x="8" y="8" width="{width - 16}" height="{height - 16}" fill="url(#dots)"/>' + body
    )
