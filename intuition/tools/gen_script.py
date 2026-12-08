# -*- coding: utf-8 -*-
"""Генератор рунического скрипта «Око Древа» для нанесения на тыльную сторону ладони.

Выход (в папку intuition/):
  01_скрипт_левая_рука.png   — чистый талисман (без цифр), левая рука
  02_скрипт_правая_рука.png  — чистый талисман, правая рука
  03_разбор_схемы.png        — нумерованная схема для разбора
  СКРИПТ_на_руку.pdf         — A4: талисманы + разбор + протокол

Запуск:  python3 gen_script.py
Зависимости: Pillow, reportlab  (pip install pillow reportlab)
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont
from runes import RUNES, flatten

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

PAL = {
    'bg':      (243, 237, 224),
    'bg2':     (232, 223, 205),
    'ink':     (26, 23, 20),
    'ink_soft':(74, 66, 55),
    'ochre':   (146, 116, 58),
    'red':     (124, 43, 27),
    'hand':    (238, 230, 213),
    'hand_line':(120, 108, 88),
}
CW, CH = 1000, 1400            # рабочая система координат (как в hand.json)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

HAND = json.load(open(os.path.join(HERE, 'hand.json'), encoding='utf-8'))

# ---------------------------------------------------------------- примитивы
def circle(d, cx, cy, r, color, w=None, fill=None):
    box = [cx - r, cy - r, cx + r, cy + r]
    if fill: d.ellipse(box, fill=fill)
    if w:    d.ellipse(box, outline=color, width=max(1, int(round(w))))

def line(d, pts, color, w):
    pts = [(float(x), float(y)) for x, y in pts]
    if len(pts) < 2:
        return
    d.line(pts, fill=color, width=max(1, int(round(w))), joint='curve')
    r = w / 2.0
    for (x, y) in (pts[0], pts[-1]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=color)

def rot(pts, cx, cy, deg):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    return [(cx + (x-cx)*ca - (y-cy)*sa, cy + (x-cx)*sa + (y-cy)*ca) for x, y in pts]

def rune(d, name, cx, cy, h, color, k, stroke_ratio=0.062, rot_deg=0.0):
    """Руна с центром (cx, cy) и высотой h (в координатах макета)."""
    s = h / 100.0
    pts_all = [p for st in RUNES[name] for p in flatten(st, 8)]
    xs = [p[0] for p in pts_all]; ys = [p[1] for p in pts_all]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    w, hh = (x1 - x0) * s, (y1 - y0) * s
    ox, oy = cx - w / 2.0 - x0 * s, cy - hh / 2.0 - y0 * s
    wpx = max(2.0, h * stroke_ratio) * k
    for st in RUNES[name]:
        pts = [(ox + px*s, oy + py*s) for px, py in flatten(st)]
        if rot_deg:
            pts = rot(pts, cx, cy, rot_deg)
        line(d, pts, color, wpx)

# ---------------------------------------------------------------- скрипт
# Позиции — для тыльной стороны ЛЕВОЙ руки (большой палец слева).
# Для правой руки координата X отражается, руны остаются прямыми.
def draw_script(d, mirror, k=1.0, numbered=False):
    """Все координаты — в единицах макета 1000x1400; k — масштаб кисти.
    Базовый макет = ПРАВАЯ рука (большой палец слева).
    mirror=True отражает всю геометрию (левая рука), руны остаются прямыми."""
    col, soft = PAL['ink'], PAL['ink_soft']
    thin = 3.0
    def X(x):
        return (CW - x) if mirror else x
    def P(x, y):
        return X(x), y

    # ================= ЗАПЯСТЬЕ ========================================
    line(d, [P(360, 1174), P(640, 1174)], soft, thin * 0.8 * k)
    line(d, [P(360, 1344), P(640, 1344)], soft, thin * 0.8 * k)
    for nm, x, h in (('Отала', 400, 70), ('Ансуз', 452, 66), ('Манназ', 500, 64),
                     ('Ансуз', 548, 66), ('Отала', 600, 70)):
        rune(d, nm, X(x), 1259, h, col, k, stroke_ratio=0.062)

    # ================= ЛАДОНЬ ==========================================
    rune(d, 'Соулу', X(500), 600, 64, col, k, stroke_ratio=0.070)
    rune(d, 'Эйваз', X(500), 784, 236, col, k, stroke_ratio=0.048)
    rune(d, 'Кеназ', X(348), 690, 54, col, k, stroke_ratio=0.080)
    rune(d, 'Кеназ', X(652), 690, 54, col, k, stroke_ratio=0.080)
    rune(d, 'Дагаз', X(356), 918, 100, col, k, stroke_ratio=0.054)
    rune(d, 'Дагаз', X(644), 918, 100, col, k, stroke_ratio=0.054)
    rune(d, 'Лагуз', X(430), 1012, 58, col, k, stroke_ratio=0.080)
    rune(d, 'Лагуз', X(570), 1012, 58, col, k, stroke_ratio=0.080)
    rune(d, 'Перт', X(500), 1010, 92, col, k, stroke_ratio=0.054)
    for x in (420, 500, 580):
        rune(d, 'Лагуз', X(x), 1108, 52, col, k, stroke_ratio=0.085)
    rune(d, 'Альгиз', X(268), 800, 88, col, k, stroke_ratio=0.068,
         rot_deg=-38.0 if not mirror else 38.0)
    for x, y in ((481, 218), (588, 274), (691, 366)):
        rune(d, 'Наутиз', X(x), y, 26, col, k, stroke_ratio=0.120)

    # ================= НОМЕРА (без линий, рядом с элементом) ===========
    if numbered:
        f = ImageFont.truetype(FONT_B, max(8, int(17 * k)))
        marks = [
            (1,  578, 566), (2, 582, 770), (3, 300, 624), (3, 700, 624),
            (4,  500, 928), (5, 296, 986), (5, 704, 986), (6, 356, 1006),
            (7,  780, 322), (8, 182, 866), (9, 352, 1336), (9, 648, 1336),
            (10, 400, 1186), (11, 560, 1186), (12, 740, 1150),
        ]
        for i, bx, by in marks:
            bx = X(bx)
            circle(d, bx, by, 17 * k, PAL['red'], w=1.4 * k, fill=PAL['bg'])
            d.text((bx, by), str(i), font=f, fill=PAL['red'], anchor='mm')

# ---------------------------------------------------------------- полотно
def poster(mirror=False, numbered=False, filename='out.png', S=3.0,
           title=None, subtitle=None):
    W, H = int(CW*S), int(CH*S)
    img = Image.new('RGB', (W, H), PAL['bg'])
    d = ImageDraw.Draw(img)
    for y in range(0, H, 4):
        t = y / H
        d.rectangle([0, y, W, y+4],
                    fill=tuple(int(PAL['bg'][i]*(1-t) + PAL['bg2'][i]*t) for i in range(3)))
    m = 26*S
    d.rectangle([m, m, W-m, H-m], outline=PAL['ink_soft'], width=int(2*S))
    d.rectangle([m+9*S, m+9*S, W-m-9*S, H-m-9*S], outline=PAL['ochre'], width=max(1, int(1*S)))

    if title:
        d.text((W/2, m + 44*S), title, font=ImageFont.truetype(FONT_B, int(32*S)),
               fill=PAL['ink'], anchor='mm')
    if subtitle:
        d.text((W/2, m + 78*S), subtitle, font=ImageFont.truetype(FONT, int(20*S)),
               fill=PAL['ochre'], anchor='mm')

    # контур руки
    key = 'left' if mirror else 'right'
    pts = [(x*S, y*S) for x, y in HAND[key]]
    d.polygon(pts, fill=PAL['hand'])
    d.line(pts + [pts[0]], fill=PAL['hand_line'], width=int(4*S), joint='curve')

    # скрипт
    d_s = ImageDraw.Draw(img)
    class Scaler:
        """Прокси-объект ImageDraw, умножающий координаты на S."""
        def __init__(self, dr, s): self.dr, self.s = dr, s
        def line(self, pts, fill=None, width=1, joint=None):
            self.dr.line([(x*self.s, y*self.s) for x, y in pts], fill=fill,
                         width=max(1, int(width*self.s)), joint=joint)
        def ellipse(self, box, fill=None, outline=None, width=1):
            self.dr.ellipse([v*self.s for v in box], fill=fill, outline=outline,
                            width=max(1, int(width*self.s)))
        def text(self, xy, txt, font=None, fill=None, anchor=None):
            if font is not None:
                font = ImageFont.truetype(font.path, max(6, int(font.size*self.s)))
            self.dr.text((xy[0]*self.s, xy[1]*self.s), txt, font=font, fill=fill, anchor=anchor)
    draw_script(Scaler(d_s, S), mirror, k=S, numbered=numbered)

    if subtitle is None:
        d.text((W/2, H - m - 36*S), 'скрипт «Око Древа» · 24 знака Старшего Футарка',
               font=ImageFont.truetype(FONT, int(19*S)), fill=PAL['ink_soft'], anchor='mm')

    img = img.resize((int(W/1.5), int(H/1.5)), Image.LANCZOS)   # итог ~2000x2800
    img.save(os.path.join(OUT, filename), 'PNG')
    return img

def clean(filename, mirror=False, numbered=False, S=3.0, pad=30):
    """Вырезка только кисти со скриптом (без рамки и заголовков) — для PDF."""
    W, H = int(CW*S), int(CH*S)
    img = Image.new('RGB', (W, H), PAL['bg'])
    d = ImageDraw.Draw(img)
    key = 'left' if mirror else 'right'
    pts = [(x*S, y*S) for x, y in HAND[key]]
    d.polygon(pts, fill=PAL['hand'])
    d.line(pts + [pts[0]], fill=PAL['hand_line'], width=int(4*S), joint='curve')
    class Scaler:
        def __init__(self, dr, s): self.dr, self.s = dr, s
        def line(self, pts, fill=None, width=1, joint=None):
            self.dr.line([(x*self.s, y*self.s) for x, y in pts], fill=fill,
                         width=max(1, int(width*self.s)), joint=joint)
        def ellipse(self, box, fill=None, outline=None, width=1):
            self.dr.ellipse([v*self.s for v in box], fill=fill, outline=outline,
                            width=max(1, int(width*self.s)))
        def text(self, xy, txt, font=None, fill=None, anchor=None):
            if font is not None:
                font = ImageFont.truetype(font.path, max(6, int(font.size*self.s)))
            self.dr.text((xy[0]*self.s, xy[1]*self.s), txt, font=font, fill=fill, anchor=anchor)
    draw_script(Scaler(d, S), mirror, k=S, numbered=numbered)
    xs = [p[0] for p in HAND[key]] + [0, CW]
    ys = [p[1] for p in HAND[key]] + [0, CH]
    box = (max(0, int((min(xs)-pad)*S)), max(0, int((min(ys)-pad)*S)),
           min(W, int((max(xs)+pad)*S)), min(H, int((max(ys)+pad)*S)))
    img.crop(box).resize((int((box[2]-box[0])/1.6), int((box[3]-box[1])/1.6)),
                         Image.LANCZOS).save(os.path.join(OUT, filename), 'PNG')

if __name__ == '__main__':
    poster(True, False, '01_скрипт_левая_рука.png',
           title='РУНИЧЕСКИЙ СКРИПТ «ОКО ДРЕВА»',
           subtitle='для развития интуиции · левая рука, тыльная сторона')
    poster(False, False, '02_скрипт_правая_рука.png',
           title='РУНИЧЕСКИЙ СКРИПТ «ОКО ДРЕВА»',
           subtitle='для развития интуиции · правая рука, тыльная сторона')
    poster(True, True, '03_разбор_схемы.png',
           title='РАЗБОР СХЕМЫ «ОКО ДРЕВА»',
           subtitle='номера элементов — расшифровка в PDF и в «Анализе»')
    clean('hand_left.png', mirror=True, S=3.0)
    clean('hand_right.png', mirror=False, S=3.0)
    clean('hand_scheme.png', mirror=True, numbered=True, S=3.0)
    print('done')
