# -*- coding: utf-8 -*-
"""Injeta secao FAQ (details/summary) + FAQPage JSON-LD nos posts novos."""
import io, json, os

SITES = {
    'algo': {
        'dir': r'F:\projetos_novos\sites\algoritmovivo\public\blog',
        'anchor': '    </article>',           # insere antes
        'label': 'Perguntas frequentes',
        'posts': {
            'vender-pecas-no-whatsapp-com-ia.html': [
                ("A IA consegue identificar a peça só pela foto?",
                 "Na maioria dos casos, sim. A foto é cruzada com o seu catálogo (código, fabricante, aplicação) e a IA confirma marca, modelo, ano e motor com o cliente antes de fechar. Quando a imagem não bate com nenhum item, o atendimento passa para um humano com tudo já organizado."),
                ("Funciona para autopeças pequena, sem sistema caro?",
                 "Sim. O atendimento roda na API oficial do WhatsApp — sem app próprio, sem site novo. O que muda é que quem responde é a IA, que só escala para o vendedor quando precisa."),
                ("O cliente precisa instalar algum aplicativo?",
                 "Não. Ele conversa no WhatsApp que já usa, manda a foto da peça e recebe preço, disponibilidade e opções de entrega na mesma conversa."),
                ("E se a IA não reconhecer a peça?",
                 "O sistema pede outra foto (outro ângulo, etiqueta ou código gravado na peça) e, se ainda assim não identificar, transfere para o atendente humano com o histórico completo — sem o cliente repetir nada."),
            ],
            'cobranca-automatica-para-contadores.html': [
                ("O escritório pode cobrar mensalidade pelo WhatsApp automaticamente?",
                 "Pode. A régua dispara lembretes em D-3, D0, D+3 e D+7 com o boleto ou link de pagamento anexado — e para de cobrar sozinha quando o cliente paga."),
                ("O cliente recebe o boleto direto no WhatsApp?",
                 "Sim. A cobrança chega como mensagem com PDF do boleto ou link de pagamento, junto com o resumo do que está sendo cobrado — sem ele precisar procurar e-mail."),
                ("Cobrar por WhatsApp é invasivo? Dá problema com o cliente?",
                 "Depende da cadência. Com intervalos certos, tom profissional e opt-out disponível, a régua de cobrança é percebida como organização, não como pressão. O consentimento do cliente para contato por WhatsApp deve constar no contrato."),
                ("Dá para vender cobrança automática como serviço para meus clientes?",
                 "Dá — e é o ponto mais interessante. O escritório oferece a régua de cobrança aos próprios clientes (clínicas, comércios, prestadores) como um serviço mensal, usando a mesma infraestrutura."),
            ],
            'automacao-de-marketing-imobiliario.html': [
                ("Em quanto tempo um lead de portal esfria?",
                 "Estudos de velocidade de atendimento apontam que responder em mais de 5 minutos derruba a conversão drasticamente. Com automação, o lead recebe resposta em segundos — inclusive de madrugada e fim de semana."),
                ("A IA agenda a visita sozinha?",
                 "Sim. Ela oferece os horários livres do corretor, confirma com o cliente, registra na agenda e ainda manda lembrete antes da visita — reduzindo o no-show."),
                ("Vale a pena reativar uma base de leads antigos?",
                 "Vale. Leads de meses atrás já estão qualificados e custaram caro para captar. Uma régua de reativação automática recupera parte deles a custo quase zero — e quem respondeu é encaminhado ao corretor."),
                ("A automação substitui o CRM da imobiliária?",
                 "Não — ela alimenta o CRM. Cada conversa, interesse e agendamento é registrado e organizado no funil, sem o corretor digitar nada."),
            ],
            'golpe-atualizacao-falsa-whatsapp.html': [
                ("O WhatsApp pede atualização dentro de uma conversa?",
                 "Nunca. Atualizações do WhatsApp acontecem apenas pela loja oficial do celular (Play Store ou App Store). Qualquer card, botão ou link de 'atualização' recebido em conversa é golpe."),
                ("Cliquei no link. O que fazer agora?",
                 "Desinstale o app baixado, rode a verificação do Play Protect (Android), troque as senhas de banco e e-mail a partir de outro aparelho, revise as sessões em WhatsApp > Aparelhos conectados e avise seus contatos."),
                ("Como saber se meu WhatsApp foi clonado?",
                 "Em WhatsApp > Aparelhos conectados, veja se há sessões que você não reconhece e desconecte todas. Depois ative a verificação em duas etapas (Configurações > Conta > Confirmação em duas etapas)."),
                ("O golpe afeta empresas que usam WhatsApp?",
                 "Sim — e o risco é maior: um funcionário infectado expõe o número comercial inteiro, contatos de clientes e histórico de vendas. A API oficial do WhatsApp Business, usada por plataformas como a Mavi, elimina esse vetor porque não depende de APK instalado no celular."),
            ],
        },
    },
    'mavix': {
        'dir': r'F:\projetos_novos\sites\mavix\public\blog',
        'anchor': '\n\n          </div>\n      </div>\n    </section>',  # fecha servico-prose/container/section
        'label': 'Perguntas frequentes',
        'posts': {
            'vender-pecas-no-whatsapp-com-ia.html': [
                ("A Mavi identifica peça automotiva por foto?",
                 "Sim. A foto enviada pelo cliente é comparada ao seu catálogo e a Mavi confirma a aplicação (marca, modelo, ano, motor) na própria conversa antes de passar preço. Caso não identifique, pede outro ângulo ou transfere ao atendente com o contexto pronto."),
                ("Preciso trocar meu número de WhatsApp?",
                 "Não. A Mavi trabalha na API oficial do WhatsApp sobre o seu número comercial atual — vários atendentes e a IA dividem o mesmo canal."),
                ("Serve para uma autopeças com pouco volume?",
                 "Serve — e é onde mais compensa: a IA segura o atendimento fora do horário e nos picos, quando o balcão está cheio e o telefone toca sem parar."),
                ("Como o cliente recebe a confirmação de entrega?",
                 "Na mesma conversa: a Mavi oferece retirada agendada ou entrega por região, confirma endereço e envia o resumo do pedido — o vendedor só despacha."),
            ],
            'cobranca-automatica-para-contadores.html': [
                ("Como a régua de cobrança funciona na prática?",
                 "A Mavi dispara lembretes automáticos antes e depois do vencimento (D-3, D0, D+3, D+7), com boleto ou link de pagamento na mensagem. Ao identificar o pagamento, a régua para sozinha."),
                ("O cliente do escritório sabe que está falando com uma IA?",
                 "A comunicação é transparente e profissional: a mensagem identifica o escritório e o motivo da cobrança. Cliente que responde pode falar com humano a qualquer momento."),
                ("É permitido cobrar pelo WhatsApp?",
                 "Cobrança de serviço contratado é comunicação legítima — o consentimento para contato por WhatsApp deve estar previsto no contrato de prestação de serviços do escritório."),
                ("Posso oferecer cobrança automática aos meus clientes?",
                 "Pode — escritórios estão empacotando a régua como serviço recorrente para clínicas e comércios clientes, criando uma receita mensal nova a partir da mesma plataforma."),
            ],
            'automacao-de-marketing-imobiliario.html': [
                ("Lead de portal imobiliário responde rápido?",
                 "Só se você for o primeiro. Zap, OLX e VivaReal mandam o mesmo lead para várias imobiliárias — a Mavi responde em segundos, antes do concorrente abrir a notificação."),
                ("A Mavi agenda visita sem intervenção do corretor?",
                 "Agenda. Oferece os horários livres, confirma com o cliente, grava na agenda e manda lembrete automático — o corretor só comparece."),
                ("E os leads frios da base?",
                 "A régua de reativação dispara conversas para leads antigos por perfil de busca. Quem reengaja volta ao funil com o histórico completo para o corretor."),
                ("Integra com meu CRM imobiliário?",
                 "Sim — cada interação vira registro no funil, com origem, interesse e status de agendamento, sem digitação manual."),
            ],
            'golpe-atualizacao-falsa-whatsapp.html': [
                ("Atualização do WhatsApp chega por link na conversa?",
                 "Não — jamais. O WhatsApp só atualiza pela loja oficial do aparelho. Qualquer 'atualize agora' recebido em mensagem é tentativa de golpe com APK malicioso."),
                ("Cliquei e baixei o arquivo. E agora?",
                 "Remova o app instalado, passe a verificação do Play Protect, troque senhas de banco e e-mail usando outro aparelho, encerre sessões desconhecidas em Aparelhos conectados e avise seus contatos."),
                ("Como confirmar se o WhatsApp está seguro?",
                 "Confira Aparelhos conectados em busca de sessões estranhas e ative a verificação em duas etapas em Configurações > Conta."),
                ("Empresas correm mais risco com esse golpe?",
                 "Correm — um funcionário infectado pode comprometer o canal de vendas inteiro e a base de clientes. Plataformas na API oficial, como a Mavi, não dependem de APKs e eliminam esse vetor de ataque."),
            ],
        },
    },
}


