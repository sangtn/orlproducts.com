#!/usr/bin/env python3
"""ORIENTPRO In-App Event short films: event card (1920x1080) + event details (1080x1920).
Storytelling scenes: kinetic text with *highlight*, real app screens in a drawn iPhone,
floating 3D shapes, end card. Bottom ~third kept clear + darkened (Apple overlays event text there).
Usage: python3 build_iae_film.py <spec.json> <assets_root> <outdir> [v|h]
"""
import json, os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
_f = {}


def font(path, s):
    k = (path, int(s))
    if k not in _f: _f[k] = ImageFont.truetype(path, int(s))
    return _f[k]


def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def eio(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def parse_hl(text):
    out = []; hl = False
    for i, part in enumerate(text.split('*')):
        for w in part.split():
            out.append((w, hl))
        hl = not hl
    return out


class Film:
    def __init__(self, spec, root, orient):
        self.S = spec; self.root = root; self.o = orient
        self.W, self.H = (1080, 1920) if orient == 'v' else (1920, 1080)
        self.acc = rgb(spec['accent'])
        self.FB = spec['font_bold']; self.FM = spec['font_med']
        W, H = self.W, self.H
        # background gradient + vignette (static)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        t = (yy / H * 0.75 + xx / W * 0.25)[..., None]
        top = np.array(rgb(spec['top']), np.float32); bot = np.array(rgb(spec['bot']), np.float32)
        bg = top * (1 - t) + bot * t
        vig = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.7)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2, 0, 1)
        self.bg = (bg * vig[..., None]).astype(np.float32)
        # bottom darkening band for Apple's text overlay
        band0 = 0.58 if orient == 'v' else 0.55
        a = np.clip((yy / H - band0) / (1 - band0), 0, 1) ** 1.2 * 0.78
        self.band = a[..., None].astype(np.float32)
        rng = np.random.default_rng(7)
        self.grain = [(rng.normal(0, 1, (H // 2, W // 2)) * 6).astype(np.float32) for _ in range(5)]
        # glow blob
        self.glow = self._glow()
        self.shapes = [Image.open(os.path.join(root, p)).convert('RGBA') for p in spec.get('shapes', [])]
        self.icon = Image.open(os.path.join(root, spec['icon'])).convert('RGBA')

    def _glow(self):
        W, H = self.W, self.H
        g = Image.new('L', (W // 4, H // 4), 0); d = ImageDraw.Draw(g)
        r = min(W, H) // 6
        d.ellipse([W // 8 - r, H // 8 - r, W // 8 + r, H // 8 + r], fill=255)
        g = g.filter(ImageFilter.GaussianBlur(r * 0.6)).resize((W, H), Image.BILINEAR)
        return (np.asarray(g, np.float32) / 255.0)[..., None]

    # ---------- layout ----------
    def text_box(self):
        """(x_center_or_left, top_y, width, align) for story text."""
        if self.o == 'v':
            return dict(x=self.W / 2, y=150, w=self.W - 160, align='center', size=82)
        return dict(x=140, y=230, w=820, align='left', size=88)

    def phone_pos(self):
        if self.o == 'v':
            return dict(cx=self.W / 2, top=560, sw=520)
        return dict(cx=1440, top=95, sw=350)

    # ---------- drawing ----------
    def draw_text(self, img, text, alpha, t_in):
        tb = self.text_box(); size = tb['size']
        f = font(self.FB, size); d = ImageDraw.Draw(img)
        words = parse_hl(text); sp = d.textlength(' ', font=f)
        lines = []; cur = []; cw = 0
        for w, h in words:
            ww = d.textlength(w, font=f)
            if cur and cw + sp + ww > tb['w']:
                lines.append((cur, cw)); cur = []; cw = 0
            cw = cw + (sp if cur else 0) + ww; cur.append((w, h, ww))
        if cur: lines.append((cur, cw))
        lh = int(size * 1.18); y = tb['y']
        layer = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        wi = 0
        for li, (ln, lw) in enumerate(lines):
            x = tb['x'] - lw / 2 if tb['align'] == 'center' else tb['x']
            for w, h, ww in ln:
                k = ease((t_in - 0.07 * wi) / 0.45); wi += 1
                a = int(255 * alpha * k); dy = int((1 - k) * 34)
                if h:
                    pad = 12
                    ld.rounded_rectangle([x - pad, y + dy + 6, x + ww + pad, y + dy + size + 14], 14,
                                         fill=self.acc + (int(a * 0.95),))
                    ld.text((x, y + dy), w, font=f, fill=(20, 16, 18, a))
                else:
                    ld.text((x + 3, y + dy + 4), w, font=f, fill=(0, 0, 0, int(a * 0.45)))
                    ld.text((x, y + dy), w, font=f, fill=(255, 250, 246, a))
                x += ww + sp
            y += lh
        img.alpha_composite(layer)
        return y

    def phone(self, screen, sw):
        sh = int(sw * screen.height / screen.width)
        b = int(sw * 0.045); R = int(sw * 0.16)
        PW, PH = sw + 2 * b, sh + 2 * b
        pad = 60
        im = Image.new('RGBA', (PW + 2 * pad, PH + 2 * pad), (0, 0, 0, 0))
        sh_l = Image.new('L', im.size, 0)
        ImageDraw.Draw(sh_l).rounded_rectangle([pad + 10, pad + 30, pad + PW + 10, pad + PH + 30], R + b, fill=170)
        sh_l = sh_l.filter(ImageFilter.GaussianBlur(28))
        im.paste((0, 0, 0, 255), (0, 0), sh_l)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([pad, pad, pad + PW, pad + PH], R + b, fill=(28, 28, 32, 255))
        d.rounded_rectangle([pad + 2, pad + 2, pad + PW - 2, pad + PH - 2], R + b - 2, outline=(90, 90, 98, 255), width=2)
        m = Image.new('L', (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], R, fill=255)
        im.paste(screen.resize((sw, sh), Image.LANCZOS).convert('RGB'), (pad + b, pad + b), m)
        # dynamic island
        iw, ih = int(sw * 0.30), int(sw * 0.085)
        d.rounded_rectangle([pad + PW / 2 - iw / 2, pad + b + int(sw * 0.03), pad + PW / 2 + iw / 2, pad + b + int(sw * 0.03) + ih], ih // 2, fill=(0, 0, 0, 255))
        return im

    def screen_img(self, s):
        im = Image.open(os.path.join(self.root, s['shot'])).convert('RGB')
        if s.get('crop'):
            x0, y0, x1, y1 = s['crop']; im = im.crop((x0, y0, x1, y1))
        return im

    def frame_base(self, fi, T):
        W, H = self.W, self.H
        drift = 0.5 + 0.5 * math.sin(T * 0.6)
        g = np.roll(self.glow, int((T * 40) % W) - W // 3, axis=1)
        arr = self.bg + g * np.array(self.acc, np.float32) * (0.22 + 0.08 * drift)
        return arr

    def finish(self, img_rgba, fi):
        arr = np.asarray(img_rgba.convert('RGB'), np.float32)
        arr = arr * (1 - self.band)
        gr = self.grain[fi % len(self.grain)]
        gr = np.repeat(np.repeat(gr, 2, 0), 2, 1)[:self.H, :self.W, None]
        arr = arr + gr
        return np.clip(arr, 0, 255).astype(np.uint8)

    # ---------- scenes ----------
    def render(self, out_path):
        S = self.S; W, H = self.W, self.H
        scenes = S['scenes']; total = sum(s['dur'] for s in scenes)
        raw = out_path + '.raw.mp4'
        enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H),
                                '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                                '-pix_fmt', 'yuv420p', raw], stdin=subprocess.PIPE)
        fi = 0; t0 = 0.0; prev_last = None
        pp = self.phone_pos()
        for si, s in enumerate(scenes):
            d = s['dur']; n = int(round(d * FPS)); kind = s['type']
            clip = None; static_phone = None
            bgl = None
            if s.get('bgshot'):
                b0 = Image.open(os.path.join(self.root, s['bgshot'])).convert('RGB')
                if s.get('bgcrop'): b0 = b0.crop(tuple(s['bgcrop']))
                sc = max(W / b0.width, H / b0.height) * 1.15
                b0 = b0.resize((int(b0.width * sc), int(b0.height * sc)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
                bgl = b0
            if kind == 'screen':
                static_phone = self.phone(self.screen_img(s), pp['sw'])
            elif kind == 'rec':
                sw = pp['sw']; rw = 600; rh = int(rw * s['ratio'])
                vf = 'setpts=PTS/%.3f,fps=30,scale=%d:%d' % (s.get('speed', 1.0), rw, rh)
                clip = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', str(s.get('start', 0)), '-i', os.path.join(self.root, s['file']),
                                         '-vf', vf, '-an', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
                nb = rw * rh * 3; last = None
            for k in range(n):
                t = k / FPS; T = t0 + t
                base = self.frame_base(fi, T)
                img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')
                if bgl is not None:
                    z = 1 + 0.06 * t / d; bw, bh = int(bgl.width / z), int(bgl.height / z)
                    cx0, cy0 = bgl.width // 2, int(bgl.height * 0.45)
                    cr = bgl.crop((cx0 - bw // 2, cy0 - bh // 2, cx0 + bw // 2, cy0 + bh // 2)).resize((W, H), Image.BILINEAR)
                    cr.putalpha(int(255 * s.get('bgalpha', 0.4)))
                    img.alpha_composite(cr)
                # floating shapes
                if self.shapes and kind in ('title', 'end', 'screen', 'rec'):
                    for j, sh in enumerate(self.shapes[:2] if kind != 'title' else self.shapes):
                        sc = (0.55 if kind == 'title' else 0.32) * min(W, H) / sh.width
                        if self.o == 'h': sc *= 1.1
                        a = 0.95 if kind == 'title' else 0.35
                        im = sh.resize((int(sh.width * sc), int(sh.height * sc)), Image.BILINEAR)
                        im = im.rotate(math.sin(T * 0.5 + j) * 8 + T * 6 * (1 if j % 2 else -1), resample=Image.BILINEAR, expand=True)
                        if a < 1:
                            al = np.asarray(im.getchannel('A'), np.float32) * a
                            im.putalpha(Image.fromarray(al.astype(np.uint8)))
                        pos = s.get('shape_pos', S.get('shape_pos_' + self.o, [[0.7, 0.62], [0.2, 0.75], [0.85, 0.3], [0.15, 0.4]]))[j % 4]
                        x = int(pos[0] * W - im.width / 2 + math.sin(T * 0.7 + j * 2) * 22)
                        y = int(pos[1] * H - im.height / 2 + math.cos(T * 0.6 + j) * 26)
                        img.alpha_composite(im, (x, y))
                if kind in ('screen', 'rec'):
                    kin = ease(t / 0.7)
                    if kind == 'rec':
                        b = clip.stdout.read(nb)
                        if len(b) == nb: last = Image.frombytes('RGB', (rw, rh), b)
                        ph = self.phone(last, pp['sw'])
                    else:
                        ph = static_phone
                    float_y = math.sin(T * 1.1) * 8
                    x = int(pp['cx'] - ph.width / 2 + (1 - kin) * (0 if self.o == 'v' else 160))
                    y = int(pp['top'] - 60 + (1 - kin) * (220 if self.o == 'v' else 60) + float_y)
                    zoom = 1 + 0.03 * (t / d)
                    if zoom != 1:
                        ph2 = ph.resize((int(ph.width * zoom), int(ph.height * zoom)), Image.BILINEAR)
                        x -= (ph2.width - ph.width) // 2; y -= int((ph2.height - ph.height) * 0.1); ph = ph2
                    if kin < 1:
                        al = np.asarray(ph.getchannel('A'), np.float32) * kin
                        ph = ph.copy(); ph.putalpha(Image.fromarray(al.astype(np.uint8)))
                    img.alpha_composite(ph, (x, y))
                if kind == 'end':
                    self.end_card(img, t)
                elif s.get('text'):
                    out_a = 1 - eio((t - (d - 0.35)) / 0.35) if si < len(scenes) - 1 else 1
                    self.draw_text(img, s['text'], out_a, t / 1.0 * 1.0)
                    if s.get('sub'):
                        self.sub_text(img, s['sub'], ease((t - 0.5) / 0.5) * out_a)
                self.brand(img)
                fr = self.finish(img, fi)
                # crossfade from previous scene's last frame
                if prev_last is not None and k < 9:
                    a = eio(k / 9)
                    fr = (fr.astype(np.float32) * a + prev_last.astype(np.float32) * (1 - a)).astype(np.uint8)
                enc.stdin.write(fr.tobytes()); fi += 1
                last_fr = fr
            prev_last = last_fr; t0 += d
            if clip: clip.kill()
        enc.stdin.close(); enc.wait()
        m = os.path.join(self.root, S['music'])
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-ss', str(S.get('music_start', 0)), '-i', m,
                        '-filter_complex', '[1:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st=%.2f:d=1.6,loudnorm=I=-16:TP=-1.5:LRA=11[a]' % (total, total - 1.7),
                        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest',
                        '-movflags', '+faststart', out_path], check=True)
        os.remove(raw)

    def sub_text(self, img, text, alpha):
        tb = self.text_box(); f = font(self.FB, 46 if self.o == 'v' else 42)
        d = ImageDraw.Draw(img); y = tb['y'] - 74
        tw = d.textlength(text, font=f)
        x = tb['x'] - tw / 2 if tb['align'] == 'center' else tb['x']
        d.text((x, y), text, font=f, fill=self.acc + (int(255 * alpha),))

    def brand(self, img):
        S = self.S; ic = self.icon.resize((56, 56), Image.LANCZOS)
        m = Image.new('L', (56, 56), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 55, 55], 13, fill=255)
        x, y = (60, 60)
        img.paste(ic, (x, y), m)
        d = ImageDraw.Draw(img); f = font(self.FB, 34)
        d.text((x + 72, y + 9), S['app_name'], font=f, fill=(255, 255, 255, 235))

    def end_card(self, img, t):
        S = self.S; W, H = self.W, self.H
        k = ease(t / 0.6); d = ImageDraw.Draw(img)
        isz = 260 if self.o == 'v' else 220
        ic = self.icon.resize((isz, isz), Image.LANCZOS)
        m = Image.new('L', (isz, isz), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, isz - 1, isz - 1], int(isz * 0.225), fill=int(255 * k))
        cy = int(H * (0.25 if self.o == 'v' else 0.16)) + int((1 - k) * 40)
        img.paste(ic, (int(W / 2 - isz / 2), cy), m)
        f1 = font(self.FB, 92 if self.o == 'v' else 84); f2 = font(self.FM, 50 if self.o == 'v' else 44)
        y = cy + isz + 50
        for txt, f, col in ((S['app_name'], f1, (255, 255, 255)), (S['end_line'], f2, self.acc)):
            tw = d.textlength(txt, font=f)
            a = int(255 * ease((t - 0.25) / 0.5))
            d.text((W / 2 - tw / 2, y), txt, font=f, fill=col + (a,)); y += int(f.size * 1.35)
        f3 = font(self.FM, 40 if self.o == 'v' else 36); txt = S['end_small']
        tw = d.textlength(txt, font=f3); a = int(255 * ease((t - 0.6) / 0.5))
        d.rounded_rectangle([W / 2 - tw / 2 - 30, y + 14, W / 2 + tw / 2 + 30, y + 14 + 76], 38, outline=(255, 255, 255, a), width=3)
        d.text((W / 2 - tw / 2, y + 28), txt, font=f3, fill=(255, 255, 255, a))


def still(path_mp4, at, out):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(at), '-i', path_mp4, '-frames:v', '1', '-q:v', '2', out], check=True)


if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); root = sys.argv[2]; outdir = sys.argv[3]
    which = sys.argv[4] if len(sys.argv) > 4 else 'vh'
    os.makedirs(outdir, exist_ok=True)
    for o in which:
        name = 'EventDetails_Video_1080x1920.mp4' if o == 'v' else 'EventCard_Video_1920x1080.mp4'
        out = os.path.join(outdir, name)
        Film(spec, root, o).render(out)
        still(out, spec.get('cover_at', 4.5), out.replace('_Video_', '_').replace('.mp4', '.jpg'))
        print(out, flush=True)
