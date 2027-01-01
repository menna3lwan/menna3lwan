"""The collab: JOBY, a job website made with Ismail Magdy."""

import re

from cases import Scene
from ink import SRC, Loop, box, dot, group, line, shape, svg, tick
from labels import INK, ORANGE, PEACH, WHITE, YELLOW, stuck

BLUE = '#096dca'  # the color of JOBY


def doodles(c):
    """Width, height, what stays, what moves and how, as on the question wall.

    These sit on cards instead of colored paper, so they follow the theme.
    """
    ink, card = c['ink'], c['card']
    return {
        # A website under a magnifying glass.
        'site': (
            48, 40,
            box(2, 4, 38, 29, 4, card, ink, 2.2) + line('M2 13h38M7.5 8.5h.1M13 8.5h.1M10 20h10M10 26h6', ink),
            dot(33, 25, 7, ORANGE, ink, 2.2) + line('M38.2 30.2l6.3 6.3', ink),
            ('none', 'translate(-10px,-3px)', 'translate(-4px,2px)', 'none')),
        # A chart whose last bar grows.
        'chart': (
            48, 40,
            box(3, 4, 42, 32, 4, card, ink, 2.2) + line('M11 29v-6M18.5 29V17M26 29v-9', ink),
            box(32, 11, 6.5, 18, 1.5, ORANGE, ink, 2.2),
            ('none', 'translateY(6px) scaleY(.33)', 'translateY(-1px) scaleY(1.11)', 'none')),
        # A database that opens its lid.
        'database': (
            48, 40,
            shape('M8 10v21c0 3.4 7.2 6 16 6s16 -2.6 16 -6V10', card, ink, 2.2)
            + line('M8 20.5c0 3.4 7.2 6 16 6s16 -2.6 16 -6', ink),
            shape('M8 10a16 6.2 0 0 0 32 0a16 6.2 0 0 0 -32 0z', ORANGE, ink, 2.2),
            ('none', 'translateY(-4px)', 'translateY(1px)', 'none')),
        # An alarm clock at nine.
        'alarm': (
            48, 40, '',
            shape('M8.5 13.5a7 7 0 0 1 9.5 -8.7zM39.5 13.5a7 7 0 0 0 -9.5 -8.7z', ORANGE, ink, 2.2)
            + line('M14.5 33l-4 4.5M33.5 33l4 4.5', ink) + dot(24, 22, 14, card, ink, 2.2) + line('M24 13.5V22h-6.5', ink),
            ('none', 'rotate(-9deg)', 'rotate(9deg)', 'none')),
        # A cup of coffee.
        'cup': (
            48, 40,
            line('M34 18h3.5a5.5 5.5 0 0 1 0 11H33', ink)
            + shape('M9 14h25v13a8 8 0 0 1 -8 8h-9a8 8 0 0 1 -8 -8z', card, ink, 2.2)
            + shape('M9 14h25v4.5c-8 3 -17 -3 -25 0z', ORANGE, ink, 2.2),
            line('M17 9c-2 -2 2 -3.5 0 -6M25 9c-2 -2 2 -3.5 0 -6', ink),
            ('none', 'translateY(-3px)', 'translateY(1px)', 'none')),
        # A bin that lifts its lid.
        'bin': (
            44, 52,
            shape('M8 17h28l-3 32H11z', card, ink, 2.2) + line('M16.5 24l1.2 18M27.5 24l-1.2 18', ink),
            line('M5 15h34M17 15V9h10v6', ink),
            ('none', 'translate(5px,-6px) rotate(26deg)', 'translate(5px,-6px) rotate(26deg)', 'none')),
    }


# ------------------------------------------------------------- who did what


def team(c, faces):
    """Two names, and which part is whose."""
    sans, _, pen = faces
    width, height, paper, loop = 408, 394, 330, Loop(9, 8)

    def slip(x, y, tall, color, tilt, delay, tape, name, words):
        body = (
            f'<path fill="#000" fill-opacity=".16" d="M4 6h{paper - 2}l2 {tall}q-{paper / 2:g} -6 -{paper - 2} 2z"/>'
            f'<path fill="{color}" d="M0 0h{paper}v{tall - 2}q-{paper / 2:g} 4 -{paper} 2z"/>'
            f'<path fill="{ORANGE}" fill-opacity=".34" d="M{tape} -9l68 -3l.8 19l-68 3z"/>'
            + pen.text(name, 36, 20, 43, INK)
            + ''.join(sans.text(text, 19, 20, 73 + i * 27, INK) for i, text in enumerate(words))
        )
        return group(stuck(loop, paper, tilt, delay, body, name=name[0]), at=(x, y))

    loop.move('times', 'transform', (5, 'none'), (5.25, 'rotate(-16deg)'), (5.55, 'rotate(12deg)'), (5.8, 'none'))
    times = group(
        line('M-17 -18C-8 -8 6 5 18 17M17 -19C9 -8 -7 6 -18 18', c['accent'], 6), 'times', at=(190, 217))
    body = (
        f'<g transform="rotate(-1.5 12 30)">{pen.text("who did what", 31, 12, 32, c["accent"])}</g>'
        + slip(10, 56, 143, PEACH, -1.1, .2, 131, 'Menna', (
            'The website, the dashboard, the', 'API with its database, and the', 'daily automation.'))
        + slip(64, 244, 118, YELLOW, 1, .5, 214, 'Ismail', (
            'JOBY, the mobile app. The idea', 'for this collab started there.'))
        + times
    )
    label = ('Who did what. Menna: the website, the dashboard, the API with its database, and the daily automation. '
             'Ismail: JOBY, the mobile app. The idea for this collab started there.')
    return svg(width, height, label, body, loop.css)


