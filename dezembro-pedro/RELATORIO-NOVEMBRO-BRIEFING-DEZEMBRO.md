# Botanika · Pedro Lage — Relatório de novembro e briefing para o chat de dezembro

> Escrito em seg 30/11/2026 (~10h, durante a Cyber Monday). Substitui o `BRIEFING.md` antigo, que se perdeu no reset do container (ver §11).
> Este arquivo é autossuficiente: o chat novo deve conseguir trabalhar só com ele + o repositório + os conectores.

---

## 0. Cole isto no chat novo

> Você é meu assistente de operação na **Botanika** (marca brasileira de suplementos). Eu sou o **Pedro Lage**: cuido de **site/Shopify, CRO, landing pages**, e também edito estáticos e vídeos. Tráfego pago é do Otávio.
> Leia primeiro `dezembro-pedro/RELATORIO-NOVEMBRO-BRIEFING-DEZEMBRO.md` no repo `botanikahub/botanika-desing` (branch `claude/youthful-clarke-pkvrbv`), depois `CLAUDE.md`, `PAGINAS.md` e `botanika-lp-superprompt.md`.
> Regras: **não execute nada sem o meu OK**; só Botanika; respostas curtas em português, com tabelas, uma tarefa por vez; tudo que divergir da ficha da oferta é erro e vem com a correção; registre tudo em `dezembro-pedro/DIARIO.md`; **faça commit ao fim de cada dia** (o container é apagado).
> Comece me dizendo o que vence hoje e nos próximos 2 dias.

---

## 1. Regras de trabalho (fixas)
| Regra | Detalhe |
|---|---|
| OK antes de executar | Nada muda na Shopify, tema, cupom, Alliance ou envio sem "pode"/"ok" explícito do Pedro. Leitura e diagnóstico podem. |
| Só Botanika | Nunca VermeFree, Revita, Shoty (inclusive no Creator Club e SendFlow). |
| Alliance OS | Escrita só com OK e em nome do Vitor quando for o caso. |
| Segurança | Nunca pedir token/senha no chat. Nenhum dado de cliente (nome, e-mail, telefone) no repo. |
| Ficha da oferta | É a fonte da verdade da campanha. Divergência = reportar como erro + correção proposta. |
| Commits | Sem identificador de modelo em commit/PR/código. Commit diário (ver §11). |
| Estilo | Português, curto, tabelas, uma tarefa por vez, sempre dizer o que vence primeiro. |
| Escopo do Pedro | **Site, Shopify, CRO, LPs.** Pode sugerir criativos (ele edita), mas tráfego/verba é do **Otávio**; WhatsApp/e-mail/grupos são **Fátima/Sarah**; oferta e metas são **Vitor/Gabriel**. |

---

## 2. Resultados de novembro (Shopify, até 30/11 ~9h30)

**Mês: R$ 718,3 mil de R$ 1,143 mi (63%) · 2.111 pedidos** (Cyber de 30/11 ainda somando; projeção ~R$ 765 mil se a Cyber fizer ~R$ 50 mil).
- Recorrentes: R$ 378,7 mil (53%) · Novos: R$ 339,6 mil (1.091 pedidos).
- Top produtos: Hair R$ 130 mil · Tri[Mg] R$ 114 mil · TetraVit D R$ 96 mil · Ômega 3 + CoQ10 R$ 80 mil · Whey 910 g R$ 42 mil · Vit C R$ 33 mil.

| Fase | Datas | Vendas | Meta | Resultado |
|---|---|---|---|---|
| Pré-campanha | 01–09/11 | R$ 164,3 mil | — | ~R$ 18 mil/dia |
| 11/11 | 10–11/11 | R$ 229,5 mil | — | **11/11 = R$ 190,8 mil, 540 pedidos (melhor dia do ano)** |
| Esquenta | 12–20/11 | R$ 127,6 mil | ~R$ 116 mil | ✅ 110% |
| Botanika Week | 21–26/11 | R$ 82,6 mil | R$ 174,4 mil | ❌ 47% (fim de semana frio, social 0,18% conv., e-mail sem disparo) |
| Botanika Friday | 27–28/11 | R$ 106,6 mil · 309 ped. | R$ 139,5 mil | ⚠️ 76% · conversão 5,9% (2x normal) |
| Domingo véspera | 29/11 | R$ 4,9 mil · 18 ped. | — | site aberto sem desconto |
| Cyber Monday | 30/11 | (em andamento) | R$ 93 mil | testada às 0h10 ✅ |

