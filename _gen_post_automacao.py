# -*- coding: utf-8 -*-
# Post novo "Automação de WhatsApp: como funciona" — pt-BR/ES/EN, algo + mavix.
# Body nativo por idioma; chrome traduzido via _t/apply_t dos dicts existentes.
import io, os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "algoritmovivo", "_dev", "build")
sys.path.insert(0, B)
import gen_algo_i18n as GA
import gen_mavix_i18n as GM
from i18n_dict import HOME_T as MHOME, BLOGIDX_T as MBLOG

DATE_ISO = "2026-12-24"
READ_MIN = 5

SLUGS = {"pt-BR": "automacao-whatsapp-como-funciona",
         "en": "whatsapp-automation-how-it-works",
         "es": "automatizacion-whatsapp-como-funciona"}

TITLES = {"pt-BR": "Automação de WhatsApp: como funciona (app, API oficial e IA)",
          "en": "WhatsApp automation: how it works (app, official API and AI)",
          "es": "Automatización de WhatsApp: cómo funciona (app, API oficial e IA)"}

DESCS = {"pt-BR": "Como a automação de WhatsApp funciona: app Business, API oficial + IA e integrações — e as regras (opt-in, templates, saída humana) que evitam banimento.",
         "en": "How WhatsApp automation works: Business app, official API + AI and integrations — and the rules (opt-in, templates, human handoff) that prevent bans.",
         "es": "Cómo funciona la automatización de WhatsApp: app Business, API oficial + IA e integraciones — y las reglas (opt-in, plantillas, salida humana) que evitan el baneo."}

CRUMB = {"pt-BR": "Automação de WhatsApp", "en": "WhatsApp automation", "es": "Automatización de WhatsApp"}
DATELOC = {"pt-BR": "24 de dezembro de 2026", "en": "24 December, 2026", "es": "24 de diciembre de 2026"}
READT = {"pt-BR": "%d min de leitura", "en": "%d min read", "es": "%d min de lectura"}
LANG = {"pt-BR": "pt-BR", "en": "en", "es": "es"}
FAQH = {"pt-BR": "Perguntas frequentes", "en": "Frequently asked questions", "es": "Preguntas frecuentes"}

