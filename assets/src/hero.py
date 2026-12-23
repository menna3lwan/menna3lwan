"""The top of the page: the headline on ruled paper, and a phone beside it."""

import re

from ink import SRC, Loop, box, group, line, svg

# Line by line, with the words to highlight in [brackets].
HEADLINE = ('[Limited] edition.', '[Unlimited] updates.')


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


def stamp(c, sans, text, x, y):
    """A rubber stamp that lands on the paper, centered on (x, y)."""
    w = sans.width(text, 15, 2) + 26
    return (
        f'<g class="stamp" style="transform-origin:{x}px {y}px"><g transform="rotate(-6 {x} {y})">'
        + box(x - w / 2, y - 18, w, 36, 7, 'none', c['accent'], 2.6) + box(x - w / 2 + 4.5, y - 13.5, w - 9, 27, 4, 'none', c['accent'], 1)
        + sans.text(text, 15, x + 1, y + 5.4, c['accent'], 'middle', track=2) + '</g></g>'
    )


def hero(c, sans, pen):
    width, height, left = 520, 320, 42
    plain = [text.replace('[', '').replace(']', '') for text in HEADLINE]
    # As large as the longest line allows, on evenly ruled paper.
    size = min(62, 464 / max(sans.width(text, 1) for text in plain))
    leading = round(size * 1.08 / 2) * 2
    first = round(164 - (len(plain) - 1) * leading / 2 + size * .36)
    step = leading // 2
    parts = [
        '<defs><linearGradient id="f" x1="0" x2="1">'
        '<stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
        '</linearGradient><linearGradient id="v" x1="0" x2="0" y1="0" y2="1">'
        f'<stop stop-color="{c["margin"]}" stop-opacity="0"/><stop offset=".15" stop-color="{c["margin"]}"/>'
        f'<stop offset=".85" stop-color="{c["margin"]}"/><stop offset="1" stop-color="{c["margin"]}" stop-opacity="0"/>'
        f'</linearGradient><mask id="p"><rect width="{width}" height="{height}" fill="url(#f)"/></mask></defs>'
    ]
    rules = ''.join(f'M0 {y}h{width}' for y in range((first + 8) % step, height, step))
    parts.append(f'<path mask="url(#p)" stroke="{c["rule"]}" d="{rules}"/>')
    parts.append(f'<rect x="22" width="2" height="{height}" fill="url(#v)"/>')

    parts.append(logo(c, left, 12, 46))
    parts.append(f'<g fill="{c["accent"]}" transform="rotate(-1.5 98 47)">')
    parts += [
        f'<path class="w" style="animation-delay:{.7 + i * .03:.2f}s" d="{d}"/>'
        for i, d in enumerate(pen.outlines('Menna Elwan, software engineer', 28, 98, 47))
    ]
    parts.append('</g>')

    words = 0
    for i, text in enumerate(HEADLINE):
        y = first + i * leading
        if '[' in text:
            before, marked = text.split(']')[0].split('[')
            x, w, h = left + sans.width(before, size), sans.width(marked, size), size * .94
            parts.append(
                f'<path class="mark" fill="{c["mark"]}" style="transform-origin:{x:.0f}px 0;animation-delay:{1.05 + i * .22:.2f}s" d="'
                f'M{x - 5:.1f} {y - size * .76 + 3:.1f}q{w / 2:.1f} -5 {w + 9:.1f} -2l2 {h / 2:.1f}q1 {h / 4:.1f} -2 {h / 2 - 2:.1f}'
                f'q{-w / 2:.1f} 3 {-w - 8:.1f} 1l-3 {-h / 2:.1f}z"/>'
            )
        x = left
        for word in plain[i].split(' '):
            parts.append(
                f'<g class="word" style="animation-delay:{.15 + words * .09:.2f}s">' + sans.text(word, size, x, y, c['ink']) + '</g>'
            )
            x += sans.width(word + ' ', size)
            words += 1

    y = max(first + (len(plain) - 1) * leading + 42, 268)
    parts.append(stamp(c, sans, 'EDITION 1 OF 1', 122, y - 8))
    parts.append(
        f'<g class="note"><g transform="rotate(-2 214 {y})">'
        + pen.text('psst... watch it go offline', 27, 214, y, c['accent']) + '</g></g>'
    )
    arrow = Loop(3, 20)
    arrow.move('nudge', 'transform', (2.2, 'none'), (2.4, 'translateX(8px)'), (2.6, 'none'), (2.8, 'translateX(8px)'), (3, 'none'))
    parts.append(group(line(f'M462 {y - 10}c18 -5 34 2 42 20m-14 -5l14 5l3 -14', c['accent'], 2.4), 'nudge', 'note'))
    style = (
        '@keyframes in{from{opacity:0}}'
        '@keyframes m{from{transform:translateX(112px);opacity:0}}'
        '@keyframes ain{from{transform:translate(-120px,-8px) rotate(-5deg);opacity:0}}'
        '@keyframes word{from{transform:translateY(14px);opacity:0}}'
        '@keyframes sweep{from{transform:scaleX(0)}}'
        '@keyframes stamp{0%{opacity:0;transform:scale(2.1)}70%{opacity:1;transform:scale(.94)}100%{transform:none}}'
        '.m{animation:m 1.1s .1s cubic-bezier(.34,0,.2,1) both}'
        '.ain{transform-origin:120px 160px;animation:ain 1.1s .1s cubic-bezier(.34,0,.2,1.06) both}'
        '.w{animation:in .2s both}'
        '.word{animation:word .55s cubic-bezier(.2,.7,.2,1) both}'
        '.mark{animation:sweep .7s cubic-bezier(.3,0,.2,1) both}'
        '.note{animation:in .5s 2.2s both}'
        '.stamp{animation:stamp .38s 1.8s cubic-bezier(.5,0,.9,.6) both}' + arrow.css
    )
    label = f'Menna Elwan, software engineer. {" ".join(plain)}'
    return svg(width, height, label, ''.join(parts), style)


