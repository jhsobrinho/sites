# PRD — Estado do Projeto: Algoritmo Vivo Ads + Funil de Conversão

**Data:** 20/dez/2026 · **Autor:** Devin (sessões em Windsurf) · **Status:** Live, primeira campanha de conversões rodando

Documento de handoff completo. Cobre tudo o que foi construído até aqui: sites, anúncios no OpenAI Ads Manager, landing page de conversão, stack de medição (pixel + CAPI server-side), analytics próprio e próximos passos.

---

## 1. Contexto do negócio

**Algoritmo Vivo** (`algoritmovivo.com.br`) — empresa de automação de atendimento com IA:
- Chatbot WhatsApp na **API oficial da Meta** (sem risco de banimento)
- Agentes de IA, voicebot, telefonia VoIP
- CRM embarcado + integração com ERPs e sistemas de clínicas
- Produto próprio: **Mavix** (`mavix-ai.com.br`) — plataforma omnichannel com IA 24/7
- WhatsApp comercial: **(98) 99615-7203** → link `wa.me/5598996157203`

**Objetivo da campanha:** gerar leads qualificados (dono de pequena empresa com dor de atendimento no WhatsApp) via anúncios no ChatGPT (`ads.openai.com`).

---

## 2. Infraestrutura

### VPS (Contabo)
- **Host:** `root@94.72.125.233` — auth por chave SSH `C:\Users\monit\.ssh\devin_server` (sem senha)
- **Comando:** `ssh -i ~/.ssh/devin_server root@94.72.125.233`
- Stacks em `/opt/stacks/` (docker-compose cada): `algoritmovivo`, `mavix`, `leads`, `mavi`, `n8n`, `pgadmin`, `portainer` + mailcow + traefik

### Código local
| Projeto | Path | Deploy em |
|---|---|---|
| Site Algoritmo Vivo | `F:\projetos_novos\sites\algoritmovivo\` | `/opt/stacks/algoritmovivo/` |
| Site Mavix | `F:\projetos_novos\sites\mavix\` | `/opt/stacks/mavix/` |
| API de leads | `F:\projetos_novos\sites\leads\` | `/opt/stacks/leads/` |

### Deploy (padrão usado)
```powershell
# site inteiro
cd F:\projetos_novos\sites\algoritmovivo\public
tar -cf ..\algo.tar .
scp -i ~/.ssh/devin_server ..\algo.tar root@94.72.125.233:/tmp/
ssh -i ~/.ssh/devin_server root@94.72.125.233 'cd /opt/stacks/algoritmovivo/public && tar -xf /tmp/algo.tar'

