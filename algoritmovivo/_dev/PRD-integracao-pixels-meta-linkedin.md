# PRD — Integração Meta Pixel (Facebook/Instagram) + LinkedIn Insight Tag

> **Objetivo:** levar o mesmo funil de medição/conversão que hoje existe pro OpenAI Ads (pageview → clique wa.me / form → `lead_created`) para as plataformas Meta (Facebook + Instagram) e LinkedIn, permitindo campanhas de anúncio pagas nessas redes com otimização por lead.
>
> **Status:** não iniciado. Este doc contém todo o contexto necessário para executar sem redescobrir nada.

---

## 1. Estado atual (o que já existe)

### Propriedades

| Site | Domínio | Código local | Deploy (Contabo VPS `root@94.72.125.233`) |
|---|---|---|---|
| Algoritmo Vivo | `algoritmovivo.com.br` | `F:\projetos_novos\sites\algoritmovivo\public\` | `/opt/stacks/algoritmovivo/public/` |
| Mavix | `mavix-ai.com.br` | `F:\projetos_novos\sites\mavix\public\` | `/opt/stacks/mavix/public/` (verificar) |

Ambos são sites estáticos servidos por nginx (docker-compose em `/opt/stacks/<site>/`).

### Stack de medição já implementada (em `public/assets/js/`)

- **`main.min.js`** (fonte `main.js`, minificar via `_dev\build\minify.cjs`):
  - **Atribuição por sessão:** grava `utm_source/medium/campaign` + `document.referrer` em `sessionStorage['av_attr']` (primeira página da sessão).
  - **Pageview próprio:** `navigator.sendBeacon('/api/pv', …)` — alimenta o painel `/admin.html` (fontes: ChatGPT, Google, Direto, Instagram…).
  - **Cliques em `wa.me/…`:** dispara `oaiq('measure','lead_created')` + `POST /api/leads {origem:'whatsapp'}`.
  - **Submit do form `#contact-form`:** abre wa.me pré-preenchido + `oaiq lead_created` + `saveLead {origem:'formulario'}` + `dataLayer`/`gtag`.
- **`tracking.min.js`:** GA4 (`G-P1NFM3PBS8`) carregado condicionalmente via `window.__loadAnalytics`.
- **`cookies.min.js`:** banner LGPD — só chama `__loadAnalytics()` se `localStorage['av_consent'] === 'accepted'`. **Os pixels Meta/LinkedIn DEVEM respeitar o mesmo gate.**
- **OpenAI pixel (`oaiq`)** inline em cada `<head>`: `oaiq("init",{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:true})` — `debug:true` ainda ligado (desligar quando estabilizar).
- Assets versionados com `?v=AAAAMMDD` nos links de CSS/JS (nginx serve `max-age=2592000` — **sempre bump a versão ao mexer em JS/CSS**).

### Funil de anúncios ativo (referência do que replicar)

- Campanha **"Algoritmo Vivo — Conversões"** no `ads.openai.com`: objetivo conversão, evento `lead_created`, CPM, R$25/dia, Brasil.
- **8 ad groups**: 1 genérico (4 ads de A/B: institucional + ângulos dor/resultado/custo) + 7 nichos (clínicas, advocacia, contabilidade, táxi, vestuário, material de construção, farmácias).
- Todos os 11 ads → `https://algoritmovivo.com.br/lp/whatsapp/` com tracking params `utm_source=chatgpt_ads&utm_medium=ads&utm_campaign=conversoes`.
- **LP:** `/lp/whatsapp/` — página de dor ("Quantos clientes você perdeu hoje?"), demo animada de WhatsApp, oferta piloto, FAQ, CTAs 100% wa.me.

---

## 2. Pré-requisitos de conta (pedir ao dono antes de codar)

| Item | Onde obter |
|---|---|
| **Meta Business** (business.facebook.com) | Criar/usar Business da Algoritmo Vivo; precisa de página do Facebook + conta Instagram Business vinculadas |
| **Meta Pixel ID** | Events Manager → Data Sources → "Conectar nova fonte de dados → Web" → copiar o ID numérico |
| **Verificação de domínio** | Business Settings → Brand Safety → Domains → verificar `algoritmovivo.com.br` (meta tag ou DNS TXT) |
| **LinkedIn Campaign Manager** | Criar ad account em nome da empresa; página LinkedIn da empresa vinculada |
| **LinkedIn Partner ID** | Campaign Manager → Analyze → Insight Tag → copiar `partnerId` |
| **Conversão LinkedIn** | Criar conversão "Lead" (type) apontando pro Insight Tag — anotar `conversion_id` |

