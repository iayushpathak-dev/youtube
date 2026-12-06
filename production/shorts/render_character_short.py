#!/usr/bin/env python3
"""Render a character Short (GPT / GEMINI / CLAUDE) from a JSON spec.

  python3 production/shorts/render_character_short.py production/week-2/teaser/teaser-29nov.json

Free pipeline: numpy + OpenCV + Pillow + ffmpeg. No AI video generation (brand/characters.md).
- Characters come only from brand/assets/characters/ (hi-res *@4x.png when present).
- Theme "Sticker Stage": warm paper background, halftone dots and a scrolling outlined name in the
  speaker's colour, vector stickers (no emoji), one caption size for the whole video.
- Audio: each voice line is sped up (pitch-safe atempo), silence-trimmed and butted together
  with a short gap, so the video never has dead air. Original synthesized SFX + music bed.
"""
import json, math, os, shutil, subprocess, sys, pathlib, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
def _find_ffmpeg():
    if os.environ.get('FFMPEG_BIN'):
        return os.environ['FFMPEG_BIN']
    for p in sorted(pathlib.Path.home().glob('AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin/ffmpeg.exe')):
        if p.exists():
            return str(p)
    w = shutil.which('ffmpeg')
    if w and 'WindowsApps' not in w:
        return w
    return w or 'ffmpeg'

FFMPEG = _find_ffmpeg()
W, H, FPS, SR = 1080, 1920, 30, 48000
FONT_DISPLAY = str(ROOT / 'brand/fonts/BricolageGrotesque-Variable.ttf')
FONT_TEXT = str(ROOT / 'brand/fonts/SpaceGrotesk-Variable.ttf')

PAPER = (243, 238, 228)
INK = (24, 26, 34)
CAST = {
    'gpt':    {'name': 'GPT',    'color': (18, 150, 140), 'dark': (10, 92, 88)},
    'gemini': {'name': 'GEMINI', 'color': (92, 72, 220),  'dark': (52, 38, 140)},
    'claude': {'name': 'CLAUDE', 'color': (214, 108, 60), 'dark': (140, 62, 30)},
    'santa':  {'name': 'SANTA',  'color': (200, 36, 52),  'dark': (120, 18, 30)},   # host from 4 Dec 2026 (Christmas series)
    'narrator': {'name': 'NARRATOR', 'strip': 'SHOWDOWN', 'color': (58, 62, 84), 'dark': (30, 32, 44)},   # voice-over host, never on screen
}
RIG = {k: v for k, v in json.load(open(ROOT / 'brand/assets/characters/face-rig.json')).items() if not k.startswith('_')}
CAPTION_PX = 66          # the one caption size used everywhere
STICKER_L, STICKER_S = 84, 44   # the two sticker text sizes


# ---------------------------------------------------------------- helpers
@functools.lru_cache(None)
def font(path, size, weight):
    f = ImageFont.truetype(path, size)
    try:
        axes = f.get_variation_axes()
        vals = []
        for a in axes:
            n = a['name'] if isinstance(a['name'], str) else a['name'].decode()
            vals.append(weight if n == 'Weight' else (96 if n.startswith('Optical') else a['default']))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f

def ease_out_back(x, s=1.7):
    x = min(max(x, 0.0), 1.0) - 1
    return 1 + x * x * ((s + 1) * x + s)

