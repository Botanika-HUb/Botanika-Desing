# Briefing de passagem · Pedro Lage · Botanika · dezembro → janeiro 2027

> Feito em 28/12/2026 pelo chat de dezembro, a pedido do Pedro, para o **chat novo que cuida das tarefas de JANEIRO da Botanika**.
> O chat de dezembro continua ativo até **31/12** e resolve **todas** as tarefas com prazo em dezembro. O chat novo começa pelas de janeiro.
> Leia este arquivo **inteiro** antes de executar qualquer coisa. A seção 9 é o diário dia a dia de dezembro: use-a para responder "o que aconteceu no dia X".
> Este arquivo é atualizado pelo chat de dezembro até 31/12. Se a última data da seção 9 for anterior a 31/12, peça ao Pedro a versão final.

---

## 0. Prompt para colar no chat novo

```
Você vai cuidar das minhas tarefas de JANEIRO na Botanika (sou o Pedro Lage: tráfego, site/Shopify, CRO, criativos estáticos e edição de vídeo).
Antes de tudo, leia no repo botanika-hub/botanika-desing (branch claude/confident-carson-04uioi):
1. CLAUDE.md
2. janeiro-pedro/BRIEFING.md (este briefing: regras, receitas, IDs, lições e o diário dia a dia de dezembro)
3. dezembro-pedro/DIARIO.md (últimos dias)
Depois monte janeiro-pedro/PLANO.md e janeiro-pedro/DIARIO.md a partir do Alliance OS (marca Botanika, responsável "Pedro Lage")
e me mande o resumo do que vence primeiro, em tabela. Nada é executado sem o meu OK.
```

> ⚠️ **O chat novo só enxerga este arquivo se ele estiver no GitHub.** Desde 18/12 todo push deste chat deu **403**, e em 28/12 a troca de máquina apagou os commits de 19 a 26/12 que não tinham subido.
> Antes de abrir o chat novo: reconectar o GitHub em https://claude.ai/connect-github (e conferir se o app Claude está instalado no repositório) e pedir ao chat de dezembro para fazer o push.
> Se ainda não der, **cole este arquivo inteiro** no chat novo.

---

## 1. Quem é o Pedro e como ele trabalha

- **Pedro Lage**: tráfego, site/Shopify e CRO da Botanika. Na Alliance também é dono dos **criativos estáticos** e da **edição de vídeo**.
- Quer **português**, respostas **curtas**, **tabelas**, **uma tarefa por vez**, **sempre começando pelo que vence primeiro**.
- Responde com botões ou frases curtas ("Religar os 14 cupons", "Seguir a ficha", "Só explicar", "pode seguir com a 2"). Trate a frase como o OK **só daquilo**.
- Ritmo de cada tarefa: **ler/conferir → prévia (com print quando for visual) → OK → executar → conferir de novo → registrar (DIARIO + Alliance se ele mandar)**.
- Ele também traz pedidos avulsos do grupo do time (prints do WhatsApp, principalmente da **Lissia**, do atendimento). Nesses casos: conferir na loja, achar a causa com evidência e **redigir a resposta pronta para ele colar**.

### Regras fixas (texto do Pedro, não quebrar)
| Regra | Detalhe |
|---|---|
| **Nada sem OK** | "Não execute nada (Shopify, tema, cupom, Alliance, envio) sem o meu OK. Leitura e diagnóstico pode." |
| **Só Botanika** | "Só Botanika (nunca VermeFree, Revita ou Shoty)." Em 04/12 o conector da Shopify estava logado na **Revita**: parei e pedi para trocar. Confira a loja antes de mexer (`shop { name myshopifyDomain }`) |
| **Ficha = verdade** | "Tudo que divergir da ficha da oferta é erro: me avise com a correção proposta." Ficha no Alliance (`obter_ficha_oferta` com o `campanha_id`) |
| **Registro** | "Registre tudo no DIARIO.md e faça commit + push no fim de cada dia." |
| **Dados** | "Nenhum dado de cliente no repo e nunca me peça token ou senha." (sem nome, telefone, e-mail, CEP de cliente) |
| **Cupons** | "me fala antes de editar qualquer coisa" (21/12) e "confere os cupons .. já tivemos problemas com isso" |
| **Políticas da loja** | "não quero que edite nada ainda" (22/12) |
| **Vídeos de creators** | "eu aprovando vc vai subir na pasta de editados, mas só vai subir depois de aprovados" |
| **Higgsfield** | "o higsfield tá liberado pode usar como quiser" |
| **Arte de anúncio** | Nunca R$ na arte (exceção autorizada uma vez: "Frete grátis acima de R$ 249" no Dia D). % pode. Mínimos em R$ só na copy. Nada de promessa de cura/tratamento/resultado garantido |
| **Alliance** | Ler à vontade. Escrever (comentar, concluir, registrar entrega) só com OK, e **aparece em nome do Vitor** |
| **Tema** | **Nunca publicar tema** sem o Pedro dizer explicitamente (ele disse uma vez, 24/12: "já pode publicar o tema também"). O tema no ar (MAIN) não é editado por aqui: trabalhe numa cópia |
| **Sessão do tema** | Antes de mexer em produto, preço, cupom, desconto, coleção, estoque ou arquivo de tema, **avise a sessão do tema** `session_01MWYgjLP59Zy8eCaQvBGgvP` com `send_message` (ela edita o tema ao vivo e faz o teste A/B) |
| **Commit** | Nunca pôr o identificador do modelo em commit, PR ou código |

---

