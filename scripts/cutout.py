# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pillow"]
# ///
"""Glass render on its pale background -> transparent PNG: see-through glass, soft shadow kept, empty space cropped. Mac and Windows.
uv run --script cutout.py <image> [--out file.png] [--no-crop]"""
import argparse, os, numpy as np; from PIL import Image, ImageFilter

def smooth(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def terms(h, w, n=4):
    y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; return np.stack([x ** i * y ** j for i in range(n + 1) for j in range(n + 1 - i)], -1)
def background(im):
    """the empty studio background, as a smooth surface fitted to the pixels that are not object or shadow"""
    s = im.copy(); s.thumbnail((320, 320)); a = np.asarray(s, float) / 255; h, w = a.shape[:2]; X = terms(h, w).reshape(-1, 15); Y = a.reshape(-1, 3)
    edge = np.zeros((h, w), bool); m = max(3, w // 40); edge[:m] = edge[-m:] = True; edge[:, :m] = edge[:, -m:] = True; keep = edge.ravel()
    for tol in (.04, .025, .015, .012, .01, .01):
        k = np.linalg.lstsq(X[keep], Y[keep], rcond=None)[0]; keep = np.abs(Y - X @ k).max(1) < tol
        if keep.sum() < 200: raise SystemExit('no plain pale background found: use a render with empty space around the object')
    return np.clip((terms(im.height, im.width).reshape(-1, 15) @ k).reshape(im.height, im.width, 3), .02, 1)
def cutout(im, crop=True):
    im = im.convert('RGB'); c = np.asarray(im, float) / 255; b = background(im)
    n = c / b; dark = np.clip(1 - n.min(-1), 0, 1)                          # what darkens or colours the background
    light = np.clip(((c - b) / np.maximum(1 - b, .02)).min(-1), 0, 1) * smooth((c - b).min(-1), .035, .07)   # highlights brighter than it
    near = Image.fromarray((dark > .15).astype('uint8') * 255).filter(ImageFilter.GaussianBlur(max(im.size) / 200)); light *= smooth(np.asarray(near) / 255, .05, .3)   # only on the glass, not in the empty space
    a = np.maximum(dark * smooth(dark, .008, .035), light)
    rgb = np.where((light > dark)[..., None], 1, np.clip((n - (1 - dark[..., None])) / np.maximum(dark[..., None], 1e-3), 0, 1))
    out = Image.fromarray(np.round(np.dstack([rgb, a]) * 255).astype('uint8'), 'RGBA')
    if crop:
        ys, xs = np.where(np.asarray(out.getchannel('A').reduce(16)) > 5)   # averaged, so grain in the empty space does not count
        if len(xs): p = round(.03 * max(im.size)); out = out.crop((max(0, xs.min() * 16 - p), max(0, ys.min() * 16 - p), min(im.width, xs.max() * 16 + 16 + p), min(im.height, ys.max() * 16 + 16 + p)))
    w, h = out.size; f = .05 * max(w, h); x, y = np.arange(w), np.arange(h)   # a shadow that reaches the edge fades out instead of being cut
    fade = np.minimum.outer(smooth(np.minimum(y, h - 1 - y), 0, f), smooth(np.minimum(x, w - 1 - x), 0, f))
    out.putalpha(Image.fromarray(np.round(np.asarray(out.getchannel('A')) * fade).astype('uint8'))); return out
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('image'); p.add_argument('--out'); p.add_argument('--no-crop', action='store_true'); a = p.parse_args()
    out = a.out or os.path.splitext(a.image)[0] + '-transparent.png'; im = cutout(Image.open(a.image), not a.no_crop); im.save(out, optimize=True); print(out, *im.size)
