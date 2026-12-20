# CRM de Leads — Algoritmo Vivo + Mavix

Backend próprio para captura e consulta de leads dos dois sites, com painel
administrativo e rastreamento de origem do tráfego (ChatGPT, Instagram,
Facebook, Google, etc.).

## Arquitetura

```
visitante → algoritmovivo.com.br ─┐
                                  ├─ nginx (proxy /api/) ─→ leads-api :8000 ─→ SQLite (/data/leads.db)
visitante → mavix-ai.com.br      ─┘
```

- **`leads-api`** — container `python:3.12-slim`, stdlib puro (zero dependências)
- **Banco** — SQLite em `/opt/stacks/leads/data/leads.db` (volume Docker)
- **Rede** — `internal` (rede Docker externa compartilhada entre os containers)
- **Acesso externo** — somente via proxy `/api/` no nginx de cada site (porta 8000
  não é publicada no host)

## Arquivos

| Local | Conteúdo |
|---|---|
| `F:\projetos_novos\sites\leads\app.py` | API completa (único arquivo) |
| `F:\projetos_novos\sites\leads\docker-compose.yml` | Stack do container |
| `F:\projetos_novos\sites\leads\.env` | Credenciais do admin (não versionar) |
| `/opt/stacks/leads/` | Mirror no servidor |
| `public/admin.html` (cada site) | Painel de consulta |
| `public/assets/js/main.js` (cada site) | Captura + envio de leads |
| `nginx.conf` (cada site) | Bloco `location /api/` |

## Painel de leads

- `https://algoritmovivo.com.br/admin.html`
- `https://mavix-ai.com.br/admin.html`

Mesma tela nos dois domínios; filtro "Site" separa os leads. Não é linkado em
nenhuma página pública + `noindex` + `Disallow` no robots.txt.

### Credenciais

Definidas em `/opt/stacks/leads/.env`:

```env
ADMIN_USER=admin
ADMIN_PASS=<senha gerada>
```

Para trocar: editar o `.env` e rodar `cd /opt/stacks/leads && docker compose up -d`.

## Notificação WhatsApp (TeleBrand)

Todo lead salvo dispara uma mensagem pro WhatsApp do gestor via API TeleBrand
(voipsimples). Roda em thread — nunca atrasa nem quebra o POST do lead.

```env
TELEBRAND_URL=https://api5.voipsimples.com.br   # backend da sua instância
TELEBRAND_TOKEN=<token da conexão WhatsApp>     # Configurações → Conexões → Token
NOTIFY_NUMBER=559896157203                      # ddi+ddd+numero, só dígitos
```

- Endpoint chamado: `POST {TELEBRAND_URL}/api/messages/send` (`Bearer` auth)
- Payload: `{"number", "openTicket":"0", "queueId":"0", "body"}`
- Mensagem inclui: site, origem, fonte, nome, e-mail, empresa, perfil, página
  e mensagem do lead
- Sem as 3 variáveis, a notificação é simplesmente ignorada (feature flag)
- Falhas aparecem no log como `[notify] falhou: <erro>` — nunca impedem o lead
- **Rede**: o container precisa de egress; está na `internal` (site↔api) +
  `egress` (bridge com internet) — se recriar o compose, mantenha as duas

Login gera token Bearer com validade de **12h** (salvo em `sessionStorage`).
Rate-limit: 8 tentativas falhas / 10 min por IP → 429.

## API

| Método | Rota | Auth | Descrição |
|---|---|---|---|
| `POST` | `/api/leads` | pública | Salva lead |
| `POST` | `/api/login` | pública | `{user, pass}` → `{token}` |
| `GET` | `/api/leads` | Bearer | Lista: `?site=&q=&from=&to=&limit=` |
| `GET` | `/api/leads.csv` | Bearer | Exporta CSV (mesmos filtros) |
| `POST` | `/api/pv` | pública | Pageview anônimo (sendBeacon) |
| `GET` | `/api/stats` | Bearer | Analytics: `?days=&site=` |
| `GET` | `/api/health` | pública | `{"ok":true}` |

### POST /api/leads — payload

```json
{
  "site": "algo | mavix",
  "origem": "formulario | whatsapp",
  "nome": "", "email": "", "telefone": "",
  "empresa": "", "segmento": "", "mensagem": "",
  "page": "/calculadora.html", "lang": "pt",
  "utm_source": "instagram", "utm_medium": "bio",
  "utm_campaign": "", "referrer": "l.instagram.com",
  "landing": "/"
}
```

- Honeypot: campo `website` preenchido → responde 200 sem salvar (anti-bot)
- `site` validado contra allowlist `{algo, mavix}`
- IP real via `X-Forwarded-For`; UA registrado
- Filtros do GET: `site`, `q` (LIKE em nome/email/empresa/mensagem), `from`/`to`
  (datas), `limit` (default 500, máx 2000)