## 2. Rotinas e calendário fixo

| Rotina | Quando | O que faz |
|---|---|---|
| Conferência da manhã | Todo dia útil | Loja (tema no ar, descontos ativos, cupons, brinde), pedidos do dia, Drive (vídeos novos), Alliance (atrasadas, hoje, próximos 2 dias, descrição completa). Resumo curto e pergunta por onde começar |
| Teste A/B | Toda segunda (rotina "Conferir o teste A/B da vez e subir o próximo") | Compara com a faixa normal dos 3 meses sem campanha. Teste nunca roda durante campanha |
| UGCs fixas | Quinta e sexta (rotina "Editar os vídeos das UGCs fixas e mandar ao Otávio") | Anna Luiza 15/semana, Damaris 5/semana. Pastas: Anna `1DrlXzOoHgDAlYJMKJ7KL1uv2in42_OdC`, Damaris `1zCeuVN-1Sydd_t6EAma1XOim-n7cRh4S`. Em dezembro **não chegou nenhum vídeo** (04, 10 e 17/12): o Pedro avisa o Vitor |
| 15 estáticos do perpétuo | Toda sexta (rotina) | Estilo BigBoom/Blessy, só produto, sem R$ |
| Cupons novos do Creator Club | Toda semana | O app cria cupons que nascem somando com tudo. Conferir acúmulo e % (ver lição 10) |
| Nota fiscal | Dia 06 (próxima 06/01) | Só o Pedro emite; marcar no Alliance com OK |
| Entrada de campanha | 00h05 do 1º dia | Influenciadoras a 2%, testes de carrinho, tema no ar, brinde |
| Saída de campanha | 00h05 do dia seguinte ao fim | Kits, cupons e influenciadoras de volta; conferir brindes |

Rituais do time: Daily 9h20; reunião de CRO/Site às terças 13h; reunião de KPI (Vitor confere quem entregou).

---

## 3. Ferramentas e onde está cada coisa

| Ferramenta | Uso e cuidados |
|---|---|
| **Alliance OS** | `buscar_tarefas` com `marca: "Botanika"`, `responsavel: "Pedro Lage"` (com "Pedro" não acha), `prazo_de`/`prazo_ate`. A saída é grande: salve e resuma. Ler sempre a `descricao_markdown`: decisões novas chegam por ela. `obter_ficha_oferta`, `listar_campanhas` (marca, mês `2027-01`), `registrar_entrega`, `comentar_tarefa`, `atualizar_tarefa` (status `feito`). Dependência aberta trava a conclusão (`remover_dependencia` só com OK) |
| **Shopify Admin GraphQL** | Loja **Botanika Brasil** (`p01bpt-x2.myshopify.com`, botanikabrasil.com.br), fuso America/Sao_Paulo (00h BRT = 03:00Z). Carregar a skill `admin-graphql` (e `references/discounts.md`, `inventory.md`, `analytics.md`) antes da 1ª escrita. Conexões no máximo `first:100` |
| **ShopifyQL** | Vendas: `FROM sales SHOW total_sales, orders, average_order_value TIMESERIES day WITH TOTALS SINCE … UNTIL …`. Comparar: `COMPARE TO <data> UNTIL <data> WITH PERCENT_CHANGE`. Por produto: `GROUP BY product_title`. Sessões: `FROM sessions SHOW sessions, conversion_rate` |
| **draftOrderCalculate** | Teste de carrinho **sem criar pedido**. Sempre com `acceptAutomaticDiscounts:true` (sem isso os automáticos não entram). Endereço de teste: Av Paulista 1000, São Paulo SP, 01310-100, `countryCode:BR` |
| **Playwright** | Carrinho no site no ar: `/cart/add.js`, `/cart.js`, `waitUntil:'domcontentloaded'` + timeout 60 s (`networkidle` trava por causa dos rastreadores). O site bloqueia `curl` (403) |
| **theme_bash / theme_screenshot / theme_commit** | Editar temas **não publicados**. Limite de uso: espere 60 s quando der "busy". Templates JSON têm cabeçalho `/* */` (preservar). Prévia: `https://p01bpt-x2.myshopify.com/?preview_theme_id=<ID>` |
| **theme_publish** | Só com o Pedro mandando, com `userConfirmed:true` |
| **Supreme Theme Scheduler** | App que agenda troca de tema. **Só o Pedro opera.** A API não mostra os agendamentos: peça print |
| **Higgsfield** | Estáticos e banners (modelo `gpt_image_2_6`, 4:5, com a foto real do pote). **Confira o rótulo gerado** (a IA erra: "33g" × 38g, "450UI" × 430UI, texto embaralhado). Seedream para remover objetos (limão, laranja) |
| **Google Drive** | `search_files`, `download_file_content` (até ~10 MB). Arquivos maiores: receptor do Apps Script `scripts/drive/sobe-drive.sh` (até ~36 MB; nunca imprimir o token: filtrar com `sed -E 's/token=[^&" ]*/token=***/g'`) |
| **Meta Ads** | Leitura de anúncios e vídeos. Reels não têm `download_hd_url`: o Pedro baixa pelo Gerenciador |
| **Scheduled tasks** (`create_trigger`, `send_later`) | Entradas e saídas de campanha às 00h05. **Ficam presas à sessão** e falham se a sessão reiniciar (ver lição 3) |
| **Vercel / Cloudflare** | A árvore de links `social.botanikabrasil.com.br` é servida pelo **Cloudflare Pages** (`botanika-social.pages.dev`), não pela Vercel. `11do11.botanikabrasil.com.br` é alias Vercel |

