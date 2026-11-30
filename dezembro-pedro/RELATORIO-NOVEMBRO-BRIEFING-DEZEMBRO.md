# Botanika · Pedro Lage — Relatório de novembro e briefing para o chat de dezembro
> Escrito pelo chat de novembro em seg 30/11/2026 (~10h, durante a Cyber). Recuperado pelo chat de dezembro em 30/11 a partir da mensagem que o chat de novembro tentou enviar (o envio entre sessões foi bloqueado, mas o texto ficou no histórico). Substitui o BRIEFING.md antigo, perdido no reset do container (ver §11).

## 1. Regras de trabalho (fixas)
- OK antes de executar: nada muda na Shopify, tema, cupom, Alliance ou envio sem "pode"/"ok" explícito do Pedro. Leitura e diagnóstico podem.
- Só Botanika (nunca VermeFree, Revita, Shoty — inclusive Creator Club/SendFlow).
- Alliance OS: escrita só com OK e em nome do Vitor quando for o caso.
- Nunca pedir token/senha no chat. Nenhum dado de cliente no repo.
- Ficha da oferta = fonte da verdade. Divergência = erro + correção proposta.
- Sem identificador de modelo em commit/PR/código. Commit diário.
- Português, curto, tabelas, uma tarefa por vez, sempre o que vence primeiro.
- Escopo do Pedro: site, Shopify, CRO, LPs (pode sugerir criativos; ele edita). Tráfego/verba = Otávio; WhatsApp/e-mail/grupos = Fátima/Sarah; oferta/metas = Vitor/Gabriel.

## 2. Resultados de novembro (Shopify, até 30/11 ~9h30)
Mês: R$ 718,3 mil de R$ 1,143 mi (63%) · 2.111 pedidos (Cyber somando; projeção ~R$ 765 mil se a Cyber fizer ~R$ 50 mil). Recorrentes R$ 378,7 mil (53%) · Novos R$ 339,6 mil (1.091 pedidos). Top: Hair R$ 130 mil · Tri[Mg] R$ 114 mil · TetraVit D R$ 96 mil · Ômega 3+CoQ10 R$ 80 mil · Whey 910 g R$ 42 mil · Vit C R$ 33 mil.

| Fase | Datas | Vendas | Meta | Resultado |
|---|---|---|---|---|
| Pré | 01–09/11 | R$ 164,3 mil | — | ~R$ 18 mil/dia |
| 11/11 | 10–11/11 | R$ 229,5 mil | — | 11/11 = R$ 190,8 mil, 540 pedidos |
| Esquenta | 12–20/11 | R$ 127,6 mil | ~R$ 116 mil | 110% |
| Week | 21–26/11 | R$ 82,6 mil | R$ 174,4 mil | 47% |
| Friday | 27–28/11 | R$ 106,6 mil · 309 ped. | R$ 139,5 mil | 76% · conv. 5,9% |
| Dom véspera | 29/11 | R$ 4,9 mil · 18 ped. | — | site aberto sem desconto |
| Cyber | 30/11 | em andamento | R$ 93 mil | testada 0h10 ✅ |

Meta Ads: custo por cliente novo ago R$ 42 → nov ~R$ 113; investimento 2,7x ago→out com novos estáveis ~1.100/mês; frequência 14,8; CTR 1,19%; 62% da verba em quente; lookalike (R$ 51) e ADV+ Broad (R$ 42, pausado) ~1% da verba (assunto do Otávio). Creators ~32% da loja; Victoria = 63% do canal no mês, ~67% na Friday (R$ 33,5 mil), 20% dos 2º pedidos.

