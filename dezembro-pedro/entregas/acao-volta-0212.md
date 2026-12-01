# Ação de volta · Ex-fiéis e Em risco (02 a 06/12)

Tarefa de origem: GROWTH · AUTOMAÇÕES — Programar a ação de volta para Ex-fiéis e Em risco (Sarah, 01/12 18h). O Pedro entrega os cupons.
Formato: o mesmo da reativação de 17/10 (código por público, preso ao segmento, 1 uso por cliente, só soma com frete, grupo de controle).

## Preparado em 01/12 (OK do Pedro: "deixar tudo pronto com os cupons desligados")
| Item | Ex-fiéis | Em risco |
|---|---|---|
| Base | RFM da Shopify `PREVIOUSLY_LOYAL` em 01/12: 64 clientes | RFM `AT_RISK` em 01/12: 457 clientes |
| Etiqueta | `volta-dez-exfieis` | `volta-dez-emrisco` |
| Grupo de controle (1 a cada 10) | 6 · etiqueta `volta-dez-controle` | 45 · `volta-dez-controle` |
| Segmento de elegibilidade | [VOLTA 02-06/12] Ex-fiéis (todos) | [VOLTA 02-06/12] Em risco (todos) |
| Segmento para a Sarah disparar | [VOLTA 02-06/12] Ex-fiéis · ENVIAR (sem controle) | [VOLTA 02-06/12] Em risco · ENVIAR (sem controle) |
| Cupom | **SENTIMOSFALTA** | **DEVOLTA** |
| Estado | **DESLIGADO** (datas provisórias 31/12; 15% provisório) | **DESLIGADO** (idem) |
| Regras | 1 uso por cliente · todo o site · soma só com frete (não soma com kit, BOTANIKA nem influenciadora) | idem |

Segmento extra: [VOLTA 02-06/12] Grupo de controle (NÃO ENVIAR).

## Para ligar (falta o Vitor)
1. % de cada público (teto 20%).
2. Mudar o % e as datas para 02/12 00h → 06/12 23h59 (BRT) e tirar "DESLIGADO" do título.
3. Avisar a Sarah: códigos + segmentos ENVIAR. Para os Ex-fiéis, a Lissia faz o WhatsApp 1:1.

⚠️ Se a ação não acontecer, apagar ou mudar as datas dos 2 cupons antes de 31/12 (as datas provisórias ligariam os cupons em 31/12).
