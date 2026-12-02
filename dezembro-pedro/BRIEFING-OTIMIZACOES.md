# BRIEFING · Chat de OTIMIZAÇÕES (site e CRO da Botanika) · dezembro 2026

> Feito em 02/12 pelo chat de campanhas do Pedro. Este chat novo cuida **só** das tarefas "OTIMIZAÇÕES" do Alliance OS (aprovadas pela gestão em 30/11). Campanhas (Dia D, Semana Natalina, Natal Relâmpago), cupons, regras do mês e rotina de criativos ficam no chat de campanhas.

## Regras fixas do Pedro (valem aqui também)
- **Não executar nada** (Shopify, tema, cupom, Alliance, envio) **sem o OK do Pedro**. Leitura e diagnóstico pode.
- **Só Botanika** (nunca VermeFree, Revita ou Shoty).
- Respostas curtas em português, com tabelas, uma tarefa por vez, começando pelo que vence primeiro.
- Tudo que divergir da tarefa/ficha é erro: avisar com a correção proposta.
- Registrar no `dezembro-pedro/DIARIO.md` (uma linha por ação) e fazer commit + push no fim do dia.
- Nenhum dado de cliente no repo. Nunca pedir token ou senha.
- Escrita no Alliance só com OK, em nome do Vitor. Nunca pôr identificador do modelo em commit, PR ou código.
- Cada entrega segue: **ler/conferir → prévia com print → OK → salvar → conferir de novo → registrar**.

## ⚠️ Coordenação com o chat de campanhas (para não pisar um no outro)
| Ponto | Regra |
|---|---|
| Calendário | **Nenhum teste roda durante campanha.** Dia D 12/12 00h → 13/12 23h59 · Semana Natalina 16/12 00h → 21/12 23h59 · Natal Relâmpago 24/12 00h → 25/12 23h59. Intervalos livres: **04–09/12**, 14–15/12, 22–23/12, 26/12 em diante |
| Tema no ar | **5 · OFICIAL c/ avaliações** (168106000616, MAIN). O chat **não edita o tema no ar**: trabalha numa cópia e o Pedro publica (ou agenda no Supreme Theme Scheduler, que só o Pedro opera) |
| Tema base | **5b · OFICIAL + quiz corrigido (01/12)** (169271263464), **ainda não publicado**. Tem: quiz corrigido, CNPJ no rodapé, código do Esquenta 11/11 desligado. **Os ajustes de otimização devem partir do 5b** (ou ser aplicados nele), senão o quiz/CNPJ se perdem |
| Temas de campanha | O chat de campanhas vai duplicar o 5b para o Dia D (até 09/12), a Natalina (até 11/12) e o Relâmpago (até 21/12). Combinar com o Pedro **qual versão do 5b** vira base antes de cada cópia, para as otimizações já entrarem nos temas de campanha |
| Seletor de quantidade | É o componente `qty2` (classes `.qty2__opt`, `.qty2__kit`, `is-active`). Hoje: **3 potes 10% (marcado) · 2 potes 5% · 1 pote**. Os descontos de kit são 22 automáticos na Shopify ("<Produto>: 2 potes com 5% OFF" / "3 potes com 10% OFF"). **Não mexer nos descontos** (são do chat de campanhas; saem no Dia D) — o teste de "meses" muda só o texto/rótulo |
| ⚠️ Divergência no teste 1 | A tarefa fala em "1, 3 ou 5 potes" → "1, 3 ou 5 meses", mas o seletor no ar é **1, 2 ou 3 potes** (o de 5 potes era do Esquenta 11/11). Confirmar com o Pedro: "1, 2 ou 3 meses" (mantendo os kits atuais) ou criar a opção de 5 (que exigiria desconto novo) |
| Limite de descontos automáticos | 24 de 25 em uso. **Não criar desconto automático** sem falar com o chat de campanhas |
| Escassez falsa (achada em 01/12) | "XX pessoas estão vendo este produto agora" (número aleatório) nas páginas de produto; "+1.800 clientes satisfeitos" (Hair, com 14 avaliações), "+680" (Vit C, 10 aval.), "+450" (Creatina, 3 aval.); "🔥 +1,3 mil vendidos no mês" e "1 mil vendidos no mês" nos cards do "Quem comprou também levou"; "apenas 30 unidades" do Hair (estoque real > 1.000). Mapear todos no tema antes de tirar |
| Wishlist / Comparar | Páginas `/pages/wishlist` e `/pages/compare` dão 404, mas não há link visível (tarefa de outubro removeu os botões) |
| Ferramentas | `theme_bash` tem limite de uso (esperar 60 s quando der "busy"); templates JSON têm cabeçalho `/* */` (preservar). O site bloqueia `curl` (403); testar com Playwright (iPhone 13) usando `?preview_theme_id=<id>`. Tema não publicado em prévia: conferir que nenhum código de campanha antiga liga sozinho |

