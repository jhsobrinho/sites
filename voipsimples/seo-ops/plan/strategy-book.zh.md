# VoipSimples Blog 的 SEO / GEO 战略书

> 生成于 2026-12-24,依据开局档案第 18 版和打法库 212f827e00b1。这是草稿:开局第 6 环由你确认后才算定稿。

## 1. 产品

- 产品线:Artigos;最先做:Artigos
- 主要客户:dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA
- SEO 要带来的结果:leads/demo agendada;exposicao de marca
- 主要竞品:sem concorrente de negocio direto - site e publicacao editorial;主市场:pt-BR

## 2. 现在在哪

- 产品阶段:**刚上线**(你已确认)
- 成熟度:技术 3 级(证据不全);内容 1 级;外链与品牌 1 级;AI 可见度 3 级(证据不全);团队与测量 1 级
- 最该补的一格:外链与品牌、团队与测量

## 3. 三条策略

1. **品牌实体与 AI 可见度**:建品牌实体档案:sameAs、各平台主页、搜 VoipSimples Blog 时第一页都是自己的
2. **收录与冷启动**:起草收录提交:GSC、Bing、IndexNow、查没收录的原因
3. **测量与归因**:接 GSC,存第一份基线、开每周运营单

## 4. 90 天路线

| # | 周 | 做什么 | 页面 | 看哪个数 | 怎么量 |
|---|---|---|---|---|---|
| 1 | 第 1–2 周 | **建品牌实体档案:sameAs、各平台主页**:在首页 Organization 结构化数据里写全 sameAs,把 VoipSimples Blog 的各平台主页名称和简介统一成品牌事实卡;符合收录条件再考虑 Wikidata | 首页结构化数据、社媒主页 | sameAs 数量;品牌词搜索结果第一页是自己的页数 | schema_lint.py;oracle_check.py |
| 2 | 第 1–2 周 | **起草收录提交:GSC、Bing、IndexNow**:起草 sitemap 提交和 IndexNow 推送(用户自己点提交),先推 Artigos 的核心页;两周后看收录率 | sitemap.xml、核心页 | 已收录页 / sitemap 页 | GSC 页面报告;sitemap_audit.py |
| 4 | 第 1 周 | **接 GSC,存第一份基线**:接上 GSC(服务账号或导出),存第一份 28 天基线:展示、点击、查询词数、品牌词和非品牌词分开;之后每周运营单和它比 | 测量 | 有 28 天基线 | gsc_api.py;monitor.py |
| 3 | 第 2–7 周 | **冷启动外链:目录、上架平台、社区、合作页**:列 dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA 常去的目录、产品上架平台和社区,以及和 VoipSimples Blog 有集成或合作的公司页面,逐个起草提交或外联稿(用户自己发) | 站外:目录、上架平台、合作页 | 引用域数量 | directory_tracker.py;backlink_import.py |
| 5 | 第 2–7 周 | **第一批核心内容:每条产品线 3–5 篇**:按需求验证的问题词,给 Artigos 先写 3–5 篇回答 dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA 买之前常问的问题的内容,每篇链回产品页、导向「leads/demo agendada;exposicao de marca」 | 博客 / 指南 | 这批页的展示和点击 | GSC 按页过滤,8 周 |
| 7 | 第 2–13 周 | **开每周运营单**:每周跑一次 VoipSimples Blog 的运营单:硬告警、本周路线项、只做这一件;连续 4 期,每期看 Artigos 的数 | 测量 | 运营单期数和已读 | project.py ops weekly |
| 8 | 第 3–4 周 | **查没收录的原因**:两周后看 GSC 页面报告里没收录的 Artigos 页,按原因(已发现未编入、已抓取未编入、重复)分组处理 | 没收录的页 | 已收录页 / sitemap 页 | GSC 页面报告;sitemap_audit.py |
| 9 | 第 3–6 周 | **对比页和替代页**:给 Artigos 做「VoipSimples Blog vs sem concorrente de negocio direto - site e publicacao editorial」和「sem concorrente de negocio direto - site e publicacao editorial 替代」页,事实只写能核对的,写清适合 dono de pequeno negocio pesquisando saas, whatsapp, automacao com IA 的哪种情况 | 对比页、替代页 | 对比页的非品牌点击和「leads/demo agendada;exposicao de marca」 | GSC + GA4 按页,8 周 |
| 6 | 第 4–5 周 | **搜 VoipSimples Blog 时第一页都是自己的**:搜品牌名时第一页应是官网、文档、各平台主页;被别的同名东西占了就补主页和事实页 | 首页、社媒主页 | 品牌词第一页自己的结果数 | oracle_check.py;人工搜一次 |

## 5. 这个阶段看哪些数

- 收录:GSC 已收录页数 / sitemap 页数
- 展示:近 28 天展示和查询词数
- 品牌搜索:品牌词展示和点击
- 引用域:引用域数量

## 6. 不做什么,为什么

- 你说过不做:nenhum
- 已经做完:让 AI 读得到:llms.txt 和事实一致(signals.has_llms_txt=True)
- 已经做完:先修 {product} 的体检 CRITICAL(health.critical=0)

## 7. 还没确认的假设

- 用户不知道(未确认):real_competitors

## 8. 怎么跟进

- 每周运营单:硬告警 > 本周路线项 > 只做这一件(`project.py ops weekly`)
- 每月核一次档案,每季度重看竞品和策略;产品变了回到对应那一环