# --------------------------------------------------------- is this job real?


# The jobs of one morning: title, place, what gives it away, and if it is real.
JOBS = (
    ('Flutter Developer', 'Cairo · on site', ('the company', 'confirmed it'), True),
    ('Work from home!!!', 'Huge salary, no skills', ('pay a small', 'fee first'), False),
    ('Data Analyst', 'Remote', ('closed yesterday',), False),
    ('UI Designer', 'Alexandria · hybrid', ('the Apply link', 'works'), True),
)
# The desk before the first decision, and after each one.
DESKS = (
    'My desk at 9 in the morning. The first job on the pile: Flutter Developer, Cairo, on site. The company confirmed it.',
    'The Flutter job gets a stamp that says REAL and flies to JOBY. Next on the pile: Work from home!!! Huge salary, no skills, pay a small fee first.',
    'That one is crumpled up and thrown in the bin. Next on the pile: Data Analyst, remote, closed yesterday.',
    'It goes in the bin too. Next on the pile: UI Designer, Alexandria, hybrid. The Apply link works.',
    'The design job gets the stamp and goes live. The pile is empty and the coffee is hot. All real. See you tomorrow at 9.',
)
PILE, PAPER = (178, 160), (236, 172)  # the middle of the pile, and the size of a paper
SITE, ROW = (324, 40), 44
BIN = (12, 200)


def sheet(color, tilt, body=''):
    """A paper on the pile."""
    w, h = PAPER
    return f'<g transform="rotate({tilt})"><path fill="{color}" d="M{-w / 2:g} {-h / 2:g}h{w}v{h}h-{w}z"/>{body}</g>'


def job(s, i):
    """A paper with a job on it."""
    title, where, signs, _ = JOBS[i]
    (w, h), top = PAPER, -8 - 15 * len(signs)
    body = (
        f'<path fill="{ORANGE}" fill-opacity=".34" d="M-32 {-9 - h / 2:g}l64 -3l.8 19l-64 3z"/>'
        + s.bold.text(title, 22, 0, top, INK, 'middle') + s.sans.text(where, 17.5, 0, top + 25, '#4a433f', 'middle')
        + ''.join(s.pen.text(sign, 32, 0, top + 64 + k * 31, '#a82c07', 'middle') for k, sign in enumerate(signs))
    )
    shadow = f'<path fill="#000" fill-opacity=".14" d="M{5 - w / 2:g} {6 - h / 2:g}h{w - 1}v{h - 1}h-{w - 1}z"/>'
    return shadow + sheet((YELLOW, PEACH)[i % 2], (-1.5, 1.4)[i % 2], body)


def place(row):
    """The corner of a row on the website."""
    return SITE[0] + 11, SITE[1] + 53 + row * ROW


def entry(s, title):
    """A job that is live."""
    c = s.c
    return box(0, 0, 198, 36, 7, c['card'], c['ink'], 1.8) + s.bold.text(title, 16.5, 11, 23.8, c['ink']) + dot(182, 18, 4.6, c['ok'])


def website(s, titles):
    """JOBY as small as it gets: its name, and three places for a job."""
    c, (x, y) = s.c, SITE
    logo = ''.join(f'<path d="{d}"/>' for d in re.findall(r' d="([^"]+)"', (SRC / 'joby.svg').read_text()))
    return (
        box(x, y, 220, 190, 12, c['card'])
        + f'<path fill="{BLUE}" d="M{x} {y + 42}v-30a12 12 0 0 1 12 -12h196a12 12 0 0 1 12 12v30z"/>'
        + f'<g fill="{WHITE}" transform="translate({x + 8} {y + 1}) scale(.4757)">{logo}</g>'
        + dot(x + 189, y + 21, 3.2, WHITE) + dot(x + 202, y + 21, 3.2, WHITE)
        + box(x, y, 220, 190, 12, 'none', c['ink'], 2.4) + line(f'M{x} {y + 42}h220', c['ink'], 2.4)
        + ''.join(box(*place(row), 198, 36, 7, 'none', c['line'], 1.5, ' stroke-dasharray="4 4"') for row in range(3))
        + ''.join(group(entry(s, title), at=place(row)) for row, title in enumerate(titles))
    )


