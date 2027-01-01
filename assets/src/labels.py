"""Handwritten pieces of paper: links, questions, buttons and remarks."""

from ink import Loop, box, dot, group, line, shape, svg

# The papers are the same in both themes, so one file serves both.
INK, WHITE, ORANGE, YELLOW, PEACH = '#101010', '#ffffff', '#e04010', '#fff1b8', '#ffd9cc'


def paper(width, color):
    """A strip of paper that lifts a little at the lower edge."""
    return (
        f'<path fill="#000" fill-opacity=".16" d="M6 10h{width - 2}v39q-{width / 2:g} 5 -{width - 2} 1z"/>'
        f'<rect x="4" y="6" width="{width}" height="40" fill="{color}"/>'
    )


def stuck(loop, width, tilt, delay, body, start=None, name=''):
    """Tilts a paper, sticks it on after `delay` and lets it sway at `start`.

    Papers on one drawing each need a `name`.
    """
    stick, sway = f'stick{name}', f'sway{name}'
    loop.css += (
        f'@keyframes {stick}{{from{{opacity:0;transform:translateY(-16px) rotate(7deg) scale(1.12)}}}}'
        f'.{stick}{{transform-origin:{width / 2:g}px 26px;animation:{stick} .42s {delay:g}s cubic-bezier(.3,0,.2,1.5) both}}'
        f'.{sway}{{transform-origin:{width / 2:g}px 6px}}'
    )
    still, over = f'rotate({tilt}deg)', f'rotate({-tilt * .9:g}deg)'
    start = start or 2 + delay
    loop.move(sway, 'transform', (start, still), (start + .2, over), (start + .45, f'rotate({tilt * 1.6:g}deg)'),
              (start + .7, over), (start + .95, still))
    loop.css += f'.{sway}{{transform:{still}}}'
    return group(body, sway, stick)


def tab(pen, text, color, ink, tilt, delay=0.0):
    """A link."""
    size, pad = 27, 20
    inner = round(pen.width(text, size) + 2 * pad)
    width, loop = inner + 8, Loop(9, 8)
    body = stuck(loop, width, tilt, delay, paper(inner, color) + pen.text(text, size, width / 2, 34, ink, 'middle'))
    return svg(width, 54, text, body, loop.css)


# ------------------------------------------------------------ the question wall


