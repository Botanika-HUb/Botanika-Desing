import os, html, math, random, json
D = os.path.dirname(os.path.abspath(__file__))
E = html.escape

# ---------- elementos flutuantes (SVG) ----------
def capsule(c1, c2):
    return f'''<svg viewBox="0 0 120 52"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<path d="M26 2h34v48H26A24 24 0 0 1 26 2z" fill="{c1}"/><path d="M60 2h34a24 24 0 0 1 0 48H60z" fill="{c2}"/><rect x="2" y="2" width="116" height="48" rx="24" fill="url(#g)"/></svg>'''

def softgel(c):
    return f'''<svg viewBox="0 0 120 70"><defs><radialGradient id="s" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff8d6"/><stop offset=".35" stop-color="{c}"/><stop offset="1" stop-color="#8a5a00"/></radialGradient></defs><ellipse cx="60" cy="35" rx="57" ry="32" fill="url(#s)"/><ellipse cx="42" cy="22" rx="18" ry="7" fill="#fff" opacity=".55"/></svg>'''

def citrus(c, c2):
    segs = ''.join(f'<path d="M60 60 L{60+46*math.cos(a):.1f} {60+46*math.sin(a):.1f} A46 46 0 0 1 {60+46*math.cos(a+0.62):.1f} {60+46*math.sin(a+0.62):.1f}Z" fill="{c2}" stroke="#fff6e0" stroke-width="3"/>' for a in [i*2*math.pi/10 for i in range(10)])
    return f'<svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="58" fill="{c}"/><circle cx="60" cy="60" r="50" fill="#fff6e0"/>{segs}<circle cx="60" cy="60" r="5" fill="#fff6e0"/></svg>'

def drop(c):
    return f'''<svg viewBox="0 0 80 110"><defs><radialGradient id="d" cx=".35" cy=".55" r=".7"><stop offset="0" stop-color="#ffe2a8"/><stop offset="1" stop-color="{c}"/></radialGradient></defs><path d="M40 4C40 4 6 50 6 72a34 34 0 0 0 68 0C74 50 40 4 40 4z" fill="url(#d)"/><ellipse cx="27" cy="70" rx="7" ry="13" fill="#fff" opacity=".5"/></svg>'''

def berry(c):
    return f'''<svg viewBox="0 0 100 100"><defs><radialGradient id="b" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ff8a9b"/><stop offset=".5" stop-color="{c}"/><stop offset="1" stop-color="#5a0618"/></radialGradient></defs><circle cx="50" cy="50" r="46" fill="url(#b)"/><ellipse cx="34" cy="30" rx="12" ry="7" fill="#fff" opacity=".45"/><path d="M50 8l4 8-4 4-4-4z" fill="#3d0a14"/></svg>'''

def cube(c, hi):
    return f'<svg viewBox="0 0 100 100"><rect x="10" y="10" width="80" height="80" rx="14" fill="{c}"/><rect x="18" y="16" width="40" height="14" rx="7" fill="{hi}" opacity=".5"/></svg>'

def leaf(c):
    return f'<svg viewBox="0 0 100 100"><path d="M12 88C12 40 40 12 90 10 88 60 60 88 12 88z" fill="{c}"/><path d="M14 86L78 22" stroke="#fff" stroke-opacity=".5" stroke-width="3" fill="none"/></svg>'

def star(c):
    return f'<svg viewBox="0 0 100 100"><path d="M50 4l10 34 36 12-36 12-10 34-10-34L4 50l36-12z" fill="{c}"/></svg>'

def moon(c):
    return f'<svg viewBox="0 0 100 100"><path d="M70 10A44 44 0 1 0 90 70 36 36 0 0 1 70 10z" fill="{c}"/></svg>'

def crystal(c):
    return f'<svg viewBox="0 0 100 100"><path d="M50 6l30 22-8 50-22 16-22-16-8-50z" fill="{c}" opacity=".95"/><path d="M50 6l-8 44 8 44M20 28l22 22 30-22" stroke="#fff" stroke-opacity=".7" stroke-width="2.5" fill="none"/></svg>'