def publish(s, i, row):
    """The stamp lands on a job, and the job flies to its row on the website."""
    loop, (x, y) = s.loop, place(row)
    dx, dy = x + 99 - PILE[0], y + 18 - PILE[1]
    loop.move('press', 'transform', (.6, 'scale(2.1)'), (.88, 'scale(1)'), ease='ease-in')
    loop.show('inked', (.62, loop.seconds), fade=.2)
    loop.move('fly', 'transform', (1.55, 'translate(0,0) rotate(0deg) scale(1,1)'),
              (1.87, f'translate({dx * .45:g}px,{dy * .45 - 34:g}px) rotate(5deg) scale(.8,.8)'),
              (2.18, f'translate({dx:g}px,{dy:g}px) rotate(0deg) scale(.6,.14)'))
    loop.show('held', (0, 2.06), fade=.12, rest=0)
    loop.show('live', (2.15, loop.seconds), fade=.1)
    loop.move('lands', 'transform', (2.15, 'scale(.9)'), (2.35, 'scale(1.05)'), (2.5, 'none'))
    loop.css += '.lands{transform-origin:99px 18px}'
    stamp = (
        '<g transform="rotate(-9)">' + box(-47, -20, 94, 40, 8, WHITE, ORANGE, 3, ' fill-opacity=".85"')
        + box(-40.5, -13.5, 81, 27, 4, 'none', ORANGE, 1.2) + s.bold.text('REAL', 21, 1, 7.4, '#c4360b', 'middle', track=2) + '</g>'
    )
    return (
        group(entry(s, JOBS[i][0]), 'lands', 'live', at=(x, y))
        + group(job(s, i) + group(stamp, 'press', 'inked', at=(82, 74)), 'fly', 'held', at=PILE)
    )


def throw(s, i):
    """A job is crumpled up and thrown in the bin."""
    loop, dx, dy = s.loop, BIN[0] + 22 - PILE[0], BIN[1] + 22 - PILE[1]
    loop.move('crush', 'transform', (.8, 'none'), (1.08, 'rotate(24deg) scale(.26)'), ease='ease-in')
    loop.show('held', (0, .98), fade=.1, rest=0)
    loop.move('toss', 'transform', (1, 'translate(0,0) rotate(0deg) scale(1)'),
              (1.36, f'translate({dx * .55:g}px,-46px) rotate(-150deg) scale(.75)'),
              (1.66, f'translate({dx:g}px,{dy:g}px) rotate(-290deg) scale(.5)'), ease='linear')
    loop.show('ball', (1, 1.6), fade=.08, rest=0)
    opened = 'translate(-5px,-7px) rotate(-26deg)'
    loop.move('lid', 'transform', (1.05, 'none'), (1.3, opened), (1.72, opened), (1.95, 'none'))
    loop.css += '.lid{transform-box:fill-box;transform-origin:center}'
    ball = (
        shape('M-27 -7L-16 -24L4 -29L22 -19L29 0L21 20L2 28L-18 22z', (YELLOW, PEACH)[i % 2], INK, 2)
        + line('M-16 -24L-4 -7L22 -19M-4 -7L-18 22M-4 -7L9 9L29 0M9 9L2 28', INK, 1.5)
    )
    return group(group(job(s, i), 'crush', 'held') + group(ball, 'toss', 'ball'), at=PILE)