# Doodles, 44 wide and 40 high. The part named in the second place moves.
DOODLES = {
    # A plug pulled out of its socket.
    'plug': (
        box(30, 11, 11, 18, 3, WHITE, INK, 2) + line('M34.5 17h.1M34.5 23h.1', INK, 3),
        line('M1 31c9 3 8 -11 13 -11', INK, 2.4) + box(13, 12, 9, 16, 2.5, ORANGE, INK, 2) + line('M22 16.5h5M22 23.5h5', INK, 2.4),
        ('none', 'translateX(4px)', 'translateX(-2px)', 'none')),
    # A paper plane that never lands.
    'plane': (
        line('M2 34c6 -1 8 -7 14 -8', INK, 2, ' stroke-dasharray="1 5"'),
        shape('M16 19L42 5L33 34L25 25z', WHITE, INK) + line('M42 5L25 25v9l5 -4', INK, 2),
        ('none', 'translate(9px,-7px) rotate(6deg)', 'translate(-3px,2px)', 'none')),
    # Two pencils on one line of writing.
    'pencils': (
        line('M9 36h26', INK, 2.4) + shape('M17 33l-2.5 -8L6 4l7 -2.5l8 21z', ORANGE, INK) + line('M14.5 25l6.5 -2.5', INK, 1.6),
        shape('M27 33l2.5 -8L38 4l-7 -2.5l-8 21z', WHITE, INK) + line('M29.5 25l-6.5 -2.5', INK, 1.6),
        ('none', 'translate(5px,-4px) rotate(9deg)', 'translate(-2px,1px) rotate(-4deg)', 'none')),
    # A clock.
    'clock': (
        dot(22, 20, 16, WHITE, INK, 2.4) + line('M22 7.5v2M22 30.5v2M9.5 20h2M32.5 20h2', INK, 2) + line('M22 20l6 4', INK, 2.6),
        line('M22 20V10.5', ORANGE, 2.6), ('none', 'rotate(150deg)', 'rotate(350deg)', 'rotate(360deg)')),
    # A server that fell over.
    'server': (
        '<g transform="rotate(-10 22 22)">' + box(5, 10, 34, 24, 4, WHITE, INK, 2.2) + line('M12 18l4 4m0 -4l-4 4M23 18l4 4m0 -4l-4 4', INK, 2.2)
        + line('M12 28c5 -3 9 -3 14 0', INK, 2) + dot(33.5, 29, 2, ORANGE) + '</g>',
        line('M34 8h5l-5 5h5', INK, 1.8), ('none', 'translate(3px,-7px) scale(1.3)', 'translate(1px,-3px)', 'none')),
    # A page of a calendar.
    'friday': (
        line('M13 3v6M31 3v6', INK, 2.6) + box(5, 6, 34, 31, 4, WHITE, INK, 2.2)
        + f'<path fill="{ORANGE}" stroke="{INK}" stroke-width="2.2" d="M5 15v-5a4 4 0 0 1 4 -4h26a4 4 0 0 1 4 4v5z"/>',
        line('M24 18l-6 8h7l-5 8', INK, 2.4), ('none', 'scale(1.35)', 'scale(.9)', 'none')),
    # A database growing a second column.
    'columns': (
        box(4, 6, 17, 29, 3, WHITE, INK, 2.2) + line('M8 13h9M8 20h9M8 27h9', INK, 2),
        box(25, 6, 17, 29, 3, ORANGE, INK, 2.2) + line('M29 13h9M29 20h9M29 27h9', WHITE, 2),
        ('none', 'translateX(-4px)', 'translateX(1px)', 'none')),
    # A pile of rows.
    'rows': (
        box(6, 29, 32, 7, 2, WHITE, INK, 2) + box(8, 21.5, 32, 7, 2, WHITE, INK, 2) + box(5, 14, 32, 7, 2, WHITE, INK, 2),
        box(8, 6, 32, 7, 2, ORANGE, INK, 2), ('none', 'translateY(-8px) rotate(-6deg)', 'translateY(1px)', 'none')),
    # A snail.
    'snail': (
        line('M2 35h40', INK, 1.8, ' stroke-dasharray="1 5"'),
        shape('M7 33h27c5 0 6 -5 5 -12c-3 -1 -5 1 -5 4c0 3 -2 4 -5 4H10c-2 0 -3 2 -3 4z', WHITE, INK) + line('M38 21l3 -7M35.5 21.5l-1 -7', INK, 2)
        + dot(19, 20, 11, ORANGE, INK, 2.2) + line('M19 20c0 -3 5 -2 5 1c0 5 -8 5 -9 0c-1 -6 7 -9 11 -5', INK, 2),
        ('none', 'translateX(6px)', 'translateX(3px)', 'none')),
    # A bug under a magnifying glass.
    'bug': (
        shape('M12 22a6 7.5 0 0 0 12 0a6 7.5 0 0 0 -12 0z', ORANGE, INK, 1.8)
        + line('M18 15v14M12.5 19l-4 -2M12 23h-4.5M13 26.5l-3.5 2.5M23.5 19l4 -2M24 23h4.5M23 26.5l3.5 2.5M16 15l-2 -3M20 15l2 -3', INK, 1.7),
        f'<circle cx="28" cy="18" r="11" fill="{WHITE}" fill-opacity=".55" stroke="{INK}" stroke-width="2.4"/>' + line('M36 26l6 8', INK, 4),
        ('none', 'translate(-7px,3px)', 'translate(2px,-2px)', 'none')),
    # A key.
    'key': (
        '', dot(12, 20, 8, ORANGE, INK, 2.2) + dot(12, 20, 2.6, WHITE, INK, 1.8) + line('M20 20h21m-4 0v8m-8 -8v6', INK, 3),
        ('none', 'rotate(-24deg)', 'rotate(14deg)', 'none')),
    # A flag planted in the ground.
    'flag': (
        line('M12 4v32M5 36h15', INK, 2.6),
        shape('M12 5c8 -4 13 4 25 0v15c-12 4 -17 -4 -25 0z', ORANGE, INK), ('none', 'skewY(12deg)', 'skewY(-9deg)', 'none')),
}


