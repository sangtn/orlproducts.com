#!/usr/bin/env python3
"""ORIENTPRO cinematic app trailers (vertical 1080x1920 or horizontal 1920x1080).
Kinetic typography, procedural SDR waterfall, light leaks, glitch/flash/punch transitions,
real app footage in code-drawn device frames, synthesized SFX (static, tuning sweep, Morse, hits).
Usage: python3 build_trailer.py <spec.json> <outdir> [filter] [--force]
"""
import json, os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
KHO = os.path.expanduser('~/kho')
MUSIC = os.path.join(HERE, 'music_mixkit')
LOGO = os.path.join(ROOT, 'assets', 'images', 'favicon.png')
U = '/usr/share/fonts/opentype/urw-base35/'
FONTS = dict(sans=os.path.join(HERE, 'GTW-Bold.ttf'), sansm=os.path.join(HERE, 'GTW-Medium.ttf'),
             serif=U + 'P052-Bold.otf', serifi=U + 'P052-BoldItalic.otf', mono=U + 'NimbusMonoPS-Bold.otf')
FPS = 30; SR = 48000
_f = {}


def font(k, s):
    if (k, s) not in _f: _f[(k, s)] = ImageFont.truetype(FONTS[k], int(s))
    return _f[(k, s)]


def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def eob(t):  # ease out back (overshoot)
    t = max(0.0, min(1.0, t)); c = 1.70158; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