# ---------- ícones das pílulas ----------
IC = {
 'spark': '<path d="M24 4l4 14 14 4-14 4-4 14-4-14-14-4 14-4z"/>',
 'layers': '<path d="M24 6L4 16l20 10 20-10z"/><path d="M4 24l20 10 20-10M4 32l20 10 20-10"/>',
 'bolt': '<path d="M27 4L10 27h12l-3 17 17-23H24z"/>',
 'shield': '<path d="M24 4l16 6v12c0 10-7 17-16 22C15 39 8 32 8 22V10z"/><path d="M17 24l5 5 9-10"/>',
 'leaf': '<path d="M8 40C8 18 22 6 42 6c0 22-12 34-34 34z"/><path d="M8 40L32 16"/>',
 'drop': '<path d="M24 4S10 22 10 30a14 14 0 0 0 28 0C38 22 24 4 24 4z"/>',
 'clock': '<circle cx="24" cy="24" r="18"/><path d="M24 13v12l8 5"/>',
 'check': '<circle cx="24" cy="24" r="18"/><path d="M16 24l6 6 11-12"/>',
 'joint': '<circle cx="24" cy="24" r="8"/><path d="M8 8l10 10M40 40L30 30M40 8L30 18M8 40l10-10"/>',
 'cup': '<path d="M10 14h24v14a12 12 0 0 1-24 0z"/><path d="M34 18h4a5 5 0 0 1 0 10h-4M16 4v5M22 4v5M28 4v5"/>',
}
def icon(k):
    return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg>'

