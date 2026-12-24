# PRD — Blog satélite (terceiro domínio)

**Objetivo:** publicação editorial independente, em domínio próprio, que cite naturalmente
`algoritmovivo.com.br` e `mavix-ai.com.br` — gerando backlinks contextuais, diversidade de
domínios de referência e um novo ativo de audiência.

**Status:** draft — aguardando decisões de nome/nicho (§1)

---

## 0. Aviso estratégico (ler antes)

1. **Domínio novo vale ~zero em autoridade.** Backlink de um site sem tráfego nem histórico
   passa pouco sinal. O blog precisa de SEO próprio pra virar ativo — não é "registrar domínio
   e linkar". Orçamento real: ~3-6 meses de conteúdo constante pra começar a contar.
2. **Footprint mata o propósito.** Se for detectável que o blog existe só pra linkar pros
   nossos sites (mesmo servidor, mesmo template, mesma conta GA4, 100% dos links outbound
   pros 2 domínios), o Google classifica como link scheme e *desvaloriza ou ignora* —
   no pior caso, prejudica os sites-alvo em vez de ajudar.
3. **A versão honesta desse projeto é uma publicação de verdade:** tema próprio, leitor
   próprio, fontes externas variadas — e citações contextuais aos nossos produtos quando
   fizer sentido editorial. Esse formato passa na leitura algorítmica E no manual review.

Se a intenção for apenas "mais links apontando", alternativas mais baratas que um blog
satélite: guest posts em blogs de terceiros, citações em diretórios (G2/Capterra já
planejados), parcerias de conteúdo, digital PR. O blog satélite só compensa se for
tratado como publicação real.

---

## 1. Decisões pendentes (travar antes de codar)

| # | Decisão | Opções / recomendação |
|---|---|---|
| 1.1 | **Nome/domínio** | Não pode conter "mavix", "algoritmo", "mavi" — marca editorial nova. Sugestão de família: nome genérico de nicho (ex.: `pequenonegocio.digital`, `vendamais.blog`, `guiaatendimento.com.br`). Verificar disponibilidade + registro com dados corretos (não whois falso). |
| 1.2 | **Nicho editorial** | Recomendado: **"tecnologia e gestão para pequenos negócios"** — guarda-chuva amplo que justifica falar de WhatsApp, vendas, automação, IA, ferramentas, golpes — e atrai o mesmo público das LPs sem ser 1:1 com os produtos. Alternativas: blog de nicho vertical (ex.: gestão de clínicas e serviços), blog local (negócios em São Luís/MA). |
| 1.3 | **Identidade/autoria** | Redação editorial sob marca própria ("equipe X") ou persona autoral. Precisa de página Sobre real, política de privacidade, contato — sinais de site legítimo. |
| 1.4 | **Stack** | Recomendado manter padrão do monorepo: **HTML estático + gerador Python** (mesmo workflow de `_post_templates`), MAS com **template HTML/CSS visualmente e estruturalmente diferente** — classes, layout, tipografia próprios (anti-footprint). Alternativa: WordPress num host separado (mais credível como "blog independente", mas adiciona manutenção/segurança). |
| 1.5 | **Hospedagem** | **Host/IP diferente** do nginx atual (`94.72.125.233`) — idealmente outro provedor (Cloudflare Pages, Netlify, Vercel, Hostinger). Mesmo IP/C-block entre os 3 sites é o fingerprint mais barato de detectar. |
| 1.6 | **Analytics/Search** | GA4 e GSC em **propriedade/conta separada** (não a mesma property dos 2 sites). IndexNow com key própria. |

---

## 2. Requisitos funcionais

### 2.1 Estrutura mínima de site legítimo
- Home com posts recentes + categorias
- `/sobre`, `/contato`, `/politica-de-privacidade`, `/termos` — requisito de site real
- Páginas de autor/redação (mesmo que "equipe editorial")
- Categorias reais: 3-5 (ver §3)
- Blog index com paginação ou listagem completa
- RSS feed funcional (o blog Vercel descoberto tem feed vazio — não repetir o erro)

### 2.2 Conteúdo
- Cada post: 800-1500 palavras, FAQ com FAQPage JSON-LD, imagem og, tags semânticas
  nativas (mesmo rigor técnico dos 2 sites — article/nav/time/section)
- **Regra de ouro de linkagem:** máx. ~1 link contextual pros nossos domínios a cada
  2-3 posts; e o blog linka **mais fontes externas neutras** (Meta docs, Sebrae, gov.br,
  veículos) do que pros nossos sites. Razão: padrão natural de citação.
- Links sempre **contextuais** (dentro do texto, anchor descritivo variado) —
  nunca em footer/sidebar/blogroll ("sites parceiros" é assinatura clássica de PBN).

### 2.3 SEO técnico (mesmo padrão dos 2 sites)
- sitemap.xml, robots.txt (bots de IA liberados), canonical, OG/Twitter cards
- Schema: BlogPosting + Breadcrumb + Organization própria (entidade nova, **sem** sameAs
  pros nossos domínios — seria declarar a relação pro Google)
- IndexNow + GSC próprios; performance (mesmo patamar: HTML estático, sem frameworks pesados)

---

## 3. Estratégia de conteúdo

### Pilares sugeridos (nicho "tecnologia p/ pequenos negócios")
1. **Atendimento e vendas** — WhatsApp, follow-up, canais → *contexto natural pra citar
   posts dos 2 blogs e as LPs como "ferramenta"*
