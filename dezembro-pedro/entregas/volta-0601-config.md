# [VOLTA 06-10/01] · configuração dos 4 descontos automáticos (salva em 17/12 antes de apagar)

Apagados em 17/12 com OK do Pedro para não estourar o limite de 25 automáticos em 22/12 (kits + Relâmpago). Recriar igual.

Comum aos 4: DiscountAutomaticBasic · classe ORDER · todos os itens (allItems) · só compra avulsa (appliesOnSubscription false) ·
startsAt 2027-01-06T03:00:00Z (06/01 00h) · endsAt 2027-01-11T02:59:59Z (10/01 23h59:59) ·
combinesWith: orderDiscounts false, productDiscounts false, shippingDiscounts true.

| Título | % | Subtotal mínimo | id antigo |
|---|---|---|---|
| [VOLTA 06-10/01] Progressivo 5% a partir de R$ 150 | 0.05 | 150.00 | 1607899087080 |
| [VOLTA 06-10/01] Progressivo 10% a partir de R$ 250 | 0.10 | 250.00 | 1607899119848 |
| [VOLTA 06-10/01] Progressivo 15% a partir de R$ 350 | 0.15 | 350.00 | 1607899152616 |
| [VOLTA 06-10/01] Progressivo 20% a partir de R$ 450 | 0.20 | 450.00 | 1607899185384 |

Mutation para recriar (uma por faixa):
discountAutomaticBasicCreate(automaticBasicDiscount:{title, startsAt, endsAt,
  minimumRequirement:{subtotal:{greaterThanOrEqualToSubtotal:"150.00"}},
  customerGets:{value:{percentage:0.05}, items:{all:true}, appliesOnOneTimePurchase:true, appliesOnSubscription:false},
  combinesWith:{orderDiscounts:false, productDiscounts:false, shippingDiscounts:true}})
