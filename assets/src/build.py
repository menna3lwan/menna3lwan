#!/usr/bin/env python3
"""Draws every image in the profile README.

    pip install fonttools uharfbuzz pillow
    python3 assets/src/build.py <folder>

The folder holds checkouts of portfolio (fonts and app previews), flower-app,
tracking_app and exam_app (their own screens). Text is converted to outlines
because GitHub serves SVGs without web fonts.
"""

import re
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.misc.transform import Transform
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
REPOS = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
FONTS = REPOS / 'portfolio/assets/fonts'

LIGHT = dict(
    ink='#101010', accent='#c4360b', mark='#f9cfc1', rule='#f3ebe5',
    margin='#f4b9a4', card='#ffffff', line='#d8ccc5', border='#eee6e1',
    phone='#101010', ok='#0a6640', ok_soft='#e6f5ec', warn='#7a5300',
    warn_soft='#fff0c2', tape='#e04010', tape_alpha='.3', logo='#101010',
)
DARK = dict(
    ink='#f6f2ef', accent='#ff7048', mark='#5a2a1b', rule='#1d2026',
    margin='#6b2a15', card='#1a1817', line='#4a413d', border='#2e2826',
    phone='#05070a', ok='#6fd3a2', ok_soft='#11301f', warn='#f3c35b',
    warn_soft='#3a2d10', tape='#ff7048', tape_alpha='.42', logo='#eceef0',
)

STILL = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'


# --------------------------------------------------------------------- text


class Face:
    """A font that turns strings into SVG outlines."""

    def __init__(self, file, weight=None):
        face = hb.Face(hb.Blob.from_file_path(str(FONTS / file)))
        self.upem = face.upem
        self.font = hb.Font(face)
        if weight:
            self.font.set_variations({'wght': weight})

    def shape(self, text, size):
        """Yields (glyph id, x, y) in pixels and finally the total width."""
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.font, buffer)
        scale = size / self.upem
        x = 0
        glyphs = []
        for info, at in zip(buffer.glyph_infos, buffer.glyph_positions):
            glyphs.append((info.codepoint, (x + at.x_offset) * scale))
            x += at.x_advance
        return glyphs, x * scale

    def width(self, text, size):
        return self.shape(text, size)[1]

    def outlines(self, text, size, x, y):
        """One path per visible glyph, with the baseline starting at (x, y)."""
        scale = size / self.upem
        for glyph, dx in self.shape(text, size)[0]:
            pen = SVGPathPen(None, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
            self.font.draw_glyph_with_pen(
                glyph, TransformPen(pen, Transform(scale, 0, 0, -scale, x + dx, y))
            )
            if path := pen.getCommands():
                yield path

    def text(self, text, size, x, y, fill, anchor='start', attrs=''):
        if anchor != 'start':
            x -= self.width(text, size) / (2 if anchor == 'middle' else 1)
        path = ''.join(self.outlines(text, size, x, y))
        return f'<path fill="{fill}"{attrs} d="{path}"/>'


def svg(width, height, label, body, style=''):
    style = f'<style>{style}{STILL}</style>' if style else ''
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{label}">'
        f'{style}{body}</svg>\n'
    )


def write(name, content):
    (OUT / name).write_text(content)
    print(f'{name}: {len(content) / 1024:.1f} KB')


# --------------------------------------------------------------------- hero


def logo(c, x, y, height):
    """The letters start apart and settle into the logo, like the site's splash."""
    paths = dict(re.findall(r'<path id="([\w-]+)" (fill="[^"]+" d="[^"]+")/>', (SRC / 'logo.svg').read_text()))
    m = paths['m'].replace('#101010', c['logo'])
    return (
        f'<g transform="translate({x} {y}) scale({height / 320:.4f})">'
        f'<path class="m" {m}/>'
        f'<g class="ain">{"".join(f"<path {paths[p]}/>" for p in ("ain", "ain-shade", "ain-deep"))}</g>'
        '</g>'
    )


