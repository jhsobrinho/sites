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

## Em execução

- [ ] Novos segmentos de LP: academias, imobiliarias, educacao, provedores
      (lacuna vs. Digisac, que cobre 14 segmentos)
- [ ] CTAs dos blogs → LP do segmento (posts hoje apontam pra `#contato`)
- [ ] Ferramentas grátis (isca SEO — playbook Huggy/Wati):
      `/ferramentas/gerador-de-link-whatsapp/` (link + QR code)
- [ ] Posts de gap de keyword:
      "vários atendentes no mesmo WhatsApp", "disparo em massa WhatsApp",
      "chatbot WhatsApp sem código"
- [ ] Página comparativa (alternativa às plataformas tradicionais)
- [ ] Ad group + anúncio Revendas → `/lp/whatsapp/revendas/`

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
