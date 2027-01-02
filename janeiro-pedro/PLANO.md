# PLANO · Pedro Lage · Botanika · janeiro 2027

> Montado em 02/01/2027 a partir do Alliance OS (marca Botanika, responsável "Pedro Lage") e do `BRIEFING.md`.
> Ritmo: uma tarefa por vez, pelo que vence primeiro. **Ler/conferir → prévia → OK do Pedro → executar → conferir de novo → registrar.** Nada é executado sem o OK.
> Código = final do ID da tarefa no Alliance. "Mãe" fecha quando as subtarefas fecham.

## 1. Números
| Grupo | Qtde |
|---|---|
| Abertas com prazo em janeiro | 31 (10 são mães) |
| Dessas, já vencida | 1 (57584, 01/01) |
| Atrasadas de dezembro | 8 |
| Já feita, com prazo em janeiro | 1 (89856, pedir os vídeos dos stories) |
| Prazo em fevereiro | 11 |

## 2. Decisões que travam o começo
| # | Ponto | O que está escrito hoje | Quem | Prazo |
|---|---|---|---|---|
| 1 | **Data do Dia D** | Tarefas e planejamento: só 11/01. Campanha cadastrada: 11 a 16/01. Ficha salva (v1): venda em 15–16/01 | Vitor (ed14e) | 04/01 12h |
| 2 | **Oferta do Dia D** | Tarefas e planejamento: 8% no Pix, frete grátis e 1 Coenzima Q10 acima de R$ 600. Ficha v1: 8/12/15% por quantidade, **sem** frete grátis, Vitamina C acima de R$ 550 para 100 pedidos. A ficha não está aprovada para execução | Vitor | 04/01 12h |
| 3 | Fim da oferta, limite de Coenzima Q10 e verba | Em aberto na tarefa ed14e. Verba prevista no planejamento: R$ 19,8 mil | Vitor (ed14e) | 04/01 12h |
| 4 | **Cupom de influenciadora na campanha** | Cai para 2% (como em dezembro) ou fica em 5% e soma mais 2%? E a roleta e a primeira compra no Dia D? | Vitor (55bd5) | 04/01 12h |
| 5 | **Frete do Dia D não é novidade** | O perpétuo já dá frete grátis a partir de R$ 349. "Frete grátis acima de R$ 600" não acrescenta nada à cliente | Vitor | antes dos estáticos |
| 6 | Kits durante o Dia D | Não está escrito se os 22 kits (3 potes 5% / 5 potes 10%) ficam ligados e somam com os 8% do Pix | Vitor | antes de 08/01 |
| 7 | Meta do Dia D | Campanha: R$ 66.093. Planejamento e tarefa: R$ 122.130 | Vitor | — |
| 8 | Ritual (18–24/01) e Fecha Mês (25/01) | Estão cadastradas, sem nenhuma tarefa, e não aparecem no planejamento do mês, que fecha 100% com perpétuo 77% + Dia D 23% | Vitor | até 08/01 |
| 9 | [VOLTA 06–10/01] | Apagada em 17/12. Recriar exige 4 automáticos e só há 1 vaga (24 de 25). Não há tarefa dela em janeiro | Pedro / Vitor | até 05/01 |

**Atualização 02/01 (planejamento em PDF e mensagem do grupo, enviados pelo Pedro):** resolvidos os pontos 1, 2, 7 e 8 (Dia D só em 11/01, oferta do planejamento, meta do planejamento, nenhuma outra campanha no mês) e a VOLTA (9) fica fora. Seguem abertos: soma do cupom de influenciadora, da roleta e da 1ª compra (4), kits (6), limite do brinde e hora do fim (3). Estáticos (133dc) e tema (5c11f) podem começar com OK do Pedro; a configuração na Shopify (471a0, e4c79) espera as respostas. A ficha v1 continua com a oferta antiga: o Vitor precisa atualizar e aprovar.

**Regra usada:** "ficha = verdade". Como a ficha contradiz as tarefas, nada do Dia D começa antes da resposta do Vitor. Correção proposta: o Vitor atualizar e aprovar a ficha com a oferta do planejamento.

