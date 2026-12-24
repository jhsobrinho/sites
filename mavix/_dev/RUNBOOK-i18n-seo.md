# Runbook — i18n + SEO (o que foi feito no mavix em 24/dez/2026)

Pipeline completo executado hoje no `mavix-ai.com.br`. Repetir amanhã para **algoritmovivo.com.br** adaptando nomes.

## 1. Infra i18n

- `algoritmovivo/_dev/build/gen_mavix_i18n.py` — gerador central: LOCALES = en/es/it/pt/fr, carrega `i18n_p_*.py` (POST_T/META_T/HOME_T/LIVE_T/LIVE_JS por módulo), `_inject_fr()` resolve FR via `_fr_map.py`, builders: `build_home`, `build_blog_index`, `build_post`, `build_es_lp`, `build_live`, `patch_br_home`, `patch_br_blog`, `patch_br_live`
- Dicts: `i18n_dict.py` (HOME_T/POST_T/META_T/BLOGIDX_T base), `_fr_map.py` (398 strings EN→FR), `i18n_p_<slug>.py` (um por post: slug/title/tag/excerpt/body/FAQ/desc ×5 locales), `i18n_p_shared.py` (datas, footer, FAQs dos 3 posts antigos), `i18n_live.py` (Mavix Live EN+ES)
- `_t()` cobre `>texto<`, `"pt"` (>=8c ou curto), escapados `\"` — keys de JSON-LD
- `POSTDATE` map → cards do blog com data/leitura por post e por idioma
- `DATEMETA` → datas formatadas por locale

## 2. Conteúdo gerado hoje

- **Blog**: 12 posts novos × 5 idiomas = 72 páginas (15 posts/idioma total). Extrator `_postkeys.json` pega text nodes do artigo PT
- **FR**: 6º idioma completo — home + blog + posts + LP mãe + 13 nichos (`lp_segments_fr.py`)
- **Turismo**: 13º nicho nos 6 idiomas
- **Mavix Live**: `/en/live/` + `/es/live/` (LIVE_T 70 strings + LIVE_JS 11 fragmentos do feed demo; `lang` no payload da waitlist; `toLocaleString` por locale)
- 84 LPs nicho (13 × 6 idiomas), 6 homes, 6 blog indexes, ~230 posts

## 3. Bugs corrigidos (checklist pra algoritmovivo)

- [ ] Dropdown hover-gap: `.dropdown::before` ponte invisível top:-20px + `content:none` no mobile (style.css)
- [ ] `build_post`: title `<title>` não traduzia; links related `href="slug.html"` (mesmo dir) escapavam do regex
- [ ] **JSON-LD com aspas internas**: regex `[^"]*` cortava `description` no meio → usar `(?:[^"\\]|\\.)*`. 10 páginas estavam com ld+json INVÁLIDO
- [ ] Mãe ES `/es/lp/whatsapp/`: `build_es_lp` copiava `../../` da PT — raiz correta é `../../../` (CSS/fontes 404avam)
- [ ] Strip de faixa de nichos: regex procurava `aria-label="Sectores"` mas mãe usa `"Segmentos atendidos"` — casar os dois
- [ ] Orfãs: mães i18n sem inlinks → link "Landing WhatsApp →" no footer das homes (permanente no gerador, não manual)
- [ ] H1 duplicados entre nichos (farmácias/revendas/imobiliárias tinham H1 igual a outros nichos)
- [ ] Switcher/hreflang: `patch_br_*` deve ser IDEMPOTENTE (strip dos blocos antigos antes de reemitir) — adição de FR depois exigia re-patch

## 4. Meta podada (`_trim_meta.py`)

- Roda após qualquer gerador: title>60 → `headline | Mavi`; desc>155 → última frase/em-dash/`…`; espelha em og/twitter/JSON-LD
- `gen_mavix_i18n.py` chama no final automaticamente

## 5. Sitemap + llms.txt + robots

- `sitemap.xml`: 256 URLs (todas as 6 línguas) — regenerar ao adicionar páginas
- `llms.txt`: seção Internacional lista home+blog+LP+13 nichos+15 posts por idioma + live EN/ES — gerado a partir do sitemap
- `robots.txt`: Allow / + GPTBot/ClaudeBot/Perplexity/Google-Extended/Bingbot/Applebot explícitos

## 6. Deploy

```powershell
tar -czf F:\projetos_novos\sites\_mavix-deploy.tgz -C F:\projetos_novos\sites\mavix\public .
scp -i $env:USERPROFILE\.ssh\devin_server _mavix-deploy.tgz root@94.72.125.233:/tmp/mavix.tgz
ssh -i $env:USERPROFILE\.ssh\devin_server root@94.72.125.233 "cd /opt/stacks/mavix/public && tar -xzf /tmp/mavix.tgz && rm /tmp/mavix.tgz"
```

- **IP certo: 94.72.125.233** (89.117.74.235 é velho — aceita TCP e mata no handshake, parece ban mas não é)
- Extrair DENTRO de `/opt/stacks/mavix/public/` (docroot do container nginx)
- `curl localhost` no host cai no vhost do mailcow — verificar com `-H "Host: mavix-ai.com.br"` ou URL externa
- WSL quebrado → usar PowerShell (tar/scp/ssh do Windows funcionam)

## 7. Submissão de indexação

- **IndexNow (Bing/Yandex)**: POST `api.indexnow.org/indexnow` com key `f99b15cff599f495ed6a94b3ce4d4925` — 256/256 enviadas ✅
- **BWT API**: `_bwt_submit.py` (SubmitUrlbatch, key em `.secrets/bwt-apikey.txt`)
- **Google Indexing API**: service account `.secrets/gcp-indexing.json` (telebrand project), scope `auth/indexing`, JWT→token→`indexing.googleapis.com/v3/urlNotifications:publish` — quota ~200/dia
  - **HOJE: 185/256 enviadas, quota estourou**
  - **FALTAM: 71 URLs → `_seo-audit/_gsc-pendentes.txt`** — rodar amanhã (quota reseta)
- **GSC sitemaps.submit**: BLOQUEADO — API `searchconsole.googleapis.com` desabilitada no projeto telebrand; habilitar em console.developers.google.com + adicionar SA como user da propriedade

## 8. Auditoria

- Crawl: `site_crawl.py https://mavix-ai.com.br --json --out X.json` → 257 pgs, 0 erros, 0 órfãs
- Audit: `site_audit.py $(urls)` → AI Search 100/100; WARNs zerados após trim
- Validação local: scan JSON-LD de todos os HTMLs (json.loads em cada bloco), scan de leftovers PT por idioma

## 9. Pendente amanhã

1. **Submeter as 71 URLs** de `_seo-audit/_gsc-pendentes.txt` na Indexing API (quota reseta ~00h PT)
2. Habilitar Search Console API no projeto telebrand + dar acesso à SA → depois `sitemaps.submit`
3. Repetir tudo no **algoritmovivo.com.br**
4. Backlog: 46 posts voipsimples → EN/ES
