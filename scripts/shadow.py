# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pillow"]
# ///
"""Transparent PNG from Gemini -> same object, clean empty space, one natural soft shadow on the ground. Mac and Windows.
uv run --script shadow.py <image.png> [--out file.png] [--strength 1] [--no-shadow]"""
import argparse, os, numpy as np; from PIL import Image, ImageFilter

def smooth(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def relight(im, strength=1.0):
    im = im.convert('RGBA'); A = np.asarray(im.getchannel('A'), float) / 255
    if (A > .9).mean() < .02 or A.min() > .5: raise SystemExit('needs a transparent PNG with a solid object: for a picture with a background use cutout.py first')
    core = Image.fromarray(((A > .9) * 255).astype('uint8')); near = np.asarray(core.filter(ImageFilter.MaxFilter(5))) > 0
    obj = np.where(near, smooth(A, .45, .95), 0)                       # Gemini's object is solid, its shadow and grain are faint: keep only the object and its smooth edge
    ys, xs = np.where(obj > .5); x0, x1, y0, y1 = (int(v) for v in (xs.min(), xs.max(), ys.min(), ys.max())); w, h = x1 - x0, y1 - y0; s = max(w, h)
    pad = round(.26 * s); L, R, Tp, B = (max(0, pad - v) for v in (x0, im.width - x1, y0 + round(.2 * s), im.height - y1))
    W, H = im.width + L + R, im.height + Tp + B; full = np.zeros((H, W)); full[Tp:Tp + im.height, L:L + im.width] = obj
    rgb = np.zeros((H, W, 3)); rgb[Tp:Tp + im.height, L:L + im.width] = np.asarray(im.convert('RGB'), float) / 255; y0 += Tp; y1 += Tp; x0 += L; x1 += L
    # footprint: the strip along the lower edge of the object, strongest where it is closest to the ground
    solid = full > .5; low = np.where(solid.any(0), H - 1 - solid[::-1].argmax(0), -1); y = np.arange(H)[:, None]
    q = max(4, round(.02 * w)); lo = np.where(low < 0, y0, low).astype(float); rise = np.abs(np.roll(lo, -q) - np.roll(lo, q)) / (2 * q)
    flat = 1 - smooth(rise, .65, 1.0)                                  # a base edge runs flat or at up to 30 degrees; steeper edges are sides in the air and cast nothing here
    flat = np.convolve(flat, np.ones(q) / q, 'same')
    foot = solid * (y > low - .10 * h) * smooth(low, y1 - .42 * h, y1 - .06 * h) * flat
    def layer(blur, dx, dy, a):
        k = 4; m = Image.fromarray((foot * 255).astype('uint8')).resize((W // k, H // k), Image.BOX).filter(ImageFilter.GaussianBlur((blur * s / k, .5 * blur * s / k))).resize((W, H), Image.BICUBIC)
        return a * np.asarray(m.transform((W, H), Image.AFFINE, (1, 0, -dx * s, 0, 1, -dy * s)), float) / 255
    sh = 1 - (1 - layer(.010, .000, .006, .45)) * (1 - layer(.034, .008, .020, .38)) * (1 - layer(.090, .025, .042, .42))   # contact, body, air; flatter than wide, as on a floor
    sh = np.clip(sh * strength, 0, .8); f = .07 * s; yy, xx = np.arange(H), np.arange(W); sh *= np.minimum.outer(smooth(np.minimum(yy, H - 1 - yy), 0, f), smooth(np.minimum(xx, W - 1 - xx), 0, f))
    sat = rgb.max(-1) - rgb.min(-1); c = rgb[solid & (sat > .3)]; tint = c.mean(0) if len(c) > 500 else np.array([.5, .52, .55]); col = .72 * np.array([.07, .09, .10]) + .28 * tint * .6
    a = full + sh * (1 - full); out = (rgb * full[..., None] + col * (sh * (1 - full))[..., None]) / np.maximum(a, 1e-4)[..., None]
    a += (np.random.default_rng(1).random(a.shape) - .5) / 255 * (sh > .004) * (full < .01)   # fine dither: no visible steps in the soft part
    return Image.fromarray(np.round(np.clip(np.dstack([out, a]), 0, 1) * 255).astype('uint8'), 'RGBA')
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('image'); p.add_argument('--out'); p.add_argument('--strength', type=float, default=1); p.add_argument('--no-shadow', action='store_true'); a = p.parse_args()
    out = a.out or os.path.splitext(a.image)[0] + '-shadow.png'; im = relight(Image.open(a.image), 0 if a.no_shadow else a.strength); im.save(out); print(out, *im.size)