**Tráfego (Meta) — custo por cliente novo:** ago R$ 42 → set R$ 68 → out R$ 108 → nov ~R$ 113. Investimento subiu 2,7x (ago→out) com clientes novos estáveis em ~1.100/mês. Frequência 14,8/mês, CTR 1,19% (era 4,85% em jun). 62% da verba em público quente; lookalike (R$ 51/compra) e ADV+ Broad (R$ 42, pausado) com ~1% da verba. *(Assunto do Otávio; registrado para contexto.)*

**Creators:** cupons = ~32% da loja em nov. **Victoria** = 63% do canal no mês e ~67% na Friday (R$ 33,5 mil); aparece em 20% dos 2º pedidos da loja.

---

## 3. O que foi feito em novembro (lado do Pedro)
- Temas por campanha: Esquenta 11/11, 11/11 exclusivo, Esquenta Week, **Botanika Week**, **Botanika Friday**, **Cyber** — cada um publicado à mão na virada, com tarja/timer, kits, brinde automático (snippet `bk-1111.liquid`) e barra de frete (`botanika-freeship-weekend.liquid`).
- Descontos automáticos por produto (curvas A/B/C/D), frete grátis e brindes (Cranberry > R$ 400 na Week; Q10 > R$ 500 na Friday; Xarope de Acetilcisteína > R$ 500 na Cyber).
- **Cupons de influencer** (detalhe técnico em §5): para somar com a Friday/Cyber no plano Grow, 58+2 cupons viraram desconto de PEDIDO (escopo "todos os itens"); em 27/11 corrigido o acúmulo entre si (só 1 cupom por pedido). Pedidos #8769 e #8782 (antes da correção) foram os únicos com acúmulo.
- Testes de carrinho ao vivo em cada virada (Playwright, sem finalizar).
- Pauta e números da Reunião de CRO de 24/11; análise da Black; pesquisa em 5 frentes; plano de CRO e PDF "9 ideias para o site".
- Proposta de Natal "Presente que cuida" (kits por pessoa).

---

## 4. Estado da loja em 30/11
| Item | Estado |
|---|---|
| Tema publicado | `4 · CYBER` (id 168832237800) — vira perpétuo em 01/12 |
| Tema de dezembro pronto | `5 · OFICIAL c/ avaliações · a partir de 01/12 00h` (id **168106000616**) — **publicar à mão na virada** |
| Descontos da Cyber | 4 automáticos (10/12/15/20%) + frete grátis, até 30/11 23h59 (saem sozinhos) |
| Brinde Cyber | Xarope Acetilcisteína (variante 49036960399592), entra > R$ 500 depois do desconto |
| App ativo sempre | Upsell.com (desconto de app) |
| Estoque crítico (30/11 9h) | Super Vit C 97 (zerou em 29/11 e foi reposta) · Kit Imunidade 88 · Ômega 3 + CoQ10 88 |
| Cupom "Recompra Mercado Livre — panfleto 10%" | Ativo, soma com produto (decisão do Pedro pendente) |
| RECUPERA5 e "Pesquisa ICP 10%" | Ativos, não somam com nada |
| Plano Shopify | **Grow (não é Plus)** |

IDs úteis: Cranberry brinde `68122684424424` · Q10 brinde `68122684457192` · Acetilcisteína brinde `68246828318952` · Hair `48650670670056` · Tri[Mg] `48115368558824` · TetraVit `48115367936232` · Kit Imunidade `48769157300456` · coleção de cupons "[CUPONS] Todos os Produtos" `gid://shopify/Collection/450958688488`.

