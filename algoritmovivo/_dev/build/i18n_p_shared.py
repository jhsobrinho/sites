# -*- coding: utf-8 -*-
# Chaves compartilhadas dos posts (datas + tempo de leitura) — injetadas em HOME_T

HOME_T = {
 "21 de dezembro de 2026": {
  "en": "December 21, 2026", "es": "21 de diciembre de 2026",
  "it": "21 dicembre 2026", "pt": "21 de dezembro de 2026", "fr": "21 décembre 2026"},
 "20 de dezembro de 2026": {
  "en": "December 20, 2026", "es": "20 de diciembre de 2026",
  "it": "20 dicembre 2026", "pt": "20 de dezembro de 2026", "fr": "20 décembre 2026"},
 "22 de dezembro de 2026": {
  "en": "December 22, 2026", "es": "22 de diciembre de 2026",
  "it": "22 dicembre 2026", "pt": "22 de dezembro de 2026", "fr": "22 décembre 2026"},
 "23 de dezembro de 2026": {
  "en": "December 23, 2026", "es": "23 de diciembre de 2026",
  "it": "23 dicembre 2026", "pt": "23 de dezembro de 2026", "fr": "23 décembre 2026"},
 "24 de dezembro de 2026": {
  "en": "December 24, 2026", "es": "24 de diciembre de 2026",
  "it": "24 dicembre 2026", "pt": "24 de dezembro de 2026", "fr": "24 décembre 2026"},
 "4 min de leitura": {
  "en": "4 min read", "es": "4 min de lectura",
  "it": "4 min di lettura", "pt": "4 min de leitura", "fr": "4 min de lecture"},
 "5 min de leitura": {
  "en": "5 min read", "es": "5 min de lectura",
  "it": "5 min di lettura", "pt": "5 min de leitura", "fr": "5 min de lecture"},
 "6 min de leitura": {
  "en": "6 min read", "es": "6 min de lectura",
  "it": "6 min di lettura", "pt": "6 min de leitura", "fr": "6 min de lecture"},
 "7 min de leitura": {
  "en": "7 min read", "es": "7 min de lectura",
  "it": "7 min di lettura", "pt": "7 min de leitura", "fr": "7 min de lecture"},
 # bloco "Sobre a Mavi" (aside no fim de todos os posts)
 "Sobre a Mavi": {
  "en": "About Mavi", "es": "Sobre Mavi", "it": "Su Mavi",
  "pt": "Sobre a Mavi", "fr": "À propos de Mavi"},
 "— plataforma de atendimento com IA e omnichannel criada pela": {
  "en": "— an AI-powered omnichannel customer-service platform built by",
  "es": "— plataforma de atención con IA y omnicanal creada por",
  "it": "— piattaforma di customer service IA e omnichannel creata da",
  "pt": "— plataforma de atendimento com IA e omnicanal criada pela",
  "fr": "— plateforme de service client IA et omnicanal créée par"},
 "— de São Luís - MA, do Brasil para o mundo. Pare de perder clientes.": {
  "en": "— from São Luís - MA, Brazil, to the world. Stop losing customers.",
  "es": "— de São Luís - MA, Brasil, para el mundo. Deja de perder clientes.",
  "it": "— da São Luís - MA, Brasile, per il mondo. Smetti di perdere clienti.",
  "pt": "— de São Luís - MA, Brasil, para o mundo. Pare de perder clientes.",
  "fr": "— de São Luís - MA, Brésil, pour le monde. Arrêtez de perdre des clients."},
 # CTAs/cards usados pelos posts antigos
 "Ver demonstração gratuita": {
  "en": "See the free demo", "es": "Ver la demostración gratuita",
  "it": "Guarda la demo gratuita", "pt": "Ver demonstração gratuita",
  "fr": "Voir la démo gratuite"},
 "Um número só pra equipe inteira": {
  "en": "One number for the whole team", "es": "Un solo número para todo el equipo",
  "it": "Un solo numero per tutto il team", "pt": "Um só número para a equipa inteira",
  "fr": "Un seul numéro pour toute l'équipe"},
 "Resposta automática pra quem engajar": {
  "en": "Automatic reply for those who engage",
  "es": "Respuesta automática para quien interactúa",
  "it": "Risposta automatica per chi interagisce",
  "pt": "Resposta automática para quem interage",
  "fr": "Réponse automatique pour ceux qui interagissent"},
 "Cada resposta vira lead no funil": {
  "en": "Every reply becomes a pipeline lead",
  "es": "Cada respuesta se vuelve lead en el embudo",
  "it": "Ogni risposta diventa un lead nel funnel",
  "pt": "Cada resposta vira lead no funil",
  "fr": "Chaque réponse devient un lead dans le funnel"},
}