BODY = {
"pt-BR": """
<p>Automatizar o WhatsApp significa responder, qualificar e conduzir o cliente sem depender de alguém olhando a tela — mas existem dois jeitos muito diferentes de fazer isso, e só um deles escala sem risco. A automação de WhatsApp funciona por meio do <strong>app WhatsApp Business</strong> (para o básico) ou da <strong>API oficial do WhatsApp Business</strong> (para fluxos, IA, CRM e disparos em escala) — e a diferença entre os dois define se sua operação cresce ou vira mais um número banido por usar ferramenta não oficial.</p>

<h2>Os caminhos principais</h2>
<ul>
<li><b>App WhatsApp Business (gratuito)</b> — mensagens de saudação, ausência e respostas rápidas. Bom para baixo volume e operação de uma pessoa só; não escala equipe nem integra com nada.</li>
<li><b>API oficial + plataforma de atendimento/IA</b> — fluxos condicionais, transbordo para humano, integração com CRM, planilhas e pagamentos, e agentes de IA que entendem texto, áudio e imagem. É o que permite vários atendentes no mesmo número, fila e histórico.</li>
<li><b>Integrações e orquestração</b> — webhooks e plataformas de automação (Make, n8n ou integrações nativas) disparando avisos de compra, carrinho abandonado ou mudança de etapa no funil, tudo dentro da conversa.</li>
</ul>

<h2>As regras que evitam dor de cabeça</h2>
<ul>
<li><b>Consentimento e opt-out</b>: só envie campanha para quem autorizou — e respeite pedido de parada na hora.</li>
<li><b>Templates aprovados</b>: fora da janela de 24 horas (ou para iniciar conversa via API) só vale mensagem no formato aprovado pela Meta.</li>
<li><b>Saída humana</b>: sempre deixe um caminho claro para falar com atendente — é exigência de boa prática e evita frustrar o cliente.</li>
<li><b>Limite de alucinação em IA</b>: alimente a IA com FAQ e regras objetivas (preço, prazo, promoção) — IA sem contexto inventa resposta, e resposta errada no WhatsApp vira print.</li>
</ul>

<h2>Como começar em 4 passos</h2>
<ol>
<li><b>Defina o objetivo principal</b> — triagem de leads, agendamento, recuperação de carrinho ou suporte. Um fluxo que tenta fazer tudo não faz nada bem.</li>
<li><b>Escolha entre app básico ou API oficial</b> — boa parte das plataformas faz a migração mantendo seu número atual.</li>
<li><b>Desenhe o fluxo curto</b> — palavras-chave, coleta de dados essencial e transbordo humano. O cliente quer resposta, não formulário.</li>
<li><b>Teste cenários reais</b> — áudio, mensagem fora do horário, dúvida ambígua — antes de ligar campanhas.</li>
</ol>

<h2>O que define a rota mais barata e segura</h2>
<p>Três variáveis decidem o custo e a complexidade: o <b>objetivo principal</b> (vendas, agendamento, suporte ou disparos), o <b>volume mensal</b> de conversas e a sua <b>stack atual</b> (CRM, gateway de pagamento, preferência por IA específica ou atendimento por voz). Com isso em mãos dá para montar a rota certa sem pagar pelo que não usa.</p>
""",
"en": """
<p>Automating WhatsApp means answering, qualifying and moving the customer forward without someone glued to a screen — but there are two very different ways to do it, and only one of them scales safely. WhatsApp automation works through the <strong>WhatsApp Business app</strong> (for the basics) or the <strong>official WhatsApp Business API</strong> (for flows, AI, CRM and bulk sends) — and the difference between them decides whether your operation grows or becomes just another number banned for using unofficial tools.</p>

<h2>The main paths</h2>
<ul>
<li><b>WhatsApp Business app (free)</b> — greeting messages, away messages and quick replies. Good for low volume and one-person operations; it doesn't scale a team or integrate with anything.</li>
<li><b>Official API + service/AI platform</b> — conditional flows, human handoff, integration with CRM, spreadsheets and payments, plus AI agents that understand text, audio and images. This is what enables multiple agents on the same number, queues and history.</li>
<li><b>Integrations and orchestration</b> — webhooks and automation platforms (Make, n8n or native integrations) triggering purchase alerts, abandoned-cart nudges or funnel stage changes, all inside the conversation.</li>
</ul>

<h2>The rules that prevent headaches</h2>
<ul>
<li><b>Consent and opt-out</b>: only send campaigns to people who opted in — and honor stop requests immediately.</li>
<li><b>Approved templates</b>: outside the 24-hour window (or to start a conversation via API) only Meta-approved template messages are allowed.</li>
<li><b>Human exit</b>: always leave a clear path to talk to a person — it's best practice and keeps customers from getting stuck.</li>
<li><b>AI hallucination limits</b>: feed the AI an FAQ and objective rules (pricing, deadlines, promotions) — AI without context invents answers, and a wrong answer on WhatsApp becomes a screenshot.</li>
</ul>

<h2>How to start in 4 steps</h2>
<ol>
<li><b>Define the main goal</b> — lead triage, booking, cart recovery or support. A flow that tries to do everything does nothing well.</li>
<li><b>Choose between the basic app or the official API</b> — most platforms handle migration while keeping your current number.</li>
<li><b>Design the short flow</b> — keywords, essential data collection and human handoff. The customer wants an answer, not a form.</li>
<li><b>Test real scenarios</b> — audio messages, off-hours, ambiguous questions — before turning campaigns on.</li>
</ol>

<h2>What decides the cheapest and safest route</h2>
<p>Three variables set the cost and complexity: the <b>main goal</b> (sales, booking, support or broadcasts), the <b>monthly conversation volume</b> and your <b>current stack</b> (CRM, payment gateway, preference for a specific AI or voice support). With those in hand you can build the right route without paying for what you don't use.</p>
""",
"es": """
<p>Automatizar WhatsApp significa responder, calificar y conducir al cliente sin depender de alguien mirando la pantalla — pero hay dos formas muy diferentes de hacerlo, y solo una escala sin riesgo. La automatización de WhatsApp funciona a través de la <strong>app WhatsApp Business</strong> (para lo básico) o de la <strong>API oficial de WhatsApp Business</strong> (para flujos, IA, CRM y envíos masivos) — y la diferencia entre ambas decide si tu operación crece o se convierte en un número más bloqueado por usar herramientas no oficiales.</p>

<h2>Los caminos principales</h2>
<ul>
<li><b>App WhatsApp Business (gratuita)</b> — mensajes de saludo, de ausencia y respuestas rápidas. Buena para bajo volumen y operaciones de una sola persona; no escala equipo ni integra con nada.</li>
<li><b>API oficial + plataforma de atención/IA</b> — flujos condicionales, transferencia a humano, integración con CRM, hojas de cálculo y pagos, y agentes de IA que entienden texto, audio e imagen. Es lo que permite varios agentes en el mismo número, cola e historial.</li>
<li><b>Integraciones y orquestación</b> — webhooks y plataformas de automatización (Make, n8n o integraciones nativas) disparando avisos de compra, carrito abandonado o cambio de etapa en el embudo, todo dentro de la conversación.</li>
</ul>

<h2>Las reglas que evitan dolores de cabeza</h2>
<ul>
<li><b>Consentimiento y opt-out</b>: solo envía campañas a quien lo autorizó — y respeta los pedidos de baja al instante.</li>
<li><b>Plantillas aprobadas</b>: fuera de la ventana de 24 horas (o para iniciar conversación por API) solo valen mensajes en el formato aprobado por Meta.</li>
<li><b>Salida humana</b>: deja siempre un camino claro para hablar con un agente — es buena práctica y evita frustrar al cliente.</li>
<li><b>Límite de alucinación en IA</b>: alimenta la IA con FAQ y reglas objetivas (precio, plazo, promoción) — una IA sin contexto inventa respuestas, y una respuesta equivocada en WhatsApp se convierte en captura de pantalla.</li>
</ul>

<h2>Cómo empezar en 4 pasos</h2>
<ol>
<li><b>Define el objetivo principal</b> — triaje de leads, agendamiento, recuperación de carrito o soporte. Un flujo que intenta hacerlo todo no hace nada bien.</li>
<li><b>Elige entre app básica o API oficial</b> — buena parte de las plataformas hace la migración manteniendo tu número actual.</li>
<li><b>Diseña el flujo corto</b> — palabras clave, recolección de datos esenciales y transferencia a humano. El cliente quiere respuesta, no un formulario.</li>
<li><b>Prueba escenarios reales</b> — audio, mensajes fuera de horario, dudas ambiguas — antes de activar campañas.</li>
</ol>

<h2>Qué define la ruta más barata y segura</h2>
<p>Tres variables deciden el costo y la complejidad: el <b>objetivo principal</b> (ventas, agendamiento, soporte o envíos), el <b>volumen mensual</b> de conversaciones y tu <b>stack actual</b> (CRM, pasarela de pago, preferencia por una IA específica o atención por voz). Con eso en mano se puede montar la ruta correcta sin pagar por lo que no usas.</p>
""",
}