def hero(c, sans, pen):
    width, height, left = 520, 320, 42
    size, first, leading = 50, 116, 56
    parts = [
        '<defs><linearGradient id="f" x1="0" x2="1">'
        '<stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
        '</linearGradient><linearGradient id="v" x1="0" x2="0" y1="0" y2="1">'
        f'<stop stop-color="{c["margin"]}" stop-opacity="0"/><stop offset=".15" stop-color="{c["margin"]}"/>'
        f'<stop offset=".85" stop-color="{c["margin"]}"/><stop offset="1" stop-color="{c["margin"]}" stop-opacity="0"/>'
        f'</linearGradient><mask id="p"><rect width="{width}" height="{height}" fill="url(#f)"/></mask></defs>'
    ]
    # Ruled at half the headline's leading, with a rule just under each line.
    rules = ''.join(f'M0 {y}h{width}' for y in range((first + 8) % 28, height, 28))
    parts.append(f'<path mask="url(#p)" stroke="{c["rule"]}" d="{rules}"/>')
    parts.append(f'<rect x="22" width="2" height="{height}" fill="url(#v)"/>')

    parts.append(logo(c, left, 12, 46))
    glyphs = pen.outlines('Menna Elwan, software engineer', 28, 98, 47)
    parts.append(f'<g fill="{c["accent"]}" transform="rotate(-1.5 98 47)">')
    parts += [
        f'<path class="w" style="animation-delay:{0.7 + i * 0.03:.2f}s" d="{d}"/>'
        for i, d in enumerate(glyphs)
    ]
    parts.append('</g>')

    lines = ['I build Flutter apps', 'that keep working', 'when the network', 'doesn’t.']
    x = left + sans.width('that ', size)
    w = sans.width('keep working', size)
    top = first + leading - 38
    parts.append(
        f'<path class="mark" fill="{c["mark"]}" style="transform-origin:{x:.0f}px 0" d="'
        f'M{x - 5:.1f} {top + 3}q{w / 2:.1f} -5 {w + 9:.1f} -2l2 25q1 11 -2 21'
        f'q{-w / 2:.1f} 3 {-w - 8:.1f} 1l-3 -24z"/>'
    )
    for i, line in enumerate(lines):
        parts.append(sans.text(line, size, left, first + i * leading, c['ink']))

    parts.append('<g class="note" transform="rotate(-3 276 270)">')
    for i, line in enumerate(('psst... watch it', 'go offline')):
        parts.append(pen.text(line, 27, 268, 262 + i * 25, c['accent']))
    parts.append('</g>')
    parts.append(
        f'<path class="note" fill="none" stroke="{c["accent"]}" stroke-width="2.4" stroke-linecap="round" '
        'stroke-linejoin="round" d="M388 280c30 -12 66 -6 88 23m-14 -4l14 4l2 -14"/>'
    )
    style = (
        '@keyframes in{from{opacity:0}}'
        '@keyframes m{from{transform:translateX(112px);opacity:0}}'
        '@keyframes ain{from{transform:translate(-120px,-8px) rotate(-5deg);opacity:0}}'
        '@keyframes sweep{from{transform:scaleX(0)}}'
        '.m{animation:m 1.1s .1s cubic-bezier(.34,0,.2,1) both}'
        '.ain{transform-origin:120px 160px;animation:ain 1.1s .1s cubic-bezier(.34,0,.2,1.06) both}'
        '.w{animation:in .2s both}'
        '.mark{animation:sweep .7s 1.1s cubic-bezier(.3,0,.2,1) both}'
        '.note{animation:in .5s 1.9s both}'
    )
    label = 'Menna Elwan, software engineer. I build Flutter apps that keep working when the network doesn’t.'
    return svg(width, height, label, ''.join(parts), style)


# ------------------------------------------------------------- offline demo


LOOP = 12  # seconds


def track(name, prop, points):
    """Keyframes from (second, value) pairs; equal neighbours are a hold."""
    frames = ''.join(f'{t / LOOP * 100:.1f}%{{{prop}:{v}}}' for t, v in points)
    return f'@keyframes {name}{{{frames}}}'


def windows(name, shown):
    """Opacity that is 1 inside each (from, to) window and 0 outside."""
    points, fade = [], 0.25
    for start, end in shown:
        if start > 0:
            points += [(start, 0), (start + fade, 1)]
        else:
            points.append((0, 1))
        points += [(end, 1), (end + fade, 0)] if end < LOOP else [(LOOP, 1)]
    if points[0][0] > 0:
        points.insert(0, (0, 0))
    if points[-1][0] < LOOP:
        points.append((LOOP, 0))
    return track(name, 'opacity', points)