# leads-api
scp -i ~/.ssh/devin_server F:\projetos_novos\sites\leads\app.py F:\projetos_novos\sites\leads\.env root@94.72.125.233:/opt/stacks/leads/
ssh -i ~/.ssh/devin_server root@94.72.125.233 'cd /opt/stacks/leads && docker restart leads-api'
```

### Minificação
`_dev\build\minify.cjs` em cada site: `node minify.cjs` gera `style.min.css`, `main.min.js`, `tracking.min.js`, `cookies.min.js`. **Sempre rodar após editar CSS/JS.** HTMLs referenciam com `?v=<data>` pra furar cache de 30 dias do nginx.

---

## 3. Landing page de conversão — `/lp/whatsapp/` ✅

**Arquivo:** `public\lp\whatsapp\index.html` · **Live:** https://algoritmovivo.com.br/lp/whatsapp/

Criada especificamente pra tráfego frio vindo dos anúncios (a home era genérica demais). Estrutura:

1. **Hero** — H1: *"Quantos clientes você perdeu hoje?"* + demo animada de WhatsApp renderizando na cara (reuso do CSS `wademo` ~linha 328 do style.css)
2. **Custo invisível** — 3 cards de dor (resposta lenta, fora do expediente, equipe não escala)
3. **Como funciona** — 3 passos: conecta número → IA aprende → atende/transfere
4. **Programa piloto** — oferta de lançamento (`.lp-offer`), implantação guiada, sem fidelidade
5. **FAQ de objeções** — bot errando, trocar número, prazo, preço, segurança/API oficial
6. **CTA final** — WhatsApp direto com texto pré-preenchido

Detalhes: header minimalista (só logo + CTA), sem nav pra não vazar o visitante. Pixel oaiq + GA4 + beacons de tracking. Todo clique em `wa.me` dispara `lead_created` no pixel + POST `/api/leads` com `event_id` compartilhado.

## 4. Home turbinada ✅

`public\index.html`:
- **Demo animada** subiu pra seção própria logo abaixo do hero (antes estava enterrada em `/solucoes/`)
- **Bloco `.lp-offer`** (programa piloto) inserido antes do FAQ
- **Hero CTAs novos:** "Quero ver funcionando →" (wa.me) + "Diagnóstico gratuito" (form) — substituíram "Solicitar proposta"/"Conhecer Mavix"
- Script inline da animação da demo no fim do body (~linha 495)
- CSS do `.lp-offer` no `style.css` (rebuildado)

## 5. Anúncios — OpenAI Ads Manager ✅

Conta em `ads.openai.com`. **2 campanhas:**

### 🟢 Algoritmo Vivo — Conversões (ativa, otimiza pra `lead_created`)
- Budget: **R$25/dia** · Geografia: **Brasil** · Cobrança: CPM
- **8 ad groups** — 1 genérico + 7 por nicho, cada um com context hints específicos e anúncio com copy dedicada:

| Ad group | Copy (título/descrição) |
|---|---|
| Brasil — Atendimento com IA (genérico) | 4 anúncios: institucional + 3 ângulos A/B (dor/resultado/custo) |
| Clínicas e Hospitais | "Agenda cheia, recepção livre" / "IA confirma e remarca consultas. 24h." |
| Escritórios de Advocacia | "Cliente novo fora do horário?" / "IA faz triagem e agenda consulta. 24h." |
| Contabilidade | "Cliente cobrando retorno?" / "IA responde e organiza pedidos. 24h." |
| Empresas de Táxi | "Corrida pedida no WhatsApp" / "IA agenda e despacha corridas. 24h." |
| Lojas de Vestuário | "Cliente perguntando preço?" / "IA responde na hora e reserva a peça." |
| Material de Construção | "Orçamento de obra no automático" / "IA cota e agenda entrega no WhatsApp." |
| Farmácias | "Tem o remédio? IA responde" / "Disponibilidade e delivery no WhatsApp." |

- **Todos os 12 anúncios apontam pra `/lp/whatsapp/`** com `utm_source=chatgpt_ads&utm_medium=ads&utm_campaign=conversoes`
- Context hints em 3 camadas: quem (segmento), dor, produto — **não são regras exatas**, guiam o matching por conversa no ChatGPT (plataforma não tem segmentação demográfica)

### 🔴 Campanha Algoritmo Vivo (antiga, objetivo Clicks) — pausada
- Rodou R$51,78 (2.902 impressões, 15 cliques, CTR 0,52%) antes da troca de objetivo
- Anúncio "Mavix IA 24/7" **arquivado** (era origem do warning de medição)
- **Lição:** objetivo da campanha é imutável — criar com o objetivo certo desde o início

### Métricas até 20/dez
| | Impressões | Cliques | CTR | Gasto | CPC | CPM |
|---|---|---|---|---|---|---|
| Conversões | 1.320 | 8 | 0,61% | R$35,33 | R$4,42 | R$26,77 |

- 8 eventos de conversão em "Event quality pending" (inclui testes do pixel)
- **0 leads reais até agora** — esperado com 8 visitas (conversão típica 2–5%)
- Incidente resolvido: cobrança internacional bloqueada pelo banco → "payment failed" pausou tudo → usuário liberou no app do cartão → voltou a veicular

---

## 6. Stack de medição — pixel + CAPI ✅

### Pixel (browser) — oaiq
```html
<script>!function(w,d,s,u){...}(window,document,"script","https://bzrcdn.openai.com/sdk/oaiq.min.js");
oaiq("init",{pixelId:"4EchFnQuSPkStQP58Qtx2H",debug:false});</script>
```
- Em todas as 45 páginas HTML do algo + mavix
- Conversão: `oaiq('measure','lead_created',{event_id: <id>})` disparada em cliques `wa.me` e submits de form
- Cookie `__obref` (browser ref) capturado e repassado ao backend

### CAPI (servidor) — implementada 20/dez
`leads/app.py` → `send_capi_lead()` em thread a cada POST `/api/leads`:
- **Endpoint:** `POST https://bzr.openai.com/v1/events?pid=4EchFnQuSPkStQP58Qtx2H`
- **Auth:** `Bearer sk-svcacct-...` (Conversion API key, em `leads\.env` como `OAI_CAPI_KEY`)
- **Payload:** `id` (mesmo `event_id` do pixel → **deduplicação**), `type: lead_created`, `timestamp_ms`, `action_source: web`, `source_url`, `oppref` (click ID da URL), `user: {emails_sha256, phone_numbers_sha256, obref, ip_address, user_agent, countries:[BR]}`, `data: {type: customer_action}`, `integration_source: algoritmovivo_site`
- Telefone normalizado: só dígitos, sem zeros à esquerda, prefixa `55` se ≤11 dígitos
- `validate_only: true` testado — `{"accepted_events":1}` ✅
- Doc: https://developers.openai.com/ads/conversions-api

