#!/usr/bin/env python3
from pathlib import Path
import json
import sys
from PIL import Image

MIN_CONTENT_HEIGHT_RATIO = 0.45
MIN_CONTENT_WIDTH_RATIO = 0.10

def analyze_sprite(path):
    img = Image.open(path).convert('RGBA')
    bbox = img.getbbox()
    if bbox is None:
        return {'path': str(path), 'status': 'EMPTY'}
    left, top, right, bottom = bbox
    cw = right - left
    ch = bottom - top
    iw, ih = img.size
    magenta = 0
    for px in img.getdata():
        r, g, b, a = px
        if r > 200 and g < 90 and b > 200 and a > 0:
            magenta += 1
    h_ratio = ch / ih
    w_ratio = cw / iw
    status = 'OK' if h_ratio >= MIN_CONTENT_HEIGHT_RATIO and w_ratio >= MIN_CONTENT_WIDTH_RATIO and magenta <= 200 else 'BROKEN'
    return {
        'path': str(path), 'status': status, 'content_height_ratio': round(h_ratio, 3),
        'content_width_ratio': round(w_ratio, 3), 'residual_magenta': magenta
    }


def main():
    root = Path(sys.argv[1])
    report_path = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    report = {'categories': [], 'summary': {}}
    total_ok = total_broken = 0
    broken = []
    for cat_dir in sorted([p for p in root.iterdir() if p.is_dir()]):
        analyses = [analyze_sprite(p) for p in sorted(cat_dir.glob('*.png'))]
        ok = [a for a in analyses if a['status'] == 'OK']
        bad = [a for a in analyses if a['status'] != 'OK']
        total_ok += len(ok)
        total_broken += len(bad)
        broken.extend([a['path'] for a in bad])
        report['categories'].append({'category': cat_dir.name, 'total': len(analyses), 'ok': len(ok), 'broken': len(bad)})
        print(f"{'✅' if not bad else '⚠️'} {cat_dir.name}: {len(ok)}/{len(analyses)} OK")
    report['summary'] = {'total_ok': total_ok, 'total_broken': total_broken, 'broken_list': broken}
    if report_path:
        report_path.write_text(json.dumps(report, indent=2), encoding='utf-8')
        print(f'Report: {report_path}')
    if total_broken:
        sys.exit(1)
    print(f'✅ All {total_ok} frames passed QA')

if __name__ == '__main__':
    main()
