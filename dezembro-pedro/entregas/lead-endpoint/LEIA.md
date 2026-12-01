# Captura da roleta e do quiz → ActiveCampaign (01/12)

## Achado (leitura do tema 5b e do ActiveCampaign)
- Roleta e quiz mandam `{email, telefone, origem, ...}` para `https://botanika-desing.pages.dev/api/lead` (Cloudflare Pages Function `functions/api/lead.js`).
- A função no repo (branch `lp`) **só grava o e-mail** e aplica a tag `lp_popup_lead` (lista 7). Ela **ignora o telefone e a origem**.
- No AC: a tag `roleta-lead` (criada em 21/10 para a automação da Sarah) tem **0 contatos**. Os leads de hoje com `lp_popup_lead` chegam **sem telefone**.
- Resultado: a automação "preencheu a roleta e não comprou em 15 min" e a trilha de WhatsApp do quiz **não têm gatilho nem telefone**.

## Correção proposta (`lead.js` nesta pasta)
- grava o telefone quando vier preenchido (não apaga o que já existe);
- `origem: 'roleta'` → tag `roleta-lead`;
- `origem: 'quiz'` → tags `quiz-lead` + `quiz_<objetivo>`;
- mantém `lp_popup_lead` e a lista 7 (nada muda para as LPs).

## Para publicar (precisa do OK do Pedro)
Copiar para `functions/api/lead.js` no branch que o Cloudflare Pages publica (provavelmente `lp`) e conferir o deploy. Depois: teste com e-mail de teste na roleta e no quiz e conferir as tags no AC.
