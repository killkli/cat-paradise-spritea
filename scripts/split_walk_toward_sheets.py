#!/usr/bin/env python3
from pathlib import Path
from PIL import Image

ROOT = Path('/Users/johnchen/.hermes/projects/cat-paradise-spritea')
SRC = ROOT / 'sprites' / 'raw' / 'characters'
DST = ROOT / 'sprites' / 'processed' / 'characters'
CHARS = ['mochi', 'tiger', 'luna', 'cocoa']
NAMES = ['walk_toward_1', 'walk_toward_2', 'walk_toward_3', 'walk_toward_4']


def remove_magenta(img):
    img = img.convert('RGBA')
    out = []
    for r, g, b, a in img.getdata():
        if r > 200 and g < 90 and b > 200:
            out.append((0, 0, 0, 0))
        else:
            out.append((r, g, b, a))
    img.putdata(out)
    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)
    canvas = Image.new('RGBA', (384, 384), (0, 0, 0, 0))
    if img.getbbox():
        w, h = img.size
        scale = min(320 / max(w, 1), 320 / max(h, 1))
        nw = max(1, int(w * scale))
        nh = max(1, int(h * scale))
        img = img.resize((nw, nh), Image.Resampling.LANCZOS)
        x = (384 - nw) // 2
        y = 384 - nh
        canvas.paste(img, (x, y), img)
    return canvas

for char in CHARS:
    img = Image.open(SRC / f'cat_{char}_sheet_f.png').convert('RGBA')
    w, h = img.size
    cw, ch = w // 2, h // 2
    boxes = [(0,0,cw,ch), (cw,0,w,ch), (0,ch,cw,h), (cw,ch,w,h)]
    out_dir = DST / char
    out_dir.mkdir(parents=True, exist_ok=True)
    for box, name in zip(boxes, NAMES):
        frame = img.crop(box)
        cleaned = remove_magenta(frame)
        cleaned.save(out_dir / f'{name}.png')
        print(char, name)
