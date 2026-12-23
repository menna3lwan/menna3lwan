"""Drawings for the question wall: problems any product runs into."""

from cases import Scene
from ink import box, cross, dot, group, line, shape, tick


def reply(c, faces):
    """A reply is lost, so the request is repeated with the same key."""
    s = Scene(c, faces, 11)
    loop, height, lane, back = s.loop, 210, 58, 124
    home = 32

    def request(name, *classes):
        return group(
            box(0, 0, 104, 50, 8, c['card'], c['ink'], 1.8) + s.bold.text('pay 500', 17, 12, 21, c['ink'])
            + s.bold.text('key 7f3a', 16, 12, 41, c['accent']), name, *classes, at=(home, lane))

    phone = box(22, 16, 124, 178, 18, c['card'], c['ink'], 2.4) + line('M72 26h24', c['ink'], 3.4)
    server = (
        box(402, 16, 136, 178, 12, c['card'], c['ink'], 2.4) + s.bold.text('Server', 15, 416, 42, c['ink'])
        + dot(516, 37, 3.4, c['ok']) + dot(528, 37, 3.4, c['ok']) + line('M403 54h134', c['line'], 1.5)
    )

    # The key it has already seen, and what it charged.
    loop.pop('row', (470, 76), 1.7)
    loop.move('glow', 'opacity', (5.4, 0), (5.6, 1), (6.4, 1), (6.7, 0))
    loop.css += '.glow{opacity:0}'
    loop.show('zero', (0, 1.7), fade=.1, rest=0)
    loop.show('one', (1.7, loop.seconds), fade=.1)
    ledger = (
        group(box(412, 63, 116, 28, 6, c['mark']), 'glow')
        + group(s.bold.text('7f3a', 16, 420, 83, c['accent']) + s.bold.text('500', 16, 476, 83, c['ink']) + tick(c, 518, 78), 'row')
        + group(s.bold.text('0 charges', 16, 470, 180, c['soft'], 'middle'), 'zero')
        + group(s.bold.text('1 charge', 18, 470, 180, c['ink'], 'middle'), 'one')
    )

    for name, start in (('first', .6), ('again', 4.4)):
        loop.travel(name, (home, lane), (start, home, lane), (start + 1, 292, lane))
        loop.show(f'{name}s', (start, start + .95), fade=.12, rest=0)

    def paid(*classes):
        return group(box(0, 0, 78, 32, 16, c['ok_soft'], c['ok'], 1.8) + s.bold.text('paid', 16, 14, 21.5, c['ok']) + tick(c, 60, 16), *classes, at=(45, back))

    loop.travel('lost', (45, back), (1.9, 320, back), (2.7, 232, back), (3, 226, back + 26))
    loop.show('losts', (1.9, 2.75), fade=.15, rest=0)
    loop.show('snap', (2.6, 3.3), fade=.08, rest=0)
    loop.travel('kept', (45, back), (6.1, 320, back), (7.1, 45, back))
    loop.show('kepts', (6.1, loop.seconds), fade=.15)

    loop.show('w1', (2.8, 4.3), rest=0)
    loop.show('w2', (5.5, 7), rest=0)
    loop.show('w3', (7.3, loop.seconds))
    remarks = (
        group(s.remark('the reply got lost', 274, 184, 29, color='soft'), 'w1')
        + group(s.remark('I know this key', 274, 42, 29), 'w2')
        + group(s.remark('asked twice,', 274, 92, 33) + s.remark('charged once', 278, 126, 33), 'w3')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A payment request reaches the server, but the reply is lost. The app asks again with the same key, '
             'and the server returns the first result instead of charging twice.')
    return s.done(height, label, phone + server + request('stay') + group(
        ledger + request('first', 'firsts') + request('again', 'agains') + paid('lost', 'losts')
        + group(cross(c, 226, back + 16, 1.7), 'snap') + paid('kept', 'kepts') + remarks, 'cast'))


