#!/usr/bin/env python3
"""Draws every image in the profile README.

    pip install fonttools uharfbuzz pillow
    python3 assets/src/build.py <folder>

The folder holds checkouts of portfolio (fonts and app previews), flower-app,
tracking_app and exam_app (their own screens). Text is converted to outlines
because GitHub serves SVGs without web fonts.
"""

import re

import answers
import collab
import photos
from cases import guard, payment, plug, refresh
from fixes import grid, storage, zoom
from hero import hero, offline
from ink import DARK, LIGHT, SRC, Face, write
from labels import INK, ORANGE, PEACH, WHITE, YELLOW, button, letter, note, sticky, tab, tag

# The question wall, row by row: file, words, doodle, color and tilt.
QUESTIONS = (
    ('network', ('the network', 'drops?'), 'plug', YELLOW, -1.6),
    ('reply', ('the reply', 'never arrives?'), 'plane', PEACH, 1.2),
    ('edit', ('two people edit', 'one record?'), 'pencils', YELLOW, .8),
    ('late', ('an old answer', 'arrives last?'), 'clock', PEACH, -1),
    ('outage', ('a service', 'goes down?'), 'server', YELLOW, 1.5),
    ('friday', ('a release breaks', 'on a Friday?'), 'friday', PEACH, -1.4),
    ('column', ('the database', 'has to change?'), 'columns', PEACH, 1),
    ('rows', ('the list hits', 'a million rows?'), 'rows', YELLOW, -1.2),
    ('slow', ('the app', 'gets slow?'), 'snail', PEACH, 1.4),
    ('hunt', ('nobody can', 'repeat the bug?'), 'bug', YELLOW, -.8),
    ('secret', ('a secret', 'leaks?'), 'key', PEACH, -1.5),
    ('scope', ('the deadline', "won't move?"), 'flag', YELLOW, 1.2),
)


def seal(x, y, height):
    """The logo in one color, pressed into the wax."""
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
            ('collab', 'two names on this one'),
            ('cases', 'tap a question'),
            ('source', 'before and after'),
        ):
            write(f'note-{section}-{name}.svg', note(c, pen, remark))
        for step in range(4):
            write(f'plug-{step + 1}-{name}.svg', plug(c, faces, step))
        write(f'collab-team-{name}.svg', collab.team(c, faces))
        write(f'collab-parts-{name}.svg', collab.parts(c, faces))
        for step in range(len(collab.DESKS)):
            write(f'desk-{step + 1}-{name}.svg', collab.desk(c, faces, step))
        write(f'case-token-{name}.svg', refresh(c, faces))
        write(f'case-payment-{name}.svg', payment(c, faces))
        write(f'case-license-{name}.svg', guard(c, faces))
        for draw in (answers.reply, answers.edit, answers.late, answers.outage, answers.column, answers.rows,
                     answers.slow, answers.hunt, answers.secret, answers.scope):
            write(f'case-{draw.__name__}-{name}.svg', draw(c, faces))
        for first in ('bug', 'switch'):
            write(f'case-friday-{first}-{name}.svg', answers.friday(c, faces, first))
        write(f'fix-storage-{name}.svg', storage(c, faces))
        write(f'fix-grid-{name}.svg', grid(c, faces, arabic))
        write(f'fix-zoom-{name}.svg', zoom(c, faces))
        write(f'letter-{name}.svg', letter(c, pen, seal))

    write('tab-portfolio.svg', tab(pen, 'my portfolio', ORANGE, WHITE, -1.2, 2.2))
    write('tab-cv.svg', tab(pen, 'read my CV', YELLOW, INK, 1, 2.35))
    write('tab-linkedin.svg', tab(pen, 'LinkedIn', PEACH, INK, -.8, 2.5))
    write('tab-email.svg', tab(pen, 'email me', PEACH, INK, 1.2, 2.65))

    write('tab-joby.svg', tab(pen, 'open JOBY', ORANGE, WHITE, -1.2, .4))
    write('tab-joby-code.svg', tab(pen, 'read the code', YELLOW, INK, 1, .55))
    write('tab-joby-story.svg', tab(pen, 'the story on LinkedIn', PEACH, INK, -.8, .7))

    for i, (name, words, doodle, color, tilt) in enumerate(QUESTIONS):
        # Neighbors move in turn, and the second row fills the gaps of the first.
        write(f'ask-{name}.svg', sticky(pen, words, doodle, color, tilt, i % 6 * 2 + i // 6))
    write('is-tempting.svg', tag(pen, 'tempting', PEACH, INK, -1.5))
    write('is-pick.svg', tag(pen, 'my pick', ORANGE, WHITE, 1))
    write('is-price.svg', tag(pen, 'the price', YELLOW, INK, -1))

    write('do-pull.svg', button(pen, 'pull the plug'))
    write('do-sell.svg', button(pen, 'sell something anyway', .7))
    write('do-connect.svg', button(pen, 'plug it back in', -.8))
    write('do-publish.svg', tab(pen, 'publish', ORANGE, WHITE, -1.2))
    write('do-throw.svg', tab(pen, 'throw away', YELLOW, INK, 1, .15))
    write('do-search.svg', button(pen, 'find the bug'))
    write('do-switch.svg', button(pen, 'switch it off', .7))

    photos.main()


if __name__ == '__main__':
    main()