---

## 5. VIRADA 01/12 0h05 — checklist (precisa do OK final do Pedro)
Fonte: tarefa Alliance "DEZEMBRO · DIA D — Configurar as regras do mês na Shopify" (atrasada desde 27/11) + "CYBER — Reverter o site, a oferta e as regras de novembro" (prazo 01/12 12h) + runbook `novembro-pedro/entregas/esquenta-1111-runbook-0111.md` (seção "Volta em 01/12").

1. **Publicar o tema `5 · OFICIAL`** (168106000616) e conferir home/PDP/carrinho no celular. Conferir que nenhum brinde/tarja de novembro ficou.
2. **Conferir que os descontos da Cyber expiraram** (só Upsell.com ativo).
3. **Cupons de influencer (60):** valor 2% → **5%**; escopo de "todos os itens" → **coleção 450958688488** (volta a ser desconto de produto); acúmulo conforme runbook: **pedido false, produto e frete true** (Creator Club: confirmar regra — runbook diz "tudo true"). ANGELABRUNA e LUIZAASSIS já estavam em "todos os itens" desde 23/11 → conferir o escopo original antes.
   - ⚠️ **Lição do plano Grow:** cupom de PRODUTO não soma com desconto automático de PRODUTO na mesma linha. Nas campanhas de dezembro (Dia D, Natalina, Relâmpago) a ficha diz que só o cupom de influencer soma, a 2% → **na entrada de cada campanha os cupons precisam virar desconto de PEDIDO de novo, com orderDiscounts false**.
4. **Reativar** os 16 cupons e os 22 descontos permanentes desativados em 01/11 (tirar data de fim), conforme runbook.
5. **Roleta e cupom BOTANIKA (1ª compra)** ativos a partir de 01/12 0h.
6. **Cashback 11/11 (store credit)** vence 30/11 23h59 — Vitor decidiu prorrogar para dezembro; **definir com o Pedro como estender** (crédito da Shopify).
7. Teste no checkout com 1 cupom de influencer + BOTANIKA (não devem somar fora de campanha — regra de 16/10).
8. Marcar no Alliance (com OK): Reverter Friday (prazo era 29/11 12h — já conferido), Reverter Cyber, Configurar regras do mês.

Tarefas agendadas desta sessão de novembro: virada 01/12 03:05Z (`trig_01NyfzXdYVz5qbpQin7pP1pd`), lembrete 01/12 12:10Z (`trig_017JD2r1aZKdfk7KUeQkfsCx`), rotina diária 9h (`trig_01E1qqVguavLsgP4ngyPS5EE`, aponta para `novembro-pedro/`) → **o chat novo deve criar a própria rotina das 9h apontando para `dezembro-pedro/` e o Pedro decide se desliga a de novembro.**

---

## 6. Dezembro — plano, metas e prazos do Pedro
**Metas do mês (Alliance + PDF "Botanika December"):** Meta 1 R$ 700 mil · Meta 2 R$ 840 mil · Meta 3 R$ 1,01 mi. Drivers: investimento R$ 105 mil, custo/sessão R$ 2, conversão 2,5%, ticket R$ 320, retenção 35%.

| Campanha | Datas | Meta | Oferta (ficha — nenhuma aprovada ainda) |
|---|---|---|---|
| Perpétuo | 21 dias | R$ 278,7 mil | Cupons influencer 5%, roleta, BOTANIKA |
| **Dia D** | antecipação 08–11/12 · oferta **12–13/12** (última chance 13/12 20h) | R$ 200 mil (inv. R$ 30 mil) | Até 15% OFF por produto (lista do Gabriel), frete grátis sem mínimo, **Super Vit C de brinde nos 100 primeiros pedidos > R$ 550** |
| Semana Natalina | 16–21/12 | R$ 120 mil | Por quantidade: 7% (1 un) · 10% (3+) · 12% (5+); frete grátis > R$ 249; "receber a tempo do Natal" (⚠️ KPI de 26/11 disse NÃO usar esse argumento — alinhar) |
| Natal Relâmpago | 24–25/12 | R$ 100,8 mil | 10% site todo, frete grátis > R$ 199,90, brinde Vit C |

