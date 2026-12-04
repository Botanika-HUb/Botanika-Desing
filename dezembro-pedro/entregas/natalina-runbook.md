# Semana Natalina · runbook Shopify

OK do Pedro em 04/12, com estas decisões:

- As faixas contam a soma do carrinho ("vamos testar isso").
- Os kits de 2/3 potes saem durante a Natalina.
- A campanha termina em 21/12 às 23h59.
- 1 e 2 potes dão 7% (ficha: 7% em 1 unidade).

## Oferta (16/12 00h → 21/12 23h59)

| Item | Regra |
|---|---|
| 1+ pote (soma do carrinho) | 7% |
| 3+ potes | 10% |
| 5+ potes | 12% |
| Frete grátis | acima de R$ 249 |
| Influenciadoras (62) | 2% (soma com a faixa) |
| Cupons perpétuos (BOTANIKA etc.) | fora do ar |
| Kits 2/3 potes (22) | fora do ar |
| Brinde | não tem |

As 3 faixas não combinam entre si (vale a melhor). Elas combinam com o frete e com o cupom de pedido.

## Cronograma (agendamentos nesta sessão)

| Quando | Agendamento | O que faz |
|---|---|---|
| 14/12 00h05 | Dia D · saída → antecipação | Influenciadoras voltam a 5%. Kits voltam até 15/12 23h. Cupons voltam até 16/12 00h. |
| 15/12 23h05 | Natalina · criar faixas e frete | Cria 3 faixas + frete R$ 249 (início 16/12 03:00Z, fim 22/12 02:59:59Z). Antes, confere o limite de 25 descontos. |
| 16/12 00h05 | Natalina · abertura e testes | Influenciadoras vão a 2%. Testes no carrinho. Confere o tema. |
| 22/12 00h05 | Natalina · saída | Kits e cupons voltam (sem fim), ICP vai até 01/01. Influenciadoras voltam a 5%. Testes. |

## Por que criar só em 15/12

O limite da Shopify é de 25 descontos automáticos, e os agendados contam nele.

| Descontos | Quantidade |
|---|---|
| Kits | 22 |
| Upsell | 1 |
| Natalina | 4 |
| **Total** | **27** |

Por isso as faixas só podem ser criadas depois que os kits expiram.

## Tema

O tema da Natalina é um tema novo, duplicado da base:

- **Paleta:** navy, vermelho e dourado.
- **Barra:** "Semana Natalina · até 12% OFF".
- **Cards de quantidade:** 1 pote 7%, 3 potes 10%, 5 potes 12%. Última chance às 20h de 21/12.
- **Frete:** R$ 249.
- **Banners:** feitos no Higgsfield, só com produto.

O Pedro agenda no Supreme: a Natalina entra em 16/12 00h, e o 5b volta em 22/12 00h.