def offline(c, sans, bold):
    """An invoice app losing and regaining its connection.

    The picture at rest, and at both ends of the loop, is the offline state with
    two invoices waiting. That is what still viewers and reduced motion show.
    """
    width, height, loop = 296, 320, Loop(12, 6)
    row, top = 37, 133
    x0, x1 = 62, 254  # content edges inside the screen

    def chip(text, soft, ink, y):
        w = bold.width(text, 11) + 14
        return box(x1 - w, y - 13, w, 18, 5, soft) + bold.text(text, 11, x1 - w / 2, y, ink, 'middle')

    def invoice(number, slot, name=''):
        y = top + slot * row
        synced = chip('Synced', c['ok_soft'], c['ok'], y + 23)
        if name:
            synced = group(synced, f's{name}') + group(chip('Queued', c['warn_soft'], c['warn'], y + 23), f'q{name}')
        body = f'<path stroke="{c["border"]}" d="M{x0} {y + row}H{x1}"/>' + sans.text(f'Invoice {number}', 12.5, x0, y + 23, c['ink']) + synced
        return group(body, *([f'n{name}', f'v{name}'] if name else []))

    def status(text, ink):
        w = bold.width(text, 11) + 28
        return (
            box(x1 - w, 58, w, 22, 11, c['card'], c['line'], 1)
            + f'<circle cx="{x1 - w + 12:.1f}" cy="69" r="3.5" fill="{ink}"/>' + bold.text(text, 11, x1 - w + 20, 73, c['ink'])
        )

    loop.show('off', (0, 2), (7.4, 12))
    loop.show('on', (2, 7.4), rest=0)
    for name, synced in (('a', 3), ('b', 3.7)):
        loop.show(f'q{name}', (0, synced), (7, 12))
        loop.show(f's{name}', (synced, 7), rest=0)
    # The two newest invoices leave, the list closes up, and they are taken again.
    loop.show('va', (0, 6.24), (8.4, 12), fade=.4)
    loop.show('vb', (0, 6.24), (9.78, 12), fade=.4)
    loop.move('na', 'transform', (6.84, 'none'), (6.96, 'translateY(-49px)'), (8.4, 'translateY(-49px)'), (8.82, f'translateY({-row}px)'),
              (9.78, f'translateY({-row}px)'), (10.2, 'none'))
    loop.move('nb', 'transform', (6.84, 'none'), (6.96, 'translateY(-12px)'), (9.78, 'translateY(-12px)'), (10.2, 'none'))
    loop.move('old', 'transform', (6.3, 'none'), (6.8, f'translateY({-2 * row}px)'), (8.4, f'translateY({-2 * row}px)'),
              (8.8, f'translateY({-row}px)'), (9.8, f'translateY({-row}px)'), (10.2, 'none'))
    loop.move('tap', 'transform', (8, 'none'), (8.2, 'scale(.95)'), (8.45, 'none'), (9.4, 'none'), (9.6, 'scale(.95)'), (9.85, 'none'))
    loop.move('touch', 'transform', (7.5, 'translate(26px,44px)'), (8, 'none'), (8.2, 'scale(.8)'), (8.45, 'none'),
              (9.4, 'none'), (9.6, 'scale(.8)'), (9.85, 'none'), (10.4, 'translate(26px,44px)'))
    loop.show('finger', (7.5, 10.1), fade=.3, rest=0)
    loop.css += '.tap{transform-origin:158px 107px}.touch{transform-origin:214px 110px}'

    wifi = (
        line('M224 41.5a8.5 8.5 0 0 1 12 0M226.8 44.6a4.6 4.6 0 0 1 6.4 0', c['ink'], 1.7)
        + group(line('M224.5 37.5l11 11.5', c['accent'], 1.7), 'off') + f'<circle cx="230" cy="47.6" r="1.3" fill="{c["ink"]}"/>'
    )
    battery = box(241, 39.5, 14, 8, 2.4, 'none', c['ink'], 1.2) + box(243, 41.5, 8, 4, 1, c['ink'])
    add = box(x0, 92, x1 - x0, 30, 7, c['card'], c['accent'], 1.4) + bold.text('+ New invoice', 12.5, 158, 111.5, c['accent'], 'middle')
    screen = ''.join((
        box(44, 14, 228, 360, 32, c['phone'], c['line']), box(51, 21, 214, 346, 25, c['card']), box(132, 28, 52, 14, 7, c['phone']),
        bold.text('10:24', 10.5, 68, 46, c['ink']), wifi, battery, bold.text('Invoices', 18, x0, 76, c['ink']),
        group(status('Online', c['ok']), 'on'), group(status('Offline', c['warn']), 'off'),
        group(add, 'tap'), '<g clip-path="url(#list)">',
        group(''.join(invoice(f'INV-{n}', slot) for n, slot in ((20418, 2), (20417, 3), (20416, 4))), 'old'),
        invoice('INV-20419', 1, 'a'), invoice('INV-20420', 0, 'b'), '</g>',
        group(f'<circle cx="214" cy="110" r="12" fill="{c["ink"]}" fill-opacity=".28"/>', 'touch', 'finger'),
    ))
    body = (
        '<defs><linearGradient id="f" x1="0" x2="0" y1="0" y2="1"><stop offset=".84" stop-color="#fff"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<mask id="p"><rect width="{width}" height="{height}" fill="url(#f)"/></mask>'
        f'<clipPath id="list"><rect x="51" y="{top - 6}" width="214" height="240"/></clipPath></defs>'
        f'<g mask="url(#p)"><g transform="translate(-12) rotate(2 158 160)">{screen}'
        f'<rect x="112" y="4" width="92" height="22" fill="{c["tape"]}" fill-opacity="{c["tape_alpha"]}" transform="rotate(-5 158 15)"/>'
        '</g></g>'
    )
    label = 'An invoice app with no connection keeps taking invoices, queues them, and syncs them when the network returns.'
    return svg(width, height, label, body, loop.css)
