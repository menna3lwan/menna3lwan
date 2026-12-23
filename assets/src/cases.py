"""Short looping drawings that answer "what happens when...?"."""

from ink import Loop, box, group, line, sheet, svg, tick

WIDTH = 560


class Scene:
    """The fonts, colours and clock that one drawing works with."""

    def __init__(self, c, faces, seconds):
        self.c, self.loop = c, Loop(seconds)
        self.sans, self.bold, self.pen = faces

    def remark(self, text, x, y, size=30, anchor='middle', tilt=-2, colour='accent'):
        return (
            f'<g transform="rotate({tilt} {x:g} {y:g})">'
            + self.pen.text(text, size, x, y, self.c[colour], anchor) + '</g>'
        )

    def card(self, text, waiting='', done='', width=96, dashed=False):
        """A request on its way, with a dot while it waits and a tick once done.

        `waiting` and `done` name the class that shows each mark, or are '' for
        a mark that never hides and None for no mark at all.
        """
        c = self.c
        marks = ''
        if waiting is not None:
            marks += group(f'<circle cx="{width - 14}" cy="15" r="4.5" fill="{c["warn"]}"/>', *filter(None, [waiting]))
        if done is not None:
            marks += group(tick(c, width - 14, 15.5, .9), *filter(None, [done]))
        dash = ' stroke-dasharray="4 4"' if dashed else ''
        return box(0, 0, width, 30, 7, c['card'], c['ink'], 1.7, dash) + self.bold.text(text, 15, 10, 20.5, c['ink']) + marks

    def chip(self, text, x, y, ink, soft, size=15):
        """A state, centred on (x, y)."""
        width = self.bold.width(text, size) + 34
        left = x - width / 2
        return (
            box(left, y - 12, width, 24, 12, soft)
            + f'<circle cx="{left + 14:g}" cy="{y}" r="4" fill="{ink}"/>'
            + self.bold.text(text, size, left + 23, y + size * .35, ink)
        )

    def done(self, height, label, body):
        return svg(WIDTH, height, label, sheet(self.c, WIDTH, height, body), self.loop.css)


# -------------------------------------------------------------- pull the plug


PHONE_X, SERVER_X = 34, 438
SLOTS = (68, 104, 140)