def ease_io(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def premul(rgba):
    a = rgba.astype(np.float32) / 255.0
    a[..., :3] *= a[..., 3:4]
    return a

def to_rgba(img):
    return premul(np.array(img.convert('RGBA')))

def blit(dst, spr, cx, cy, scale=1.0, rot=0.0, alpha=1.0, sx=1.0, sy=1.0, anchor=(0.5, 0.5)):
    """Composite premultiplied sprite onto dst (H,W,3 float 0..1). (cx,cy) = anchor position."""
    if alpha <= 0.003 or scale <= 0.01:
        return
    h, w = spr.shape[:2]
    ax, ay = anchor[0] * w, anchor[1] * h
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    kx, ky = scale * sx, scale * sy
    M = np.array([[c * kx, -s * ky, 0], [s * kx, c * ky, 0]], np.float32)
    M[:, 2] = [cx, cy] - M[:, :2] @ np.array([ax, ay], np.float32)
    pts = np.array([[0, 0], [w, 0], [0, h], [w, h]], np.float32) @ M[:, :2].T + M[:, 2]
    x0, y0 = np.floor(pts.min(0)).astype(int); x1, y1 = np.ceil(pts.max(0)).astype(int)
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0:
        return
    M2 = M.copy(); M2[:, 2] -= [x0, y0]
    roi = cv2.warpAffine(spr, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    if alpha < 1: roi = roi * alpha
    d = dst[y0:y1, x0:x1]
    d *= (1 - roi[..., 3:4]); d += roi[..., :3]


# ---------------------------------------------------------------- stickers (vector, no emoji)
def rounded(draw, box, r, **kw):
    draw.rounded_rectangle(box, r, **kw)

def sticker_img(text, fill, fg=(255, 255, 255), size=STICKER_L, icon=None, pad=(34, 18), border=9, radius=None):
    f = font(FONT_DISPLAY, size, 800)
    bb = f.getbbox(text)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    iw = int(size * 0.95) if icon else 0
    gap = int(size * 0.28) if icon else 0
    w = tw + iw + gap + pad[0] * 2; h = max(th, iw) + pad[1] * 2
    m = border + 24
    img = Image.new('RGBA', (w + m * 2, h + m * 2 + 14), (0, 0, 0, 0))
    r = radius if radius is not None else h // 2
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((m - border, m - border + 12, m + w + border, m + h + border + 12), r + border, fill=(20, 18, 30, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    rounded(d, (m - border, m - border, m + w + border, m + h + border), r + border, fill=(255, 255, 255, 255))
    rounded(d, (m, m, m + w, m + h), r, fill=fill + (255,))
    x = m + pad[0]
    if icon:
        draw_icon(d, icon, x, m + (h - iw) // 2, iw, fg)
        x += iw + gap
    d.text((x - bb[0], m + (h - th) // 2 - bb[1]), text, font=f, fill=fg)
    return img

def draw_icon(d, kind, x, y, s, col):
    if kind == 'warn':
        d.polygon([(x + s / 2, y + s * 0.06), (x + s * 0.98, y + s * 0.92), (x + s * 0.02, y + s * 0.92)], fill=col)
        d.rounded_rectangle((x + s * 0.45, y + s * 0.34, x + s * 0.55, y + s * 0.66), 4, fill=(0, 0, 0, 0) if False else (40, 30, 30))
        d.ellipse((x + s * 0.44, y + s * 0.72, x + s * 0.56, y + s * 0.84), fill=(40, 30, 30))
    elif kind == 'check':
        d.line([(x + s * 0.12, y + s * 0.55), (x + s * 0.4, y + s * 0.82), (x + s * 0.9, y + s * 0.2)], fill=col, width=max(6, int(s * 0.16)), joint='curve')
    elif kind == 'bolt':
        d.polygon([(x + s * 0.6, y), (x + s * 0.12, y + s * 0.56), (x + s * 0.45, y + s * 0.56), (x + s * 0.32, y + s),
                   (x + s * 0.88, y + s * 0.4), (x + s * 0.55, y + s * 0.4)], fill=col)
    elif kind == 'cross':
        w = max(6, int(s * 0.16))
        d.line([(x + s * 0.18, y + s * 0.18), (x + s * 0.82, y + s * 0.82)], fill=col, width=w)
        d.line([(x + s * 0.82, y + s * 0.18), (x + s * 0.18, y + s * 0.82)], fill=col, width=w)
    elif kind == 'repeat':
        d.arc((x + s * 0.1, y + s * 0.1, x + s * 0.9, y + s * 0.9), 40, 330, fill=col, width=max(6, int(s * 0.14)))
        d.polygon([(x + s * 0.92, y + s * 0.18), (x + s * 0.92, y + s * 0.52), (x + s * 0.6, y + s * 0.36)], fill=col)
    elif kind == 'doc':
        d.rounded_rectangle((x + s * 0.18, y + s * 0.05, x + s * 0.82, y + s * 0.95), 8, outline=col, width=max(5, int(s * 0.1)))
        for k in range(3):
            yy = y + s * (0.3 + k * 0.2)
            d.line([(x + s * 0.32, yy), (x + s * 0.68, yy)], fill=col, width=max(4, int(s * 0.08)))

def sparkle_img(size, col):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    c = size / 2; r1, r2 = size * 0.48, size * 0.12
    pts = []
    for k in range(8):
        a = math.pi / 4 * k - math.pi / 2
        r = r1 if k % 2 == 0 else r2
        pts.append((c + r * math.cos(a), c + r * math.sin(a)))
    d.polygon(pts, fill=col + (255,))
    return img

def squiggle_img(w, col, thick=9):
    img = Image.new('RGBA', (w, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    pts = [(x, 30 + 16 * math.sin(x / w * math.pi * 4)) for x in range(8, w - 8, 4)]
    d.line(pts, fill=col + (255,), width=thick, joint='curve')
    return img


# ---------------------------------------------------------------- audio
def load_line(path, speed):
    raw = subprocess.run([FFMPEG, '-v', 'error', '-i', str(path), '-af', f'atempo={speed}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    # trim silence (keeps 60 ms pads)
    env = np.convolve(np.abs(a), np.ones(480) / 480, 'same')
    idx = np.where(env > 0.012)[0]
    if len(idx):
        a = a[max(idx[0] - 2880, 0): min(idx[-1] + 2880, len(a))]
    return a

def envelope(a, n_frames):
    hop = SR / FPS; out = np.zeros(n_frames, np.float32)
    for i in range(n_frames):
        seg = a[int(i * hop): int((i + 1) * hop)]
        out[i] = math.sqrt(float(np.mean(seg ** 2))) if len(seg) else 0
    m = out.max() or 1
    out = out / m
    return np.convolve(out, [0.25, 0.5, 0.25], 'same')

def synth_pop():
    t = np.arange(int(SR * 0.09)) / SR
    f = 520 + 900 * t / t[-1]
    return 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38)

def synth_whoosh(dur=0.28):
    n = int(SR * dur); rng = np.random.default_rng(7)
    x = rng.standard_normal(n).astype(np.float32)
    out = np.zeros(n, np.float32); y = 0.0
    for i in range(n):
        k = 0.02 + 0.25 * math.sin(math.pi * i / n)   # sweeping low-pass
        y += k * (x[i] - y); out[i] = y
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return 0.9 * out * env / (np.abs(out).max() + 1e-6)

def synth_bed(dur, bpm=100):
    n = int(SR * dur); out = np.zeros(n, np.float32); beat = 60 / bpm
    t_k = np.arange(int(SR * 0.22)) / SR
    kick = np.sin(2 * np.pi * (48 + 70 * np.exp(-t_k * 30)) * t_k) * np.exp(-t_k * 14)
    rng = np.random.default_rng(3)
    hat = rng.standard_normal(int(SR * 0.035)); hat = np.diff(np.concatenate([[0], hat])) * np.exp(-np.arange(len(hat)) / SR * 140)
    roots = [55.0, 55.0, 65.41, 49.0]   # A, A, C, G (original simple progression)
    t_b = np.arange(int(SR * beat * 0.9)) / SR
    k = 0
    while k * beat < dur:
        s = int(k * beat * SR)
        def add(sig, pos, g):
            e = min(pos + len(sig), n)
            if pos < n: out[pos:e] += g * sig[: e - pos]
        if k % 2 == 0: add(kick, s, 0.9)
        add(hat, s + int(beat * SR / 2), 0.18)
        f0 = roots[(k // 4) % 4]
        bass = (np.sin(2 * np.pi * f0 * t_b) + 0.35 * np.sin(2 * np.pi * 2 * f0 * t_b)) * np.exp(-t_b * 5)
        add(bass, s, 0.35)
        k += 1
    return out / (np.abs(out).max() + 1e-6)


# ---------------------------------------------------------------- scene building blocks
class Assets:
    def __init__(self):
        self.char = {}
        for k in CAST:
            if k == 'narrator': continue
            hi = ROOT / f'brand/assets/characters/{k}@4x.png'
            p = hi if hi.exists() else ROOT / f'brand/assets/characters/{k}.png'
            self.char[k] = Image.open(p).convert('RGBA')
        self.cache = {}

    def face_variant(self, who, mouth, blink):
        """Lip-sync / blink frame drawn on the 4x art (vector mouth shapes, original)."""
        key = ('v', who, mouth, blink)
        if key in self.cache: return self.cache[key]
        im = self.char[who].copy()
        if im.width < 600 or (mouth == 'rest' and not blink):
            self.cache[key] = im; return im
        c = RIG[who]; mx, my = c['m']; w = c['w']
        arr = np.array(im.convert('RGB')).astype(int)
        sx_, sy_ = mx - int(w * 0.2), my + int(w * 0.45)
        skin = tuple(int(v) for v in np.median(arr[sy_ - 6:sy_ + 6, sx_ - 6:sx_ + 6].reshape(-1, 3), 0))
        if mouth != 'rest':
            pm = Image.new('L', im.size, 0); ImageDraw.Draw(pm).ellipse((mx - w * 0.66, my - w * 0.36, mx + w * 0.66, my + w * 0.36), fill=255)
            pm = pm.filter(ImageFilter.GaussianBlur(4))
            base_a = im.split()[3]
            im = Image.composite(Image.new('RGBA', im.size, skin + (255,)), im, pm); im.putalpha(base_a)
            h = w * (0.34 if mouth == 'small' else 0.62); ww = w * (0.62 if mouth == 'small' else 0.78)
            m2 = Image.new('RGBA', (int(w * 2), int(w * 2)), (0, 0, 0, 0)); d2 = ImageDraw.Draw(m2); cx = cy = w
            box = (cx - ww / 2, cy - h / 2, cx + ww / 2, cy + h / 2)
            d2.chord((box[0], box[1] - h * 0.5, box[2], box[3]), 0, 180, fill=(92, 30, 36, 255), outline=(60, 24, 28, 255), width=4)
            if mouth == 'wide':
                d2.chord((cx - ww * 0.32, cy + h * 0.05, cx + ww * 0.32, cy + h * 0.62), 180, 360, fill=(214, 96, 98, 255))
                d2.rectangle((box[0] + ww * 0.14, cy - 2, box[2] - ww * 0.14, cy + h * 0.10), fill=(250, 248, 244, 255))
            m2 = m2.rotate(-c['slant'] * 0.6, resample=Image.BICUBIC)
            im.alpha_composite(m2, (int(mx - w), int(my - w)))
        if blink:
            base_a = im.split()[3]
            for ex, ey in c['eyes']:
                pm = Image.new('L', im.size, 0); ImageDraw.Draw(pm).ellipse((ex - c['erx'], ey - c['ery'], ex + c['erx'], ey + c['ery']), fill=255)
                pm = pm.filter(ImageFilter.GaussianBlur(2))
                im = Image.composite(Image.new('RGBA', im.size, skin + (255,)), im, pm)
                r = c['erx']; ImageDraw.Draw(im).arc((ex - r, ey - r * 0.55, ex + r, ey + r * 0.55), 10, 170, fill=(55, 35, 40, 255), width=5)
            im.putalpha(base_a)
        self.cache[key] = im; return im

    def char_sprite(self, who, height, mouth='rest', blink=False):
        key = ('c', who, height, mouth, blink)
        if key not in self.cache:
            im = self.face_variant(who, mouth, blink)
            w = int(im.width * height / im.height)
            im = im.resize((w, height), Image.LANCZOS)
            self.cache[key] = to_rgba(im)
        return self.cache[key]

    def get(self, key, fn):
        if key not in self.cache:
            self.cache[key] = fn()
        return self.cache[key]


def make_xmas_background(who):
    """Christmas night stage: navy sky, speaker-colour glow, stars, snowy hills (static part)."""
    col = np.array(CAST[who]['color'] if who != 'narrator' else (200, 150, 30), np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    top = np.array((10, 18, 44), np.float32) / 255; bot = np.array((28, 52, 98), np.float32) / 255
    g = (yy / H)[..., None]
    bg = top * (1 - g) + bot * g
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.55) / H) ** 2)
    wash = np.clip(1 - d * 1.8, 0, 1)[..., None] ** 1.5
    bg = bg * (1 - 0.45 * wash) + col * 0.45 * wash
    rng = np.random.default_rng(11)
    for _ in range(140):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.7), rng.uniform(1.0, 2.6)
        cv2.circle(bg, (int(x), int(y)), int(r), (0.9, 0.92, 1.0), -1, cv2.LINE_AA)
    snow = np.array((0.93, 0.95, 1.0), np.float32)
    for cx, cy, rx, ry, sh in [(200, 2050, 900, 330, 0.88), (900, 2080, 800, 300, 0.95)]:
        m = np.zeros((H, W), np.float32); cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (9, 9), 0)[..., None]
        bg = bg * (1 - m) + snow * sh * m
    return np.clip(bg, 0, 1)

_SNOW = np.random.default_rng(5).uniform(0, 1, (170, 4))
def draw_xmas_fx(frame, tt):
    """Falling snow + twinkling string lights, drawn every frame."""
    for i, (u, v, sz, sp) in enumerate(_SNOW):
        y = ((v * H + tt * (90 + 160 * sp)) % (H + 40)) - 20
        x = (u * W + 40 * math.sin(tt * (0.6 + sp) + i)) % W
        r = 2 + 5 * sz
        cv2.circle(frame, (int(x), int(y)), int(r), (0.96, 0.97, 1.0), -1, cv2.LINE_AA)
    pts = [(int(x), int(232 + 46 * math.sin(x / W * math.pi * 3))) for x in range(-20, W + 40, 20)]
    cv2.polylines(frame, [np.array(pts, np.int32)], False, (0.12, 0.16, 0.14), 4, cv2.LINE_AA)
    cols = [(0.95, 0.22, 0.26), (0.25, 0.85, 0.45), (1.0, 0.78, 0.2), (0.35, 0.65, 1.0)]
    for k, x in enumerate(range(20, W, 72)):
        y = int(232 + 46 * math.sin(x / W * math.pi * 3)) + 16
        on = 0.55 + 0.45 * math.sin(tt * 5 + k * 1.7)
        c = cols[k % 4]
        cv2.circle(frame, (x, y + 6), 30, tuple(v * 0.35 * on for v in c), -1, cv2.LINE_AA) if on > 0.6 else None
        cv2.ellipse(frame, (x, y + 4), (9, 14), 0, 0, 360, tuple(min(1, v * (0.6 + 0.6 * on)) for v in c), -1, cv2.LINE_AA)

def coal_img(size=120):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(size * 0.18, size * 0.40), (size * 0.40, size * 0.15), (size * 0.72, size * 0.22), (size * 0.88, size * 0.52), (size * 0.70, size * 0.85), (size * 0.30, size * 0.82), (size * 0.10, size * 0.60)]
    d.polygon(pts, fill=(34, 34, 40, 255), outline=(10, 10, 14, 255))
    d.polygon([pts[1], pts[2], (size * 0.55, size * 0.45)], fill=(70, 70, 82, 255))
    d.ellipse((size * 0.30, size * 0.30, size * 0.42, size * 0.40), fill=(255, 120, 60, 200))
    return im

def synth_thud():
    t = np.arange(int(SR * 0.35)) / SR
    return 0.9 * np.sin(2 * np.pi * (70 + 40 * np.exp(-t * 20)) * t) * np.exp(-t * 11)

def make_background(who, theme=None, banned=None):
    if theme == 'xmas':
        return make_xmas_background(who)
    if theme == 'game':
        return make_game_background(who, banned)
    col = np.array(CAST[who]['color'], np.float32) / 255
    paper = np.array(PAPER, np.float32) / 255
    bg = np.ones((H, W, 3), np.float32) * paper
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # soft colour wash behind the speaker
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.42) / H) ** 2)
    wash = np.clip(1 - d * 1.9, 0, 1)[..., None] ** 1.6
    bg = bg * (1 - 0.20 * wash) + col * 0.20 * wash
    # halftone dots, bigger toward the bottom corners
    dots = np.zeros((H, W), np.float32); step = 34
    rad = (0.10 + 0.32 * np.clip((d - 0.25) * 1.6, 0, 1))
    gy, gx = (yy % step) - step / 2, (xx % step) - step / 2
    cy_idx = (yy // step) % 2 == 1
    gx = np.where(cy_idx, ((xx + step / 2) % step) - step / 2, gx)
    dots = (np.sqrt(gx ** 2 + gy ** 2) < rad * step).astype(np.float32)
    dots = cv2.GaussianBlur(dots, (3, 3), 0)[..., None]
    bg = bg * (1 - 0.10 * dots) + col * 0.10 * dots
    return bg

def make_game_background(who, banned=None):
    """Game-show theme: dark stage, strong colour spotlight, faint crossed-out banned letter."""
    col = np.array(CAST[who]['color'] if who != 'narrator' else (200, 150, 30), np.float32) / 255
    base = np.array((20, 22, 34), np.float32) / 255
    bg = np.ones((H, W, 3), np.float32) * base
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.55) / H) ** 2)
    wash = np.clip(1 - d * 1.7, 0, 1)[..., None] ** 1.4
    bg = bg * (1 - 0.55 * wash) + col * 0.55 * wash
    # light rays from the top
    ang = np.arctan2(xx - W / 2, yy + 300)
    rays = (np.sin(ang * 22) > 0.55).astype(np.float32)
    rays = cv2.GaussianBlur(rays, (31, 31), 0)[..., None] * np.clip(1 - yy / H, 0, 1)[..., None]
    bg = bg + 0.06 * rays
    if banned:
        img = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(img)
        f = font(FONT_DISPLAY, 900, 800)
        bb = f.getbbox(banned)
        cx, cy = W / 2, H * 0.60
        dr.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), banned, font=f, fill=255)
        r = 470
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=255, width=60)
        dx = r * 0.707
        dr.line((cx - dx, cy - dx, cx + dx, cy + dx), fill=255, width=60)
        m = np.asarray(img, np.float32)[..., None] / 255
        red = np.array((230, 60, 70), np.float32) / 255
        bg = bg * (1 - 0.10 * m) + red * 0.10 * m
    return np.clip(bg, 0, 1)