def offline(c, sans, bold):
    """An invoice app losing and regaining its connection.

    The picture at rest, and at both ends of the loop, is the offline state with
    two invoices waiting. That is what still viewers and reduced motion show.
    """
    width, height = 296, 320
    row, top = 37, 133
    x0, x1 = 62, 254  # content edges inside the screen

    def chip(text, fill, ink, right, y, cls=''):
        w = bold.width(text, 11) + 14
        return (
            f'<g class="{cls}"><rect x="{right - w:.1f}" y="{y - 13}" width="{w:.1f}" height="18" rx="5" fill="{fill}"/>'
            + bold.text(text, 11, right - w / 2, y, ink, 'middle') + '</g>'
        )

    def invoice(number, slot, new=''):
        y = top + slot * row
        state = (
            chip('Synced', c['ok_soft'], c['ok'], x1, y + 23, f's{new}')
            + chip('Queued', c['warn_soft'], c['warn'], x1, y + 23, f'q{new}')
            if new else chip('Synced', c['ok_soft'], c['ok'], x1, y + 23)
        )
        group = f'<g class="n{new}">' if new else '<g>'
        return (
            f'{group}<path stroke="{c["border"]}" d="M{x0} {y + row}H{x1}"/>'
            + sans.text(f'Invoice {number}', 12.5, x0, y + 23, c['ink']) + state + '</g>'
        )

    def status(text, ink, cls):
        w = bold.width(text, 11) + 28
        return (
            f'<g class="{cls}"><rect x="{x1 - w:.1f}" y="58" width="{w:.1f}" height="22" rx="11" fill="{c["card"]}" stroke="{c["line"]}"/>'
            f'<circle cx="{x1 - w + 12:.1f}" cy="69" r="3.5" fill="{ink}"/>'
            + bold.text(text, 11, x1 - w + 20, 73, c['ink']) + '</g>'
        )

    wifi = (
        f'<g fill="none" stroke="{c["ink"]}" stroke-width="1.7" stroke-linecap="round">'
        '<path class="wave" d="M224 41.5a8.5 8.5 0 0 1 12 0M226.8 44.6a4.6 4.6 0 0 1 6.4 0"/>'
        f'<path class="off" stroke="{c["accent"]}" d="M224.5 37.5l11 11.5"/></g>'
        f'<circle cx="230" cy="47.6" r="1.3" fill="{c["ink"]}"/>'
    )
    screen = [
        f'<rect x="44" y="14" width="228" height="360" rx="32" fill="{c["phone"]}" stroke="{c["line"]}" stroke-width="1.5"/>',
        f'<rect x="51" y="21" width="214" height="346" rx="25" fill="{c["card"]}"/>',
        f'<rect x="132" y="28" width="52" height="14" rx="7" fill="{c["phone"]}"/>',
        bold.text('10:24', 10.5, 68, 46, c['ink']),
        wifi,
        f'<rect x="241" y="39.5" width="14" height="8" rx="2.4" fill="none" stroke="{c["ink"]}" stroke-width="1.2"/>'
        f'<rect x="243" y="41.5" width="8" height="4" rx="1" fill="{c["ink"]}"/>',
        bold.text('Invoices', 18, x0, 76, c['ink']),
        status('Online', c['ok'], 'on'),
        status('Offline', c['warn'], 'off'),
        f'<g class="tap"><rect x="{x0}" y="92" width="{x1 - x0}" height="30" rx="7" fill="{c["card"]}" stroke="{c["accent"]}" stroke-width="1.4"/>'
        + bold.text('+ New invoice', 12.5, 158, 111.5, c['accent'], 'middle') + '</g>',
        '<g clip-path="url(#list)">',
        '<g class="old">', *(invoice(f'INV-{n}', s) for n, s in ((20418, 2), (20417, 3), (20416, 4))), '</g>',
        invoice('INV-20419', 1, 'a'), invoice('INV-20420', 0, 'b'), '</g>',
    ]
    body = (
        '<defs><linearGradient id="f" x1="0" x2="0" y1="0" y2="1"><stop offset=".84" stop-color="#fff"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<mask id="p"><rect width="{width}" height="{height}" fill="url(#f)"/></mask>'
        f'<clipPath id="list"><rect x="51" y="{top - 6}" width="214" height="240"/></clipPath></defs>'
        f'<g mask="url(#p)"><g transform="translate(-12) rotate(2 158 160)">{"".join(screen)}'
        f'<rect x="112" y="4" width="92" height="22" fill="{c["tape"]}" fill-opacity="{c["tape_alpha"]}" transform="rotate(-5 158 15)"/>'
        '</g></g>'
    )
    up = lambda n: f'translateY({-n * row}px)'
    animate = lambda *names: ''.join(
        f'.{cls}{{animation:{name} {LOOP}s ease-in-out 6}}' for cls, name in names
    )
    style = (
        '.on,.sa,.sb{opacity:0}'
        + windows('off', [(0, 2), (7.4, 12)]) + windows('on', [(2, 7.4)])
        + windows('qa', [(0, 3), (7, 12)]) + windows('sa', [(3, 7)])
        + windows('qb', [(0, 3.7), (7, 12)]) + windows('sb', [(3.7, 7)])
        + track('old', 'transform', [(0, up(0)), (6.3, up(0)), (6.8, up(2)), (8.4, up(2)), (8.8, up(1)), (9.8, up(1)), (10.2, up(0)), (12, up(0))])
        + '@keyframes na{0%,52%{opacity:1;transform:none}55%,57%{opacity:0;transform:none}'
        '58%,70%{opacity:0;transform:translateY(-49px)}73.5%,81.5%{opacity:1;transform:translateY(-37px)}'
        '85%,100%{opacity:1;transform:none}}'
        '@keyframes nb{0%,52%{opacity:1;transform:none}55%,57%{opacity:0;transform:none}'
        '58%,81.5%{opacity:0;transform:translateY(-12px)}85%,100%{opacity:1;transform:none}}'
        '@keyframes tap{0%,67%,71%,78.5%,82.5%,100%{transform:none}69%,80.5%{transform:scale(.96)}}'
        '.tap{transform-origin:158px 107px}'
        + animate(('off', 'off'), ('on', 'on'), ('qa', 'qa'), ('sa', 'sa'), ('qb', 'qb'), ('sb', 'sb'),
                  ('old', 'old'), ('na', 'na'), ('nb', 'nb'), ('tap', 'tap'))
    )
    label = 'An invoice app with no connection keeps taking invoices, queues them, and syncs them when the network returns.'
    return svg(width, height, label, body, style)


