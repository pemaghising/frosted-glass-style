# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pillow"]
# ///
"""Turns an emerald glass render into another brand colour; clear glass, light and shadows stay. Mac and Windows.
uv run --script recolor.py <image> --color "#2563eb" [--from "#038e43"] [--out file.png]"""
import argparse, os, sys, numpy as np; from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import to_lch, BASE
M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
M2 = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]])
def recolor(im, color, src=BASE):
    a = im.convert('RGBA'); x = np.asarray(a, float) / 255; c = x[..., :3]
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); lab = np.cbrt(c @ M1.T) @ M2.T
    sL, sC, sH = to_lch(src); nL, nC, nH = to_lch(color); L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2]); H = np.arctan2(lab[..., 2], lab[..., 1]) + nH - sH
    solid = np.clip(C / sC, 0, 1); L = L + (nL - sL) * solid * np.clip((1 - L) / (1 - sL), 0, 1); C = C * nC / sC
    def out(C): return (np.stack([L, C * np.cos(H), C * np.sin(H)], -1) @ np.linalg.inv(M2).T) ** 3 @ np.linalg.inv(M1).T
    lo, hi = np.zeros_like(C), C.copy(); o = out(C); bad = ((o < -.001) | (o > 1.001)).any(-1)
    for _ in range(9):   # outside the screen range: less colour, same light
        mid = (lo + hi) / 2; o = out(mid); ok = ~((o < -.001) | (o > 1.001)).any(-1); lo = np.where(ok, mid, lo); hi = np.where(ok, hi, mid)
    o = np.clip(out(np.where(bad, lo, C)), 0, 1); o = np.where(o <= .0031308, 12.92 * o, 1.055 * o ** (1 / 2.4) - .055)
    return Image.fromarray(np.round(np.dstack([o, x[..., 3]]) * 255).astype('uint8'), 'RGBA')
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('image'); p.add_argument('--color', required=True); p.add_argument('--from', dest='src', default=BASE); p.add_argument('--out'); a = p.parse_args()
    out = a.out or os.path.splitext(a.image)[0] + '-' + a.color.lstrip('#') + '.png'; im = recolor(Image.open(a.image), a.color, a.src)
    (im.convert('RGB') if out.lower().endswith(('.jpg', '.jpeg')) else im).save(out); print(out)