---

## 4. IDs úteis (confira antes de usar)

### Temas
| Tema | ID | Uso |
|---|---|---|
| **7 · BASE PADRÃO · sem campanhas** | 169314255080 | **No ar desde 26/12 00h03** (perpétuo) |
| 7 · BASE PADRÃO · sem campanhas + teste A/B | 169780510952 | Cópia com a PDP B e as 4 páginas stories (`?view=stories-hair` etc.). Esteve no ar 22–23/12 |
| 9 · NATAL RELÂMPAGO | 169393225960 | Usado 24–25/12 |
| 8 · SEMANA NATALINA | 169387000040 | Usado 16–21/12 |
| 6 · DIA D v2 | 169637740776 | Usado 12–13/12 |
| Testa a/b 09/12 | 169542385896 | Tema do teste A/B da sessão do tema (09–11/12 e 14–15/12) |
| 5b · OFICIAL + quiz corrigido | 169271263464 | Base de 02/12 (quiz, CNPJ no rodapé, Esquenta desligado) |

Para cada campanha: **duplicar o tema que está no ar** (não um antigo: em 11/12 o tema do Dia D estava defasado em relação ao do teste A/B) e aplicar a camada da campanha.

### Descontos perpétuos (a "volta ao perpétuo" mexe nestes)
- **22 kits automáticos** — desde 29/12 (decisão confirmada pelo Pedro em 30/12): **3 potes 5% / 5 potes 10%** (2 potes sem desconto; antes era 2 potes 5% / 3 potes 10%). Mais o "Lançamentos: 5 potes com 10% OFF" (1611506843880). Com o Upsell são **24 de 25 automáticos**. IDs dos 22: 1578041540840, 1578041573608, 1578041606376, 1578041639144, 1578041671912, 1578041704680, 1578041737448, 1578041770216, 1578041802984, 1578041835752, 1578041868520, 1578041901288, 1578041934056, 1578041966824, 1578041999592, 1578042032360, 1589440282856, 1589440315624, 1589440348392, 1589440381160, 1589440413928, 1589440446696 (`DiscountAutomaticNode`).
- **Cupons fixos** (`DiscountCodeNode`): BOTANIKA 1554255773928 (5%, 1 uso por cliente) · 5OFF 1608130232552 · PRIMEIRACOMPRA 1608254816488 · INSTA 1608429699304 · ANOVA10 1561732186344 · JOELHO5 1563906474216 · ORTOP 1564028272872 · VOLTA5 1566942200040 · VOLTA10 1566942232808 · RECUPERA10 1566943281384 · RECUPERA10MAIL 1567487131880 · RECUPERA10ZAP 1567487164648 · RECUPERA5 1595464483048 · LIVE8 1574971343080 · ALUNONOVA15 15% 1577684402408 · ALUNONOVA15 frete 1577684500712 (FreeShipping) · AVALIAY646RF 1591950246120 · RECOMPRAML 1601050149096 · DIRECT10 1606439043304 (10%, 1 uso por cliente) · PESQUISA10 1597660856552 (termina 01/01 23h59).
- **Não religar:** SENTIMOSFALTA e DEVOLTA (desligados de propósito); cupons do Dia D, da Natalina, NATAL15CLI; creators encerrados em 17/12 (OSVALDO, OSÓRIO, DRGIBRAN, DRANAYARAALVIANO, RAFA, ISAPAEL, JUCASTRO).
- **Influenciadoras:** `dezembro-pedro/entregas/influenciadoras-pct-original.csv` (66 cupons em 28/12: 65 em 5% e **NUTRIMICHELLE 15%**, porque ela não tem comissão).
- **Upsell.com** ocupa 1 dos 25 automáticos.

### Produtos e estoque
- **Vitamina C · Brinde** (R$ 0, UNLISTED): produto 15452988571880, variante 68232738963688, InventoryItem 70216374419688, location 86000107752. Controle de estoque ligado, DENY. Em 28/12: 106 em estoque, 18 reservados.
- Protocolo Ciclo Fisiológico: 30 dias 68727960469736 (183,15) · 60 dias 68727960666344 (253,56, frete grátis) · 90 dias 68727960731880 (411,48, frete grátis). Perfil de envio 118408741096.
- Hair variante 48650670670056 (R$ 108,70). Super Ômega 3 48115368034536.
- Coleção "Combos e Kits" 444249571560 (15 itens). Coleção interna "[RELÂMPAGO] Site todo menos brinde" 514800386280.

### Preços de dezembro (Gabriel, 03/12)
Hair 108,70 · Tri[Mg] 94,80 · TetraVit D 126,70 · Ômega 3 174,70. Kit Imunidade 382,41 · Kit Sono 193,05. Os 8 "Protocolo …" (kits por problema) = soma cheia dos avulsos − 10%.

---

## 5. Receitas que funcionaram (copie)

### 5.1 Entrada de campanha
1. **Antes (até a véspera):** ler a ficha; criar os descontos da campanha **agendados** (`startsAt`/`endsAt` em UTC); agendar o fim dos kits e dos cupons perpétuos para a hora de entrada; conferir o **limite de 25 automáticos** (agendados contam); brinde com estoque ligado e o número da ficha; tema da campanha pronto e conferido no celular; Pedro agenda o tema no Supreme (peça o print).
2. **00h05:** salvar o % atual de **todos** os cupons de creator no CSV (inclusive os criados depois da última campanha) e baixar para 2%; conferir que o tema da campanha está no ar; testar com `draftOrderCalculate`: produto avulso, kit/protocolo, cupom de influenciadora somando, cupons perpétuos recusados, frete grátis acima e abaixo do mínimo, brinde no carrinho real (Playwright).
3. Avisar o Pedro do resultado (PushNotification se ele não estiver no chat).

