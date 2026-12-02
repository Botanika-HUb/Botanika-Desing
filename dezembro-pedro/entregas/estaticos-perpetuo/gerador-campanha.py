import os, html
D = os.path.dirname(os.path.abspath(__file__))
E = html.escape
NAVY, NAVY2, ROYAL, SKY, LIME, CORAL, CREAM = '#141b52', '#1d2766', '#3447c9', '#7fb2ff', '#d6f25c', '#ff6b4a', '#f6f3ec'
FONT = "<link href='https://fonts.googleapis.com/css2?family=Anton&family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;1,9..144,500;1,9..144,700&family=Poppins:wght@400;500;600;700;800&display=block' rel='stylesheet'>"
BASE = f"""*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;height:1350px;overflow:hidden;font-family:Poppins,sans-serif}}
.p{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.anton{{font-family:Anton,sans-serif;text-transform:uppercase;letter-spacing:.5px}}
.prod{{position:absolute;filter:drop-shadow(0 30px 30px rgba(0,0,0,.35))}}
.p::after{{content:"";position:absolute;inset:0;pointer-events:none;z-index:20;opacity:.08;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
.cta{{display:inline-flex;align-items:center;gap:14px;font-weight:700;font-size:34px;padding:24px 44px;border-radius:99px;letter-spacing:.5px}}
"""
CUT = lambda n: f"file://{D}/cut/{n}.png"
PHOTO = lambda n: f"file://{D}/life/{n}-crop.jpg"

def prod(n, x, bottom, h, rot=0, z=2):
    return f'<img class="prod" src="{CUT(n)}" style="height:{h}px;left:{x}px;top:{bottom-h}px;transform:translateX(-50%) rotate({rot}deg);z-index:{z}">'

LOCK = '<svg width="34" height="34" viewBox="0 0 24 24" fill="currentColor"><path d="M17 10V7A5 5 0 0 0 7 7v3H5v12h14V10zm-8 0V7a3 3 0 0 1 6 0v3z"/></svg>'
CHECK = '<svg width="34" height="34" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#2f7cf6"/><path d="M7 12.5l3 3 7-7" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>'

# ---------- 1. cartão (BigBoom 1) ----------
def card(x):
    css = f""".p{{background:linear-gradient(90deg,{x['c1']} 0 58%,{x['c2']} 58% 100%)}}
.ped{{position:absolute;left:-40px;bottom:0;width:700px;height:330px;background:{x['ped']};border-radius:0 40px 0 0;box-shadow:inset 0 30px 60px rgba(255,255,255,.12)}}
.cardx{{position:absolute;right:56px;top:170px;width:540px;background:#fff;border-radius:28px;padding:56px 48px 52px;box-shadow:0 40px 80px rgba(0,0,0,.28);z-index:5}}
.kick{{display:flex;align-items:center;gap:10px;font-weight:700;font-size:30px;letter-spacing:2px;color:{x['ink']}}}
.h{{margin-top:22px;font-size:{x.get('hs',90)}px;line-height:1.02;color:{x['ink']}}}
.sub{{margin-top:30px;font-size:30px;line-height:1.35;color:#333;font-style:italic}}
.sub b{{font-style:normal;color:{x['ink']}}}
.cta{{margin-top:40px;background:{x['ink']};color:#fff;font-size:30px;padding:24px 38px}}
.logo{{position:absolute;left:70px;top:70px;font-weight:800;font-size:50px;color:#fff;letter-spacing:-1px}}
.tag{{position:absolute;left:70px;top:132px;font-weight:600;font-size:24px;letter-spacing:4px;color:{LIME}}}
.foot{{position:absolute;right:56px;bottom:70px;width:540px;text-align:center;font-weight:600;font-size:26px;color:#fff;letter-spacing:1px}}"""
    prods = ''.join(prod(*a) for a in x['prods'])
    badge = f'<div style="position:absolute;left:{x["badge"][0]}px;top:{x["badge"][1]}px;z-index:6;display:flex;align-items:center;gap:8px;background:{LIME};color:{NAVY};font-family:Anton;font-size:40px;padding:10px 22px;border-radius:12px;transform:rotate(-4deg);box-shadow:0 10px 20px rgba(0,0,0,.25)">BRINDE {CHECK}</div>' if x.get('badge') else ''
    body = f"""<div class="logo">Botanika</div><div class="tag">DIA D · 12 E 13/12</div><div class="ped"></div>{prods}{badge}
<div class="cardx"><div class="kick">{E(x['kick'])} {LOCK}</div><div class="h anton">{x['h']}</div><div class="sub">{x['sub']}</div><div class="cta">{E(x['cta'])} →</div></div>
<div class="foot">{E(x['foot'])}</div>"""
    return css, body

