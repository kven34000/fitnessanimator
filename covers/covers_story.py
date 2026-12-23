# Covers of the stories 19+: bright Relax art (covers/art/NN.png, 1280x720 jpg-ready) + 0-3 fat tilted words.
#   python3 covers/covers_story.py [NN ...] -> covers/en/NN.jpg (1280x720)
# Rules (niche study 23.12.2026, see lessons/INDEX.md): one huge hero, one absurd object, daylight colours, number on the object, corner bottom right stays free (timer).
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); W, H = 1280, 720
F = f'{D}/../engine/fonts/LuckiestGuy-Regular.ttf'
YEL, WHITE, GREEN, RED = (255, 222, 0), (255, 255, 255), (90, 240, 70), (255, 60, 50)
def word(im, cx, cy, s, size, fill=YEL, rot=4, st=None):
    fn = ImageFont.truetype(F, size); st = st or max(8, size // 9)
    b = ImageDraw.Draw(im).textbbox((0, 0), s, font=fn, stroke_width=st); w, h = b[2] - b[0] + 60, b[3] - b[1] + 60
    t = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t); o = (30 - b[0], 30 - b[1])
    d.text((o[0] + size * .05, o[1] + size * .07), s, font=fn, fill=(0, 0, 0, 255), stroke_width=st, stroke_fill=(0, 0, 0, 255))
    d.text(o, s, font=fn, fill=fill + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
    t = t.rotate(rot, Image.BICUBIC, expand=True)
    x, y = int(cx - t.width / 2), int(cy - t.height / 2)
    x = max(-22, min(W - t.width + 22, x)); y = max(-22, min(H - t.height + 22, y)); im.alpha_composite(t.crop((max(0, -x), max(0, -y), t.width, t.height)), (max(0, x), max(0, y)))
C = {
 '19': [('JAN 1', 190, 80, 110, WHITE, 4), ('DEC 31', 900, 630, 130, YEL, 4)],
 '20': [('0 : 300', 560, 625, 150, YEL, 4)],
 '21': [('0 : 15', 668, 62, 108, YEL, 3)],
 '22': [('100', 900, 520, 190, YEL, 4), ('FLOORS', 900, 645, 110, WHITE, 4)],
 '23': [("I'M YOU!", 300, 90, 140, YEL, 5)],
 '24': [('+1', 170, 100, 210, YEL, 5), ('A DAY', 190, 240, 110, WHITE, 5)],
 '25': [('FROM', 190, 75, 110, WHITE, 4), ('DAD', 190, 195, 150, YEL, 4)],
 '26': [('YEAR 1', 210, 640, 115, WHITE, 4), ('YEAR 10', 900, 640, 125, YEL, 4)],
 '27': [('SECRET', 230, 62, 108, WHITE, 4), ('COACH', 235, 160, 112, YEL, 4)],
 '28': [('AGAIN.', 560, 620, 150, YEL, 4)],
 '29': [], '31': [], '33': [], '35': [],
 '30': [],
 '32': [('70 LB', 200, 645, 120, WHITE, 4), ('325 LB', 900, 645, 130, YEL, 4)],
 '34': [('DAY 1,000', 330, 85, 130, YEL, 4)],
 '36': [('3,000 LB', 885, 385, 82, YEL, 9)],
 '37': [('TEST', 170, 80, 130, WHITE, 5), ('#10', 170, 215, 170, YEL, 5)],
}
if __name__ == '__main__':
    for n in sys.argv[1:] or C:
        p = f'{D}/art/{n}.jpg'
        if not os.path.exists(p): print('no art', n); continue
        im = Image.open(p).convert('RGBA')
        for s, cx, cy, size, col, rot in C[n]:
            if size: word(im, cx, cy, s, size, col, rot)
        im.convert('RGB').save(f'{D}/en/{n}.jpg', quality=93)