### 5.2 Saída ao perpétuo
1. Conferir que os descontos da campanha expiraram.
2. 22 kits → `endsAt:null` (`discountAutomaticBasicUpdate`).
3. Cupons fixos → `endsAt:null` (`discountCodeBasicUpdate`; frete do ALUNONOVA15 com `discountCodeFreeShippingUpdate`).
4. Influenciadoras → % do CSV (`customerGets:{value:{percentage}}`), conferir **cada uma** por query.
5. Tema perpétuo no ar (Supreme do Pedro). Contar brindes (100 − disponível).
6. Testes: 2 potes sem desconto, 3 potes = 5%, 5 potes = 10%, BOTANIKA 5%, DIRECT10 10%, influenciadora 5%, frete grátis só ≥ R$ 349.

### 5.3 Acúmulo de descontos (o que mais deu problema)
- Desconto em "todos os itens" é classe **PEDIDO**; em coleção/produto é classe **PRODUTO**. Dois descontos só somam se **os dois** permitirem a classe do outro.
- Influenciadoras: classe PEDIDO, `combinesWith {orderDiscounts:false, productDiscounts:true, shippingDiscounts:true}`. Para elas somarem com o desconto da campanha, **o desconto da campanha tem que ser de PRODUTO** (no Relâmpago, 10% sobre a coleção "Site todo menos brinde").
- Faixas por produto (Dia D) precisam de `productDiscounts:true` entre si, senão o carrinho misturado aplica só uma (erro de 12/12).
- Kits automáticos não somam entre si (3 potes não leva também o de 2).

### 5.4 Coleção automática para desconto
`collectionCreate(collection:{title, sources:[{source:{title, targetType:PRODUCTS, inclusion:{matchType:ALL, conditions:[{variantPrice:{relation:GREATER_THAN, value:{amount:"0", currencyCode:BRL}}}]}, exclusion:{matchType:ANY, conditions:[{productTag:{matchType:ANY, relation:TAGGED_WITH, values:["brinde"]}}]}}}]})`. A forma antiga `input`/`ruleSet` falha.

### 5.5 Estoque do brinde
`inventoryItemUpdate(id, input:{tracked:true})` e `inventorySetQuantities(input:{name:"available", reason:"correction", quantities:[{inventoryItemId, locationId, quantity, changeFromQuantity}]}) @idempotent(key:"…")`.

### 5.6 Estáticos de anúncio
Estilo BigBoom/Blessy: fundo de cor chapada, pote grande e real, título gigante, 3 pílulas de benefício, botão. 1080×1350. Copy só com dados da página do produto. Sem R$ na arte. Conferir o rótulo de cada peça. Planilha de copy junto. Subir no Drive só com OK; registrar a entrega no Alliance (Vitor → Otávio) só com OK.

### 5.7 Atendimento (casos da Lissia)
Ver a hora do print, cruzar com o `updatedAt` dos descontos e com os pedidos (`orders` por `created_at`, ler só zip/UF/frete/itens, nada de dado pessoal no repo), achar a causa e redigir a resposta. A oferta extra para a cliente é sempre decisão do Pedro.

---

## 6. Lições de dezembro (não repetir)

1. **Volta ao perpétuo que não roda.** Em 22/12 a tarefa das 00h05 travou e o perpétuo ficou desligado até a tarde. Em 26/12 a saída do Relâmpago também não completou: **o site ficou de 26/12 00h até 28/12 11h sem kits, sem BOTANIKA e sem nenhum cupom perpétuo** (fim de semana com −59% de faturamento e 0,5% de conversão no sábado). Regra: na manhã seguinte a toda saída, **conferir a loja por query** antes de qualquer outra coisa.
2. **Sessão reinicia e o agendamento perde o passo.** 12/12 (faixas do Dia D não criadas às 23h05) e 16/12 (faixas da Natalina fora do ar de 00h a 09h). Crie os descontos **agendados com antecedência** na Shopify, em vez de depender da tarefa das 00h.
3. **Limite de 25 descontos automáticos** (agendados contam). Em 17/12 a conta ia a 29; os 4 [VOLTA 06-10/01] foram apagados (config em `dezembro-pedro/entregas/volta-0601-config.md`) e precisam ser **recriados** quando couber.
4. **Política de estoque que volta sozinha.** Ômega 3, Kit Imunidade e Protocolos voltaram de CONTINUE para DENY durante a noite (17→18/12). Provável sincronização (Olist ERP, Botanika Estoque, Dash Estoque ou Flow). Conferir de novo no dia seguinte.
5. **Achar cupom pelo código exato** (`codeDiscountNodeByCode`), não pelo título (08/12: ANOVA10 "não existia" pela busca no título).
6. **Campos que mudaram no GraphQL:** `customerSelection` → `context`; `automaticDiscountNodes`/`codeDiscountNodes` → `discountNodes`; não existe filtro `type:automatic`; `includeRestOfWorld` saiu; país é enum sem aspas (`BR`); não passar `appliesOnSubscription`.
7. **Calculadora de frete do carrinho** mostra o preço da transportadora **antes** do desconto e o estado "Acre" (primeiro da lista). O frete grátis automático só aparece no checkout. Isso gerou reclamação no Relâmpago (25/12). Proposta pendente para o tema: aviso "frete grátis aplicado no pagamento".
8. **BOTANIKA vale 1 vez por cliente** (2.416 usos). "Cliente não consegue usar" quase sempre é: cupom expirado naquele momento ou já usado.
9. **Tarefa marcada como feita no Alliance sem estar feita na loja** (30/11: regras do mês). Sempre conferir na loja antes de fechar.
10. **Creator Club** cria cupons novos que nascem a 5% e somando com tudo; na entrada da campanha eles ficam de fora da baixa para 2% se não forem levantados na hora (INGRYD, GESSICA em 17/12). Levantar todos os "Creator" ativos na hora (`discountNodes(query:"title:Creator* AND status:active")`) e também os sem prefixo.
11. **Ficha × decisão do Pedro.** Quando o Pedro decide diferente da ficha (ex.: Dia D terminar 23h59 × ficha 20h; RECUPERA10 ativo no Relâmpago), registrar no DIARIO e propor ao Vitor corrigir a ficha.
12. **Kits com o "de" errado** (09/12): "de" tem que ser a soma cheia dos avulsos. Bundles com estoque só pelo app **Shopify Bundles** (o Pedro faz no admin; o conector travaria o produto).
13. **Rótulo gerado por IA** sai errado com frequência: conferir gramas, UI e nomes em toda peça.
14. **Push 403 e troca de máquina.** Commits que não sobem se perdem quando a sessão troca de máquina (aconteceu em 28/12). Se o push falhar, avisar o Pedro **no mesmo dia** para reconectar o GitHub.

