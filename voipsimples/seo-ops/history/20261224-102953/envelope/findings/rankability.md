# findings: rankability

1 项发现;文末 envelope-category-v1 注释行为机器回读数据(--resume 依赖,勿删)

| rule_id | severity | affected | title |
|---|---|---|---|
| twitter | INFO | 5/5 | X 卡片缺失/不完整 |

## 明细

### twitter [INFO] 5/5 URL
- description: 命中 5/5 URL(100%);最常见表现: twitter 卡片不完整,缺 twitter:title, twitter:description, twitter:image(Ahrefs X (Twitter) card incomplete)
- recommendation: 补 twitter:card/title/description/image(X 会回落用 og:*,补齐更稳)
- affected_urls(5):
  - https://noticias.voipsimples.com.br/
  - https://noticias.voipsimples.com.br/artigos/o-que-e-saas.html
  - https://noticias.voipsimples.com.br/artigos/o-que-e-microsaas.html
  - https://noticias.voipsimples.com.br/artigos/microsaas-vs-saas.html
  - https://noticias.voipsimples.com.br/artigos/assinatura-vs-licenca.html

<!-- envelope-category-v1 {"name":"rankability","findings":[{"rule_id":"twitter","title":"X 卡片缺失/不完整","severity":"INFO","description":"命中 5/5 URL(100%);最常见表现: twitter 卡片不完整,缺 twitter:title, twitter:description, twitter:image(Ahrefs X (Twitter) card incomplete)","recommendation":"补 twitter:card/title/description/image(X 会回落用 og:*,补齐更稳)","affected_urls":["https://noticias.voipsimples.com.br/","https://noticias.voipsimples.com.br/artigos/o-que-e-saas.html","https://noticias.voipsimples.com.br/artigos/o-que-e-microsaas.html","https://noticias.voipsimples.com.br/artigos/microsaas-vs-saas.html","https://noticias.voipsimples.com.br/artigos/assinatura-vs-licenca.html"],"affected":5}]} -->
