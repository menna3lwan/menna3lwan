"""Before and after: what each upstream pull request changes."""

from cases import Scene
from ink import box, group, line

HEIGHT = 196


class Pair(Scene):
    """The bug on the left, the same moment with the fix on the right."""

    def frame(self, left, right):
        c = self.c
        return (
            line('M280 22V174', c['line'], 2, ' stroke-dasharray="2 8"')
            + self.remark('before', 24, 38, 28, 'start') + self.remark('after', 304, 38, 28, 'start', colour='ok')
            + left + group(right, at=(280, 0))
        )


def storage(c, faces):
    """A locked file is read as empty, so the next write replaces it."""
    s = Pair(c, faces, 9)
    loop = s.loop
    rows = ('token', 'user id', 'pin', 'theme')

    def file(side):
        fixed = side == 'b'
        paper = (
            f'<path fill="{c["card"]}" stroke="{c["ink"]}" stroke-width="2.2" stroke-linejoin="round" '
            'd="M128 26h90l22 22v126h-112z"/>' + line('M218 26v22h22', c['ink'], 2.2)
        )
        saved = ''.join(
            f'<circle cx="142" cy="{66 + i * 24}" r="4" fill="{c["ok"]}"/>' + s.bold.text(name, 14, 154, 71 + i * 24, c['ink'])
            for i, name in enumerate(rows)
        )
        # The padlock another process holds on the file.
        loop.pop(f'lk{side}', (240, 66), 1)
        loop.show(f'lock{side}', (1, 6), fade=.1, rest=0)
        lock = group(
            line('M232 62v-9a8 8 0 0 1 16 0v9', c['ink'], 3) + box(225, 61, 30, 23, 5, c['warn_soft'], c['ink'], 2.2)
            + line('M240 70v5', c['ink'], 3), f'lk{side}', f'lock{side}')
        if fixed:
            loop.travel('wb', (22, 92), (2.9, 22, 92), (3.6, 74, 92), (3.75, 62, 92), (4.4, 22, 92))
            body = saved
        else:
            loop.travel('wa', (22, 92), (2.9, 22, 92), (3.6, 76, 92), (4.4, 76, 92), (5, 22, 92))
            loop.show('gone', (0, 3.6), fade=.2, rest=0)
            loop.show('left', (3.7, loop.seconds))
            body = group(saved, 'gone') + group(
                f'<circle cx="142" cy="66" r="4" fill="{c["accent"]}"/>' + s.bold.text('theme', 14, 154, 71, c['ink'])
                + line('M142 90h70M142 114h70M142 138h70', c['line'], 2, ' stroke-dasharray="2 7"'), 'left')
        write = group(
            box(0, 0, 62, 30, 7, c['card'], c['accent'], 2) + s.bold.text('write', 14, 31, 20, c['ink'], 'middle'), f'w{side}', at=(22, 92))
        if fixed:
            loop.show('kept', (3.8, loop.seconds))
            words = group(s.remark('nothing lost', 70, 160, 25, colour='ok'), 'kept')
        else:
            loop.show('lost', (4.2, loop.seconds))
            words = group(s.remark('all gone', 62, 160, 26), 'lost')
        loop.show(f'q{side}', (1.6, 3.4), rest=0)
        words += group(s.remark('is it empty?' if not fixed else 'just locked', 68, 78, 23, colour='soft'), f'q{side}')
        return paper + body + lock + words + write

    label = ('Before: a locked storage file looks empty, so one write erases every saved value. '
             'After: the write stops and the saved values stay.')
    return s.done(HEIGHT, label, s.frame(file('a'), file('b')))