def plug(c, faces, step):
    """The Offline Mode as a cable the reader pulls: 0 plugged in, 1 pulled,
    2 working without it, 3 plugged back in."""
    s = Scene(c, faces, (6, 6, 6, 10)[step])
    loop, height = s.loop, 204
    connected = step in (0, 3)

    # The cable is hidden behind the phone, so the plug can pull it about.
    cord = line('M100 132C160 138 170 104 226 104', c['ink'], 3.2)
    head = (
        line('M258 97h16M258 111h16', c['ink'], 3.4)
        + box(224, 89, 36, 30, 7, c['accent'], c['ink'], 2)
        + line('M234 96v16M241 96v16', c['card'], 1.8)
    )
    socket = (
        line('M320 104C370 104 380 122 450 118', c['ink'], 3.2)
        + box(286, 85, 34, 38, 8, c['card'], c['ink'], 2)
        + line('M297 97h.1M297 111h.1', c['ink'], 5)
    )
    pulled, pushed = 'translate(-26px,14px) rotate(-7deg)', 'translate(27px,0)'
    loop.css += f'.plug{{transform-origin:100px 132px;transform:{pushed if connected else pulled}}}'
    clicks = line('M276 74l-6 -10M288 70v-12M300 74l6 -10', c['accent'], 2.6)
    sparks = ''
    if step == 1:
        loop.move('plug', 'transform', (0, pushed), (1.5, pushed), (1.62, 'translate(-44px,4px) rotate(-13deg)'),
                  (1.95, pulled), ease='ease-out')
        loop.show('spark', (1.55, 1.95), fade=.08, rest=0)
        sparks = group(clicks, 'spark')
    if step == 3:
        loop.move('plug', 'transform', (0, pulled), (.6, pulled), (.95, pushed), ease='ease-in')
        loop.show('spark', (.95, 1.35), fade=.08, rest=0)
        sparks = group(clicks, 'spark')

    phone = (
        box(24, 16, 116, 172, 18, c['card'], c['ink'], 2.4)
        + line('M70 26h24', c['ink'], 3.4)
    )
    online = s.chip('Online', 82, 48, c['ok'], c['ok_soft'])
    offline = s.chip('Offline', 82, 48, c['warn'], c['warn_soft'])
    if step == 0:
        phone += online
    elif step == 2:
        phone += offline
    else:
        flip = 1.7 if step == 1 else 1.05
        before, after = (online, offline) if step == 1 else (offline, online)
        loop.show('was', (0, flip), fade=.15, rest=0)
        loop.show('now', (flip, loop.seconds), fade=.15)
        phone += group(before, 'was') + group(after, 'now')

    server = (
        box(430, 22, 112, 160, 12, c['card'], c['ink'], 2.4)
        + s.bold.text('Server', 14, 443, 49, c['ink'])
        + ''.join(f'<circle cx="{x}" cy="44" r="3.4" fill="{c["ok"]}"/>' for x in (516, 528))
        + line('M431 58h110', c['line'], 1.5)
        + ''.join(box(SERVER_X, y, 96, 30, 7, 'none', c['line'], 1.4, ' stroke-dasharray="3 4"') for y in SLOTS)
    )

    names, cards = ('invoice', 'return', 'payment'), ''
    for i, (name, y) in enumerate(zip(names, SLOTS)):
        if connected:
            leave = (.5, 1.7, 2.9)[i] if step == 0 else (1.4, 2.6, 5.4)[i]
            loop.travel(f'c{i}', (SERVER_X, y), (0, PHONE_X, y), (leave, PHONE_X, y), (leave + .35, 160, 89),
                        (leave + .75, 322, 89), (leave + 1, SERVER_X, y))
            loop.show(f'w{i}', (0, leave + 1), fade=.12, rest=0)
            loop.show(f'd{i}', (leave + 1.05, loop.seconds), fade=.12)
            cards += group(s.card(name, f'w{i}', f'd{i}'), f'c{i}', at=(SERVER_X, y))
        elif step == 1 and i == 0:
            # On its way when the plug goes, so it comes back and waits.
            loop.travel('c0', (PHONE_X, y), (0, PHONE_X, y), (.7, PHONE_X, y), (1.05, 146, 89), (1.5, 206, 89),
                        (1.75, 200, 80), (2.3, PHONE_X, y))
            cards += group(s.card(name, done=None), 'c0', at=(PHONE_X, y))
        elif step == 2:
            if i:
                loop.pop(f'c{i}', (44, 15), .5 + i * .9)
            cards += group(s.card(name, done=None), *([f'c{i}'] if i else []), at=(PHONE_X, y))

    if step == 1:
        loop.show('oops', (1.7, loop.seconds))
    remarks = {
        0: s.remark('straight to the server', 286, 52),
        1: group(s.remark('oops. no network', 286, 52), 'oops'),
        2: s.remark('still selling', 286, 52) + s.remark('saved on the device', 286, 172, 26),
        3: s.remark('in order, one by one', 286, 52),
    }[step]
    if step == 2:
        remarks += line('M200 164c-22 0 -36 -8 -48 -20m1 12l-2 -13l13 -1', c['accent'], 2.2)
    if step == 3:
        # The answer to "return" got lost, so it is sent again and recognised.
        loop.travel('twin', (SERVER_X, SLOTS[1]), (0, PHONE_X, SLOTS[1]), (3.9, PHONE_X, SLOTS[1]), (4.25, 160, 89),
                    (4.7, 330, 95), (4.8, 322, 95), (4.9, 330, 95), (5, 322, 95), (5.1, 326, 95))
        loop.show('ghost', (3.85, 5.1), fade=.2, rest=0)
        cards += group(s.card('return', None, None, dashed=True), 'twin', 'ghost', at=(SERVER_X, SLOTS[1]))
        loop.show('twice', (4.6, loop.seconds))
        remarks += group(s.remark('sent twice, applied once', 286, 172, 26), 'twice')

    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = (
        'Plugged in: invoices, returns and payments go straight to the server.',
        'The plug is pulled: the app says it is offline and the invoice on its way comes back to wait.',
        'With no network, a return and a payment join the invoice in a queue saved on the device.',
        'Plugged back in: the queue replays in order, and a return that is sent twice is applied once.',
    )[step]
    return s.done(height, label, group(cord + head, 'plug') + socket + sparks + phone + server + group(cards, 'cast') + remarks)


