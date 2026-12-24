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
   - **Após rodar qualquer gerador de páginas** (`gen_nichos*.py`, `gen_mavix*.py`), rodar `python algoritmovivo/_dev/build/_trim_meta.py` — poda titles>60 e descriptions>155 em todo `mavix/public` (idempotente; `gen_mavix_i18n.py` já chama no final).
3. **Nunca commitar `.env`** — segredos ficam em `F:\projetos_novos\sites\<app>\.env` (local) e `/opt/stacks/<app>/.env` (servidor). Está no `.gitignore`; conferir com `git status` antes de commitar.
4. **Commits em português**, mensagem descrevendo o "porquê" da mudança.

## Referências

- Estado completo do projeto (funil, ads, CAPI, credenciais): `algoritmovivo/_dev/PRD-estado-do-projeto-dez2026.md`
- Expansão Meta/LinkedIn: `algoritmovivo/_dev/PRD-integracao-pixels-meta-linkedin.md`
- Infra do leads-api: `leads/README.md`