# ---------- 2. stories com pedestais (BigBoom 2) ----------
def stories(x):
    css = f""".p{{background:linear-gradient(170deg,{x['c1']} 0%,{x['c2']} 100%);color:#fff}}
.bar{{position:absolute;left:0;right:0;height:78px;background:{x['bar']};color:{x.get('barc',NAVY)};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:30px;letter-spacing:4px;z-index:5}}
.ghost{{position:absolute;right:-60px;top:140px;writing-mode:vertical-rl;font-family:Anton;font-size:300px;line-height:1;color:rgba(255,255,255,.10);letter-spacing:10px}}
.h{{position:absolute;left:70px;top:130px;width:{x.get('hw',900)}px;font-size:{x.get('hs',118)}px;line-height:1.0;text-shadow:0 6px 0 rgba(0,0,0,.12)}}
.h em{{font-style:normal;color:{x.get('emc',LIME)}}}
.cta{{position:absolute;left:70px;top:{x.get('ctay',560)}px;background:{x['ctab']};color:{x['ctac']};font-size:38px;font-weight:800;padding:26px 52px;box-shadow:0 14px 30px rgba(0,0,0,.25)}}
.disc{{position:absolute;left:74px;top:{x.get('ctay',560)+128}px;font-size:24px;font-style:italic;opacity:.9;max-width:520px}}
.ped{{position:absolute;bottom:78px;background:{x['ped']};box-shadow:inset 0 24px 40px rgba(255,255,255,.18),0 -10px 40px rgba(0,0,0,.12)}}"""
    peds = ''.join(f'<div class="ped" style="left:{l}px;width:{w}px;height:{h}px"></div>' for l, w, h in x['peds'])
    prods = ''.join(prod(*a) for a in x['prods'])
    badge = f'<div style="position:absolute;left:{x["badge"][0]}px;top:{x["badge"][1]}px;z-index:6;display:flex;align-items:center;gap:8px;background:{LIME};color:{NAVY};font-family:Anton;font-size:44px;padding:10px 24px;border-radius:12px;box-shadow:0 10px 20px rgba(0,0,0,.25)">BRINDE {CHECK}</div>' if x.get('badge') else ''
    body = f"""<div class="bar" style="top:0">{E(x['bartxt'])}</div><div class="ghost">BOTANIKA</div>
<div class="h anton">{x['h']}</div><div class="cta">{E(x['cta'])}</div><div class="disc">{E(x['disc'])}</div>
{peds}{prods}{badge}<div class="bar" style="bottom:0">{E(x['bartxt'])}</div>"""
    return css, body

# ---------- 3. degradê com faixa (BigBoom 3) ----------
def grad(x):
    css = f""".p{{background:linear-gradient(180deg,{x['c1']} 0%,{x['c2']} 55%,{x['c3']} 100%);color:#fff;text-align:center}}
.h{{position:absolute;left:40px;right:40px;top:110px;font-size:124px;line-height:1.0;color:{CREAM};text-shadow:0 6px 0 rgba(0,0,0,.15)}}
.h em{{font-style:normal;color:{LIME}}}
.sub{{position:absolute;left:0;right:0;top:{x.get('suby',520)}px;font-weight:800;font-size:38px;letter-spacing:1px;color:{x['subc']}}}
.halo{{position:absolute;left:140px;top:560px;width:800px;height:640px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.55),rgba(255,255,255,0))}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:130px;background:{x['bar']};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:58px;color:{CREAM};letter-spacing:1px;box-shadow:0 -10px 30px rgba(0,0,0,.2)}}
.logo{{position:absolute;top:40px;left:0;right:0;font-weight:800;font-size:40px;letter-spacing:-1px;color:#fff;opacity:.95}}"""
    prods = ''.join(prod(*a) for a in x['prods'])
    body = f"""<div class="logo">Botanika</div><div class="h anton">{x['h']}</div><div class="sub">{E(x['sub'])}</div><div class="halo"></div>{prods}<div class="bar">{E(x['bar_t'])}</div>"""
    return css, body

