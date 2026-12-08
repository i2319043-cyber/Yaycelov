import sys
sys.path.insert(0, '/home/user/Yaycelov/intuition/tools')
from runes import RUNES, flatten, bounds
from PIL import Image, ImageDraw

S = 1.5
W, H = 6, 4
cw, ch = 190, 210
img = Image.new('RGB', (cw*W, ch*H), '#f4efe4')
d = ImageDraw.Draw(img)
from PIL import ImageFont
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 17)
for i, (name, strokes) in enumerate(RUNES.items()):
    x = (i % W)*cw; y = (i // W)*ch
    x0, y0, x1, y1 = bounds(name)
    k = 150/100; ox = x + (cw - (x1-x0)*k)/2 - x0*k; oy = y + 16
    for s in strokes:
        pts = [(ox+px*k, oy+py*k) for px, py in flatten(s)]
        d.line(pts, fill='#1b1917', width=9, joint='curve')
    d.text((x+10, y+ch-28), name, font=f, fill='#9c2b18')
img.save('/tmp/dev/mine.png')
print('ok')
