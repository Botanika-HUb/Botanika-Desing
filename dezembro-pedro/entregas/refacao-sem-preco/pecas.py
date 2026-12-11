# Refação dez/2026: nenhum valor em R$ nas artes. % de desconto pode. Mínimos em R$ só na copy do anúncio.
M=dict(hair='b5b38b52-e8b6-4575-a3b9-6740c70e0a59',creatina='cc8ee3bf-2c90-4274-bc11-1dec26315f0f',trimg='54467d06-7711-467c-a95d-8c105204cd63',
whey='31a2ec14-05cf-4444-84ae-046c3f66bd65',sleep='32d3fcd1-7cc2-4032-8848-d608d0225387',tetra='6a9aaa4e-4ddb-4972-acb6-aab99aaa4383',
omega='76d3248d-bc7b-4645-b802-c9c449c1175e',vitc='85899cbe-308b-470c-8850-948d231be4dd',flexia='e86d5c77-44e4-4758-8205-096c4fece16b',kit='6cd8aab8-deed-458e-aa5d-3862566a25fb')
FG='Frete grátis'
# (prod, fundo, tag, título, [3 pílulas], botão, decoração)
# 11/12: ficha v4 do Dia D sem frete grátis -> pílula de frete trocada (brinde ou data)
DIAD=[
('hair','deep navy blue','DIA D BOTANIKA','Cabelo fraco e unhas quebradiças?',['Até 15% OFF no Dia D','Brinde nos 100 primeiros pedidos','Só 12 e 13/12'],'Garantir o meu','lime green sparkles'),
('whey','royal blue','DIA D BOTANIKA','23 g de proteína + colágeno',['Até 15% OFF no Dia D','Brinde nos 100 primeiros pedidos','Só 12 e 13/12'],'Aproveitar o Dia D','lime green and coral confetti'),
('vitc','bright coral orange','BRINDE DIA D','Ganhe uma Super Vitamina C',['Nos 100 primeiros pedidos','Até 15% OFF no site todo','Só 12 e 13/12'],'Quero meu brinde','a navy gift ribbon and small stars'),
('sleep','deep navy blue','DIA D BOTANIKA','Noites agitadas? Crie seu ritual do sono',['Até 15% OFF no Dia D','Brinde nos 100 primeiros pedidos','Só 12 e 13/12'],'Comprar agora','a lime crescent moon and small stars'),
('trimg','royal blue','DIA D BOTANIKA','Corpo tenso no fim do dia?',['3 formas de magnésio','Até 15% OFF no Dia D','Só 12 e 13/12'],'Garantir o meu','lime green sparkles'),
('creatina','lime green','DIA D BOTANIKA','Força que vira rotina',['Creatina + magnésio taurato','Até 15% OFF no Dia D','Só 12 e 13/12'],'Aproveitar o Dia D','navy lightning bolts'),
('kit','deep navy blue','DIA D BOTANIKA','Fim de ano sem descuidar da imunidade',['Até 15% OFF no site todo','Brinde nos 100 primeiros pedidos','Só 12 e 13/12'],'Montar meu kit','coral and lime confetti'),
('omega','royal blue','DIA D BOTANIKA','O Dia D dura só 2 dias',['Até 15% OFF no site todo','Brinde nos 100 primeiros pedidos','Sábado 12 e domingo 13/12'],'Aproveitar agora','a big lime calendar icon'),
('hair','bright coral red','ÚLTIMA CHANCE','Acaba hoje às 23h59',['Até 15% OFF no site todo','Brinde nos 100 primeiros pedidos','Último dia do Dia D'],'Comprar antes que acabe','a big navy clock icon'),
('flexia','deep navy blue','ÚLTIMA CHANCE','Últimas horas do Dia D',['Até 15% OFF no site todo','Brinde nos 100 primeiros pedidos','Termina hoje, 13/12, às 23h59'],'Garantir agora','a lime hourglass and sparkles'),
]
DIADFRETE=[
('hair','deep navy blue','DIA D BOTANIKA','Frete grátis no Dia D',['Até 15% OFF no site todo','Brinde nos 100 primeiros pedidos','Só 12 e 13/12'],'Garantir o meu','gold sparkles and a small delivery truck icon'),
('whey','royal blue','DIA D BOTANIKA','Seu whey com frete grátis',['Até 15% OFF no Dia D','Frete grátis no Dia D','Só 12 e 13/12'],'Aproveitar o Dia D','a small delivery truck icon and gold sparkles'),
('kit','lime green','DIA D BOTANIKA','Monte seu kit com frete grátis',['Até 15% OFF no site todo','Frete grátis no Dia D','Brinde nos 100 primeiros pedidos'],'Montar meu kit','a small delivery truck icon and a gift box'),
('trimg','bright coral orange','DIA D BOTANIKA','Até 15% OFF + frete grátis',['Só no Dia D, 12 e 13/12','Brinde nos 100 primeiros pedidos','3 formas de magnésio'],'Comprar agora','a small delivery truck icon and sparkles'),
]
NAT=[
('hair','deep Christmas red','SEMANA NATALINA','Cabelo sem brilho no fim do ano?',['7% OFF a partir de 1 pote',FG,'De 16 a 21/12'],'Aproveitar agora','gold sparkles and a gift bow'),
('whey','deep navy blue','SEMANA NATALINA','Proteína que cabe na correria de dezembro',['Até 12% OFF levando mais potes',FG,'De 16 a 21/12'],'Comprar agora','gold stars'),
('sleep','midnight navy','SEMANA NATALINA','Fim de ano agitado? Crie seu ritual do sono',['7% OFF a partir de 1 pote',FG,'De 16 a 21/12'],'Comprar agora','a gold crescent moon and stars'),
('trimg','forest green','SEMANA NATALINA','Corpo cansado depois das festas?',['3 formas de magnésio','7% OFF a partir de 1 pote',FG],'Garantir o meu','gold ornaments'),
('omega','deep navy blue','SEMANA NATALINA','Cuide do coração nas festas',['Ômega 3 concentrado + CoQ10','7% OFF a partir de 1 pote',FG],'Comprar agora','gold snowflakes'),
('vitc','deep Christmas red','SEMANA NATALINA','Imunidade em dia no fim de ano',['Vitamina C + quercetina + própolis','7% OFF a partir de 1 pote',FG],'Comprar agora','gold sparkles'),
('creatina','forest green','SEMANA NATALINA','Não pare o treino em dezembro',['Creatina + magnésio taurato','Até 12% OFF levando mais potes',FG],'Garantir a minha','gold stars and a red ribbon'),
('tetra','deep navy blue','SEMANA NATALINA','4 vitaminas em 2 gotas',['A, D3, E e K2','7% OFF a partir de 1 pote',FG],'Comprar agora','gold snowflakes'),
('flexia','deep Christmas red','SEMANA NATALINA','Articulações pedindo cuidado?',['7 ativos em 1 fórmula','7% OFF a partir de 1 pote',FG],'Comprar agora','gold ornaments'),
('kit','forest green','SEMANA NATALINA','Quanto mais potes, maior o desconto',['1 pote: 7% OFF','3 potes: 10% OFF','5 potes: 12% OFF'],'Montar meu pedido','gold confetti and ornaments'),
('hair','deep navy blue','SEMANA NATALINA','Leve 5 potes e ganhe 12% OFF',['3 potes: 10% OFF',FG,'De 16 a 21/12'],'Aproveitar agora','gold sparkles'),
('whey','deep Christmas red','SEMANA NATALINA','Presente que cuida de quem você ama',['7% OFF a partir de 1 pote',FG,'De 16 a 21/12'],'Presentear agora','gold gift bows'),
('omega','forest green','SEMANA NATALINA','Ano novo começa com rotina',['Até 12% OFF levando mais potes',FG,'De 16 a 21/12'],'Comprar agora','gold stars'),
('sleep','deep Christmas red','SEMANA NATALINA','Seu ritual noturno em um copo',['Magnésio, inositol e melatonina','7% OFF a partir de 1 pote',FG],'Comprar agora','gold crescent moon'),
('trimg','deep navy blue','FALTAM 3 DIAS','A Semana Natalina acaba dia 21/12',['Até 12% OFF',FG,'Site todo'],'Garantir agora','a gold calendar icon'),
('vitc','forest green','É AMANHÃ','Amanhã é o último dia',['Até 12% OFF',FG,'Termina 21/12 às 23h59'],'Comprar agora','gold sparkles'),
('creatina','deep Christmas red','ÚLTIMOS DIAS','Ainda dá tempo de aproveitar',['7% OFF a partir de 1 pote','Até 12% OFF com 5 potes',FG],'Aproveitar agora','gold ornaments'),
('hair','midnight navy','ÚLTIMA CHANCE','Acaba hoje às 23h59',['Até 12% OFF',FG,'Site todo'],'Comprar antes que acabe','a big gold clock icon'),
('kit','deep Christmas red','ÚLTIMA CHANCE','Últimas horas da Semana Natalina',['1 pote: 7% · 3 potes: 10%','5 potes: 12% OFF',FG],'Garantir agora','a gold hourglass'),
('omega','forest green','ÚLTIMA CHANCE','Hoje é o último dia',['Até 12% OFF','Até 23h59 de 21/12',FG],'Aproveitar agora','gold sparkles and snowflakes'),
]
REL=[
('hair','Christmas red','NATAL RELÂMPAGO','10% OFF no site todo',['Só 24 e 25/12',FG,'Último presente do ano'],'Aproveitar agora','gold sparkles and small gift bows'),
('whey','deep pine green','NATAL RELÂMPAGO','Treino em dia até no Natal',['10% OFF no site todo',FG,'Só até 25/12'],'Comprar com 10% OFF','snowflakes and a red ribbon'),
('vitc','bright orange','BRINDE DE NATAL','Ganhe uma Super Vitamina C',['Nos 100 primeiros pedidos','+ 10% OFF no site todo',FG],'Quero meu brinde','a red gift ribbon wrapped around, small stars'),
('creatina','golden yellow','NATAL RELÂMPAGO','Relâmpago de Natal: 10% OFF',['24 e 25/12','Site todo',FG],'Garanta a sua','red lightning bolts and tiny snowflakes'),
('trimg','royal blue','NATAL RELÂMPAGO','Último presente do ano',['10% OFF no site todo',FG,'Só 24 e 25/12'],'Comprar agora','white snowflakes and a gold bow'),
('kit','candy red and white stripes','NATAL RELÂMPAGO','Monte sua rotina com 10% OFF',['Site todo com desconto',FG,'Brinde nos 100 primeiros pedidos'],'Aproveitar agora','christmas ornaments and gold confetti'),
('hair','deep night navy','ÚLTIMA CHANCE','Acaba hoje às 23h59',['10% OFF no site todo',FG,'Brinde nos 100 primeiros pedidos'],'Comprar antes que acabe','a big gold clock icon and sparkles'),
('whey','Christmas red','ÚLTIMA CHANCE','Últimas horas de 10% OFF',['Termina hoje, 25/12, às 23h59',FG,'Site todo'],'Garantir agora','gold hourglass and snowflakes'),
('sleep','dusty periwinkle blue','ÚLTIMA CHANCE','Natal Relâmpago termina hoje',['10% OFF até 23h59',FG,'Vale para o site todo'],'Comprar agora','stars, a crescent moon and a red bow'),
('omega','ocean blue','ÚLTIMA CHANCE','Hoje é o último dia do 10% OFF',['Até 23h59 de 25/12',FG,'Super Vitamina C de brinde (100 primeiros)'],'Aproveitar agora','white snowflakes and gold sparkles'),
]
P1=[ # perpétuo semana 02/12 (substitui a v3)
('hair','soft blush pink','HAIR BOTANIKA','Cabelo fraco e unhas que quebram?',['14 ativos em 1 cápsula','Cabelos, unhas e pele','1 cápsula ao dia'],'Quero cuidar','pink capsules floating'),
('hair','deep rose','HAIR BOTANIKA','Beleza que começa de dentro',['Biotina, zinco e selênio','Sem açúcar e sem glúten','Rende 60 dias'],'Comprar agora','pink capsules floating'),
('trimg','soft lavender','TRI[MG] COMPLEX','Cansaço e tensão no fim do dia?',['3 formas de magnésio','Contribui para o relaxamento muscular','2 cápsulas ao dia'],'Comprar agora','purple capsules floating'),
('trimg','deep violet','TRI[MG] COMPLEX','Isolado não basta: 3 formas de magnésio',['Malato, bisglicinato e citrato','Sem sabor, sem preparo',FG],'Comprar agora','white capsules floating'),
('vitc','sunny orange','SUPER VITAMINA C','Quer reforçar a imunidade?',['Vitamina C + quercetina + própolis','Contribui para o sistema imune','2 cápsulas ao dia'],'Comprar agora','orange slices'),
('creatina','pale sky blue','CREATINA + TAURATO','Treino sem evolução?',['Creatina + magnésio taurato','3 g por dose, sem sabor','Mistura no que você já toma'],'Comprar agora','white crystals'),
('whey','warm caramel','WHEY BALANCE','Falta proteína na sua rotina?',['23 g de proteína por dose','Colágeno C-PURE®','Sem adição de açúcares'],'Comprar agora','chocolate cubes'),
('omega','aqua','SUPER ÔMEGA 3 + COQ10','Cuide do coração todos os dias',['EPA 990 mg e DHA 660 mg','Com coenzima Q10','Ômega 3 concentrado'],'Comprar agora','golden softgels'),
('sleep','deep indigo','SLEEP INOSITOL','Deita e a cabeça não desliga?',['Magnésio, inositol e melatonina','Sabor camomila, laranja e lavanda','Dissolve em segundos'],'Comprar agora','stars and a crescent moon'),
('tetra','sunny yellow','TETRAVIT D','Pouco sol na rotina?',['Vitaminas A, D3, E e K2','2 gotas ao dia','Rende até 300 doses'],'Comprar agora','golden drops'),
('flexia','sage green','FLEXIA','Joelho e articulações reclamando?',['Glucosamina + condroitina','Colágeno tipo II e MSM','7 ativos em 1 fórmula'],'Comprar agora','green leaves'),
('kit','peach coral','KIT IMUNIDADE','Imunidade se constrói com constância',['Vitamina C + TetraVit D + Ômega 3','3 produtos numa compra só',FG],'Montar meu kit','orange slices'),
('sleep','mint green','QUIZ BOTANIKA','Não sabe por onde começar?',['Responda em 30 segundos','Escolha o seu objetivo','Receba a sua rotina'],'Fazer o quiz','green leaves'),
('hair','strawberry pink','LEVE MAIS, PAGUE MENOS','Leve 3 potes e ganhe 10% OFF',['2 potes: 5% OFF','3 potes: 10% OFF',FG],'Montar meu kit','red berries'),
('kit','lime green','PRIMEIRA COMPRA','5% OFF na primeira compra',['Cupom BOTANIKA',FG,'Site oficial Botanika'],'Usar meu cupom','green leaves'),
]
P2=[ # perpétuo semana 11/12 (estilo BigBoom/Blessy, foco dor + benefício)
('hair','candy pink','HAIR BOTANIKA','Cabelo caindo no ralo te incomoda?',['14 ativos em 1 cápsula','Biotina, zinco e cisteína','Cabelos, unhas e pele'],'Quero cuidar','pink sparkles'),
('hair','coral','HAIR BOTANIKA','Sua rotina de beleza em 1 cápsula',['Cisteína e metionina','Sem açúcar e sem glúten','Rende 60 dias'],'Comprar agora','white sparkles'),
('hair','lilac','HAIR BOTANIKA','Skincare ✓ Água ✓ E o de dentro?',['14 ativos em 1 cápsula','1 cápsula ao dia','Cabelos, unhas e pele'],'Completar minha rotina','pink check marks'),
('hair','peach','HAIR BOTANIKA','Chega de vários potes',['Vitaminas, minerais e aminoácidos','1 cápsula com 14 ativos',FG],'Comprar agora','gold sparkles'),
('creatina','electric blue','CREATINA + TAURATO','Treina e não vê resultado?',['Creatina monohidratada','+ magnésio taurato','Sem sabor'],'Comprar agora','white lightning bolts'),
('creatina','lime green','CREATINA + TAURATO','Um pote, dois ativos',['3 g de creatina por dose','Magnésio taurato junto','Mistura no que você já toma'],'Comprar agora','navy lightning bolts'),
('trimg','violet','TRI[MG] COMPLEX','Músculos tensos depois do treino?',['3 formas de magnésio','Contribui para o relaxamento muscular','2 cápsulas ao dia'],'Comprar agora','white capsules'),
('trimg','mint','TRI[MG] COMPLEX','Seu corpo pediu uma pausa',['Malato, bisglicinato e citrato','55% do valor diário','Sem sabor, sem preparo'],'Comprar agora','purple capsules'),
('whey','chocolate brown','WHEY BALANCE','Whey com gosto de chocolate de verdade',['23 g de proteína','Colágeno C-PURE®','Sem adição de açúcares'],'Comprar agora','cocoa beans'),
('whey','sand beige','WHEY BALANCE','Proteína limpa pro dia a dia',['Adoçado naturalmente','Sem corantes artificiais','23 g de proteína por dose'],'Comprar agora','chocolate pieces'),
('sleep','midnight blue','SLEEP INOSITOL','Acorda cansada mesmo dormindo?',['Magnésio, glicina e melatonina','Seu ritual noturno em um copo','Dissolve em segundos'],'Comprar agora','stars and a crescent moon'),
('tetra','golden yellow','TETRAVIT D','4 vitaminas. 2 gotas.',['A, D3, E e K2','Em veículo TCM','Rende até 300 doses'],'Comprar agora','golden drops'),
('omega','turquoise','SUPER ÔMEGA 3 + COQ10','Coração merece cuidado diário',['Auxilia na saúde cardiovascular','EPA + DHA + CoQ10','Ômega 3 concentrado'],'Comprar agora','golden softgels'),
('vitc','tangerine','SUPER VITAMINA C','Imunidade que não tira férias',['Vitamina C 600 mg','Quercetina + própolis','Contribui para o sistema imune'],'Comprar agora','orange slices'),
('flexia','olive green','FLEXIA','Subir escada virou um desafio?',['7 ativos em 1 fórmula','Glucosamina + condroitina','Colágeno tipo II'],'Comprar agora','green leaves'),
]
SETS=dict(diad=DIAD,diadfrete=DIADFRETE,natalina=NAT,relampago=REL,perp0212=P1,perp1112=P2)
ANGULO=('Product angle like a clean e-commerce packshot: jar perfectly upright, front-facing and centered, shot straight-on at eye level with the camera only slightly above so just a thin sliver of the lid top shows; '
 'label fully facing the camera and sharp; no tilt, no rotation, no dramatic perspective; soft contact shadow and a subtle glow behind the jar. ')
