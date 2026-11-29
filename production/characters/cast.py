"""AI Made Usable cast: original 2D robot characters drawn with PIL (no company logos).
draw_bot(img, cx, cy, s, who, t, expr='idle'|'talk'|'happy'|'shock'|'sweat'|'smug', look=0)
"""
import math
from PIL import Image, ImageDraw

CAST = {
    # key: (display name, body colour, accent, personality line)
    "host":   ("Usable",  (225, 238, 232), (20, 90, 70),  "The host. Hides traps in real code."),
    "gpt":    ("ChatGPT", (32, 150, 118), (10, 50, 40),  "Confident. Always adds a bonus tip."),
    "claude": ("Claude",  (214, 120, 80), (70, 34, 20),  "Polite overthinker. Double-checks."),
    "gemini": ("Gemini",  (88, 120, 236), (24, 34, 90),  "Speedster. Answers before you blink."),
}

def _blink(t, seed):
    ph = (t * 0.9 + seed) % 3.2
    return ph < 0.12

def draw_bot(img, cx, cy, s, who, t=0.0, expr="idle", look=0.0, bounce=True):
    d = ImageDraw.Draw(img)
    name, col, acc, _ = CAST[who]
    seed = {"host": 0.3, "gpt": 1.1, "claude": 2.0, "gemini": 2.7}[who]
    by = math.sin(t * 4 + seed) * 6 * s if bounce else 0
    if expr == "shock": by += -10 * s * abs(math.sin(t * 20))
    cy = cy + by
    S = lambda v: int(v * s)
    dark = tuple(max(0, c - 70) for c in col)
    # shadow
    d.ellipse([cx - S(110), cy + S(205), cx + S(110), cy + S(235)], fill=(0, 0, 0, 90) if img.mode == "RGBA" else (6, 16, 22))
    # legs
    for lx in (-45, 45):
        d.rounded_rectangle([cx + S(lx) - S(16), cy + S(150), cx + S(lx) + S(16), cy + S(215)], radius=S(12), fill=dark)
    # body
    d.rounded_rectangle([cx - S(95), cy + S(40), cx + S(95), cy + S(170)], radius=S(40), fill=col)
    d.rounded_rectangle([cx - S(45), cy + S(75), cx + S(45), cy + S(135)], radius=S(16), fill=acc)
    # chest light
    pulse = 0.5 + 0.5 * math.sin(t * 6 + seed)
    lc = tuple(int(c * (0.6 + 0.4 * pulse)) for c in (255, 255, 255))
    d.ellipse([cx - S(12), cy + S(93), cx + S(12), cy + S(117)], fill=lc)
    # arms
    wave = math.sin(t * 8) * 25 if expr in ("happy", "talk") else 0
    if expr == "shock": wave = 60
    for side in (-1, 1):
        ang = math.radians(200 + side * 0 - wave) if side < 0 else math.radians(-20 + wave)
        sx, sy = cx + side * S(95), cy + S(70)
        ex, ey = sx + side * S(55), sy + S(60) - (S(70) if expr in ("shock", "happy") else 0)
        d.line([sx, sy, ex, ey], fill=dark, width=S(22))
        d.ellipse([ex - S(18), ey - S(18), ex + S(18), ey + S(18)], fill=col)
    # head
    d.rounded_rectangle([cx - S(120), cy - S(130), cx + S(120), cy + S(50)], radius=S(60), fill=col)
    d.rounded_rectangle([cx - S(95), cy - S(105), cx + S(95), cy + S(28)], radius=S(42), fill=(10, 18, 26))
    # antenna (per character)
    if who == "host":   # arrow antenna like the logo
        d.line([cx, cy - S(130), cx + S(20), cy - S(190)], fill=dark, width=S(10))
        ax, ay = cx + S(25), cy - S(205)
        d.polygon([(ax - S(22), ay + S(10)), (ax + S(18), ay - S(18)), (ax + S(6), ay + S(22))], fill=(120, 255, 190))
    elif who == "gpt":
        d.line([cx, cy - S(130), cx, cy - S(180)], fill=dark, width=S(10))
        d.ellipse([cx - S(20), cy - S(205), cx + S(20), cy - S(165)], fill=(150, 255, 220))
    elif who == "claude":
        for k in (-1, 1):
            d.line([cx + k * S(40), cy - S(125), cx + k * S(60), cy - S(175)], fill=dark, width=S(9))
            d.ellipse([cx + k * S(60) - S(14), cy - S(189), cx + k * S(60) + S(14), cy - S(161)], fill=(255, 200, 160))
    else:  # gemini: lightning bolt
        bx, byy = cx, cy - S(185)
        d.polygon([(bx - S(8), byy - S(30)), (bx + S(20), byy - S(30)), (bx + S(4), byy - S(5)),
                   (bx + S(22), byy - S(5)), (bx - S(14), byy + S(40)), (bx - S(2), byy + S(8)), (bx - S(20), byy + S(8))],
                  fill=(255, 225, 90))
    # face
    eye = (130, 255, 210) if who in ("host", "gpt") else ((255, 210, 170) if who == "claude" else (170, 200, 255))
    ex_off = int(look * S(18))
    for k in (-1, 1):
        x0 = cx + k * S(42) + ex_off
        if expr == "happy":
            d.arc([x0 - S(24), cy - S(70), x0 + S(24), cy - S(30)], start=200, end=340, fill=eye, width=S(9))
        elif expr == "smug" and k == -1:
            d.line([x0 - S(22), cy - S(45), x0 + S(22), cy - S(50)], fill=eye, width=S(9))
        elif _blink(t, seed) and expr not in ("shock",):
            d.line([x0 - S(20), cy - S(45), x0 + S(20), cy - S(45)], fill=eye, width=S(8))
        else:
            r = S(26) if expr == "shock" else S(20)
            d.ellipse([x0 - r, cy - S(45) - r, x0 + r, cy - S(45) + r], fill=eye)
    # mouth
    mx, my = cx + ex_off // 2, cy - S(2)
    if expr == "talk":
        o = abs(math.sin(t * 22)) * S(18) + S(4)
        d.rounded_rectangle([mx - S(26), my - o / 2, mx + S(26), my + o / 2], radius=S(8), fill=eye)
    elif expr == "shock":
        d.ellipse([mx - S(18), my - S(16), mx + S(18), my + S(20)], fill=eye)
    elif expr in ("happy", "smug"):
        d.arc([mx - S(32), my - S(26), mx + S(32), my + S(14)], start=20, end=160, fill=eye, width=S(8))
    elif expr == "sweat":
        d.line([mx - S(26), my + S(4), mx - S(8), my - S(4), mx + S(8), my + S(4), mx + S(26), my - S(4)], fill=eye, width=S(7))
    else:
        d.line([mx - S(22), my, mx + S(22), my], fill=eye, width=S(7))
    if expr == "sweat":
        dy = (t * 120) % S(60)
        d.ellipse([cx + S(100), cy - S(110) + dy, cx + S(122), cy - S(80) + dy], fill=(140, 200, 255))
    return cy