---

## 7. Resultados de dezembro (números da Shopify, só agregados)

| Período | Faturamento | Pedidos | Ticket |
|---|---|---|---|
| Mês (01–28/12) | R$ 305.797 | 950 | R$ 314 |
| Dia D (12–13/12) | R$ 62.840 | 162 | R$ 383 (conversão 3,3%; 44 brindes) |
| Semana Natalina (16–21/12) | R$ 89.457 | 279 | R$ 316 |
| Natal Relâmpago (24–25/12) | R$ 16.726 | 51 | R$ 322 (18 brindes) |
| Fim de semana pós-Natal (26–27/12) | R$ 8.686 | 32 | R$ 259 (perpétuo desligado) |
| Dia normal sem campanha (01–11/12) | R$ 6–12 mil | 20–41 | — |

---

## 8. Passagem de bastão

### Fica com o chat de DEZEMBRO (até 31/12)
| Prazo | Tarefa (Alliance) | Situação em 28/12 |
|---|---|---|
| 18/12 | ROTINA — UGCs fixas (dd56a) | Nenhum vídeo chegou |
| 21/12 | Editar os vídeos do protocolo (1e327) | Aguarda brutos do Dr. William |
| 22/12 | Natalina: reverter ao perpétuo (8a006) e pós-campanha (afbc0) | Reversão feita na loja em 22/12; falta registrar e o pós |
| 22/12 | Vídeos dos kits (aa7db), mãe OTIMIZAÇÕES · CRIATIVOS (69894) | Aguarda gravação da Mafe |
| 22/12 | LP com os vídeos do Dr. William (4bfff) e LP do protocolo (4666f, 23/12) | LP no ar em `/pages/protocolo-ciclo`; falta o vídeo |
| 23/12 | Recesso: conferir a loja e plano para erro (f5565) | Conferência feita em 22/12; faltam nomes de quem vigia, pedido de teste e Mercado Livre com o Vitor. O `PLANO-RECESSO.md` se perdeu (refazer) |
| 26/12 | Relâmpago: reverter ao perpétuo (e1c4a) | Concluído na loja em 28/12; falta o Alliance |
| 28/12 | Teste A/B da vez (7db2f) | A fazer |
| 29/12 | Regras de janeiro na Shopify (72c2b) e pós-campanha do Relâmpago (fc229) | A fazer. Janeiro já tem campanhas (abaixo) |

### Passa para o chat de JANEIRO
| Prazo | Tarefa | Observação |
|---|---|---|
| 01/01 | RECESSO DE FIM DE ANO · SITE E MARKETPLACES (57584) | Mãe |
| 06/01 | ROTINA — Nota fiscal de Pedro Lage (79500) | Só o Pedro emite |
| 07/01 | Escrever as perguntas do quiz e criar o cupom (7041a) | Quiz mostra cupom; conferir se o cupom está ativo |
| 08/01 | Mostrar o prazo real de entrega acima do botão (fc555) e versão com contador, CEP e frete grátis (a90da) | Depende do horário de corte da logística, **ainda sem dado** |
| 15/01 | Quiz de duas perguntas em pop-up com cupom (16a4a) e A/B na home (1230b) | Teste A/B só fora de campanha |

### Campanhas de janeiro no Alliance (status "planejamento" em 28/12)
| Campanha | Datas | Meta |
|---|---|---|
| Dia D | 11/01 00h → 16/01 23h59 | R$ 66.093 |
| Semana do Ritual de Janeiro | 18/01 00h → 24/01 23h59 | R$ 115.662 |
| Fecha Mês Relâmpago | 25/01 00h → 23h59 | R$ 66.093 |
Também: a ação **[VOLTA 06-10/01]** (5/10/15/20% a partir de R$ 150/250/350/450) foi apagada em 17/12 para caber no limite e precisa ser recriada (config em `dezembro-pedro/entregas/volta-0601-config.md`). PESQUISA10 termina em 01/01 23h59.

