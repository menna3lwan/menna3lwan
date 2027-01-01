"""The project photos: app screens in a taped print, one still and one moving."""

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from ink import FONTS, OUT, REPOS

K = 2  # drawn at twice the final size, then reduced
SIZE = (560, 540)
WINDOW = (464, 378)
LOOPS = 8  # then the photo rests

GREEN, GREEN_SOFT = '#14744a', '#e6f5ec'


def face(file, size, weight=None):
    font = ImageFont.truetype(str(FONTS / file), round(size))
    if weight:
        font.set_variation_by_axes([weight])
    return font


def scaled(image, factor):
    return image.resize((round(image.width * factor), round(image.height * factor)), Image.LANCZOS)


def steps(count):
    """Positions between 0 and 1, fast at first and then settling."""
    return [1 - (1 - i / (count + 1)) ** 2.6 for i in range(1, count + 1)]


def blank():
    return Image.new('RGBA', (WINDOW[0] * K, WINDOW[1] * K))


def rounded(size, radius):
    mask = Image.new('L', size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    return mask


# ---------------------------------------------------------------- the print


class Print:
    """A white-framed photo with a caption, held by a strip of tape."""

    EDGE, FOOT = 18 * K, 74 * K

    def __init__(self, caption, tilt, stamped=None):
        self.tilt = tilt
        self.stamp = stamped and stamp(stamped)
        w, h = WINDOW[0] * K, WINDOW[1] * K
        self.paper = Image.new('RGBA', (w + 2 * self.EDGE, h + self.EDGE + self.FOOT), '#ffffff')
        draw = ImageDraw.Draw(self.paper)
        draw.rectangle([0, 0, self.paper.width - 1, self.paper.height - 1], outline='#d8ccc5', width=2 * K)
        draw.text((self.paper.width / 2, self.paper.height - self.FOOT / 2 - K), caption, '#101010',
                  face('pen.ttf', 52 * K), anchor='mm')
        self.backdrop = Image.new('RGBA', (w, h))
        draw = ImageDraw.Draw(self.backdrop)
        for y in range(h):
            t = y / h
            draw.line([(0, y), (w, y)], tuple(round(a + (b - a) * t) for a, b in zip((253, 238, 231), (246, 196, 177))))

        self.spot = ((SIZE[0] * K - self.paper.width) // 2, (SIZE[1] * K - self.paper.height) // 2 + 8 * K)
        shadow = Image.new('L', (SIZE[0] * K, SIZE[1] * K))
        x, y = self.spot
        shadow.paste(70, (x, y + 8 * K, x + self.paper.width, y + self.paper.height + 8 * K))
        self.table = Image.new('RGBA', shadow.size)
        self.table.putalpha(shadow.filter(ImageFilter.GaussianBlur(9 * K)))
        self.tape = Image.new('RGBA', (150 * K, 36 * K), (246, 178, 156, 232)).rotate(4 - tilt, Image.BICUBIC, expand=True)

    def frame(self, app):
        window = self.backdrop.copy()
        window.alpha_composite(app)
        canvas = self.table.copy()
        canvas.alpha_composite(self.paper, self.spot)
        canvas.paste(window, (self.spot[0] + self.EDGE, self.spot[1] + self.EDGE))
        canvas = canvas.rotate(self.tilt, Image.BICUBIC)
        canvas.alpha_composite(self.tape, ((canvas.width - self.tape.width) // 2, 6 * K))
        if self.stamp:
            canvas.alpha_composite(self.stamp, (4 * K, canvas.height - self.stamp.height - 62 * K))
        return canvas.resize(SIZE, Image.LANCZOS)


def stamp(words):
    """Words from a rubber stamp, in a double frame."""
    font, track = face('atkinson.ttf', 21 * K, 700), 3 * K
    width = round(sum(font.getlength(letter) + track for letter in words)) + 42 * K
    image = Image.new('RGBA', (width, 52 * K))
    draw = ImageDraw.Draw(image)
    for inset, radius, weight, fill in ((0, 10, 3.6, (255, 255, 255, 217)), (7.5, 5, 1.5, None)):
        draw.rounded_rectangle((inset * K, inset * K, image.width - 1 - inset * K, image.height - 1 - inset * K), radius * K,
                               fill=fill, outline='#e04010', width=round(weight * K))
    x = 22.5 * K
    for letter in words:
        draw.text((x, image.height / 2 + K), letter, '#c4360b', font, anchor='lm')
        x += font.getlength(letter) + track
    return image.rotate(5.7, Image.BICUBIC, expand=True)


def develop(name, caption, tilt, scenes, stamped=None):
    """Saves the first scene as the still, and all of them as the moving photo."""
    paper = Print(caption, tilt, stamped)
    frames = [paper.frame(app) for app, _ in scenes]
    still, moving = OUT / f'work-{name}.webp', OUT / f'work-{name}-moving.webp'
    frames[0].save(still, quality=88, method=6)
    frames[0].save(moving, save_all=True, append_images=frames[1:], duration=[ms for _, ms in scenes],
                   loop=LOOPS, quality=84, method=6, minimize_size=True)
    print(f'{moving.name}: {len(frames)} frames, {moving.stat().st_size / 1024:.0f} KB')


# ------------------------------------------------------------- app screens


SIMULATOR = (164, 234, 993, 2034)  # the screen inside a simulator capture


class Phones:
    """Two phones: one waits behind while the other is being used."""

    WIDTH, BEZEL, RADIUS = 224 * K, 6 * K, 30 * K

    def __init__(self, behind, crop=None):
        self.crop = crop
        self.layer = blank()
        self.place(self.layer, self.body(self.screen(behind)), (12, 42), -5)

    def screen(self, file, scroll=0):
        """A capture at the width of the phone, optionally scrolled down."""
        image = Image.open(REPOS / file).convert('RGB')
        if self.crop:
            image = image.crop(self.crop)
            # A simulator capture has the device's black corners in it.
            for x in (0, image.width - 1):
                ImageDraw.floodfill(image, (x, 0), image.getpixel((image.width // 2, 150)), thresh=600)
        image = image.resize((self.WIDTH, round(self.WIDTH * image.height / image.width)), Image.LANCZOS)
        if scroll:
            # The status bar and the title stay where they are.
            bar = round(self.WIDTH * .26)
            view = image.crop((0, scroll * K, image.width, image.height + scroll * K))
            view.paste(image.crop((0, 0, image.width, bar)), (0, 0))
            return view
        return image

    def body(self, screen):
        # Only the top of the phone shows, so one height fits every screen.
        body = Image.new('RGBA', (self.WIDTH + 2 * self.BEZEL, 520 * K))
        ImageDraw.Draw(body).rounded_rectangle(
            (0, 0, body.width - 1, body.height + self.RADIUS), self.RADIUS + self.BEZEL, fill='#101010')
        mask = rounded((screen.width, screen.height + self.RADIUS), self.RADIUS).crop((0, 0, *screen.size))
        body.paste(screen, (self.BEZEL, self.BEZEL), mask)
        return body

    def place(self, layer, body, at, tilt):
        body = body.rotate(tilt, Image.BICUBIC, expand=True)
        shade = Image.new('RGBA', body.size, (60, 20, 5, 0))
        shade.putalpha(body.getchannel('A').point(lambda a: a // 4))
        layer.alpha_composite(shade.filter(ImageFilter.GaussianBlur(7 * K)), (at[0] * K, (at[1] + 6) * K))
        layer.alpha_composite(body, (at[0] * K, at[1] * K))

    def show(self, screen):
        layer = self.layer.copy()
        self.place(layer, self.body(screen), (200, 24), 4)
        return layer

    def tour(self, *screens, first=1900, hold=1900, step=45, count=5):
        """Pushes from screen to screen and back to the first one."""
        scenes = []
        for screen, coming in zip(screens, screens[1:] + screens[:1]):
            scenes.append((self.show(screen), hold if scenes else first))
            for t in steps(count):
                view = screen.copy()
                view.paste(screen, (round(-.3 * t * screen.width), 0))
                view.paste(coming, (round((1 - t) * screen.width), 0))
                scenes.append((self.show(view), step))
        return scenes


def flower():
    shots = 'flower-app/assets/screenshots/'
    phones = Phones(shots + '11_home.png')
    return phones.tour(*(phones.screen(shots + f) for f in (
        '18_product_details.png', '19_cart.png', '21_order_placed_success.png', '23_track_order_live_map.png')), first=1400)


def tracking():
    shots = 'tracking_app/assets/screenshots/'
    phones = Phones(shots + '18_order_details_out_for_delivery.png')
    return phones.tour(*(phones.screen(shots + f) for f in (
        '17_navigation_to_customer.png', '21_delivery_completed.png', '12_home_incoming_orders.png', '15_navigation_to_pickup.png')), first=2600)


def exams():
    shots = 'exam_app/screenshots/'
    phones = Phones(shots + '08-explore.png', SIMULATOR)
    return phones.tour(
        phones.screen(shots + '12-exam-session.png'), phones.screen(shots + '14-answers-review.png'),
        phones.screen(shots + '10-subject-exams.png'), first=3200)


# --------------------------------------------------------- portfolio previews


def preview(file):
    return Image.open(REPOS / 'portfolio/assets/images' / file).convert('RGBA')


def xper():
    """An invoice keeps going offline, and its queue empties on reconnection."""
    image = scaled(preview('xper.webp'), 2)
    bold = face('atkinson.ttf', 30, 700)

    # The queue is a card of its own. The window behind it is completed.
    card = image.crop((722, 920, 1432, 1412))
    card.putalpha(rounded(card.size, 48))
    window = image.crop((0, 0, 1440, 1152))
    draw = ImageDraw.Draw(window)
    draw.rectangle((640, 892, 1424, 1128), fill='#ffffff')
    window.paste(window.crop((60, 1120, 660, 1152)), (640, 1120))
    window.paste(window.crop((0, 880, 200, 1152)).transpose(Image.FLIP_LEFT_RIGHT), (1240, 880))

    online = window.copy()
    draw = ImageDraw.Draw(online)
    draw.rectangle((1070, 150, 1400, 214), fill='#ffffff')
    draw.rounded_rectangle((1212, 154, 1388, 210), 28, fill=GREEN_SOFT)
    draw.ellipse((1232, 175, 1246, 189), fill=GREEN)
    draw.text((1262, 182), 'Online', GREEN, bold, anchor='lm')

    def queue(synced):
        state = card.copy()
        pen = ImageDraw.Draw(state)
        for row in range(synced):
            y = 169 + row * 94
            pen.rectangle((530, y - 22, 655, y + 22), fill='#f4f8f9')
            pen.ellipse((61, y - 9, 79, y + 9), fill=GREEN)
            pen.text((648, y), 'Synced', GREEN, bold, anchor='rm')
        return state

    behind = {state: scaled(view, .55 * K / 2) for state, view in (('off', window), ('on', online))}

    def scene(network, synced=0, lift=1.0):
        layer = blank()
        layer.alpha_composite(behind[network], (34 * K, 22 * K))
        if lift > 0:
            small = scaled(queue(synced), .68 * K / 2)
            shade = Image.new('RGBA', (small.width + 40 * K, small.height + 40 * K))
            shade.paste((60, 20, 5, 90), (20 * K, 24 * K, 20 * K + small.width, 24 * K + small.height))
            x, y = 206 * K, round((WINDOW[1] - 182 * lift) * K)
            shade = shade.filter(ImageFilter.GaussianBlur(9 * K))
            layer.alpha_composite(shade.crop((0, 0, shade.width, min(shade.height, layer.height - y + 20 * K))), (x - 20 * K, y - 20 * K))
            layer.alpha_composite(small.crop((0, 0, small.width, min(small.height, layer.height - y))), (x, y))
        return layer

    rise = steps(5)
    return [
        (scene('off'), 2000), (scene('on'), 700), (scene('on', 1), 450), (scene('on', 2), 450), (scene('on', 3), 1500),
        *((scene('on', 3, 1 - t), 45) for t in rise), (scene('on', lift=0), 1300), (scene('off', lift=0), 500),
        *((scene('off', 0, t), 45) for t in rise),
    ]


def hen():
    """A doctor accepts a booking."""
    image = preview('hen.webp')
    arabic, small = face('plex-700.ttf', 32), face('plex-700.ttf', 26)
    double = scaled(image, 2)

    def booked(pressed=False, done=False):
        view = double.copy()
        draw = ImageDraw.Draw(view)
        if pressed:
            draw.rounded_rectangle((318, 740, 568, 824), 22, fill='#3f6b51')
            draw.text((443, 780), 'قبول', '#ffffff', arabic, anchor='mm', direction='rtl')
        if done:
            draw.rectangle((44, 640, 204, 700), fill='#ffffff')
            draw.rounded_rectangle((50, 648, 196, 694), 23, fill=GREEN_SOFT)
            draw.text((123, 670), 'مؤكد', GREEN, small, anchor='mm', direction='rtl')
            draw.rectangle((40, 732, 580, 832), fill='#ffffff')
            draw.rounded_rectangle((48, 740, 568, 824), 22, fill=GREEN_SOFT)
            draw.text((330, 780), 'تم قبول الموعد', GREEN, arabic, anchor='mm', direction='rtl')
            draw.line((188, 782, 200, 794, 222, 768), fill=GREEN, width=6, joint='curve')
        return view

    def scene(view, finger=None):
        view = scaled(view, .62 * K / 2)
        layer = blank()
        layer.paste(view, ((layer.width - view.width) // 2, 22 * K))
        if finger:
            touch = blank()
            r = finger * K
            x, y = (layer.width - view.width) // 2 + round(236 * .62 * K), round((22 + 392 * .62) * K)
            ImageDraw.Draw(touch).ellipse((x - r, y - r, x + r, y + r), fill=(16, 16, 16, 90))
            layer.alpha_composite(touch)
        return layer

    waiting, pressed, done = booked(), booked(pressed=True), booked(done=True)
    return [
        (scene(waiting), 1900), (scene(waiting, 20), 90), (scene(waiting, 15), 90), (scene(pressed, 12), 260),
        (scene(pressed), 120), (scene(done), 2600),
    ]


def mentorx():
    """A code is scanned, and the lesson's progress moves on."""
    double = scaled(preview('mentorx.webp'), 2)
    purple, track = '#3d2bb0', '#e8e7ec'

    def screen(progress=1.0, scan=None, present=True):
        view = double.copy()
        draw = ImageDraw.Draw(view)
        if progress < 1:
            draw.rectangle((655, 686, 1066, 712), fill='#ffffff')
            draw.rounded_rectangle((662, 690, 1358, 706), 8, fill=track)
            draw.rounded_rectangle((662, 690, 662 + round(404 * progress), 706), 8, fill=purple)
        if not present:
            draw.rectangle((46, 1032, 572, 1120), fill='#ffffff')
        if scan is not None:
            y = 770 + round(236 * scan)
            glow = Image.new('RGBA', view.size)
            pen = ImageDraw.Draw(glow)
            pen.rectangle((56, max(762, y - 46), 308, y), fill=(224, 64, 16, 40))
            pen.rounded_rectangle((44, y - 4, 320, y + 4), 4, fill='#e04010')
            view.alpha_composite(glow)
        return view

    def scene(view):
        view = scaled(view, .62 * K / 2)
        layer = blank()
        layer.paste(view, ((layer.width - view.width) // 2, 22 * K))
        return layer

    return [
        (scene(screen()), 2200),
        *((scene(screen(.12 + .88 * t, present=False)), 50) for t in (0, *steps(7))),
        (scene(screen(present=False)), 500),
        *((scene(screen(scan=i / 9, present=False)), 70) for i in range(10)),
        *((scene(screen(scan=1 - i / 9, present=False)), 70) for i in range(1, 10)),
        (scene(screen(present=False)), 160),
    ]


def joby():
    """The website on a computer and on a phone, in English and in Arabic."""
    def shot(device, language, width):
        image = preview(f'joby-{device}-{language}.webp')
        return image.resize((width * K, round(width * K * image.height / image.width)), Image.LANCZOS)

    def place(layer, screen, at, tilt, edge, radius, color, bar=0):
        """A screen in its frame, with a shadow."""
        body = Image.new('RGBA', (screen.width + 2 * edge * K, screen.height + (bar + 2 * edge) * K))
        ImageDraw.Draw(body).rounded_rectangle((0, 0, body.width - 1, body.height - 1), radius * K, fill=color)
        inside = Image.new('RGBA', (screen.width, screen.height + bar * K), '#f5f5f5')
        inside.paste(screen, (0, bar * K))
        for i, light in enumerate(('#ef6b5e', '#f2bd4b', '#5cc269') if bar else ()):
            x, y, r = (13 + i * 11) * K, bar * K / 2, 3.2 * K
            ImageDraw.Draw(inside).ellipse((x - r, y - r, x + r, y + r), fill=light)
        body.paste(inside, (edge * K, edge * K), rounded(inside.size, (radius - edge) * K))
        body = body.rotate(tilt, Image.BICUBIC, expand=True)
        shade = Image.new('RGBA', (body.width + 48 * K, body.height + 48 * K))
        shade.paste((60, 20, 5, 61), (24 * K, 24 * K), body)
        x, y = at[0] * K, at[1] * K
        shade = shade.filter(ImageFilter.GaussianBlur(10 * K))
        for image, left, top in ((shade, x - 24 * K, y - 15 * K), (body, x, y)):
            layer.alpha_composite(image.crop((max(0, -left), max(0, -top), image.width, image.height)), (max(0, left), max(0, top)))

    def scene(computer, phone):
        layer = blank()
        place(layer, computer, (12, 40), 2, 2, 9, '#17243a', bar=17)
        place(layer, phone, (303, 112), -4, 4, 14, '#151515')
        return layer

    def push(old, new, t):
        view = old.copy()
        view.paste(old, (round(-.3 * t * old.width), 0))
        view.paste(new, (round((1 - t) * old.width), 0))
        return view

    english, arabic = ([shot('web', language, 396), shot('phone', language, 132)] for language in ('en', 'ar'))
    scenes = []
    for now, later, hold in ((english, arabic, 2600), (arabic, english, 2200)):
        scenes.append((scene(*now), hold))
        scenes += [(scene(*(push(a, b, t) for a, b in zip(now, later))), 45) for t in steps(6)]
    return scenes


def main():
    develop('joby', 'JOBY', 1.6, joby(), 'COLLAB NO. 1')
    develop('xper', 'XPER ERP', 2, xper())
    develop('hen', 'Hen Lehen', -1.6, hen())
    develop('flower', 'Flower App', 1.4, flower())
    develop('tracking', 'Tracking App', -1.8, tracking())
    develop('mentorx', 'MentorX', 1.6, mentorx())
    develop('exams', 'Online Exams', -1.4, exams())