def desk(c, faces, step):
    """My desk after `step` decisions: the last one, and then the next job."""
    s = Scene(c, faces, 12)
    loop, things = s.loop, doodles(c)
    live = ['Accountant'] + [title for title, *_, real in JOBS[:step] if real]
    last, next_at = '', 2.7 if step else 1
    if step:
        if JOBS[step - 1][3]:
            last = publish(s, step - 1, len(live) - 1)
            live.pop()
        else:
            last = throw(s, step - 1)

    loop.show('dealt', (next_at, loop.seconds), fade=.2)
    if step < len(JOBS):
        loop.move('deal', 'transform', (next_at, 'translateY(-46px)'), (next_at + .34, 'none'), ease='ease-out')
        then = group(job(s, step), 'deal', 'dealt', at=PILE)
    else:
        _, _, cup, steam, _ = things['cup']
        loop.move('steam', 'transform', *((next_at + i * .7, ('none', 'translateY(-3px)')[i % 2]) for i in range(13)))
        then = group(
            f'<g transform="translate(-44 -82) scale(1.9)">{cup}{group(steam, "steam")}</g>'
            + s.remark('All real.', 0, 30, 28, color='ok') + s.remark('See you tomorrow at 9.', 0, 60, 28, color='ok'),
            'dealt', at=(PILE[0] + 12, PILE[1]))

    _, _, _, alarm, (rest, there, back, end) = things['alarm']
    if not step:
        loop.move('ring', 'transform', (.2, rest), *((.3 + i / 10, (there, back)[i % 2]) for i in range(10)), (1.35, end))
        loop.css += '.ring{transform-box:fill-box;transform-origin:center}'
        alarm = group(alarm, 'ring')
    _, _, can, lid, _ = things['bin']
    pile = ''.join(sheet(*paper) for under, *paper in ((2, '#ffe6a0', 4), (1, '#ffc9b8', -4.5)) if len(JOBS) - step > under)

    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    return s.done(268, DESKS[step], (
        group(alarm, at=(14, 12)) + s.pen.text('9:00', 31, 68, 43, c['accent']) + website(s, live) + group(pile, at=PILE)
        + group(then + last, 'cast') + group(can + group(lid, 'lid'), at=BIN)
    ))


# -------------------------------------------------- four parts, one decision


def parts(c, faces):
    """A job comes in as a draft, and waits in the database for my yes."""
    s = Scene(c, faces, 9)
    loop, things, height = s.loop, doodles(c), 234

    def part(x, y, width, tall, doodle, name, beside):
        w, h, still, moving, _ = things[doodle]
        art = (x + 12, y + (tall - h) / 2) if beside else (x + (width - w) / 2, y + 12)
        text = (x + 70, y + tall / 2 + 6, 'start') if beside else (x + width / 2, y + 76, 'middle')
        return (
            box(x, y, width, tall, 12, c['card'], c['ink'], 2.4) + group(still + moving, at=art)
            + s.bold.text(name, 17, text[0], text[1], c['ink'], text[2])
        )

    inside, outside, job_y = 262, 439, 142
    slots = ''.join(box(x, job_y, 96, 30, 7, 'none', c['line'], 1.4, ' stroke-dasharray="3 4"') for x in (inside, outside))
    paths = (
        line('M194 58C213 60 219 76 225 90m-10 -4l10 4l3 -10', c['ink'], 2.4)
        + line('M194 176C213 174 219 160 225 146m-10 3l10 -3l3 10', c['ink'], 2.4)
        + line('M395 115h28m-9 -7l9 7l-9 7', c['ink'], 2.4)
    )
    boxes = (
        part(14, 28, 176, 60, 'alarm', 'Automation', True) + part(14, 146, 176, 60, 'chart', 'Dashboard', True)
        + part(230, 40, 160, 150, 'database', 'API and database', False) + part(428, 40, 118, 150, 'site', 'Website', False)
    )

    said, goes = 4.2, 4.8
    loop.travel('draft', (inside, job_y), (.5, 60, 43), (1.6, inside, job_y))
    loop.show('drafts', (.4, loop.seconds))
    loop.show('waits', (0, said), fade=.12, rest=0)
    loop.show('ok', (said, loop.seconds), fade=.12)
    loop.travel('yes', (inside + 82, job_y + 15), (2.9, 60, 176), (said, inside + 82, job_y + 15))
    loop.show('yess', (2.8, said), fade=.15, rest=0)
    loop.travel('copy', (outside, job_y), (goes, inside, job_y), (goes + .9, outside, job_y))
    loop.show('copys', (goes, loop.seconds), fade=.1)
    yes = dot(0, 0, 14, c['ok_soft'], c['ok'], 2) + tick(c, 0, 0)
    cards = (
        group(s.card('job', 'waits', 'ok'), 'draft', 'drafts', at=(inside, job_y))
        + group(s.card('job', None), 'copy', 'copys', at=(outside, job_y))
        + group(yes, 'yes', 'yess', at=(inside + 82, job_y + 15))
    )
    loop.show('w1', (1.2, loop.seconds))
    loop.show('w2', (2.9, loop.seconds))
    loop.show('w3', (goes + .9, loop.seconds))
    remarks = (
        group(s.remark('only as a draft', 196, 30, 27, 'start'), 'w1') + group(s.remark('not before my yes', 196, 220, 27, 'start'), 'w2')
        + group(s.remark('live!', 487, 222, 31, color='ok'), 'w3')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('The automation sends a job to the API and the database, only as a draft. It waits there until I say yes '
             'on the dashboard. Then it is live on the website.')
    return s.done(height, label, paths + boxes + slots + group(cards + remarks, 'cast'))