# -------------------------------------------------------- one token refresh


def refresh(c, faces):
    """Three requests meet an expired token. One refresh serves them all."""
    s = Scene(c, faces, 11)
    loop, height = s.loop, 224
    slots, wait_x, api_x = (54, 92, 130), 150, 438

    app = box(20, 20, 112, 150, 14, c['card'], c['ink'], 2.4) + s.bold.text('App', 14, 34, 43, c['ink'])
    api = (
        box(430, 20, 112, 150, 12, c['card'], c['ink'], 2.4) + s.bold.text('API', 14, 443, 43, c['ink'])
        + ''.join(box(api_x, y, 96, 30, 7, 'none', c['line'], 1.4, ' stroke-dasharray="3 4"') for y in slots)
    )
    # The gate in front of the API, with its keyhole.
    gate = (
        line('M392 30v132', c['ink'], 5) + f'<circle cx="392" cy="96" r="13" fill="{c["card"]}" stroke="{c["ink"]}" stroke-width="2.4"/>'
        + f'<path fill="{c["ink"]}" d="M392 89a4 4 0 0 1 2.4 7l1.6 7h-8l1.6 -7a4 4 0 0 1 2.4 -7z"/>'
    )
    loop.show('no', (1.45, 2.6), fade=.1, rest=0)
    refused = group(
        box(300, 14, 74, 28, 8, c['card'], c['accent'], 2.4) + s.bold.text('401', 17, 337, 34, c['accent'], 'middle'), 'no')

    cards = ''
    for i, (name, y) in enumerate(zip(('orders', 'cart', 'profile'), slots)):
        go = 6.2 + i * .22
        loop.travel(f'r{i}', (api_x, y), (.4, 28, y), (1.4, 282, y), (1.5, 276, y), (2.3, wait_x, y),
                    (go, wait_x, y), (go + 1, api_x, y))
        loop.show(f'w{i}', (1.5, 5.75), fade=.15, rest=0)
        loop.show(f'd{i}', (go + 1.05, loop.seconds), fade=.12)
        cards += group(s.card(name, f'w{i}', f'd{i}'), f'r{i}', at=(api_x, y))

    def key(colour, x, y):
        return line(f'M{x} {y}h20m-6 0v6m6 -6v5', colour, 2.8) + f'<circle cx="{x - 6}" cy="{y}" r="6" fill="none" stroke="{colour}" stroke-width="2.8"/>'

    # The one request that asks for a new token, and the key it brings back.
    loop.travel('ask', (wait_x, 180), (2.7, wait_x, 180), (3.7, api_x - 6, 180), (4.3, api_x - 6, 180), (5.3, wait_x, 180))
    loop.show('asks', (2.65, loop.seconds))
    loop.show('old', (0, 4), fade=.15, rest=0)
    loop.show('new', (4, loop.seconds), fade=.15)
    refresher = group(
        box(0, 0, 118, 32, 8, c['card'], c['accent'], 2) + s.bold.text('refresh', 14, 11, 21, c['ink'])
        + group(key(c['line'], 88, 16), 'old') + group(key(c['ok'], 88, 16), 'new'), 'ask', 'asks', at=(wait_x, 180))

    loop.show('hold', (2.5, 6), rest=0)
    loop.show('all', (7.4, loop.seconds))
    waiting = group(s.remark('they wait', 312, 104, 28), 'hold')
    ending = group(s.remark('one refresh,', 256, 86, 32) + s.remark('three replays', 262, 120, 32), 'all')
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('Three requests are refused because the token expired. One of them refreshes it while the others wait, '
             'then all three are sent again and succeed.')
    return s.done(height, label, app + api + gate + refused + group(cards + refresher + waiting + ending, 'cast'))


