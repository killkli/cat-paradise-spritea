#!/usr/bin/env python3
import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path('/Users/johnchen/.hermes/projects/cat-paradise-spritea')
SCRIPT_PATH = ROOT / 'output' / 'demo_script.json'
FRAMES_DIR = ROOT / 'output' / 'demo_frames'
OUT_MP4 = ROOT / 'output' / 'cat_paradise_demo.mp4'

ACTION_FRAMES = {
    'idle': ['idle'],
    'talk': ['talk_1', 'talk_2', 'talk_3', 'talk_2'],
    'wave': ['wave'],
    'explain': ['explain'],
    'point_right': ['point_right'],
    'happy': ['happy'],
    'nod': ['nod'],
    'raise_hand': ['raise_hand'],
    'surprised': ['surprised'],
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


def sprite_path(char_id, action, frame_idx):
    seq = ACTION_FRAMES[action]
    sprite_name = seq[frame_idx % len(seq)]
    return ROOT / 'sprites' / 'processed' / 'characters' / char_id / f'{sprite_name}.png'


def active_segment(char_spec, t):
    for seg in char_spec.get('segments', []):
        if seg['start'] <= t < seg['start'] + seg['duration']:
            return seg
    return None


def pulse_color(is_active):
    return (255, 216, 110, 130) if is_active else (100, 80, 120, 70)


def main():
    spec = load_script()
    fps = spec['fps']
    W = spec['canvas']['width']
    H = spec['canvas']['height']
    duration = max(seg['start'] + seg['duration'] for ch in spec['characters'] for seg in ch['segments'])
    total_frames = math.ceil(duration * fps)

    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    for p in FRAMES_DIR.glob('frame_*.png'):
        p.unlink()

    bg = Image.open(ROOT / spec['background']).convert('RGBA')
    bg = fit_cover(bg, (W, H))
    font = ImageFont.load_default()

    for i in range(total_frames):
        t = i / fps
        canvas = bg.copy()
        overlay = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)

        rendered = []
        active_labels = []
        for char in spec['characters']:
            seg = active_segment(char, t)
            is_active = seg is not None
            action = seg['action'] if seg else 'idle'
            local_t = 0 if seg is None else max(0.0, t - seg['start'])
            progress = 0 if seg is None else min(local_t / max(seg['duration'], 0.001), 1.0)
            bob = math.sin((t * 4) + (len(char['id']) * 0.7)) * (6 if is_active else 3)
            x = char['base_x'] + (seg.get('move_x', 0) * progress if seg else 0)
            baseline_y = char['baseline_y']
            sc = char.get('scale', 1.0) * (1.04 if action == 'happy' else 1.0)

            sprite = Image.open(sprite_path(char['id'], action, i)).convert('RGBA')
            sw, sh = sprite.size
            sprite = sprite.resize((int(sw * sc), int(sh * sc)), Image.Resampling.LANCZOS)
            y = int(baseline_y - sprite.size[1] + bob)

            cx = int(x + sprite.size[0] / 2)
            overlay_draw.ellipse((cx - 72, baseline_y - 10, cx + 72, baseline_y + 18), fill=(0, 0, 0, 68))
            ring_fill = pulse_color(is_active)
            overlay_draw.rounded_rectangle((int(x + 20), y - 26, int(x + sprite.size[0] - 20), y - 4), radius=12, fill=ring_fill)
            overlay_draw.text((int(x + 30), y - 22), char['label'], font=font, fill=(255, 255, 255, 255))

            rendered.append((baseline_y, x, y, sprite))
            if is_active:
                active_labels.append(f"{char['label']}:{action}")

        canvas = Image.alpha_composite(canvas, overlay)
        for _, x, y, sprite in sorted(rendered, key=lambda item: item[0]):
            canvas.alpha_composite(sprite, (int(x), int(y)))

        top_bar = Image.new('RGBA', (W, 74), (20, 20, 30, 150))
        canvas.alpha_composite(top_bar, (0, 0))
        draw = ImageDraw.Draw(canvas)
        status = ' | '.join(active_labels) if active_labels else 'idle'
        draw.text((24, 22), f"Cat Paradise All-Cast Demo  |  {status}", font=font, fill=(255, 255, 255, 255))
        canvas.convert('RGB').save(FRAMES_DIR / f'frame_{i:05d}.png', quality=95)

    subprocess.run([
        'ffmpeg', '-y', '-framerate', str(fps), '-i', str(FRAMES_DIR / 'frame_%05d.png'),
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', str(OUT_MP4)
    ], check=True)
    print(str(OUT_MP4))


if __name__ == '__main__':
    main()
