# Roadmap — SEO + Conversão (dez/2026)

Contexto: campanha OpenAI Ads live (R$40/dia → conversão `lead_created`), 9 LPs por site,
CAPI+pixel com dedup, leads-api separando por `site`/`fonte`/`page`.

## Executado hoje (21/dez)

- [x] 9 LPs/site: genérica + clinicas, advocacia, contabilidade, taxi, vestuario, construcao, farmacias, revendas
- [x] 7 anúncios de nicho relinkados pras LPs de segmento
- [x] Rebrand "De São Luís - MA, do Brasil para o mundo. Pare de perder clientes." (48 arquivos)
- [x] Bug do tracking nas LPs (`#nav` ausente matava main.js) corrigido
- [x] Bing WMT: sitemaps ressubmetidos; IndexNow nas 18 URLs novas
- [x] GSC: 8 URLs na fila prioritária (cota diária esgotada)

## Executado (22/dez)

- [x] Novos segmentos de LP: academias, imobiliarias, educacao, provedores
      — já estavam geradas; faltavam no sitemap → adicionadas, deployadas e IndexNow
- [x] CTAs dos blogs → LP do segmento — auditoria: posts de nicho já apontavam pra LP correta
- [x] Posts de gap de keyword — já existiam nos 2 blogs + sitemap + feed:
      `varios-atendentes-whatsapp`, `disparo-em-massa-whatsapp`, `chatbot-whatsapp-sem-codigo` (+i18n)
- [x] Ferramentas grátis (isca SEO — playbook Huggy/Wati): 6 por site no ar
      `gerador-de-link-whatsapp`, `gerador-de-qr-code-whatsapp`,
      `gerador-de-mensagem-de-cobranca` (régua D-3/D0/D+3/D+7),
      `mensagens-prontas-whatsapp` (70 templates, 7 categorias),
      `gerador-de-mensagem-de-confirmacao` (6 tipos, clínicas),
      `calculadora-de-inadimplencia` (perda/ano + recuperação ~40%)
- [x] GBP: 18 serviços c/ keywords de concorrente + 13 posts publicados (1 por keyword) + logo/capa
- [x] llms.txt nos 2 sites + schema Organization com sameAs/parentOrganization/brand
- [x] IndexNow: 16 URLs novas (4 iscas + 4 LPs de nicho, ×2 sites) — HTTP 200
- [x] Doc `cadastro-diretorios-ia.md` — textos prontos pra Capterra/G2/GetApp (visibilidade em chat de IA)
- [x] Footer "Ferramentas" em 134 páginas (2 sites) + coluna Soluções mavix atualizada
- [x] Port completo algo→mavix com copy reescrita: 17 posts + 4 soluções
      (voicebot, telefonia-voip, integracao-erp, sistemas-clinicas) —
      blog index, feed.xml e sitemap do mavix atualizados
- [x] IndexNow mavix: sitemap completo (67 URLs) — HTTP 200
- [x] ~~Decisão revertida~~ i18n TAMBÉM no mavix: /en/ /es/ /it/ /pt/ com traduções
      próprias das páginas mavix (fonte já reescrita → sem duplicação com o algo).
      4 homes + 4 blog indexes + 12 posts + /es/lp/whatsapp/ = 21 páginas; hreflang + seletor de idioma na nav/footer.

## Em execução

- [ ] Página comparativa (alternativa às plataformas tradicionais)
- [ ] Ad group + anúncio Revendas → `/lp/whatsapp/revendas/`
- [ ] Cadastrar Mavi nos diretórios (G2, Capterra, GetApp) — textos prontos no doc acima

## Travado / backlog

- [ ] Campanha "LATAM + Iberia" (draft no Ads Manager, 7 países) — bloqueada por
      restrição de geo-targeting até a conta acumular spend local ou verificação manual
- [ ] GSC: pedir indexação de `/en/`, LPs restantes, posts novos (cota renova amanhã)
- [ ] Seletor de data no admin.html do leads-api
- [ ] Decidir: duplicar anúncios apontando pra mavix-ai.com.br (A/B de domínio)

## Keywords-alvo (análise dos concorrentes 21/dez)

Todos disputam: atendimento omnichannel, chatbot whatsapp, whatsapp api oficial,
centralizar canais, agente de IA, CRM+whatsapp.

Gaps com página dedicada necessária:
- "gerador de link whatsapp" / "qr code whatsapp" → ferramentas grátis
- "vários atendentes mesmo número whatsapp" → post/solução (Mavi faz isso)
- "disparo em massa whatsapp" → post + seção LP
- "chatbot whatsapp sem código" → post
- "alternativa a {digisac,octadesk,huggy}" → página comparativa
- nichos novos: academia, imobiliária, educação, provedores de internet

## Executado 22/dez (final)
- **GA4 <-> GSC vinculado nos 2** — mavix: p571281285 <-> https://mavix-ai.com.br/ ; algo: p558247122 <-> https://algoritmovivo.com.br/ (relatorios de query organicas no GA4)
- **Mapa GBP (CID 241503756108641541)**: iframe lazy na home + nas 28 LPs com legenda servico+geo
- **NAP canonico** (endereco+tel do GBP) no footer-bar das 172 paginas