# ---------- peças ----------
# t: A palavra gigante · B pílulas de benefício · C editorial itálico
P = [
 dict(id='01', t='A', img=['hair'], bg=('#f9d3dc', '#f0aebf'), ink='#5c1233', acc='#c2185b',
      top='HAIR BOTANIKA', h1='Sua dose diária de', giant='BELEZA', row=['Cabelo', 'Pele', 'Unhas'],
      fl=[('capsule', ('#e05585', '#f6b3c6')), 6]),
 dict(id='02', t='C', img=['hair'], bg=('#f5b8c8', '#e07a98'), ink='#ffffff', acc='#5c1233',
      k1='hair botanika', k2='14 ativos em 1 cápsula', lines=[('b', 'R$ 1,65'), ('l', 'por dia'), ('b', 'pra cuidar'), ('l', 'de dentro.')],
      foot='60 doses por pote', fl=[('capsule', ('#c2185b', '#ffd2df')), 7]),
 dict(id='03', t='B', img=['trimg'], bg=('#e3dcf5', '#c3b4ec'), ink='#3a2a7a', acc='#5b45b8',
      k='tri[mg] complex · botanika', h='três formas de magnésio num pote só',
      pills=[('layers', '3 formas de', 'magnésio'), ('bolt', 'rápida', 'absorção'), ('check', 'magnésio', '3 em 1')],
      seal='magnésio 3 em 1 · botanika · ', fl=[('capsule', ('#7b61d1', '#e9e2ff')), 6]),
 dict(id='04', t='A', img=['trimg'], bg=('#cbbcf2', '#9d86e3'), ink='#21124f', acc='#21124f',
      top='TRI[MG] COMPLEX', h1='Isolado não basta. Aqui tem 3 formas de', giant='MAGNÉSIO', row=['Rápida absorção', '3 em 1', 'Todo dia'],
      fl=[('capsule', ('#5b45b8', '#ffffff')), 5]),
 dict(id='05', t='B', img=['vitc'], bg=('#ffd9a8', '#ffb35c'), ink='#6b2c00', acc='#e2620c',
      k='super vitamina c · botanika', h='não é só vitamina C',
      pills=[('spark', 'vitamina C', '600 mg'), ('shield', 'quercetina', '250 mg'), ('leaf', 'própolis', '200 mg')],
      seal='vitamina c + quercetina + própolis · ', fl=[('citrus', ('#f39c12', '#ffc04d')), 5]),
 dict(id='06', t='C', img=['creatina'], bg=('#d7e6f7', '#9fc0ea'), ink='#0e2a5c', acc='#ffffff',
      k1='creatina + magnésio taurato', k2='3 g por dose · sem sabor', lines=[('b', 'força'), ('l', 'que vira'), ('b', 'rotina.')],
      foot='mistura no que você já toma', fl=[('crystal', ('#ffffff',)), 8]),
 dict(id='07', t='B', img=['whey'], bg=('#e8cdb5', '#c99a73'), ink='#3e2114', acc='#6b3a22',
      k='whey balance · botanika', h='whey + colágeno C‑PURE®',
      pills=[('bolt', '23 g de', 'proteína'), ('spark', 'colágeno', 'C‑PURE®'), ('cup', '3 sabores', 'pra escolher')],
      seal='chocolate · cappuccino · sem sabor · ', fl=[('cube', ('#5a2e19', '#c98a5e')), 6]),
 dict(id='08', t='A', img=['omega'], bg=('#c4ecef', '#6cc7cf'), ink='#063c45', acc='#063c45',
      top='SUPER ÔMEGA 3 + COQ10', h1='Concentrado, com coenzima Q10', giant='ÔMEGA 3', row=['EPA 990 mg', 'DHA 660 mg', 'CoQ10'],
      fl=[('softgel', ('#f5b800',)), 6]),
 dict(id='09', t='C', img=['sleep'], bg=('#3b2f7a', '#16123a'), ink='#ffffff', acc='#cdb8ff',
      k1='sleep inositol', k2='1 dose antes de dormir', lines=[('l', 'o último'), ('b', 'momento'), ('l', 'do seu dia.')],
      foot='feito pra virar ritual', fl=[('star', ('#f4e7a1',)), 7]),
 dict(id='10', t='A', img=['tetra'], bg=('#fff0a6', '#ffd84d'), ink='#4a3200', acc='#4a3200',
      top='TETRAVIT D', h1='A, D3, E e K2 numa gota', giant='VITAMINAS', row=['Vitamina D3', 'Vitamina K2', 'A e E'],
      fl=[('drop', ('#c77800',)), 6]),
 dict(id='11', t='B', img=['flexia'], bg=('#dbe9d3', '#a9cc99'), ink='#1f3b16', acc='#3f6b30',
      k='flexia · botanika', h='7 ativos numa fórmula só',
      pills=[('joint', 'glucosamina', '300 mg'), ('joint', 'condroitina', '300 mg'), ('leaf', 'colágeno', 'tipo II')],
      seal='articulações e mobilidade · ', fl=[('leaf', ('#5f8f4b',)), 6]),
 dict(id='12', t='C', img=['kitimun'], bg=('#ffc7a8', '#ff8f6b'), ink='#ffffff', acc='#7a1e00',
      k1='kit imunidade', k2='vitamina C · tetravit D · ômega 3', lines=[('l', 'imunidade'), ('l', 'se constrói'), ('b', 'com'), ('b', 'constância.')],
      foot='3 produtos numa compra só', fl=[('citrus', ('#f39c12', '#ffc04d')), 5]),
 dict(id='13', t='B', img=['kitsono'], bg=('#d9f1e8', '#9adcc4'), ink='#0d3b2e', acc='#167a5b',
      k='quiz · botanika', h='não sabe por onde começar?',
      pills=[('clock', 'responda em', '30 segundos'), ('check', 'escolha o seu', 'objetivo'), ('spark', 'receba a sua', 'rotina')],
      seal='descubra seu protocolo · faça o quiz · ', fl=[('leaf', ('#2f9e78',)), 5]),
 dict(id='14', t='A', img=['hair', 'hair', 'hair'], bg=('#ff9fb1', '#e2465f'), ink='#4a0014', acc='#4a0014',
      top='LEVE MAIS, PAGUE MENOS', h1='Leve 3 potes e ganhe', giant='10% OFF', row=['2 potes: 5% OFF', '3 potes: 10% OFF'],
      fl=[('berry', ('#c8102e',)), 5]),
 dict(id='15', t='C', img=['kitimun'], bg=('#e4f7a1', '#c6ec4c'), ink='#1d2766', acc='#1d2766',
      k1='primeira compra', k2='cupom BOTANIKA', lines=[('b', '5% OFF'), ('l', 'na sua'), ('b', 'primeira'), ('l', 'compra.')],
      foot='frete grátis acima de R$ 349', badge='BOTANIKA', fl=[('leaf', ('#7fa81f',)), 5]),
]