FAQS = {
"pt-BR": [("Posso automatizar o WhatsApp de graça?",
           "Sim, dentro dos limites do app WhatsApp Business: saudação, ausência e respostas rápidas. Para fluxos com IA, CRM e disparos, a via é a API oficial — que tem custo por conversa mais a plataforma."),
          ("Perco meu número se migrar para a API oficial?",
           "Não. A migração mantém o número, o nome e o histórico visível para o cliente — a API oficial é a forma autorizada pela Meta de escalar o atendimento."),
          ("Automação de WhatsApp pode banir meu número?",
           "Com a API oficial e opt-in correto, o risco é baixo. O que bane é disparo em massa por ferramenta não oficial (QR code clonado, extensão) ou campanha para quem não autorizou.")],
"en": [("Can I automate WhatsApp for free?",
        "Yes, within the limits of the WhatsApp Business app: greeting, away and quick replies. For AI flows, CRM and broadcasts, the path is the official API — which has a per-conversation cost plus the platform."),
       ("Do I lose my number if I migrate to the official API?",
        "No. Migration keeps the number, the display name and the history visible to customers — the official API is Meta's authorized way to scale service."),
       ("Can WhatsApp automation get my number banned?",
        "With the official API and proper opt-in, the risk is low. What gets numbers banned is bulk sending through unofficial tools (cloned QR code, extensions) or campaigns to people who never opted in.")],
"es": [("¿Puedo automatizar WhatsApp gratis?",
        "Sí, dentro de los límites de la app WhatsApp Business: saludo, ausencia y respuestas rápidas. Para flujos con IA, CRM y envíos masivos, el camino es la API oficial — que tiene costo por conversación más la plataforma."),
       ("¿Pierdo mi número si migro a la API oficial?",
        "No. La migración mantiene el número, el nombre y el historial visible para el cliente — la API oficial es la forma autorizada por Meta de escalar la atención."),
       ("¿La automatización de WhatsApp puede bloquear mi número?",
        "Con la API oficial y el opt-in correcto, el riesgo es bajo. Lo que bloquea es el envío masivo por herramientas no oficiales (código QR clonado, extensiones) o campañas a quien no autorizó.")],
}