# ---------- 4. foto + serifa (Blessy 1) ----------
def photo(x):
    css = f""".p{{background:#000 url('{PHOTO(x['photo'])}') center/cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,40,0) 34%,rgba(10,14,40,.78) 58%,rgba(10,14,40,.96) 100%)}}
.box{{position:absolute;left:70px;right:70px;bottom:70px;color:#fff;text-align:center}}
.logo{{font-weight:800;font-size:40px;letter-spacing:-1px}}
.h{{margin-top:14px;font-family:Fraunces,serif;font-weight:500;font-size:84px;line-height:1.04;letter-spacing:-1px}}
.h em{{font-style:italic;color:{LIME};font-weight:700}}
.price{{margin-top:22px;font-size:36px}} .price s{{opacity:.7}} .price b{{color:{LIME};font-size:46px}}
.cta{{margin-top:30px;background:{LIME};color:{NAVY};font-size:30px;font-weight:800;padding:22px 44px}}
.cols{{margin-top:36px;display:flex;justify-content:center;gap:0;font-size:26px;line-height:1.3;color:{LIME}}}
.cols div{{padding:0 34px}} .cols div+div{{border-left:2px solid rgba(255,255,255,.35)}}
.pill{{position:absolute;top:60px;left:60px;background:{LIME};color:{NAVY};font-weight:800;font-size:28px;letter-spacing:3px;padding:14px 26px;border-radius:99px}}"""
    cols = ''.join(f'<div>{c}</div>' for c in x['cols'])
    body = f"""<div class="shade"></div><div class="pill">{E(x['pill'])}</div><div class="box"><div class="logo">Botanika</div><div class="h">{x['h']}</div>
<div class="price">{x['price']}</div><div class="cta">{E(x['cta'])} →</div><div class="cols">{cols}</div></div>"""
    return css, body

# ---------- 5. caixinha de pergunta (Blessy 2) ----------
def question(x):
    css = f""".p{{background:#000 url('{PHOTO(x['photo'])}') center/cover}}
.q{{position:absolute;left:150px;right:150px;top:120px;border-radius:30px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.3);text-align:center}}
.q .t{{background:{NAVY};color:#fff;font-size:34px;font-weight:500;padding:26px}}
.q .b{{background:#fff;color:#111;font-size:46px;font-weight:600;line-height:1.25;padding:44px 50px}}
.a{{position:absolute;left:90px;right:90px;bottom:90px;background:{LIME};color:{NAVY};border-radius:30px;padding:40px 46px;box-shadow:0 30px 60px rgba(0,0,0,.3)}}
.a .k{{font-weight:800;font-size:26px;letter-spacing:3px}} .a .r{{margin-top:12px;font-family:Fraunces,serif;font-size:50px;line-height:1.12;font-weight:500}} .a .r b{{font-weight:700;font-style:italic}}
.a .f{{margin-top:16px;font-size:26px;font-weight:600}}"""
    body = f"""<div class="q"><div class="t">{E(x['qt'])}</div><div class="b">{E(x['qb'])}</div></div>
<div class="a"><div class="k">{E(x['ak'])}</div><div class="r">{x['ar']}</div><div class="f">{E(x['af'])}</div></div>"""
    return css, body

T = {'card': card, 'stories': stories, 'grad': grad, 'photo': photo, 'question': question}

