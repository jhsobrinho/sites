# Algoritmo Vivo 的 SEO / GEO 战略书

> 生成于 2026-12-24,依据开局档案第 18 版和打法库 212f827e00b1。这是草稿:开局第 6 环由你确认后才算定稿。

## 1. 产品

- 产品线:Mavi - plataforma de atendimento com IA (SaaS)、Solucoes de automacao: chatbot WhatsApp API oficial, agentes de IA, voicebot, telefonia VoIP/PABX, integracao ERP;最先做:Mavi - plataforma de atendimento com IA (SaaS)
- 主要客户:pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes
- SEO 要带来的结果:leads/demo agendada;exposicao de marca
- 主要竞品:megazap;主市场:pt-BR primeiro; tambem produzir em es, en, pt-PT, it

## 2. 现在在哪

- 产品阶段:**增长期**(你已确认)
- 成熟度:技术 3 级(证据不全);内容 1 级;外链与品牌 1 级;AI 可见度 3 级(证据不全);团队与测量 2 级(证据不全)
- 最该补的一格:内容、外链与品牌

## 3. 三条策略

1. **内容版图与生产线**:按产品线扩关键词版图和主题簇、对比页和替代页、内容生产线:brief → 写 → 评分 → 发、内链:孤儿页和支柱页、程序化页面试点(过闸门)
2. **测量与归因**:自然流量到「leads/demo agendada;exposicao de marca」的归因、开每周运营单
3. **外链与合作**:外链与合作:谁链了 megazap 没链我们

## 4. 90 天路线

| # | 周 | 做什么 | 页面 | 看哪个数 | 怎么量 |
|---|---|---|---|---|---|
| 1 | 第 1–3 周 | **按产品线扩关键词版图和主题簇**:从 GSC 拉 Mavi - plataforma de atendimento com IA (SaaS) 有展示没点击、排名 8–20 的词,按意图归成主题簇,每簇定一张支柱页和 3–6 张支撑页 | 支柱页、支撑页 | Mavi - plataforma de atendimento com IA (SaaS) 的非品牌点击 | GSC 按页面组过滤,8 周 |
| 2 | 第 1–2 周 | **自然流量到「leads/demo agendada;exposicao de marca」的归因**:把「leads/demo agendada;exposicao de marca」按首次落地页和渠道归到页面类,每周运营单按带来转化的页类排优先级 | 测量 | 每个页面类的自然转化 | ga4_api.py;ops.py 的 conversions 数据包 |
| 10 | 第 1–13 周 | **开每周运营单**:每周跑一次 Algoritmo Vivo 的运营单:硬告警、本周路线项、只做这一件;连续 4 期,每期看 Mavi - plataforma de atendimento com IA (SaaS) 的数 | 测量 | 运营单期数和已读 | project.py ops weekly |
| 9 | 第 2–3 周 | **AI 引用监控:pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 会问的问题**:把 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 买 Mavi - plataforma de atendimento com IA (SaaS) 之前会问 AI 的 10–30 个问题做成引用面板,每周看 Algoritmo Vivo 和 megazap 谁被引用 | 被引用的页 | 引用面板命中率;AI 引荐流量 | citation_panel.py;ai_referral_log.py |
| 3 | 第 3–6 周 | **对比页和替代页**:给 Mavi - plataforma de atendimento com IA (SaaS) 做「Algoritmo Vivo vs megazap」和「megazap 替代」页,事实只写能核对的,写清适合 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 的哪种情况 | 对比页、替代页 | 对比页的非品牌点击和「leads/demo agendada;exposicao de marca」 | GSC + GA4 按页,8 周 |
| 7 | 第 3–10 周 | **外链与合作:谁链了 megazap 没链我们**:用 link_intel 找链了 megazap 却没链 Algoritmo Vivo 的站和合作页,按 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 的相关度排,起草外联(用户自己发) | 站外:合作页、资源页 | 引用域数量 | backlink_import.py 月度对比 |
| 4 | 第 4–13 周 | **内容生产线:brief → 写 → 评分 → 发**:按主题簇排 Mavi - plataforma de atendimento com IA (SaaS) 的内容队列,每篇先出 brief(意图、要回答 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 的哪些问题、链到哪张产品页),过 content_score 再发 | 博客 / 指南 | 每月发布篇数;新文 8 周点击 | content_queue.py;GSC |
| 5 | 第 4–5 周 | **内链:孤儿页和支柱页**:跑链接图,把 Mavi - plataforma de atendimento com IA (SaaS) 的孤儿页接进支柱页,把权重高的页链到「leads/demo agendada;exposicao de marca」相关的产品页 | 支柱页、孤儿页 | 孤儿页数;产品页入链数 | link_graph.py 两次对比 |
| 6 | 第 5–10 周 | **程序化页面试点(过闸门)**:Mavi - plataforma de atendimento com IA (SaaS)、Solucoes de automacao: chatbot WhatsApp API oficial, agentes de IA, voicebot, telefonia VoIP/PABX, integracao ERP 里有「X 对 Y」「X 用在 Z」这类模式词的,用真实数据做 50–100 页试点,过质量闸门再放量 | 程序化页面 | 试点页收录率和点击 | pseo_batch_gate.py;pseo_cohort.py |
| 8 | 第 6–11 周 | **下一个市场:Mavi - plataforma de atendimento com IA (SaaS) 先做**:pt-BR primeiro; tambem produzir em es, en, pt-PT, it 之外有量的市场里,先把 Mavi - plataforma de atendimento com IA (SaaS) 的核心页做本地化(不是机翻),hreflang 成簇再扩 | 多语言核心页 | 新市场非品牌点击 | GSC 按国家;hreflang_cluster.py |

## 5. 这个阶段看哪些数

- 非品牌点击:GSC 非品牌点击,按产品线分
- 自然转化:GA4 organic 的转化(开局第 1 环定的那个)
- AI 引用:AI 引荐流量和引用面板命中率

## 6. 不做什么,为什么

- 你说过不做:nenhum
- 已经做完:先修 {product} 的体检 CRITICAL(health.critical=0)

## 7. 还没确认的假设

- 用户不知道(未确认):ignore

## 8. 怎么跟进

- 每周运营单:硬告警 > 本周路线项 > 只做这一件(`project.py ops weekly`)
- 每月核一次档案,每季度重看竞品和策略;产品变了回到对应那一环
