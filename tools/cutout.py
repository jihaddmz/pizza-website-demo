"""Turn story.mp4 into transparent scroll frames (assets/frames/NNNN.webp + manifest.json).

    pip install "rembg[cpu]" pillow numpy
    python tools/cutout.py story.mp4

Objects are cut out with rembg so they float over the page's own section backgrounds,
like the reel. Frames listed in KEEP_BG (the oven, which the model treats as background)
keep the whole picture instead, faded out at the edges so it melts into the page.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove

FPS, WIDTH = 24, 1280
# (fade-in start, fully kept, fade-out start, fully cut) in frame numbers. Tuned for the current story.mp4:
# oven rises ~2.3-3.3 s, pizza is out on the board by ~6.9 s.
KEEP_BG = (55, 80, 150, 166)

def colour_key(im):
    """Foreground mask from colour, for the peach/cream studio frames before the oven.

    rembg alone flickers there: it drops the falling tomato for several frames and bites
    chunks out of it and the leaves. The backdrop is a narrow band of orange-peach hues
    (wall 21-28 deg, floor 32-38 deg, saturation < 0.6), while tomato, sauce and leaves are red
    or green, so anything clearly outside that band, or very saturated, is foreground.
    """
    hsv = np.asarray(im.convert('HSV'), dtype=np.float32) / 255
    h, s = hsv[..., 0] * 360, hsv[..., 1]
    hue_dist = np.maximum(17 - h, h - 42).clip(0) / 8           # degrees outside the backdrop band
    key = np.minimum(np.clip(hue_dist, 0, 1), np.clip((s - .25) / .1, 0, 1))
    key = np.maximum(key, np.clip((s - .68) / .08, 0, 1))
    mask = Image.fromarray((key * 255).astype(np.uint8))
    # drop speckle, then close small holes such as the tomato's white highlight
    mask = mask.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))
    return np.asarray(mask, dtype=np.float32) / 255

def keep_weight(i):
    a, b, c, d = KEEP_BG
    if i <= a or i >= d: return 0.0
    if i < b: return (i - a) / (b - a)
    if i > c: return (d - i) / (d - c)
    return 1.0

def main(video):
    root = Path(__file__).resolve().parent.parent
    out = root / 'assets' / 'frames'
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', video, '-an', '-vf', f'fps={FPS},scale={WIDTH}:-2',
                        f'{tmp}/%04d.png'], check=True)
        pngs = sorted(Path(tmp).glob('*.png'))
        assert pngs, 'no frames extracted'
        shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)

        w, h = Image.open(pngs[0]).size
        yy, xx = np.mgrid[0:h, 0:w]
        r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
        feather = np.clip((1 - r) / (1 - 0.62), 0, 1)  # 1 inside 62% of the ellipse, 0 at the frame edge

        session = new_session('isnet-general-use')
        for i, p in enumerate(pngs, 1):
            im = Image.open(p).convert('RGB')
            alpha = np.asarray(remove(im, session=session, only_mask=True), dtype=np.float32) / 255
            if i < KEEP_BG[1]:  # backdrop is still peach/cream; later it turns oven/green and the key would grab it
                alpha = np.maximum(alpha, colour_key(im))
            alpha = np.maximum(alpha, feather * keep_weight(i))
            rgba = np.dstack([np.asarray(im), (alpha * 255).astype(np.uint8)])
            Image.fromarray(rgba, 'RGBA').save(out / f'{i:04d}.webp', quality=78, method=4)
            print(f'\r{i}/{len(pngs)}', end='', flush=True)
        # keepBg lets the page shrink the full-picture oven frames so they sit below the headline
        (out / 'manifest.json').write_text(json.dumps({'count': len(pngs), 'ext': 'webp', 'keepBg': KEEP_BG}))
        print(f'\n{len(pngs)} frames -> {out}')

if __name__ == '__main__':
    assert keep_weight(KEEP_BG[0]) == 0 and keep_weight(KEEP_BG[1]) == 1 and keep_weight(KEEP_BG[3]) == 0
    main(sys.argv[1] if len(sys.argv) > 1 else 'story.mp4')