POS = {
"algo": {
 "pt-BR": ("A <b>Algoritmo Vivo</b>, criadora do Mavix, implanta automação de WhatsApp na API oficial com <b>plataforma estável e suporte qualificado e rápido</b> — sem depender de gambiarra que coloca seu número em risco.",
           "Quero um diagnóstico da minha automação"),
 "en": ("<b>Algoritmo Vivo</b>, the company behind Mavix, implements WhatsApp automation on the official API with a <b>stable platform and qualified, fast support</b> — no hacks that put your number at risk.",
        "I want a diagnostic of my automation"),
 "es": ("<b>Algoritmo Vivo</b>, creadora de Mavix, implementa automatización de WhatsApp en la API oficial con <b>plataforma estable y soporte calificado y rápido</b> — sin trucos que ponen tu número en riesgo.",
        "Quiero un diagnóstico de mi automatización")},
"mavix": {
 "pt-BR": ("O <b>Mavix</b> — plataforma da Algoritmo Vivo — entrega tudo isso com <b>plataforma estável e suporte qualificado e rápido</b>: IA no WhatsApp, vários atendentes, CRM e disparos oficiais.",
           "Quero ver o Mavix funcionando"),
 "en": ("<b>Mavix</b> — Algoritmo Vivo's platform — delivers all of this with a <b>stable platform and qualified, fast support</b>: AI on WhatsApp, multiple agents, CRM and official broadcasts.",
        "I want to see Mavix working"),
 "es": ("<b>Mavix</b> — plataforma de Algoritmo Vivo — entrega todo esto con <b>plataforma estable y soporte calificado y rápido</b>: IA en WhatsApp, varios agentes, CRM y envíos oficiales.",
        "Quiero ver Mavix funcionando")},
}