## 3. Ordem de execução
| # | Prazo | Tarefa | Código | Depende de | Situação |
|---|---|---|---|---|---|
| 1 | 01/01 18h ⚠️ | Recesso · site e marketplaces (mãe) | 57584 | f5565 | vencida |
| 2 | 04/01 18h | Conferir a oferta e o frete do perpétuo na loja | dcfe5 | — | pode começar; conferido em 02/01 pelo chat de dezembro, falta repetir no dia |
| 3 | 04/01 18h | Conferir cupons e roleta na loja | e9a5f | 55bd5 (só para a regra das campanhas) | pode começar |
| 4 | 06/01 18h | Nota fiscal da Botanika → Vanessa | 79500 | — | só o Pedro emite |
| 5 | 06/01 18h | Dia D · estáticos de venda (referência: 10) | 133dc | **ed14e** + quantidade do Otávio | travada |
| 6 | 07/01 12h | Dia D · criativos (mãe) | 75dca | 133dc + aprovação do Otávio | — |
| 7 | 07/01 18h | Quiz: perguntas e cupom | 7041a | valor do cupom aprovado pelo Vitor | abre em 04/01 |
| 8 | 08/01 18h | Dia D · tema completo (última chance às 20h) | 5c11f | **ed14e** | travada |
| 9 | 08/01 18h | Dia D · oferta, cupons e frete | 471a0 | **ed14e** e 55bd5 | travada |
| 10 | 08/01 18h | Dia D · brinde Coenzima Q10 | e4c79 | **ed14e** e estoque (59b17, Vitor, 06/01) | travada |
| 11 | 08/01 18h | 1º lote de 37 criativos | f1242 | vídeos das UGCs e do Dr. William; cronograma do Otávio (d9640, 04/01) | em risco |
| 12 | 08/01 18h | Versão com contador, CEP e frete grátis | a90da | horário de corte da logística | sem o dado |
| 13 | 08/01 18h | Prazo real de entrega acima do botão (mãe) | fc555 | a90da | — |
| 14 | 12/01 12h | Dia D · reverter ao perpétuo | abda6 | fim da oferta | supõe Dia D só em 11/01 |
| 15 | 12/01 12h | Dia D · site e Shopify (mãe) | 74b79 | 5c11f, 471a0, e4c79, abda6 | — |
| 16 | 13/01 18h | Dia D · pós-campanha (mãe) | bba99 | abda6, Lissia e Vitor | — |
| 17 | 15/01 18h | Pop-up do quiz e A/B na home | 1230b | fluxo da Sarah | — |
| 18 | 15/01 18h | Quiz de duas perguntas (mãe) | 16a4a | 7041a, 1230b | — |
| 19 | 15/01 18h | 2º lote de 37 criativos (acumulado 74) | 15cd0 | vídeos | — |
| 20 | 22/01 18h | Informações de compra: Hair | 3d05c | janela sem campanha | abre em 11/01 |
| 21 | 22/01 18h | Informações de compra: Tri[Mg] | c0a35 | idem | abre em 11/01 |
| 22 | 22/01 18h | Informações de compra: TetraVit D | 53e8c | idem | abre em 11/01 |
| 23 | 22/01 18h | Informações de compra: Super Ômega 3 | a1356 | idem | abre em 11/01 |
| 24 | 22/01 18h | Informações de compra perto do preço (mãe) | 1f7e7 | as 4 acima | — |
| 25 | 22/01 18h | 3º lote de 37 criativos (acumulado 111) | ca53c | vídeos | — |
| 26 | 29/01 18h | Editar os vídeos dos círculos de stories | a3572 | gravação (Vitor, provisório) | — |
| 27 | 29/01 18h | Faixa VIP no site e A/B | 7ed26 | link rastreado da Sarah | abre em 18/01 |
| 28 | 29/01 18h | Receber como VIP quem vem do grupo (mãe) | 6b396 | 7ed26 + benefício aprovado pelo Vitor | — |
| 29 | 29/01 18h | 4º lote, 39 peças (fecha 150) | e9e5c | vídeos | — |
| 30 | 29/01 18h | Criativos de janeiro (mãe) | 22870 | os 4 lotes | — |
| 31 | 31/01 23h59 | Ações do mês (mãe) | e54ee | e9a5f, 55bd5, 95867 | — |

## 4. Atrasadas de dezembro
| Prazo | Tarefa | Código | O que falta |
|---|---|---|---|
| 18/12 | Rotina · vídeos das UGCs fixas | dd56a | Nenhum vídeo chegou em dezembro. Em janeiro entra também a Brenda (10 por mês) |
| 21/12 | Editar os vídeos do protocolo | 1e327 | Brutos do Dr. William |
| 22/12 | LP com os vídeos do Dr. William | 4bfff | Vídeos editados e pedido de teste (a LP já está no ar) |
| 22/12 | Editar os vídeos dos kits | aa7db | Gravação da Mafe |
| 22/12 | Otimizações · criativos (mãe) | 69894 | 1e327 e aa7db |
| 23/12 | LP do protocolo (mãe) | 4666f | 4bfff |
| 23/12 | Recesso: conferir a loja e plano de erro | f5565 | Nomes, pedido de teste e Mercado Livre com o Vitor. O recesso já passou: decidir se fecha com registro ou se ainda faz |
| 28/12 | Teste A/B da vez | 7db2f | Não foi feito; é a rotina de toda segunda |

## 5. Rotinas
| Rotina | Próxima data | Observação |
|---|---|---|
| Conferência da manhã | 04/01 | Loja certa (Botanika), tema, descontos, cupons, brinde, pedidos, Drive, Alliance |
| Teste A/B (segunda) | 04/01 | Nunca roda em campanha. Janela até 10/01; em 11/01 pausa |
| Vídeos das UGCs (quinta e sexta) | 07 e 08/01 | Se faltar vídeo na quinta, avisar o Vitor no mesmo dia |
| 15 estáticos do perpétuo (sexta) | 08/01 | Contam no lote de 37. Não encontrei tarefa aberta dessa rotina em janeiro |
| Cupons novos do Creator Club | semanal | Conferir % e acúmulo |

## 6. Fevereiro (só para não esquecer)
| Prazo | Tarefas |
|---|---|
| 05/02 | Círculos de stories: mãe bb58d, Hair 6029f, Tri cda52, TetraVit f9c1c, Ômega 03306 |
| 19/02 | Página enxuta: mãe 434ee, Hair d27bb, Tri 0db56, TetraVit 3041d, Ômega 43c72 |
| 26/02 | Validar o texto de cada ingrediente (16bee) |

## 7. Cuidados técnicos já conhecidos
- **Limite de 25 automáticos:** 24 em uso. Cada desconto automático do Dia D conta, mesmo agendado.
- **8% no Pix:** antes de configurar, conferir como o Pix é cobrado na loja e se o desconto pode valer só para essa forma de pagamento.
- **Descontos da campanha agendados com antecedência** na Shopify, sem depender de tarefa às 00h (lições 1 e 2).
- **Manhã seguinte à saída:** conferir a loja por query antes de qualquer outra coisa.
- **TRIO8 e KIT8** (8%) estão sem data de fim desde 29/12: confirmar se é para ficar.