- **Pagina comparativa no ar (mavix)** — /blog/mavix-vs-megazap-digisac-octadesk-huggy.html (tabela 4 concorrentes + veredito) e /blog/alternativa-ao-megazap.html. Angulo: mesma API oficial Meta, diferenca e a IA. Bonus da auditoria: Megazap NAO tem sitemap e usa title/meta identicos em todas as paginas - SEO deles e quase zero.

- **GSC Request Indexing (15 URLs)** — mavix: 2 comparativas + 4 iscas + 4 solucoes; algo: 4 iscas. Todas entraram na fila prioritaria de crawl.
- **GA4 eventos** — whatsapp_click/formulario_enviado/lead_capturado disparados e confirmados no Realtime nos 2 sites; marcar como key events quando a lista 'Eventos recentes' atualizar (demora ate ~24h pra aparecer no admin).

- [23/dez] Posts novos nos 2 blogs: vender-pecas-no-whatsapp-com-ia, cobranca-automatica-para-contadores, automacao-de-marketing-imobiliario (copy diferente por site). IndexNow OK. GSC request indexing PENDENTE — cota diaria esgotada, retentar 24/dez.

- [23/dez] Post golpe-atualizacao-falsa-whatsapp nos 2 blogs (alerta seguranca). IndexNow OK. GSC retry amanha (cota).

- [23/dez] Auditoria seo-suite (crawl+site_audit+sitemap nos 2 sites): score 100/100 ambos. Corrigidos: 30 links 404 i18n mavix, es-LP mavix com assets quebrados (../../ -> ../../../), metas com aspas nao escapadas no post golpe, 5+6 LPs orfas (strip segmentos), H1 duplicado i18n, JSON-LD faltando nos blog indexes i18n, 2 links 404 post imobiliario algo. Pendente (WARN, nao-urgente): 79 titles >60c, 21 descs >155c, twitter cards, H1 duplicado nas LPs de nicho.

- [23/dez] Warnings zerados: titles <=60c (keyword+marca), descs 77-155c, twitter cards completos em todas as paginas, H1s de nicho nas LPs dup, 2o h2 nas 12 ferramentas. Resta INFO: semantic-html<10% (estrutural, baixo impacto).

- [x] Google Indexing API: SA `teste-jambonz-tts@telebrand.iam.gserviceaccount.com` (projeto telebrand) como Proprietario nos 2 GSC; chave em `.secrets/gcp-indexing.json`; script `algoritmovivo/_dev/build/indexing-submit.py`; 88+92 URLs submetidas com 200 OK (quota 200/dia esgotada)
- [x] ~~Indexing API retry: mavix/solucoes/agente-de-ia.html~~ — JA INDEXADA (verificado via GSC URL Inspection 23/dez)
- [x] GSC auditoria 23/dez: mavix 12/12 URLs novas indexadas (Indexing API funcionou); algo 7/10 indexadas, 3 solicitadas via Request Indexing (gerador-link, mensagens-prontas, gerador-confirmacao). Removido sitemap invalido `/sitemaps.xml` (submetido em 21/dez com nome errado) das 2 propriedades. Acoes manuais e seguranca: limpas nos 2 sites. Relatorio Paginas do algo segue "em processamento" — rechecado amanha
- [ ] GSC amanha: Request Indexing das 7 URLs novas (posts isca + golpe) quando cota renovar

- [x] Bing WMT URL Submission API (SubmitUrlbatch): API key em `.secrets/bwt-apikey.txt`; 94 URLs mavix + 88 URLs algo submetidas (quota diaria 99->5 e 100->12). Bing so tinha 1 pagina/site indexado; IndexNow: 578 URLs recebidas nas 16h. URL Inspection no post do golpe mostrava "Discovered but not crawled" -> Request Indexing clicado. AI Performance (BETA): 0 citacoes — painel de analytics de citacao em Copilot/parceiros, revisitar depois da indexacao.
- [ ] Bing: acompanhar cobertura (`site:` / BWT URL Inspection) nos proximos dias; algo esta cadastrado como `www.` (canonical e apex) — considerar adicionar propriedade apex se cobertura ficar estranha


