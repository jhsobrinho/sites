# Mavi — Site (mavix-ai.com.br)

Site institucional da Mavi: plataforma de atendimento com IA, CRM embarcado e omnichannel.

## Estrutura

```
index.html                Home / landing page
termos-uso.html           Termos de Uso
privacidade.html          Política de Privacidade (LGPD)
404.html                  Página de erro
admin.html                Painel de resultados (lê data/analytics.json)
robots.txt                Controle de rastreamento
sitemap.xml               Sitemap
database.sql              Esquema de banco OPCIONAL (não é necessário para rodar)
SEO-CHECKLIST.md          Documentação de SEO e validação
assets/
  css/style.min.css       Estilo (minificado)
  js/main.min.js          Interações (minificado)
  js/tracking.min.js      GA4/GTM + eventos (minificado)
  js/cookies.min.js       Consentimento de cookies/LGPD (minificado)
  img/logo.png            Logomarca
data/analytics.json       Dados de exemplo do painel
solucoes/*.html           Páginas individuais de serviço
build/minify.cjs          Script de build (regenera os .min)
```

## Como testar localmente

Basta abrir o arquivo `index.html` no navegador (duplo clique). Não precisa de servidor nem banco de dados.

## Como publicar

### Opção A — Hospedagem tradicional (cPanel/Hostinger)
1. Envie todos os arquivos para a pasta `public_html` do domínio `mavix-ai.com.br`.
2. Ative o **HTTPS/SSL** no painel da hospedagem.
3. Configure o redirecionamento `www` ↔ sem `www` (301).

### Opção B — Vercel / Netlify (grátis)
1. Arraste a pasta para o painel (ou conecte o repositório Git).
2. O domínio `mavix-ai.com.br` é apontado via DNS (registros A/CNAME).
3. HTTPS é automático.

## O que configurar após publicar

1. **GA4** — crie a propriedade e preencha o ID em `window.MAVI_TRACKING` (está em cada página HTML).
2. **GTM** (opcional) — idem.
3. **Google Search Console** — verifique o domínio e cole o código em `google-site-verification`.
4. **Perfil da Empresa no Google** — confirme o perfil e mantenha NAP consistente.

> Detalhes completos em `SEO-CHECKLIST.md`.

## Rebuild (regenerar arquivos minificados)

```bash
node build/minify.cjs
```

Depois atualize as referências `.min` nos HTML (ou rode o build completo).

## Observações

- O site é **100% estático** — não há backend. O formulário é uma simulação (front-end).
- O `database.sql` é **opcional**: serve apenas se você quiser capturar leads/eventos num backend.
- O painel `admin.html` mostra dados de exemplo; para dados reais, conecte GA4/Search Console via API (requer backend).