> ⚠️ Sem esses IDs, a parte de código não tem como ir ao ar. Todo o resto (copy, segmentação, budgets) pode ser decidido depois.

---

## 3. Implementação técnica

### 3.1 Meta Pixel — snippet base (todas as páginas, antes de `</head>`)

```html
<!-- Meta Pixel -->
<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('consent','revoke');                 // respeita o banner LGPD (ver 3.4)
fbq('init','PIXEL_ID_AQUI');             // ← ID do Events Manager
fbq('track','PageView');
</script>
```

Mesmo padrão do `oaiq`: injetar antes de `</head>` em **todos os HTMLs de ambos os sites** (algo: ~68 páginas; mavix: ~24). Usar script PowerShell de inserção em massa (ver 3.6). Cada site pode usar o mesmo pixel (segmentar por domínio no Events Manager) ou pixels separados — recomendo **um pixel só** para consolidar dados.

### 3.2 LinkedIn Insight Tag (todas as páginas, antes de `</body>` ou no head)

```html
<!-- LinkedIn Insight Tag -->
<script type="text/javascript">
_linkedin_partner_id = "PARTNER_ID_AQUI";
window._linkedin_data_partner_ids = window._linkedin_data_partner_ids || [];
window._linkedin_data_partner_ids.push(_linkedin_partner_id);
</script>
<script type="text/javascript">
(function(l){if(!l){window.lintrk=function(a,b){window.lintrk.q.push([a,b])};
window.lintrk.q=[]}var s=document.getElementsByTagName("script")[0];
var b=document.createElement("script");b.type="text/javascript";b.async=true;
b.src="https://snap.licdn.com/li.lms-analytics/insight.min.js";s.parentNode.insertBefore(b,s)})(window.lintrk);
</script>
<noscript><img height="1" width="1" style="display:none" alt="" src="https://px.ads.linkedin.com/collect/?pid=PARTNER_ID_AQUI&fmt=gif"/></noscript>
```

### 3.3 Unificar o evento de conversão em `main.js`

Hoje `oaiMeasure('lead_created')` é chamado em 2 lugares (clique wa.me + submit do form). Substituir por um helper multi-pixel:

```js
// ----- Conversões (OpenAI + Meta + LinkedIn + CRM de leads) -----
function trackLead(source) {
  if (typeof window.oaiq === 'function') window.oaiq('measure', 'lead_created', { type: 'customer_action' });
  if (typeof window.fbq === 'function' && window.__avConsent === true) window.fbq('track', 'Lead', { content_name: source });
  if (typeof window.lintrk === 'function') window.lintrk('track', { conversion_id: CONVERSION_ID_AQUI });
}
```

Trocar as duas chamadas `oaiMeasure('lead_created', {type:'customer_action'})` por `trackLead('whatsapp')` (listener de clique) e `trackLead('formulario')` (submit).

> **Alternativa sem código:** no Events Manager da Meta, criar "custom conversion" por URL (ex.: contém `/obrigado`) ou por evento `Lead`. Como os CTAs são wa.me externo (não há thank-you page), o evento `fbq('track','Lead')` no clique é o caminho correto.

### 3.4 Consentimento LGPD (obrigatório)

O `cookies.js` só carrega analytics após aceite. Espelhar pros novos pixels:

- Iniciar Meta com `fbq('consent','revoke')` (já no snippet).
- Em `cookies.js`, dentro de `grant()` e no branch `stored==='accepted'`: `window.__avConsent = true; if (window.fbq) fbq('consent','grant');` — e em `deny()`: manter revoke.
- LinkedIn Insight Tag não tem API de consent equivalente tão simples — opção pragmática: carregar o `insight.min.js` **somente dentro de `__loadAnalytics()`** (mesmo gate do GA4). Mover o snippet do head para um loader no `tracking.js`.