# ------------------------------------------------------ labels and headings


def tab(pen, text, paper, ink, tilt):
    size, pad = 27, 20
    w = round(pen.width(text, size) + 2 * pad)
    width, height = w + 8, 50
    body = (
        f'<g transform="rotate({tilt} {width / 2} 25)">'
        f'<path fill="#000" fill-opacity=".16" d="M6 9h{w - 2}v35q-{w / 2} 5 -{w - 2} 1z"/>'
        f'<rect x="4" y="6" width="{w}" height="36" fill="{paper}"/>'
        + pen.text(text, size, width / 2, 32, ink, 'middle') + '</g>'
    )
    return svg(width, height, text, body)


def note(c, pen, text):
    """A handwritten remark that sits after a heading and points back at it."""
    size, x = 28, 40
    arrow = (
        f'<path fill="none" stroke="{c["accent"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" '
        'd="M34 15C25 9 14 11 6 20m1 -9l-1 9l9 0"/>'
    )
    return svg(round(x + pen.width(text, size)) + 4, 34, text, arrow + pen.text(
        text, size, x, 25, c['accent'], attrs=f' transform="rotate(-2 {x} 25)"'
    ))


# --------------------------------------------------------- project polaroids


K = 3  # drawn at three times the final size, then reduced
WINDOW = (464, 378)


