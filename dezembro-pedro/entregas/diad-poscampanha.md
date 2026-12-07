# Dia D 12/12 · pós-campanha (modelo)

Tarefa Alliance: "DEZEMBRO · DIA D · PÓS-CAMPANHA" (mcp-1795632324381-0-9cb1b), prazo 15/12 18h.
Preencher em 14/12, depois da volta ao perpétuo. Só números agregados: nenhum dado de cliente neste arquivo.

## Janela
- Campanha: 12/12 00h → 13/12 23h59 (Brasília) = `created_at:>=2026-12-12T03:00:00Z created_at:<=2026-12-14T02:59:59Z`
- Comparar com: os dois sábados/domingos anteriores (05–06/12) e o Dia D de agosto (07–08/08).

## 1. Resultado
| Métrica | Dia D 12–13/12 | 05–06/12 | Dia D ago | Variação |
|---|---|---|---|---|
| Pedidos pagos | | | | |
| Faturamento bruto (R$) | | | | |
| Descontos concedidos (R$) | | | | |
| Faturamento líquido (R$) | | | | |
| Ticket médio (R$) | | | | |
| Itens por pedido | | | | |
| Pedidos ≥ R$ 550 (ganharam brinde) | | — | — | |
| Brindes Vit C usados (de 100) | | — | — | |
| Pedidos com frete grátis | | | | |
| Pedidos com cupom de influenciadora (2%) | | | | |

## 2. Por faixa de desconto
| Faixa | Produtos | Unidades | Faturamento (R$) |
|---|---|---|---|
| 8% | | | |
| 10% (+ Kit Whey+Creatina+Taurato) | | | |
| 12% | | | |
| 15% | | | |

## 3. Top 5 produtos
| Produto | Unidades | Faturamento (R$) |
|---|---|---|
| | | |

## 4. Pagamento
| Meio | Pedidos | % |
|---|---|---|
| Mercado Pago Pix | | |
| Mercado Pago Cartões | | |

## 5. Checagem da operação
| Item | Esperado | Conferido |
|---|---|---|
| Tema 6 entrou 12/12 00h01 e o 5b voltou 14/12 00h01 (Supreme) | sim | |
| 4 faixas criadas 11/12 23h05 e encerradas 13/12 23h59 | sim | |
| Frete grátis sem mínimo só na janela | sim | |
| Influenciadoras 2% → 5% (12/12 00h05 → 14/12 00h05) | sim | |
| Kits 2/3 potes e cupons voltaram sem data de fim; ICP até 01/01 | sim | |
| Todo pedido ≥ R$ 550 saiu com o brinde (tag `_brinde`) | sim | |
| Estoque real de Vit C x brindes usados (estoque real era 76 em 01/12) | avisar logística | |

## 6. Aprendizados e próximos passos
- O que funcionou:
- O que não funcionou:
- Levar para a Natalina (16/12):

## Como puxar (Shopify, só leitura)
- Pedidos da janela: `orders(query: "created_at:>=2026-12-12T03:00:00Z created_at:<=2026-12-14T02:59:59Z financial_status:paid")` com `currentTotalPriceSet`, `totalDiscountsSet`, `discountCodes`, `paymentGatewayNames`, `lineItems { quantity title customAttributes }`.
- Brinde: contar line items do produto "Vitamina C · Brinde" (variante 68232738963688).
- Somar em script local e copiar só os totais para esta página.