def faq_html(label, faqs):
    items = ''.join(
        f'      <details class="faq__item">\n        <summary>{q}</summary>\n        <p>{a}</p>\n      </details>\n'
        for q, a in faqs)
    return (f'      <h2>{label}</h2>\n      <div class="faq">\n{items}      </div>\n')


def faq_ld(faqs):
    graph = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        } for q, a in faqs],
    }
    return '\n<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=2) + '\n</script>'


for site, cfg in SITES.items():
    for slug, faqs in cfg['posts'].items():
        p = os.path.join(cfg['dir'], slug)
        s = io.open(p, encoding='utf-8').read()
        assert 'faq__item' not in s, f'{slug} ja tem faq'
        anchor = cfg['anchor']
        assert s.count(anchor) == 1, f'{slug}: anchor x{s.count(anchor)}'
        block = faq_html(cfg['label'], faqs)
        if site == 'algo':
            s = s.replace(anchor, block + '    </article>')
        else:
            s = s.replace(anchor, '\n' + block + anchor.lstrip('\n'))
        assert s.count('</body>') == 1
        s = s.replace('</body>', faq_ld(faqs) + '\n</body>')
        io.open(p, 'w', encoding='utf-8').write(s)
        print(site, slug, 'OK', len(faqs), 'faqs')
