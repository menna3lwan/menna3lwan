#!/usr/bin/env python3
"""Draws every image in the profile README.

    pip install fonttools uharfbuzz pillow
    python3 assets/src/build.py <folder>

The folder holds checkouts of portfolio (fonts and app previews), flower-app,
tracking_app and exam_app (their own screens). Text is converted to outlines
because GitHub serves SVGs without web fonts.
"""

import re

import photos
from cases import guard, payment, plug, refresh
from fixes import grid, storage, zoom
from hero import hero, offline
from ink import DARK, LIGHT, SRC, Face, write
from labels import INK, ORANGE, PEACH, WHITE, YELLOW, button, letter, note, question, tab


def seal(x, y, height):
    """The logo in one colour, pressed into the wax."""
    paths = re.findall(r' (d="[^"]+")/>', (SRC / 'logo.svg').read_text())
    return f'<g transform="translate({x} {y}) scale({height / 320:.4f})" fill="{WHITE}">{"".join(f"<path {d}/>" for d in paths)}</g>'


def main():
    sans, bold, pen = Face('atkinson.ttf', 400), Face('atkinson.ttf', 700), Face('pen.ttf')
    arabic = Face('plex-700.ttf')
    faces = (sans, bold, pen)

    for name, c in (('light', LIGHT), ('dark', DARK)):
        write(f'hero-{name}.svg', hero(c, bold, pen))
        write(f'offline-{name}.svg', offline(c, sans, bold))
        for section, remark in (
            ('work', 'tap a photo'),
            ('cases', 'tap a question'),
            ('source', 'before and after'),
        ):
            write(f'note-{section}-{name}.svg', note(c, pen, remark))
        for step in range(4):
            write(f'plug-{step + 1}-{name}.svg', plug(c, faces, step))
        write(f'case-token-{name}.svg', refresh(c, faces))
        write(f'case-payment-{name}.svg', payment(c, faces))
        write(f'case-license-{name}.svg', guard(c, faces))
        write(f'fix-storage-{name}.svg', storage(c, faces))
        write(f'fix-grid-{name}.svg', grid(c, faces, arabic))
        write(f'fix-zoom-{name}.svg', zoom(c, faces))
        write(f'letter-{name}.svg', letter(c, pen, seal))

    write('tab-portfolio.svg', tab(pen, 'my portfolio', ORANGE, WHITE, -1.2, 2.2))
    write('tab-cv.svg', tab(pen, 'read my CV', YELLOW, INK, 1, 2.35))
    write('tab-linkedin.svg', tab(pen, 'LinkedIn', PEACH, INK, -.8, 2.5))
    write('tab-email.svg', tab(pen, 'email me', PEACH, INK, 1.2, 2.65))

    write('ask-network.svg', question(pen, 'the network drops?', 'plug', YELLOW, -.6, .2))
    write('ask-token.svg', question(pen, 'the login token expires?', 'key', PEACH, .5, .5))
    write('ask-payment.svg', question(pen, 'a payment stops halfway?', 'card', YELLOW, -.4, .8))
    write('ask-license.svg', question(pen, "a doctor isn't approved?", 'badge', PEACH, .6, 1.1))

    write('do-pull.svg', button(pen, 'pull the plug'))
    write('do-sell.svg', button(pen, 'sell something anyway', .7))
    write('do-connect.svg', button(pen, 'plug it back in', -.8))

    photos.main()


if __name__ == '__main__':
    main()