P = [
 dict(id='01', t='card', c1=NAVY, c2=ROYAL, ped='#2b3aa8', ink=NAVY2, kick='OFERTA DIA D',
      hs=84, h='Até 15% OFF<br>+ Vitamina C<br>de brinde.', sub='Pedidos acima de R$ 550 ganham uma <b>Super Vitamina C</b>. Só para os 100 primeiros.',
      cta='GARANTIR MINHA OFERTA', foot='Frete grátis em todos os pedidos',
      prods=[('hair', 190, 1080, 540, -4), ('vitc', 370, 1100, 400, 6, 3)], badge=(250, 600)),
 dict(id='02', t='stories', c1='#2437c4', c2='#7fb2ff', bar=LIME, bartxt='DIA D BOTANIKA · SÓ 12 E 13/12', ped='#1d2766',
      h='Até 15% OFF<br>+ <em>frete grátis</em><br>em tudo', cta='COMPRAR AGORA', ctab=LIME, ctac=NAVY, ctay=540,
      disc='*Desconto de 8% a 15%, conforme o produto. Frete grátis em todos os pedidos, sem valor mínimo.',
      peds=[(90, 400, 100), (560, 430, 230)], prods=[('creatina', 290, 1172, 360, 0), ('whey', 775, 1042, 470, 0)]),
 dict(id='03', t='grad', c1='#2437c4', c2='#6f8cff', c3='#ff9a7a', subc=NAVY,
      h='48h: até <em>15% OFF</em><br>e frete grátis!', sub='EM TODOS OS PEDIDOS, SEM VALOR MÍNIMO', bar='#d8455f', bar_t='ENTRA NO LINK ANTES QUE ACABE!',
      prods=[('kitimun', 540, 1170, 520, 0)]),
 dict(id='04', t='photo', photo='whey2', pill='DIA D · 12 E 13/12',
      h='Whey Balance com <em>12% OFF</em> no Dia D.', price='de <s>R$ 147,30</s> por <b>R$ 129,62</b>', cta='QUERO O MEU WHEY',
      cols=['Frete grátis em<br>todos os pedidos', 'Só 12 e 13/12']),
 dict(id='05', t='question', photo='vitc2', qt='Pergunte qualquer coisa', qb='Qual produto tem o maior desconto no Dia D?',
      ak='DIA D · 12 E 13/12', ar='<b>15% OFF</b> em Flexia, Coenzima Q10, Cranberry, NAC Xarope e Kit Completo.', af='E pedido acima de R$ 550 ganha uma Super Vitamina C (100 primeiros).'),
 dict(id='06', t='photo', photo='sleep2', pill='DIA D · 12 E 13/12',
      h='Sleep Inositol com <em>10% OFF</em> no Dia D.', price='de <s>R$ 119,70</s> por <b>R$ 107,73</b>', cta='QUERO O MEU SLEEP',
      cols=['Frete grátis em<br>todos os pedidos', 'Só 12 e 13/12']),
 dict(id='07', t='card', c1='#1f3b16', c2='#3f6b30', ped='#2e5222', ink='#1f3b16', kick='OFERTA Nº 2 · DIA D',
      h='15% OFF<br>em Flexia,<br>CoQ10 e<br>Cranberry.', sub='<b>Flexia</b> de R$ 127,80 por R$ 108,63. <b>Coenzima Q10</b> por R$ 63,41. <b>Cranberry</b> por R$ 63,07.',
      cta='APROVEITAR AGORA', foot='Só 12 e 13/12 · frete grátis em tudo',
      prods=[('flexia', 200, 1090, 540, -3), ('cranberry', 380, 1100, 360, 5, 3)]),
 dict(id='08', t='stories', c1='#ff7a2f', c2='#ffc070', bar=NAVY2, barc='#ffffff', emc=NAVY2, hw=620, hs=108, bartxt='BRINDE DIA D · 100 PRIMEIROS PEDIDOS', ped='#e2620c',
      h='Comprou acima<br>de R$ 550?<br><em>Ganha uma</em><br><em>Vitamina C.</em>', cta='MONTAR MEU PEDIDO', ctab=NAVY2, ctac='#fff', ctay=700,
      disc='*Um brinde por pedido, para os 100 primeiros pedidos acima de R$ 550. Só 12 e 13/12.',
      peds=[(640, 440, 260)], prods=[('vitc', 860, 1012, 500, 4)], badge=(660, 470)),
 dict(id='09', t='grad', c1='#d8455f', c2='#8a2be2', c3='#2437c4', subc=CREAM, suby=540,
      h='Última chance:<br>até <em>15% OFF</em><br>acaba hoje!', sub='+ FRETE GRÁTIS EM TODOS OS PEDIDOS', bar=NAVY, bar_t='ÚLTIMAS HORAS DO DIA D!',
      prods=[('kitsono', 540, 1180, 470, 0)]),
 dict(id='10', t='photo', photo='kitimun2', pill='ÚLTIMA CHANCE · HOJE',
      h='Última chance: Kit Imunidade com <em>10% OFF</em>.', price='de <s>R$ 361,71</s> por <b>R$ 325,54</b>', cta='APROVEITAR AGORA',
      cols=['Dia D termina<br>hoje, 13/12', 'Frete grátis em<br>todos os pedidos']),
]

os.makedirs(f'{D}/html3', exist_ok=True)
for x in P:
    css, body = T[x['t']](x)
    open(f"{D}/html3/{x['id']}.html", 'w').write(f"<!doctype html><html><head><meta charset='utf-8'>{FONT}<style>{BASE}{css}</style></head><body><div class='p'>{body}</div></body></html>")
print(len(P))