def sticky(pen, words, doodle, color, tilt, turn):
    """A question on the wall. `turn` staggers the motion from note to note."""
    width, height, loop = 134, 124, Loop(12, 12)
    still, moving, (rest, there, back, end) = DOODLES[doodle]
    start = 1.5 + turn * .8
    loop.move('do', 'transform', (start, rest), (start + .35, there), (start + .75, back), (start + 1.05, end))
    loop.css += '.do{transform-box:fill-box;transform-origin:center}'
    body = (
        '<path fill="#000" fill-opacity=".17" d="M10 16h114l2 101q-58 -7 -116 1z"/>'
        f'<path fill="{color}" d="M7 11h120v96q-60 5 -120 5z"/>'
        f'<path fill="{ORANGE}" fill-opacity=".34" d="M45 4l44 -1.5l.6 14l-44 1.5z"/>'
        + group(still + group(moving, 'do'), at=(45, 22))
        + ''.join(pen.text(text, 20, 67, 83 + i * 19, INK, 'middle') for i, text in enumerate(words))
    )
    return svg(width, height, ' '.join(words), stuck(loop, width, tilt, .1 + turn * .07, body, start), loop.css)


def tag(pen, text, color, ink, tilt):
    """A small label that opens one line of an answer."""
    size, height = 19, 24
    inner = round(pen.width(text, size) + 16)
    width = inner + 6
    body = (
        f'<path fill="#000" fill-opacity=".15" d="M5 5h{inner - 1}v17q-{inner / 2:g} 2 -{inner - 1} .5z"/>'
        f'<path fill="{color}" d="M3 2h{inner}v18q-{inner / 2:g} 1.5 -{inner} 0z"/>' + pen.text(text, size, width / 2, 16.3, ink, 'middle')
    )
    return svg(width, height, text, f'<g transform="rotate({tilt} {width / 2:g} {height / 2:g})">{body}</g>')


def button(pen, text, tilt=-1):
    """The next step of the demo, with a finger that keeps pressing it."""
    size, inner = 25, round(pen.width(text, 25) + 60)
    width, loop = inner + 8, Loop(2.4)
    finger = (
        f'<path fill="{WHITE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round" '
        'd="M9 27c-2 -4 -6 -7 -6 -10c0 -2.4 3 -2.4 4.2 -.6l1.6 2.2v-13c0 -3.2 4.2 -3.2 4.2 0v7.6c.4 -2 3.8 -1.8 3.8 .6'
        'c.6 -1.7 3.7 -1.3 3.7 .9c.7 -1.2 3.3 -.9 3.3 1.5v4.6c0 2.6 -1.1 4 -1.7 6.2z"/>'
    )
    loop.move('press', 'transform', (.2, 'translateY(5px)'), (.55, 'none'), (.7, 'scale(.92)'), (.95, 'none'), (1.6, 'none'), (2.1, 'translateY(5px)'))
    loop.css += '.press{transform-origin:12px 4px}'
    body = (
        f'<g transform="rotate({tilt} {width / 2:g} 26)">' + paper(inner, ORANGE)
        + pen.text(text, size, 18, 33, WHITE) + group(group(finger, 'press'), at=(inner - 33, 16)) + '</g>'
    )
    return svg(width, 56, text, body, loop.css)