def grid(c, faces, arabic):
    """The direction changes, but the cells are never told."""
    s = Pair(c, faces, 7)
    loop = s.loop
    x, y, width, row, columns = 24, 56, 226, 31, 2
    cell = width / columns
    loop.show('ltr', (0, 1.7), rest=0)
    loop.show('rtl', (1.7, loop.seconds))

    def values(mirrored):
        """In every cell a value at the start and a dropdown arrow at the end."""
        drawing = ''
        for r, lengths in enumerate(((54, 38), (40, 48), (62, 30))):
            for k, length in enumerate(lengths):
                middle, start = y + row * (r + 1) + row / 2, x + cell * k + 12
                drawing += line(f'M{start:g} {middle:g}h{length}', c['soft'], 5)
                drawing += line(f'M{start + cell - 32:g} {middle - 2.5:g}l4 5l4 -5', c['accent'], 2.2)
        return f'<g transform="translate({2 * x + width} 0) scale(-1 1)">{drawing}</g>' if mirrored else drawing

    def table(told):
        ltr = s.bold.text('Item', 15, x + 12, y + 21, c['card']) + s.bold.text('Unit', 15, x + cell + 12, y + 21, c['card'])
        rtl = (
            arabic.text('الصنف', 15, x + width - 12, y + 21, c['card'], 'end')
            + arabic.text('الوحدة', 15, x + cell - 12, y + 21, c['card'], 'end')
        )
        cells = group(values(False), 'ltr') + group(values(True), 'rtl') if told else values(False)
        rules = ''.join(f'M{x} {y + row * r}h{width}' for r in (2, 3)) + f'M{x + cell:g} {y + row}v{row * 3}'
        remark = s.remark('cells included' if told else 'the cells missed it', x + width, 38, 24, 'end', colour='soft')
        return (
            box(x, y, width, row * 4, 7, c['card'], c['ink'], 2.2)
            + f'<path fill="{c["ink"]}" d="M{x} {y + row}v-24a7 7 0 0 1 7 -7h{width - 14}a7 7 0 0 1 7 7v24z"/>'
            + line(rules, c['line'], 1.4) + group(ltr, 'ltr') + group(rtl, 'rtl') + cells + group(remark, 'rtl')
        )

    label = ('Before: the grid switches from English to Arabic, but its cells keep their old look. '
             'After: the cells turn around with it.')
    return s.done(HEIGHT, label, s.frame(table(False), table(True)))


def zoom(c, faces):
    """The gap beside the page grows with the zoom, until it is clamped."""
    s = Pair(c, faces, 7)
    loop = s.loop

    def window(side):
        fixed = side == 'b'
        x, y, w, h = 24, 56, 226, 122
        page = (
            box(82, 66, 110, 150, 3, c['card'], c['ink'], 1.6)
            + line('M96 88c10 -12 18 8 28 -2s16 -6 22 2 14 4 24 -4M96 108c14 -8 20 6 32 -2s18 -2 26 2M96 128c8 -8 22 8 36 -4s20 4 34 0', c['accent'], 2)
        )
        end = 'translate(0,0) scale(1.7)' if fixed else 'translate(88px,0) scale(1.7)'
        loop.move(f'z{side}', 'transform', (1, 'translate(0,0) scale(1)'), (3, end), (6, end), (6.8, 'translate(0,0) scale(1)'))
        loop.css += f'.z{side}{{transform-origin:137px 56px;transform:{end}}}'
        loop.show(f't{side}', (2.9, 6.1))
        words = group(s.remark('where did it go?' if not fixed else 'stays centered', x + w, 38, 25, 'end', colour='soft'), f't{side}')
        clip = f'<clipPath id="w{side}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></clipPath>'
        gap = ''
        if not fixed:
            gap = group(line('M34 118h84m-76 -7l-8 7l8 7m68 -14l8 7l-8 7', c['accent'], 2.4), 'ta')
        return (
            clip + box(x, y, w, h, 8, c['mark'], None) + f'<g clip-path="url(#w{side})">{group(page, f"z{side}")}</g>' + gap
            + box(x, y, w, h, 8, 'none', c['ink'], 2.4) + words
        )

    label = 'Before: zooming in pushes the page away from its edge. After: the page stays centered at any zoom.'
    return s.done(HEIGHT, label, s.frame(window('a'), window('b')))