def edit(c, faces):
    """Two people change one record. The second save starts from an old version."""
    s = Scene(c, faces, 12)
    loop, height, y = s.loop, 210, 74
    left, right, hit_left, hit_right = 20, 412, 66, 366

    def change(text, version):
        return box(0, 0, 128, 60, 8, c['card'], c['ink'], 2) + s.bold.text(text, 18, 13, 26, c['ink']) + version

    def base(number, *classes):
        return group(s.bold.text(f'from v{number}', 16, 13, 48, c['soft']), *classes)

    def value(name, before, after, row, second):
        loop.show(f'{name}0', (0, second), fade=.1, rest=0)
        loop.show(f'{name}1', (second, loop.seconds), fade=.1)
        top = 72 + row * 38
        return (
            s.bold.text(name, 17, 216, top + 20, c['soft']) + group(s.bold.text(before, 17, 344, top + 20, c['ink'], 'end'), f'{name}0')
            + group(box(296, top, 56, 28, 5, c['mark']) + s.bold.text(after, 17, 344, top + 20, c['ink'], 'end'), f'{name}1')
        )

    saved, refused, landed = 2.1, 4.4, 8.3
    record = box(202, 20, 160, 134, 12, c['card'], c['ink'], 2.4) + s.bold.text('Invoice', 18, 216, 46.5, c['ink']) + line('M203 60h158', c['line'], 1.5)
    versions = ''
    for number, start, end in ((1, 0, saved), (2, saved, landed), (3, landed, loop.seconds)):
        loop.show(f'v{number}', (start, end), fade=.1, rest=number == 3)
        versions += group(box(312, 30, 38, 22, 11, c['warn_soft']) + s.bold.text(f'v{number}', 16, 331, 46.8, c['warn'], 'middle'), f'v{number}')
    record += versions + value('price', '450', '480', 0, saved) + value('quantity', '2', '3', 1, landed)

    loop.travel('mona', (left, y), (1.3, left, y), (1.9, hit_left, y), (2.2, hit_left, y), (2.8, left, y))
    loop.travel('omar', (right, y), (3.6, right, y), (4.2, hit_right, y), (4.4, hit_right + 8, y), (4.5, hit_right, y), (5.1, right + 6, y), (5.3, right, y),
                (7.5, right, y), (8.1, hit_right, y), (8.4, hit_right, y), (9, right, y))
    loop.show('t1', (saved, loop.seconds), fade=.1)
    loop.show('t2', (landed, loop.seconds), fade=.1)
    loop.show('b1', (0, 6), fade=.12, rest=0)
    loop.show('b2', (6, loop.seconds), fade=.12)
    cards = (
        s.bold.text('Mona', 18, left + 4, y - 12, c['ink']) + s.bold.text('Omar', 18, right + 4, y - 12, c['ink'])
        + group(change('price 480', base(1)) + group(tick(c, 109, 43, 1.1), 't1'), 'mona', at=(left, y))
        + group(change('quantity 3', base(1, 'b1') + base(2, 'b2')) + group(tick(c, 109, 43, 1.1), 't2'), 'omar', at=(right, y))
    )
    loop.show('no', (refused, 5.6), fade=.08, rest=0)
    loop.show('w1', (5, 6.9), rest=0)
    loop.show('w2', (8.7, loop.seconds))
    extra = (
        group(cross(c, 388, 50, 1.9), 'no')
        + group(s.remark('v1 is old, look at v2 first', 376, 186, 29), 'w1') + group(s.remark("nobody's work got lost", 282, 188, 32), 'w2')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('Mona and Omar edit the same invoice. Mona saves first. Omar is refused because his copy is old, '
             'so he looks at the new version and saves again. The invoice keeps both changes.')
    return s.done(height, label, group(record + cards + extra, 'cast'))


def rose(c, *classes, at):
    return group(
        line('M0 14v26M0 30c8 0 11 -4 12 -9M0 34c-8 0 -10 -4 -11 -8', c['ok'], 2.6)
        + shape('M-15 -4c-3 12 5 19 15 19s18 -7 15 -19c-3 -11 -10 -14 -15 -14s-12 3 -15 14z', c['accent'], c['ink'], 2)
        + line('M3 0c0 -4 -7 -4 -7 1c0 6 11 6 12 -1c1 -8 -13 -11 -17 -2c-3 9 8 14 15 10', c['on_accent'], 1.9), *classes, at=at)


def tulip(c, *classes, at):
    return group(
        line('M0 14v26M0 38c-9 -2 -12 -9 -12 -16M0 38c9 -2 12 -9 12 -16', c['ok'], 2.6)
        + shape('M-15 -17l8 8l7 -11l7 11l8 -8c3 18 -2 32 -15 32s-18 -14 -15 -32z', '#ffd04a', '#101010', 2)
        + line('M-7 -9c-1 8 1 14 3 18M7 -9c1 8 -1 14 -3 18', '#101010', 1.5), *classes, at=at)


def late(c, faces):
    """Two searches, and the first one answers last."""
    s = Scene(c, faces, 11)
    loop, height = s.loop, 210
    phone = (
        box(24, 14, 150, 182, 18, c['card'], c['ink'], 2.4) + box(36, 30, 126, 32, 16, c['sheet'], c['ink'], 1.8)
        + f'<circle cx="52" cy="45" r="5.5" fill="none" stroke="{c["ink"]}" stroke-width="2.2"/>' + line('M56 49.5l5 5', c['ink'], 2.4)
    )
    server = (
        box(432, 14, 108, 182, 12, c['card'], c['ink'], 2.4) + s.bold.text('Server', 15, 446, 40, c['ink'])
        + dot(518, 35, 3.4, c['ok']) + dot(529, 35, 3.4, c['ok']) + line('M433 52h106', c['line'], 1.5)
    )
    loop.show('q1', (0, 1.5), fade=.1, rest=0)
    loop.show('q2', (1.5, loop.seconds), fade=.1)
    typed = group(s.bold.text('rose', 17, 70, 51.5, c['ink']), 'q1') + group(s.bold.text('tulip', 17, 70, 51.5, c['ink']), 'q2')
    loop.show('shown', (4, loop.seconds), fade=.2)
    result = tulip(c, 'shown', at=(99, 116))
    loop.show('load', (0, 4), fade=.15, rest=0)
    loop.move('spin', 'transform', (0, 'rotate(0)'), (4, 'rotate(1440deg)'), ease='linear')
    loop.css += '.spin{transform-origin:99px 122px}'
    result += group(line('M99 106a16 16 0 1 1 -15 10', c['line'], 4), 'spin', 'load')

    def ask(number, word):
        return (
            box(0, 0, 100, 34, 8, c['card'], c['ink'], 1.8) + dot(18, 17, 10, c['accent']) + s.bold.text(str(number), 15, 18, 22, c['on_accent'], 'middle')
            + s.bold.text(word, 16, 36, 22.5, c['ink'])
        )

    def answer(number, flower):
        return (
            box(0, 0, 66, 74, 8, c['card'], c['ink'], 1.8) + dot(12, 12, 9, c['accent']) + s.bold.text(str(number), 14, 12, 16.8, c['on_accent'], 'middle')
            + f'<g transform="translate(36 30) scale(.82)">{flower}</g>'
        )

    loop.travel('a1', (186, 60), (.5, 186, 60), (1.5, 330, 60))
    loop.show('a1s', (.5, 1.45), fade=.12, rest=0)
    loop.travel('a2', (186, 124), (1.8, 186, 124), (2.6, 330, 124))
    loop.show('a2s', (1.8, 2.55), fade=.12, rest=0)
    # The second answer is quick. The first one bounces off the screen.
    loop.travel('r2', (180, 112), (2.8, 362, 112), (3.9, 180, 112))
    loop.show('r2s', (2.8, 3.95), fade=.12, rest=0)
    stop = (222, 66)
    loop.travel('r1', stop, (5, 362, 66), (6.3, 180, 66), (6.6, 222, 60), (6.9, *stop))
    loop.show('r1s', (5, loop.seconds), fade=.15)
    loop.show('slow', (2, 4.8), rest=0)
    loop.show('w1', (6.6, loop.seconds))
    loop.show('no', (6.35, loop.seconds), fade=.08)
    moving = (
        group(ask(1, 'rose'), 'a1', 'a1s', at=(186, 60)) + group(ask(2, 'tulip'), 'a2', 'a2s', at=(186, 124))
        + group(answer(2, tulip(c, at=(0, 0))), 'r2', 'r2s', at=(180, 112))
        + group(answer(1, rose(c, at=(0, 0))) + group(cross(c, 60, 8, 1.6), 'no'), 'r1', 'r1s', at=stop)
        + group(dot(462, 78, 4, c['warn']) + dot(476, 78, 4, c['warn']) + dot(490, 78, 4, c['warn']), 'slow')
        + group(s.remark('too late,', 356, 96, 31) + s.remark('number one', 358, 128, 29), 'w1')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A search for a rose is replaced by a search for a tulip. The tulip arrives first and is shown. '
             'When the rose arrives late, it is turned away because a newer search exists.')
    return s.done(height, label, phone + server + group(typed + result + moving, 'cast'))


def outage(c, faces):
    """A service is down. Every wait is twice as long, and the screen keeps its data."""
    s = Scene(c, faces, 11)
    loop, height, axis = s.loop, 210, 142
    unit, first = 44, 214
    tries = [(first, .8), (first + unit, 1.7), (first + 3 * unit, 3.5), (first + 7 * unit, 7.1)]
    end = tries[-1][0]

    phone = (
        box(22, 16, 142, 178, 18, c['card'], c['ink'], 2.4) + line('M81 26h24', c['ink'], 3.4) + s.bold.text('Prices', 18, 38, 56, c['ink'])
        + ''.join(line(f'M38 {y}h{w}', c['line'], 7) + line(f'M132 {y}h16', c['soft'], 7) for y, w in ((80, 62), (104, 48), (128, 70)))
    )
    fresh = s.chip('just now', 93, 166, c['ok'], c['ok_soft'], 16)
    loop.show('f1', (7.3, loop.seconds), fade=.12)
    loop.show('f2', (0, 7.3), fade=.12, rest=0)
    phone += group(fresh, 'f1') + group(s.chip('2 min ago', 93, 166, c['warn'], c['warn_soft'], 16), 'f2')

    down, up = first - 24, first + 5.6 * unit
    state = (
        box(down, 18, up - down, 34, 8, c['mark'], c['accent'], 1.8) + s.bold.text('service down', 17, (down + up) / 2, 41, c['ink'], 'middle')
        + box(up + 6, 18, 540 - up - 6, 34, 8, c['ok_soft'], c['ok'], 1.8) + s.bold.text('back', 17, (up + 546) / 2, 41, c['ink'], 'middle')
    )
    marks = line(f'M{down} {axis}H540', c['line'], 2.6, ' stroke-dasharray="2 8"')
    for i, (x, t) in enumerate(tries):
        loop.pop(f't{i}', (x, axis), t)
        good = i == 3
        marks += group(
            dot(x, axis, 14, c['card'], c['ok'] if good else c['accent'], 2.4) + (tick(c, x, axis, 1.15) if good else cross(c, x, axis, 1.05)), f't{i}')
        if i:
            before, x0 = tries[i - 1][1], tries[i - 1][0]
            loop.show(f'g{i}', (before + .2, loop.seconds), fade=.2)
            wait = x - x0
            marks += group(
                line(f'M{x0 + 6} {axis - 20}q{wait / 2 - 6} {-14 - wait * .1:g} {wait - 12} 0', c['ink'], 2.2)
                + s.bold.text(f'{2 ** (i - 1)} s', 17, (x0 + x) / 2, axis - 34 - wait * .05, c['ink'], 'middle'), f'g{i}')

    # Where we are now.
    loop.move('now', 'transform', (.3, f'translateX({down - end}px)'), (.8, f'translateX({first - end}px)'), (7.1, 'none'), ease='linear')
    loop.show('nows', (.3, 7.2), fade=.1, rest=0)
    now = group(line(f'M{end} 58V{axis + 24}', c['accent'], 2.2, ' stroke-dasharray="5 5"'), 'now', 'nows')
    loop.show('w1', (3.7, 7), rest=0)
    loop.show('w2', (7.4, loop.seconds))
    remarks = (
        group(s.remark('each wait is longer', 372, 190, 29, color='soft'), 'w1') + group(s.remark('the screen never went blank', 366, 190, 30), 'w2')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('While a service is down the app tries again after one, two and four seconds. Its screen keeps the last prices '
             'and says they are two minutes old, until a try succeeds.')
    return s.done(height, label, group(phone + state + marks + now + remarks, 'cast'))


def friday(c, faces, first):
    """Errors jump after a release. `first` is what gets done about it first."""
    s = Scene(c, faces, 9)
    loop, height, low, high = s.loop, 210, 142, 52
    switched = first == 'switch'
    rise, fall = 168, 236 if switched else 452
    curve = f'M34 {low}c30 -6 50 5 {rise - 54} 0c14 -4 12 {high - low} 30 {high - low}H{fall}c16 0 14 {low - high} 30 {low - high}'
    curve += f'c{(520 - fall) / 3:g} 4 {(520 - fall) / 2:g} -6 {520 - fall - 30} 0'
    area = f'M{rise - 20} {low}c14 -4 12 {high - low} 30 {high - low}H{fall}c16 0 14 {low - high} 30 {low - high}z'
    end = 4.2 if switched else 6.6
    loop.move('draw', 'stroke-dashoffset', (.3, '100'), (1.3, f'{100 - 100 * .33:g}'), (end, '0'), ease='linear')
    loop.show('fill', (end - (.9 if switched else .5), loop.seconds), fade=.5)
    chart = (
        line(f'M34 22V{low + 18}H528', c['ink'], 2.4) + s.bold.text('errors', 17, 46, 36, c['soft'])
        + line(f'M146 {low + 18}V30', c['line'], 2.2, ' stroke-dasharray="4 6"') + s.bold.text('release', 17, 146, low + 39, c['ink'], 'middle')
        + group(f'<path fill="{c["mark"]}" d="{area}"/>', 'fill')
        + line(curve, c['accent'], 3.6, ' class="draw" pathLength="100" stroke-dasharray="100"')
    )

    # The switch the feature shipped behind.
    flip = 2.3
    knob = 36 if switched else 0
    x, y = 392, 26
    if switched:
        loop.move('knob', 'transform', (flip, f'translateX({knob}px)'), (flip + .25, 'none'), ease='ease-out')
        loop.show('on', (0, flip), fade=.15, rest=0)
    track_on = group(box(x, y, 72, 36, 18, c['accent'], c['ink'], 2.2), *(['on'] if switched else []))
    toggle = (
        s.bold.text('new checkout', 17, x + 36, y + 57, c['ink'], 'middle') + box(x, y, 72, 36, 18, c['line'], c['ink'], 2.2) + track_on
        + group(dot(x + 18 + (0 if switched else 36), y + 18, 12, c['card'], c['ink'], 2.2), *(['knob'] if switched else []))
    ) if switched else ''

    lens = f'<circle cx="0" cy="0" r="15" fill="{c["card"]}" fill-opacity=".75" stroke="{c["ink"]}" stroke-width="3"/>' + line('M11 11l12 13', c['ink'], 5)
    if switched:
        rest = (204, 88)
        loop.travel('look', rest, (4.6, 220, 74), (5.4, 194, 106), (6, 216, 110), (6.6, *rest))
        loop.show('looks', (4.5, loop.seconds))
        loop.show('w', (4.8, loop.seconds))
        words = group(s.remark("now there's time to look", 404, 124, 29), 'w')
    else:
        rest = (430, 76)
        loop.travel('look', rest, (1.6, 206, 80), (2.5, 290, 74), (3.4, 236, 82), (4.5, 380, 74), (5.4, 330, 82), (6.2, *rest))
        loop.show('looks', (1.5, loop.seconds))
        loop.show('w', (2.4, loop.seconds))
        words = group(s.remark('still broken for everyone', 316, 130, 30), 'w')
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = (
        'Errors jump after a release. The new feature is switched off, errors fall at once, and the search for the cause starts calmly.'
        if switched else
        'Errors jump after a release and stay high the whole time somebody looks for the bug.'
    )
    return s.done(height, label, group(chart + toggle + group(lens, 'look', 'looks', at=rest) + words, 'cast'))


def column(c, faces):
    """A column gets a new name in five steps, while the app keeps reading."""
    s = Scene(c, faces, 14)
    loop, height = s.loop, 224
    old, new, width, top, row = 152, 306, 128, 52, 30
    people = ('Mona', 'Omar', 'Sara')
    steps = (('add', .8), ('write both', 2.6), ('copy', 4.6), ('read new', 7), ('drop', 9))

    def frame(x, title, dash=''):
        return (
            box(x, top, width, row * 4, 8, c['card'], c['ink'], 2.2, dash) + s.bold.text(title, 17, x + 14, top + 21, c['ink'])
            + line(f'M{x + 1} {top + row}h{width - 2}M{x + 1} {top + 2 * row}h{width - 2}M{x + 1} {top + 3 * row}h{width - 2}', c['line'], 1.4)
        )

    def name(i, x, *classes):
        return group(s.sans.text(people[i], 17, x + 14, top + row * (i + 1) + 21, c['ink']), *classes)

    # The old column leaves a dashed outline behind.
    loop.show('gone', (steps[4][1] + .2, loop.seconds))
    ghost = group(box(old, top, width, row * 4, 8, 'none', c['line'], 2, ' stroke-dasharray="5 6"'), 'gone')
    loop.show('old', (0, steps[4][1]), fade=.4, rest=0)
    before = frame(old, 'name') + name(0, old) + name(1, old)
    loop.pop('o2', (old + 40, top + row * 3 + 15), steps[1][1] + .2)
    before = group(before + group(name(2, old), 'o2'), 'old')

    loop.show('new', (steps[0][1], loop.seconds), fade=.3)
    after = frame(new, 'full_name')
    loop.pop('n2', (new + 40, top + row * 3 + 15), steps[1][1] + .2)
    after += group(name(2, new), 'n2')
    for i in (0, 1):
        t = steps[2][1] + .2 + i * .8
        loop.move(f'n{i}', 'transform', (t, f'translateX({old - new}px)'), (t + .7, 'none'))
        loop.show(f'n{i}s', (t, loop.seconds), fade=.1)
        after += name(i, new, f'n{i}', f'n{i}s')
    after = group(after, 'new')

    # The app reads one column at a time and never stops.
    loop.move('app', 'transform', (steps[3][1] + .1, f'translateX({old - new}px)'), (steps[3][1] + .8, 'none'))
    middle = new + width / 2
    app = group(
        box(middle - 47, 10, 94, 28, 14, c['ok_soft'], c['ok'], 1.8) + dot(middle - 31, 24, 4.5, c['ok']) + s.bold.text('app', 17, middle - 19, 29.7, c['ok'])
        + line(f'M{middle + 26} 19v9m-4 -4l4 5l4 -5', c['ok'], 2.2), 'app')

    # Every step, ticked off as it is done.
    x, size, stepper = 22, 18, ''
    spare = (516 - sum(s.bold.width(text, size) + 27 for text, _ in steps)) / (len(steps) - 1)
    for i, (text, t) in enumerate(steps):
        loop.show(f's{i}', (t, loop.seconds), fade=.15)
        for disc, digit, ink, *when in (
            (dot(x + 10, 200, 10, c['card'], c['line'], 2), c['soft'], c['soft']),
            (dot(x + 10, 200, 11, c['accent']), c['on_accent'], c['ink'], f's{i}'),
        ):
            stepper += group(disc + s.bold.text(str(i + 1), 15, x + 10, 205.3, digit, 'middle') + s.bold.text(text, size, x + 26, 206, ink), *when)
        x += s.bold.width(text, size) + 27 + spare
    loop.show('w', (9.6, loop.seconds))
    words = group(s.remark('the app', 494, 96, 30) + s.remark('never', 494, 124, 30) + s.remark('stopped', 494, 152, 30), 'w')
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A column called name becomes full_name in five steps: add the new column, write to both, copy the old rows, '
             'read the new one, drop the old one. The app keeps running through all of them.')
    return s.done(height, label, group(ghost + before + after + app + stepper + words, 'cast'))


def rows(c, faces):
    """A window over a long list. Rows outside it are never built."""
    s = Scene(c, faces, 10)
    loop, height, row = s.loop, 210, 32
    x, width, top, bottom, first = 206, 148, 41, 169, 13
    start, count = 237, 18

    loop.move('roll', 'transform', (.6, 'none'), (1.4, f'translateY({-3 * row}px)'), (2.1, f'translateY({-3 * row}px)'), (2.9, f'translateY({-6 * row}px)'),
              (5.4, f'translateY({-6 * row}px)'), (6.3, f'translateY({-10 * row}px)'))
    loop.css += f'.roll{{transform:translateY({-10 * row}px)}}'
    ghosts = ''.join(box(x + 6, first + i * row, width - 12, row - 7, 5, 'none', c['soft'], 1.6, ' stroke-dasharray="3 5" stroke-opacity=".7"') for i in range(-1, count))
    built = ''.join(
        box(x + 6, first + i * row, width - 12, row - 7, 5, c['sheet'], c['ink'], 1.5) + s.bold.text(f'row {start + i}', 17, x + 18, first + 18.3 + i * row, c['ink'])
        for i in range(-1, count)
    )
    frame = (
        f'<clipPath id="all"><rect x="{x - 10}" y="6" width="{width + 20}" height="{height - 12}"/></clipPath>'
        f'<clipPath id="view"><rect x="{x}" y="{top}" width="{width}" height="{bottom - top}" rx="12"/></clipPath>'
        f'<g clip-path="url(#all)">{group(ghosts, "roll")}</g>' + box(x, top, width, bottom - top, 14, c['card'], c['ink'], 2.8)
        + f'<g clip-path="url(#view)">{group(built, "roll")}</g>' + box(x, top, width, bottom - top, 14, 'none', c['ink'], 2.8)
    )
    table = (
        box(430, 32, 110, 146, 12, c['card'], c['ink'], 2.4) + s.bold.text('Server', 16, 444, 58, c['ink']) + line('M431 71h108', c['line'], 1.5)
        + ''.join(line(f'M444 {90 + i * 15}h{58 - i % 3 * 9}', c['line'], 5) for i in range(6))
        + ''.join(box(520, 84 + i * 30, 14, 22, 3, color, c['ink'], 1.4) for i, color in enumerate((c['warn_soft'], c['mark'], c['ok_soft'])))
    )
    ask = box(0, 0, 100, 32, 8, c['card'], c['accent'], 2) + s.bold.text('after 247', 17, 50, 22, c['accent'], 'middle')
    loop.travel('ask', (342, 62), (3, 300, 62), (3.8, 368, 62))
    loop.show('asks', (3, 3.9), fade=.12, rest=0)
    page = ''.join(box(0, i * 11, 60, 9, 2.5, c['sheet'], c['ink'], 1.4) for i in range(4))
    loop.travel('page', (356, 116), (4.2, 372, 116), (5, 326, 116))
    loop.show('pages', (4.2, 5.05), fade=.12, rest=0)
    loop.show('w', (6.4, loop.seconds))
    words = (
        s.remark('a million', 102, 76, 34) + s.remark('in the table', 104, 106, 30)
        + group(s.remark('four on', 100, 150, 30, color='ok') + s.remark('the screen', 102, 178, 30, color='ok'), 'w')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A list is scrolled. Only the rows inside the window are built. Near the end of what it has, the app asks for the rows '
             'after the last one instead of a page number.')
    return s.done(height, label, group(frame + table + group(ask, 'ask', 'asks', at=(342, 62)) + group(page, 'page', 'pages', at=(356, 116)) + words, 'cast'))


def slow(c, faces):
    """One frame that takes too long, and the part of it nobody suspected."""
    s = Scene(c, faces, 11)
    loop, height, x, y, h = s.loop, 210, 26, 60, 40
    parts = (('build', 62, c['warn_soft']), ('parse JSON', 236, c['accent']), ('layout', 66, c['ok_soft']), ('paint', 62, c['mark']))
    budget = x + 62 + 66 + 62 + 24
    moved, shift = 5.8, -236

    lanes = (
        s.bold.text('one frame', 17, x, y - 14, c['ink']) + box(x, y, 508, h, 8, 'none', c['line'], 1.8, ' stroke-dasharray="4 6"')
        + box(x, y + 88, 508, h, 8, 'none', c['line'], 1.8, ' stroke-dasharray="4 6"') + s.bold.text('in the background', 17, 520, y + 114, c['soft'], 'end')
    )
    at, drawing = x, ''
    for i, (text, width, color) in enumerate(parts):
        ink = c['on_accent'] if color == c['accent'] else c['ink']
        body = box(0, 0, width - 4, h, 7, color, c['ink'], 2) + s.bold.text(text, 17, 80 if i == 1 else (width - 4) / 2, 26, ink, 'middle')
        if i == 1:
            spot = (x, y + 88)
            loop.travel(f'p{i}', spot, (0, at, y), (moved, at, y), (moved + .7, *spot))
        else:
            spot = (at + (shift if i > 1 else 0), y)
            if i > 1:
                loop.travel(f'p{i}', spot, (0, at, y), (moved + .5, at, y), (moved + 1.1, *spot))
        if i:
            loop.show(f'p{i}s', (2.6 + i * .3, loop.seconds), fade=.2)
        drawing += group(body, *([f'p{i}', f'p{i}s'] if i else []), at=spot)
        at += width
    limit = (
        line(f'M{budget} {y - 32}v{h + 42}', c['ink'], 2.6, ' stroke-dasharray="6 5"') + box(budget + 6, y - 40, 68, 28, 14, c['card'], c['ink'], 1.8)
        + s.bold.text('16 ms', 17, budget + 40, y - 20, c['ink'], 'middle')
    )
    loop.show('g', (.4, 2.6), rest=0)
    loop.show('w1', (4, moved), rest=0)
    loop.show('w2', (moved + 1.3, loop.seconds))
    words = (
        group(s.remark('"it must be this"', 152, 137, 30, color='soft') + line('M52 128c-6 -3 -8 -9 -7 -16m-7 6l7 -8l6 8', c['soft'], 2.4), 'g')
        + group(s.remark('it was this', 376, 137, 32) + line('M310 128c-12 -2 -18 -8 -20 -17m-6 8l6 -9l8 7', c['accent'], 2.6), 'w1')
        + group(s.remark('fits now', 340, 91, 33, color='ok'), 'w2')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A frame has 16 milliseconds. Everybody suspects the build step, but the measurement shows that parsing JSON takes most of it. '
             'Once parsing moves to the background, the frame fits.')
    return s.done(height, label, lanes + group(drawing + limit + words, 'cast'))


def hunt(c, faces):
    """Clues become a test that fails every time, and then a fix."""
    s = Scene(c, faces, 11)
    loop, height = s.loop, 210
    clues, cards = ('who has it', 'what changed', 'what the log says'), ''
    for i, text in enumerate(clues):
        y = 24 + i * 56
        loop.pop(f'c{i}', (90, y + 21), .4 + i * .5)
        cards += group(
            f'<g transform="rotate({(-2, 1.5, -1)[i]} 90 {y + 21})">' + box(18, y, 154, 42, 4, (c['warn_soft'], c['mark'], c['warn_soft'])[i], c['ink'], 1.8)
            + s.bold.text(text, 17, 95, y + 27, c['ink'], 'middle') + '</g>', f'c{i}')

    # A clock that only moves when the test says so.
    cx, cy = 256, 92
    loop.move('hand', 'transform', (2.4, 'rotate(-250deg)'), (3.6, 'none'), ease='ease-in-out')
    loop.css += f'.hand{{transform-origin:{cx}px {cy}px}}'
    hours = ''.join(line(f'M{cx} {cy - 38}v{5 if k % 3 else 8}', c['ink'], 2.4, f' transform="rotate({k * 30} {cx} {cy})"') for k in range(12))
    clock = (
        line(f'M180 {cy}h19m-7 -6l8 6l-8 6', c['ink'], 2.4) + dot(cx, cy, 44, c['card'], c['ink'], 2.6) + hours
        + line(f'M{cx} {cy}V{cy - 20}', c['ink'], 4) + group(line(f'M{cx} {cy}V{cy - 32}', c['accent'], 3), 'hand') + dot(cx, cy, 3.6, c['ink'])
        + s.bold.text('my clock', 17, cx, 159, c['ink'], 'middle')
    )

    test = (
        line(f'M310 {cy}h19m-7 -6l8 6l-8 6', c['ink'], 2.4) + box(340, 22, 200, 132, 12, c['card'], c['ink'], 2.4)
        + s.bold.text('test: past midnight', 17, 354, 48, c['ink']) + line('M341 62h198', c['line'], 1.5)
        + s.bold.text('before the fix', 17, 354, 94, c['ink']) + s.bold.text('after the fix', 17, 354, 134, c['ink'])
        + dot(514, 88, 13, c['sheet'], c['line'], 1.8) + dot(514, 128, 13, c['sheet'], c['line'], 1.8)
    )
    loop.pop('red', (514, 88), 3.9)
    loop.pop('green', (514, 128), 6.4)
    test += (
        group(dot(514, 88, 13, c['mark'], c['accent'], 2) + cross(c, 514, 88, 1), 'red')
        + group(dot(514, 128, 13, c['ok_soft'], c['ok'], 2) + tick(c, 514, 128, 1.05), 'green')
    )
    loop.show('w1', (4.1, 6.2), rest=0)
    loop.show('w2', (6.7, loop.seconds))
    words = (
        group(s.remark('it fails every time. good!', 388, 190, 30), 'w1') + group(s.remark("now it can't come back", 388, 190, 30, color='ok'), 'w2')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('Three clues lead to a test with its own clock. The test fails every time before the fix and passes after it, '
             'so the bug cannot come back unnoticed.')
    return s.done(height, label, group(cards + clock + test + words, 'cast'))


def secret(c, faces):
    """A leaked key is copied, so the lock is changed before anything is tidied."""
    s = Scene(c, faces, 12)
    loop, height = s.loop, 210

    def key(color, size=1.0):
        return (
            f'<g transform="scale({size:g})">' + dot(0, 0, 11, color, c['ink'], 2.2) + dot(-2, 0, 3.4, c['card'], c['ink'], 1.8)
            + line('M11 0h30m-5 0v10m-10 -10v8', c['ink'], 3.4) + '</g>'
        )

    commit = (
        line('M22 62h148', c['ink'], 2.6) + box(38, 24, 116, 76, 10, c['card'], c['ink'], 2.4)
        + s.bold.text('commit', 17, 96, 47, c['ink'], 'middle')
    )
    loop.show('erased', (3.6, loop.seconds), fade=.2)
    crossed = group(line('M34 104L158 20', c['accent'], 3.4), 'erased')

    # The bot that reads every new commit.
    bot = (
        line('M212 128v-12', c['ink'], 2.4) + dot(212, 112, 4.5, c['accent'], c['ink'], 1.8) + box(180, 128, 64, 46, 12, c['card'], c['ink'], 2.4)
        + dot(200, 146, 5, c['ink']) + dot(224, 146, 5, c['ink']) + line('M180 150h-7M244 150h7', c['ink'], 2.4)
        + s.bold.text('a bot', 17, 212, 194, c['ink'], 'middle')
    )
    for mood, start, end, mouth in (
        ('bored', 0, 2.1, 'M203 160h18'), ('happy', 2.1, 8.1, 'M202 158c5 6 15 6 20 0'), ('sad', 8.1, loop.seconds, 'M202 163c5 -6 15 -6 20 0'),
    ):
        loop.show(mood, (start, end), fade=.1, rest=mood == 'sad')
        bot += group(line(mouth, c['ink'], 2.4), mood)
    rest = (300, 150)
    loop.travel('copy', rest, (1.2, 78, 72), (2.2, *rest), (7.4, *rest), (8, 384, 92), (8.2, 372, 96), (8.8, *rest))
    loop.show('copys', (1.2, loop.seconds), fade=.1)

    lock = (
        line('M448 66v-16a26 26 0 0 1 52 0v16', c['ink'], 6) + box(424, 64, 100, 76, 12, c['card'], c['ink'], 2.6)
        + s.bold.text('API', 17, 474, 163, c['ink'], 'middle')
    )
    # Its keyhole changes color with the key it accepts.
    change = 5.4
    loop.show('k0', (0, change), fade=.15, rest=0)
    loop.show('k1', (change, loop.seconds), fade=.15)
    hole = 'M474 86a10 10 0 0 1 6 18l3 16h-18l3 -16a10 10 0 0 1 6 -18z'
    lock += group(shape(hole, c['accent'], c['ink'], 2), 'k0') + group(shape(hole, c['ok'], c['ink'], 2), 'k1')
    loop.pop('fresh', (474, 190), change + .3)
    fresh = group(key(c['ok']), at=(456, 188))
    loop.show('no', (8, loop.seconds), fade=.08)
    refused = group(cross(c, 352, 138, 1.7), 'no')

    loop.show('w1', (3.8, 5.3), rest=0)
    loop.show('w2', (5.7, 7.6), rest=0)
    loop.show('w3', (8.4, loop.seconds))
    words = (
        group(s.remark('deleted, but copied', 300, 60, 30, color='soft'), 'w1') + group(s.remark('so change the lock', 296, 60, 30), 'w2')
        + group(s.remark('the copy is useless', 296, 60, 30, color='ok'), 'w3')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('A key is committed and a bot copies it. Deleting the commit does not take the copy back. '
             'Changing the lock does, so the copied key is refused.')
    return s.done(height, label, group(
        commit + group(key(c['accent'], .95), at=(78, 72)) + crossed + bot + lock + group(fresh, 'fresh')
        + group(key(c['accent'], .95), 'copy', 'copys', at=rest) + refused + words, 'cast'))


def scope(c, faces):
    """Five slices do not fit before the launch, so two of them wait."""
    s = Scene(c, faces, 11)
    loop, height, x, y, width, h = s.loop, 210, 22, 58, 84, 52
    slices, flag, squeeze, cut = ('orders', 'pay', 'track', 'gifts', 'themes'), 304, 1.3, 4

    pole = (
        line(f'M{flag} 20v112', c['ink'], 3) + shape(f'M{flag} 21c12 -7 22 7 42 0v24c-20 7 -30 -7 -42 0z', c['accent'], c['ink'], 2.2)
        + s.bold.text('launch', 17, flag, 152, c['ink'], 'middle')
    )
    loop.show('later', (cut - .2, loop.seconds))
    later = group(box(346, 92, 196, 98, 8, c['sheet'], c['line'], 2, ' stroke-dasharray="5 6"') + s.bold.text('next', 17, 358, 114, c['soft']), 'later')

    # First everything is squeezed in, and it shows.
    tight = 'scaleX(.62)'
    loop.move('all', 'transform', (squeeze, 'none'), (squeeze + .5, tight), (squeeze + .8, f'{tight} rotate(-1.2deg)'), (squeeze + 1, f'{tight} rotate(1.2deg)'),
              (squeeze + 1.2, f'{tight} rotate(-1deg)'), (squeeze + 1.4, tight), (cut - .6, tight), (cut - .2, 'none'))
    loop.css += f'.all{{transform-origin:{x}px {y + h / 2}px}}'
    blocks = ''
    for i, text in enumerate(slices):
        start = (x + i * (width + 5), y)
        body = box(0, 0, width, h, 8, c['card'], c['ink'], 2.2) + s.bold.text(text, 18, width / 2, 32, c['ink'], 'middle')
        spot = start
        if i > 2:
            spot, wait = (357 + (i - 3) * (width + 6), 126), .1 * (i - 3)
            loop.travel(f'b{i}', spot, (0, *start), (cut + wait, *start), (cut + .7 + wait, *spot))
            body = group(body, f'b{i}')
        else:
            loop.pop(f't{i}', (width - 6, 3), cut + 1.2 + i * .5)
            body += group(dot(width - 6, 3, 12, c['ok_soft'], c['ok'], 2) + tick(c, width - 6, 3, .95), f't{i}')
        # The last slice goes first, so that no tick hides under its neighbor.
        blocks = group(body, at=spot) + blocks
    loop.show('w1', (squeeze + .6, cut - .4), rest=0)
    loop.show('w2', (cut + 2.8, loop.seconds))
    words = (
        group(s.remark('everything, half done', 142, 164, 30, color='soft'), 'w1') + group(s.remark('less, and finished', 142, 164, 32), 'w2')
    )
    loop.show('cast', (.05, loop.seconds - .35), fade=.3)
    label = ('Five pieces of work do not fit before the launch. Squeezed in, they are all half done. '
             'Instead three are finished in time and two wait for the next release.')
    return s.done(height, label, group(later + pole + group(blocks, 'all') + words, 'cast'))