### Dedup browser↔server
`main.js` (ambos os sites) gera `event_id` único por lead → vai no `measure` do pixel **e** no body do `/api/leads`. Mesmo `id` + mesmo `pid` = OpenAI conta 1 conversão só.

### Analytics próprio (leads-api)
- `POST /api/pv` — beacon anônimo de pageview (IP hasheado, filtra bots)
- `POST /api/leads` — salva lead com atribuição completa: utm_*, referrer, landing, `fonte` derivada (ChatGPT/Google/Instagram/...), `event_id`, `oppref`, `obref`
- `GET /api/stats` — dashboard agregado
- **Painel:** `https://algoritmovivo.com.br/admin.html` (admin / ver `.env` `ADMIN_PASS`)
- **Notificação:** todo lead dispara WhatsApp pro gestor via TeleBrand (`NOTIFY_NUMBER`)
- DB: SQLite em `/opt/stacks/leads/data/leads.db` (volume `data/`), migração de colunas automática no boot

### Consentimento LGPD
`cookies.js` + `tracking.js` — banner de consent; GA4/pixels só carregam após aceite (`__loadAnalytics`). **Novos pixels (Meta/LinkedIn) devem plugar nesse mesmo gate** — ver `PRD-integracao-pixels-meta-linkedin.md`.
**ATENÇÃO — chaves diferentes por site:** algo usa `localStorage.av_consent` + `window.__loadAnalytics`; mavix usa `localStorage.mavi_consent` + `window.__maviLoadAnalytics`.

### GA4 (21/dez/2026)
Conta "Default Account for Firebase" (208760631). IDs em `window.MAVI_TRACKING.ga4Id` por página:

| Site | Propriedade GA4 | Measurement ID | Stream |
|---|---|---|---|
| algoritmovivo.com.br | `www.algoritmovivo.com.br` (558247122) | `G-3VN01CWXJ0` | 16082871230 |
| mavix-ai.com.br | `mavix-ai.com.br` (571281285) | `G-R67S4S8V2M` | 16599990404 |

