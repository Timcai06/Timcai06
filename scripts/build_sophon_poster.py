"""Build editorial Sophon panels from the existing screenshot gallery."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from visual_frame import frame as image_frame
from visual_style import WIDTH, DISPLAY_SIZE, CAPTION_SIZE, HERO_RADIUS, DETAIL_RADIUS, palette

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'assets/showcase'
GALLERY = BASE / 'sophon-2026-11'
CONSOLE_GALLERY = BASE / 'sophon-console-2026-12'
FONTS = BASE / 'fonts'
DARK, PAPER, MUTED, GREEN = '#0a0c0b', '#e8e4d8', '#aaa9a4', '#d1d0c8'
FRAME, CORNER = '#59636f', '#a7b3c0'


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


def text(canvas, xy, value, size=22, color=None, face='DMMono-Regular.ttf'):
    ImageDraw.Draw(canvas).text(xy, value, font=font(face, size), fill=color or PAPER)


def picture(canvas, name, box):
    source = Image.open(GALLERY / f'{name}.jpg')
    canvas.paste(ImageOps.fit(source, box[2:], method=Image.Resampling.LANCZOS), box[:2])
    x, y, width, height = box
    style = {
        'home-hero': (HERO_RADIUS, 0),
        'home-contact': (DETAIL_RADIUS, 18),
        'home-valley': (DETAIL_RADIUS, 24),
        'rsi-hero': (HERO_RADIUS, 0),
        'rsi-state': (DETAIL_RADIUS, 24),
        'rsi-transition': (DETAIL_RADIUS, 20),
        'rsi-explanation': (DETAIL_RADIUS, 0),
    }[name]
    frame(canvas, (x, y, width, height), *style)


def frame(canvas, box, radius=14, cut=0):
    return image_frame(canvas, box, radius, cut, color=FRAME)


def label(canvas, y, number, title, light=False):
    text(canvas, (80, y), number, color='#58564f' if light else GREEN)
    text(canvas, (145, y), title, color=DARK if light else PAPER)


def build(light=False):
    global PAPER, MUTED, GREEN, FRAME, CORNER
    colors = palette(light)
    PAPER, MUTED, GREEN = colors['ink'], colors['muted'], colors['ink']
    FRAME, CORNER = colors['frame'], colors['muted']
    home = Image.new('RGBA', (WIDTH, 1500), (0, 0, 0, 0))
    draw = ImageDraw.Draw(home)
    text(home, (80, 35), 'TIM CAI / SELECTED WORK', CAPTION_SIZE, MUTED)
    right = 'WEB EXPERIENCE'
    text(home, (1720-font('DMMono-Regular.ttf', CAPTION_SIZE).getlength(right), 35), right, CAPTION_SIZE, MUTED)
    draw.line((80, 86, 1720, 86), fill=colors['rail'], width=2)
    text(home, (75, 110), 'SOPHON', DISPLAY_SIZE, face='BigShoulders-Bold.ttf')
    text(home, (780, 132), 'AI', 150, GREEN, 'CrimsonPro-Italic.ttf')
    text(home, (1234, 175), 'DESIGN + DEVELOPMENT', 24, MUTED)
    text(home, (1234, 220), 'HOME / RSI / MEMORY', 24, MUTED)
    picture(home, 'home-hero', (80, 398, 1640, 619))
    picture(home, 'home-contact', (80, 1099, 530, 200))
    picture(home, 'home-valley', (650, 1040, 1070, 403))
    text(home, (80, 1330), 'HOME / CONTACT', 18, MUTED)

    rsi = Image.new('RGBA', (WIDTH, 1860), (0, 0, 0, 0))
    picture(rsi, 'rsi-hero', (80, 95, 1640, 618))
    picture(rsi, 'rsi-state', (80, 741, 1040, 392))
    picture(rsi, 'rsi-transition', (1150, 741, 570, 215))
    text(rsi, (1150, 984), 'TRANSITION / STILL', 19, MUTED)
    text(rsi, (1150, 1018), 'CONTINUOUS-TIME STATE', 19, MUTED)
    picture(rsi, 'rsi-explanation', (80, 1170, 1640, 601))
    text(rsi, (80, 1801), 'WHAT REMAINS AFTER AN INTERACTION?', 19, MUTED)

    memory = Image.new('RGBA', (WIDTH, 1000), (0, 0, 0, 0))
    text(memory, (80, 98), 'What remains.', 110, PAPER, 'CrimsonPro-Italic.ttf')
    source = Image.open(BASE / 'sophon.jpg')
    height = round(source.height * 1640 / source.width)
    memory.paste(source.resize((1640, height), Image.Resampling.LANCZOS), (80, 250))
    frame(memory, (80, 250, 1640, height), radius=12)
    text(memory, (80, 964), 'TIMCAI06 / SOPHON AI', 16, MUTED)

    # Trim the former chapter-label strips; README supplies native headings.
    rsi = rsi.crop((0, 80, WIDTH, 1790))
    memory = memory.crop((0, 85, WIDTH, 1000))
    panels = {'home': home, 'rsi': rsi, 'memory': memory}
    for name, canvas in panels.items():
        suffix = '-light' if light else ''
        canvas.save(BASE / f'sophon-poster-{name}{suffix}.png', optimize=True)
    return panels


def console_picture(canvas, name, box, light=False, radius=DETAIL_RADIUS, cut=0):
    suffix = 'light' if light else 'dark'
    source = Image.open(CONSOLE_GALLERY / f'{name}-{suffix}.jpg')
    canvas.paste(ImageOps.fit(source, box[2:], method=Image.Resampling.LANCZOS), box[:2])
    frame(canvas, box, radius=radius, cut=cut)


def build_console(light=False):
    global PAPER, MUTED, GREEN, FRAME, CORNER
    colors = palette(light)
    PAPER, MUTED, GREEN = colors['ink'], colors['muted'], colors['ink']
    FRAME, CORNER = colors['frame'], colors['muted']

    console = Image.new('RGBA', (WIDTH, 2368), (0, 0, 0, 0))
    draw = ImageDraw.Draw(console)

    # Top metadata strip
    text(console, (80, 18), 'SOPHON / MEMORY CONSOLE', 20, MUTED)
    mode_tag = 'ADAPTIVE DARK & LIGHT · ENGLISH UI'
    text(console, (1720 - font('DMMono-Regular.ttf', 20).getlength(mode_tag), 18), mode_tag, 20, MUTED)
    draw.line((80, 56, 1720, 56), fill=colors['rail'], width=2)

    # Row 1: Full-width split-screen Login + WebGL2 Bayer PixelDitherField (16:10 native)
    console_picture(console, 'console-login', (80, 84, 1640, 1025), light=light, radius=HERO_RADIUS, cut=0)

    # Row 2: Asymmetric Knowledge Graph (1000x625) + Memories Bitemporal Slicer (610x381) + index block
    console_picture(console, 'console-graph', (80, 1139, 1000, 625), light=light, radius=DETAIL_RADIUS, cut=24)
    console_picture(console, 'console-memories', (1110, 1139, 610, 381), light=light, radius=DETAIL_RADIUS, cut=20)

    draw.line((1110, 1546, 1720, 1546), fill=colors['rail'], width=2)
    specs = [
        ('01  LOGIN', 'WEBGL2 BAYER DITHER'),
        ('02  GRAPH', 'USER & TAG TOPOLOGY'),
        ('03  MEMORIES', 'BITEMPORAL AS_OF SLICER'),
        ('04  TELEMETRY', 'SVG METRICS & LEDGER'),
    ]
    mono18 = font('DMMono-Regular.ttf', 18)
    for idx, (left_lbl, right_lbl) in enumerate(specs):
        y = 1568 + idx * 48
        text(console, (1110, y), left_lbl, 18, PAPER)
        text(console, (1720 - mono18.getlength(right_lbl), y), right_lbl, 18, MUTED)

    # Row 3: Symmetric Overview Telemetry (805x503) + Requests Evidence Ledger (805x503)
    console_picture(console, 'console-overview', (80, 1794, 805, 503), light=light, radius=DETAIL_RADIUS, cut=0)
    console_picture(console, 'console-requests', (915, 1794, 805, 503), light=light, radius=DETAIL_RADIUS, cut=24)

    # Bottom colophon
    text(console, (80, 2324), 'TIMCAI06 / SOPHON MEMORY CONSOLE', 16, MUTED)
    stack_tag = 'REACT 19 · TAILWIND V4 · WEBGL2 · NATIVE SVG'
    text(console, (1720 - font('DMMono-Regular.ttf', 16).getlength(stack_tag), 2324), stack_tag, 16, MUTED)

    suffix = '-light' if light else ''
    console.save(BASE / f'sophon-poster-console{suffix}.png', optimize=True)
    return console


if __name__ == '__main__':
    build()
    build(light=True)
    build_console()
    build_console(light=True)
