# Convenções do monorepo `sites`

Repositório: https://github.com/jhsobrinho/sites (branch `main`)

## Estrutura

- `algoritmovivo/` — site algoritmovivo.com.br (static, nginx) → deploy `/opt/stacks/algoritmovivo`
- `mavix/` — site mavix-ai.com.br → deploy `/opt/stacks/mavix`
  - VPS: `root@94.72.125.233` (chave `~/.ssh/devin_server`). **NÃO usar 89.117.74.235** — IP antigo que deixou de rotear (aceita TCP e dá `connection reset` no handshake SSH). Deploy: `tar -czf` local → `scp` → `ssh "cd /opt/stacks/mavix/public && tar -xzf"` (extrair DENTRO de `public/`, é o docroot do container nginx)
- `mavi/` — página institucional
- `leads/` — leads-api (Python stdlib + SQLite) → container `leads-api` em `/opt/stacks/leads`

## Workflow obrigatório

1. **Todo deploy = commit + push.** Ao deployar qualquer mudança pro servidor, antes ou logo depois: `git add -A && git commit && git push origin main`. Nada vai a produção sem ficar versionado.
2. **CSS/JS editado → rodar `node minify.cjs`** em `<site>/_dev/build/` e bump `?v=` nos HTMLs (cache 30 dias no nginx).
   - **Após rodar qualquer gerador de páginas** (`gen_nichos*.py`, `gen_mavix*.py`), rodar `python algoritmovivo/_dev/build/_trim_meta.py <pasta-public>` — poda titles>60 e descriptions>155 (idempotente; `gen_mavix_i18n.py` já chama no final).
   - **i18n algoritmovivo**: `algoritmovivo/_dev/build/gen_algo_i18n.py` — pipeline dict+`_t` (mesma arquitetura do `gen_mavix_i18n.py`). Locales: raiz=pt-BR, `/en/ /es/ /it/ /pt/`(pt-PT!) `/fr/`. Dicts: `algo_chrome.py` (chrome+cards+ferramentas+segmentos), `algo_i18n_p_*.py` (posts), `algo_i18n_p_home.py` (HOME_T fr), `algo_i18n_p_shared.py` (FR-only dos 3 posts pré-existentes). O patch aplica `pt_pt_fix()` (equipe→equipa, celular→telemóvel etc.) nas páginas `/pt/` antigas e `_t` de chrome em todas as i18n existentes. URLs novas saem em `_algo_newurls.txt`; pendências GSC em `_gsc-pendentes.txt`.
   - **i18n mavix soluções**: `algoritmovivo/_dev/build/gen_mavix_solucoes.py` + dict `mavix_i18n_p_solucoes.py` — gera `/<loc>/solucoes/<slug>.html` (8 slugs × en/es/it/pt/fr) a partir das páginas pt-BR de `mavix/public/solucoes/`; faz upgrade da nav reduzida → nav completa da home, injeta switcher/hreflang e reescreve JSON-LD. Links `*/solucoes/*` nos arquivos i18n apontam para `/<loc>/solucoes/` (remap aplicado). Algo equivalente: `gen_algo_solucoes.py` + `algo_i18n_p_solucoes.py` (6 slugs).
   - **pt-PT metas**: após regenerar páginas `/pt/` de qualquer site, rodar `python _ptpt_meta.py --apply` — traduz title/desc/h1/og pro vocabulário pt-PT (automação→automatização, academias→ginásios, atendimento→apoio ao cliente etc.) e deduplica vs pt-BR.
   - **voipsimples (noticias)**: `voipsimples/build/_voip_build.py` regenera o site INTEIRO — drip diário 12:00 UTC no servidor (`/opt/stacks/voipsimples/drip.sh` via cron) publica 1 post/dia do dataset `_voipdata*.py` (gate `publish_count.txt`, NÃO versionar nem deployar). **Nunca editar `public/` direto** — patch no `_voip_build.py` + rodar com `VOIP_PUBLIC=voipsimples\public`, depois deployar `public/` + o build. Posts orfãos (fora do dataset) entram via lista `EXTRA` no build. Deploy do build: scp `_voip_build.py` → `/opt/stacks/voipsimples/build/` (sem `publish_count.txt`).
   - **GSC via API**: `_gsc_submit.py` (PUT sitemaps, scope `webmasters` full), `_gsc_inspect.py` (censo de indexação, scope readonly), `_gsc_sites.py` (lista properties). SA `teste-jambonz-tts@telebrand.iam.gserviceaccount.com` em `.secrets/gcp-indexing.json` — siteOwner em mavix+algo, siteFullUser em noticias.voipsimples.com.br (apex voipsimples.com.br SEM acesso).
3. **Nunca commitar `.env`** — segredos ficam em `F:\projetos_novos\sites\<app>\.env` (local) e `/opt/stacks/<app>/.env` (servidor). Está no `.gitignore`; conferir com `git status` antes de commitar.
4. **Commits em português**, mensagem descrevendo o "porquê" da mudança.

## Referências

- Estado completo do projeto (funil, ads, CAPI, credenciais): `algoritmovivo/_dev/PRD-estado-do-projeto-dez2026.md`
- Expansão Meta/LinkedIn: `algoritmovivo/_dev/PRD-integracao-pixels-meta-linkedin.md`
- Infra do leads-api: `leads/README.md`