- **IDs antigos órfãos** (propriedades fora desta conta, sem acesso): algo `G-P1NFM3PBS8`, mavix `G-BTSP20087X` — substituídos em 21/dez (commit `72c4b99`). A tag do site mavix era `GT-K4ZWJLLL` (destino: propriedade "mavix" inacessível).
- Eventos custom disparados: `whatsapp_click` (todo clique wa.me), `telefone_click`, `formulario_enviado` — verificados em Tempo Real em ambas as propriedades.
- **Pendente:** marcar `whatsapp_click` + `formulario_enviado` como eventos principais (Admin → Eventos → estrela) — a lista só popula ~24h após os primeiros hits.
- Ads OpenAI: tracking params `utm_source=chatgpt_ads&utm_medium=ads&utm_campaign=conversoes` (ad Revendas também ganhou `utm_content=revendas`).

---

## 7. Arquivos alterados nesta fase

| Arquivo | Mudança |
|---|---|
| `public\lp\whatsapp\index.html` | **novo** — LP de conversão completa |
| `public\index.html` | demo subiu, `.lp-offer`, CTAs novos, script inline da demo |
| `public\assets\css\style.css` | estilos `.lp-offer` (rebuildado → `style.min.css`) |
| `public\assets\js\main.js` | captura `oppref`/`__obref`, `event_id` compartilhado, repasse ao `/api/leads` |
| `public\live\index.html` | form inline com `event_id`/`oppref`/`obref` |
| `public\sitemap.xml` | LP adicionada |
| `mavix\public\assets\js\main.js` + `live\index.html` | mesmas edições de tracking |
| `leads\app.py` | `send_capi_lead()`, colunas `event_id`/`oppref`/`obref`, CAPI no `_post_lead` |
| `leads\.env` | `OAI_PIXEL_ID` + `OAI_CAPI_KEY` |
| 45 HTMLs algo + 23 mavix | `?v=20261220`/`?v=20261220b` nos assets (cache-bust), `debug:false` no oaiq |

**IndexNow:** `_dev\build\indexnow-submit.ps1` — `-Site algo -Urls @("https://algoritmovivo.com.br/","https://algoritmovivo.com.br/lp/whatsapp/")`

---

## 8. Credenciais & IDs

| O quê | Onde |
|---|---|
| OpenAI Pixel ID `4EchFnQuSPkStQP58Qtx2H` | hardcoded nos snippets oaiq |
| CAPI key `sk-svcacct-...` | `leads\.env` → `OAI_CAPI_KEY` (não commitar) |
| Admin do painel | `leads\.env` → `ADMIN_USER`/`ADMIN_PASS` |
| SSH VPS | `C:\Users\monit\.ssh\devin_server` |
| TeleBrand (WhatsApp notify) | `leads\.env` → `TELEBRAND_URL`/`TELEBRAND_TOKEN`/`NOTIFY_NUMBER` |

---

## 9. Prompt do agente Mavix (recomendado, pendente de ativação)

Entregue ao usuário: prompt de sistema pro Mavix atender o (98) 99615-7203 — persona consultiva que qualifica lead, demonstra o produto ao vivo ("você está falando com a IA agora") e empurra pro diagnóstico. **Ativar isso transforma o CTA da LP na própria demo** — maior alavanca de conversão disponível. Com travas anti-alucinação de preço e handoff pro humano.

---

## 10. Próximos passos (por prioridade)

1. **Esperar dados** (~3–5 dias): veredito sobre a LP precisa de 30–50 visitas pagas — CTR por copy, conversão por nicho, custo por lead
2. **Ativar Mavix no número da LP** — o CTA "Quero ver funcionando" vira demonstração real do produto
3. **Meta Pixel + LinkedIn Insight Tag** — PRD pronto em `PRD-integracao-pixels-meta-linkedin.md`; precisa do Pixel ID da Meta, verificação de domínio e Partner ID do LinkedIn (pré-reqs de conta, seção 2 do doc)
4. **CAPI pra Meta** quando o pixel dela existir — mesmo padrão já implementado pro OpenAI
5. **Custom Audiences no OpenAI Ads** — existe no Advanced mas bloqueado ("campaign locations could not be verified") — revisitar
6. Se ~50 cliques pagos sem lead → revisar LP/promessa; se algum nicho sobressair → dobrar budget nele
7. **Teste de carga leve** no leads-api antes de escalar budget (stdlib ThreadingHTTPServer — OK pra dezenas de leads/dia)

