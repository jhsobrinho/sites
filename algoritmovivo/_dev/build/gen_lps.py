#!/usr/bin/env python3
"""Gera LPs segmentadas /lp/whatsapp/<nicho>/ a partir do template base."""
import io, os, re

BASE = os.path.join(os.path.dirname(__file__), "..", "..", "public", "lp", "whatsapp", "index.html")
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "lp", "whatsapp")

SEG = {
 "clinicas": dict(
  nome="Clínica Saúde+", biz="sua clínica",
  h1='<span class="grad">Quantos pacientes</span> você perdeu hoje?',
  title="Quantos pacientes você perdeu hoje? — IA no WhatsApp da sua clínica | Algoritmo Vivo",
  desc="IA que confirma, remarca e agenda consultas no WhatsApp da sua clínica 24h — reduz faltas e libera a recepção. API oficial, no ar em dias.",
  sub="Paciente que espera resposta desmarca ou procura outra clínica. Nossa IA confirma, remarca e agenda sozinha — <strong>24h por dia, no seu número, com a API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20na%20minha%20cl%C3%ADnica",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20cl%C3%ADnica",
  demo_foot="→ remarcação registrada e recepção avisada automaticamente",
  msgs=[
   ('in','14:02','Olá, Maria! 👋 Passando para confirmar sua consulta de amanhã às 14h com a Dra. Paula. Responda 1 para confirmar ou 2 para remarcar.'),
   ('out','14:03','Oi! Preciso remarcar, surgiu um imprevisto 😕'),
   ('in','14:03','Sem problema! Temos estes horários livres: quarta 10h, quinta 15h30 ou sexta 9h. Qual prefere?'),
   ('out','14:04','Quinta 15h30'),
   ('in','14:04','Pronto! ✅ Remarcado para quinta-feira às 15h30. Já avisei a recepção. Até lá!'),
   ('sys',None,'Remarcação registrada → recepção notificada automaticamente'),
  ],
  pains=[
   ('⏱️','Faltas e desmarques sem substituição','Cada consulta vazia é horário perdido e faturamento a menos. A IA confirma antes e repreenche a agenda com a fila de espera.'),
   ('🌙','Paciente agenda quando a recepção está fechada','Noite e fim de semana concentram os pedidos de consulta. Quem não responde na hora perde o paciente.'),
   ('📉','Recepção afogada em WhatsApp','Confirmação, remarcação, endereço, convênio — a IA tira o repetitivo da equipe e sobra tempo pra quem precisa de humano.'),
  ],
 ),
 "advocacia": dict(
  nome="Alves & Souza Advogados", biz="seu escritório",
  h1='<span class="grad">Quantos casos</span> você perdeu hoje?',
  title="Quantos casos você perdeu hoje? — IA no WhatsApp do escritório | Algoritmo Vivo",
  desc="IA que faz triagem de casos e agenda consultas no WhatsApp do seu escritório 24h — inclusive fora do expediente. API oficial, no ar em dias.",
  sub="Cliente com causa urgente não espera até amanhã. Nossa IA faz a triagem, qualifica o caso e agenda a consulta sozinha — <strong>24h por dia, no seu número, com a API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20no%20meu%20escrit%C3%B3rio",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20meu%20escrit%C3%B3rio",
  demo_foot="→ caso triado e consulta agendada automaticamente",
  msgs=[
   ('in','21:47','Boa noite! Recebemos sua mensagem. Sou a assistente do escritório. Posso ajudar com: 1) Novo caso 2) Andamento de processo 3) Falar com advogado. O que precisa?'),
   ('out','21:47','Fui demitido hoje, quero ver meus direitos'),
   ('in','21:48','Entendi — trabalhista. Perguntas rápidas pra agilizar: há quanto tempo trabalhava e recebeu aviso ou verbas?'),
   ('out','21:49','3 anos, não pagaram nada'),
   ('in','21:49','Anotado! ✅ O Dr. Alves pode te atender amanhã 10h ou 15h30. Qual prefere? Deixo tudo registrado pra ele.'),
   ('sys',None,'Triagem salva → consulta agendada → escritório notificado'),
  ],
  pains=[
   ('⏱️','Caso urgente chega fora do expediente','Demissão, prisão, acidente — quem precisa de advogado às 22h não espera. A IA tria e agenda na hora.'),
   ('🌙','Triagem manual consome o dia do advogado','A IA coleta os fatos, classifica a área e entrega o resumo pronto — você só entra na conversa que vale.'),
   ('📉','Lead sem follow-up esfria','Cliente que não recebe retorno liga pro concorrente. A IA responde em segundos e mantém o caso quente.'),
  ],
 ),
 "contabilidade": dict(
  nome="Contábil Prisma", biz="seu escritório contábil",
  h1='<span class="grad">Quantos clientes</span> cobrando retorno hoje?',
  title="Cliente cobrando retorno? — IA no WhatsApp da contabilidade | Algoritmo Vivo",
  desc="IA que responde clientes, organiza pedidos de documentos e agenda calls no WhatsApp do escritório 24h — API oficial, no ar em dias.",
  sub="Cliente que cobra retorno no WhatsApp quer resposta na hora — senão troca de contador. Nossa IA responde, organiza os pedidos e agenda sozinha — <strong>24h por dia, API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20no%20meu%20escrit%C3%B3rio%20cont%C3%A1bil",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20contabilidade",
  demo_foot="→ documento solicitado e cliente atualizado automaticamente",
  msgs=[
   ('in','09:15','Olá! Sou a assistente da Contábil Prisma. Seu DAS de dezembro já está disponível — quer que eu envie o PDF aqui?'),
   ('out','09:16','Quero sim! E preciso mudar o CNAE, como faço?'),
   ('in','09:16','DAS a caminho! ✅ Sobre o CNAE: é rápido, fazemos por aqui. Me passa o CNPJ que já abro o chamado com a equipe.'),
   ('out','09:17','12.345.678/0001-90'),
   ('in','09:17','Perfeito! ✅ Chamado #1042 aberto — o responsável te retorna ainda hoje com o passo a passo. Mais algo?'),
   ('sys',None,'Documento enviado → chamado aberto → equipe notificada'),
  ],
  pains=[
   ('⏱️','Cliente cobrando retorno no vácuo','Guia, certidão, dúvida de folha — cada pendência sem resposta desgasta a conta. A IA responde e registra na hora.'),
   ('🌙','Picos de DAS e IR atolam a equipe','Nos fechamentos e no IR, o volume dobra. A IA absorve o repetitivo e a equipe foca no técnico.'),
   ('📉','Cliente insatisfeito troca de contador','Atendimento lento é o motivo nº1 de churn em contabilidade. Resposta instantânea retém a carteira.'),
  ],
 ),
 "taxi": dict(
  nome="Táxi Central", biz="sua empresa de táxi",
  h1='<span class="grad">Quantas corridas</span> você perdeu hoje?',
  title="Quantas corridas você perdeu hoje? — IA no WhatsApp do táxi | Algoritmo Vivo",
  desc="IA que recebe, agenda e despacha corridas no WhatsApp 24h — aeroporto, agendada, corrida na hora. API oficial, no ar em dias.",
  sub="Passageiro que chama e não tem resposta pega outro táxi ou app. Nossa IA recebe o pedido, agenda e despacha sozinha — <strong>24h por dia, no seu número, com a API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20na%20minha%20empresa%20de%20t%C3%A1xi",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20empresa%20de%20t%C3%A1xi",
  demo_foot="→ corrida agendada e motorista despachado automaticamente",
  msgs=[
   ('in','05:38','Bom dia! Táxi Central. Pra onde vamos? Me passa o endereço de embarque e destino que já te confirmo.'),
   ('out','05:39','Aeroporto, saindo do Altos do Calhau às 6h30'),
   ('in','05:39','Fechado! ✅ Corrida agendada: hoje 6h30, Altos do Calhau → Aeroporto. Motorista José, Fiat Cronos prata. Confirmar?'),
   ('out','05:40','Confirma!'),
   ('in','05:40','Agendada! 🚕 O motorista te chama aqui 10min antes. Bom voo!'),
   ('sys',None,'Corrida agendada → despachada → passageiro confirmado'),
  ],
  pains=[
   ('⏱️','Corrida perdida fora do expediente','Aeroporto 5h da manhã, madrugada de fim de semana — é onde a margem está. A IA agenda sem ninguém acordado.'),
   ('🌙','Despacho manual no WhatsApp não escala','Um atendente, um carro por vez. A IA registra, confirma e despacha várias corridas ao mesmo tempo.'),
   ('📉','Passageiro sem confirmação chama concorrente','Se demora pra responder, ele já está no app. Resposta em segundos segura a corrida.'),
  ],
 ),
 "vestuario": dict(
  nome="Loja Veste Bem", biz="sua loja",
  h1='<span class="grad">Quantas vendas</span> você perdeu hoje?',
  title="Quantas vendas você perdeu hoje? — IA no WhatsApp da loja | Algoritmo Vivo",
  desc="IA que responde preço, tamanho e disponibilidade e reserva a peça no WhatsApp 24h — API oficial, no ar em dias.",
  sub="Cliente que pergunta preço e fica no vácuo compra na concorrência. Nossa IA responde na hora, informa estoque e reserva a peça — <strong>24h por dia, API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20na%20minha%20loja",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20loja",
  demo_foot="→ peça reservada e cliente avisado automaticamente",
  msgs=[
   ('in','19:22','Oiê! Veste Bem. Vi que você curtiu a peça da vitrine — quer que eu veja tamanho e preço?'),
   ('out','19:22','Tem o vestido midi verde no M? Quanto tá?'),
   ('in','19:23','Temos! ✅ Vestido midi verde, M — R$189,90 ou 3x sem juros. Últimas 2 unidades. Quer que eu reserve pra retirar amanhã?'),
   ('out','19:23','Reserva sim!'),
   ('in','19:24','Reservado até amanhã 21h no seu nome! 🛍️ Só chegar no balcão. Te espero!'),
   ('sys',None,'Reserva registrada → equipe notificada → cliente confirmado'),
  ],
  pains=[
   ('⏱️','Pergunta de preço sem resposta = venda perdida','"Quanto tá?" no vácuo é cliente no concorrente. A IA responde preço, tamanho e estoque na hora.'),
   ('🌙','Cliente compra à noite, loja dorme','Muita decisão de compra acontece depois das 18h. A IA vende e reserva enquanto a loja está fechada.'),
   ('📉','Equipe presa no WhatsApp em vez de vender','Vendedor respondendo "tem M?" não vende no salão. A IA assume a fila digital.'),
  ],
 ),
 "construcao": dict(
  nome="Depósito São José", biz="sua loja de materiais",
  h1='<span class="grad">Quantos orçamentos</span> você perdeu hoje?',
  title="Quantos orçamentos você perdeu hoje? — IA no WhatsApp | Algoritmo Vivo",
  desc="IA que cota materiais e agenda entregas no WhatsApp 24h — pedreiro, obra e cliente final respondidos na hora. API oficial.",
  sub="Pedreiro que manda lista de material quer cotação na hora — senão fecha com outro depósito. Nossa IA cota, confirma e agenda a entrega sozinha — <strong>24h, API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20na%20minha%20loja%20de%20materiais",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20loja%20de%20materiais",
  demo_foot="→ orçamento enviado e entrega agendada automaticamente",
  msgs=[
   ('in','07:11','Bom dia! Depósito São José. Manda a lista de material que eu já te passo o orçamento.'),
   ('out','07:12','50 saco de cimento, 2 milheiro de tijolo, 10m areia média'),
   ('in','07:13','Orçamento na mão! 🧱 Cimento R$1.749,50 · Tijolo R$1.180 · Areia R$420 — total R$3.349,50 com entrega. Fecha?'),
   ('out','07:14','Fecha, entrega amanhã cedo'),
   ('in','07:14','Fechado! ✅ Entrega agendada amanhã primeiro horário. Nota sai junto. Precisando, é só chamar!'),
   ('sys',None,'Pedido registrado → entrega agendada → caixa notificado'),
  ],
  pains=[
   ('⏱️','Orçamento demorado perde a obra','Quem demora pra cotar perde pro depósito vizinho. A IA cota na hora, mesmo com a equipe no balcão.'),
   ('🌙','Pedreiro pede às 6h, depósito abre às 7h30','O primeiro orçamento do dia vence. A IA atende antes do portão abrir.'),
   ('📉','Vendedor no telefone, WhatsApp parado','Cada funcionário só atende um canal. A IA segura a fila digital sem contratar ninguém.'),
  ],
 ),
 "revendas": dict(
  nome="Revenda Auto Sul", biz="sua revenda",
  h1='<span class="grad">Quantos clientes</span> você perdeu hoje?',
  title="Quantos clientes você perdeu hoje? — IA no WhatsApp da revenda | Algoritmo Vivo",
  desc="Cliente da OLX esfria em 5 minutos: a IA responde em segundos, qualifica e agenda o test drive no WhatsApp da sua revenda 24h — API oficial.",
  sub="O comprador manda mensagem pra 5 lojas e fecha com quem responde primeiro. Nossa IA responde em segundos, qualifica o cliente e agenda a visita sozinha — <strong>24h por dia, API oficial</strong>.",
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20na%20minha%20revenda",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20revenda",
  demo_foot="→ cliente qualificado e test drive agendado automaticamente",
  msgs=[
   ('in','21:12','Olá! Revenda Auto Sul. Vi seu interesse no Corolla XEi 2021 — quer que eu passe mais detalhes e agende uma visita?'),
   ('out','21:12','Tem entrada? Aceita meu carro na troca?'),
   ('in','21:13','Aceita sim! ✅ Passamos o valor dele na avaliação. Pra agilizar: qual a faixa de entrada e a cidade? Agendo o test drive quando quiser.'),
   ('out','21:14','Uns 20 mil, sou de Maringá'),
   ('in','21:14','Perfeito! ✅ Sábado 10h ou 14h funciona? A gente já avalia seu carro e você sai de Corolla. Qual prefere?'),
   ('sys',None,'Cliente qualificado → visita agendada → vendedor notificado'),
  ],
  pains=[
   ('⏱️','Cliente de anúncio esfria em minutos','Quem viu o carro na OLX mandou mensagem pra 5 lojas — fecha com quem responde primeiro. A IA responde em segundos, sempre.'),
   ('🌙','Comprador pesquisa à noite e no domingo','A decisão acontece fora do horário da loja. A IA qualifica e agenda a visita enquanto a concorrência dorme.'),
   ('📉','Vendedor perde o dia no "tem entrada?"','A IA faz a triagem (entrada, troca, faixa) e entrega o cliente pronto pra visita — o time vende em vez de digitar.'),
  ],
 ),
 "farmacias": dict(
  nome="Farmácia Farma+", biz="sua farmácia",
  h1='<span class="grad">Quantos clientes</span> você perdeu hoje?',
  title="Quantos clientes você perdeu hoje? — IA no WhatsApp da farmácia | Algoritmo Vivo",
  desc="IA que informa disponibilidade, tira dúvidas e agenda delivery no WhatsApp 24h — API oficial, no ar em dias.",
  sub='Cliente que pergunta "tem o remédio?" precisa de resposta rápida — é saúde e é urgência. Nossa IA consulta disponibilidade e agenda o delivery sozinha — <strong>24h, API oficial</strong>.',
  wa="Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando%20na%20minha%20farm%C3%A1cia",
  wa_offer="Quero%20a%20condi%C3%A7%C3%A3o%20piloto%20para%20minha%20farm%C3%A1cia",
  demo_foot="→ pedido separado e delivery agendado automaticamente",
  msgs=[
   ('in','20:31','Olá! Farmácia Farma+. Me diz o medicamento que eu já confiro pra você.'),
   ('out','20:31','Tem Losartana 50mg?'),
   ('in','20:32','Temos sim! ✅ Losartana 50mg, caixa com 30 — R$12,90 genérico ou R$28,40 de referência. Quer delivery ou retirada?'),
   ('out','20:33','Delivery, por favor'),
   ('in','20:33','Perfeito! 🛵 Sai em até 40min. Me confirma o endereço que já separo. Qualquer dúvida com o farmacêutico, é só pedir aqui.'),
   ('sys',None,'Pedido separado → delivery agendado → balcão notificado'),
  ],
  pains=[
   ('⏱️','"Tem o remédio?" sem resposta perde o cliente','Medicamento é urgência — sem resposta, ele vai na próxima farmácia do mapa. A IA confere e responde na hora.'),
   ('🌙','Plantão noturno sobrecarrega o balcão','WhatsApp bombando e farmacêutico no guichê. A IA informa disponibilidade e agenda delivery sozinha.'),
   ('📉','Cliente fiel some pro delivery concorrente','Quem compra remédio todo mês vale muito. Resposta rápida + delivery fideliza a carteira.'),
  ],
 ),
}