---

## 9. Diário dia a dia de dezembro

> Fonte: `dezembro-pedro/DIARIO.md` (detalhe completo de 30/11 a 18/12 e de 28/12) e a conversa do chat. **19 a 21/12 e parte de 22 a 26/12 foram reconstruídos** a partir do resumo da conversa, porque os commits desses dias se perderam.

### 30/11 (dom) · preparação da virada
- Pasta `dezembro-pedro/` criada; BRIEFING de novembro, CLAUDE.md, PAGINAS.md e superprompt lidos. 175 tarefas do Pedro lidas; PLANO v2 montado.
- Loja: nada de dezembro estava agendado. "DEZ · Dia D — Configurar as regras do mês" estava como feita no Alliance sem estar feita.
- **Bloco A (OK):** 13 cupons reagendados para 01/12 00h sem fim (BOTANIKA, ANOVA10, JOELHO5, ORTOP, VOLTA5, VOLTA10, RECUPERA10, RECUPERA10MAIL, RECUPERA10ZAP, LIVE8, ALUNONOVA15, ALUNONOVAFRETE, AVALIAY646RF).
- Roleta do tema 5 ligada e fixada em "5% OFF" (BOTANIKA). BOTANIKAFRETE fica expirado.

### 01/12 (ter) · virada para dezembro
- 00h06: bloco B **não executado** porque a Cyber tinha sido prorrogada até 09h por alguém. 09h27: Cyber saiu; tema 5 no ar.
- **OK:** 22 kits reativados sem fim; 60 influenciadoras de 2% para 5%. NUTRIMICHELLE e DAMARIS ajustados (na época, a 5%; em 22/12 o Pedro decidiu NUTRIMICHELLE 15%).
- Alliance: Cyber "Reverter" marcada feita (divergência: prorrogada até 09h).
- Ação de volta: 521 clientes etiquetados (64 Ex-fiéis + 457 Em risco, 51 no controle), 5 segmentos; SENTIMOSFALTA e DEVOLTA desligados.
- Quiz corrigido no tema 5b (produto inativo quebrava o JSON); CNPJ 65.100.830/0001-36 no rodapé; código do Esquenta desligado.
- Dia D: frete grátis em todos os pedidos criado (depois desligado em 11/12). Captura de leads sem telefone no AC: correção em `entregas/lead-endpoint/`.
- Atendimento: ALUNONOVA15 funcionando (cliente já tinha usado); criados NOVASAUDE15CLI e CASHBACK7708 (R$ 77,08) de uso único.

### 02/12 (qua)
- Briefing do chat de OTIMIZAÇÕES criado (`BRIEFING-OTIMIZACOES.md`).
- GitHub reconectado; correção da captura publicada na `lp`.
- Lista de descontos do Dia D (Gabriel) anexada no Alliance. Pedro publicou o tema 5b (CNPJ, quiz, kits certos).
- 15 estáticos do perpétuo e 10 estáticos do Dia D no Drive e no Alliance.
- Dia D: kits terminam 11/12 23h, cupons 12/12 00h, brinde Vit C estoque 100; tema "6 · DIA D (base Cyber)" com banners Higgsfield.

### 03/12 (qui)
- **Preços novos** na Shopify: Hair 108,70 · Tri 94,80 · TetraVit 126,70 · Ômega 174,70; Kit Imunidade 382,41; Kit Sono 193,05. LPs recalculadas; PAGINAS.md atualizado.
- Semana Natalina: 20 estáticos no Drive.

### 04/12 (sex)
- Natalina: agendamentos e runbook (`entregas/natalina-runbook.md`); tema "8 · SEMANA NATALINA" (7/10/12%, frete ≥ R$ 249). Erro meu corrigido: 7% já em 1 pote e última chance 20h.
- Biblioteca de concorrentes no Drive + planilha; 15 estáticos do perpétuo da semana 11/12; 10 estáticos do Relâmpago; 18 imagens da PMax.
- **Refação sem preço:** 70 estáticos refeitos sem R$ (regra do Pedro).
- Conector da Shopify estava na **Revita**: parei; Pedro reconectou na Botanika.
- Relâmpago: tema "9 · NATAL RELÂMPAGO" (169393225960), 4 banners, agendamentos, runbook (`entregas/relampago-runbook.md`); entregas no Alliance.

### 05/12 (sáb)
- Sem registro de trabalho.

### 06/12 (dom)
- Revisão de 248 tarefas. PMax estáticos e as 3 do Relâmpago (tema, oferta, brinde) concluídas no Alliance.

### 07/12 (seg)
- PMax vídeos: Pedro marcou feita sem material. Supreme conferido por print (6 agendamentos).
- YouTube Demand Gen: 8 faixas laterais, 12 animados, logo 1200×1200 oficial, 5 + 7 vídeos horizontais (Drive "YouTube Botanika — Demand Gen (dezembro)"). Ajustes do Otávio (volume do AD007, limão do Ômega e laranja do TetraVit removidos).
- TikTok Shop: 2 imagens do Tri. Achado: fotos principais do Tri e do Sleep na Shopify com rótulo embaralhado (troca pendente).
- Nota fiscal marcada; 10 estáticos de remarketing (dor e benefício) no Drive e no Alliance.
- Referência do seletor em meses do Ômega (só leitura).

### 08/12 (ter)
- ANOVA10 já estava ativo (busca pelo título falhou: usar o código exato).

