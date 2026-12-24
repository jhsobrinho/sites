# SEO / GEO strategy for VoipSimples Blog

> Generated 2026-12-24 from onboarding profile v18 and playbook 212f827e00b1. Draft until you approve it in onboarding ring 6.

## 1. Product

- Product lines: Artigos; first: Artigos
- Customers: dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA
- What SEO should drive: leads/demo agendada;exposicao de marca
- Main competitor: sem concorrente de negocio direto - site e publicacao editorial; primary market: pt-BR

## 2. Where it stands

- Stage: **Just launched** (confirmed)
- Maturity: Technical L3 (partial evidence); Content L1; Authority L1; AI visibility L3 (partial evidence); Measurement L1
- Weakest area: Authority, Measurement

## 3. Three strategies

1. **Brand entity and AI visibility**:Build the brand entity: sameAs and platform profiles, Own page one for the VoipSimples Blog name
2. **Indexing and cold start**:Draft index submissions: GSC, Bing, IndexNow, Find why pages are not indexed
3. **Measurement and attribution**:Connect GSC and save the first baseline, Start the weekly ops sheet

## 4. 90-day roadmap

| # | When | Action | Pages | Metric | How to measure |
|---|---|---|---|---|---|
| 1 | Weeks 1-2 | **Build the brand entity: sameAs and platform profiles**:Complete sameAs in the homepage Organization markup and align every profile of VoipSimples Blog to the brand fact card; consider Wikidata only if it qualifies | 首页结构化数据、社媒主页 | sameAs 数量;品牌词搜索结果第一页是自己的页数 | schema_lint.py;oracle_check.py |
| 2 | Weeks 1-2 | **Draft index submissions: GSC, Bing, IndexNow**:Draft the sitemap submission and IndexNow push (the user clicks submit), core pages for Artigos first; check the index rate after two weeks | sitemap.xml、核心页 | 已收录页 / sitemap 页 | GSC 页面报告;sitemap_audit.py |
| 4 | Week 1 | **Connect GSC and save the first baseline**:Connect GSC (service account or export) and save a first 28-day baseline: impressions, clicks, query count, brand vs non-brand; weekly ops compares to it | 测量 | 有 28 天基线 | gsc_api.py;monitor.py |
| 3 | Weeks 2-7 | **Cold-start links: directories, launch platforms, communities, partner pages**:List directories, launch platforms and communities dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA use, plus partner and integration pages, and draft each submission or outreach note (the user sends) | 站外:目录、上架平台、合作页 | 引用域数量 | directory_tracker.py;backlink_import.py |
| 5 | Weeks 2-7 | **First core content: 3-5 pieces per product line**:From validated question terms, write 3-5 pieces for Artigos answering what dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA ask before buying, each linking to the product page and leading to 'leads/demo agendada;exposicao de marca' | 博客 / 指南 | 这批页的展示和点击 | GSC 按页过滤,8 周 |
| 7 | Weeks 2-13 | **Start the weekly ops sheet**:Run the weekly ops sheet for VoipSimples Blog: hard alerts, this week's roadmap item, the single pick; four weeks in a row, watching Artigos | 测量 | 运营单期数和已读 | project.py ops weekly |
| 8 | Weeks 3-4 | **Find why pages are not indexed**:After two weeks, group unindexed Artigos pages in the GSC page report by reason (discovered, crawled not indexed, duplicate) and fix each group | 没收录的页 | 已收录页 / sitemap 页 | GSC 页面报告;sitemap_audit.py |
| 9 | Weeks 3-6 | **Comparison and alternative pages**:Build 'VoipSimples Blog vs sem concorrente de negocio direto - site e publicacao editorial' and 'sem concorrente de negocio direto - site e publicacao editorial alternative' pages for Artigos; only verifiable facts; say which dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA situation each fits | 对比页、替代页 | 对比页的非品牌点击和「leads/demo agendada;exposicao de marca」 | GSC + GA4 按页,8 周 |
| 6 | Weeks 4-5 | **Own page one for the VoipSimples Blog name**:Searching the brand should show the site, docs and official profiles on page one; if a namesake takes it, add profiles and a fact page | 首页、社媒主页 | 品牌词第一页自己的结果数 | oracle_check.py;人工搜一次 |

## 5. Metrics for this stage

- 收录:GSC 已收录页数 / sitemap 页数
- 展示:近 28 天展示和查询词数
- 品牌搜索:品牌词展示和点击
- 引用域:引用域数量

## 6. What we are not doing, and why

- You ruled out: nenhum
- 已经做完:让 AI 读得到:llms.txt 和事实一致(signals.has_llms_txt=True)
- 已经做完:先修 {product} 的体检 CRITICAL(health.critical=0)

## 7. Unconfirmed assumptions

- Unknown to the user (unconfirmed): real_competitors

## 8. Follow-up

- Weekly ops sheet: hard alerts > this week's roadmap item > the single pick (`project.py ops weekly`)
- Review the profile monthly and competitors and strategy quarterly; when the product changes, revisit that ring