def note(c, pen, text):
    """A remark that sits after a heading and points back at it."""
    size, x, loop = 28, 42, Loop(4.5, 25)
    loop.move('nudge', 'transform', (1, 'none'), (1.2, 'translateX(-6px)'), (1.5, 'none'), (1.7, 'translateX(-6px)'), (2, 'none'))
    arrow = group(line('M36 15C27 9 16 11 8 20m1 -9l-1 9l9 0', c['accent']), 'nudge')
    words = pen.text(text, size, x, 25, c['accent'], attrs=f' transform="rotate(-2 {x} 25)"')
    return svg(round(x + pen.width(text, size)) + 4, 34, text, arrow + words, loop.css)


def letter(c, pen, seal):
    """An envelope that opens on a letter somebody has started to write."""
    width, height, loop = 300, 190, Loop(8, 12)
    left, top, w, h = 52, 88, 196, 92
    middle = left + w / 2

    # The flap turns over its hinge: first in front of the letter, then behind.
    flap = f'M{left} {top}L{middle} {top + 56}L{left + w} {top}z'
    loop.move('front', 'transform', (.9, 'none'), (1.2, 'scaleY(0)'), (7.1, 'scaleY(0)'), (7.4, 'none'), ease='linear')
    loop.move('back', 'transform', (1.2, 'scaleY(0)'), (1.5, 'scaleY(-1)'), (6.8, 'scaleY(-1)'), (7.1, 'scaleY(0)'), ease='linear')
    loop.css += f'.front,.back{{transform-origin:0 {top}px}}.front{{transform:scaleY(0)}}.back{{transform:scaleY(-1)}}'
    loop.move('sheet', 'transform', (1.5, 'translateY(78px)'), (2.2, 'none'), (6.2, 'none'), (6.8, 'translateY(78px)'))
    words = ''
    for i, (text, y) in enumerate((('hi Menna,', 44), ('I have an idea', 72))):
        for k, d in enumerate(pen.outlines(text, 26, left + 24, y)):
            name = f'w{i}{k}'
            at = 2.3 + i * .75 + k * .055
            loop.show(name, (at, 6.3), fade=.08)
            words += f'<path class="{name}" fill="{INK}" d="{d}"/>'
    sheet = group(
        box(left + 10, 14, w - 20, 130, 4, WHITE, c['ink'], 2)
        + line(f'M{left + 24} 92h110M{left + 24} 112h84', '#eadfd8', 2.4) + words, 'sheet')
    pocket = (
        f'<path fill="{PEACH}" stroke="{c["ink"]}" stroke-width="2.4" stroke-linejoin="round" '
        f'd="M{left} {top}L{middle} {top + 52}L{left + w} {top}V{top + h}H{left}z"/>'
        + line(f'M{left} {top + h}L{middle - 26} {top + 39}M{left + w} {top + h}L{middle + 26} {top + 39}', c['ink'], 1.8)
    )
    body = (
        f'<clipPath id="in"><path d="M0 0H{width}V{top + h}H0z"/></clipPath>'
        + f'<rect x="{left}" y="{top}" width="{w}" height="{h}" fill="#f4b9a4"/>'
        + group(f'<path fill="#f4b9a4" stroke="{c["ink"]}" stroke-width="2.4" stroke-linejoin="round" d="{flap}"/>', 'back')
        + f'<g clip-path="url(#in)">{sheet}</g>' + pocket
        + group(f'<path fill="{PEACH}" stroke="{c["ink"]}" stroke-width="2.4" stroke-linejoin="round" d="{flap}"/>'
                + f'<circle cx="{middle}" cy="{top + 46}" r="17" fill="{ORANGE}" stroke="{c["ink"]}" stroke-width="2"/>'
                + seal(middle - 11.5, top + 34.5, 23), 'front')
    )
    return svg(width, height, 'An envelope opens on a letter that begins: hi Menna, I have an idea', body, loop.css)
