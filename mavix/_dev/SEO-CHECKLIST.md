# SEO Técnico & Acompanhamento — Mavi

Documento de referência do que foi implementado, o que falta configurar e como validar.

> **Importante:** o objetivo é uma base técnica correta, acompanhar resultados e melhorar o posicionamento continuamente. **Não garantimos primeira posição no Google.**

---

## 1. O que já está pronto (site estático)

### Infraestrutura de rastreamento
- `robots.txt` — permite rastrear tudo, bloqueia `admin.html` e `assets/`, aponta para o sitemap.
- `sitemap.xml` — lista as páginas públicas (home, soluções, termos, privacidade).
- `404.html` — página de erro personalizada (`noindex`).

### Rastreamento e analytics (LGPD)
- `assets/js/tracking.js` — carrega **GTM** ou **GA4** (com consentimento) e envia eventos:
  - `whatsapp_click`, `telefone_click`, `formulario_enviado`.
- `assets/js/cookies.js` — banner de consentimento (Aceitar/Recusar), requisito da LGPD.
- **Configuração pendente:** preencher os IDs em cada página (`window.MAVI_TRACKING = { gtmId, ga4Id }`).

### SEO on-page (por página)
- `<title>` e `meta description` otimizados.
- `canonical`, `robots`, Open Graph (WhatsApp/Facebook/LinkedIn) e Twitter Card.
- **Google Search Console:** falta colar o código real em `google-site-verification`.
- Dados estruturados **Schema.org (JSON-LD)**: `Organization`, `LocalBusiness`, `WebSite`, `FAQPage`, `Service`, `ItemList`, `BreadcrumbList`, `WebPage`.

### Páginas
- `index.html` (home) — SEO completo + FAQPage + LocalBusiness.
- `termos-uso.html` — Termos de Uso.
- `privacidade.html` — Política de Privacidade (LGPD).
- `solucoes/agente-de-ia.html`
- `solucoes/whatsapp-chatbot.html`
- `solucoes/crm-embarcado.html`
- `solucoes/plataforma-omnichannel.html`

### Desempenho
- HTML semântico, `lang="pt-BR"`, `defer` nos scripts, `preconnect`/`dns-prefetch`.
- Imagens com `width`/`height` (evita CLS) e `loading="lazy"`/`decoding="async"`.
- Formulário com honeypot anti-spam.

### Acompanhamento
- `admin.html` — painel modelo (lê `data/analytics.json`), com KPIs e tabelas.

---

## 2. O que exige contas / configuração externa (você precisa fazer)

| Item | Onde | O que fazer |
|---|---|---|
| GA4 | analytics.google.com | Criar propriedade → colar o `G-XXXX` em `window.MAVI_TRACKING` |
| GTM | tagmanager.google.com | Criar contêiner → colar o `GTM-XXXX` em `window.MAVI_TRACKING` |
| Search Console | search.google.com/search-console | Verificar domínio → colar o código em `google-site-verification` |
| Perfil da Empresa | business.google.com | Criar/confirmar o perfil e manter NAP consistente |

---

## 3. O que exige servidor/hospedagem

- **HTTPS** — ative o certificado SSL no domínio.
- **Redirecionamentos 301** — configure no servidor (ex.: `www` ↔ sem `www`, URLs antigas).
- **Dados reais no painel** — conectar GA4/Search Console via API exige **backend** (credenciais não podem ficar no navegador). O `admin.html` atual é um modelo.
- **Blog administrável / campos editáveis** — exigem um CMS (WordPress, ou um gerador estático com painel). O HTML estático não tem banco de dados.
- **Domínio configurado:** `https://mavix-ai.com.br` já aplicado em `robots.txt`, `sitemap.xml`, `canonical`, Open Graph e JSON-LD (confirme o `www`↔sem `www` e o HTTPS na hospedagem).
- **Dados reais de local** — preencher endereço e geolocalização no `LocalBusiness` (o atual é placeholder de São Paulo).

---

## 4. Checklist de validação antes de publicar

- [ ] `robots.txt` acessível em `/robots.txt`
- [ ] `sitemap.xml` acessível e enviado no Search Console
- [ ] Título, meta description e canonical corretos em cada página
- [ ] JSON-LD válido (testar em `search.google.com/test/rich-results`)
- [ ] Sem links quebrados (testar com ferramenta de crawl)
- [ ] Versão mobile ok (Google mobile-friendly test)
- [ ] PageSpeed Insights / Core Web Vitals (LCP, CLS, INP)
- [ ] HTTPS ativo
- [ ] GA4 e Search Console recebendo dados
- [ ] Conversão de imagem para WebP/AVIF (logo e futuras imagens)
- [ ] URLs amigáveis e sem conteúdo duplicado (canonical correto)

---

## 5. Próximos passos recomendados

1. Criar as demais páginas de serviço (0800 VoIP, SMS, PABX, Voicebot, Discador, Tarefas) seguindo o mesmo template.
2. Criar o **blog** com conteúdo útil e original (guias, dúvidas reais), sem texto genérico para "manipular" o Google.
3. Adicionar **mapa** e área de atendimento no rodapé (SEO local).
4. Converter `logo.png` para **WebP/AVIF** e minificar CSS/JS num build de produção.
5. Conteúdo de **autoridade** e link building: página institucional referenciável + materiais úteis — **sem comprar backlinks**.
