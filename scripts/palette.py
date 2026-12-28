"""Brand colour helpers. The style was approved in emerald #038e43; every other tone is kept at the same distance from the brand colour (OKLCH)."""
import math
BASE = '#038e43'
def rgb(h):
    h = h.lstrip('#'); h = ''.join(c * 2 for c in h) if len(h) == 3 else h
    if len(h) != 6: raise SystemExit(f'not a hex colour: {h}')
    try: return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    except ValueError: raise SystemExit(f'not a hex colour: {h}')
lin = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
gam = lambda c: 12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055
cbrt = lambda v: math.copysign(abs(v) ** (1 / 3), v)
def to_lch(h):
    r, g, b = map(lin, rgb(h))
    l, m, s = (cbrt(v) for v in (.4122214708*r + .5363325363*g + .0514459929*b, .2119034982*r + .6806995451*g + .1073969566*b, .0883024619*r + .2817188376*g + .6299787005*b))
    A, B = 1.9779984951*l - 2.4285922050*m + .4505937099*s, .0259040371*l + .7827717662*m - .8086757660*s
    return .2104542553*l + .7936177850*m - .0040720468*s, math.hypot(A, B), math.atan2(B, A)
def _rgb(L, C, H):
    a, b = C * math.cos(H), C * math.sin(H)
    l, m, s = (L + .3963377774*a + .2158037573*b) ** 3, (L - .1055613458*a - .0638541728*b) ** 3, (L - .0894841775*a - 1.2914855480*b) ** 3
    return 4.0767416621*l - 3.3077115913*m + .2309699292*s, -1.2684380046*l + 2.6097574011*m - .3413193965*s, -.0041960863*l - .7034186147*m + 1.7076147010*s
def to_hex(L, C, H):
    L = min(max(L, 0), 1)
    while C > 0 and any(not -.0005 <= v <= 1.0005 for v in _rgb(L, C, H)): C -= .002   # less colour until it fits the screen range
    return '#' + ''.join(f'{round(gam(min(max(v, 0), 1)) * 255):02x}' for v in _rgb(L, max(C, 0), H))
def shift(tone, brand):
    """tone = a hex from the emerald original -> the matching tone for this brand colour"""
    if brand.lower() == BASE: return tone
    bL, bC, bH = to_lch(BASE); L, C, H = to_lch(tone); nL, nC, nH = to_lch(brand)
    near = max(0, 1 - max(0, L - bL) / (1 - bL))      # pale glass tints stay pale; only the solid tones follow the brand's lightness
    return to_hex(L + (nL - bL) * near, C * nC / bC, nH + H - bH)
def contrast(a, b):
    la, lb = (sum(w * lin(c) for w, c in zip((.2126, .7152, .0722), rgb(x))) for x in (a, b))
    return (max(la, lb) + .05) / (min(la, lb) + .05)
def readable(brand, on, least=3.0):
    """the brand colour, darkened only when small signs on the pale glass would be too weak"""
    L, C, H = to_lch(brand); c = brand
    while contrast(c, on) < least and L > .2: L -= .02; c = to_hex(L, C, H)
    return c
