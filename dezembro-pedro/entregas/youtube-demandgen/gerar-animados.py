# Vídeos animados YouTube Demand Gen (12 s, só frasco, zoom leve + texto, fim com logo)
# uso: python3 gerar-animados.py [produto] [formato] [--preview]
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', 'pmax-estaticos')
OUT = os.path.join(D, 'animados'); os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
NAVY = (27, 42, 107); CREAM = (255, 252, 244)
FPS, DUR = 30, 12.0

PRODS = {
  'hair':  dict(img=f'{P}/pmax-hair-quadrado-1200x1200.jpg', nome='Hair Botanika',
               l1='Biotina · Zinco · Cisteína · Silício', l2='Cabelos, unhas e pele'),
  'trimg': dict(img=f'{P}/pmax-trimg-quadrado-1200x1200.jpg', nome='Tri[Mg] Complex',
               l1='Magnésio 3 em 1', l2='Rápida absorção'),
  'tetra': dict(img=f'{D}/tetravit/tetra-quadrado.png', nome='TetraVit D',
               l1='Vitaminas A, D, E e K', l2='Em gotas'),
  'omega': dict(img=f'{P}/pmax-omega-quadrado-1200x1200.jpg', nome='Super Ômega 3 + CoQ10',
               l1='Ômega 3 concentrado + CoQ10', l2=None),
}
FMTS = {'vertical': (1080, 1920), 'horizontal': (1920, 1080), 'quadrado': (1080, 1080)}

def font(w, s): return ImageFont.truetype(F + {'b': 'Inter-Bold.otf', 'x': 'Inter-ExtraBold.otf', 'm': 'Inter-Medium.otf'}[w], s)