FN = {'capsule': capsule, 'softgel': softgel, 'citrus': citrus, 'drop': drop, 'berry': berry, 'cube': cube, 'leaf': leaf, 'star': star, 'moon': moon, 'crystal': crystal}

def floats(x, zones):
    (name, args), n = x['fl']
    random.seed(int(x['id']) * 7)
    out = []
    for i in range(n):
        zx, zy, zw, zh = zones[i % len(zones)]
        cx = zx + random.random() * zw; cy = zy + random.random() * zh
        s = random.choice([70, 90, 110, 140]); r = random.randint(-50, 50)
        blur = 3 if s < 80 else 0
        out.append(f'<div class="fl" style="left:{cx:.0f}px;top:{cy:.0f}px;width:{s}px;transform:rotate({r}deg);filter:blur({blur}px) drop-shadow(0 18px 18px rgba(0,0,0,.18))">{FN[name](*args)}</div>')
    big_spots = {'A': [(-80, 600), (940, 1010)], 'B': [(930, 300), (-70, 1120)], 'C': [(950, 140), (930, 1180)]}[x['t']]
    for (bx, by) in big_spots:
        r = random.randint(-40, 40)
        out.append(f'<div class="fl" style="left:{bx}px;top:{by}px;width:210px;z-index:8;transform:rotate({r}deg);filter:blur(7px) drop-shadow(0 20px 20px rgba(0,0,0,.2));opacity:.95">{FN[name](*args)}</div>')
    if x['id'] == '09':
        out.append(f'<div class="fl" style="left:770px;top:150px;width:150px">{moon("#f4e7a1")}</div>')
    return ''.join(out)

FONT = "<link href='https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,600;0,700;0,800;0,900;1,300;1,600;1,800&display=block' rel='stylesheet'>"
BASE = """*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px;overflow:hidden;font-family:Poppins,sans-serif}
.p{position:relative;width:1080px;height:1350px;overflow:hidden}
.fl{position:absolute}.fl svg{width:100%;display:block}
.prod{position:absolute;filter:drop-shadow(0 40px 40px rgba(0,0,0,.28))}
.shadow{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.28),rgba(0,0,0,0));}
.brand{font-weight:800;letter-spacing:-1px}
.p::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:9;opacity:.10;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}
.p::before{content:"";position:absolute;inset:0;pointer-events:none;z-index:0;background:radial-gradient(120% 90% at 50% 50%,rgba(255,255,255,0) 55%,rgba(0,0,0,.16) 100%)}
.halo{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.75),rgba(255,255,255,.25) 55%,rgba(255,255,255,0));pointer-events:none}
"""

def prod_imgs(x, cx, bottom, h, rot=0):
    imgs = x['img']
    if len(imgs) == 1:
        return f'<div class="halo" style="left:{cx-h*0.62:.0f}px;top:{bottom-h*1.12:.0f}px;width:{h*1.24:.0f}px;height:{h*1.24:.0f}px"></div><div class="shadow" style="left:{cx-300}px;top:{bottom-50}px;width:600px;height:100px"></div><div class="shadow" style="left:{cx-170}px;top:{bottom-22}px;width:340px;height:44px;background:radial-gradient(closest-side,rgba(0,0,0,.45),rgba(0,0,0,0))"></div><img class="prod" src="file://{D}/cut/{imgs[0]}.png" style="height:{h}px;left:50%;top:{bottom-h}px;transform:translateX(-50%) rotate({rot}deg);left:{cx}px">'
    # trio
    s = ''
    for i, dx in enumerate([-230, 230, 0]):
        hh = h * (0.82 if i < 2 else 1)
        s += f'<img class="prod" src="file://{D}/cut/{imgs[i]}.png" style="height:{hh:.0f}px;left:{cx+dx}px;top:{bottom-hh:.0f}px;transform:translateX(-50%) rotate({[-8,8,0][i]}deg)">'
    return f'<div class="halo" style="left:{cx-h*0.95:.0f}px;top:{bottom-h*1.35:.0f}px;width:{h*1.9:.0f}px;height:{h*1.6:.0f}px"></div><div class="shadow" style="left:{cx-400}px;top:{bottom-50}px;width:800px;height:100px"></div>' + s

