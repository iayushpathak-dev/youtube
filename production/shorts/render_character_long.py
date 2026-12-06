#!/usr/bin/env python3
"""Render a 1920x1080 landscape character episode from a JSON spec.

  python production/shorts/render_character_long.py production/week-dec-1/ep02-03-grinch/grinch-ep03-long.json

Reuses character rigging, lip-sync, stickers, cards, and audio synthesis from
`render_character_short.py`, laid out for 16:9 long-form YouTube episodes.
"""
import functools, json, math, os, subprocess, sys, pathlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_character_short as rcs

W, H, FPS, SR = 1920, 1080, rcs.FPS, rcs.SR
rcs.W, rcs.H = W, H

_SNOW = np.random.default_rng(17).uniform(0, 1, (190, 4))


def make_xmas_bg_wide(who):
    """1920x1080 Christmas night stage with speaker glow and snowy hills."""
    col = np.array(rcs.CAST[who]['color'] if who != 'narrator' else (200, 150, 30), np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    top = np.array((10, 18, 44), np.float32) / 255
    bot = np.array((26, 48, 92), np.float32) / 255
    g = (yy / H)[..., None]
    bg = top * (1 - g) + bot * g
    d = np.sqrt(((xx - W * 0.25) / W) ** 2 + ((yy - H * 0.55) / H) ** 2)
    wash = np.clip(1 - d * 1.9, 0, 1)[..., None] ** 1.5
    bg = bg * (1 - 0.42 * wash) + col * 0.42 * wash
    rng = np.random.default_rng(23)
    for _ in range(180):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.78), rng.uniform(1.0, 2.6)
        cv2.circle(bg, (int(x), int(y)), int(r), (0.9, 0.92, 1.0), -1, cv2.LINE_AA)
    snow = np.array((0.93, 0.95, 1.0), np.float32)
    for cx, cy, rx, ry, sh in [(480, 1185, 1100, 210, 0.88), (1500, 1200, 1050, 200, 0.95)]:
        m = np.zeros((H, W), np.float32)
        cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (11, 11), 0)[..., None]
        bg = bg * (1 - m) + snow * sh * m
    return np.clip(bg, 0, 1)


def draw_xmas_fx_wide(frame, tt):
    """Falling snow + top string lights for 1920x1080."""
    for i, (u, v, sz, sp) in enumerate(_SNOW):
        y = ((v * H + tt * (65 + 115 * sp)) % (H + 30)) - 15
        x = (u * W + 36 * math.sin(tt * (0.6 + sp) + i)) % W
        r = 1.5 + 3.8 * sz
        cv2.circle(frame, (int(x), int(y)), int(r), (0.96, 0.97, 1.0), -1, cv2.LINE_AA)
    pts = [(int(x), int(42 + 22 * math.sin(x / W * math.pi * 4))) for x in range(-20, W + 40, 24)]
    cv2.polylines(frame, [np.array(pts, np.int32)], False, (0.12, 0.16, 0.14), 3, cv2.LINE_AA)
    cols = [(0.95, 0.22, 0.26), (0.25, 0.85, 0.45), (1.0, 0.78, 0.2), (0.35, 0.65, 1.0)]
    for k, x in enumerate(range(36, W, 92)):
        y = int(42 + 22 * math.sin(x / W * math.pi * 4)) + 12
        on = 0.55 + 0.45 * math.sin(tt * 5 + k * 1.7)
        c = cols[k % 4]
        if on > 0.6:
            cv2.circle(frame, (x, y + 4), 22, tuple(v * 0.30 * on for v in c), -1, cv2.LINE_AA)
        cv2.ellipse(frame, (x, y + 3), (7, 11), 0, 0, 360, tuple(min(1, v * (0.6 + 0.6 * on)) for v in c), -1, cv2.LINE_AA)