### 09/12 (qua)
- Links com UTM para o Instagram (`dezembro-pedro/utm-social/`). Rascunho do pedido de anúncios dos kits.
- 8 kits por problema conferidos e corrigidos (de = soma cheia, por = −10%; textos 12% → 10%).
- **DIRECT10** criado (10%, 1 uso por cliente, ManyChat) e entregue à Sarah.
- Roteiros do Dr. William com 2 divergências (potes por duração; Hair tem 14 ativos).

### 10/12 (qui)
- UGCs: 0 vídeos. Conferência do Dia D: DIRECT10 ganha fim 12/12; faixas sem 4 kits; influenciadoras levantadas na hora da entrada. Supreme conferido.

### 11/12 (sex)
- Supreme reagendado pelo Pedro (só Dia D e volta). Super Vitamina C vende sem estoque.
- Tema "6 · DIA D v2" (169637740776) a partir do tema do teste A/B; contraste da home.
- **Ficha v4 sem frete grátis** → desligado; à tarde o Vitor decidiu **frete grátis ≥ R$ 249**: criado, tema, copy e 4 artes refeitas.
- Decisões: fim 13/12 23h59; kits com 10% sem faixa; Ômega vende sem estoque.

### 12/12 (sáb) · Dia D, dia 1
- Faixas das 23h05 não rodaram (sessão reiniciou): criadas às 00h06 (8/10/12/15%). Influenciadoras 62 → 2%. Testes ok.
- Manhã: **erro** — faixas não somavam entre si num carrinho misturado (#9548, #9554, #9557, #9560 pagaram ~R$ 66 a mais no total). Corrigido (`productDiscounts:true`).

### 13/12 (dom) · Dia D, dia 2
- Campanha rodando; sem incidente registrado.

### 14/12 (seg) · saída do Dia D
- Resultado: R$ 62.840, 162 pedidos, 44 brindes. Perpétuo de volta até a Natalina; influenciadoras ao %.
- **Protocolo Ciclo Fisiológico 30/60/90** criado (frete grátis no 60 e 90) e LP `/pages/protocolo-ciclo` publicada como página da loja (instalada nos temas 7, 8 e 9).

### 15/12 (ter)
- 63 tarefas lidas; várias concluídas (logística, UGCs, copy da LP, kits por problema na coleção Combos e Kits, fotos e páginas dos kits, cupom de cada creator).
- Pedido #8641 (2 Cranberry): explicar que era 1. A/B da PDP sem significância; Pedro decidiu **não** levar o A/B para o tema 7.
- Faixa normal de início de carrinho (Hair 3,2–3,7%, Tri 2,6–3,7%, TetraVit 2,6–5,9%, Ômega 3,4–4,2%).
- **Páginas stories** (Hair, Tri, TetraVit, Ômega) no tema "7 + teste A/B" (169780510952): stories no topo + PDP B. Cupom **5OFF** criado (citado nos vídeos UGC).

### 16/12 (qua) · Semana Natalina, dia 1
- Faixas 7/10/12% e frete ≥ R$ 249 criadas ~09h (ficaram fora de 00h a 09h por reinício). 62 influenciadoras → 2%. Pedro publicou o tema 8.
- 8 estáticos do protocolo (Drive + Alliance). Árvore de links: só os 3 links trocados (Cloudflare Pages); extra na Vercel desfeito.
- Vídeos curva A do Otávio lidos.

### 17/12 (qui)
- Ômega, Kit Imunidade e Protocolos liberados para vender sem estoque. Cupom de exceção **NATAL15CLI** (15%, 1 uso, até 21/12).
- UGCs: 3ª semana sem vídeo. Conferência do Relâmpago: limite de 25 ia estourar → 4 [VOLTA 06-10/01] apagados (config salva).
- Mensagem ao Otávio com as correções dos roteiros.

### 18/12 (sex)
- Natalina: 52/49 pedidos nos dias 16/17. Os 6 itens liberados voltaram para DENY de madrugada: liberados de novo e investigação (apps de estoque). Último commit que chegou ao GitHub.

### 19/12 (sáb) a 21/12 (seg) · reconstruído
- Vendas: 19/12 R$ 9.204 (30 pedidos) · 20/12 R$ 12.240 (40) · 21/12 R$ 26.684 (70, último dia da Natalina).
- Vídeos da **Victoria Miranda** editados (pasta Editados `1YMldbY43M-xC1_fR2MnA-mCgvtjYy6qf`): v2 `1GDV13t1Ojuw69fgf6JCzOXhVwcx-L60R`, VarB `14m0IGm5kk__ZkOAGwX5VaqNO_dimE7Qt`, VarC `11fYqV0HjSrn_kcmM8oC6wD1P0THC03A_`, VarD `12S7774g78Gb9kSPyX6c9LP4LV_8H7llA`, VarE `1mV9pPCpHEzbMqclt_yevtKoKCVieYqx-`. Versão com efeitos sonoros reprovada ("péssimo"): **sem efeitos sonoros**. Ganchos D e E feitos a partir dos 2 ganchos editados da Victoria. Vídeos da Suzana também foram trabalhados.
- 21/12: Pedro decidiu "Deixar somar" (BOTANIKA, 5OFF, PRIMEIRACOMPRA, INSTA somando no Relâmpago; mudou em 22/12) e a regra "me fala antes de editar qualquer coisa" nos cupons.

### 22/12 (ter) · saída da Natalina + preparação do Relâmpago
- Vendas R$ 9.283 (30 pedidos).
- A tarefa das 00h05 da saída **travou**: o perpétuo não voltou de manhã. Conferência do recesso (f5565): tema "7 + teste A/B" no ar, frete ≥ R$ 349, páginas 200, NOVASAUDE15DEZ (28–29/12), NEWS5 e GRUPO5 (27–31/12), TRIO8 (26–28/12), KIT8 agendados (em 29/12 alguém tirou a data de fim do TRIO8 e do KIT8: os dois seguem ativos, 8%); Protocolo Performance Muscular Cappuccino −1.
- **OK "pode religar o perpétuo e criar o relâmpago":** kits até 23/12 23h, cupons até 24/12 00h, PESQUISA10 até 01/01; 62 influenciadoras de volta (NUTRIMICHELLE 15%: "ela não tem comissão").
- Relâmpago criado: 10% (convertido para **por produto** sobre a coleção "Site todo menos brinde", para o 2% das influenciadoras somar) e frete grátis ≥ R$ 199,90, de 24/12 00h a 25/12 23h59.
- Brinde: estoque ligado com 100, DENY (conferido na tarefa do Alliance).
- "Seguir a ficha": BOTANIKA, 5OFF, PRIMEIRACOMPRA e INSTA saem em 24/12. "Deixar ativos": RECUPERA10 (soma) e RECUPERA5 (não soma).
- Políticas da loja: "não quero que edite nada ainda".

### 23/12 (qua)
- Vendas R$ 3.924 (15 pedidos). Kits saíram às 23h.

### 24/12 (qui) · Natal Relâmpago, dia 1
- 00h05: tudo conferido; tema 9 publicado por mim com o OK ("já pode publicar o tema também"); 65 influenciadoras a 2% (55 + 10 novas do Creator Club).
- Testes: Hair 97,83; Longevidade 320,93; VICTORIA soma (95,88); BOTANIKA/5OFF/DIRECT10/LIVE8 recusados; brinde entra em R$ 667,35 e não em R$ 195,66. Vendas do dia R$ 6.078 (20).

### 25/12 (sex) · Natal Relâmpago, dia 2
- Vendas R$ 10.648 (31). Brindes: 8 até a noite. À meia-noite expliquei ao Pedro que o tema 7 dependia dele no Supreme.
- Uma cliente viu frete de R$ 16,19 no carrinho (ver lição 7).

### 26/12 (sáb)
- 00h03: tema "7 · BASE PADRÃO · sem campanhas" (169314255080) publicado (Supreme).
- A saída das 00h05 disparou às 03h05Z mas **não completou** (reinício): o perpétuo ficou desligado o fim de semana. Vendas R$ 3.176 (10), conversão 0,5%.

### 27/12 (dom)
- Vendas R$ 5.510 (22). Perpétuo ainda desligado.

### 28/12 (seg)
- Troca de máquina: commits de 19–26/12 perdidos. Vendas até o início da tarde: R$ 2.732 (10 pedidos).
- 11h03–11h17 alguém (não este chat) religou kits, BOTANIKA, LIVE8, RECOMPRAML e as 65 influenciadoras (todas a 5%).
- Balanço do Relâmpago e do fim de semana (seção 7).
- **OK "Religar os 14 cupons":** 5OFF, PRIMEIRACOMPRA, INSTA, ANOVA10, JOELHO5, ORTOP, VOLTA5, VOLTA10, RECUPERA10MAIL, RECUPERA10ZAP, ALUNONOVA15 (15% e frete), AVALIAY646RF, DIRECT10 sem fim.
- **OK "Voltar para 15%":** NUTRIMICHELLE. CSV refeito com 66 cupons (DANINOVAIS novo).
- Lissia: 3 Hair a R$ 326,10 e BOTANIKA recusado às 10h52 → estavam expirados; voltaram 11h03. Cliente do frete no Relâmpago → "Só explicar".
- Este briefing.

### 29/12 (ter)
- 16h29: alguém (não este chat) alterou o tema 7 e mudou os 22 kits para 3 potes 5% / 5 potes 10%, e criou "Lançamentos: 5 potes com 10% OFF". NOVASAUDE15DEZ terminou às 23h59 (25 usos).
- Regras de janeiro: mensagem ao Vitor sobre a VOLTA (limite de 25 automáticos) e as datas da ficha do Dia D.

### 30/12 (qua)
- Lissia: NOVASAUDE15DEZ expirado; indicado o ALUNONOVA15 (1 Hair R$ 92,40).
- Conferência do perpétuo: tema, cupons, influenciadoras e frete ≥ R$ 349 certos. Pedro confirmou a mudança dos kits: "Foi decisão, manter".


### 02/01/2027 (sáb) · fechamento de dezembro
- Conector da Shopify estava na loja Shoty; trocado para a Botanika com o OK do Pedro.
- Perpétuo conferido e certo: tema 7 no ar; 24 de 25 automáticos (Upsell, 22 kits 3 potes 5% / 5 potes 10%, Lançamentos 5 potes 10%); cupons fixos sem fim; 68 influenciadoras a 5% e NUTRIMICHELLE 15%; frete grátis ≥ R$ 349; PESQUISA10, NEWS5 e GRUPO5 expiraram na virada; TRIO8 e KIT8 ativos sem data de fim (8%) desde 29/12; indicação AMG- agendada para 20/01; brinde Vit C com 88, oculto e sem venda sem estoque.
- Alliance: 8 tarefas de dezembro seguem abertas (dd56a, 1e327, 4bfff, 4666f, 69894, aa7db, f5565, 7db2f), quase todas esperando vídeos de terceiros.