## 3. O que foi feito (lado do Pedro)
Temas por campanha publicados à mão na virada (Esquenta 11/11, 11/11 exclusivo, Esquenta Week, Week, Friday, Cyber) com tarja/timer, kits, brinde automático (snippets/bk-1111.liquid) e barra de frete (snippets/botanika-freeship-weekend.liquid). Descontos automáticos por produto (curvas A/B/C/D), frete grátis, brindes (Cranberry > R$ 400 Week; Q10 > R$ 500 Friday; Xarope Acetilcisteína > R$ 500 Cyber). Cupons de influencer: ver §5. Testes de carrinho ao vivo em cada virada (Playwright). Pauta CRO 24/11; análise da Black; pesquisa 5 frentes; plano de CRO + PDF "9 ideias"; proposta Natal.

## 4. Estado da loja em 30/11
- Tema publicado: 4 · CYBER (168832237800). Tema de dezembro pronto: 5 · OFICIAL c/ avaliações (168106000616) — publicar à mão na virada.
- Descontos Cyber: 4 automáticos (10/12/15/20%) + frete grátis, até 30/11 23h59 (saem sozinhos). Brinde Cyber: Xarope (variante 49036960399592) > R$ 500 após desconto.
- Upsell.com (desconto de app) sempre ativo.
- Estoque 30/11 9h: Vit C 97 (zerou em 29/11, reposta) · Kit Imunidade 88 · Ômega 88.
- Cupom "Recompra Mercado Livre — panfleto 10%": ativo, soma com produto (decisão do Pedro pendente). RECUPERA5 e "Pesquisa ICP 10%": ativos, não somam com nada.
- Plano Shopify: Grow (não Plus).

IDs: Cranberry brinde 68122684424424 · Q10 brinde 68122684457192 · Acetilcisteína brinde 68246828318952 · Hair 48650670670056 · Tri[Mg] 48115368558824 · TetraVit 48115367936232 · Kit Imunidade 48769157300456 · coleção cupons gid://shopify/Collection/450958688488.

## 5. VIRADA 01/12 0h05 — checklist (OK final do Pedro)
1. Publicar 5 · OFICIAL (168106000616); conferir home/PDP/carrinho no celular; nenhum brinde/tarja de novembro.
2. Conferir que descontos da Cyber expiraram (só Upsell.com).
3. Cupons influencer (60): 2% → 5%; escopo "todos os itens" → coleção 450958688488 (volta a desconto de produto); acúmulo conforme runbook: pedido false, produto e frete true (Creator Club: runbook diz "tudo true" — confirmar). ANGELABRUNA e LUIZAASSIS já estavam em "todos os itens" desde 23/11 → conferir escopo original.
   ⚠️ Plano Grow: cupom de PRODUTO não soma com desconto automático de PRODUTO na mesma linha. Nas campanhas de dezembro (só influencer soma, a 2%) os cupons precisam virar desconto de PEDIDO de novo, com orderDiscounts false.
4. Reativar os 16 cupons e os 22 descontos permanentes desativados em 01/11 (tirar data de fim) — runbook.
5. Roleta e BOTANIKA (1ª compra) ativos a partir de 01/12 0h.
6. Cashback 11/11 (store credit) vence 30/11 23h59 — Vitor decidiu prorrogar; definir com o Pedro como estender.
7. Teste no checkout: 1 cupom influencer + BOTANIKA (não devem somar fora de campanha — regra 16/10).
8. Alliance (com OK): Reverter Friday (já conferido), Reverter Cyber, Configurar regras do mês.

## 6. Dezembro
Metas: M1 R$ 700 mil · M2 R$ 840 mil · M3 R$ 1,01 mi. Drivers: inv. R$ 105 mil, custo/sessão R$ 2, conversão 2,5%, ticket R$ 320, retenção 35%.

