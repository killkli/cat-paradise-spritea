#!/usr/bin/env python3
from pathlib import Path
from PIL import Image
import json

ROOT = Path('/Users/johnchen/.hermes/projects/cat-paradise-spritea')
SRC = ROOT / 'sprites' / 'raw' / 'characters'
DST = ROOT / 'sprites' / 'processed' / 'characters'
CELL_MAP = {
    'a': ['talk_1', 'talk_2', 'talk_3', 'idle'],
    'b': ['explain', 'point_up', 'point_left', 'count'],
    'c': ['wave', 'think', 'happy', 'walk'],
    'd': ['nod', 'surprised', 'raise_hand', 'point_right'],
}
CHARS = ['mochi', 'tiger', 'luna', 'cocoa']

MAGENTA = (255, 0, 255)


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


def main():
    manifest = []
    DST.mkdir(parents=True, exist_ok=True)
    for char in CHARS:
        char_dir = DST / char
        char_dir.mkdir(parents=True, exist_ok=True)
        for sheet_key, names in CELL_MAP.items():
            path = SRC / f'cat_{char}_sheet_{sheet_key}.png'
            img = Image.open(path).convert('RGBA')
            w, h = img.size
            cw, ch = w // 2, h // 2
            cells = [
                (0, 0, cw, ch),
                (cw, 0, w, ch),
                (0, ch, cw, h),
                (cw, ch, w, h),
            ]
            for box, name in zip(cells, names):
                frame = img.crop(box)
                cleaned = remove_magenta(frame)
                out = char_dir / f'{name}.png'
                cleaned.save(out)
                manifest.append({'character': char, 'sheet': sheet_key, 'action': name, 'path': str(out.relative_to(ROOT))})
    (ROOT / 'output' / 'processed-frames.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(f'WROTE {len(manifest)} frames')


if __name__ == '__main__':
    main()