def opening(file, scale, top):
    """A portfolio preview, which already has its phone or window drawn."""
    app = Image.open(REPOS / 'portfolio/assets/images' / file).convert('RGBA')
    app = app.resize((round(app.width * scale * K), round(app.height * scale * K)), Image.LANCZOS)
    layer = Image.new('RGBA', (WINDOW[0] * K, WINDOW[1] * K))
    layer.paste(app, ((layer.width - app.width) // 2, top * K))
    return layer


def phones(*screens):
    """Two app screens in phone bodies, the first one behind."""
    layer = Image.new('RGBA', (WINDOW[0] * K, WINDOW[1] * K))
    for (file, crop), (x, y, tilt) in zip(screens, ((12, 42, -5), (200, 24, 4))):
        width, bezel, radius = 224 * K, 6 * K, 30 * K
        screen = Image.open(REPOS / file).convert('RGB')
        screen = screen.crop(crop or (0, 0, *screen.size))
        screen = screen.resize((width, round(width * screen.height / screen.width)), Image.LANCZOS)
        # Only the top of the phone shows, so one body height fits them all.
        body = Image.new('RGBA', (width + 2 * bezel, 520 * K))
        draw = ImageDraw.Draw(body)
        draw.rounded_rectangle((0, 0, body.width - 1, body.height + radius), radius + bezel, fill='#101010')
        mask = Image.new('L', screen.size)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, width - 1, screen.height + radius), radius, fill=255)
        body.paste(screen, (bezel, bezel), mask)
        body = body.rotate(tilt, Image.BICUBIC, expand=True)
        shade = Image.new('RGBA', body.size, (60, 20, 5, 0))
        shade.putalpha(body.getchannel('A').point(lambda a: a // 4))
        layer.alpha_composite(shade.filter(ImageFilter.GaussianBlur(7 * K)), (x * K, (y + 6) * K))
        layer.alpha_composite(body, (x * K, y * K))
    return layer


def polaroid(app, caption, tilt):
    """A taped print of an app, transparent outside the paper."""
    edge, foot = 18 * K, 74 * K
    window = Image.new('RGBA', (WINDOW[0] * K, WINDOW[1] * K))
    start, end = (253, 238, 231), (246, 196, 177)
    draw = ImageDraw.Draw(window)
    for y in range(window.height):
        t = y / window.height
        draw.line([(0, y), (window.width, y)], tuple(round(a + (b - a) * t) for a, b in zip(start, end)))
    window.alpha_composite(app)
    w, h = window.width + 2 * edge, window.height + edge + foot
    paper = Image.new('RGBA', (w, h), '#ffffff')
    paper.paste(window, (edge, edge))
    draw = ImageDraw.Draw(paper)
    draw.rectangle([0, 0, w - 1, h - 1], outline='#d8ccc5', width=2 * K)
    pen = ImageFont.truetype(str(FONTS / 'pen.ttf'), 52 * K)
    draw.text((w / 2, h - foot / 2 - K), caption, '#101010', pen, anchor='mm')

    canvas = Image.new('RGBA', (560 * K, 540 * K))
    spot = ((canvas.width - w) // 2, (canvas.height - h) // 2 + 8 * K)
    shadow = Image.new('L', canvas.size)
    shadow.paste(70, (spot[0], spot[1] + 8 * K, spot[0] + w, spot[1] + h + 8 * K))
    canvas.putalpha(shadow.filter(ImageFilter.GaussianBlur(9 * K)))
    canvas.alpha_composite(paper, spot)
    canvas = canvas.rotate(tilt, Image.BICUBIC)
    tape = Image.new('RGBA', (150 * K, 36 * K), (246, 178, 156, 232)).rotate(4 - tilt, Image.BICUBIC, expand=True)
    canvas.alpha_composite(tape, ((canvas.width - tape.width) // 2, 6 * K))
    return canvas.resize((560, 540), Image.LANCZOS)


def main():
    regular, bold, pen = Face('atkinson.ttf', 400), Face('atkinson.ttf', 700), Face('pen.ttf')
    for name, colours in (('light', LIGHT), ('dark', DARK)):
        write(f'hero-{name}.svg', hero(colours, bold, pen))
        write(f'offline-{name}.svg', offline(colours, regular, bold))
        for section, remark in (
            ('work', 'the fun part'),
            ('cases', 'tap a question'),
            ('source', 'giving back'),
            ('hello', 'say hello'),
        ):
            write(f'note-{section}-{name}.svg', note(colours, pen, remark))

    write('tab-portfolio.svg', tab(pen, 'my portfolio', '#e04010', '#ffffff', -1.2))
    write('tab-cv.svg', tab(pen, 'read my CV', '#fff1b8', '#101010', 1))
    write('tab-linkedin.svg', tab(pen, 'LinkedIn', '#ffd9cc', '#101010', -0.8))
    write('tab-email.svg', tab(pen, 'email me', '#ffd9cc', '#101010', 1.2))

    simulator = (164, 234, 993, 2034)  # the screen inside a simulator capture
    for name, caption, tilt, app in (
        ('xper', 'XPER ERP', 2, opening('xper.webp', 0.55, 20)),
        ('hen', 'Hen Lehen', -1.6, opening('hen.webp', 0.62, 22)),
        ('flower', 'Flower App', 1.4, phones(
            ('flower-app/assets/screenshots/11_home.png', None),
            ('flower-app/assets/screenshots/18_product_details.png', None),
        )),
        ('tracking', 'Tracking App', -1.8, phones(
            ('tracking_app/assets/screenshots/18_order_details_out_for_delivery.png', None),
            ('tracking_app/assets/screenshots/17_navigation_to_customer.png', None),
        )),
        ('mentorx', 'MentorX', 1.6, opening('mentorx.webp', 0.62, 22)),
        ('exams', 'Online Exams', -1.4, phones(
            ('exam_app/screenshots/08-explore.png', simulator),
            ('exam_app/screenshots/12-exam-session.png', simulator),
        )),
    ):
        file = OUT / f'work-{name}.webp'
        polaroid(app, caption, tilt).save(file, quality=88, method=6)
        print(f'{file.name}: {file.stat().st_size / 1024:.1f} KB')


if __name__ == '__main__':
    main()