# related: (slug_por_locale, label, small) — slugs existentes em cada site+idioma
REL = {
"algo": {
 "pt-BR": [("api-oficial-vs-baileys.html","API oficial vs. Baileys","Por que gambiarra derruba número"),
           ("templates-meta-whatsapp.html","Templates Meta","Mensagem que a Meta aprova"),
           ("numero-banido-whatsapp.html","Número banido","Como recuperar e prevenir")],
 "en":    [("official-api-vs-baileys.html","Official API vs. Baileys","Why hacks get numbers banned"),
           ("meta-whatsapp-templates.html","Meta templates","Messages Meta approves"),
           ("whatsapp-number-banned.html","Banned number","How to recover and prevent")],
 "es":    [("api-oficial-vs-baileys.html","API oficial vs. Baileys","Por qué los trucos bloquean números"),
           ("plantillas-meta-whatsapp.html","Plantillas Meta","Mensajes que Meta aprueba"),
           ("numero-baneado-whatsapp.html","Número bloqueado","Cómo recuperar y prevenir")]},
"mavix": {
 "pt-BR": [("chatbot-whatsapp-api-oficial.html","Chatbot API oficial","A base segura pra automatizar"),
           ("templates-meta-whatsapp.html","Templates Meta","Mensagem que a Meta aprova"),
           ("numero-banido-whatsapp.html","Número banido","Como recuperar e prevenir")],
 "en":    [("whatsapp-chatbot-official-api.html","Official API chatbot","The safe base to automate"),
           ("meta-whatsapp-templates.html","Meta templates","Messages Meta approves"),
           ("whatsapp-number-banned.html","Banned number","How to recover and prevent")],
 "es":    [("chatbot-whatsapp-api-oficial.html","Chatbot API oficial","La base segura para automatizar"),
           ("templates-meta-whatsapp.html","Plantillas Meta","Mensajes que Meta aprueba"),
           ("numero-baneado-whatsapp.html","Número bloqueado","Cómo recuperar y prevenir")]},
}

SITES = {
"algo": dict(pub=os.path.join(HERE, "algoritmovivo", "public"),
             site="https://algoritmovivo.com.br", tpl="blog/whatsapp-flows.html",
             brand="Algoritmo Vivo"),
"mavix": dict(pub=os.path.join(HERE, "mavix", "public"),
              site="https://mavix-ai.com.br", tpl="blog/whatsapp-flows.html",
              brand="Mavi"),
}

OUT = os.path.join(B, "_post_automacao_newurls.txt")


def url(loc, sk):
    S = SITES[sk]
    return (S["site"] + "/blog/%s.html" % SLUGS[loc]) if loc == "pt-BR" \
        else ("%s/%s/blog/%s.html" % (S["site"], loc, SLUGS[loc]))


def jsonld(sk, loc):
    S = SITES[sk]
    faqs = [{"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS[loc]]
    home_name = "Início" if loc == "pt-BR" else ("Home" if loc == "en" else "Inicio")
    graph = [
      {"@type": "BlogPosting", "@id": url(loc, sk) + "#article",
       "headline": TITLES[loc], "description": DESCS[loc],
       "datePublished": DATE_ISO, "dateModified": DATE_ISO,
       "inLanguage": LANG[loc],
       "author": {"@id": "%s/#organization" % S["site"]},
       "publisher": {"@id": "%s/#organization" % S["site"]},
       "mainEntityOfPage": url(loc, sk),
       "image": "%s/assets/img/og-image.png" % S["site"]},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": home_name,
         "item": S["site"] + ("/" if loc == "pt-BR" else "/%s/" % loc)},
        {"@type": "ListItem", "position": 2, "name": "Blog",
         "item": S["site"] + ("/blog/" if loc == "pt-BR" else "/%s/blog/" % loc)},
        {"@type": "ListItem", "position": 3, "name": CRUMB[loc], "item": url(loc, sk)}]},
      {"@type": "FAQPage", "mainEntity": faqs}]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=2)


def hreflang(sk):
    out = ['<link rel="alternate" hreflang="pt-BR" href="%s" />' % url("pt-BR", sk)]
    for loc in ("en", "es"):
        out.append('<link rel="alternate" hreflang="%s" href="%s" />' % (loc, url(loc, sk)))
    out.append('<link rel="alternate" hreflang="x-default" href="%s" />' % url("pt-BR", sk))
    return "\n  ".join(out)