class Canvas:
    def __init__(self, orient):
        self.o = orient
        self.W, self.H = (1080, 1920) if orient == 'v' else (1920, 1080)
        W, H = self.W, self.H
        yy, xx = np.mgrid[0:H, 0:W]
        self.vig = (1 - 0.6 * np.clip(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H / 2) / (H * 0.72)) ** 2, 0, 1)).astype(np.float32)[..., None]
        rng = np.random.default_rng(3)
        self.grain = [(rng.normal(0, 1, (H // 2, W // 2)) * 8).astype(np.float32) for _ in range(6)]
        # safe text area
        if orient == 'v':
            self.cx = (W - 150 + 60) / 2; self.tw = W - 150 - 110; self.bottom = H - 250
        else:
            self.cx = W / 2; self.tw = W - 360; self.bottom = H - 90


# ---------------- sources ----------------
class Clip:
    def __init__(self, path, size, start=0.0, speed=1.0, crop=None):
        self.size = size
        vf = []
        if crop:
            x0, y0, x1, y1 = crop
            vf.append('crop=iw*%.4f:ih*%.4f:iw*%.4f:ih*%.4f' % (x1 - x0, y1 - y0, x0, y0))
        vf.append('setpts=PTS/%.3f' % speed)
        vf.append('fps=30,scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d' % (size[0], size[1], size[0], size[1]))
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-stream_loop', '-1', '-ss', str(start), '-i', path,
                                   '-vf', ','.join(vf), '-an', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.n = size[0] * size[1] * 3; self.last = None

    def next(self):
        b = self.p.stdout.read(self.n)
        if len(b) == self.n: self.last = np.frombuffer(b, np.uint8).reshape(self.size[1], self.size[0], 3)
        return self.last

    def close(self):
        try: self.p.kill()
        except Exception: pass


def broll_path(cid, orient): return os.path.join(KHO, orient, '%s.mp4' % cid)


# ---------------- procedural waterfall ----------------
def jet(v):
    v = np.clip(v, 0, 1)
    xs = np.array([0.0, 0.25, 0.45, 0.65, 0.82, 1.0])
    cs = np.array([[2, 4, 18], [8, 30, 110], [20, 110, 210], [40, 220, 200], [250, 230, 70], [255, 80, 30]], np.float32)
    out = np.stack([np.interp(v, xs, cs[:, i]) for i in range(3)], -1)
    return out.astype(np.uint8)


class Waterfall:
    def __init__(self, w=240, h=400, seed=1):
        self.w, self.h = w, h; self.rng = np.random.default_rng(seed)
        self.rows = np.zeros((h, w), np.float32) + 0.12
        self.car = [(self.rng.uniform(0.05, 0.95) * w, self.rng.uniform(0.5, 3), self.rng.uniform(0.25, 0.8)) for _ in range(9)] + [(w * 0.5, 7, 0.95), (w * 0.27, 4.5, 0.75)]
        for i in range(h): self.step(i / 30.0)

    def step(self, t):
        x = np.arange(self.w)
        row = 0.08 + self.rng.random(self.w).astype(np.float32) * 0.16
        for (cx, wd, amp) in self.car:
            a = amp * (0.75 + 0.25 * math.sin(t * 3 + cx)) * (0.6 + 0.4 * (self.rng.random() > 0.2))
            row += a * np.exp(-((x - cx) / wd) ** 2)
        self.rows = np.roll(self.rows, 1, 0); self.rows[0] = row
        return self.rows

    def image(self, t, W, H, alpha=1.0):
        arr = jet(self.step(t) * 0.95)
        im = Image.fromarray(arr).resize((W, H), Image.BILINEAR).convert('RGBA')
        if alpha < 1: im.putalpha(int(255 * alpha))
        return im


# ---------------- grading & overlays ----------------
def grade(arr, C, style, fi, dark=0.0):
    a = arr.astype(np.float32)
    if style in ('cine', 'night'):
        lum = a.mean(2, keepdims=True) / 255
        a = (a - 128) * 1.12 + 124
        a += np.array([-12, 2, 14], np.float32) * (1 - lum) + np.array([16, 6, -10], np.float32) * lum
    elif style == 'warm':
        g = a.mean(2, keepdims=True); a = a * 0.6 + np.concatenate([g * 1.08 + 16, g * 0.96 + 6, g * 0.78], 2) * 0.4
    elif style == 'tech':
        a = (a * np.array([0.82, 1.0, 1.1], np.float32) - 128) * 1.1 + 120
    a *= C.vig
    gr = C.grain[fi % 6]; a += np.kron(gr, np.ones((2, 2), np.float32))[..., None]
    if dark: a *= (1 - dark)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


def blur(arr, C, dark=0.55):
    im = Image.fromarray(arr).resize((C.W // 8, C.H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((C.W, C.H), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) * (1 - dark) * C.vig
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')


_leak = {}


def light_leak(img, t, color, strength=0.35):
    W, H = img.size; key = (W, H, color)
    if key not in _leak:
        s = max(W, H); g = Image.new('L', (s, s), 0); d = ImageDraw.Draw(g)
        for r in range(s // 2, 0, -8): d.ellipse([s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r], fill=int(255 * (1 - r / (s / 2)) ** 2))
        g = g.filter(ImageFilter.GaussianBlur(40))
        lay = Image.new('RGBA', (s, s), rgb(color) + (0,)); lay.putalpha(g); _leak[key] = lay
    L = _leak[key]
    x = int(-L.width / 2 + (W + L.width / 2) * (0.5 + 0.5 * math.sin(t * 0.35)))
    y = int(-L.height * 0.35 + H * 0.15 * math.cos(t * 0.27))
    a = L.copy(); a.putalpha(a.getchannel('A').point(lambda v: int(v * strength)))
    img.alpha_composite(a, (x - L.width // 2, y))


def bars(img, C, h=70):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, C.W, h], fill=(0, 0, 0, 255)); d.rectangle([0, C.H - h, C.W, C.H], fill=(0, 0, 0, 255))


def hud(img, C, t, acc, freq=None):
    d = ImageDraw.Draw(img); c = rgb(acc) + (235,)
    f = font('mono', 30 if C.o == 'v' else 26)
    x0 = 60 if C.o == 'v' else 110; y0 = 200 if C.o == 'v' else 100
    if int(t * 2) % 2 == 0: d.ellipse([x0, y0 + 6, x0 + 18, y0 + 24], fill=(255, 70, 60, 255))
    d.text((x0 + 30, y0), 'LIVE', font=f, fill=c)
    if freq is not None:
        txt = '%.2f kHz' % freq; tw = d.textlength(txt, font=f)
        d.text((C.W - 60 - tw - (150 if C.o == 'v' else 0), y0), txt, font=f, fill=c)


# ---------------- text ----------------
def parse(text):
    out = []; on = False
    for tok in text.split(' '):
        st = tok.startswith('*'); en = tok.rstrip('.,!?:').endswith('*')
        w = tok.replace('*', '')
        if st: on = True
        out.append((w, on))
        if en: on = False
    return out


def layout(text, f, maxw):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); sp = d.textlength(' ', font=f)
    lines, cur, cw = [], [], 0
    for w, h in parse(text):
        ww = d.textlength(w, font=f)
        if cur and cw + sp + ww > maxw: lines.append(cur); cur, cw = [], 0
        cur.append((w, h, ww)); cw += (sp if len(cur) > 1 else 0) + ww
    if cur: lines.append(cur)
    return lines, sp


def text_layer(text, fk, size, maxw, fill=(255, 255, 255), acc='#FFB547', align='center', glow=False, lh=1.15, chars=None, box=False):
    f = font(fk, size); lines, sp = layout(text, f, maxw)
    lhp = int(size * lh)
    Wl = int(maxw + 40); Hl = int(lhp * len(lines) + size * 0.5)
    L = Image.new('RGBA', (Wl, Hl), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    shown = 0; total = sum(len(w) for ln in lines for w, _, _ in ln)
    for li, ln in enumerate(lines):
        tw = sum(x[2] for x in ln) + sp * (len(ln) - 1)
        x = (Wl - tw) / 2 if align == 'center' else 20
        y = li * lhp + 4
        for w, h, ww in ln:
            ww_draw = w
            if chars is not None:
                rem = chars - shown
                if rem <= 0: ww_draw = ''
                elif rem < len(w): ww_draw = w[:rem]
            shown += len(w)
            if ww_draw:
                col = rgb(acc) if h else fill
                if box and h:
                    d.rectangle([x - 8, y + size * 0.06, x + ww + 8, y + size * 1.1], fill=rgb(acc) + (240,)); col = (15, 15, 15)
                d.text((x, y), ww_draw, font=f, fill=tuple(col) + (255,))
            x += ww + sp
    if glow:
        g = L.filter(ImageFilter.GaussianBlur(size * 0.18)); base = Image.new('RGBA', L.size, (0, 0, 0, 0))
        base.alpha_composite(g); base.alpha_composite(g); base.alpha_composite(L); L = base
    else:
        sh = Image.new('RGBA', L.size, (0, 0, 0, 0)); sh.putalpha(L.getchannel('A').point(lambda v: int(v * 0.6)))
        sh = sh.filter(ImageFilter.GaussianBlur(6)); base = Image.new('RGBA', L.size, (0, 0, 0, 0)); base.alpha_composite(sh, (3, 5)); base.alpha_composite(L); L = base
    return L


def put_text(img, C, item, t, d, acc):
    """item: {text, font, size, fx: type|rise|slam|fade|glitch, pos: top|center|lower|left|y, at, out}"""
    at = item.get('at', 0.0); te = t - at
    if te < 0: return
    end = item.get('until', d)
    if t > end: return
    fk = item.get('font', 'sans'); size = item.get('size', 84 if C.o == 'v' else 76)
    maxw = item.get('maxw', C.tw if item.get('pos') != 'left' else C.W * 0.42)
    fx = item.get('fx', 'rise'); a = 1.0; dy = 0; sc = 1.0; chars = None
    if fx == 'type': chars = int(te * item.get('cps', 22)) + 1
    elif fx == 'rise': a = ease(te / 0.5); dy = (1 - ease(te / 0.6)) * 50
    elif fx == 'slam': k = te / 0.28; sc = 1.9 - 0.9 * eob(k); a = ease(k * 2)
    elif fx == 'fade': a = ease(te / 0.8)
    elif fx == 'zoom': sc = 1.0 + 0.08 * te / max(0.1, end - at); a = ease(te / 0.5)
    fo = item.get('fadeout', 0.25)
    if end - t < fo: a *= max(0, (end - t) / fo)
    L = text_layer(item['text'], fk, size, maxw, fill=rgb(item.get('color', '#FFFFFF')), acc=item.get('acc', acc),
                   align='left' if item.get('pos') == 'left' else 'center', glow=item.get('glow', False), chars=chars, box=item.get('box', False))
    if sc != 1.0: L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc))), Image.BILINEAR)
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
    pos = item.get('pos', 'center')
    if pos == 'left': x = item.get('x', 110); y = item.get('y', C.H / 2 - L.height / 2)
    else:
        x = C.cx - L.width / 2
        y = {'top': 250 if C.o == 'v' else 110, 'center': C.H / 2 - L.height / 2 - (60 if C.o == 'v' else 0),
             'lower': C.H * (0.66 if C.o == 'v' else 0.7) - L.height / 2}.get(pos, pos if isinstance(pos, (int, float)) else C.H / 2)
        y = item.get('y', y)
    img.alpha_composite(L, (int(x), int(y + dy)))


# ---------------- devices ----------------
def device(kind, sw, sh):
    if kind == 'phone': bez = int(sw * 0.045); rad = int(sw * 0.13)
    elif kind == 'tablet': bez = int(sw * 0.03); rad = int(sw * 0.045)
    elif kind == 'watch': bez = int(sw * 0.09); rad = int(sw * 0.24)
    else: bez = int(sw * 0.012); rad = int(sw * 0.03)
    bw, bh = sw + 2 * bez, sh + 2 * bez
    body = Image.new('RGBA', (bw + (30 if kind == 'watch' else 0), bh), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], rad + bez, fill=(24, 24, 28, 255))
    d.rounded_rectangle([3, 3, bw - 4, bh - 4], rad + bez - 3, outline=(140, 140, 150, 255), width=3)
    if kind == 'watch': d.rounded_rectangle([bw - 2, bh * 0.3, bw + 24, bh * 0.45], 8, fill=(90, 90, 96, 255))
    m = Image.new('L', (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], rad, fill=255)
    return dict(body=body, bez=bez, mask=m, kind=kind, sw=sw, sh=sh)


def draw_device(img, D, screen, cx, cy, scale=1.0, angle=0.0, island=False):
    lay = D['body'].copy()
    lay.paste(screen.convert('RGB').resize((D['sw'], D['sh'])), (D['bez'], D['bez']), D['mask'])
    if island:
        iw, ih = int(D['sw'] * 0.3), int(D['sw'] * 0.085); bw = D['sw'] + 2 * D['bez']
        ImageDraw.Draw(lay).rounded_rectangle([bw / 2 - iw / 2, D['bez'] + ih * 0.35, bw / 2 + iw / 2, D['bez'] + ih * 1.35], ih / 2, fill=(0, 0, 0, 255))
    pad = 60; out = Image.new('RGBA', (lay.width + 2 * pad, lay.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('L', out.size, 0); ImageDraw.Draw(sh).rounded_rectangle([pad + 10, pad + 30, pad + lay.width - 10, pad + lay.height + 20], 60, fill=170)
    shadow = Image.new('RGBA', out.size, (0, 0, 0, 255)); shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(28)))
    out.alpha_composite(shadow); out.alpha_composite(lay, (pad, pad))
    if scale != 1.0: out = out.resize((max(1, int(out.width * scale)), max(1, int(out.height * scale))), Image.BILINEAR)
    if angle: out = out.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(out, (int(cx - out.width / 2), int(cy - out.height / 2)))


# ---------------- end card ----------------
def end_card(img, C, app, t, acc, tagline):
    a = ease(t / 0.7)
    s = 300 if C.o == 'v' else 240
    ic = Image.open(os.path.join(ROOT, 'assets', 'icons', app['icon'])).convert('RGBA').resize((s, s), Image.LANCZOS)
    m = Image.new('L', ic.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], int(s * 0.225), fill=255)
    ic.putalpha(Image.composite(ic.getchannel('A'), Image.new('L', ic.size, 0), m))
    sc = 0.6 + 0.4 * eob(t / 0.6); ic2 = ic.resize((int(s * sc), int(s * sc)), Image.BILINEAR)
    ic2.putalpha(ic2.getchannel('A').point(lambda v: int(v * a)))
    cy0 = (C.H * 0.3) if C.o == 'v' else C.H * 0.26
    img.alpha_composite(ic2, (int(C.cx - ic2.width / 2), int(cy0 - ic2.height / 2)))
    y = cy0 + s / 2 + 40
    for txt, fk, sz, col, delay in [(app['name'], 'sans', 110 if C.o == 'v' else 96, '#FFFFFF', 0.25),
                                    (tagline, 'serifi', 58 if C.o == 'v' else 50, acc, 0.5),
                                    ('Search "%s" on the App Store & Google Play' % app['search'], 'sansm', 44 if C.o == 'v' else 38, '#E8E8E8', 0.8)]:
        L = text_layer(txt, fk, sz, C.tw, fill=rgb(col), glow=(fk == 'sans'))
        aa = ease((t - delay) / 0.5)
        if aa > 0:
            L.putalpha(L.getchannel('A').point(lambda v: int(v * aa)))
            img.alpha_composite(L, (int(C.cx - L.width / 2), int(y + (1 - aa) * 30)))
        y += L.height + (18 if C.o == 'v' else 10)
    lg = Image.open(LOGO).convert('RGBA').resize((60, 60), Image.LANCZOS); f3 = font('sansm', 32)
    txt = 'by ORIENTPRO  ·  orlproducts.com'; tw = ImageDraw.Draw(img).textlength(txt, font=f3)
    aa = ease((t - 1.1) / 0.5); x0 = C.cx - (tw + 76) / 2; yb = C.bottom - (130 if C.o == 'v' else 70)
    if aa > 0:
        lg.putalpha(lg.getchannel('A').point(lambda v: int(v * aa))); img.alpha_composite(lg, (int(x0), int(yb)))
        ImageDraw.Draw(img).text((x0 + 76, yb + 12), txt, font=f3, fill=(235, 235, 235, int(255 * aa)))


# ---------------- SFX ----------------
def sfx_track(total, events, seed=5):
    n = int(total * SR) + SR; out = np.zeros(n, np.float32); rng = np.random.default_rng(seed)
    def add(t0, sig):
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i]
    for ev in events:
        k = ev['k']; t0 = ev['t']; dur = ev.get('d', 0.6); g = ev.get('g', 1.0)
        m = int(dur * SR); tt = np.arange(m) / SR
        if k == 'static':
            x = rng.normal(0, 1, m).astype(np.float32)
            x = np.convolve(x, np.ones(6) / 6, 'same')  # soft lowpass
            env = np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.15)
            crackle = (rng.random(m) > 0.9985) * rng.normal(0, 3, m)
            add(t0, (x * 0.25 + crackle * 0.3) * env * g)
        elif k == 'sweep':  # tuning a dial: heterodyne whistle + noise
            f = np.linspace(ev.get('f0', 2400), ev.get('f1', 300), m)
            ph = 2 * np.pi * np.cumsum(f) / SR
            x = 0.18 * np.sin(ph) + 0.12 * rng.normal(0, 1, m) * (0.5 + 0.5 * np.sin(tt * 37))
            env = np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.1)
            add(t0, x * env * g)
        elif k == 'hit':
            x = np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 3.2) * 0.9 + rng.normal(0, 1, m) * np.exp(-tt * 30) * 0.4
            add(t0, x.astype(np.float32) * g)
        elif k == 'whoosh':
            x = rng.normal(0, 1, m); x = np.convolve(x, np.ones(18) / 18, 'same')
            env = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 2
            add(t0, (x * env * 0.9 * g).astype(np.float32))
        elif k == 'morse':  # "CQ" at 700 Hz
            unit = ev.get('u', 0.07); code = ev.get('code', '-.-. --.-'); tcur = 0
            for ch in code:
                if ch == ' ': tcur += unit * 3; continue
                ln = unit * (3 if ch == '-' else 1); mm = int(ln * SR); t2 = np.arange(mm) / SR
                tone = 0.35 * np.sin(2 * np.pi * 700 * t2) * np.minimum(1, t2 / 0.005) * np.minimum(1, (ln - t2) / 0.005)
                add(t0 + tcur, tone.astype(np.float32) * g); tcur += ln + unit
        elif k == 'tick':
            for q in range(int(dur / 0.5)):
                mm = int(0.012 * SR); t2 = np.arange(mm) / SR
                add(t0 + q * 0.5, (0.5 * np.sin(2 * np.pi * 1000 * t2) * np.exp(-t2 * 200)).astype(np.float32) * g)
    return out


