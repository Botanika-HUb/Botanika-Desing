# Briefing de passagem · Pedro Lage · Botanika · novembro → dezembro 2026

> Feito em 26/11 a pedido do Pedro, para o chat novo que cuida das **tarefas de dezembro da Botanika**.
> O chat de novembro fica ativo até 30/11 e resolve tudo de novembro. O chat novo começa por dezembro.
> Leia este arquivo inteiro antes de executar qualquer coisa.

---

## 0. Prompt para colar no chat novo

```
Você vai cuidar das minhas tarefas de DEZEMBRO na Botanika (sou o Pedro Lage: tráfego, site/Shopify, CRO e criativos estáticos + edição de vídeo).
Antes de tudo, leia no repo botanika-hub/botanika-desing:
1. dezembro-pedro/BRIEFING.md (este briefing: regras, padrões, ferramentas, lições de novembro)
2. novembro-pedro/DIARIO.md (últimos dias) e novembro-pedro/STATUS.md (último bloco)
Depois monte dezembro-pedro/PLANO.md, STATUS.md e DIARIO.md a partir do Alliance OS (marca Botanika, responsável Pedro Lage)
e me mande o resumo do que vence primeiro. Nada é executado sem o meu OK.
```

> ⚠️ O chat novo só enxerga este arquivo se ele estiver no GitHub. Em novembro o push deu **403** o mês todo.
> Antes de abrir o chat novo: reconectar o GitHub em https://claude.ai/connect-github e pedir ao chat de novembro para fazer commit + push.
> Se ainda não der, cole este arquivo inteiro no chat novo.

---

## 1. Quem é o Pedro e como ele trabalha

- **Pedro Lage**: tráfego, site e CRO da Botanika. Na Alliance também é dono do **site/Shopify** e dos **criativos estáticos + edição de vídeo**.
- Ele quer **português**, respostas **curtas**, **tabelas**, e **uma tarefa por vez**.
- O ritmo de trabalho é sempre o mesmo:
  1. Pedro pergunta "qual a próxima tarefa?".
  2. O chat lista as tarefas abertas com o prazo e sugere uma.
  3. Pedro responde "pode seguir com a N".
  4. O chat executa em passos: **ler/conferir → prévia (com print) → OK → salvar → conferir de novo → registrar**.
- Ele costuma responder com números ("pode seguir com a 2", "pode salvar", "pode corrigir").

### Regras fixas (não quebrar)
| Regra | Detalhe |
|---|---|
| **Nada sem o OK do Pedro** | "não execute nada sem antes eu der o ok". Ler, conferir e montar prévia pode; salvar, publicar, mudar desconto, mexer em pedido ou mandar mensagem só com OK explícito |
| **Só Botanika** | Nunca VermeFree, Revita ou Shoty. Se ele citar uma delas, pare e avise |
| **Alliance OS** | Ler à vontade. Escrever (comentar, mudar status) só com OK e **em nome do Vitor** |
| **Credenciais** | Nunca pedir token ou senha no chat |
| **Ficha da oferta = verdade** | Tudo que divergir da ficha da campanha no Alliance é reportado como **erro, junto com a correção** |
| **Dados de cliente** | Nunca no repo: nome, telefone, e-mail. Listas de cliente vão para o scratchpad |
| **Registro** | Tudo vai para o `DIARIO.md` (uma linha por ação: data · o quê · resultado). O `STATUS.md` ganha um bloco "📍 Onde estamos (DD/MM)" por dia |
| **Commit** | Só com o OK do Pedro. A rotina diária pode commitar. Nunca pôr o identificador do modelo em commit, PR ou código |

---

## 2. Rotinas que rodaram em novembro (recriar no chat novo)

| Rotina | Quando | O que faz |
|---|---|---|
| **Bom dia** | Todo dia, 9h BRT | (1) lê PLANO, STATUS e DIARIO; (2) fecha o dia anterior no DIARIO; (3) monta o plano do dia: prazos de hoje e dos próximos 2 dias, com hora, mais quem cobrar e os rituais; (4) faz commit e tenta o push (se der 403, avisa em uma linha); (5) manda o resumo curto e pergunta por qual tarefa começar |
| **Checagem de brinde** | De hora em hora, só durante a campanha com brinde | Busca pedidos pagos, não enviados, sem a tag `brinde-auto` e acima do valor mínimo. Inclui o brinde que faltar por orderEdit (notifyCustomer false), confere que o total não mudou e só então salva e põe a tag. **Nunca remove nada.** Se nada faltar, responde só "Nenhum pedido sem brinde" |
| **Teste de carrinho** | 0h10 do dia em que a campanha entra | No site publicado (sem prévia), monta um carrinho acima e outro abaixo do mínimo do brinde. Confere: o % de cada produto bate com o checkout, o frete, o brinde entra e sai, o cupom de influenciadora soma. **Não finaliza a compra** |
| **Lembretes de virada** | Ex.: 01/12 | Pedir o OK e reverter as regras do mês |