def tA(x):
    ink, acc = x['ink'], x['acc']
    css = f""".p{{background:radial-gradient(90% 70% at 50% 45%,{x['bg'][0]},{x['bg'][1]});color:{ink}}}
.logo{{position:absolute;top:70px;width:100%;text-align:center;font-size:58px}}
.tag{{position:absolute;top:150px;width:100%;text-align:center;font-weight:600;font-size:22px;letter-spacing:6px}}
.h1{{position:absolute;top:250px;left:70px;right:70px;text-align:center;font-weight:800;font-size:76px;line-height:1;letter-spacing:-2px;text-transform:uppercase;text-wrap:balance}}
.giant{{position:absolute;left:0;right:0;text-align:center;font-weight:900;line-height:.8;letter-spacing:-6px;white-space:nowrap;color:{acc}}}
.row{{position:absolute;bottom:120px;width:100%;display:flex;justify-content:center;gap:34px;font-weight:600;font-size:40px}}
.row i{{font-style:normal;opacity:.6}}
.url{{position:absolute;bottom:52px;width:100%;text-align:center;font-size:22px;letter-spacing:3px;opacity:.7;font-weight:600}}"""
    row = ' <i>•</i> '.join(E(r) for r in x['row'])
    body = f"""<div class="logo brand">Botanika</div><div class="tag">{E(x['top'])}</div>
<div class="h1" id="h1">{E(x['h1'])}</div>
<div class="giant"><span id="giant" style="display:inline-block">{E(x['giant'])}</span></div>
{floats(x, [(40,560,200,400),(820,520,200,420),(120,980,160,120),(800,980,160,120),(470,470,140,60)])}
{prod_imgs(x, 540, 1130, 430 if len(x['img'])>1 else 560)}
<div class="row">{row.replace(' <i>•</i> ', '<i>•</i>')}</div><div class="url">BOTANIKABRASIL.COM.BR</div>
<script>
const MULTI={'true' if len(x['img'])>1 else 'false'};const g=document.getElementById('giant');const w=g.parentElement;
let fs=420;w.style.fontSize=fs+'px';while(g.offsetWidth>1010&&fs>120){{fs-=4;w.style.fontSize=fs+'px'}}
w.style.top=(MULTI ? 470 : (830-fs*0.42))+'px';
</script>"""
    return css, body

def tB(x):
    ink, acc = x['ink'], x['acc']
    css = f""".p{{background:radial-gradient(80% 60% at 50% 55%,{x['bg'][0]},{x['bg'][1]});color:{ink}}}
.k{{position:absolute;top:74px;width:100%;text-align:center;font-size:34px;font-weight:400;color:{acc}}} .k b{{font-weight:700}}
.h{{position:absolute;top:140px;left:90px;right:90px;text-align:center;font-weight:800;font-size:90px;line-height:1;letter-spacing:-3px;color:{acc};text-wrap:balance}}
.pill{{position:absolute;display:flex;align-items:center;gap:20px;background:{acc};color:#fff;padding:22px 34px 22px 24px;font-size:34px;line-height:1.05;box-shadow:0 20px 40px rgba(0,0,0,.15)}}
.pill svg{{width:78px;height:78px;flex:none;background:rgba(255,255,255,.18);border-radius:50%;padding:14px}} .pill b{{font-weight:800;display:block}}
.pill.l{{left:0;border-radius:0 80px 80px 0;padding-left:60px}} .pill.r{{right:0;border-radius:80px 0 0 80px;padding-right:60px}}
.seal{{position:absolute;right:70px;bottom:80px;width:250px;height:250px;border-radius:50%;background:#fff;border:8px solid {acc};color:{acc}}}
.seal svg.t{{position:absolute;inset:0;width:100%;height:100%}}
.seal .c{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;letter-spacing:-1px}}
.url{{position:absolute;bottom:52px;left:80px;font-size:22px;letter-spacing:3px;opacity:.75;font-weight:600;color:{acc}}}"""
    pos = [('l', 470), ('l', 720), ('r', 860)]
    pills = ''.join(f'<div class="pill {s}" style="top:{y}px">{icon(ic)}<span>{E(a)}<b>{E(b)}</b></span></div>' for (s, y), (ic, a, b) in zip(pos, x['pills']))
    seal = f'''<div class="seal"><svg class="t" viewBox="0 0 250 250"><defs><path id="c" d="M125,125 m-88,0 a88,88 0 1,1 176,0 a88,88 0 1,1 -176,0"/></defs><text font-size="22" font-weight="600" fill="currentColor" letter-spacing="2"><textPath href="#c">{E(x['seal']*2)}</textPath></text></svg><div class="c">Botanika</div></div>'''
    body = f"""<div class="k"><b>{E(x['k'].split(' · ')[0])}</b> · {E(x['k'].split(' · ')[1])}</div><div class="h">{E(x['h'])}</div>
{floats(x, [(60,380,180,80),(840,380,180,100),(120,1040,200,140),(560,1150,160,80),(860,620,160,160)])}
{prod_imgs(x, 560, 1190, 700, -6)}
{pills}{seal}<div class="url">BOTANIKABRASIL.COM.BR</div>"""
    return css, body