---

## 11. Armadilhas conhecidas

- **Cobrança internacional:** banco BR pode bloquear cobrança do OpenAI → ads pausam. Liberar merchant no app do cartão
- **Cache 30 dias:** assets estáticos têm `Cache-Control` longo — sempre bump `?v=` ao deployar CSS/JS
- **Objetivo de campanha é imutável** — criar certo desde o início
- **UTF-8:** PowerShell + heredoc podem corromper acentos — editar arquivos com ferramenta de edição, não `echo`
- **UI do Ads Manager instável pra automação:** menus de ação precisam de 2–4 cliques; "Updated ad" toast confirma save
- **PowerShell:** `curl` é alias de Invoke-WebRequest → usar `curl.exe`; `rg` não instalado → `findstr`

---

## 12. Google Business Profile (dez/2026)

- **Conta:** monitor.call@gmail.com - Gerenciador em business.google.com/locations
- **Canonico (manter):** Algoritmo Vivo - store code `12594780069539240873`, endereco `av 01 qda 29 casa 21` - status Confirmado
- **Duplicatas eliminadas (21/dez):** `14746621020121977103` (Algoritmo vivo) e `18239523074378427525` (Algoritmovivo Ltda / Varejo Digital Ltda) - marcadas como permanentemente fechadas e removidas da conta (3 perfis verificados no mesmo CNPJ/endereco = risco de suspensao)
- **Campos do perfil:** categoria Empresa de Software; descricao com Mavix; telefone (98) 99615-7203; chat wa.me/5598996157203; site algoritmovivo.com.br; **24h todos os dias** (Domingo estava Fechado - corrigido); Instagram @mavixtecnologia adicionado (pendente de revisao)
- **Servicos (18, submetidos 21/dez - revisao ~1 dia):** Mavix plataforma IA+CRM; Chatbot WhatsApp (API oficial); Agentes de IA para atendimento; Voicebot/atendimento por voz; Telefonia VoIP e PABX virtual; Integracao com ERP e sistemas de clinicas; Sistemas omnichannel sob medida; Sistema de cobranca automatizada e regua de cobranca; Avisos de vencimento e lembretes de pagamento por WhatsApp; Atendimento WhatsApp com varios atendentes no mesmo numero; CRM WhatsApp e funil de vendas; Central de atendimento omnichannel (SAC digital); Campanhas e disparo de mensagens no WhatsApp (API oficial); Central de atendimento WhatsApp; Central de atendimento Instagram; Central de cobranca; Central de agendamento para clinicas; Sistemas de call center — nomes com keywords dos concorrentes (Digisac/Octadesk/Huggy/Wati/Zenvia)
- **Posts publicados (21/dez):** (1) lancamento "Conheca o Mavix..." + Saiba mais -> https://mavix-ai.com.br/ — backlink de perfil verificado pro dominio novo; (2) servico "Central de atendimento WhatsApp com varios atendentes no mesmo numero, CRM integrado e chatbot com IA..." + imagem Mavix + Saiba mais -> /blog/chatbot-whatsapp-api-oficial.html — keywords no texto (sem link inline, GBP nao aceita anchor no corpo do post)
- **Fotos (21/dez):** logo 720x720 aplicado como logotipo; capa 1024x576 (logo em fundo preto + glow azul) enviada - status PENDENTE; geradas em _dev/gbp/ (logo-original.png + logo-mavix.png como fontes; padrao: posts de produto = imagem Mavix, perfil/capa = Algoritmo Vivo)
- **Pendente:** posts recorrentes linkando blog/mavix-ai.com.br (cadencia ~2 semanas, alternar logo Algo/Mavix); avaliacoes = 0 - link de review fica em Ver seu perfil > Solicitar avaliacoes