FL = {"pt-BR": "🇧🇷", "en": "🇺🇸", "es": "🇪🇸", "it": "🇮🇹", "pt": "🇵🇹", "fr": "🇫🇷"}
NM = {"pt-BR": "Português", "en": "English", "es": "Español", "it": "Italiano",
      "pt": "Português (PT)" if True else "", "fr": "Français"}
HL = {"pt-BR": "pt-BR", "en": "en", "es": "es", "it": "it", "pt": "pt-PT", "fr": "fr"}
NM["pt"] = "Português (PT)"


def tgt(l2):
    """destino do switcher: existe -> post do idioma; nao existe -> home do idioma."""
    if l2 in SLUGS:
        return "/blog/%s.html" % SLUGS[l2] if l2 == "pt-BR" else "/%s/blog/%s.html" % (l2, SLUGS[l2])
    return "/" if l2 == "pt-BR" else "/%s/" % l2


def nav_lang(loc):
    parts = ['<span class="nav__lang">']
    for l2 in ("pt-BR", "en", "es", "it", "pt", "fr"):
        if l2 == loc:
            parts.append('<b title="%s">%s</b>' % (NM[l2], FL[l2]))
        else:
            parts.append('<a href="%s" hreflang="%s" title="%s" aria-label="%s">%s</a>'
                         % (tgt(l2), HL[l2], NM[l2], NM[l2], FL[l2]))
    return "".join(parts) + "</span>"


def foot_lang(loc):
    parts = []
    for l2 in ("pt-BR", "en", "es", "it", "pt", "fr"):
        if l2 == loc:
            parts.append('<b>%s %s</b>' % (FL[l2], NM[l2]))
        else:
            parts.append('<a href="%s" hreflang="%s">%s %s</a>' % (tgt(l2), HL[l2], FL[l2], NM[l2]))
    return '<span class="footer__lang">' + " · ".join(parts) + "</span>"


def faq_html(loc):
    q = ['<h2>%s</h2>' % FAQH[loc], '<section class="faq">']
    for q_, a in FAQS[loc]:
        q.append('<details class="faq__item">\n        <summary>%s</summary>\n        <p>%s</p>\n      </details>' % (q_, a))
    q.append('      </section>')
    return "\n      ".join(q)


