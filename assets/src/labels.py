"""Handwritten pieces of paper: links, questions, buttons and remarks."""

from ink import Loop, box, group, line, svg

# The papers are the same in both themes, so one file serves both.
INK, WHITE, ORANGE, YELLOW, PEACH = '#101010', '#ffffff', '#e04010', '#fff1b8', '#ffd9cc'


def paper(width, colour):
    """A strip of paper that lifts a little at the lower edge."""
    return (
        f'<path fill="#000" fill-opacity=".16" d="M6 10h{width - 2}v39q-{width / 2:g} 5 -{width - 2} 1z"/>'
        f'<rect x="4" y="6" width="{width}" height="40" fill="{colour}"/>'
    )


def stuck(loop, width, tilt, delay, body):
    """Tilts a paper, sticks it on after `delay` and lets it sway now and then."""
    loop.css += (
        '@keyframes stick{from{opacity:0;transform:translateY(-16px) rotate(7deg) scale(1.12)}}'
        f'.stick{{transform-origin:{width / 2:g}px 26px;animation:stick .42s {delay:g}s cubic-bezier(.3,0,.2,1.5) both}}'
        f'.sway{{transform-origin:{width / 2:g}px 6px}}'
    )
    still, over = f'rotate({tilt}deg)', f'rotate({-tilt * .9:g}deg)'
    start = 2 + delay
    loop.move('sway', 'transform', (start, still), (start + .2, over), (start + .45, f'rotate({tilt * 1.6:g}deg)'),
              (start + .7, over), (start + .95, still))
    loop.css += f'.sway{{transform:{still}}}'
    return group(body, 'sway', 'stick')


def tab(pen, text, colour, ink, tilt, delay=0.0):
    """A link."""
    size, pad = 27, 20
    inner = round(pen.width(text, size) + 2 * pad)
    width, loop = inner + 8, Loop(9, 8)
    body = stuck(loop, width, tilt, delay, paper(inner, colour) + pen.text(text, size, width / 2, 34, ink, 'middle'))
    return svg(width, 54, text, body, loop.css)


# Small drawings, 32 by 32, for the questions.
ICONS = {
    'plug': line('M3 24c7 2 7 -8 12 -8', INK, 2.4) + box(14, 9, 9, 14, 2.5, ORANGE, INK, 1.8) + line('M23 12.5h5M23 19.5h5', INK, 2.4),
    'key': f'<circle cx="9" cy="16" r="5.6" fill="none" stroke="{INK}" stroke-width="2.4"/>' + line('M15 16h14m-3 0v6m-6 -6v5', INK, 2.4),
    'card': box(3, 7, 26, 19, 3.5, WHITE, INK, 2) + f'<path fill="{ORANGE}" d="M4 11h24v4.500h-24z"/>' + line('M8 21h7', INK, 2.2),
    'badge': (
        box(5, 9, 22, 19, 3, WHITE, INK, 2) + line('M12 9v-5h8v5', INK, 2)
        + line('M16 14v9m-4.5 -4.5h9', ORANGE, 2.8)
    ),
}


def question(pen, text, icon, colour, tilt, delay):
    """What a reader taps to see the answer."""
    # Together with the arrow GitHub puts before it, this fits a small phone.
    size, inner = 26, round(pen.width(text, 26) + 66)
    width, loop = inner + 8, Loop(11, 8)
    body = paper(inner, colour) + group(ICONS[icon], at=(14, 10)) + pen.text(text, size, 53, 34, INK)
    return svg(width, 54, text, stuck(loop, width, tilt, delay, body), loop.css)


def button(pen, text, tilt=-1):
    """The next step of the demo, with a finger that keeps pressing it."""
    size, inner = 27, round(pen.width(text, 27) + 68)
    width, loop = inner + 8, Loop(2.4)
    finger = (
        f'<path fill="{WHITE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round" '
        'd="M9 27c-2 -4 -6 -7 -6 -10c0 -2.4 3 -2.4 4.200 -.6l1.600 2.200v-13c0 -3.200 4.200 -3.200 4.200 0v7.600c.4 -2 3.800 -1.800 3.800 .6'
        'c.6 -1.700 3.700 -1.300 3.700 .9c.7 -1.200 3.300 -.9 3.300 1.500v4.600c0 2.600 -1.100 4 -1.700 6.200z"/>'
    )
    loop.move('press', 'transform', (.2, 'translateY(5px)'), (.55, 'none'), (.7, 'scale(.92)'), (.95, 'none'), (1.6, 'none'), (2.1, 'translateY(5px)'))
    loop.css += '.press{transform-origin:12px 4px}'
    body = (
        f'<g transform="rotate({tilt} {width / 2:g} 26)">' + paper(inner, ORANGE)
        + pen.text(text, size, 20, 34, WHITE) + group(group(finger, 'press'), at=(inner - 36, 16)) + '</g>'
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