def prompt(p,bg,tag,h,pills,cta,dec,xmas,ang=''):
    d=('Christmas decorative elements: '+dec) if xmas else ('Decorative elements: '+dec)
    return (f'Static Instagram feed ad, 4:5, bold Brazilian DTC supplement brand style: flat solid {bg} background, clean playful graphic layout. '
     'The product is EXACTLY the packaging from the reference image: keep shape, label, logo, text and colors identical, do not invent label text. Product large in the lower half with a soft shadow. '+ang+''
     f'Top-left small rounded tag: "{tag}". Huge bold rounded sans-serif headline, high contrast: "{h}". Three rounded pill badges with small check icons: "{pills[0]}", "{pills[1]}", "{pills[2]}". '
     f'Bottom rounded CTA button: "{cta}". {d}. No people, no hands, no faces, no Santa. No prices, no currency, no "R$". No other text. Correct Brazilian Portuguese spelling and accents.')
def reqs(name):
    xmas=name in('diad','diadfrete','natalina','relampago')
    return [{'index':i+1,'params':{'model':'gpt_image_2_6','aspect_ratio':'4:5','quality':'high','resolution':'2k','medias':[{'value':M[x[0]],'role':'image_references'}],'prompt':prompt(*x,xmas,ANGULO if name in('diad','diadfrete') else '')}} for i,x in enumerate(SETS[name])]
if __name__=='__main__':
    import json,sys,re
    for n,s in SETS.items():
        for x in s:
            assert not re.search(r'R\$|\d+,\d\d',' '.join([x[3]]+x[4]+[x[5]])),x
        print(n,len(s))
    json.dump({n:reqs(n) for n in SETS},open('reqs.json','w'),ensure_ascii=False)
