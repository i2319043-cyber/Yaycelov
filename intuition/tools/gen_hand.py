# -*- coding: utf-8 -*-
"""Строит единый контур ладони (перчатка для нанесения скрипта) и сохраняет hand.json.
Запуск: python3 gen_hand.py  (нужны Pillow, numpy, scikit-image)
"""
import json, math
import numpy as np
from PIL import Image, ImageDraw
from skimage import measure

W, H = 1000, 1400
SS = 2

def capsule(d, p0, p1, half):
    x0, y0 = p0; x1, y1 = p1
    ang = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(ang), math.cos(ang)
    d.polygon([(x0 + nx*half, y0 + ny*half), (x1 + nx*half, y1 + ny*half),
               (x1 - nx*half, y1 - ny*half), (x0 - nx*half, y0 - ny*half)], fill=255)
    for (cx, cy) in (p0, p1):
        d.ellipse([cx - half, cy - half, cx + half, cy + half], fill=255)

def rot_pt(cx, cy, dx, dy, ang):
    a = math.radians(ang)
    return (cx + dx*math.cos(a) - dy*math.sin(a), cy + dx*math.sin(a) + dy*math.cos(a))

def build_mask(mirror=False):
    img = Image.new('L', (W*SS, H*SS), 0)
    d = ImageDraw.Draw(img)
    S = lambda v: v*SS
    d.rounded_rectangle([S(300), S(430), S(720), S(1160)], radius=S(48), fill=255)
    d.rounded_rectangle([S(356), S(1110), S(664), S(1400)], radius=S(32), fill=255)
    fingers = [(376, 42, 268, -2), (481, 45, 196, 0), (588, 42, 252, 2), (691, 35, 344, 5)]
    for cx, half, tip_y, tilt in fingers:
        p0 = (cx, 445); p1 = rot_pt(cx, 445, 0, tip_y - 445, tilt)
        capsule(d, (p0[0]*SS, p0[1]*SS), (p1[0]*SS, p1[1]*SS), half*SS)
    capsule(d, (S(340), S(900)), (S(140), S(650)), S(52))
    img = img.resize((W, H), Image.LANCZOS)
    return img.transpose(Image.FLIP_LEFT_RIGHT) if mirror else img

def rdp(pts, eps):
    if len(pts) < 3: return pts
    stack = [(0, len(pts)-1)]
    keep = [False]*len(pts); keep[0] = keep[-1] = True
    while stack:
        i0, i1 = stack.pop()
        if i1 <= i0+1: continue
        x0, y0 = pts[i0]; x1, y1 = pts[i1]
        dx, dy = x1-x0, y1-y0
        L = math.hypot(dx, dy) or 1e-9
        dmax, idx = 0, i0
        for i in range(i0+1, i1):
            x, y = pts[i]
            dist = abs(dy*(x-x0) - dx*(y-y0)) / L
            if dist > dmax: dmax, idx = dist, i
        if dmax > eps:
            keep[idx] = True
            stack.append((i0, idx)); stack.append((idx, i1))
    return [p for p, k in zip(pts, keep) if k]

def outline(mirror=False, dx=0.0):
    mask = build_mask(mirror)
    a = np.array(mask) > 127
    cs = measure.find_contours(a.astype(float), 0.5)
    cs.sort(key=len, reverse=True)
    c = cs[0]
    pts = [(float(x) + dx, float(y)) for y, x in c]
    pts = rdp(pts, 1.3)
    return [[round(x, 1), round(y, 1)] for x, y in pts]

if __name__ == '__main__':
    data = {'right': outline(False, 0), 'left': outline(True, 0)}
    for k, v in data.items():
        print(k, 'points:', len(v))
    json.dump(data, open('hand.json', 'w'), ensure_ascii=False)
    print('saved hand.json')
