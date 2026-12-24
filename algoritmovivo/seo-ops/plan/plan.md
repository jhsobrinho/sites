# SEO / GEO 方案(https://algoritmovivo.com.br,增长期)

> 生成于 2026-12-24,档案第 18 版;状态 draft。plan.json 的 items 和下面的编号列表是同一份。

## 还没确认的假设(猜测)

- ignore:用户不知道(未确认)

## 按优先级的建议

1. **按产品线扩关键词版图和主题簇**:从 GSC 拉 Mavi - plataforma de atendimento com IA (SaaS) 有展示没点击、排名 8–20 的词,按意图归成主题簇,每簇定一张支柱页和 3–6 张支撑页
   第 1–3 周;看 Mavi - plataforma de atendimento com IA (SaaS) 的非品牌点击,怎么量:GSC 按页面组过滤,8 周。Expand the keyword map and topic clusters per product line
2. **自然流量到「leads/demo agendada;exposicao de marca」的归因**:把「leads/demo agendada;exposicao de marca」按首次落地页和渠道归到页面类,每周运营单按带来转化的页类排优先级
   第 1–2 周;看 每个页面类的自然转化,怎么量:ga4_api.py;ops.py 的 conversions 数据包。Attribute organic traffic to 'leads/demo agendada;exposicao de marca' 对上第 1 环的目标:「leads/demo agendada;exposicao de marca」
3. **对比页和替代页**:给 Mavi - plataforma de atendimento com IA (SaaS) 做「Algoritmo Vivo vs megazap」和「megazap 替代」页,事实只写能核对的,写清适合 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 的哪种情况
   第 3–6 周;看 对比页的非品牌点击和「leads/demo agendada;exposicao de marca」,怎么量:GSC + GA4 按页,8 周。Comparison and alternative pages
4. **内容生产线:brief → 写 → 评分 → 发**:按主题簇排 Mavi - plataforma de atendimento com IA (SaaS) 的内容队列,每篇先出 brief(意图、要回答 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 的哪些问题、链到哪张产品页),过 content_score 再发
   第 4–13 周;看 每月发布篇数;新文 8 周点击,怎么量:content_queue.py;GSC。Content line: brief, write, score, publish
5. **内链:孤儿页和支柱页**:跑链接图,把 Mavi - plataforma de atendimento com IA (SaaS) 的孤儿页接进支柱页,把权重高的页链到「leads/demo agendada;exposicao de marca」相关的产品页
   第 4–5 周;看 孤儿页数;产品页入链数,怎么量:link_graph.py 两次对比。Internal links: orphans and pillars
6. **程序化页面试点(过闸门)**:Mavi - plataforma de atendimento com IA (SaaS)、Solucoes de automacao: chatbot WhatsApp API oficial, agentes de IA, voicebot, telefonia VoIP/PABX, integracao ERP 里有「X 对 Y」「X 用在 Z」这类模式词的,用真实数据做 50–100 页试点,过质量闸门再放量
   第 5–10 周;看 试点页收录率和点击,怎么量:pseo_batch_gate.py;pseo_cohort.py。Programmatic pages pilot (gated)
7. **外链与合作:谁链了 megazap 没链我们**:用 link_intel 找链了 megazap 却没链 Algoritmo Vivo 的站和合作页,按 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 的相关度排,起草外联(用户自己发)
   第 3–10 周;看 引用域数量,怎么量:backlink_import.py 月度对比。Links and partnerships: who links to megazap but not us
8. **下一个市场:Mavi - plataforma de atendimento com IA (SaaS) 先做**:pt-BR primeiro; tambem produzir em es, en, pt-PT, it 之外有量的市场里,先把 Mavi - plataforma de atendimento com IA (SaaS) 的核心页做本地化(不是机翻),hreflang 成簇再扩
   第 6–11 周;看 新市场非品牌点击,怎么量:GSC 按国家;hreflang_cluster.py。Next market, starting with Mavi - plataforma de atendimento com IA (SaaS)
9. **AI 引用监控:pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 会问的问题**:把 pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes 买 Mavi - plataforma de atendimento com IA (SaaS) 之前会问 AI 的 10–30 个问题做成引用面板,每周看 Algoritmo Vivo 和 megazap 谁被引用
   第 2–3 周;看 引用面板命中率;AI 引荐流量,怎么量:citation_panel.py;ai_referral_log.py。AI citation monitoring for questions pessoas juridicas: clinicas, medicos, escritorios de advocacia, escritorios de cobranca, contadores, distribuidoras, qualquer empresa que atende clientes ask
10. **开每周运营单**:每周跑一次 Algoritmo Vivo 的运营单:硬告警、本周路线项、只做这一件;连续 4 期,每期看 Mavi - plataforma de atendimento com IA (SaaS) 的数
   第 1–13 周;看 运营单期数和已读,怎么量:project.py ops weekly。Start the weekly ops sheet

## 不做 / 暂缓

- 你说过不做:nenhum