**Rituais:** Daily às 9h20. Reunião de CRO/Site às terças, 13h.

---

## 3. Ferramentas e onde está cada coisa

| Ferramenta | Uso |
|---|---|
| **Alliance OS** | Tarefas (`buscar_tarefas`, filtros `marca: Botanika` e `responsavel: Pedro Lage`), **ficha da oferta** (`obter_ficha_oferta` com o `campanha_id`), campanhas (`listar_campanhas` com `marca` e `mes: 2026-12`). Resultados grandes passam do limite: filtre com `responsavel` e `status` |
| **Shopify (GraphQL Admin)** | Pedidos, descontos, cupons, variantes, temas. Loja `p01bpt-x2.myshopify.com` (botanikabrasil.com.br) |
| **Shopify `theme_bash` / `theme_screenshot` / `theme_commit`** | Editar temas **não publicados**. O tema que está no ar (MAIN) não pode ser editado por aqui |
| **Shopify Analytics (ShopifyQL)** | Vendas: `FROM sales SHOW total_sales, orders TIMESERIES day`. Funil: `FROM sessions SHOW sessions, sessions_with_cart_additions, sessions_that_reached_checkout, sessions_that_completed_checkout, conversion_rate`. Origem: `GROUP BY referrer_source` |
| **Playwright** | Testar carrinho no ar ou na prévia: `/cart/add.js` (repetir se der 429) e `/discount/CUPOM` |
| **Supreme Theme Scheduler** | Agenda a troca de tema (app da Shopify). **Só o Pedro opera.** Confirme sempre por print com ele |
| **ActiveCampaign / SendFlow** | Só leitura (automações, campanhas, grupo VIP `sndflw.com/i/botanika-vip`) |
| **Google Drive** | Brutos de vídeo e assets (`search_files`) |
| **Scheduled tasks** (`create_trigger`, `send_later`) | Rotinas e lembretes, presos à sessão em que foram criados |

### IDs úteis (confira antes de usar, podem mudar)
- **Cranberry · Brinde (R$ 0):** variante `68122684424424`.
- **Coenzima Q10 · Brinde (R$ 0):** `68122684457192`.
- **Acetilcisteína Xarope · Brinde (R$ 0):** `68246828318952`.
- Os produtos "· Brinde" são **UNLISTED** e **não controlam estoque**. A baixa do estoque real é manual, na expedição.
- **Tema pós-campanha de dezembro:** "5 · OFICIAL c/ avaliações · a partir de 01/12 00h" (`168106000616`).
- Para criar o tema de cada campanha, **duplique o último tema** e ajuste.

---

## 4. Padrões de execução que funcionaram

### 4.1 Tema de campanha
1. Duplicar o tema da campanha anterior. O nome segue o padrão `N · CAMPANHA · início → fim`.
2. O snippet `snippets/bk-1111.liquid` concentra a campanha:
   - os horários (`onze_early`, `onze_open`, `onze_last`, `onze_end`, em epoch UTC; BRT = UTC−3);
   - a tarja, o banner da home e o aviso nas páginas de produto, com "termina em" e "últimas horas";
   - o brinde automático no carrinho (`GIFT`, `MIN` em centavos);
   - a limpeza dos brindes das campanhas anteriores (`_brinde`);
   - a tela de site fechado (`closed()`).
3. Frete no carrinho: `snippets/botanika-freeship-weekend.liquid`.
4. Textos da home: `templates/index.json` (tem um comentário no topo; use `jq --jsonc` e preserve o cabeçalho).
5. **Antes de salvar:** conferir cada texto contra a ficha. Em novembro apareceu "Frete grátis acima de R$349" num bloco da home, enquanto a ficha dizia "sem mínimo".
6. Prévia com print do celular (`theme_screenshot`, viewport mobile), mandar ao Pedro, salvar com `theme_commit` só depois do OK, e então conferir de novo.
7. Prévia ao vivo: `https://p01bpt-x2.myshopify.com/?preview_theme_id=<ID>`.