def secret_file_card(title, body, stamp='GRINCH'):
    """Confidential North Pole folder card for the Reveal scene."""
    W0, H0 = 920, 470
    img = Image.new('RGBA', (W0 + 40, H0 + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 34, 20 + W0, 34 + H0), 36, fill=(10, 12, 22, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((12, 12, 28 + W0, 28 + H0), 40, fill=(255, 255, 255))
    d.rounded_rectangle((20, 20, 20 + W0, 20 + H0), 34, fill=(246, 236, 212))
    d.rounded_rectangle((20, 20, 20 + W0, 112), 28, fill=(200, 36, 52))
    ft = rcs.font(rcs.FONT_DISPLAY, 40, 800)
    fb = rcs.font(rcs.FONT_TEXT, 40, 700)
    d.text((54, 44), title, font=ft, fill=(255, 255, 255))
    words, lines, cur = body.split(' '), [], ''
    for wd in words:
        tr = (cur + ' ' + wd).strip()
        if fb.getlength(tr) > W0 - 96 and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = tr
    if cur:
        lines.append(cur)
    for i, l in enumerate(lines[:5]):
        d.text((54, 146 + i * 56), l, font=fb, fill=rcs.INK)
    if stamp:
        st = rcs.sticker_img(stamp, (220, 40, 56), size=62, pad=(28, 12), border=8)
        st = st.rotate(9, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(st, (W0 - st.width - 10, H0 - st.height + 10))
    return img


def scoreboard_img(vals=(0, 0, 0), title=None):
    f = rcs.font(rcs.FONT_DISPLAY, 60, 800)
    f2 = rcs.font(rcs.FONT_TEXT, 28, 700)
    img = Image.new('RGBA', (860, 240), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if title:
        out = scoreboard_img(vals)
        tim = rcs.sticker_img(title, rcs.CAST['santa']['color'], size=32, pad=(20, 8), border=6)
        big = Image.new('RGBA', (860, 262), (0, 0, 0, 0))
        big.alpha_composite(out, (0, 22))
        big.alpha_composite(tim, ((860 - tim.width) // 2, 0))
        return big
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((30, 44, 830, 214), 38, fill=(20, 18, 30, 75))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d.rounded_rectangle((22, 26, 838, 206), 44, fill=(255, 255, 255))
    d.rounded_rectangle((30, 34, 830, 198), 38, fill=rcs.INK)
    for n, k in enumerate(['gpt', 'gemini', 'claude']):
        cx = 30 + 800 * (n + 0.5) / 3
        d.text((cx, 88), rcs.CAST[k]['name'], font=f2, fill=rcs.CAST[k]['color'], anchor='mm')
        d.text((cx, 144), str(vals[n]), font=f, fill=(255, 255, 255), anchor='mm')
    return img


def chunk_wide(words, active):
    f = rcs.font(rcs.FONT_DISPLAY, 64, 800)
    sp = f.getlength(' ')
    ws = [w.upper() for w in words]
    tw = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
    if tw > 980:
        f = rcs.font(rcs.FONT_DISPLAY, int(64 * 980 / tw), 800)
        sp = f.getlength(' ')
        tw = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
    img = Image.new('RGBA', (int(tw) + 56, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = 28
    asc = f.getbbox('Hg')[1]
    for k, w in enumerate(ws):
        col = (255, 214, 60) if k == active else (255, 255, 255)
        d.text((x, 28 - asc), w, font=f, fill=col, stroke_width=8, stroke_fill=(16, 18, 30))
        x += f.getlength(w) + sp
    return img


def fmt_srt(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'


def fmt_chap(sec):
    s = int(round(sec))
    return f'{s // 60}:{s % 60:02d}'


def main():
    spec_path = pathlib.Path(sys.argv[1])
    spec = json.load(open(spec_path, encoding='utf-8'))
    out_dir = rcs.ROOT / 'out' / spec['id']
    out_dir.mkdir(parents=True, exist_ok=True)
    speed = spec.get('speed', 1.12)
    gap = spec.get('gap', 0.14)
    lead = spec.get('lead', 0.15)
    tail = spec.get('tail', 0.8)

    lines = spec['lines']
    t = lead
    for ln in lines:
        a = rcs.load_line(rcs.ROOT / ln['audio'], speed)
        ln['_a'] = a
        ln['start'] = t
        ln['dur'] = len(a) / SR
        t += ln['dur'] + gap
    total = t - gap + tail
    nF = int(math.ceil(total * FPS))
    mix_voice = np.zeros(int(total * SR) + SR, np.float32)

    chapters = []
    srt_rows = []
    for idx, ln in enumerate(lines):
        if ln.get('chapter'):
            chapters.append((ln['start'], ln['chapter']))
        s = int(ln['start'] * SR)
        mix_voice[s:s + len(ln['_a'])] += ln['_a']
        ln['_env'] = rcs.envelope(ln['_a'], int(math.ceil(ln['dur'] * FPS)) + 2)
        ln['_mouth'] = rcs.mouth_track(ln['_env'])
        words = ln['caption'].split()
        weights = np.array([len(wd.strip('.,!?')) + 2 for wd in words], np.float32)
        speak = max(ln['dur'] - 0.12, 0.1)
        cum = np.concatenate([[0], np.cumsum(weights)]) / weights.sum() * speak + ln['start'] + 0.06
        ln['_words'] = words
        ln['_wt'] = cum
        srt_rows.append(f"{idx + 1}\n{fmt_srt(ln['start'])} --> {fmt_srt(ln['start'] + ln['dur'])}\n{ln['caption']}\n")

    (out_dir / f"{spec['id']}.srt").write_text('\n'.join(srt_rows), encoding='utf-8')
    print('CHAPTERS:', ' | '.join(f'{fmt_chap(ts)} {nm}' for ts, nm in chapters))

    sfx = np.zeros_like(mix_voice)
    pop, whoosh = rcs.synth_pop(), rcs.synth_whoosh()

    def add_sfx(sig, t0, g):
        s = int(t0 * SR)
        e = min(s + len(sig), len(sfx))
        if 0 <= s < len(sfx):
            sfx[s:e] += g * sig[:e - s]

    A = rcs.Assets()
    bgs = {k: make_xmas_bg_wide(k) for k in rcs.CAST}
    shakes = []
    for i, ln in enumerate(lines):
        if i > 0 and not ln.get('cont'):
            add_sfx(whoosh, ln['start'] - 0.16, 0.30)
        for p in ln.get('props', []):
            if 'until_word' in p:
                p['_tu'] = float(ln['_wt'][min(p['until_word'], len(ln['_wt']) - 1)]) + p.get('until_delay', 0.0)
            if 'at_word' in p:
                p['_t'] = float(ln['_wt'][min(p['at_word'], len(ln['_wt']) - 1)]) + p.get('delay', 0.0)
            else:
                p['_t'] = ln['start'] + p.get('at', 0.0) * ln['dur']
            if p['type'] == 'coal_drop':
                add_sfx(rcs.synth_thud(), p['_t'] + 0.3, 0.55)
                shakes.append(p['_t'] + 0.3)
            elif p.get('sfx', 'pop') == 'pop':
                add_sfx(pop, p['_t'], 0.24)

    def scene_at(tt):
        k = 0
        for i, ln in enumerate(lines):
            if tt >= ln['start'] - gap / 2:
                k = i
        return k

    preview = os.environ.get('PREVIEW')
    ff = None
    if not preview:
        ff = subprocess.Popen(
            [rcs.FFMPEG, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
             '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-tune', 'animation',
             str(out_dir / 'video.mp4')],
            stdin=subprocess.PIPE,
        )

    header = A.get('header_wide', lambda: rcs.to_rgba(
        rcs.sticker_img(spec['header'], rcs.INK, size=34, pad=(22, 10), border=5)
    ))
    TRANS = 0.18

    def render_scene(i, tt, frame):
        ln = lines[i]
        who = ln['who']
        col = rcs.CAST[who]['color']
        frame[:] = bgs[ln.get('bg', ln.get('show', who))]
        draw_xmas_fx_wide(frame, tt)

        lt = tt - ln['start']
        fi = int(max(lt, 0) * FPS)
        env = float(ln['_env'][min(max(fi, 0), len(ln['_env']) - 1)]) if 0 <= lt <= ln['dur'] else 0.0
        show = ln.get('show', who)
        mouth = ln['_mouth'][min(max(fi, 0), len(ln['_mouth']) - 1)] if 0 <= lt <= ln['dur'] else 'rest'

        shot = ln.get('shot', 'solo')
        if shot == 'solo':
            hgt = ln.get('h', 960 if show != 'santa' else 1000)
            spr = A.char_sprite(show, hgt, mouth if show == who else 'rest', rcs.blinking(show, tt))
            if show != who:
                env = 0.0
            push = 1.0 + 0.025 * rcs.ease_io(lt / max(ln['dur'], 0.1))
            breathe = 0.005 * math.sin(tt * 2 * math.pi * 0.55)
            sy = 1 + 0.016 * env + breathe
            sx = 1 - 0.007 * env
            x = W * ln.get('x', 0.22)
            cv2.ellipse(frame, (int(x), 1042), (210, 26), 0, 0, 360, (0.80, 0.82, 0.88), -1, cv2.LINE_AA)
            sway = 1.4 * env * math.sin(tt * 4.2)
            rcs.blit(frame, spr, x, ln.get('foot', 1072) - 18 * env, scale=push, sx=sx, sy=sy, rot=sway, anchor=(0.5, 0.94))
        elif shot == 'wide':
            cast_row = ln.get('cast', [('gpt', 0.13), ('gemini', 0.26), ('claude', 0.39)])
            for k2, (wk, fx) in enumerate(cast_row):
                hgt = 780 if wk != 'santa' else 840
                spr = A.char_sprite(wk, hgt, mouth if wk == who else 'rest', rcs.blinking(wk, tt))
                talk = env if wk == who else 0.0
                b = 0.005 * math.sin(tt * 2 * math.pi * 0.55 + k2)
                rcs.blit(frame, spr, W * fx, 1058 - 14 * talk, sy=1 + b + 0.012 * talk, anchor=(0.5, 0.96))

        for j, (dx, dy, sz) in enumerate([(0.06, 0.28, 50), (0.42, 0.22, 40)]):
            sp = A.get(('spark', who, sz), lambda: rcs.to_rgba(rcs.sparkle_img(sz, col if j % 2 == 0 else (255, 255, 255))))
            rcs.blit(frame, sp, W * dx, H * dy + 10 * math.sin(tt * 2.2 + j), rot=tt * 35 * (1 if j % 2 else -1), alpha=0.85)

        for p in ln.get('props', []):
            pt = tt - p['_t']
            if pt < 0:
                continue
            if 'until' in p and lt > p['until']:
                continue
            if '_tu' in p and tt > p['_tu']:
                continue
            k = rcs.ease_out_back(pt / 0.30)
            px = W * p.get('x', 0.69)
            py = H * p.get('y', 0.42)
            if p['type'] == 'sticker':
                img = A.get(('st', p['text'], tuple(p.get('fill', ())), tuple(p.get('fg', ())), p.get('size', 'L'), p.get('icon'), who),
                            lambda: rcs.to_rgba(rcs.sticker_img(
                                p['text'], tuple(p['fill']) if 'fill' in p else col,
                                fg=tuple(p.get('fg', (255, 255, 255))),
                                size=64 if p.get('size', 'L') == 'L' else 38,
                                icon=p.get('icon'), pad=(28, 14), border=7,
                            )))
                wob = 1.2 * math.sin(tt * 3 + p['_t'])
                rcs.blit(frame, img, px, py, scale=k * p.get('scale', 1.0), rot=p.get('rot', 0) + wob)
            elif p['type'] == 'chat':
                hl_val = p.get('hl')
                hl_key = tuple(hl_val) if isinstance(hl_val, list) else hl_val
                img = A.get(('chat', p['q'], p['a'], p.get('who', who), hl_key),
                            lambda: rcs.to_rgba(rcs.chat_card(p['q'], p['a'], p.get('who', who), set(hl_val) if hl_val else None)))
                rcs.blit(frame, img, px, py, scale=k * p.get('scale', 0.90), rot=p.get('rot', 0))
            elif p['type'] == 'receipt':
                items_key = tuple(tuple(x) for x in p['items'])
                img = A.get(('rcpt', p['title'], items_key, p['total'], p.get('who', who), p.get('bad', False)),
                            lambda: rcs.to_rgba(rcs.receipt_card(p['title'], p['items'], p['total'], p.get('who', who), p.get('bad', False))))
                rcs.blit(frame, img, px, py, scale=k * p.get('scale', 0.92), rot=p.get('rot', 0))
            elif p['type'] == 'screenshot':
                img = A.get(('shot', p['path'], tuple(p.get('crop', ())), p.get('w', 900), p.get('label')),
                            lambda: rcs.to_rgba(rcs.screenshot_card({**p, 'w': p.get('w', 900)})))
                rcs.blit(frame, img, px, py, scale=k * p.get('scale', 1.0), rot=p.get('rot', 0))
            elif p['type'] == 'secret_file':
                img = A.get(('sfile', p['title'], p['body'], p.get('stamp', 'GRINCH')),
                            lambda: rcs.to_rgba(secret_file_card(p['title'], p['body'], p.get('stamp', 'GRINCH'))))
                rcs.blit(frame, img, px, py, scale=k * p.get('scale', 0.95), rot=p.get('rot', 0))
            elif p['type'] == 'scoreboard':
                vals = tuple(p.get('values', [0, 0, 0]))
                img = A.get(('score_w', vals, p.get('title')), lambda: rcs.to_rgba(scoreboard_img(vals, p.get('title'))))
                rcs.blit(frame, img, px, py, scale=k * p.get('scale', 0.95))
            elif p['type'] == 'coal_drop':
                col_x = px + (p['slot'] - 1) * 255 * p.get('scale', 0.95)
                land = py + p.get('land_dy', 38)
                fall = min(pt / 0.3, 1.0)
                if fall < 1:
                    yy_, al = -90 + (land + 90) * (fall ** 2), 1.0
                else:
                    yy_, al = land, max(0.0, 1 - (pt - 0.3) / 0.3)
                if al > 0:
                    cimg = A.get(('coal',), lambda: rcs.to_rgba(rcs.coal_img(100)))
                    rcs.blit(frame, cimg, col_x, yy_, rot=pt * 300 if fall < 1 else 0, alpha=al)
                if fall >= 1 and pt < 0.9:
                    k2 = (pt - 0.3) / 0.6
                    plus = A.get(('plus1',), lambda: rcs.to_rgba(rcs.sticker_img('+1 COAL', (24, 26, 34), size=34, pad=(16, 7), border=5)))
                    rcs.blit(frame, plus, col_x + 88, land - 52 - 36 * k2, alpha=max(0, 1 - k2))

        if shot == 'solo' and show != 'narrator':
            tag = A.get(('tag_w', show), lambda: rcs.to_rgba(rcs.sticker_img(rcs.CAST[show]['name'], rcs.CAST[show]['color'], size=40, pad=(22, 10), border=6)))
            kt = rcs.ease_out_back(lt / 0.3)
            rcs.blit(frame, tag, 56, 138, scale=kt, rot=-3, anchor=(0, 0.5))

        if ln.get('caption'):
            wt = ln['_wt']
            act = int(np.searchsorted(wt, tt, 'right') - 1)
            if tt < ln['start'] + ln['dur'] + gap:
                act = min(max(act, 0), len(ln['_words']) - 1)
                n0 = (act // 5) * 5
                cimg = A.get(('chunk_w', id(ln), n0, act), lambda: rcs.to_rgba(chunk_wide(ln['_words'][n0:n0 + 5], act - n0)))
                rcs.blit(frame, cimg, W * ln.get('cap_x', 0.69), ln.get('cap_y', 958), scale=1.0 + 0.03 * max(0, 1 - (tt - wt[act]) / 0.12))

    frame = np.zeros((H, W, 3), np.float32)
    prev = np.zeros_like(frame)
    frames_to_do = range(nF)
    if preview:
        frames_to_do = [
            int(float(x) * FPS) if not x.startswith('L')
            else int((lines[int(x[1:])]['start'] + lines[int(x[1:])]['dur'] * 0.7) * FPS)
            for x in preview.split(',')
        ]

    for n in frames_to_do:
        tt = n / FPS
        i = scene_at(tt)
        render_scene(i, tt, frame)
        ts = lines[i]['start'] - gap / 2
        if i > 0 and tt - ts < TRANS and not lines[i].get('cont'):
            render_scene(i - 1, tt, prev)
            p = rcs.ease_io((tt - ts) / TRANS)
            edge = int(W * 1.4 * (1 - p)) - int(W * 0.2)
            yy = np.arange(H)[:, None]
            xx = np.arange(W)[None, :]
            mask = (xx > edge + (yy - H / 2) * 0.25).astype(np.float32)[..., None]
            frame[:] = frame * mask + prev * (1 - mask)
        for t0 in shakes:
            if 0 <= tt - t0 < 0.28:
                a = 1 - (tt - t0) / 0.28
                frame[:] = np.roll(frame, (int(12 * a * math.sin(tt * 90)), int(8 * a * math.cos(tt * 77))), axis=(0, 1))
        rcs.blit(frame, header, W - 44, 72, anchor=(1.0, 0.5))
        col = np.array(rcs.CAST[lines[i]['who']]['color'], np.float32) / 255
        frame[0:8, :int(W * tt / total)] = col
        img8 = (np.clip(frame, 0, 1) * 255 + 0.5).astype(np.uint8)
        if preview:
            Image.fromarray(img8).save(out_dir / f'preview_{n:04d}.png')
            continue
        ff.stdin.write(img8.tobytes())

    if preview:
        print('TOTAL_SEC:', round(total, 2), 'FRAMES:', nF)
        return

    ff.stdin.close()
    ff.wait()
    bed = rcs.synth_bed(total)
    L = min(len(mix_voice), len(bed))
    mix = mix_voice[:L] + 0.055 * bed[:L] + sfx[:L]
    fade = int(SR * 0.6)
    mix[-fade:] *= np.linspace(1, 0, fade)
    wav = out_dir / 'mix.f32'
    mix.astype(np.float32).tofile(wav)
    final = out_dir / f"{spec['id']}.mp4"
    subprocess.run(
        [rcs.FFMPEG, '-y', '-v', 'error', '-i', str(out_dir / 'video.mp4'), '-f', 'f32le', '-ar', str(SR), '-ac', '1',
         '-i', str(wav), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
         '-ar', str(SR), '-shortest', str(final)],
        check=True,
    )
    print('wrote', final, f'{total:.2f}s', nF, 'frames')


if __name__ == '__main__':
    main()