def build(sk, loc):
    S = SITES[sk]
    h = io.open(os.path.join(S["pub"], S["tpl"]), encoding="utf-8").read()

    h = GA._strip(h)
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]+" href="[^"]*" />', '', h)

    h = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % LANG[loc], h, count=1)
    h = re.sub(r'<title>[^<]*</title>', '<title>%s | %s</title>' % (CRUMB[loc], S["brand"]), h, count=1)
    h = re.sub(r'name="description" content="[^"]*"',
               'name="description" content="%s"' % DESCS[loc], h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*"',
               '<link rel="canonical" href="%s"' % url(loc, sk), h, count=1)
    h = re.sub(r'og:url" content="[^"]*"', 'og:url" content="%s"' % url(loc, sk), h, count=1)
    h = re.sub(r'og:title" content="[^"]*"', 'og:title" content="%s"' % CRUMB[loc], h, count=1)
    h = re.sub(r'og:description" content="[^"]*"', 'og:description" content="%s"' % DESCS[loc], h, count=1)
    h = re.sub(r'twitter:title" content="[^"]*"', 'twitter:title" content="%s"' % CRUMB[loc], h, count=1)
    h = re.sub(r'twitter:description" content="[^"]*"', 'twitter:description" content="%s"' % DESCS[loc], h, count=1)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               '<script type="application/ld+json">\n' + jsonld(sk, loc) + '\n</script>',
               h, count=1, flags=re.S)
    h = h.replace('</head>', '  ' + hreflang(sk) + '\n</head>')

    h = re.sub(r'<span class="current">[^<]*</span>', '<span class="current">%s</span>' % CRUMB[loc], h, count=1)
    h = re.sub(r'<h1>[^<]*</h1>', '<h1>%s</h1>' % TITLES[loc], h, count=1)
    h = re.sub(r'<header class="article-meta">.*?</header>',
               '<header class="article-meta">\n          <time datetime="%s">%s</time>\n          <span>%s</span>\n        </header>'
               % (DATE_ISO, DATELOC[loc], READT[loc] % READ_MIN), h, count=1, flags=re.S)

    # article: body + aside "Sobre" (algo) + FAQ — tudo dentro do <article>
    ASIDE = {
      "algo": {
        "pt-BR": '<aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">\n        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>\n      </aside>',
        "en": '<aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">\n        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">About Algoritmo Vivo</b> — a company specialized in AI automations and omnichannel systems, creator of the Mavix system. From São Luís - MA, Brazil, to the world. Stop losing customers.</p>\n      </aside>',
        "es": '<aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">\n        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre Algoritmo Vivo</b> — empresa especializada en automatizaciones con IA y sistemas omnicanal, creadora del sistema Mavix. De São Luís - MA, de Brasil para el mundo. Deja de perder clientes.</p>\n      </aside>'}}
    inner = BODY[loc]
    if sk in ASIDE:
        inner += "\n      " + ASIDE[sk][loc]
    inner += "\n      " + faq_html(loc) + "\n    "
    h = re.sub(r'(<article[^>]*>).*?(</article>)',
               lambda m: m.group(1) + "\n" + inner + m.group(2),
               h, count=1, flags=re.S)

    pos_text, pos_btn = POS[sk][loc]
    h = re.sub(r'(<aside class="servico-cta">\s*<p>).*?(</p>)',
               lambda m: m.group(1) + pos_text + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r'(<aside class="servico-cta">.*?<a href=")[^"]*(" class="btn btn--primary btn--lg">).*?(</a>)',
               lambda m: m.group(1) + "../lp/whatsapp/" + m.group(2) + pos_btn + m.group(3),
               h, count=1, flags=re.S)

    rel = "".join('<a class="related__link" href="%s"><b>%s</b><small>%s</small></a>\n          '
                  % (s, t, d) for s, t, d in REL[sk][loc])
    h = re.sub(r'<nav class="related">.*?</nav>',
               '<nav class="related">\n          ' + rel + '</nav>', h, count=1, flags=re.S)

    # chrome
    if loc != "pt-BR":
        if sk == "algo":
            h = GA._t(h, [GA.ACHROME_T], loc)
        else:
            h = GM.apply_t(h, MHOME, loc)
            h = GM.apply_t(h, MBLOG, loc)

    # paths: en/es um nivel a mais -> ../ vira ../../ ; depois volta os do locale
    if loc != "pt-BR":
        h = h.replace('href="../', 'href="../../').replace('src="../', 'src="../../')
        h = h.replace('href="../../lp/whatsapp/"', 'href="/%s/lp/whatsapp/"' % loc)
        h = h.replace('href="../../blog/"', 'href="/%s/blog/"' % loc)
        h = h.replace('href="../../en/blog/', 'href="/en/blog/')  # seguranca
        h = h.replace('href="../../es/blog/', 'href="/es/blog/')

    h = re.sub(r'(<a [^>]*nav__cta[^>]*>[^<]*</a>)', r'\1 ' + nav_lang(loc), h, count=1)
    h = re.sub(r'<span class="footer__lang">.*?</span>', foot_lang(loc), h, count=1, flags=re.S)

    rel_out = ("blog/%s.html" % SLUGS[loc]) if loc == "pt-BR" else ("%s/blog/%s.html" % (loc, SLUGS[loc]))
    dest = os.path.join(S["pub"], rel_out)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    io.open(dest, "w", encoding="utf-8", newline="\n").write(h)
    print(sk, loc, "->", rel_out, len(h))
    return url(loc, sk)


if __name__ == "__main__":
    urls = []
    for sk in SITES:
        for loc in ("pt-BR", "en", "es"):
            urls.append(build(sk, loc))
    io.open(OUT, "w", encoding="utf-8").write("\n".join(urls))
    print(len(urls), "urls ->", OUT)