### 4.2 Oferta na Shopify
- Uma regra de desconto automática por faixa de %, agendada (`startsAt`/`endsAt` em UTC), mais frete grátis automático.
- Exemplos de novembro: "Botanika Friday · 12% OFF (curva A)" … "30% OFF (curva D)" e "· Frete grátis sem mínimo".
- **Cupons de influenciadoras (2% durante campanha):** além de baixar o %, confira o **`combinesWith`** contra a **classe** do desconto da campanha (ver lição 5.1).
- **Antes de cada entrada, conferir:**
  - os descontos agendados (`discountNodes`, query `method:automatic AND (status:active OR status:scheduled)`);
  - os cupons ativos (`method:code AND status:active`);
  - se existe algum cupom fora da regra do mês.

### 4.3 Brinde
- Primeiro o tema põe o brinde no carrinho.
- Depois a checagem de hora em hora corrige os pedidos que escaparam: cliente que comprou como convidado, recorrente que devia receber 2, etc.
- Correção por `orderEditBegin` → `orderEditAddVariant` (allowDuplicates) → conferir o total → `orderEditCommit` (notifyCustomer false, staffNote) → `tagsAdd brinde-auto`.

### 4.4 Relatórios e pauta de CRO
- O funil do dia (sessões, carrinho, checkout, compra), a origem do tráfego e o ticket médio saem do ShopifyQL.
- A pauta da terça fica num `.md` com: onde estamos, funil, origens, hipóteses, ações com dono e prazo, e "para decidir hoje".
- Modelo: `novembro-pedro/pauta-cro-24-11.md`.

---

## 5. Lições de novembro (erros que não podem repetir)

1. **Classe do desconto e `combinesWith`.**
   - Na Week o desconto era de **pedido** e o cupom de 2% acumulava.
   - Na Friday e na Cyber os descontos são de **produto**, e 54 cupons de influenciadoras estavam com `productDiscounts: false`. Na prática, **não acumulariam**.
   - Corrigido em 26/11 (lista em `novembro-pedro/cupons-combina-produto-26-11.txt`).
   - **Regra:** sempre testar um cupom de influenciadora no carrinho com o desconto da campanha.
2. **Filtro de data na busca de pedidos.** `created_at:>=...` voltou vazio, sem erro, por horas e escondeu pedidos sem brinde. Use a lista ordenada por `CREATED_AT` sem filtro de data e confira os números de pedido em sequência.
3. **Pedido "faltando" na sequência.** Normalmente é `EXPIRED` (Pix não pago). Confira antes de ignorar.
4. **Campos que deixaram de funcionar no GraphQL:**
   - `codeDiscountNodes` → `discountNodes`;
   - `productByHandle` → `productByIdentifier`;
   - `Customer.phone/email` → `defaultPhoneNumber/defaultEmailAddress`.
5. **`theme_bash`:**
   - às vezes dá timeout ou "upstream_error": releia o arquivo antes de repetir;
   - tem limite de uso: espere 60 s;
   - prefira scripts pequenos.