def name_strip(who, size=270):
    f = font(FONT_DISPLAY, size, 800)
    word = (CAST[who].get('strip', CAST[who]['name']) + '  ') * 6
    bb = f.getbbox(word)
    img = Image.new('RGBA', (bb[2] + 40, bb[3] + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    col = CAST[who]['color']
    d.text((20 - bb[0], 20 - bb[1]), word, font=f, fill=(0, 0, 0, 0), stroke_width=5, stroke_fill=col + (70,))
    return to_rgba(img)

def caption_img(words, active, who, max_w=770):
    f = font(FONT_TEXT, CAPTION_PX, 700)
    space = f.getlength(' ')
    lines, cur, cw = [], [], 0
    for i, wd in enumerate(words):
        ww = f.getlength(wd)
        if cur and cw + space + ww > max_w:
            lines.append(cur); cur, cw = [], 0
        cur.append(i); cw += (space if cw else 0) + ww
    if cur: lines.append(cur)
    lh = int(CAPTION_PX * 1.22); padx, pady = 44, 30
    width = int(max(sum(f.getlength(words[i]) for i in ln) + space * (len(ln) - 1) for ln in lines)) + padx * 2
    height = lh * len(lines) + pady * 2
    m = 30
    img = Image.new('RGBA', (width + m * 2, height + m * 2 + 12), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((m, m + 12, m + width, m + height + 12), 40, fill=(20, 18, 30, 60))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((m, m, m + width, m + height), 40, fill=(255, 255, 255, 250))
    col = CAST[who]['color']
    asc = f.getbbox('Hg')[1]
    for li, ln in enumerate(lines):
        lw = sum(f.getlength(words[i]) for i in ln) + space * (len(ln) - 1)
        x = m + (width - lw) / 2; y = m + pady + li * lh
        for i in ln:
            ww = f.getlength(words[i])
            if i == active:
                d.rounded_rectangle((x - 7, y + 4, x + ww + 7, y + lh - 6), 14, fill=col + (255,))
                d.text((x, y + (lh - CAPTION_PX) / 2 - asc + 4), words[i], font=f, fill=(255, 255, 255))
            else:
                d.text((x, y + (lh - CAPTION_PX) / 2 - asc + 4), words[i], font=f, fill=INK if i < active or active < 0 else (INK[0], INK[1], INK[2]))
            x += ww + space
    return img


def chunk_img(words, active, who):
    f = font(FONT_DISPLAY, 96, 800); sp = f.getlength(' ')
    ws = [w.upper() for w in words]; tw = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
    if tw > 980:
        f = font(FONT_DISPLAY, int(96 * 980 / tw), 800); sp = f.getlength(' '); tw = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
    img = Image.new('RGBA', (int(tw) + 60, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x = 30; asc = f.getbbox('Hg')[1]
    for k, w in enumerate(ws):
        col = (255, 214, 60) if k == active else (255, 255, 255)
        d.text((x, 40 - asc), w, font=f, fill=col, stroke_width=10, stroke_fill=(16, 18, 30))
        x += f.getlength(w) + sp
    return img

def mouth_track(env):
    """Envelope -> mouth states with hysteresis (rest/small/wide), min hold 2 frames."""
    out, cur, hold = [], 'rest', 0
    for i, e in enumerate(env):
        want = 'rest' if e < 0.13 else ('small' if e < 0.48 else 'wide')
        if want == 'wide' and i % 5 == 4: want = 'small'      # syllable variety
        if want != cur and hold <= 0:
            cur, hold = want, 2
        hold -= 1; out.append(cur)
    return out

def blinking(who, tt):
    period = {'gpt': 3.1, 'gemini': 3.7, 'claude': 2.9, 'santa': 3.4}[who]
    ph = (tt + {'gpt': 0.4, 'gemini': 1.3, 'claude': 2.0, 'santa': 0.9}[who]) % period
    return ph < 0.11

def screenshot_card(p):
    im = Image.open(ROOT / p['path']).convert('RGB')
    if p.get('crop'): im = im.crop(tuple(p['crop']))
    w = p.get('w', 960); h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    b, m = 12, 30
    out = Image.new('RGBA', (w + 2 * (b + m), h + 2 * (b + m) + 14), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((m, m + 14, m + w + 2 * b, m + h + 2 * b + 14), 28, fill=(20, 18, 30, 70))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((m, m, m + w + 2 * b, m + h + 2 * b), 28, fill=(255, 255, 255))
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), 18, fill=255)
    out.paste(im, (m + b, m + b), mask)
    if p.get('label'):
        tag = sticker_img(p['label'], CAST[p.get('label_who', 'narrator')]['color'], size=30, pad=(18, 6), border=5)
        out.alpha_composite(tag, (m + 10, 0)) if tag.width < out.width else None
    return out

def _pick_font(candidates, fallback):
    for p in candidates:
        if pathlib.Path(p).exists():
            return p
    return fallback

def terminal_card(lines, red=''):
    mono = _pick_font(['/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 'C:/Windows/Fonts/consolab.ttf'], FONT_TEXT)
    f = ImageFont.truetype(mono, 46)
    fb = ImageFont.truetype(mono, 150)
    w, pad = 900, 40
    hs = [62 if not l.startswith('!') else 170 for l in lines]
    h = sum(hs) + pad * 2 + 50
    m = 30
    out = Image.new('RGBA', (w + 2 * m, h + 2 * m + 14), (0, 0, 0, 0))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((m, m + 14, m + w, m + h + 14), 30, fill=(20, 18, 30, 80))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((m - 9, m - 9, m + w + 9, m + h + 9), 38, fill=(255, 255, 255))
    d.rounded_rectangle((m, m, m + w, m + h), 30, fill=(22, 24, 32))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((m + 30 + i * 34, m + 22, m + 52 + i * 34, m + 44), fill=c)
    y = m + pad + 30
    for l, hh in zip(lines, hs):
        if l.startswith('!'):
            d.text((m + pad, y), l[1:], font=fb, fill=(255, 84, 96))
        else:
            d.text((m + pad, y), l, font=f, fill=(140, 230, 160) if l.startswith('$') else (230, 232, 240))
        y += hh
    return out


EMOJI_FONT = _pick_font(['/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 'C:/Windows/Fonts/seguiemj.ttf'], '')

def _is_emoji(ch):
    o = ord(ch)
    return o >= 0x1F000 or 0x2600 <= o <= 0x27BF or o in (0x2764, 0x2B50, 0x2705)

def _draw_rich(img, xy, text, f, fill, hl=None, hl_fill=(255, 70, 86)):
    """Draw text with color-emoji support; letters in `hl` (lower-case set) drawn red with a red underline."""
    d = ImageDraw.Draw(img); x, y = xy
    asc = f.getbbox('Hg')[3]
    ef = ImageFont.truetype(EMOJI_FONT, 109) if EMOJI_FONT and pathlib.Path(EMOJI_FONT).exists() else None
    for ch in text:
        if ch in ('️', '‍'):
            continue
        if _is_emoji(ch):
            if ef is None:
                continue
            em = Image.new('RGBA', (140, 140), (0, 0, 0, 0))
            ImageDraw.Draw(em).text((0, 0), ch, font=ef, embedded_color=True)
            bb = em.getbbox()
            if bb:
                em = em.crop(bb); sz = int(asc * 1.05)
                em = em.resize((max(1, int(em.width * sz / em.height)), sz), Image.LANCZOS)
                img.alpha_composite(em, (int(x), int(y + 2)))
                x += em.width + 6
            continue
        if 0x0400 <= ord(ch) <= 0x04FF:   # Cyrillic lookalike: draw with a font that has it, mark it blue
            cyr = _pick_font(['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf'], FONT_TEXT)
            cf = ImageFont.truetype(cyr, int(f.size * 0.92))
            w = cf.getlength(ch); blue = (50, 90, 220)
            d.rounded_rectangle((x - 3, y - 2, x + w + 3, y + asc + 10), 8, fill=(220, 230, 255))
            d.text((x, y + 4), ch, font=cf, fill=blue)
            d.rectangle((x - 2, y + asc + 6, x + w + 2, y + asc + 11), fill=blue)
            x += w; continue
        w = f.getlength(ch)
        if hl and ch.lower() in hl:
            d.rounded_rectangle((x - 3, y - 2, x + w + 3, y + asc + 10), 8, fill=(255, 220, 224))
            d.text((x, y), ch, font=f, fill=hl_fill)
            d.rectangle((x - 2, y + asc + 6, x + w + 2, y + asc + 11), fill=hl_fill)
        else:
            d.text((x, y), ch, font=f, fill=fill)
        x += w
    return x

def chat_card(q, a, who, hl=None):
    """Chat screenshot-style card: the question (user bubble) and the AI's real reply (AI bubble)."""
    fq = font(FONT_TEXT, 44, 600); fa = font(FONT_TEXT, 66, 700)
    W0 = 960; pad = 34
    col = CAST[who]['color']
    def wrap(t, f, maxw):
        words, lines, cur = t.split(' '), [], ''
        for wd in words:
            tr = (cur + ' ' + wd).strip()
            if f.getlength(tr) + 60 * sum(_is_emoji(c) for c in tr) * 0.6 > maxw and cur:
                lines.append(cur); cur = wd
            else:
                cur = tr
        lines.append(cur); return lines
    ql = wrap(q, fq, W0 - 260); al = wrap(a, fa, W0 - 120)
    qh = len(ql) * 58 + 2 * 22; ah = len(al) * 84 + 2 * 30
    H0 = qh + ah + 3 * pad + 76
    img = Image.new('RGBA', (W0 + 40, H0 + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 34, 20 + W0, 34 + H0), 40, fill=(20, 18, 30, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((12, 12, 28 + W0, 28 + H0), 44, fill=(255, 255, 255))
    d.rounded_rectangle((20, 20, 20 + W0, 20 + H0), 38, fill=(18, 19, 26))
    # user bubble (right)
    qw = max(fq.getlength(l) for l in ql) + 2 * 30
    x1 = 20 + W0 - pad; x0 = x1 - qw; y0 = 20 + pad
    d.rounded_rectangle((x0, y0, x1, y0 + qh), 30, fill=(52, 54, 66))
    for i, l in enumerate(ql):
        d.text((x0 + 30, y0 + 22 + i * 58), l, font=fq, fill=(236, 238, 245))
    # AI bubble (left)
    y1 = y0 + qh + pad + 56
    d.rounded_rectangle((20 + pad, y1, 20 + W0 - pad, y1 + ah), 32, fill=(255, 255, 255))
    d.rounded_rectangle((20 + pad, y1, 20 + pad + 14, y1 + ah), 7, fill=col)
    tag = sticker_img(CAST[who]['name'], col, size=30, pad=(16, 6), border=5)
    img.alpha_composite(tag, (20 + pad - 6, y1 - 40))
    for i, l in enumerate(al):
        _draw_rich(img, (20 + pad + 46, y1 + 30 + i * 84), l, fa, INK, hl=hl)
    return img

def receipt_card(title, items, total_text, who='santa', bad=False):
    """Shopping receipt card: itemised list with rupee prices and total badge."""
    ft = font(FONT_DISPLAY, 40, 800)
    fi = font(FONT_TEXT, 38, 700)
    fw = font(FONT_DISPLAY, 44, 800)
    W0 = 900
    pad = 34
    rh = 62
    H0 = 100 + len(items) * rh + 110
    img = Image.new('RGBA', (W0 + 40, H0 + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 34, 20 + W0, 34 + H0), 34, fill=(14, 16, 26, 95))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((12, 12, 28 + W0, 28 + H0), 40, fill=(255, 255, 255))
    d.rounded_rectangle((20, 20, 20 + W0, 20 + H0), 34, fill=(248, 245, 236))
    col = CAST[who]['color']
    d.rounded_rectangle((20, 20, 20 + W0, 108), 28, fill=col)
    d.text((20 + pad, 40), title, font=ft, fill=(255, 255, 255))
    y = 132
    for name, price in items:
        d.text((20 + pad, y), name, font=fi, fill=INK)
        d.text((20 + W0 - pad, y), price, font=fi, fill=col, anchor='ra')
        d.line([(20 + pad, y + 50), (20 + W0 - pad, y + 50)], fill=(220, 215, 204), width=2)
        y += rh
    tot_col = (220, 50, 64) if bad else (32, 158, 78)
    d.rounded_rectangle((20 + pad, y + 12, 20 + W0 - pad, y + 86), 20, fill=tot_col)
    d.text((20 + W0 / 2, y + 49), total_text, font=fw, fill=(255, 255, 255), anchor='mm')
    return img


def stats_img(stats, who, p):
    f = font(FONT_TEXT, 34, 700); col = CAST[who]['color']
    rows = len(stats); w, rh = 460, 70; h = rows * rh + 40
    img = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 42, 30 + w, 42 + h), 30, fill=(20, 18, 30, 60))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(img); d.rounded_rectangle((22, 22, 38 + w, 38 + h), 36, fill=(255, 255, 255)); d.rounded_rectangle((30, 30, 30 + w, 30 + h), 30, fill=INK)
    for i, (lab, val) in enumerate(stats):
        y = 50 + i * rh
        d.text((56, y), lab, font=f, fill=(255, 255, 255))
        bx0, bx1, by = 56, 30 + w - 26, y + 42
        d.rounded_rectangle((bx0, by, bx1, by + 14), 7, fill=(70, 72, 84))
        q = min(max(p * 1.6 - i * 0.25, 0), 1)
        frac = (val / 10 if isinstance(val, (int, float)) else (0.5 + 0.45 * math.sin(p * 40))) * q
        if frac > 0.02: d.rounded_rectangle((bx0, by, bx0 + (bx1 - bx0) * min(frac, 1.0), by + 14), 7, fill=col)
        txt = (str(val) if not isinstance(val, (int, float)) else (f'{int(round(val * q))}' if val <= 10 else f'{int(round(val * q))}'))
        d.text((bx1, y), txt, font=f, fill=col, anchor='ra')
    return img

# ---------------------------------------------------------------- main render
def main():
    spec_path = pathlib.Path(sys.argv[1]); spec = json.load(open(spec_path))
    out_dir = ROOT / 'out' / spec['id']; out_dir.mkdir(parents=True, exist_ok=True)
    speed, gap, lead, tail = spec.get('speed', 1.0), spec.get('gap', 0.1), spec.get('lead', 0.1), spec.get('tail', 0.8)

    # --- audio timeline
    lines = spec['lines']; t = lead
    for ln in lines:
        a = load_line(ROOT / ln['audio'] if not ln['audio'].startswith('/') else ln['audio'], speed)
        ln['_a'] = a; ln['start'] = t; ln['dur'] = len(a) / SR; t += ln['dur'] + gap
    total = t - gap + tail
    nF = int(math.ceil(total * FPS))
    mix_voice = np.zeros(int(total * SR) + SR, np.float32)
    for ln in lines:
        s = int(ln['start'] * SR); mix_voice[s:s + len(ln['_a'])] += ln['_a']
        ln['_env'] = envelope(ln['_a'], int(math.ceil(ln['dur'] * FPS)) + 2)
        ln['_mouth'] = mouth_track(ln['_env'])
        words = ln['caption'].split()
        weights = np.array([len(wd.strip('.,!?')) + 2 for wd in words], np.float32)
        speak = ln['dur'] - 0.12
        cum = np.concatenate([[0], np.cumsum(weights)]) / weights.sum() * speak + ln['start'] + 0.06
        ln['_words'] = words; ln['_wt'] = cum
    sfx = np.zeros_like(mix_voice)
    pop, whoosh = synth_pop(), synth_whoosh()
    def add_sfx(sig, t0, g):
        s = int(t0 * SR); e = min(s + len(sig), len(sfx))
        if 0 <= s < len(sfx): sfx[s:e] += g * sig[: e - s]

    A = Assets()
    bgs = {k: make_background(k, spec.get('theme'), spec.get('banned')) for k in CAST}
    strips = {k: name_strip(k) for k in CAST}

    shakes = []
    # --- precompute props timing
    for i, ln in enumerate(lines):
        if i > 0 and not ln.get('cont'): add_sfx(whoosh, ln['start'] - 0.16, 0.35)
        for p in ln.get('props', []):
            if 'until_word' in p:
                p['_tu'] = float(ln['_wt'][p['until_word']]) + p.get('until_delay', 0.0)
            if 'at_word' in p:
                p['_t'] = float(ln['_wt'][p['at_word']]) + p.get('delay', 0.0)
            else:
                p['_t'] = ln['start'] + p.get('at', 0.0) * ln['dur']
            if p['type'] == 'coal_drop':
                add_sfx(synth_thud(), p['_t'] + 0.3, 0.55); shakes.append(p['_t'] + 0.3)
            elif p.get('sfx', 'pop') == 'pop':
                add_sfx(pop, p['_t'], 0.28)

    def scene_at(tt):
        k = 0
        for i, ln in enumerate(lines):
            if tt >= ln['start'] - gap / 2: k = i
        return k

    ff = subprocess.Popen([FFMPEG, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-tune', 'animation',
                           str(out_dir / 'video.mp4')], stdin=subprocess.PIPE)

    header = A.get('header', lambda: to_rgba(sticker_img(spec['header'], (250, 196, 40), fg=INK, size=STICKER_S - 8, pad=(26, 12), border=6) if spec.get('theme') == 'game' else sticker_img(spec['header'], INK, size=STICKER_S - 8, pad=(26, 12), border=6)))
    TRANS = 0.18

    def render_scene(i, tt, frame):
        ln = lines[i]; who = ln['who']; col = CAST[who]['color']
        frame[:] = bgs[ln.get('bg', ln.get('show', who))]
        lt = tt - ln['start']
        # scrolling outlined names (two rows, opposite directions)
        st = strips[ln.get('bg', ln.get('show', who))]
        off = (tt * 90) % (st.shape[1] / 6)
        if not (i == 0 and lt < spec.get('hook_clean', 0)) and not spec.get('minimal'):
            blit(frame, st, -off, 300, anchor=(0, 0))
            blit(frame, st, -(st.shape[1] / 6) + off - 200, 1080, anchor=(0, 0))
        if spec.get('theme') == 'xmas':
            draw_xmas_fx(frame, tt)
        fi = int(max(lt, 0) * FPS)
        env = float(ln['_env'][min(max(fi, 0), len(ln['_env']) - 1)]) if 0 <= lt <= ln['dur'] else 0.0

        clean = i == 0 and lt < spec.get('hook_clean', 0)
        show = ln.get('show', who)
        mouth = ln['_mouth'][min(max(fi, 0), len(ln['_mouth']) - 1)] if 0 <= lt <= ln['dur'] else 'rest'
        if clean and not spec.get('hook_show_char'):
            pass
        elif ln['shot'] in ('solo', 'intro'):
            hgt = ln.get('h', 1700 if ln['shot'] == 'solo' else 2500)
            spr = A.char_sprite(show, hgt, mouth if show == who else 'rest', blinking(show, tt))
            if show != who: env = 0.0
            push = 1.0 + 0.035 * ease_io(lt / max(ln['dur'], 0.1))
            breathe = 0.006 * math.sin(tt * 2 * math.pi * 0.55)
            sy = 1 + 0.018 * env + breathe; sx = 1 - 0.008 * env
            shake = ln.get('shake', 0) * math.sin(tt * 55) * (1 if lt < 0.6 else 0)
            x = W * ln.get('x', 0.5) + shake
            # floor shadow
            sh = A.get(('shadow', who), lambda: to_rgba(Image.new('RGBA', (1, 1))))
            cv2.ellipse(frame, (int(x), 1845), (300, 46), 0, 0, 360, tuple(float(v) for v in (np.array(PAPER) / 255 * 0.86)), -1, cv2.LINE_AA)
            sway = 1.6 * env * math.sin(tt * 4.2)
            if ln['shot'] == 'intro':
                slide = 0 if ln.get('cont') else (1 - ease_io(lt / 0.35)) * 160 * (1 if ln.get('x', 0.5) < 0.5 else -1)
                blit(frame, spr, x - slide, 2560 - 20 * env, scale=push, sx=sx, sy=sy, rot=sway, anchor=(0.5, 0.94))
            else:
                blit(frame, spr, x, ln.get('foot', 1900) - 26 * env, scale=push, sx=sx, sy=sy, rot=sway, anchor=(0.5, 0.94))
        else:  # wide: all three
            order = [('gemini', 0.5, 0), ('gpt', 0.215, -3), ('claude', 0.785, 3)]   # GEMINI behind, so her tablet never covers a face
            for k2, (wk, fx, rot) in enumerate(order):
                spr = A.char_sprite(wk, 1060 if wk != 'gemini' else 1020, mouth if wk == who else 'rest', blinking(wk, tt))
                pop_in = ease_out_back((lt - k2 * 0.12) / 0.35) if ln.get('pop', True) else 1.0
                talk = env if wk == who else 0
                b = 0.006 * math.sin(tt * 2 * math.pi * 0.55 + k2)
                blit(frame, spr, W * fx, (1800 if wk != 'gemini' else 1740) - 20 * talk, scale=0.9 + 0.1 * pop_in, sy=1 + b + 0.015 * talk, alpha=min(1, pop_in + 0.0), anchor=(0.5, 0.97))

        # decor sparkles near speaker (gentle float)
        for j, (dx, dy, sz) in enumerate([] if clean else [(0.12, 0.30, 70), (0.86, 0.36, 54), (0.80, 0.62, 40), (0.16, 0.66, 46)]):
            sp = A.get(('spark', who, sz), lambda: to_rgba(sparkle_img(sz, col if j % 2 == 0 else (255, 255, 255))))
            blit(frame, sp, W * dx, H * dy + 12 * math.sin(tt * 2.2 + j), rot=tt * 40 * (1 if j % 2 else -1), alpha=0.9)

        # props
        for p in ln.get('props', []):
            pt = tt - p['_t']
            if pt < 0:
                continue
            if 'until' in p and lt > p['until']:
                continue
            if '_tu' in p and tt > p['_tu']:
                continue
            if '_after' in p:
                if lt < p['_after']: continue
                pt = lt - p['_after']
            k = ease_out_back(pt / 0.32)
            if p['type'] == 'sticker':
                img = A.get(('st', p['text'], tuple(p.get('fill', ())), tuple(p.get('fg', ())), p.get('size', 'L'), p.get('icon'), who), lambda: to_rgba(sticker_img(
                    p['text'], tuple(p['fill']) if 'fill' in p else col, fg=tuple(p.get('fg', (255, 255, 255))),
                    size=STICKER_L if p.get('size', 'L') == 'L' else STICKER_S, icon=p.get('icon'))))
                wob = 1.5 * math.sin(tt * 3 + p['_t'])
                blit(frame, img, W * p['x'], H * p['y'], scale=k * p.get('scale', 1.0), rot=p.get('rot', 0) + wob)
            elif p['type'] == 'traps':
                for n in range(5):
                    kk = ease_out_back((pt - n * 0.13) / 0.3)
                    if kk <= 0: continue
                    img = A.get(('trap', n), lambda: to_rgba(sticker_img(str(n + 1), (250, 196, 40), fg=INK, size=STICKER_L, icon='warn', pad=(26, 14), radius=26)))
                    blit(frame, img, W * (0.14 + n * 0.18), H * p['y'] + (n % 2) * 40, scale=kk * 0.62, rot=(-6, 4, -3, 6, -4)[n])
            elif p['type'] == 'checklist':
                items = p['items']
                for n, txt in enumerate(items):
                    kk = ease_out_back((pt - n * 0.28) / 0.3)
                    if kk <= 0: continue
                    img = A.get(('chk', txt, who), lambda: to_rgba(sticker_img(txt, (255, 255, 255), fg=INK, size=STICKER_S, icon='check', radius=22)))
                    blit(frame, img, W * p['x'], H * p['y'] + n * 120, scale=kk, rot=(-2, 2, -1)[n % 3], anchor=(0.5, 0.5))
            elif p['type'] == 'coal_drop':
                # falls straight into the AI's number cell on the coal board, then fades as the number updates
                col_x = W / 2 + (p['slot'] - 1) * 273
                land = H * p.get('y', 0.62) + p.get('land_dy', 57)
                fall = min(pt / 0.3, 1.0)
                if fall < 1:
                    yy_, al = -120 + (land + 120) * (fall ** 2), 1.0
                else:
                    yy_, al = land, max(0.0, 1 - (pt - 0.3) / 0.3)
                if al > 0:
                    cimg = A.get(('coal',), lambda: to_rgba(coal_img(110)))
                    blit(frame, cimg, col_x, yy_, rot=pt * 300 if fall < 1 else 0, alpha=al)
                if fall >= 1 and pt < 0.9:
                    k2 = (pt - 0.3) / 0.6
                    plus = A.get(('plus1',), lambda: to_rgba(sticker_img('+1 COAL', (24, 26, 34), size=STICKER_S - 6, pad=(18, 8), border=5)))
                    blit(frame, plus, col_x + 95, land - 60 - 40 * k2, alpha=max(0, 1 - k2))
            elif p['type'] == 'scoreboard':
                vals = tuple(p.get('values', [0, 0, 0]))
                img = A.get(('score', vals, p.get('title')), lambda: to_rgba(scoreboard_img(vals, p.get('title'))))
                blit(frame, img, W / 2, H * p['y'], scale=k)
            elif p['type'] == 'screenshot':
                img = A.get(('shot', p['path'], tuple(p.get('crop', ())), p.get('w', 960), p.get('label')), lambda: to_rgba(screenshot_card(p)))
                blit(frame, img, W * p['x'], H * p['y'], scale=k, rot=p.get('rot', 0))
            elif p['type'] == 'chat':
                hl_val = p.get('hl')
                hl_key = tuple(hl_val) if isinstance(hl_val, list) else hl_val
                img = A.get(('chat', p['q'], p['a'], p.get('who', who), hl_key), lambda: to_rgba(chat_card(p['q'], p['a'], p.get('who', who), set(hl_val) if hl_val else None)))
                blit(frame, img, W * p.get('x', 0.5), H * p.get('y', 0.25), scale=k * p.get('scale', 1.0), rot=p.get('rot', 0))
            elif p['type'] == 'receipt':
                items_key = tuple(tuple(x) for x in p['items'])
                img = A.get(('rcpt', p['title'], items_key, p['total'], p.get('who', who), p.get('bad', False)),
                            lambda: to_rgba(receipt_card(p['title'], p['items'], p['total'], p.get('who', who), p.get('bad', False))))
                blit(frame, img, W * p.get('x', 0.5), H * p.get('y', 0.26), scale=k * p.get('scale', 0.92), rot=p.get('rot', 0))
            elif p['type'] == 'terminal':
                img = A.get(('term', tuple(p['lines'])), lambda: to_rgba(terminal_card(p['lines'], p.get('red', ''))))
                blit(frame, img, W * p['x'], H * p['y'], scale=k * p.get('scale', 1.0), rot=p.get('rot', 0))
            elif p['type'] == 'intro':
                c2 = CAST[p['char']]
                pl = A.get(('pl', p['player']), lambda: to_rgba(sticker_img(f"PLAYER {p['player']}", INK, size=STICKER_S - 4, pad=(24, 10), border=6)))
                blit(frame, pl, W * p['x'], H * p['y'] - 120, scale=ease_out_back(pt / 0.25), rot=-3)
                big = A.get(('big', p['char']), lambda: to_rgba(sticker_img(c2['name'], c2['color'], size=128, pad=(46, 14), border=12)))
                slam = 1 + 0.6 * (1 - ease_io((pt - 0.05) / 0.22)) if pt < 0.27 else 1.0
                shake = 7 * math.sin(pt * 70) * max(0, 1 - pt / 0.4)
                blit(frame, big, W * p['x'] + shake, H * p['y'], scale=slam * 0.9, rot=-4, alpha=min(1, max(pt, 0) / 0.08))
                q = min(max((pt - 0.35) / 1.2, 0), 1); qk = round(q * 24) / 24
                st = A.get(('stats', p['char'], qk, int(pt * 12) if any(not isinstance(v, (int, float)) for _, v in p['stats']) else 0),
                           lambda: to_rgba(stats_img(p['stats'], p['char'], qk if qk < 1 else 1.0)))
                if pt > 0.3: blit(frame, st, W * p['x'], H * p['y'] + 250, scale=ease_out_back((pt - 0.3) / 0.3), rot=2)

        # name tag
        if not clean and ln['shot'] != 'intro' and show != 'narrator' and not any(pp['type'] in ('chat', 'receipt') for pp in ln.get('props', [])):
            tag = A.get(('tag', show), lambda: to_rgba(sticker_img(CAST[show]['name'], CAST[show]['color'], size=STICKER_S + 8, pad=(28, 12), border=7)))
            kt = ease_out_back(lt / 0.3)
            tx = 96 if ln.get('x', 0.5) >= 0.5 else W - 96
            blit(frame, tag, tx, 300, scale=kt, rot=-4, anchor=(0 if tx < W / 2 else 1, 0.5))

        # caption
        if ln.get('caption') and not clean and spec.get('caption_mode') == 'chunk':
            wt = ln['_wt']; act = int(np.searchsorted(wt, tt, 'right') - 1)
            if tt < ln['start'] + ln['dur'] + gap:
                act = min(max(act, 0), len(ln['_words']) - 1); n0 = (act // 3) * 3
                cimg = A.get(('chunk', id(ln), n0, act), lambda: to_rgba(chunk_img(ln['_words'][n0:n0 + 3], act - n0, who)))
                blit(frame, cimg, W / 2, ln.get('cap_y', 1560), scale=1.0 + 0.04 * max(0, 1 - (tt - wt[act]) / 0.12))
        elif ln.get('caption') and not clean:
            wt = ln['_wt']; act = int(np.searchsorted(wt, tt, 'right') - 1)
            act = min(max(act, 0), len(ln['_words']) - 1) if tt < ln['start'] + ln['dur'] + gap else -1
            cimg = A.get(('cap', id(ln), act), lambda: to_rgba(caption_img(ln['_words'], act, who)))
            blit(frame, cimg, ln.get('cap_x', 468), ln.get('cap_y', 1420), anchor=(0.5, 0.5))  # left of the Shorts UI buttons
            spk = A.get(('spk', who), lambda: to_rgba(sticker_img(CAST[who]['name'], CAST[who]['color'], size=30, pad=(18, 6), border=5)))
            blit(frame, spk, ln.get('cap_x', 468) - 300, ln.get('cap_y', 1420) - cimg.shape[0] / 2 + 34, rot=-3)

    def scoreboard_img(vals=(0, 0, 0), title=None):
        f = font(FONT_DISPLAY, 64, 800); f2 = font(FONT_TEXT, 30, 700)
        img = Image.new('RGBA', (900, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        if title:
            out = scoreboard_img(vals); tim = sticker_img(title, CAST['santa']['color'], size=34, pad=(20, 8), border=6)
            big = Image.new('RGBA', (900, 250 + 22), (0, 0, 0, 0)); big.alpha_composite(out, (0, 22))
            big.alpha_composite(tim, ((900 - tim.width) // 2, 0)); return big
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 52, 860, 222), 40, fill=(20, 18, 30, 70))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
        d.rounded_rectangle((31, 31, 869, 211), 48, fill=(255, 255, 255))
        d.rounded_rectangle((40, 40, 860, 202), 40, fill=INK)
        for n, k in enumerate(['gpt', 'gemini', 'claude']):
            cx = 40 + 820 * (n + 0.5) / 3
            d.text((cx, 96), CAST[k]['name'], font=f2, fill=CAST[k]['color'], anchor='mm')
            d.text((cx, 152), str(vals[n]), font=f, fill=(255, 255, 255), anchor='mm')
        return img

    frame = np.zeros((H, W, 3), np.float32); prev = np.zeros_like(frame)
    import os
    preview = os.environ.get('PREVIEW')
    frames_to_do = range(nF)
    if preview:
        ff.stdin.close(); ff.wait()
        frames_to_do = [int(float(x) * FPS) if x[0] != 'L' else int((lines[int(x[1:])]['start'] + lines[int(x[1:])]['dur'] * 0.8) * FPS) for x in preview.split(',')]
    for n in frames_to_do:
        tt = n / FPS
        i = scene_at(tt)
        render_scene(i, tt, frame)
        ts = lines[i]['start'] - gap / 2
        if i > 0 and tt - ts < TRANS and not lines[i].get('cont'):
            render_scene(i - 1, tt, prev)
            p = ease_io((tt - ts) / TRANS)
            edge = int(W * 1.4 * (1 - p)) - int(W * 0.2)
            yy = np.arange(H)[:, None]; xx = np.arange(W)[None, :]
            mask = (xx > edge + (yy - H / 2) * 0.25).astype(np.float32)[..., None]
            frame[:] = frame * mask + prev * (1 - mask)
        for t0 in shakes:
            if 0 <= tt - t0 < 0.28:
                a = 1 - (tt - t0) / 0.28
                frame[:] = np.roll(frame, (int(14 * a * math.sin(tt * 90)), int(10 * a * math.cos(tt * 77))), axis=(0, 1))
        # header + progress bar (always on top)
        if not (i == 0 and tt - lines[0]['start'] < spec.get('hook_clean', 0)) and not spec.get('minimal'):
            blit(frame, header, W / 2, 150)
        col = np.array(CAST[lines[i]['who']]['color'], np.float32) / 255
        frame[0:12, :int(W * tt / total)] = col
        img8 = (np.clip(frame, 0, 1) * 255 + 0.5).astype(np.uint8)
        if preview:
            Image.fromarray(img8).save(out_dir / f'preview_{n:04d}.png'); continue
        ff.stdin.write(img8.tobytes())
    if preview:
        print('timeline', [(round(l['start'], 2), round(l['dur'], 2)) for l in lines], round(total, 2)); return
    ff.stdin.close(); ff.wait()

    # --- audio mix
    bed = synth_bed(total)
    L = min(len(mix_voice), len(bed))
    mix = mix_voice[:L] + 0.07 * bed[:L] + sfx[:L]
    fade = int(SR * 0.5); mix[-fade:] *= np.linspace(1, 0, fade)
    wav = out_dir / 'mix.f32'; mix.astype(np.float32).tofile(wav)
    final = out_dir / f"{spec['id']}.mp4"
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-i', str(out_dir / 'video.mp4'), '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', str(wav),
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-shortest', str(final)], check=True)
    print('wrote', final, f'{total:.2f}s', nF, 'frames')


if __name__ == '__main__':
    main()