# FAQs que faltavam nos 3 posts do i18n_dict (mutacao no POST_T original)
from i18n_dict import POST_T as _DP

_DP["varios-atendentes-whatsapp"].update({
 "Dá para ter vários atendentes num número só?": {
  "en": "Can you have multiple agents on one number?",
  "es": "¿Se puede tener varios agentes en un solo número?",
  "it": "Si possono avere più operatori su un solo numero?",
  "pt": "Dá para ter vários atendentes num só número?",
  "fr": "Peut-on avoir plusieurs agents sur un seul numéro ?"},
 "Dá — na API oficial. Cada conversa vai para um atendente ou a IA, com histórico compartilhado e fila visível, sem atendimento pisado.": {
  "en": "Yes — on the official API. Each conversation goes to an agent or the AI, with shared history and a visible queue, no overlapping replies.",
  "es": "Sí — en la API oficial. Cada conversación va a un agente o a la IA, con historial compartido y cola visible, sin atenciones pisadas.",
  "it": "Sì — sull'API ufficiale. Ogni conversazione va a un operatore o all'IA, con cronologia condivisa e coda visibile, senza risposte sovrapposte.",
  "pt": "Dá — na API oficial. Cada conversa vai para um atendente ou a IA, com histórico partilhado e fila visível, sem atendimento pisado.",
  "fr": "Oui — sur l'API officielle. Chaque conversation va à un agent ou à l'IA, avec historique partagé et file visible, sans réponses qui se marchent dessus."},
 "Como a conversa é distribuída?": {
  "en": "How is the conversation distributed?",
  "es": "¿Cómo se distribuye la conversación?",
  "it": "Come viene distribuita la conversazione?",
  "pt": "Como a conversa é distribuída?",
  "fr": "Comment la conversation est-elle distribuée ?"},
 "Por regras: chegada, departamento (vendas, suporte, financeiro), carga de cada atendente ou assunto detectado. O gestor vê tudo em tempo real.": {
  "en": "By rules: arrival, department (sales, support, billing), each agent's load or detected topic. The manager sees everything in real time.",
  "es": "Por reglas: llegada, departamento (ventas, soporte, finanzas), carga de cada agente o tema detectado. El gestor lo ve todo en tiempo real.",
  "it": "Per regole: arrivo, reparto (vendite, supporto, amministrazione), carico di ogni operatore o argomento rilevato. Il manager vede tutto in tempo reale.",
  "pt": "Por regras: chegada, departamento (vendas, suporte, financeiro), carga de cada atendente ou assunto detetado. O gestor vê tudo em tempo real.",
  "fr": "Par règles : arrivée, département (ventes, support, finance), charge de chaque agent ou sujet détecté. Le manager voit tout en temps réel."},
 "O cliente sabe que fala com pessoas diferentes?": {
  "en": "Does the customer know they're talking to different people?",
  "es": "¿El cliente sabe que habla con personas diferentes?",
  "it": "Il cliente sa che sta parlando con persone diverse?",
  "pt": "O cliente sabe que fala com pessoas diferentes?",
  "fr": "Le client sait-il qu'il parle à des personnes différentes ?"},
 "Ele fala com um número — quem assume se apresenta. A experiência é de atendimento único e organizado, não de mensagem duplicada.": {
  "en": "They talk to one number — whoever takes over introduces themselves. The experience is of a single, organized service, not duplicated messages.",
  "es": "Habla con un número — quien asume se presenta. La experiencia es de atención única y organizada, no de mensajes duplicados.",
  "it": "Parla con un numero — chi subentra si presenta. L'esperienza è di un servizio unico e organizzato, non di messaggi duplicati.",
  "pt": "Fala com um número — quem assume apresenta-se. A experiência é de atendimento único e organizado, não de mensagem duplicada.",
  "fr": "Il parle à un seul numéro — celui qui prend le relais se présente. L'expérience est celle d'un service unique et organisé, pas de messages en double."},
 "E quando precisa transferir?": {
  "en": "And when it needs a handoff?",
  "es": "¿Y cuando necesita transferir?",
  "it": "E quando serve trasferire?",
  "pt": "E quando precisa de transferir?",
  "fr": "Et quand il faut transférer ?"},
 "O histórico vai junto — quem recebe lê o que já foi dito. Com a Mavi, a transferência chega até resumida.": {
  "en": "The history goes along — whoever receives it reads what was already said. With Mavi, the handoff even arrives summarized.",
  "es": "El historial va junto — quien recibe lee lo que ya se dijo. Con Mavi, la transferencia llega hasta resumida.",
  "it": "La cronologia viene con esso — chi riceve legge ciò che è già stato detto. Con Mavi, il passaggio arriva persino riassunto.",
  "pt": "O histórico vai junto — quem recebe lê o que já foi dito. Com a Mavi, a transferência chega até resumida.",
  "fr": "L'historique suit — celui qui reçoit lit ce qui a déjà été dit. Avec Mavi, le transfert arrive même résumé."},
})