### 3.5 UTMs por plataforma (padronizar nos ads)

| Plataforma | Tracking parameters no anúncio |
|---|---|
| OpenAI Ads (já em uso) | `utm_source=chatgpt_ads&utm_medium=ads&utm_campaign=conversoes` |
| Meta (FB/IG) | `utm_source=meta_ads&utm_medium=paid&utm_campaign=conversoes&utm_content={{ad.name}}` |
| LinkedIn | `utm_source=linkedin_ads&utm_medium=paid&utm_campaign=conversoes` |

O `main.js` já captura esses params na sessão e manda junto no `/api/leads` — leads passam a mostrar fonte correta no painel.

### 3.6 Checklist operacional

- [ ] Obter Meta Pixel ID + verificar domínio algoritmovivo.com.br no Business Manager
- [ ] Obter LinkedIn Partner ID + criar conversão "Lead" (anotar conversion_id)
- [ ] Injetar snippet Meta em todos os HTMLs (script de massa + `-Encoding UTF8` — **nunca usar Set-Content sem UTF8**, já houve incidente de mojibake)
- [ ] Injetar LinkedIn via loader condicionado a consent
- [ ] Editar `main.js` → `trackLead()` → rodar `node _dev/build/minify.cjs`
- [ ] Bump `?v=` nos links de assets alterados
- [ ] Deploy: `tar` do `public/` → `scp` → extrair em `/opt/stacks/<site>/public/`
- [ ] Atualizar `sitemap.xml` se criar páginas novas + IndexNow (`_dev/build/indexnow-submit.ps1 -Site algo|mavix`)
- [ ] Verificar mapeamento de fontes no painel admin (referrers `facebook.com`, `l.instagram.com`, `lm.facebook.com`, `linkedin.com`, `lnkd.in` devem aparecer como fontes legíveis — o `/api/pv` grava o hostname cru; se o painel exibir feio, ajustar o mapeamento server-side)

### 3.7 Validação

- **Meta:** extensão "Meta Pixel Helper" (Chrome) → `PageView` + `Lead` no clique wa.me; Events Manager → "Test events" com a URL real.
- **LinkedIn:** Campaign Manager → Insight Tag status "Active" após pageview; conversão conta quando `lintrk('track')` dispara.
- **End-to-end:** criar anúncio de teste → clicar → confirmar pageview no `/admin.html` com fonte Meta/LinkedIn → clicar no CTA wa.me → lead salvo com `utm_source=meta_ads`.

---

## 4. Estrutura de campanhas sugerida (espelhar o que funciona no OpenAI Ads)

- **Meta (FB+IG):** campanha objetivo "Leads" (otimização pelo evento `Lead` do pixel) → mesmos 7 nichos como conjuntos de anúncio OU começar enxuto com 2-3 (clínicas, advocacia, contabilidade). Mesmas copies dos ads já aprovadas. Destino: `/lp/whatsapp/` + UTM meta_ads.
- **LinkedIn:** público mais B2B/carro — CPC alto (R$8–15 típico). Começar só com 1 campanha "Website visits→Lead" mirando cargos (sócio, dono, gerente comercial) + mesma LP.
- Orçamento sugerido inicial: R$25/dia Meta, R$20/dia LinkedIn (pausável a qualquer momento).

---

## 5. Armadilhas conhecidas (aprendidas no OpenAI Ads)

1. **Cobrança internacional** — o banco bloqueou a primeira cobrança do OpenAI Ads; avisar o banco/liberar merchant internacional antes da Meta/LinkedIn cobrarem.
2. **Cache de 30 dias** em `/assets/` — sempre bump `?v=` ao editar CSS/JS ou o usuário final não vê a mudança.
3. **UTF8** — todo write/edit de HTML via PowerShell com `-Encoding UTF8` (acentos).
4. **Atribuição** — sem UTM o lead cai como "Direto"; tracking params em TODO anúncio.
5. **Objetivo de campanha não muda depois de criada** (o mesmo vale na Meta) — criar já como Leads/conversão, não Clicks.
6. **Mini-teste antes de escalar verba** — aguardar "Event quality" ok e 1º lead real antes de subir budget.