# ------------------------------------------------------- an interrupted payment


def payment(c, faces):
    """A payment that is cut off, and picked up from the state it reached."""
    s = Scene(c, faces, 10)
    loop, height, y = s.loop, 204, 92
    stops = (('started', 86), ('pending', 270), ('paid', 474))

    road = line(f'M86 {y}H474', c['line'], 3, ' stroke-dasharray="2 9"')
    loop.move('road', 'transform', (.5, 'scaleX(0)'), (1.4, 'scaleX(.474)'), (6.1, 'scaleX(.474)'), (7.1, 'none'))
    loop.css += f'.road{{transform-origin:86px {y}px}}'
    walked = group(line(f'M86 {y}H474', c['ink'], 3.4), 'road')
    marks = ''
    for i, (name, x) in enumerate(stops):
        when = (0, 1.4, 7.1)[i]
        if when:
            loop.show(f's{i}', (when, loop.seconds), fade=.12)
        solid = f'<circle cx="{x}" cy="{y}" r="9" fill="{c["ok"] if name == "paid" else c["ink"]}"/>'
        marks += (
            f'<circle cx="{x}" cy="{y}" r="9" fill="{c["sheet"]}" stroke="{c["ink"]}" stroke-width="2.4"/>'
            + group(solid, *([f's{i}'] if when else []))
            + s.bold.text(name, 17, x, y + 38, c['ink'], 'middle')
        )

    coin = (
        f'<circle cx="0" cy="-26" r="17" fill="{c["warn_soft"]}" stroke="{c["ink"]}" stroke-width="2.2"/>'
        + s.bold.text('EGP', 11, 0, -22, c['ink'], 'middle')
    )
    loop.travel('coin', (474, y), (.5, 86, y), (1.4, 270, y), (2, 270, y), (2.6, 372, y), (3, 380, y + 46), (3.05, 270, y),
                (6.1, 270, y), (7.1, 474, y))
    loop.show('alive', (0, 2.75), (4.9, loop.seconds), fade=.2)
    loop.show('hit', (2.5, 3.6), fade=.08, rest=0)
    bolt = group(
        f'<path fill="{c["accent"]}" stroke="{c["ink"]}" stroke-width="1.8" stroke-linejoin="round" d="M388 24l-22 32h14l-8 26l26 -36h-14l10 -22z"/>', 'hit')

    # The state it had reached is still there, so that is where it resumes.
    loop.move('ring', 'stroke-dashoffset', (3.7, 230), (4.4, 0), ease='ease-out')
    loop.show('ringed', (3.7, loop.seconds), fade=.05)
    ring = group(line(f'M306 {y + 22}c-20 -12 -72 -10 -76 8c-3 18 66 22 80 6c6 -10 -10 -18 -30 -19', c['accent'], 2.4,
                      ' stroke-dasharray="230 230"').replace('<path', '<path class="ring"'), 'ringed')
    loop.show('note', (4.3, loop.seconds))
    remark = group(s.remark('it stopped here, so it resumes here', 270, 178, 28), 'note')
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A payment moves from started to pending and is cut off. The app reads the last state it saved, '
             'resumes from pending and reaches paid.')
    return s.done(height, label, road + group(walked + marks + bolt + ring + remark + group(coin, 'coin', 'alive', at=(474, y)), 'cast'))


# ----------------------------------------------------------- the router's rule