_DP["disparo-em-massa-whatsapp"].update({
 "Disparo em massa pode banir meu número?": {
  "en": "Can mass messaging ban my number?",
  "es": "¿El envío masivo puede banear mi número?",
  "it": "L'invio di massa può bannare il mio numero?",
  "pt": "O envio em massa pode banir o meu número?",
  "fr": "L'envoi en masse peut-il bannir mon numéro ?"},
 "Pode — se feito errado: lista fria, texto genérico, volume sem engajamento. Na API oficial com template aprovado, opt-in e ritmo certo, é legítimo e seguro.": {
  "en": "It can — if done wrong: cold list, generic text, volume without engagement. On the official API with approved template, opt-in and the right pace, it's legitimate and safe.",
  "es": "Puede — si se hace mal: lista fría, texto genérico, volumen sin engagement. En la API oficial con template aprobado, opt-in y ritmo correcto, es legítimo y seguro.",
  "it": "Può — se fatto male: lista fredda, testo generico, volume senza engagement. Sull'API ufficiale con template approvato, opt-in e ritmo giusto, è legittimo e sicuro.",
  "pt": "Pode — se feito errado: lista fria, texto genérico, volume sem envolvimento. Na API oficial com template aprovado, opt-in e ritmo certo, é legítimo e seguro.",
  "fr": "Oui — si c'est mal fait : liste froide, texte générique, volume sans engagement. Sur l'API officielle avec template approuvé, opt-in et bon rythme, c'est légitime et sûr."},
 "Qual o limite de disparo no WhatsApp oficial?": {
  "en": "What's the sending limit on official WhatsApp?",
  "es": "¿Cuál es el límite de envío en WhatsApp oficial?",
  "it": "Qual è il limite di invio su WhatsApp ufficiale?",
  "pt": "Qual o limite de envio no WhatsApp oficial?",
  "fr": "Quelle est la limite d'envoi sur WhatsApp officiel ?"},
 "A Meta escala por qualidade do número: começa em ~1.000 conversas/24h e cresce para 10 mil, 100 mil conforme sua taxa de qualidade se mantém.": {
  "en": "Meta scales by number quality: it starts at ~1,000 conversations/24h and grows to 10k, 100k as your quality rating holds.",
  "es": "Meta escala por calidad del número: empieza en ~1.000 conversaciones/24h y crece a 10 mil, 100 mil según tu tasa de calidad se mantiene.",
  "it": "Meta scala per qualità del numero: parte da ~1.000 conversazioni/24h e cresce a 10 mila, 100 mila man mano che il tuo tasso di qualità si mantiene.",
  "pt": "A Meta escala por qualidade do número: começa em ~1.000 conversas/24h e cresce para 10 mil, 100 mil conforme a sua taxa de qualidade se mantém.",
  "fr": "Meta augmente selon la qualité du numéro : ça commence à ~1 000 conversations/24h et monte à 10 000, 100 000 tant que votre taux de qualité se maintient."},
 "Disparo em massa ainda converte?": {
  "en": "Does mass messaging still convert?",
  "es": "¿El envío masivo todavía convierte?",
  "it": "L'invio di massa converte ancora?",
  "pt": "O envio em massa ainda converte?",
  "fr": "L'envoi en masse convertit-il encore ?"},
 "Quando segmentado e útil, sim — lembrete, aviso, boleto, reativação. O que não converte é spam genérico, que também derruba a qualidade do número.": {
  "en": "When segmented and useful, yes — reminder, notice, invoice, reactivation. What doesn't convert is generic spam, which also tanks your number's quality.",
  "es": "Cuando es segmentado y útil, sí — recordatorio, aviso, factura, reactivación. Lo que no convierte es el spam genérico, que también derriba la calidad del número.",
  "it": "Quando è segmentato e utile, sì — promemoria, avviso, fattura, riattivazione. Ciò che non converte è lo spam generico, che abbatte anche la qualità del numero.",
  "pt": "Quando segmentado e útil, sim — lembrete, aviso, fatura, reativação. O que não converte é spam genérico, que também derruba a qualidade do número.",
  "fr": "Quand il est segmenté et utile, oui — rappel, avis, facture, réactivation. Ce qui ne convertit pas, c'est le spam générique, qui fait aussi chuter la qualité du numéro."},
 "Como montar lista sem tomar bloqueio?": {
  "en": "How to build a list without getting blocked?",
  "es": "¿Cómo armar una lista sin recibir bloqueo?",
  "it": "Come costruire una lista senza farsi bloccare?",
  "pt": "Como montar uma lista sem levar bloqueio?",
  "fr": "Comment construire une liste sans se faire bloquer ?"},
 "Base com opt-in real, segmentação por interesse, template aprovado, volume crescente e descadastro sempre visível. Lista comprada é atalho para o banimento.": {
  "en": "A base with real opt-in, segmentation by interest, approved template, growing volume and always-visible opt-out. A bought list is a shortcut to a ban.",
  "es": "Base con opt-in real, segmentación por interés, template aprobado, volumen creciente y baja siempre visible. Lista comprada es atajo al baneo.",
  "it": "Base con opt-in reale, segmentazione per interesse, template approvato, volume crescente e disiscrizione sempre visibile. La lista comprata è una scorciatoia per il ban.",
  "pt": "Base com opt-in real, segmentação por interesse, template aprovado, volume crescente e cancelamento sempre visível. Lista comprada é atalho para o banimento.",
  "fr": "Une base avec opt-in réel, segmentation par intérêt, template approuvé, volume croissant et désinscription toujours visible. La liste achetée est un raccourci vers le bannissement."},
})