def pill(text, s, fg=CREAM, bg=NAVY, w='b'):
    f = font(w, s); l, t, r, b = f.getbbox(text); px, py = int(s * .7), int(s * .45)
    im = Image.new('RGBA', (r - l + 2 * px, b - t + 2 * py), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=im.height // 2, fill=bg + (235,))
    d.text((px - l, py - t), text, font=f, fill=fg); return im

def word(text, s, fill=NAVY, w='x'):
    f = font(w, s); l, t, r, b = f.getbbox(text)
    im = Image.new('RGBA', (r - l + 8, b - t + 8), (0, 0, 0, 0)); ImageDraw.Draw(im).text((4 - l, 4 - t), text, font=f, fill=fill); return im

LOGO = Image.open(os.path.join(D, 'marca', 'logo-c.png')).convert('RGBA')  # logo oficial (Shopify)
def logo(h): return LOGO.resize((round(LOGO.width * h / LOGO.height), h), Image.LANCZOS)

def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def fadein(t, t0, d=.6): return ease((t - t0) / d)

def put(fr, layer, x, y, a, dy=0):
    if a <= 0: return
    if a < 1:
        layer = layer.copy(); al = layer.getchannel('A').point(lambda v: int(v * a)); layer.putalpha(al)
    fr.alpha_composite(layer, (int(x), int(y + dy * (1 - a))))

def zoomed(src, size, t, cx=.5, cy=.5):
    s = 1.03 + 0.09 * (t / DUR)  # zoom lento 1.03 -> 1.12
    W, H = size; sw, sh = src.size; k = s * W / sw
    a, e = 1 / k, 1 / k; c = cx * sw - (W / 2) / k; f = cy * sh - (H / 2) / k
    return src.transform(size, Image.AFFINE, (a, 0, c, 0, e, f), Image.BICUBIC)

def render(pk, fk, preview=False):
    p = PRODS[pk]; W, H = FMTS[fk]
    src = Image.open(p['img']).convert('RGB').resize((1080, 1080), Image.LANCZOS)
    # camadas fixas
    if fk == 'quadrado':
        sq, sqpos, bg = 1080, (0, 0), None
    else:
        sq, sqpos = 1080, ((0, 420) if fk == 'vertical' else (840, 0))
        soft = src.filter(ImageFilter.GaussianBlur(6))
        if fk == 'vertical':  # estende a cor das bordas de cima/baixo
            top = soft.crop((0, 4, 1080, 5)).resize((1080, 420)); bot = soft.crop((0, 1075, 1080, 1076)).resize((1080, 420))
            bg = Image.new('RGB', (W, H)); bg.paste(top, (0, 0)); bg.paste(bot, (0, 1500)); bg.paste(soft, (0, 420))
        else:  # estende a borda esquerda
            left = soft.crop((4, 0, 5, 1080)).resize((840, 1080)).filter(ImageFilter.GaussianBlur(28)); bg = Image.new('RGB', (W, H)); bg.paste(left, (0, 0)); bg.paste(soft, (840, 0))
        bg = bg.filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
        m = Image.new('L', (1080, 1080), 255); dm = ImageDraw.Draw(m); FE = 90
        for k in range(FE):
            v = int(255 * k / FE)
            if fk == 'vertical': dm.line((0, k, 1079, k), fill=v); dm.line((0, 1079 - k, 1079, 1079 - k), fill=v)
            else: dm.line((k, 0, k, 1079), fill=v)
        MASK = m
    logo_s = logo(56 if fk != 'quadrado' else 46)
    nome = word(p['nome'], 58 if fk == 'vertical' else 50, w='b')
    l1 = pill(p['l1'], 40 if fk == 'vertical' else 34)
    l2 = pill(p['l2'], 40 if fk == 'vertical' else 34, fg=NAVY, bg=CREAM) if p['l2'] else None
    end_logo = logo(100 if fk != 'quadrado' else 80)
    end_nome = word(p['nome'], 52 if fk != 'quadrado' else 42, w='b')

    if fk == 'vertical':
        L = dict(logo=((W - logo_s.width) / 2, 150), nome=((W - nome.width) / 2, 260),
                 l1=((W - l1.width) / 2, 1560), l2=((W - (l2.width if l2 else 0)) / 2, 1660), endc=(W / 2, 1640))
    elif fk == 'horizontal':
        L = dict(logo=(70, 110), nome=(70, 215), l1=(70, 520), l2=(70, 610), endc=(420, 520))
    else:
        L = dict(logo=(48, 44), nome=None, l1=((W - l1.width) / 2, 900), l2=((W - (l2.width if l2 else 0)) / 2, 975), endc=(W / 2, 960))

    n = int(FPS * DUR)
    frames = [int(FPS * 1.2), int(FPS * 4.5), int(FPS * 11.2)] if preview else range(n)
    if preview:
        shots = []
    else:
        out = f'{OUT}/yt-animado-{pk}-{fk}-{W}x{H}.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo', '-shortest',
                               '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                               '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in frames:
        t = i / FPS
        fr = bg.copy() if bg is not None else Image.new('RGBA', (W, H))
        z = zoomed(src, (sq, sq), t, .5, .49).convert('RGBA')
        if bg is not None: z.putalpha(MASK)
        fr.alpha_composite(z, sqpos)
        endt = fadein(t, 10.0, .5); txt = 1 - endt
        if fk == 'quadrado':  # véu suave atrás dos textos de baixo
            veil = Image.new('RGBA', (W, 260), (255, 255, 255, 0)); dv = ImageDraw.Draw(veil)
            for yy in range(260): dv.line((0, yy, W, yy), fill=(255, 252, 244, int(150 * yy / 260)))
            fr.alpha_composite(veil, (0, H - 260))
        put(fr, logo_s, *L['logo'], fadein(t, .2) * txt, dy=20)
        if L['nome']: put(fr, nome, *L['nome'], fadein(t, .6) * txt, dy=20)
        put(fr, l1, *L['l1'], fadein(t, 1.5) * txt, dy=40)
        if l2: put(fr, l2, *L['l2'], fadein(t, 3.5) * txt, dy=40)
        if endt > 0:  # fim: produto + logo (últimos 2 s)
            cx, cy = L['endc']
            card = Image.new('RGBA', (max(end_logo.width, end_nome.width) + 120, end_logo.height + end_nome.height + 110), (0, 0, 0, 0))
            ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=36, fill=CREAM + (235,))
            card.alpha_composite(end_logo, ((card.width - end_logo.width) // 2, 40))
            card.alpha_composite(end_nome, ((card.width - end_nome.width) // 2, 40 + end_logo.height + 24))
            put(fr, card, cx - card.width / 2, cy - card.height / 2, endt, dy=30)
        rgb = fr.convert('RGB')
        if preview: shots.append(rgb)
        else: ff.stdin.write(rgb.tobytes())
    if preview: return shots
    ff.stdin.close(); ff.wait(); return out

if __name__ == '__main__':
    pks = [sys.argv[1]] if len(sys.argv) > 1 and sys.argv[1] in PRODS else list(PRODS)
    fks = [sys.argv[2]] if len(sys.argv) > 2 and sys.argv[2] in FMTS else list(FMTS)
    if '--preview' in sys.argv:
        for pk in pks:
            for fk in fks:
                for j, im in enumerate(render(pk, fk, True)): im.save(f'{OUT}/prev-{pk}-{fk}-{j}.jpg', quality=80)
    else:
        for pk in pks:
            for fk in fks: print(render(pk, fk))