**Metas do canal do Pedro (site):** conversão ≥ 3% · add-to-cart ≥ 9% · checkout concluído ≥ 50% · ticket > R$ 330 (e, do lado de tráfego, ROAS ≥ 3, CPA ≤ R$ 70, ≥ 15 criativos/7 dias).

**Prazos conhecidos:**
| Data | Tarefa |
|---|---|
| 01/12 0h05 | Virada (§5) |
| 01/12 12h | Conferir reversão da Cyber (Alliance) |
| 01/12 13h | **Reunião de CRO/Site** (toda terça 13h) — levar o plano de CRO (§7) |
| 01/12 18h | Cobrar do Gabriel a lista de descontos por produto do Dia D → repassar a Ítalo, Sarah, Otávio |
| 02/12 18h | Pós-campanha Cyber (Alliance) |
| 04/12 12h | 1º lote de dezembro: 10 vídeos + 10 estáticos universais |
| 04/12 | NF Botanika (prazo 06/12 cai em domingo → antecipar) |
| até 09/12 | Configurar a oferta do Dia D na Shopify (descontos, frete, brinde Vit C limitado a 100 pedidos, cupons a 2% como desconto de pedido) |
| 08/12 | Antecipação do Dia D no ar (tema) |
| 12–13/12 | Dia D |
| Rituais | Daily 9h20 · terça 13h Reunião de CRO/Site |

⚠️ **Brinde do Dia D = Super Vitamina C:** estoque oscilou (37 → 13 → 0 → 97 em 4 dias). Conferir estoque antes de configurar e combinar o limite de 100 pedidos.

---

## 7. Plano de CRO (foco do Pedro em dezembro)
**Diagnóstico (60 dias):** 95% das sessões no celular.
| Etapa | Celular | Computador |
|---|---|---|
| Sessão → carrinho | **8,7%** | 20,5% |
| Carrinho → checkout | 57% | 62% |
| Checkout → compra | 50% | 59% |
| Conversão | **2,46%** | 7,5% |

A venda se perde **antes do carrinho, no celular**. Página do Hair (principal entrada dos anúncios): ~3,8% adicionam ao carrinho; conversão ~1,2% há meses. Coleção Combos e Kits converte 7,3–7,9%.

**O que o cliente vê hoje no celular (Hair/Tri[Mg], tema `product.json`):**
- 1ª tela: tarja + logo + foto do pote + título técnico. Sem preço, benefício, nota ou botão.
- Botão "Comprar" a ~2.300 px (≈3 telas); página com ~19 mil px.
- **Abre com "5 potes" (R$ 437) marcado** (herança do tema 11/11 via `snippets/bk-bf-skin.liquid` + `blocks/_product-quantity-cards.liquid`).
- **Prova social/escassez falsa:** "[10–40] pessoas vendo agora" (aleatório), "Apenas 30 unidades" (fixo; Hair tem >1.000), "+2 mil recompraram" / "+1.380 clientes satisfeitos" com ~13 avaliações reais → risco de confiança e CDC/Procon. **Corrigir no tema de dezembro (pendente de OK).**
- Hair e Tri[Mg] usam o template genérico; o `product.tri-mg-complex.json` (14 UGCs, 7 médicos, comparativo, objeções) está **órfão**.
- Quiz "Descubra seu protocolo" e links do menu quebrados; comparar/wishlist 404; "quem comprou também levou" vazio; produto inativo `creatina-l-carnitina` recebeu 1.333 sessões.

