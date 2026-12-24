# -*- coding: utf-8 -*-
# Gera a mae LP FR /fr/lp/whatsapp/ a partir da mae EN.
import io, os, re

HERE = os.path.dirname(__file__)
PUB = os.path.join(HERE, "..", "..", "public")
SRC = os.path.join(PUB, "en", "lp", "whatsapp", "index.html")
DST = os.path.join(PUB, "fr", "lp", "whatsapp", "index.html")

h = io.open(SRC, encoding="utf-8").read()

# --- head/meta ---
h = h.replace('<html lang="en"', '<html lang="fr"')
h = h.replace('https://mavix-ai.com.br/en/lp/whatsapp/', 'https://mavix-ai.com.br/fr/lp/whatsapp/')
h = re.sub(r'(<link rel="canonical" href="https://mavix-ai\.com\.br/fr/lp/whatsapp/" />)\n.*?(<link rel="alternate" hreflang="x-default" href="[^"]*" />)',
           r'\1\n'
           '  <link rel="alternate" hreflang="pt-BR" href="https://mavix-ai.com.br/lp/whatsapp/" />\n'
           '  <link rel="alternate" hreflang="en" href="https://mavix-ai.com.br/en/lp/whatsapp/" />\n'
           '  <link rel="alternate" hreflang="es" href="https://mavix-ai.com.br/es/lp/whatsapp/" />\n'
           '  <link rel="alternate" hreflang="it" href="https://mavix-ai.com.br/it/lp/whatsapp/" />\n'
           '  <link rel="alternate" hreflang="pt-PT" href="https://mavix-ai.com.br/pt/lp/whatsapp/" />\n'
           '  <link rel="alternate" hreflang="fr" href="https://mavix-ai.com.br/fr/lp/whatsapp/" />\n'
           r'  \2', h, count=1, flags=re.S)
h = h.replace('og:locale" content="en_US"', 'og:locale" content="fr_FR"')
h = h.replace('"inLanguage": "en"', '"inLanguage": "fr"')
h = h.replace('<title>How many customers did you lose today? | Mavi</title>',
              '<title>Combien de clients avez-vous perdu aujourd\u2019hui ? | Mavi</title>')
h = h.replace('content="AI that answers, qualifies and schedules on your WhatsApp 24/7 — official API, live in days. Watch the live demo."',
              'content="Une IA qui r\u00e9pond, qualifie et prend rendez-vous sur votre WhatsApp 24/7 — API officielle, en ligne en quelques jours. Regardez la d\u00e9mo en direct."')
h = h.replace('content="AI that answers, qualifies and schedules on your WhatsApp 24/7 — official API, live in days."',
              'content="Une IA qui r\u00e9pond, qualifie et prend rendez-vous sur votre WhatsApp 24/7 — API officielle, en ligne en quelques jours."')
h = h.replace('content="How many customers did you lose today?"',
              'content="Combien de clients avez-vous perdu aujourd\u2019hui ?"')
h = h.replace('"name": "How many customers did you lose today?"',
              '"name": "Combien de clients avez-vous perdu aujourd\u2019hui ?"')
h = h.replace('"name": "Automated AI customer service on WhatsApp"',
              '"name": "Service client automatis\u00e9 avec IA sur WhatsApp"')

# --- nav ---
h = re.sub(r'<span class="nav__lang">.*?</span>',
           '<span class="nav__lang">'
           '<a href="/" hreflang="pt-BR" title="Portugu\u00eas" aria-label="Portugu\u00eas">\U0001f1e7\U0001f1f7</a>'
           '<a href="/en/" hreflang="en" title="English" aria-label="English">\U0001f1fa\U0001f1f8</a>'
           '<a href="/es/" hreflang="es" title="Espa\u00f1ol" aria-label="Espa\u00f1ol">\U0001f1ea\U0001f1f8</a>'
           '<a href="/it/" hreflang="it" title="Italiano" aria-label="Italiano">\U0001f1ee\U0001f1f9</a>'
           '<a href="/pt/" hreflang="pt-PT" title="Portugu\u00eas" aria-label="Portugu\u00eas">\U0001f1f5\U0001f1f9</a>'
           '<b title="Fran\u00e7ais" aria-label="Fran\u00e7ais">\U0001f1eb\U0001f1f7</b>'
           '</span>', h, count=1, flags=re.S)
