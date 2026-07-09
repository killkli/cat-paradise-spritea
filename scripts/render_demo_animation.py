#!/usr/bin/env python3
import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path('/Users/johnchen/.hermes/projects/cat-paradise-spritea')
SCRIPT_PATH = ROOT / 'output' / 'demo_script.json'
FRAMES_DIR = ROOT / 'output' / 'demo_frames'
OUT_MP4 = ROOT / 'output' / 'cat_paradise_demo.mp4'

ACTION_FRAMES = {
    'talk': ['talk_1', 'talk_2', 'talk_3', 'talk_2'],
    'wave': ['wave'],
    'explain': ['explain'],
    'point_right': ['point_right'],
    'happy': ['happy'],
    'nod': ['nod'],
}


def load_script():
    return json.loads(SCRIPT_PATH.read_text(encoding='utf-8'))


def fit_cover(img, size):
    tw, th = size
    w, h = img.size
    scale = max(tw / w, th / h)
    nw, nh = int(w * scale), int(h * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return img.crop((left, top, left + tw, top + th))


def char_img(char, action, frame_idx):
    seq = ACTION_FRAMES[action]
    sprite_name = seq[frame_idx % len(seq)]
    path = ROOT / 'sprites' / 'processed' / 'characters' / char / f'{sprite_name}.png'
    return Image.open(path).convert('RGBA')


def render():
    spec = load_script()
    fps = spec['fps']
    W = spec['canvas']['width']
    H = spec['canvas']['height']
    duration = max(item['start'] + item['duration'] for item in spec['sequence'])
    total_frames = math.ceil(duration * fps)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    for p in FRAMES_DIR.glob('frame_*.png'):
        p.unlink()

    bg = Image.open(ROOT / spec['background']).convert('RGBA')
    bg = fit_cover(bg, (W, H))

    for i in range(total_frames):
        t = i / fps
        canvas = bg.copy()
        draw = ImageDraw.Draw(canvas)
        active = None
        for item in spec['sequence']:
            if item['start'] <= t < item['start'] + item['duration']:
                active = item
                break
        if active is None:
            active = spec['sequence'][-1]

        local_t = max(0.0, t - active['start'])
        x = active['x'] + active.get('move_x', 0) * min(local_t / max(active['duration'], 0.001), 1.0)
        y = active['y'] + math.sin(t * 4) * 6
        sc = active.get('scale', 1.0)

        sprite = char_img(spec['character'], active['action'], i)
        sw, sh = sprite.size
        sprite = sprite.resize((int(sw * sc), int(sh * sc)), Image.Resampling.LANCZOS)

        shadow = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow)
        cx = int(x + sprite.size[0] / 2)
        shadow_draw.ellipse((cx - 90, int(y + 330), cx + 90, int(y + 360)), fill=(0, 0, 0, 70))
        canvas = Image.alpha_composite(canvas, shadow)
        canvas.alpha_composite(sprite, (int(x), int(y - sprite.size[1] + 330)))

        title_bar = Image.new('RGBA', (W, 80), (20, 20, 30, 140))
        canvas.alpha_composite(title_bar, (0, 0))
        draw = ImageDraw.Draw(canvas)
        draw.text((28, 24), f"Cat Paradise Demo  |  Mochi action: {active['action']}", fill=(255, 255, 255, 255))

        canvas.convert('RGB').save(FRAMES_DIR / f'frame_{i:05d}.png', quality=95)

    subprocess.run([
        'ffmpeg', '-y', '-framerate', str(fps), '-i', str(FRAMES_DIR / 'frame_%05d.png'),
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', str(OUT_MP4)
    ], check=True)
    print(str(OUT_MP4))


if __name__ == '__main__':
    render()