**Proposta enviada ao Vitor (PDF "9 ideias para o site", 27/11):**
1. Página que parece o Stories (vídeo 9:16 em tela cheia + botão por cima)
2. Página que pergunta antes de vender (consulta de 30s: "o que mais te incomoda?")
3. Raio-X do pote (ingredientes saindo do pote, dose × IDR, ANVISA, laudo)
4. Garantia do pote vazio (depende do Vitor)
5. Monte sua caixa (montador com desbloqueios: frete, Manual, brinde)
6. Calendário do pote (data de término + aviso de recompra no WhatsApp)
7. Mural de unhas e cabelos (fotos reais, cupom por foto)
8. Vote no próximo lançamento (B12/metilfolato ~250 buscas, glicina 82, ferro 59, zinco/cobre 54 em 60 dias) (depende do Vitor)
9. Urgência de verdade (corte de expedição real + prazo por CEP, no lugar dos avisos falsos)

**Ordem proposta:** até 07/12: limpeza (quiz, menu, 404, redirect) + ideias 1, 2 e 9 no Hair, em template alternativo (`?view=`) com teste A/B por URL junto com o Otávio + Clarity (já instalado) → versão vencedora no Dia D (12/12) → dez: 5, 6, 7 → jan: 3, 4, 8.
**Meta:** sessão → carrinho no celular 8,7% → 10% ≈ +235 pedidos/mês (~R$ 75 mil/mês).

**Natal "Presente que cuida" (proposta, sem aprovação):** kits por pessoa — mãe que não dorme (Kit Sono R$ 186,48), pai que treina (Kit Whey+Creatina R$ 248,04), cuida do cabelo (**Hair + Tri[Mg]**, não Hair x3), quem vive no corre (TetraVit + CoQ10 ~R$ 172,55), avós (Flexia + TetraVit ~R$ 220,43), amigo secreto até R$ 100; cartão escrito, embalagem, entrega para quem ganha, QR "ative seu presente". Encaixar na Semana Natalina.

---

## 8. Achados da pesquisa (27/11 — 5 frentes, só leitura)
**Loja (7.679 pedidos jun–nov):** 27,5% dos clientes recompram (coorte jul–ago: 42,7%); **mediana de 42 dias** até o 2º pedido; recompradores = 53% da receita. Recompra por 1º produto: Vit C 53%, Sleep 51%, **Tri[Mg] 49% (3 potes: 55%)**, … **Hair 40% (sozinho 33%; 3 potes: 28,8%)**. Pares: TetraVit + Tri[Mg] 16,9% · Hair + Tri[Mg] 16,6% · Hair + TetraVit 12,9% · Hair + Vit C 11,9%. 40% dos pedidos têm 1 produto. Ticket médio R$ 319; 19% dos pedidos entre R$ 250–348 (perto do frete grátis R$ 349). Apps: Upsell.com (ticket R$ 494), Judge.me, Flow, Forms, **Clarity**, Creator Club, RedTrack. Sem assinatura. Pico de horário 9–11h e 20–21h. MG > SP em faturamento.
**Relacionamento:** e-mail quase morto (abertura 0,2–0,45% na base; ~1% da receita); e-mails da Week saíram com 0 envios; automações de rastreio/avaliação prontas e **desligadas** desde 03/11; WhatsApp ~23% da receita; recompra no Unnichat com 13 contatos; 569 pedidos "falar com atendente" sem dono; broadcasts que começam por fluxo saem com 0 envios; regras de frete/cupom contraditórias entre canais. Grupos: ~1.680 membros, saída > entrada.
**Voz do cliente:** compram por preço justo, sabor do Whey, confiança "no Dr."; objeções: frete (nº 1), "funciona pra mim?", qual levar, gestante/lactante, whey sem treinar, cupom que não soma.
**Concorrência:** Essential (Pro-Member para profissionais, cashback 10%), Puravida (assinatura), Growth (pontos 2%), Zelavita (brinde por valor); Botanika sem página no Reclame Aqui e sem reviews indexadas.

---