### Fila de posts GBP — 1 por keyword de concorrente (redigidos + publicados 21/dez)

Formato fixo: texto ~280-350 chars com keyword no inicio + imagem (produto=Mavix, institucional=Algo) + botao Saiba mais. **Todos os 11 publicados em lote 21/dez (13 posts no total no painel, zero duplicados).** Proxima leva: reciclar posts novos do blog a cada ~2 semanas.

1. **Régua de cobrança** ✅ — "Sistema de cobrança automatizada e régua de cobrança no WhatsApp: lembretes, régua de negociação e segunda via sem intervenção humana. Reduza a inadimplência com cobrança inteligente via API oficial." → CTA: /lp/whatsapp/ — img Mavix
2. **Avisos de vencimento** ✅ — "Avisos de vencimento e lembretes de pagamento por WhatsApp, automáticos e personalizados. Seu cliente recebe o lembrete certo, na hora certa — sem sua equipe perder tempo." → CTA: /lp/whatsapp/ — img Mavix
3. **CRM WhatsApp** ✅ — "CRM WhatsApp e funil de vendas integrados: todos os atendentes no mesmo número, histórico completo e pipeline visual. Pare de perder negócio por falta de organização." → CTA: /blog/agente-de-ia-atendimento.html — img Mavix
4. **Omnichannel** ✅ — "Central de atendimento omnichannel (SAC digital): WhatsApp, Instagram, site e telefone numa única tela. Um cliente, uma conversa, qualquer canal." → CTA: /blog/chatbot-whatsapp-api-oficial.html — img Algo
5. **Disparo de campanhas** ✅ — "Campanhas e disparo de mensagens no WhatsApp pela API oficial da Meta — sem risco de banimento. Alcance sua base inteira com segmentação e métricas reais." → CTA: /blog/chatbot-whatsapp-api-oficial.html — img Mavix
6. **Central WhatsApp** ✅ — "Central de atendimento WhatsApp para sua equipe inteira: fila inteligente, transferência entre atendentes e resposta automática fora do horário." → CTA: /lp/whatsapp/ — img Algo
7. **Central Instagram** ✅ — "Central de atendimento Instagram: responda directs, comentários e menções no mesmo painel do WhatsApp. Atendimento unificado com IA." → CTA: /blog/ — img Mavix
8. **Central de cobrança** ✅ — "Central de cobrança completa: régua automática, negociação assistida por IA e segunda via instantânea no WhatsApp. Cobre mais, cobre melhor." → CTA: /lp/whatsapp/ — img Algo
9. **Agendamento clínicas** ✅ — "Central de agendamento para clínicas: marcação, confirmação e lembretes automáticos no WhatsApp. Reduza faltas e otimize sua agenda." → CTA: /blog/automacao-para-clinicas.html — img Mavix
10. **Call center** ✅ — "Sistemas de call center modernos: voicebot com IA, PABX virtual e distribuição inteligente de chamadas. Atendimento telefônico sem estrutura pesada." → CTA: /blog/ — img Algo
11. **Voicebot** ✅ — "Voicebot: atendimento por voz com inteligência artificial que entende, responde e resolve. Telefone atendido 24h sem fila de espera." → CTA: /blog/agente-de-ia-atendimento.html — img Mavix

- **Nota automacao composer:** setar value via JS NAO funciona (framework le vazio) — clicar o campo e usar type real; botoes do composer precisam sequencia pointerdown/up/click sintetica quando clique simples falha; upload de imagem via `<script src>` injetado apontando p/ server local (inj-post-*.js em _dev/gbp/) que cria File/DataTransfer no realm do iframe e reporta via document.title="INJ:n"; publicar com 1 clique so (duplo cria duplicata - deletar via menu ⋮ do card)
- **Regra:** nunca criar 2o perfil pro Mavix enquanto for produto da Algoritmo Vivo (mesmo CNPJ) - duplicata derruba os dois