def tC(x):
    ink, acc = x['ink'], x['acc']
    css = f""".p{{background:linear-gradient(160deg,{x['bg'][0]} 0%,{x['bg'][1]} 100%);color:{ink}}}
.k1{{position:absolute;top:120px;left:80px;font-size:34px;font-weight:400;line-height:1.1}} .k1 b{{display:block;font-weight:700}}
.lines{{position:absolute;top:220px;left:70px;width:720px;z-index:2}}
.lines div{{font-style:italic;font-size:136px;line-height:.98;letter-spacing:-4px;white-space:nowrap}}
.lines .b{{font-weight:800}} .lines .l{{font-weight:300}}
.foot{{position:absolute;left:80px;bottom:150px;font-size:34px;font-weight:600;max-width:520px;line-height:1.2;z-index:2}}
.brand{{position:absolute;left:80px;bottom:80px;font-size:52px}}
.badge{{position:absolute;left:80px;top:930px;z-index:3;background:{acc};color:{x['bg'][0]};font-weight:900;font-size:44px;letter-spacing:3px;padding:16px 30px;border-radius:14px;border:4px dashed {x['bg'][0]}}}"""
    lines = ''.join(f'<div class="{w}"><span style="display:inline-block">{E(t)}</span></div>' for w, t in x['lines'])
    big = len(x['img']) == 1 and x['img'][0] != 'kitimun'
    pimg = prod_imgs(x, 770 if big else 690, 1190 if big else 1150, 640 if big else 470, 12 if big else 0)
    badge = f'<div class="badge">{E(x["badge"])}</div>' if x.get('badge') else ''
    lim = 600 if big else 520
    body = f"""<div class="k1">{E(x['k1'])}<b>{E(x['k2'])}</b></div><div class="lines" id="ln">{lines}</div>
{floats(x, [(620,90,300,160),(940,420,120,200),(560,500,120,120),(900,900,140,160),(520,1180,140,100)])}
{pimg}{badge}<div class="foot">{E(x['foot'])}</div><div class="brand">Botanika</div>
<script>let f=150;const ds=[...document.querySelectorAll('#ln div')];const set=v=>ds.forEach(d=>d.style.fontSize=v+'px');set(f);while(Math.max(...ds.map(d=>d.firstChild.offsetWidth))>{lim}&&f>70){{f-=2;set(f)}};if(document.querySelector('.prod')&&document.querySelectorAll('.prod').length>0){{}}</script>"""
    return css, body

os.makedirs(f'{D}/html2', exist_ok=True)
for x in P:
    css, body = {'A': tA, 'B': tB, 'C': tC}[x['t']](x)
    body = body.replace('<script>', '<script>document.fonts.ready.then(()=>{').replace('</script>', '});</script>')
    open(f"{D}/html2/{x['id']}.html", 'w').write(f"<!doctype html><html><head><meta charset='utf-8'>{FONT}<style>{BASE}{css}</style></head><body><div class='p'>{body}</div></body></html>")
print(len(P))