h = h.replace('>See demo</a>', '>Voir la d\u00e9mo</a>')

# --- wa texts ---
h = h.replace('text=I%20want%20to%20see%20the%20WhatsApp%20automation%20working%20in%20my%20business',
              'text=Je%20veux%20voir%20l%27automatisation%20WhatsApp%20fonctionner%20dans%20mon%20entreprise')
h = h.replace('text=I%20want%20to%20see%20it%20working', 'text=Je%20veux%20la%20voir%20fonctionner')
h = h.replace('text=I%20want%20to%20know%20about%20the%20pilot%20implementation%20offer',
              'text=Je%20veux%20conna%C3%AEtre%20l%27offre%20pilote%20d%27impl%C3%A9mentation')
h = h.replace('text=I%20want%20a%20free%20diagnosis%20of%20my%20customer%20service',
              'text=Je%20veux%20un%20diagnostic%20gratuit%20de%20mon%20service%20client')

# --- body strings ---
R = [
 ("AI customer service on WhatsApp", "Service client IA sur WhatsApp"),
 ('<span class="grad">How many customers</span> did you lose today?', '<span class="grad">Combien de clients</span> avez-vous perdu aujourd\u2019hui ?'),
 ("Every unanswered message is money walking to a competitor. Our AI answers, qualifies and schedules on its own — <strong>24/7, on your number, with the official API</strong>. No extra headcount.",
  "Chaque message sans r\u00e9ponse, c\u2019est de l\u2019argent qui part chez le concurrent. Notre IA r\u00e9pond, qualifie et prend rendez-vous toute seule — <strong>24/7, sur votre num\u00e9ro, avec l\u2019API officielle</strong>. Sans recruter personne."),
 ("I want to see it working in my business →", "Je veux la voir fonctionner dans mon entreprise →"),
 ("<strong>Official API</strong> zero ban risk", "<strong>API officielle</strong> z\u00e9ro risque de blocage"),
 ("<strong>24/7</strong> including overnight", "<strong>24/7</strong> m\u00eame la nuit"),
 ("<strong>In days</strong> live, not months", "<strong>En quelques jours</strong> en ligne, pas en mois"),
 ("Health+ Clinic", "Clinique Sant\u00e9+"),
 ("WhatsApp Business · online", "WhatsApp Business · en ligne"),
 ("→ reschedule logged and front desk notified automatically", "→ changement enregistr\u00e9 et accueil pr\u00e9venu automatiquement"),
 ("The invisible cost", "Le co\u00fbt invisible"),
 ("WhatsApp doesn't wait — and neither does the customer", "WhatsApp n\u2019attend pas — et le client non plus"),
 ("While your team answers one, three more are left hanging. And whoever waits, goes looking for a competitor.",
  "Pendant que votre \u00e9quipe r\u00e9pond \u00e0 un client, trois autres attendent. Et celui qui attend part voir le concurrent."),
 ("Slow replies kill the sale", "La lenteur tue la vente"),
 ("A customer who sends a message wants an answer now. A few minutes of waiting and they're already talking to another business.",
  "Un client qui envoie un message veut une r\u00e9ponse maintenant. Quelques minutes d\u2019attente et il parle d\u00e9j\u00e0 \u00e0 un autre commerce."),
 ("Much of it arrives after hours", "Une bonne partie arrive hors des horaires"),
 ("Night, weekend, holiday — when nobody's checking the phone. That's exactly when many buying decisions happen.",
  "Nuit, week-end, jours f\u00e9ri\u00e9s — quand personne ne regarde le t\u00e9l\u00e9phone. C\u2019est exactement le moment o\u00f9 beaucoup de d\u00e9cisions d\u2019achat se prennent."),
 ("Teams don't scale with demand", "Les \u00e9quipes ne suivent pas la demande"),
 ("Every message spike means more people — or more lost customers. AI answers everyone at once, at no extra cost.",
  "Chaque pic de messages demande plus de monde — ou plus de clients perdus. L\u2019IA r\u00e9pond \u00e0 tous en m\u00eame temps, sans co\u00fbt suppl\u00e9mentaire."),
 ("How it works", "Comment \u00e7a marche"),
 ("Live in days, without changing your number", "En ligne en quelques jours, sans changer de num\u00e9ro"),
 ("<b>We connect your WhatsApp</b>", "<b>Nous connectons votre WhatsApp</b>"),
 ("Activation on Meta's official API — your current number, zero ban risk.", "Activation sur l\u2019API officielle de Meta — votre num\u00e9ro actuel, z\u00e9ro risque de blocage."),
 ("<b>The AI learns your business</b>", "<b>L\u2019IA apprend votre entreprise</b>"),
 ("We train it on your services, pricing, schedule and your company's tone of voice.", "Nous l\u2019entra\u00eenons sur vos services, vos prix, votre agenda et le ton de votre entreprise."),
 ("<b>It answers, you sell</b>", "<b>Elle r\u00e9pond, vous vendez</b>"),
 ("Responds, qualifies, schedules — and hands off to a human only when needed, with full context.", "Elle r\u00e9pond, qualifie, prend rendez-vous — et passe \u00e0 un humain seulement quand il le faut, avec tout le contexte."),
 ("Pilot program", "Programme pilote"),
 ("Special launch offer", "Offre sp\u00e9ciale de lancement"),
 ("We're building a pilot cohort of guided implementations: setup led by the people who built the platform, fine-tuning of your service flow and <strong>special commercial terms for the first customers</strong> — no lock-in.",
  "Nous formons une cohorte pilote d\u2019impl\u00e9mentations guid\u00e9es : configuration men\u00e9e par ceux qui ont construit la plateforme, r\u00e9glage fin de votre flux de service et <strong>conditions commerciales sp\u00e9ciales pour les premiers clients</strong> — sans engagement."),
 ("I want the pilot offer →", "Je veux l\u2019offre pilote →"),
 ("Common questions", "Questions fr\u00e9quentes"),
 ("Before you ask", "Avant que vous ne demandiez"),
 ("What if the bot answers wrong?", "Et si le bot r\u00e9pond mal ?"),
 ("The AI is trained on your business information and only answers within what was configured. When something goes off-script — or the customer asks for a human — it hands the conversation to your team with the full history. Nothing is lost.",
  "L\u2019IA est entra\u00een\u00e9e sur les informations de votre entreprise et ne r\u00e9pond que dans le cadre configur\u00e9. Quand quelque chose sort du script — ou que le client demande un humain — elle passe la conversation \u00e0 votre \u00e9quipe avec tout l\u2019historique. Rien n\u2019est perdu."),
 ("Do I need to change my WhatsApp number?", "Dois-je changer de num\u00e9ro WhatsApp ?"),
 ("No. Setup happens on your current number, through Meta's official API. Your customers keep talking to the same contact as always.",
  "Non. La configuration se fait sur votre num\u00e9ro actuel, via l\u2019API officielle de Meta. Vos clients continuent \u00e0 parler au m\u00eame contact que toujours."),
 ("How long until it's live?", "En combien de temps est-ce en ligne ?"),
 ("Days, not months. API activation, flow setup and AI training are guided by our team — you watch everything working before going live.",
  "Des jours, pas des mois. Activation de l\u2019API, configuration des flux et entra\u00eenement de l\u2019IA sont guid\u00e9s par notre \u00e9quipe — vous voyez tout fonctionner avant la mise en ligne."),
 ("How much does it cost?", "Combien \u00e7a co\u00fbte ?"),
 ("It depends on the size of your operation and what you want to automate. That's why the first step is a free, no-strings diagnosis: we analyze your service and show what AI solves and how much it costs — straight up.",
  "\u00c7a d\u00e9pend de la taille de votre op\u00e9ration et de ce que vous voulez automatiser. C\u2019est pourquoi la premi\u00e8re \u00e9tape est un diagnostic gratuit et sans engagement : nous analysons votre service et montrons ce que l\u2019IA r\u00e9sout et combien \u00e7a co\u00fbte — franchement."),
 ("Is it safe? Can my number get banned?", "C\u2019est s\u00fbr ? Mon num\u00e9ro peut \u00eatre bloqu\u00e9 ?"),
 ("We work exclusively with WhatsApp's official API (Meta) — the authorized way to automate. Unlike QR-code workarounds and extensions, your number stays protected and compliant.",
  "Nous travaillons exclusivement avec l\u2019API officielle de WhatsApp (Meta) — la voie autoris\u00e9e pour automatiser. Contrairement aux contournements par QR code et extensions, votre num\u00e9ro reste prot\u00e9g\u00e9 et conforme."),
 ("Stop losing customers to slow replies.", "Arr\u00eatez de perdre des clients par lenteur."),
 ("Send us a \"show me\" on WhatsApp and watch the AI answer live — or book a free diagnosis of your customer service.",
  "Envoyez-nous un \u00ab montre-moi \u00bb sur WhatsApp et regardez l\u2019IA r\u00e9pondre en direct — ou r\u00e9servez un diagnostic gratuit de votre service client."),
 ("I want to see it working →", "Je veux la voir fonctionner →"),
 ("Free diagnosis", "Diagnostic gratuit"),
 ("AI customer service platform with CRM and omnichannel. A product by Algoritmo Vivo.",
  "Plateforme de service client IA avec CRM et omnicanal. Un produit d\u2019Algoritmo Vivo."),
 ("<strong class=\"footer__col-title\">Solutions</strong>", "<strong class=\"footer__col-title\">Solutions</strong>"),
 (">AI Agent<", ">Agent IA<"),
 (">Built-in CRM<", ">CRM int\u00e9gr\u00e9<"),
 (">Omnichannel Platform<", ">Plateforme Omnicanal<"),
 (">VoIP Telephony<", ">T\u00e9l\u00e9phonie VoIP<"),
 (">ERP Integration<", ">Int\u00e9gration ERP<"),
 (">Clinic Systems<", ">Syst\u00e8mes pour cliniques<"),
 ("<strong class=\"footer__col-title\">Company</strong>", "<strong class=\"footer__col-title\">Entreprise</strong>"),
 (">About us<", ">Qui sommes-nous<"),
 (">How it works<", ">Comment \u00e7a marche<"),
 (">Privacy<", ">Confidentialit\u00e9<"),
 (">Terms of use<", ">Conditions d\u2019utilisation<"),
 ("<strong class=\"footer__col-title\">Tools</strong>", "<strong class=\"footer__col-title\">Outils</strong>"),
 (">WhatsApp link generator<", ">G\u00e9n\u00e9rateur de lien WhatsApp<"),
 (">QR code generator<", ">G\u00e9n\u00e9rateur de QR code<"),
 (">Collection message<", ">Message de relance<"),
 (">Ready-made messages<", ">Messages pr\u00eats<"),
 (">Appointment confirmation<", ">Confirmation de rendez-vous<"),
 (">Default rate calculator<", ">Calculateur d\u2019impay\u00e9s<"),
 ("<strong class=\"footer__col-title\">Contact</strong>", "<strong class=\"footer__col-title\">Contact</strong>"),
 ("\u00a9 2026 Mavi \u00b7 All rights reserved.", "\u00a9 2026 Mavi \u00b7 Tous droits r\u00e9serv\u00e9s."),
 ("Av. Um, Qd. 29, N\u00ba 21 — Residencial Pinheiros, S\u00e3o Lu\u00eds - MA, Brazil",
  "Av. Um, Qd. 29, N\u00ba 21 — Residencial Pinheiros, S\u00e3o Lu\u00eds - MA, Br\u00e9sil"),
 ("Made with \U0001f49a by", "Fait avec \U0001f49a par"),
 ('aria-label="Chat on WhatsApp" title="Chat on WhatsApp"', 'aria-label="Discuter sur WhatsApp" title="Discuter sur WhatsApp"'),
 ("\U0001f36a We use cookies to measure visits and improve the site. See our",
  "\U0001f36a Nous utilisons des cookies pour mesurer les visites et am\u00e9liorer le site. Voir notre"),
 (">Privacy Policy<", ">Politique de confidentialit\u00e9<"),
 (">Decline<", ">Refuser<"),
 (">Accept<", ">Accepter<"),
 ("'Hi Maria! 👋 Confirming your appointment tomorrow at 2pm with Dr. Paula. Reply 1 to confirm or 2 to reschedule.'",
  "'Bonjour Maria ! 👋 Confirmation de votre rendez-vous demain \u00e0 14h avec le Dr Paula. R\u00e9pondez 1 pour confirmer ou 2 pour d\u00e9placer.'"),
 ("'Hi! I need to reschedule, something came up 😕'", "'Bonjour ! Je dois d\u00e9placer le rendez-vous, un impr\u00e9vu 😕'"),
 ("'No problem! We have these slots free: Wednesday 10am, Thursday 3:30pm or Friday 9am. Which works?'",
  "'Pas de souci ! Cr\u00e9neaux libres : mercredi 10h, jeudi 15h30 ou vendredi 9h. Lequel convient ?'"),
 ("'Thursday 3:30pm'", "'Jeudi 15h30'"),
 ("'Done! ✅ Rescheduled to Thursday at 3:30pm. I already let the front desk know. See you then!'",
  "'C\u2019est fait ! ✅ D\u00e9plac\u00e9 \u00e0 jeudi 15h30. J\u2019ai d\u00e9j\u00e0 pr\u00e9venu l\u2019accueil. \u00c0 bient\u00f4t !'"),
 ("'Reschedule logged → front desk notified automatically'", "'Changement enregistr\u00e9 → accueil pr\u00e9venu automatiquement'"),
 ("Simulated automated WhatsApp conversation", "Conversation WhatsApp automatis\u00e9e simul\u00e9e"),
]
for a, b in R:
    if a not in h:
        print("NAO ACHOU:", a[:70])
    h = h.replace(a, b)