| Campanha | Datas | Meta | Oferta (fichas não aprovadas) |
|---|---|---|---|
| Perpétuo | 21 dias | R$ 278,7 mil | influencer 5%, roleta, BOTANIKA |
| Dia D | antecipação 08–11/12 · oferta 12–13/12 (última chance 13/12 20h) | R$ 200 mil (inv. R$ 30 mil) | até 15% por produto (lista do Gabriel), frete grátis sem mínimo, Vit C brinde nos 100 primeiros pedidos > R$ 550 |
| Semana Natalina | 16–21/12 | R$ 120 mil | 7% (1 un) · 10% (3+) · 12% (5+); frete grátis > R$ 249; "receber a tempo do Natal" (KPI 26/11 disse NÃO usar — alinhar) |
| Natal Relâmpago | 24–25/12 | R$ 100,8 mil | 10% site todo, frete grátis > R$ 199,90, brinde Vit C |

Metas do site: conversão ≥ 3% · ATC ≥ 9% · checkout ≥ 50% · ticket > R$ 330.

Prazos: 01/12 0h05 virada · 01/12 12h reverter Cyber · 01/12 13h Reunião CRO (toda terça) · 01/12 18h cobrar Gabriel (descontos Dia D → Ítalo, Sarah, Otávio) · 02/12 18h pós-Cyber · 04/12 12h 1º lote (10 vídeos + 10 estáticos) · 04/12 NF (06/12 é domingo) · até 09/12 configurar Dia D · 08/12 antecipação no ar · 12–13/12 Dia D. Daily 9h20.

⚠️ Brinde do Dia D = Vit C: estoque oscilou 37 → 13 → 0 → 97 em 4 dias.

## 7. Plano de CRO
95% das sessões no celular. Sessão→carrinho: celular 8,7% × computador 20,5%; carrinho→checkout 57/62%; checkout→compra 50/59%; conversão 2,46% × 7,5%. A venda se perde antes do carrinho no celular. PDP Hair: ~3,8% ATC, ~1,2% conversão há meses; Combos e Kits 7,3–7,9%.

No celular (Hair/Tri[Mg], product.json): 1ª tela sem preço/nota/botão; Comprar a ~2.300 px; página ~19 mil px; abre com "5 potes" (R$ 437) marcado (snippets/bk-bf-skin.liquid + blocks/_product-quantity-cards.liquid); prova social/escassez falsa ("[10–40] pessoas vendo agora", "Apenas 30 unidades", "+2 mil recompraram"/"+1.380 clientes satisfeitos" com ~13 avaliações reais) → corrigir no tema de dezembro (pendente OK); product.tri-mg-complex.json órfão (14 UGCs, 7 médicos, comparativo); quiz e links do menu quebrados, comparar/wishlist 404, "quem comprou levou" vazio; creatina-l-carnitina inativo com 1.333 sessões.

9 ideias (PDF enviado ao Vitor 27/11): 1 Página Stories · 2 Consulta de 30s · 3 Raio-X do pote · 4 Garantia do pote vazio (Vitor) · 5 Monte sua caixa · 6 Calendário do pote · 7 Mural de unhas e cabelos · 8 Vote no próximo lançamento (B12/metilfolato ~250 buscas, glicina 82, ferro 59, zinco/cobre 54) (Vitor) · 9 Urgência de verdade. Ordem: até 07/12 limpeza + 1, 2, 9 no Hair em template alternativo (?view=) com A/B por URL (Otávio) + Clarity → vencedora no Dia D → dez 5, 6, 7 → jan 3, 4, 8. Meta: ATC celular 8,7% → 10% ≈ +235 pedidos/mês (~R$ 75 mil).

Natal "Presente que cuida" (sem aprovação): Kit Sono R$ 186,48 · Kit Whey+Creatina R$ 248,04 · Hair + Tri[Mg] (não Hair x3) · TetraVit+CoQ10 ~R$ 172,55 · Flexia+TetraVit ~R$ 220,43 · amigo secreto até R$ 100; cartão, embalagem, entrega para quem ganha, QR. Encaixar na Natalina.