def guard(c, faces):
    """A doctor without an approved license is always led to the same room."""
    s = Scene(c, faces, 12)
    loop, height = s.loop, 224

    def door(x, y, name, open_colour):
        return (
            box(x, y, 60, 78, 6, c['card'], c['ink'], 2.4) + box(x + 8, y + 8, 44, 70, 3, open_colour, c['ink'], 1.6)
            + f'<circle cx="{x + 44}" cy="{y + 46}" r="3" fill="{c["ink"]}"/>'
            + s.bold.text(name, 15, x + 72, y + 46, c['ink'])
        )

    loop.show('open', (8.1, loop.seconds), fade=.15)
    home = door(400, 16, 'home', c['card']) + group(box(408, 24, 44, 70, 3, c['ok_soft'], c['ok'], 2), 'open') + (
        f'<circle cx="444" cy="62" r="3" fill="{c["ink"]}"/>')
    pending = door(400, 122, 'pending', c['warn_soft'])
    post = (
        line('M236 60v124', c['ink'], 5)
        + f'<path fill="{c["accent"]}" stroke="{c["ink"]}" stroke-width="2" stroke-linejoin="round" d="M196 66h72l14 16l-14 16h-72z"/>'
        + s.bold.text('router', 16, 234, 87.5, c['card'] if c['ink'] == '#101010' else '#101010', 'middle')
    )
    paths = line('M286 76C330 62 350 54 392 54M286 90C330 120 350 156 392 160', c['line'], 2.4, ' stroke-dasharray="2 8"')

    def doctor():
        return (
            # Hair, face, coat and stethoscope, standing at (0, 0).
            f'<path fill="#5b3a2e" stroke="{c["ink"]}" stroke-width="1.6" stroke-linejoin="round" d="M-14 -38c-2 -20 30 -20 28 0l2 14h-32z"/>'
            '<circle cx="0" cy="-36" r="10.5" fill="#ffd9cc"/>'
            f'<path fill="{c["card"]}" stroke="{c["ink"]}" stroke-width="2" stroke-linejoin="round" d="M-17 0c-1 -16 5 -24 17 -24s18 8 17 24z"/>'
            + line('M-6 -23c0 8 2 11 6 11s6 -3 6 -11M0 -12v5', c['accent'], 2)
            + line('M-4 -37h.1M4 -37h.1', '#101010', 2.6) + line('M-3 -31.5q3 2.4 6 0', '#101010', 1.4)
        )

    rest, room = (376, 104), (376, 208)
    loop.travel('dr', rest, (.4, 60, 190), (1.3, 190, 190), (1.6, 196, 190), (2.4, 372, 98), (2.55, 364, 98), (2.7, 372, 98),
                (2.85, 364, 98), (3.7, *room), (4.6, *room), (5.2, 300, 200), (5.7, 372, 98), (5.85, 364, 98), (6, 372, 98),
                (6.9, *room), (8.4, *room), (9.4, *rest))
    loop.show('shut', (2.4, 3.3), (5.7, 6.5), fade=.1, rest=0)
    stop = group(line('M470 26l22 22M492 26l-22 22', c['accent'], 4.4), 'shut')

    license = (
        box(24, 30, 132, 76, 8, c['card'], c['ink'], 2) + s.bold.text('License', 15, 36, 54, c['ink'])
        + line('M36 68h64M36 80h84M36 92h48', c['line'], 2.4)
    )
    loop.move('ok', 'transform', (7.4, 'scale(2.2)'), (7.6, 'scale(.93)'), (7.75, 'none'), ease='ease-in')
    loop.css += '.ok{transform-origin:104px 78px}'
    loop.show('oks', (7.4, loop.seconds), fade=.1)
    approved = group(
        '<g transform="rotate(-9 104 78)">' + box(56, 64, 98, 28, 6, c['sheet'], c['ok'], 2.4)
        + s.bold.text('APPROVED', 14, 105, 83, c['ok'], 'middle', track=1) + '</g>', 'ok', 'oks')

    loop.show('no', (3.3, 7.2), rest=0)
    loop.show('yes', (9.2, loop.seconds))
    remarks = group(s.remark('no way around it', 124, 146, 28), 'no') + group(s.remark("now she's in", 112, 146, 28), 'yes')
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A doctor tries to reach the home screen twice and the router sends her to the pending screen both times. '
             'Once her license is approved, the same route lets her in.')
    return s.done(height, label, paths + post + home + pending + license + group(
        stop + approved + remarks + group(doctor(), 'dr', at=rest), 'cast'))