## Como começar o chat novo (colar)
> "Leia o `CLAUDE.md`, o `dezembro-pedro/BRIEFING-OTIMIZACOES.md` e o `dezembro-pedro/DIARIO.md` no repo botanika-hub/botanika-desing (branch `claude/confident-carson-04uioi`). Este chat é só das OTIMIZAÇÕES do site da Botanika. Começa pela que vence primeiro e me mostra o diagnóstico antes de mexer em qualquer coisa."

## Tarefas do Alliance OS (texto completo, lido em 02/12)
### OTIMIZAÇÕES · SITE E SHOPIFY — Testar o seletor que mostra meses no lugar de potes
- Prazo: 2026-12-04 12:00 · Status: a fazer · Mãe: mcp-1796228480352-1-dadcc
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480354-4-cb0dd#tasks

Trocar, numa versão de teste, o seletor "1, 3 ou 5 potes" por "1, 3 ou 5 meses", do jeito que a Revita já faz, mantendo o preço e o desconto de cada opção.

Foi a forma aprovada da ideia 06 (calendário do pote): só a troca de potes por meses, sem o aviso no WhatsApp. É o teste 1 da fila porque é o mais rápido de montar: entra na sexta 04/12 ao meio-dia e roda até 09/12, antes de o site virar para o Dia D. A métrica é o ticket médio e a escolha de 3 e 5 meses, comparada com a faixa normal dos períodos sem campanha dos últimos três meses.

O objetivo é saber se falar em meses de cuidado faz a cliente levar mais.

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

### OTIMIZAÇÕES · SITE E SHOPIFY — Tirar a escassez falsa das páginas
- Prazo: 2026-12-04 18:00 · Status: a fazer · Mãe: mcp-1796228480352-1-dadcc
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480353-3-a4f18#tasks

Tirar de todas as páginas da Botanika o aviso "X pessoas estão vendo este produto" e qualquer contador de estoque que não seja real, como o "apenas 30 unidades" do Hair, que tem mais de 1.300 em estoque.

Isso foi decidido na aprovação e não é teste: o número é aleatório, a cliente percebe e ainda existe risco com o Procon. O que entra no lugar é a urgência de verdade (prazo e horário de corte), que é o teste 3 da fila e depende da logística.

O objetivo é nenhuma página da Botanika mostrar número inventado a partir de sexta 04/12.

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

### OTIMIZAÇÕES · SITE E SHOPIFY — Montar a fila de testes A/B dos produtos curva A
- Prazo: 2026-12-04 18:00 · Status: a fazer · Mãe: mcp-1796228480352-1-dadcc
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480353-2-0bc99#tasks

Montar a fila de testes A/B da Botanika, começando pelos produtos curva A (Hair e Tri[Mg]): a ordem dos testes, o que muda em cada um, a página, a métrica principal, o período de referência sem campanha e a faixa normal de variação. A fila vira o lugar onde se registra o resultado de cada teste.