def esc(s):
    return s.replace("'", "\\'") if False else s

def build(slug, d, base):
    html = base
    # caminho assets: ../../ -> ../../../
    html = html.replace('href="../../', 'href="../../../').replace('src="../../', 'src="../../../')
    html = html.replace("alt=\"Logo da Algoritmo Vivo\"", "alt=\"Logo da Algoritmo Vivo\"")
    # head/meta
    html = re.sub(r'<title>.*?</title>', f'<title>{d["title"]}</title>', html, count=1)
    html = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{d["desc"]}"', html, count=1)
    html = html.replace('https://algoritmovivo.com.br/lp/whatsapp/', f'https://algoritmovivo.com.br/lp/whatsapp/{slug}/')
    h1_plain = re.sub(r'<[^>]+>', '', d['h1'])
    html = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{h1_plain}"', html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*"', f'<meta property="og:description" content="{d["desc"]}"', html, count=1)
    html = re.sub(r'"name": "Quantos clientes você perdeu hoje\?"', '"name": "%s"' % h1_plain, html, count=1)
    # hero
    html = html.replace('<span class="badge"><span class="badge__dot"></span> Atendimento com IA no WhatsApp</span>',
                        '<span class="badge"><span class="badge__dot"></span> IA no WhatsApp para ' + d['biz'] + '</span>')
    html = re.sub(r'<h1 class="hero__title">.*?</h1>', f'<h1 class="hero__title">{d["h1"]}</h1>', html, count=1)
    html = re.sub(r'<p class="hero__sub">.*?</p>', f'<p class="hero__sub">{d["sub"]}</p>', html, count=1)
    # wa links: 4 textos distintos -> textos do nicho
    html = html.replace('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20de%20WhatsApp%20funcionando%20na%20minha%20empresa', 'text='+d['wa'])
    html = html.replace('text=Quero%20ver%20a%20automa%C3%A7%C3%A3o%20funcionando"', 'text='+d['wa']+'"')
    html = html.replace('text=Quero%20saber%20da%20condi%C3%A7%C3%A3o%20piloto%20de%20implanta%C3%A7%C3%A3o', 'text='+d['wa_offer'])
    from urllib.parse import quote
    diag_biz = d['biz'].replace('sua ', 'da minha ', 1).replace('seu ', 'do meu ', 1)
    html = html.replace('text=Quero%20um%20diagn%C3%B3stico%20gratuito%20do%20meu%20atendimento',
                        'text=' + quote('Quero um diagnóstico gratuito ' + diag_biz))
    # demo head
    html = html.replace('<b>Clínica Saúde+</b>', f'<b>{d["nome"]}</b>')
    html = html.replace('→ remarcação registrada e recepção avisada automaticamente', d['demo_foot'])
    # demo msgs
    msgs_js = ",\n".join(
        "        { c: '%s', %stxt: '%s' }" % (c, ("t: '%s', " % t) if t else "", txt.replace("'", "\\'"))
        for c, t, txt in d['msgs'])
    html = re.sub(r"var msgs = \[.*?\];", "var msgs = [\n" + msgs_js + "\n      ];", html, count=1, flags=re.S)
    # pains
    old_pains = re.findall(r'<article class="card">\s*<span class="card__icon">([^<]+)</span>\s*<h3>([^<]+)</h3>\s*<p>([^<]+)</p>', html)
    for i, (icon, t, p) in enumerate(old_pains[:3]):
        ni, nt, np_ = d['pains'][i]
        html = html.replace(
            f'<span class="card__icon">{icon}</span>\n            <h3>{t}</h3>\n            <p>{p}</p>',
            f'<span class="card__icon">{ni}</span>\n            <h3>{nt}</h3>\n            <p>{np_}</p>', 1)
    return html

def biz_o(d):
    return 'a ' + d['biz'] if d['biz'].startswith('s') else d['biz']

base = io.open(BASE, encoding='utf-8').read()
for slug, d in SEG.items():
    out = build(slug, d, base)
    dest = os.path.join(OUT, slug, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    io.open(dest, 'w', encoding='utf-8', newline='\n').write(out)
    print(slug, len(out))
print('done')
