# Gera a copy dos anúncios. Nas ARTES não há R$; os mínimos de frete/brinde ficam só aqui na copy.
import csv,re
from pecas import SETS
L='https://botanikabrasil.com.br/products/'
LINK=dict(hair=L+'hair-botanika',creatina=L+'creatina-monohidratada-magnesio-taurato',trimg=L+'tri-mg-complex',whey=L+'whey-balance-chocolate',
 sleep=L+'sleep-inositol',tetra=L+'tetravit-d',omega=L+'super-omega-3-coq10',vitc=L+'super-vitamina-c',flexia=L+'flexia-botanika',kit='https://botanikabrasil.com.br/')
NOME=dict(hair='Hair Botanika',creatina='Creatina + Taurato',trimg='Tri[Mg] Complex',whey='Whey Balance',sleep='Sleep Inositol',tetra='TetraVit D',
 omega='Super Ômega 3 + CoQ10',vitc='Super Vitamina C',flexia='Flexia',kit='Kit / site todo')
COND=dict(
 diad='Dia D Botanika, só 12 e 13/12: até 15% OFF no site todo e frete grátis em todos os pedidos. Brinde: Super Vitamina C nos 100 primeiros pedidos acima de R$ 550.',
 natalina='Semana Natalina, de 16 a 21/12: 7% OFF a partir de 1 pote, 10% a partir de 3 e 12% a partir de 5. Frete grátis acima de R$ 249.',
 relampago='Natal Relâmpago, só 24 e 25/12: 10% OFF no site todo. Frete grátis acima de R$ 199,90. Brinde: Super Vitamina C nos 100 primeiros pedidos acima de R$ 550.',
 perp0212='Primeira compra? Use o cupom BOTANIKA e ganhe 5% OFF. Kits: 2 potes com 5% OFF e 3 potes com 10% OFF. Frete grátis acima de R$ 349.',
 perp1112='Primeira compra? Use o cupom BOTANIKA e ganhe 5% OFF. Frete grátis acima de R$ 349.')
FIM=dict(diad='Termina 13/12 às 23h59.',natalina='Termina 21/12 às 23h59.',relampago='Termina 25/12 às 23h59.')
PRE=dict(diad='dia-d',natalina='natalina',relampago='natal-relampago',perp0212='perpetuo-0212',perp1112='perpetuo-1112')
OFERTA=re.compile(r'OFF|Frete|/12|^Só|100 primeiros|Cupom|Site|Termina|23h59|Sábado|potes?:',re.I)
for k,pecas in SETS.items():
    with open(f'{PRE[k]}/copy-{PRE[k]}.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['Peça','Arquivo','Produto','Fase','Texto principal','Título','Descrição','Botão','Link'])
        for i,(p,bg,tag,h,pills,cta,dec) in enumerate(pecas,1):
            ben=[x for x in pills if not OFERTA.search(x)]
            hh=h if h[-1] in '?.!' else h+'.'
            t=hh+(' '+'. '.join(ben)+'.' if ben else '')+' '+COND[k]
            if k in FIM and tag in('ÚLTIMA CHANCE','ÚLTIMOS DIAS','É AMANHÃ','FALTAM 3 DIAS'): t+=' '+FIM[k]
            desc=COND[k].split(':')[0] if k in FIM else 'Frete grátis acima de R$ 349'
            w.writerow([f'{i:02d}',f'{PRE[k]}-{i:02d}.jpg',NOME[p],tag.title(),t,h,desc,cta,LINK[p]])
    print(k,len(pecas))