## 8. Achados (pesquisa 27/11)
Recompra: 27,5% dos clientes (coorte jul–ago 42,7%); mediana 42 dias; recompradores 53% da receita. Por 1º produto: Vit C 53%, Sleep 51%, Tri[Mg] 49% (3 potes 55%), Hair 40% (sozinho 33%, 3 potes 28,8%). Pares: TetraVit+Tri[Mg] 16,9% · Hair+Tri[Mg] 16,6% · Hair+TetraVit 12,9% · Hair+Vit C 11,9%. 40% pedidos 1 produto. Ticket R$ 319; 19% entre R$ 250–348. Apps: Upsell.com, Judge.me, Flow, Forms, Clarity, Creator Club, RedTrack. Sem assinatura. Picos 9–11h e 20–21h. MG > SP.

Relacionamento: e-mail quase morto (abertura 0,2–0,45%); Week com 0 envios; automações de rastreio/avaliação prontas e desligadas desde 03/11; WhatsApp ~23% receita; recompra Unnichat 13 contatos; 569 "falar com atendente" sem dono; broadcasts que começam por fluxo saem com 0 envios; regras de frete/cupom contraditórias entre canais. Grupos ~1.680 membros, saída > entrada.

Voz do cliente: preço justo, sabor do Whey, confiança "no Dr."; objeções: frete (nº 1), "funciona pra mim?", qual levar, gestante/lactante, whey sem treinar, cupom que não soma.

Concorrência: Essential (Pro-Member, cashback 10%), Puravida (assinatura), Growth (pontos), Zelavita (brinde por valor); Botanika sem Reclame Aqui e sem reviews indexadas.

## 9. Problemas abertos (dono)
Prova social falsa e "5 potes" padrão (Pedro) · template órfão Tri[Mg], quiz/menu/404, produto inativo (Pedro) · cupom ML 10% (Pedro decide) · cashback 11/11 (Pedro+Vitor) · e-mail (Sarah/Fátima) · broadcasts/atendimento (Fátima/Sarah) · verba em quente sem exclusão (Otávio) · dependência da Victoria (Vitor) · Creator Club 79 pendências (equipe CC) · UTMs (70% pedidos sem origem) (Otávio+Pedro).

## 10. Ferramentas e padrões
- GraphQL: usar discountNodes (não codeDiscountNodes), discountClasses (não discountClass), featuredMedia, productByIdentifier, publicDisplayName; DiscountCountries.includeRestOfWorld saiu.
- Lote de cupons: uma mutation com aliases m1..m60 discountCodeBasicUpdate (funcionou).
- Filtro created_at em orders não funciona: usar sortKey CREATED_AT reverse + endCursor.
- Frete em totalShippingPriceSet pode estar zerado por desconto → ver shippingLines.discountedPriceSet.
- ShopifyQL: sales/sessions/searches/payments com TIMESERIES e GROUP BY.
- Tema: só editar NÃO publicado; templates JSONC (jq --jsonc, preservar cabeçalho); rate limit → agrupar; publicar é manual.
- Teste ao vivo: Playwright /cart/add.js, /cart.js, /cart/clear.js, /checkout; iPhone 13. "Cartão indisponível" no checkout é do robô (conferir FROM payments).
- Meta MCP: conta 1164715034920965; client_conversation_id de 20 chars + client_model; verificar campos com ads_get_field_context.
- Alliance: buscar_tarefas (responsavel "Pedro Lage", marca "Botanika"), obter_ficha_oferta, listar_reunioes.
- Pesquisas grandes: subagentes em paralelo, só leitura.

## 11. Bloqueios e perdas
Commit bloqueado o mês todo + push 403 → em 30/11 o container foi recriado a partir do último push (16/11) e perdeu: diário 17–27/11, BRIEFING.md, novembro-pedro/cro/ (plano, prints, HTML/PDF), ideias-setor-27-11.md, proposta-natal-presentes.md, cupons-combina-produto-26-11.txt. O PDF e as prints foram entregues ao Pedro. Para dezembro: liberar commit (modo "perguntar" ou /permissions com Bash(git commit:*) e Bash(git push:*)) e GitHub reconectado.
