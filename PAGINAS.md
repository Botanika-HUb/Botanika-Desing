# PÁGINAS — mapa das landing pages Botanika

> **Leia este arquivo primeiro** ao editar qualquer LP. Cada produto é uma **pasta isolada** — mexer numa nunca afeta a outra. Confirme com o usuário qual pasta vai editar antes de começar.

## Convenção
- **Repositório:** `botanikahub/botanika-desing`
- **Uma pasta por produto:** `landing-<slug>/index.html` (arquivo único, HTML autocontido).
- **Branch de publicação:** `lp` (todas as páginas ficam nela). O link muda só pela pasta.
- **Link fixo de cada página:** `https://raw.githack.com/BotanikaHub/Botanika-Desing/lp/landing-<slug>/index.html`
- **Preview instantâneo (sem cache):** troque `lp` pelo SHA do commit → `.../<sha>/landing-<slug>/index.html`
- **Guia de construção/design:** `botanika-lp-superprompt.md` (design system, interações, regras).
- **Checkout Shopify:** `https://botanikabrasil.com.br/cart/<VARIANT_ID>:<QTD>` (kit 1 nos botões soltos; a oferta muda por kit).
- Ao terminar uma edição: validar (`node --check` nos scripts), commit, e push para a branch `lp`.

## Páginas

### 1. Super Ômega 3 + CoQ10
- **Pasta:** `landing-omega/`
- **Link:** https://raw.githack.com/BotanikaHub/Botanika-Desing/lp/landing-omega/index.html
- **Shopify:** produto `super-omega-3-coq10` · **VARIANT_ID `48115368034536`**
- **Preço:** 3x de R$ 58,23 · ou R$ 174,70 à vista · kits 2 (5% OFF) e 3 (10% OFF)
- **Identidade:** oceano profundo azul-marinho + dourado · fundo WebGL (ondas + koi + cápsulas) · Playfair Display
- **Fotos de depoimento:** `landing-omega/proof/` (também usadas pelo Tri)
- **Status:** ✅ pronta

### 2. Tri[Mg] Complex — Magnésio 3 em 1
- **Pasta:** `landing-tri/`
- **Link:** https://raw.githack.com/BotanikaHub/Botanika-Desing/lp/landing-tri/index.html
- **Shopify:** produto `tri-mg-complex` · **VARIANT_ID `48115368558824`**
- **Preço:** 3x de R$ 31,60 · ou R$ 94,80 à vista · kits 2 (5% OFF) e 3 (10% OFF) — *confirmar preços de kit na loja*
- **Identidade:** meia-noite índigo + menta/violeta/champagne · fundo constelação mineral interativa (muda de cor por seção) · molécula "3 em 1" orbitando · Fraunces
- **Imagem do pote:** `landing-tri/bottle-tri.png` (transparente)
- **Status:** ✅ pronta

### 3. Hair Botanika — Cabelos, Unhas e Pele
- **Pasta:** `landing-hair/`
- **Link:** https://raw.githack.com/BotanikaHub/Botanika-Desing/lp/landing-hair/index.html
- **Shopify:** produto `hair-botanika` (confirmar handle) · **VARIANT_ID `HAIR_VARIANT_ID` (⚠️ placeholder — trocar pelo real)**
- **Preço:** *placeholder* 3x de R$ 32,33 · ou R$ 97,00 · kits 2 (5% OFF) e 3 (10% OFF + frete grátis) — *confirmar preços/variant na loja*
- **Produto:** 12 ativos (Biotina, Silício Orgânico, Zinco, Ferro, Cisteína, Metionina, Iodo, Vit A/E/B1/B2/B5) · 60 cápsulas · 38g · sem açúcar/glúten
- **Identidade:** "Seiva & Raiz" — verde-botânico profundo + rosé-champagne + dourado · fundo canvas "cascata de fios luminosos" (reage ao mouse) · Italiana + Outfit
- **Pote:** render SVG estilizado (trocar por PNG transparente quando disponível)
- **Status:** ✅ pronta (pendente: VARIANT_ID + preços reais da loja)

### 4. Protocolo Ciclo Fisiológico — Hair + Tri[Mg] (30/60/90 dias)
- **Pasta:** `landing-protocolo-ciclo/`
- **Link:** https://raw.githack.com/BotanikaHub/Botanika-Desing/lp/landing-protocolo-ciclo/index.html (quando publicar na `lp`)
- **Shopify:** 3 produtos tipo Kit · **VARIANT_IDs** 30 dias `68727960469736` · 60 dias `68727960666344` · 90 dias `68727960731880`
- **Preço:** 30 dias R$ 183,15 (de 203,50, -10%) · 60 dias R$ 253,56 (de 298,30, -15%, frete grátis) · 90 dias R$ 411,48 (de 501,80, -18%, frete grátis)
- **Identidade:** "Ciclo · Amanhecer" — areia quente + ameixa profunda + coral/sol · fundo canvas "anel do ciclo" (partículas que se completam com a rolagem e desviam do mouse, marcos 30/60/90) · DM Serif Display + Figtree
- **Funil:** anúncio do Dr. William → esta LP (não vai para a home). Vídeo do Dr. William: espaço reservado (gravação 16/12, edição até 21/12).
- **Status:** em construção (falta o vídeo e definir onde publicar)

<!-- PRÓXIMOS PRODUTOS (modelo — copiar ao criar):

- **Página da loja:** https://botanikabrasil.com.br/pages/protocolo-ciclo (Page 173753499880, modelo `page.protocolo-ciclo`, fora do menu). Arquivo fonte: `landing-protocolo-ciclo/shopify/page.protocolo-ciclo.liquid` (layout none + content_for_header, imagens no CDN do Shopify). Para atualizar, regere a partir do index.html e reenvie o template para os temas 8, 9 e 7.

### N. <Nome do produto>
- **Pasta:** `landing-<slug>/`
- **Link:** https://raw.githack.com/BotanikaHub/Botanika-Desing/lp/landing-<slug>/index.html
- **Shopify:** produto `<handle>` · **VARIANT_ID `<id>`**
- **Preço:** ...
- **Identidade:** <paleta / fundo / assinatura / fonte — DEVE ser própria, não clonar outra LP>
- **Status:** em construção
-->

## Como editar uma página específica (comando pra colar num chat novo)
> "Leia o `PAGINAS.md`, o `botanika-lp-superprompt.md` e a pasta `botanika-lp-kit/` no repo `botanikahub/botanika-desing`. Vou editar a LP do **[produto]**. Me confirma qual pasta/arquivo você vai mexer antes de começar."