- [23/dez] **Rodada de posts em lote (11 x 2 sites)**: 4 taticos (cliente-nao-responde-whatsapp, follow-up-de-orcamento-automatico, recuperar-pedido-abandonado-whatsapp, numero-banido-whatsapp), 4 nichos novos (ia-para-oficinas-mecanicas, ia-para-assistencias-tecnicas, ia-para-clinicas-veterinarias, ia-para-corretoras-de-seguros), 3 golpes (golpe-pix-falso-comprovante, whatsapp-comercial-clonado, golpe-qr-code-falso). Gerados por _gen_batch.py + _postdata.py/_postdata_mavix.py (copies distintas, FAQ+FAQPage, semantic-native). Cards no blog index + sitemap (99+105 urls). IndexNow OK.
- [23/dez] **semantic_html 182/182 >=10%**: divs genericas -> article/section/nav/aside/figure/header (_semantic_fix*.py). Fila semantica resolvida.
- [23/dez] **Pauta editorial estruturada** (`_dev/pautas-seo.md`): formato titulo/KW primaria+secundarias/por-que-agora/serp/angulo/tipo/status — posts escritos+backlog registrados. Post `atendimento-omnichannel` (angulo "como conectar" pra nao canibalizar os 2 existentes) x2 sites.
- [23/dez] **Rodada 2 — nichos FECHADOS 12/12** (7 x 2 sites): ia-para-farmacias, ia-para-transportadoras, ia-para-condominios, ia-para-oticas, ia-para-escolas-de-idiomas, ia-para-moveis-planejados, ia-para-buffets-e-eventos. Index 56+59 cards, sitemaps 107+113. IndexNow 200.
- [24/dez] **Rodada 3 — taticos alta intencao** (4 x 2 sites): selo-verde-whatsapp (requisitos reais OBA), whatsapp-flows (formulario no chat), templates-meta-whatsapp (estrutura que aprova), api-oficial-vs-baileys (risco de banimento). Index 60+63 cards, sitemaps 111+117. IndexNow 200.

### Backlog de temas (restantes, aprovados pra proximas rodadas)
Fonte de verdade: `_dev/pautas-seo.md` (formato pauta). Resumo:

- **Taticos (6)**: mensagem automatica fora de horario, LGPD+whatsapp, limite de mensagens whatsapp business, quantas msgs/dia whatsapp, pesquisa nps pos-atendimento, reativacao de base 90 dias
- **Comparativos mavix (5)**: vs Take Blip, vs Zenvia, vs Chatwoot, vs Twilio, planilha-de-clientes vs CRM
- **Decisao (3)**: ROI de automacao de atendimento, checklist 12 perguntas antes de contratar IA, atendente humano vs IA custo real
- **Integracoes (4)**: whatsapp+google sheets, +nuvemshop, +ifood, +conta azul
- **Gaps fora da pauta**: keywords de categoria-mae sem post-pilar (atendimento automatico whatsapp, automacao whatsapp empresa, plataforma de atendimento whatsapp); marcas concorrentes sem post (respond.io, Kommo, ManyChat)

- [24/dez] **Blog satelite noticias.voipsimples.com.br NO AR** — nicho SaaS/microSaaS (PRD em `_dev/PRD-blog-satelite-backlink.md`). Stack propria `/opt/stacks/voipsimples` (nginx+Traefik), template editorial 100% diferente (classes/paleta/tipografia anti-footprint), 11 posts seed sem links pros nossos sites (exceto 1 citacao contextual a ferramenta gratis, permitida p/ ~post 5+). Gerador: `_voip_build.py` + `_voipdata.py`. DNS de `noticias.` ja apontava direto p/ 94.72.125.233 (sem proxy CF); cert LE emitido apos retry de erro transitorio; 200 em home/posts/feed/sitemap; IndexNow 16 urls -> 202. IndexNow key propria `b3f8a2c7...`.

### Fila operacional pendente
- [x] noticias.voipsimples.com.br: GSC proprio criado (conta perito.holanda@gmail.com, verificacao por arquivo google9970b310d110259d.html) + sitemap.xml submetido → Processado, 16 paginas encontradas
- [x] noticias.voipsimples.com.br: leva 2 de posts (11 novos, 22 total) — ponte pro ICP: CRM, chatbot, multicanal, automacao WhatsApp, metricas atendimento, VoIP, PABX, IA pequenos negocios, API WhatsApp, ferramentas IA, nichos microsaas. 3 links contextuais pros nossos sites (mavix x2, algo x1) — dentro da regra ~1/3 posts do PRD
- [x] voipsimples: monetizacao preparada — ads.txt placeholder, slots AdSense comentados no template, privacidade com clausula de ads (aplicar AdSense na conta perito.holanda ~post 25-30)
- [x] seo-suite onboarding nos 3 sites: workspaces seo-ops/ (perfil + audit + plano 90d aprovados)
- [ ] noticias.voipsimples.com.br: GA4 property separada (criar)
- [ ] noticias.voipsimples.com.br: comecar linkagem contextual p/ nossos sites a partir do ~post 15 (regra §4 do PRD)
- [ ] Indexing API resubmit: 12 URLs novas (8 posts 23/dez + 4 taticos 24/dez) — quota renovada
- [ ] GSC Request Indexing das URLs nao-indexadas quando cota renovar
- [ ] Relatorio Paginas do algo seguia "em processamento" 23/dez — recheck (recalc pos-troca de owner)
- [ ] Cadastrar Mavi em G2/Capterra/GetApp (textos prontos em `_dev/cadastro-diretorios-ia.md`)
- [ ] GA4: marcar whatsapp_click + formulario_enviado como key events
- [ ] Pagina alternativa/comparativa vs concorrentes (extensao: pauta comparativos mavix)
- [ ] Decisao pendente: blog.algoritmovivo.com.br (Vercel/Supabase) — consolidar com 301 ou corrigir RSS vazio + listagem client-side
