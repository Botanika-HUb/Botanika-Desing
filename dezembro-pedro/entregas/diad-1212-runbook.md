# Dia D 12/12 · roteiro da virada (rascunho de 01/12, aguardando o Gabriel)

Fonte: ficha do Dia D no Alliance (v3, 26/11, ainda **não aprovada para execução**) + leitura da Shopify em 01/12.

## Oferta (ficha)
- Até 15% OFF no site todo, com % próprio por produto (lista do Gabriel)
- ~~Frete grátis em todos os pedidos, sem mínimo~~ → **11/12, ficha v4: sem frete grátis; frete normal da loja (grátis ≥ R$ 349)**
- Brinde: Super Vitamina C nos primeiros 100 pedidos acima de R$ 550
- Cupons: só o de influenciadora soma, e cai de 5% para 2%. Os demais não valem
- 12/12 00h → 13/12 20h (ficha) · a campanha no Alliance vai até 13/12 23h59 ❓

## Pendências (mensagem ao Gabriel, 01/12)
1. % por produto (de preferência poucas faixas: cada faixa = 1 desconto automático; limite de 25)
2. Cupons da Nova Saúde (parceria): desligam ou ficam?
3. Kits de 2 e 3 potes saem? (se ficarem, somam com o % do produto)
4. Fim: 20h ou 23h59?
5. Antecipação (08 a 11/12): tem desconto ou só comunicação?
6. Brinde: os "100 pedidos" contam todos ou só os acima de R$ 550?

## ⚠️ Estoque (01/12)
| Produto | Estoque | Observação |
|---|---|---|
| Super Vitamina C | **76** | Menor que os 100 brindes, e ainda tem a venda normal. Avisar Vitor/Gabriel |
| Super Ômega 3 + CoQ10 | 54 | baixo para um Dia D |
| Kit Imunidade (usa Vit C e Ômega) | 55 | depende dos dois acima |

## Produtos para a lista de % (21 ativos, preço cheio)
TetraVit D 117,12 · Super Ômega 3 + CoQ10 163,12 · Super Vitamina C 89,52 · Tri[Mg] 87,50 · Creatina + Taurato 128,30 · Sleep Inositol 119,70 · Whey 455 g (Chocolate, Sem Sabor, Cappuccino) 147,30 · Whey 910 g Chocolate 253,20 · Hair 99,40 · MSM 68,80 · NAC 68,70 · NAC Xarope 38,20 · Coenzima Q10 74,60 · Cranberry 74,20 · Flexia 127,80 · Kit Imunidade 361,71 · Kit Whey + Creatina + Taurato 248,04 · Kit Sono 186,48 · Kit Completo (NAC+MSM+CoQ10+Cranberry) 257,67

## Virada 12/12 00h (o que muda)
| Item | Hoje | Dia D | Como |
|---|---|---|---|
| % por produto | — | criar N descontos automáticos de produto (1 por faixa), agendados 12/12 00h → fim; somam com pedido e frete | criar já agendados assim que a lista chegar |
| 22 kits de 2/3 potes | ativos | desligar (se o Gabriel confirmar) | data de fim 11/12 23h59:59 e reabrir no fim |
| Frete grátis sem mínimo | MeuCorreios ≥ R$ 349 | ❌ **cancelado 11/12** (ficha v4): desconto 1603344367848 desativado antes de começar | frete normal da loja |
| 62 cupons de influenciadora | 5% | 2% | mutation com os aliases às 00h05 (não dá para agendar % ) |
| BOTANIKA, LIVE8, RECUPERA10/10MAIL/10ZAP, RECUPERA5, VOLTA5/10, ANOVA10, AVALIAY646RF, Pesquisa ICP, Recompra ML | ativos | desligados | data de fim 11/12 23h59:59; reativar no fim. **Recompra ML e LIVE8/RECUPERA10/BOTANIKA somam com desconto de produto: se ficarem, somam com o Dia D** |
| ORTOP, JOELHO5, Nova Saúde 15% + frete | ativos | ❓ Gabriel | — |
| SENTIMOSFALTA, DEVOLTA (ação de volta) | desligados | continuam desligados | — |
| Roleta (BOTANIKA 5%) | ligada | esconder (o cupom não vale) | tema do Dia D |
| Brinde Vit C > R$ 550 | — | produto R$ 0 + regra no tema + contagem | igual ao brinde de novembro |
| Tema | 5 (ou 5b) | cópia do 5b com a comunicação do Dia D | Supreme às 00h |

## Saída (fim da campanha)
Inverso: tirar os % por produto e o frete grátis, reativar os kits e os cupons, influenciadoras voltam a 5%, roleta volta, brinde sai, tema perpétuo volta.

## Testes (antes e depois da virada)
- 1 produto de cada faixa: preço com o % certo
- produto + influenciadora 2%: soma
- produto + BOTANIKA: recusado
- pedido > R$ 550: brinde entra; < R$ 550: não entra
- ~~frete zerado em pedido pequeno~~ → pedido < R$ 349 paga frete normal (ficha v4)

## Execução (02/12, OK do Pedro: a) Kit Whey+Creatina+Taurato 10%; b) kits saem; c) Nova Saúde desligada no Dia D; d) brinde segue mesmo sem estoque real, limite = 100 pedidos)
| Item | Feito em 02/12 | Volta em 14/12 00h05 |
|---|---|---|
| Frete grátis Dia D (1603344367848) | desativado em 11/12 (ficha v4, sem frete grátis) | nada a fazer |
| 22 kits 2/3 potes | `endsAt` 11/12 23h00 (02:00Z) | `endsAt: null` |
| BOTANIKA, LIVE8, RECUPERA10/10MAIL/10ZAP, RECUPERA5, VOLTA5/10, ANOVA10, AVALIAY646RF, Recompra ML, Nova Saúde 15% + frete, ORTOP, JOELHO5 | `endsAt` 12/12 00h (03:00Z) | `endsAt: null` |
| Pesquisa ICP (1597660856552) | `endsAt` 12/12 00h | **voltar para 2027-01-01T02:59:59Z** (fim original) |
| "Vitamina C · Brinde" (var. 68232738963688) | estoque controlado = 100, sem vender sem estoque | desligar controle depois (ou deixar) |
| Tema "6 · DIA D" (169324249320) | duplicado do 5b; snippet `bk-1111` = Dia D; roleta desligada | Supreme volta ao 5b |
| 4 faixas (8/10/12/15%) + Kit Whey+Creatina+Taurato na de 10% | **criar 11/12 23h05** (limite de 25) | saem sozinhas 13/12 23h59 |
| 62 influenciadoras | **12/12 00h05 → 2%** | 5% |