As regras valem para todos os testes: sempre A/B contra a versão atual, uma coisa por teste e um teste por vez. O teste roda nos intervalos entre as campanhas (nunca durante Dia D, Semana temática ou Relâmpago) e não tem duração fixa: fica no ar enquanto durar o intervalo, e pode pausar durante a campanha e voltar no intervalo seguinte. Para saber se a melhora é real, antes de subir puxar a mesma métrica em períodos sem campanha dos últimos três meses, com a mesma duração e os mesmos dias da semana, e anotar a faixa normal de variação. O teste só é vitória se a melhora passar do que a métrica já variou nesses meses; se ficar dentro da faixa, está no padrão e a versão atual continua.

Intervalos de dezembro: 04 a 09/12 (antes do Dia D), 14 e 15/12, 22 e 23/12 e de 26/12 em diante. Os intervalos de um ou dois dias só servem para continuar um teste que já está no ar. A ordem proposta está na tabela; o Pedro pode trocar se tiver motivo, avisando o Vitor. Entra também no fim da fila, como sugestão trazida da Revita, o botão de comprar com uma consultora (Lissia).

O objetivo é a fila pronta na sexta 04/12, com o primeiro teste já subindo no mesmo dia.

| Teste | O que muda | Intervalo |
|---|---|---|
| 1 | Seletor em meses no lugar de potes | 04 a 09/12 |
| 2 | Página do produto no formato stories (VSL) | a partir de 26/12 |
| 3 | Prazo real de entrega e horário de corte acima do botão | próximo intervalo |
| 4 | Quiz de duas perguntas em pop-up na home | próximo intervalo |
| 5 | Círculos de stories ao lado da foto do produto | próximo intervalo |
| 6 | Página de produto enxuta | próximo intervalo |
| 7 | Fotos que explicam cada ingrediente | próximo intervalo |
| 8 | Seletor de quantidade que desbloqueia brindes | próximo intervalo |

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

### OTIMIZAÇÕES · SITE E SHOPIFY — Conferir o teste A/B da vez e subir o próximo
- Prazo: 2026-12-07 18:00 · Status: a fazer · Mãe: mcp-1796228480364-34-619da
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480365-35-ce782#tasks

Toda segunda, conferir o teste que está no ar contra a faixa normal do período de referência sem campanha: se a melhora já passou do que a métrica variou nos últimos meses, publicar a versão que venceu; se está dentro do padrão, manter a atual; se ainda não dá para dizer, seguir até o fim do intervalo. Registrar o resultado na fila e subir o próximo teste no intervalo livre. Se o próximo não tiver tarefa própria (as sugestões trazidas de outra marca), montar a variação aqui.

Teste nunca roda durante Dia D, Semana temática ou Relâmpago: nesses dias pausa e volta no intervalo seguinte. O objetivo é a loja melhorar sem parar, com decisão baseada em número.

Referência: otimizações por setor aprovadas pela gestão em 30/11.

### ROTINA · SITE E SHOPIFY
- Prazo: 2026-12-07 18:00 · Status: a fazer · Mãe: None
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480364-34-619da#tasks

Reúne as rotinas de site do Pedro na Botanika, para conferir num lugar só se cada uma saiu.

| Rotina | Quando |
|---|---|
| Conferir o teste A/B da vez e subir o próximo | toda segunda |

O objetivo é a loja da Botanika melhorar sem parar, com um teste A/B sempre andando nos intervalos entre as campanhas.

Referência: organização das rotinas em mães definida pelo Vitor em 26/11 e otimizações por setor aprovadas em 30/11.

### OTIMIZAÇÕES · SITE E SHOPIFY — Criar os kits por problema e os do protocolo
- Prazo: 2026-12-15 18:00 · Status: a fazer · Mãe: mcp-1796228480352-1-dadcc
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480357-12-023d1#tasks

Criar na Shopify o protocolo ciclo fisiológico (Hair + Tri[Mg]) em três durações, com 10% de desconto e frete grátis no de 30 dias, 15% no de 60 dias e 18% no de 90 dias, e os kits por problema que vão para a live de 17/12 (ex.: Energia, Imunidade e Sono).

A gestão pediu mais kits na Botanika: começar pelo protocolo e usar os pares que mais saem juntos (Tri[Mg] + TetraVit, Hair + Tri[Mg]) para montar os kits por problema. A composição e o desconto dos kits por problema vão ao Vitor antes de publicar. Confirmar com o Vitor se o frete grátis vale nas três durações do protocolo.