_DP["chatbot-whatsapp-sem-codigo"].update({
 "Consigo montar chatbot sem programar?": {
  "en": "Can I build a chatbot without coding?",
  "es": "¿Puedo armar un chatbot sin programar?",
  "it": "Posso costruire un chatbot senza programmare?",
  "pt": "Consigo montar um chatbot sem programar?",
  "fr": "Puis-je monter un chatbot sans coder ?"},
 "Consegue — a Mavi configura fluxos, respostas e integrações sem código. O trabalho é desenhar o atendimento, não escrever programa.": {
  "en": "You can — Mavi configures flows, replies and integrations with no code. The work is designing the service, not writing software.",
  "es": "Puedes — Mavi configura flujos, respuestas e integraciones sin código. El trabajo es diseñar la atención, no escribir programa.",
  "it": "Puoi — Mavi configura flussi, risposte e integrazioni senza codice. Il lavoro è disegnare il servizio, non scrivere il programma.",
  "pt": "Consegue — a Mavi configura fluxos, respostas e integrações sem código. O trabalho é desenhar o atendimento, não escrever programa.",
  "fr": "Oui — Mavi configure les flux, réponses et intégrations sans code. Le travail consiste à concevoir le service, pas à écrire du logiciel."},
 "O que um chatbot resolve no meu negócio?": {
  "en": "What does a chatbot solve in my business?",
  "es": "¿Qué resuelve un chatbot en mi negocio?",
  "it": "Cosa risolve un chatbot nella mia attività?",
  "pt": "O que um chatbot resolve no meu negócio?",
  "fr": "Que résout un chatbot dans mon activité ?"},
 "As conversas que se repetem: horário, preço, status, agendamento, cobrança, qualificação de lead — a camada que hoje come o tempo da equipe.": {
  "en": "The conversations that repeat: hours, price, status, booking, billing, lead qualification — the layer that today eats the team's time.",
  "es": "Las conversaciones que se repiten: horario, precio, estado, agenda, cobro, calificación de lead — la capa que hoy se come el tiempo del equipo.",
  "it": "Le conversazioni che si ripetono: orari, prezzo, stato, prenotazione, incasso, qualificazione del lead — lo strato che oggi mangia il tempo del team.",
  "pt": "As conversas que se repetem: horário, preço, estado, marcação, cobrança, qualificação de lead — a camada que hoje come o tempo da equipa.",
  "fr": "Les conversations qui se répètent : horaires, prix, statut, réservation, facturation, qualification de lead — la couche qui mange aujourd'hui le temps de l'équipe."},
 "Onde o bot sem código tem limite?": {
  "en": "Where does the no-code bot hit its limit?",
  "es": "¿Dónde tiene límite el bot sin código?",
   "it": "Dove il bot senza codice ha il suo limite?",
  "pt": "Onde o bot sem código tem limite?",
  "fr": "Où le bot sans code atteint-il sa limite ?"},
 "Em regra de negócio muito específica — cálculo complexo, sistema legado sem API. Aí entra customização pontual, não descarte do projeto.": {
  "en": "In very specific business rules — complex calculation, legacy system without API. That's where targeted customization comes in, not project abandonment.",
  "es": "En reglas de negocio muy específicas — cálculo complejo, sistema legado sin API. Ahí entra personalización puntual, no descarte del proyecto.",
  "it": "In regole di business molto specifiche — calcolo complesso, sistema legacy senza API. Lì entra la personalizzazione puntuale, non l'abbandono del progetto.",
  "pt": "Em regra de negócio muito específica — cálculo complexo, sistema legado sem API. Aí entra personalização pontual, não descarte do projeto.",
  "fr": "Dans les règles métier très spécifiques — calcul complexe, système legacy sans API. C'est là qu'entre la personnalisation ciblée, pas l'abandon du projet."},
 "Por onde começar?": {
  "en": "Where to start?", "es": "¿Por dónde empezar?",
  "it": "Da dove cominciare?", "pt": "Por onde começar?",
  "fr": "Par où commencer ?"},
 "Pelas 10 conversas que mais se repetem no seu WhatsApp. A Mavi absorve primeiro o que mais ocupa sua equipe — o resto entra por versão.": {
  "en": "With the 10 conversations that repeat most on your WhatsApp. Mavi absorbs first what occupies your team the most — the rest comes in by version.",
  "es": "Por las 10 conversaciones que más se repiten en tu WhatsApp. Mavi absorbe primero lo que más ocupa a tu equipo — el resto entra por versión.",
  "it": "Dalle 10 conversazioni che si ripetono di più sul tuo WhatsApp. Mavi assorbe prima ciò che occupa di più il tuo team — il resto entra per versione.",
  "pt": "Pelas 10 conversas que mais se repetem no seu WhatsApp. A Mavi absorve primeiro o que mais ocupa a sua equipa — o resto entra por versão.",
  "fr": "Par les 10 conversations qui se répètent le plus sur votre WhatsApp. Mavi absorbe d'abord ce qui occupe le plus votre équipe — le reste arrive par version."},
})

POST_T = {}
META_T = {}