# --- faixa de nichos (13, com turismo) ---
NAMES = {"clinicas":"Cliniques","advocacia":"Cabinets d\u2019avocats","contabilidade":"Comptabilit\u00e9",
 "taxi":"Taxis &amp; VTC","vestuario":"Mode","construcao":"Construction","farmacias":"Pharmacies",
 "revendas":"Concessions auto","academias":"Salles de sport","educacao":"\u00c9ducation",
 "imobiliarias":"Immobilier","provedores":"FAI","turismo":"Tourisme"}
ORDER = ["clinicas","advocacia","contabilidade","taxi","vestuario","construcao",
         "farmacias","revendas","academias","educacao","imobiliarias","provedores","turismo"]
strip = ('<section aria-label="Secteurs servis" style="padding:0 0 30px;text-align:center"><div class="container">'
         '<p style="font-size:13px;color:var(--muted);margin:0"><b style="color:var(--ink)">Secteurs :</b> '
         + ' \u00b7 '.join('<a href="%s/" style="color:var(--muted);text-decoration:none">%s</a>' % (s, NAMES[s]) for s in ORDER)
         + '</p></div></section>')
h = re.sub(r'<section aria-label="Industries served".*?</section>', lambda m: strip, h, count=1, flags=re.S)

os.makedirs(os.path.dirname(DST), exist_ok=True)
io.open(DST, "w", encoding="utf-8", newline="\n").write(h)
print("mae FR:", len(h))