6. **Brinde que sobra no carrinho** de uma campanha anterior: o tema novo precisa limpar os brindes antigos (Cranberry, Q10). Ainda assim apareceram casos (#8443, #8689); o Pedro decidiu manter nos pedidos.
7. **Decisões novas chegam pelo Alliance.** Ler a descrição completa das tarefas do Pedro todo dia. Exemplo: em 24/11 o "site não fecha no domingo 29/11" apareceu só na descrição da tarefa.
8. **Datas e agendamentos:** confirmar sempre com print do Supreme. Em novembro houve um engano de data (29/11 × 28/11) corrigido a tempo.
9. **Commit bloqueado:** o modo de permissão da sessão de novembro bloqueou `git commit`. No chat novo, alinhar logo no início com o Pedro (modo "perguntar" ou regra para `git commit`).

---

## 6. Dezembro: o que já está no Alliance para o Pedro (lido em 26/11)

| Prazo | Tarefa |
|---|---|
| **sex 27/11 18h** | DEZEMBRO · DIA D: configurar as regras do mês na Shopify (cupons de influenciadoras 5%, roleta e BOTANIKA ativos a partir de 01/12 0h). *Fica com o chat de novembro (ver seção 7)* |
| ter 01/12 18h | DIA D: cobrar do Gabriel a lista de descontos por produto e repassar ao Ítalo, à Sarah e ao Otávio |
| sex 04/12 12h | Editar os 10 vídeos do 1º lote do mês (gravados pela Mafe em qui 03/12) |
| sex 04/12 12h | Criar os 10 estáticos universais do 1º lote |
| sex 04/12 (06/12 cai num domingo) | ROTINA: nota fiscal da Botanika para a Vanessa (financeiro) |
| ter 08/12 18h | DIA D: 10 estáticos de venda e 10 vídeos de venda (mãe: DIA D · CRIATIVOS) |
| qua 09/12 18h | DIA D: tema completo, oferta e frete, entrega dos brindes |
| sex 11/12 12h | 2º lote: 10 vídeos e 10 estáticos universais |
| sex 11/12 18h | SEMANA NATALINA: tema e oferta/frete |
| seg 14/12 12h | DIA D · SITE E SHOPIFY (mãe) |
| sex 18/12 12h | 3º lote: 10 vídeos e 10 estáticos universais |
| sex 18/12 18h | SEMANA NATALINA · CRIATIVOS (mãe) |
| ter 22/12 12h | SEMANA NATALINA · SITE E SHOPIFY (mãe) |

### Oferta do Dia D (está nas tarefas; confirmar na ficha)
- **Até 15% OFF**, com o % de cada produto definido pelo Gabriel.
- **Frete grátis sem mínimo.**
- **1 Super Vitamina C** de brinde acima de **R$ 550**, um por pedido, **só para os 100 primeiros pedidos**.
- Abre **sáb 12/12 0h**. A última chance começa **dom 13/12 às 20h** e a oferta termina às **23h59**.
- Não tem cashback nem sorteio. O manual da suplementação não é vendido nem dado de brinde.
- Durante a campanha, só o cupom de influenciadora acumula, a **2%**. BOTANIKA, recompra e roleta **não** acumulam.
- Meta: **R$ 200,1 mil**.
- **Novidade:** o brinde precisa parar no **100º pedido**. Isso é lógica nova; o tema de novembro não faz.

### Regras de dezembro fora das campanhas
- Cupons de influenciadoras a 5%, roleta e cupom BOTANIKA ativos.
- Vale a regra de acúmulo de 16/10: BOTANIKA e cupom de influenciadora não somam entre si.

### Criativos de dezembro
- São **universais**: falam da Botanika e de cuidar da saúde no fim de ano, **sem data, % ou nome de campanha**.
- Nada de promessa de cura, tratamento ou resultado garantido.
- A oferta entra só na copy do anúncio.
- Vídeos em 9:16, com produto e texto no meio da tela.
- Fluxo: Ítalo (roteiro) → Mafe (gravação) → Pedro (edição/estáticos) → Otávio (sobe).
- Para vídeo, use as skills `cp-*` do repo (ver `CLAUDE.md`).

---

## 7. Passagem de bastão (o que fica com cada chat)

| Item | Quem cuida |
|---|---|
| Friday (27–28/11), Cyber (30/11), checagens e testes de carrinho de novembro | **Chat de novembro** |
| Regras de dezembro na Shopify (prazo sex 27/11 18h) e a virada em **01/12 às 0h05** (cupons de influenciadoras de volta a 5% + regra de 16/10, 16 cupons e 22 descontos permanentes reativados, roleta e BOTANIKA) | **Chat de novembro**, com o OK do Pedro. **Decisão do Pedro (26/11):** o chat de novembro fica aberto até 01/12 e faz a virada. O chat novo **não mexe** em cupons, descontos nem temas de novembro |
| Qualquer imprevisto de novembro (até 30/11) | **Chat de novembro** |
| Adiantar as tarefas de dezembro (criativos, temas e ofertas do Dia D e da Semana Natalina, cobrança ao Gabriel) | **Chat novo**, desde já. Na Shopify, só mexer em temas **novos** e não publicados e em descontos com início em dezembro. Nada que altere o que está no ar em novembro |
| Decisão pendente: RECUPERA5 (5%) e "Pesquisa ICP · 10%" estão ativos, contra a regra de novembro | Chat de novembro (aguardando o Pedro) |
| Rotina "Bom dia" das 9h e todas as tarefas de dezembro | **Chat novo**, a partir de 01/12: criar a rotina e lembretes próprios. O chat de novembro desativa a rotina dele |
| NF de novembro (até 04/12) | Chat novo |

### Arquivos de referência no repo
- `novembro-pedro/PLANO.md`, `STATUS.md`, `DIARIO.md`, `TAREFAS.md`, `FICHAS.md`: o mês inteiro.
- `novembro-pedro/pauta-cro-24-11.md`: modelo de pauta de CRO.
- `novembro-pedro/entregas/`: runbooks (`esquenta-1111-runbook-0111.md`), planos de Shopify, estáticos, temas.
- `novembro-pedro/cupons-combina-produto-26-11.txt`: os cupons ajustados em 26/11.