## O que gera lead

| Ação | `origem` | Dados |
|---|---|---|
| Submit do form (algo) | `formulario` | nome, email, empresa, mensagem (+ abre WhatsApp) |
| Submit do form (mavix) | `formulario` | nome, email, empresa, segmento, mensagem |
| Clique em qualquer link `wa.me` | `whatsapp` | mensagem prefill do link (ex.: números da calculadora, "quero demo") |

Os cliques WhatsApp funcionam como funil: dá pra ver volume de intenção por
página mesmo sem o visitante enviar nada.

## Rastreamento de origem (Fonte)

O `main.js` captura na **primeira página visitada** (sessionStorage `av_attr`):

1. `utm_source`, `utm_medium`, `utm_campaign` da URL
2. `document.referrer` (domínio)
3. `landing` (página de entrada)

O servidor resolve `fonte` amigável: **ChatGPT, Instagram, Facebook, Google,
Bing, LinkedIn, X/Twitter, YouTube, TikTok, WhatsApp, E-mail**, senão o
utm_source/domínio cru, senão **Direto**.

> O ChatGPT anexa `utm_source=chatgpt.com` automaticamente nos links de busca —
> tráfego dele já é detectado sem configuração.

### Links com UTM para usar

| Canal | Exemplo |
|---|---|
| Bio Instagram | `https://mavix-ai.com.br/?utm_source=instagram&utm_medium=bio` |
| Post/story IG | `?utm_source=instagram&utm_medium=post` |
| Facebook | `?utm_source=facebook` |
| Anúncio ChatGPT | `?utm_source=chatgpt&utm_medium=ad` |
| Disparo WhatsApp | `?utm_source=whatsapp` |

Apps mobile costumam remover o referrer — **sempre taguear links externos**.

## Analytics próprio (pageviews)

O `main.js` dispara `navigator.sendBeacon('/api/pv', …)` em cada página —
**sem cookie, sem consent banner extra**: o IP só é guardado como hash
(`sha256(ip+ua)[:16]`) pra estimar visitantes únicos. Bots são filtrados por UA
(Googlebot, Lighthouse, crawlers etc.) — não contam.

- Tabela `pageviews`: `created_at, site, page, referrer, fonte, ip_h, ua`
- `fonte` usa o mesmo `derive_fonte()` dos leads
- `GET /api/stats?days=30&site=` retorna: total, visitantes únicos, hoje,
  série por dia, top páginas, top fontes (visitas + únicos), leads por fonte
- O painel mostra KPIs (visitas 30d, visitantes, hoje, leads, conversão),
  fontes com visitas→leads, páginas mais vistas e barras por dia

## Operação

```bash
# Logs
docker logs leads-api --tail 50

# Restart (após alterar app.py ou .env)
cd /opt/stacks/leads && docker compose restart

# Backup do banco
cp /opt/stacks/leads/data/leads.db /opt/stacks/leads/data/leads-$(date +%F).db

# Consulta direta no banco
docker exec leads-api python -c "import sqlite3; print(sqlite3.connect('/data/leads.db').execute('SELECT COUNT(*) FROM leads').fetchone())"
```

## Deploy (alterações)

```powershell
# Backend
scp -i C:/Users/monit/.ssh/devin_server F:/projetos_novos/sites/leads/app.py root@94.72.125.233:/opt/stacks/leads/
ssh -i C:/Users/monit/.ssh/devin_server root@94.72.125.233 'cd /opt/stacks/leads && docker compose restart'

# Frontend (após editar main.js → rodar node _dev/build/minify.cjs)
scp -i C:/Users/monit/.ssh/devin_server .../main.min.js root@94.72.125.233:/opt/stacks/<site>/public/assets/js/
scp -i C:/Users/monit/.ssh/devin_server .../admin.html root@94.72.125.233:/opt/stacks/<site>/public/

# nginx (após editar nginx.conf → reload sem downtime)
scp -i C:/Users/monit/.ssh/devin_server .../nginx.conf root@94.72.125.233:/opt/stacks/<site>/
ssh -i C:/Users/monit/.ssh/devin_server root@94.72.125.233 'docker exec <site> nginx -s reload'
```

## Notas

- O algo mantém `location = /api/contato` → webhook n8n (exact match tem
  prioridade sobre o prefixo `/api/`); demais rotas `/api/*` vão pro leads-api
- Dados ficam no nosso servidor (LGPD-friendly): nada de Formspree/terceiros
- Migrar para Postgres depois é trivial se o volume crescer (SQLite aguenta
  tranquilamente milhões de linhas para este uso)