2. **Ferramentas e gestão** — planilhas, sistemas, organização → *contexto pra citar as
   6 ferramentas grátis (geradores, calculadora) — links altamente naturais*
3. **Segurança digital** — golpes, clonagem, proteção → *encaixa a série de golpes*
4. **IA na prática** — o que IA faz hoje em pequena empresa → *contexto pros posts de nicho
   e soluções*

### Tipos de post que justificam link natural
- **Review/round-up:** "7 ferramentas grátis de WhatsApp pra pequena empresa" → linka
  geradores (ativos reais, não advertorial)
- **How-to com referência:** "como montar follow-up de orçamento" → cita o post detalhado
  como fonte ("a Algoritmo Vivo detalhou a cadência D+1/D+3/D+7")
- **Comparativo de mercado:** cita Mavix junto com 3-4 concorrentes reais (Take Blip,
  Zenvia...) — link pro nosso site no meio de links pra concorrentes = padrão natural
- **Newsletter/curadoria:** "o que rolou em automação de atendimento" → cita nossos
  posts como fonte entre outros

### Cadência
- Lançamento: 8-12 posts no dia 1 (site não nasce vazio)
- Contínuo: 2-4 posts/semana até atingir tração; depois sustentável
- Reuso inteligente: pautas-seo.md tem ~18 temas no backlog que podem ser reescritos
  com ângulo diferente pro satélite (não cópia — canibalismo/duplicate content)

---

## 4. Estratégia de links (a parte sensível)

| Regra | Por quê |
|---|---|
| Âncoras variadas e naturais ("esse guia da Algoritmo Vivo", "a ferramenta X", nome da marca) | Exact-match repetido ("automação whatsapp") é assinatura de manipulação |
| Links contextuais dentro do corpo | Footer/sidebar/blogroll = padrão PBN |
| Linkar páginas internas (posts, ferramentas) mais que home | Distribuição natural de PageRank |
| Mix dofollow/nofollow | 100% dofollow pros mesmos 2 domínios é anômalo |
| Linkar MUITO mais fontes externas neutras | Um site que só cita 2 domínios é transparente |
| Os 2 sites NÃO linkam de volta | Link recíproco A↔B em escala é o footprint mais clássico |
| Não interlinkar algo↔mavix em massa (pelo mesmo motivo) | Já são irmãos visíveis; satélite não deve reforçar triangulação |

**Targets prioritários pros backlinks (em ordem):**
1. Ferramentas grátis (6×2) — link mais natural possível ("usei essa calculadora")
2. Posts de nicho/táticos — citados como fonte
3. LPs de segmento — em contexto "se você quer X pronto, existe Y"
4. Home — só quando o assunto for a empresa em si

---

## 5. Anti-footprint (checklist técnico)

- [ ] Host/IP diferente dos 2 sites (outro provedor ideal)
- [ ] Template HTML/CSS próprio — classes, layout, fontes distintos
- [ ] GA4 property separada; sem GTM/tag compartilhada
- [ ] GSC proprietário separado (não a SA jambonz)
- [ ] Sem Organization schema com sameAs/parentOrganization pros nossos domínios
- [ ] Sem menção "Algoritmo Vivo/Mavi" no footer/legal — marca editorial independente
- [ ] Registro de domínio: dados corretos (privacidade whois ok; dados falsos não)
- [ ] Não copiar HTML/prose dos posts existentes — rewrite de ângulo, não republicação
- [ ] Sem indexação cruzada: satélite não entra no sitemap/robots dos 2 sites e vice-versa

---

## 6. Métricas de sucesso

| Métrica | Meta realista |
|---|---|
| Indexação | 100% das páginas em 30 dias |
| Tráfego próprio | impressões GSC >0 em 60 dias (site novo, nicho competitivo) |
| Links colocados | 10-20 links contextuais pros 2 sites em 90 dias |
| Efeito nos alvos | aumento de referring domains no GSC/Ahrefs-free de ambos |
| Backlinks externos recebidos pelo satélite | ≥1 orgânico (sinal de publicação real) |

---

## 7. Fases

**Fase 0 — decisões (agora):** nome/domínio, nicho, host, stack → §1
**Fase 1 — setup:** domínio + host + template próprio + páginas institucionais +
GSC/GA4/IndexNow separados
**Fase 2 — seed:** 8-12 posts de lançamento (3 por pilar) — sem nenhum link pros nossos
sites nos primeiros ~2 posts publicados (site "vive" antes de "citar")
**Fase 3 — operação:** 2-4 posts/semana; primeiro link contextual a partir do ~post 5;
regra de linkagem §4 aplicada
**Fase 4 — avaliação (60-90 dias):** GSC próprio + referring domains dos alvos;
decidir escala ou pivotar

---

## 8. Riscos

| Risco | Mitigação |
|---|---|
| Google desvaloriza os links (padrão detectado) | §4+§5 inteiras — publicação real, não link farm |
| Custo de manter 3º site de conteúdo | Gerador reaproveita workflow; pautas do backlog |
| Blog não indexa/não cresce → links valem pouco | Métricas §6 com checkpoint 60-90 dias |
| Associação negativa se descoberto | Manter qualidade editorial real; site que se sustenta sozinho |
| Canibalizar keywords dos 2 blogs | Ângulos diferentes por pauta; satélite mira queries adjacentes |