# ---------------- render ----------------
def render(spec, app, outdir):
    C = Canvas(spec['orient']); W, H = C.W, C.H; acc = spec['accent']; style = spec.get('style', 'cine')
    shots = spec['shots']; total = sum(s['dur'] for s in shots)
    raw = '/tmp/tr_%s.mp4' % os.path.splitext(spec['file'])[0]
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS),
                            '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '10M', '-bufsize', '20M',
                            '-threads', '2', '-pix_fmt', 'yuv420p', raw], stdin=subprocess.PIPE)
    wf = Waterfall(seed=len(spec['file']))
    events = list(spec.get('sfx', []))
    fi = 0; T0 = 0.0; last = None; prev_frame = None
    for si, s in enumerate(shots):
        d = s['dur']; n = int(round(d * FPS)); kind = s['type']
        for ev in s.get('sfx', []): e = dict(ev); e['t'] = T0 + ev.get('t', 0); events.append(e)
        src = None; scr = None; D = None; stat = None
        if s.get('clip'): src = Clip(broll_path(s['clip'], C.o), (W, H), s.get('start', 0), s.get('speed', 1.0))
        if kind in ('phone', 'tablet', 'watch', 'wide'):
            dev = 'phone' if kind == 'phone' else kind
            if C.o == 'v':
                sw = {'phone': 600, 'tablet': 900, 'watch': 520, 'wide': 960}[dev]
            else:
                sw = {'phone': 400, 'tablet': 980, 'watch': 380, 'wide': 1300}[dev]
            ratio = s.get('ratio', 2.17)
            if C.o == 'h' and dev == 'phone': sw = int(930 / ratio)
            sh = int(sw * ratio)
            if C.o == 'v' and dev == 'phone' and sh > 1130: sh = 1130; sw = int(sh / ratio)
            D = device(dev, sw, sh)
            if s.get('image'): stat = Image.open(os.path.expanduser(s['image']) if s['image'].startswith('~') else os.path.join(ROOT, s['image'])).convert('RGB')
            else: scr = Clip(os.path.join(KHO, 'real', s['file']), (sw, sh), s.get('fstart', 0), s.get('fspeed', 1.0), s.get('crop'))
        for k in range(n):
            t = k / FPS; T = T0 + t
            if src is not None:
                arr = src.next(); last = arr if arr is not None else last
            # background
            if kind == 'broll' and last is not None:
                z = 1 + s.get('zoom', 0.07) * (t / d)
                im = Image.fromarray(last)
                if z != 1: cw, ch = int(W / z), int(H / z); im = im.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
                fr = grade(np.asarray(im), C, style, fi, dark=s.get('dark', 0.3))
            elif kind in ('phone', 'tablet', 'watch', 'wide', 'slam', 'end', 'black') and last is not None and s.get('clip'):
                fr = blur(last, C, dark=s.get('dark', 0.55)) if kind != 'slam' else grade(last, C, style, fi, dark=s.get('dark', 0.45))
            else:
                fr = Image.new('RGBA', (W, H), rgb(spec.get('bg', '#06080c')) + (255,))
            if s.get('waterfall'):
                wa = s['waterfall'] if isinstance(s['waterfall'], float) else 0.35
                fr.alpha_composite(wf.image(T, W, H, wa))
                fr = Image.fromarray((np.asarray(fr.convert('RGB')).astype(np.float32) * C.vig).astype(np.uint8)).convert('RGBA')
            if s.get('leak', spec.get('leak')): light_leak(fr, T, spec.get('leak_color', '#FF8A2A'), s.get('leak_strength', 0.28))
            # device
            if D is not None:
                a_in = ease(t / 0.55)
                if C.o == 'v': cx, cy = C.cx, (1150 if kind == 'phone' else 1080) + (1 - a_in) * 240
                else:
                    cx = W * (0.73 if kind in ('phone', 'watch') else 0.5); cy = H * (0.52 if kind != 'wide' else 0.58) + (1 - a_in) * 160
                scr_im = Image.fromarray(scr.next()) if scr is not None else stat
                ang = s.get('tilt', 0) * math.sin(t * 0.9)
                scale = s.get('scale', 1.0) * (1 + s.get('push', 0.05) * t / d)
                draw_device(fr, D, scr_im, cx, cy, scale=scale, angle=ang, island=(kind == 'phone' and s.get('island', True)))
            if kind == 'end': end_card(fr, C, app, t, acc, spec['tagline'])
            for it in s.get('text', []): put_text(fr, C, it, t, d, acc)
            if s.get('hud', spec.get('hud')): hud(fr, C, T, acc, s.get('freq'))
            if style in ('cine', 'night', 'warm') and spec.get('bars', True): bars(fr, C, 60 if C.o == 'v' else 70)
            if app.get('disclaimer'): pass
            # transitions in
            tr = s.get('tin', spec.get('tin', 'dip'))
            if si > 0 and t < 0.3:
                if tr == 'dip': fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - t / 0.3)))))
                elif tr == 'flash': fr.alpha_composite(Image.new('RGBA', (W, H), (255, 245, 230, int(230 * (1 - t / 0.25)) if t < 0.25 else 0)))
                elif tr == 'glitch' and k < 6:
                    a2 = np.asarray(fr).copy(); off = (6 - k) * 16
                    a2[..., 0] = np.roll(a2[..., 0], off, 1); a2[..., 2] = np.roll(a2[..., 2], -off, 1)
                    for b0 in range(0, H, 90): a2[b0:b0 + 30] = np.roll(a2[b0:b0 + 30], (off * 3) * (1 if b0 % 180 else -1), 1)
                    fr = Image.fromarray(a2)
                elif tr == 'punch':
                    z = 1 + 0.18 * (1 - ease(t / 0.3)); cw, ch = int(W / z), int(H / z)
                    fr = fr.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H), Image.BILINEAR)
                elif tr == 'xfade' and prev_frame is not None:
                    fr = Image.blend(prev_frame, fr, ease(t / 0.3))
            if T < 0.4: fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - T / 0.4)))))
            if total - T < 0.5: fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * (1 - (total - T) / 0.5)))))
            out = fr.convert('RGB'); enc.stdin.write(out.tobytes()); fi += 1
            if k == n - 1: prev_frame = out.convert('RGBA')
        for c in (src, scr):
            if c: c.close()
        T0 += d
    enc.stdin.close(); enc.wait()
    # audio
    sfx = sfx_track(total, events)
    wav = raw.replace('.mp4', '_sfx.wav')
    pcm = np.clip(sfx * 0.8, -1, 1)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', wav], input=pcm.astype(np.float32).tobytes())
    os.makedirs(outdir, exist_ok=True); out = os.path.join(outdir, spec['file'])
    m = os.path.join(MUSIC, 'mixkit_%s.mp3' % spec['music'])
    mv = spec.get('music_vol', 1.0)
    fc = ('[1:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,volume=%.2f,afade=t=in:d=%.2f,afade=t=out:st=%.2f:d=2.0[m];'
          '[2:a]aformat=channel_layouts=stereo,volume=%.2f[s];[m][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]') % (total, mv, spec.get('music_fadein', 0.8), total - 2.1, spec.get('sfx_vol', 0.9))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-ss', str(spec.get('music_start', 0)), '-i', m, '-i', wav,
                    '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', out], check=True)
    os.remove(raw); os.remove(wav)
    return out


if __name__ == '__main__':
    S = json.load(open(sys.argv[1])); outdir = sys.argv[2]
    flt = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else None
    for sp in S['films']:
        if flt and flt not in sp['file']: continue
        o = os.path.join(outdir, sp['file'])
        if os.path.exists(o) and '--force' not in sys.argv: print('skip', o); continue
        print(render(sp, S['app'], outdir), flush=True)