O prazo é terça 15/12 porque a live do Ítalo com o Dr. William, em 17/12, vende os kits, e a LP do protocolo sai em 22/12.

O objetivo é a Botanika ter kits prontos para vender na live e para o funil próprio do protocolo.

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

### OTIMIZAÇÕES · CRIATIVOS — Editar os anúncios do protocolo
- Prazo: 2026-12-21 18:00 · Status: a fazer · Mãe: mcp-1796228480357-14-69894
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480358-17-1e327#tasks

Editar os vídeos do Dr. William para os anúncios do protocolo ciclo fisiológico, nos formatos do cronograma do Otávio, e separar trechos para a LP.

Os vídeos vão para o Otávio e para a LP até segunda 21/12, porque a LP fica pronta na terça 22/12 e o funil sobe em 28/12.

O objetivo é o Otávio ter todos os anúncios editados na segunda.

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

### OTIMIZAÇÕES · CRIATIVOS
- Prazo: 2026-12-21 18:00 · Status: a fazer · Mãe: mcp-1796228480352-0-dada9
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480357-14-69894#tasks

Otimizações de criativos: os anúncios do protocolo ciclo fisiológico com o Dr. William. O encadeamento é o Otávio (cronograma e roteiros), o Vitor com o Gabriel (gravação) e o Pedro (edição). O objetivo é tudo editado até segunda 21/12. Quando as tarefas do setor fecharem, esta mãe fecha junto, e o Vitor confere na próxima reunião de KPI quem entregou.

Referência: planos de otimização de cada setor, aprovados pela gestão em 30/11.

### OTIMIZAÇÕES · SITE E SHOPIFY — Criar a LP do protocolo ciclo fisiológico
- Prazo: 2026-12-22 18:00 · Status: a fazer · Mãe: mcp-1796228480352-1-dadcc
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480357-13-4666f#tasks

Criar a landing page do protocolo ciclo fisiológico, para a mulher que está cansada, desanimada e sem energia: o problema, o protocolo com Hair e Tri[Mg], as três durações com o desconto de cada uma e os vídeos do Dr. William.

O protocolo tem funil próprio: o anúncio leva para esta LP, e não para a home. Os vídeos do Dr. William são gravados em 16/12 e editados até 21/12; até lá, deixar o espaço reservado. Nada de promessa de cura, tratamento ou resultado garantido.

O prazo é terça 22/12 porque o Otávio sobe o funil em 28/12, depois do Natal Relâmpago.

O objetivo é ter a LP pronta e testada para o funil entrar no ar em 28/12.

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

### OTIMIZAÇÕES · SITE E SHOPIFY — Criar a página de produto no formato stories
- Prazo: 2026-12-22 18:00 · Status: a fazer · Mãe: mcp-1796228480352-1-dadcc
- Link: https://alliance-os-sooty.vercel.app/?task=mcp-1796228480354-5-66ccb#tasks

Criar a versão da página do Hair que abre como um stories: vídeo vertical em tela cheia, com autoplay e sem som, nome, nota e preço por cima, e o botão "Comprar" fixo no rodapé. Rolando para baixo, a cliente chega aos detalhes. É a página para onde vai quem clica no anúncio de stories, como uma VSL.

É o teste 2 da fila e entra no intervalo que começa em 26/12, depois do Natal Relâmpago, contra a página atual, com metade do tráfego do anúncio do Hair, que o Otávio divide. A métrica principal é iniciar o carrinho. O vídeo é um UGC ou o próprio criativo que já roda; pedir ao Otávio o que mais vende. Nada de promessa de cura, tratamento ou resultado garantido no texto da página.

O objetivo é a versão stories pronta até terça 22/12, para o teste começar no primeiro dia livre depois do Natal.

Referência: plano de Site e CRO do Pedro da Botanika (Botanika-9-ideias-site.pdf, anexado nesta tarefa); aprovado pela gestão em 30/11.