## 9. Problemas abertos (por dono)
| Problema | Dono |
|---|---|
| Prova social falsa e "5 potes" padrão nas PDPs | **Pedro** (tema de dezembro, com OK) |
| Template órfão do Tri[Mg]; quiz/menu/404; produto inativo com tráfego | **Pedro** |
| Cupom ML 10% acumulando | Pedro decide |
| Extensão do cashback do 11/11 | Pedro + Vitor |
| E-mail (entregabilidade, Week com 0 envios, automações desligadas) | Sarah/Fátima |
| Broadcasts WhatsApp com template errado / 0 envios; atendimento sem dono | Fátima/Sarah |
| Público quente com 62% da verba, sem exclusão de clientes | Otávio |
| Dependência da Victoria | Vitor |
| Creator Club: 79 pendências (4 saques, 11 envios travados) | Equipe Creator Club |
| UTMs bagunçados (70% dos pedidos sem origem) | Otávio + Pedro |

---

## 10. Ferramentas e padrões de execução (o que funciona)
- **Shopify Admin GraphQL** (`graphql_query` / `graphql_mutation`): campos depreciados são recusados → usar `discountNodes` (não `codeDiscountNodes`), `discountClasses` (não `discountClass`), `featuredMedia` (não `featuredImage`), `productByIdentifier`, `publicDisplayName`; `DiscountCountries.includeRestOfWorld` saiu.
- Atualizar cupons em lote: uma mutation com aliases `m1: discountCodeBasicUpdate(id:…, basicCodeDiscount:{…})` (60 de uma vez funcionou).
- **Filtro `created_at` em `orders` não funciona** (voltou vazio/errado): usar `sortKey: CREATED_AT, reverse: true` + paginação por `endCursor`.
- Pedido com frete no `totalShippingPriceSet` pode estar zerado pelo desconto → conferir `shippingLines.discountedPriceSet`.
- **ShopifyQL** (`run-analytics-query`): `FROM sales … TIMESERIES day`, `FROM sessions … GROUP BY landing_page_path / session_device_type / referrer_source`, `FROM searches … GROUP BY search_query`, `FROM payments … GROUP BY payment_gateway`.
- **Tema** (`theme_bash`, `theme_commit`): só editar tema NÃO publicado; `templates/*.json` é JSONC (`jq --jsonc`, preservar o cabeçalho); rate limit → juntar leituras em uma chamada; publicação de tema é **manual** (Pedro).
- **Teste ao vivo** (Playwright no container): `/cart/add.js`, `/cart.js`, `/cart/clear.js`, `/checkout` + digitar cupom; emulação iPhone 13. Alguns hosts de terceiros (GTM, Clarity, Vimeo) são bloqueados no container → tempos de carga medidos ficam otimistas. O aviso "cartão indisponível" no checkout é do robô, não real (conferir em `FROM payments`).
- **Meta Ads MCP:** conta `1164715034920965`; todo call com `client_conversation_id` de 20 caracteres e `client_model`; verificar campos com `ads_get_field_context`.
- **Alliance OS:** `buscar_tarefas` (responsavel "Pedro Lage", marca "Botanika", prazo_de/ate), `obter_ficha_oferta`, `listar_reunioes`.
- Pesquisas grandes: rodar **subagentes em paralelo** (Shopify / CRM / Alliance+Drive / Meta / concorrência), só leitura.

---

## 11. Bloqueios e o que se perdeu
- **Commit bloqueado** pelo modo automático em todo o mês, e **push com 403**. Resultado: **em 30/11 o container foi recriado a partir do último push (16/11)** e perdeu tudo que não tinha subido: diário de 17–27/11, `dezembro-pedro/BRIEFING.md`, `novembro-pedro/cro/` (plano de CRO, prints, HTML/PDF das 9 ideias), `ideias-setor-27-11.md`, `proposta-natal-presentes.md`, `cupons-combina-produto-26-11.txt`. O conteúdo essencial está resumido neste relatório; o **PDF das 9 ideias e as prints foram enviados ao Pedro** (estão no app).
- **Para dezembro:** liberar o commit (modo de permissão "perguntar" ou `/permissions` com `Bash(git commit:*)` e `Bash(git push:*)`) e reconectar o GitHub (https://claude.ai/connect-github). Sem isso, nada do chat sobrevive a um reset.
