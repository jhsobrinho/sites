# -*- coding: utf-8 -*-
# Traducoes EN/ES do VoipSimples Blog. Cada entrada espelha a estrutura do post PT
# (slug igual, 'related' so aponta pra slugs ja traduzidos no mesmo idioma).
# I18N_PAGES: paginas institucionais por idioma.

EN = {
'eca-digital-play-store':{
 'slug':'eca-digital-play-store','cat':'Trend',
 'title':'Play Store will send users\' age bracket to apps in January: the first enforcement of Brazil\'s Digital ECA',
 'title_tag':'Digital ECA: Play Store changes in January | VoipSimples Blog',
 'desc':'Play Store will share users\' age bracket with apps in January — first large-scale enforcement of Brazil\'s Digital ECA. What changes for app owners.',
 'breadcrumb':'Digital ECA × Play Store',
 'readtime':'6 min read',
 'prose':'''
        <p>In December, Google announced that starting January 2027 <a href="https://mobilebit.com.br/apps/2026/12/17/google-play-store-envio-idade/" rel="noopener">the Play Store will share users\' age bracket with apps</a> — complying with Brazil\'s Digital ECA, the "Lei Felca" law that mandates age-based content restriction. It\'s the law\'s first large-scale enforcement, and it changes the game for any company with an app.</p>

        <h2>What happens in practice</h2>
        <ul>
          <li><b>4 brackets, no birthdate</b>: the app only receives the bracket — under 13, 13-15, 16-17 or 18+. Name, email and exact date are not shared</li>
          <li><b>Can\'t be turned off</b>: since it serves legal requirements (Brazil and California), sharing is not optional — for users or apps</li>
          <li><b>Dynamic bracket</b>: computed from Google account activity; birthdays shift brackets with a deliberate small delay</li>
          <li><b>Global settings for users</b>: people can require apps to ask before receiving the bracket</li>
        </ul>
        <p>The same month, Google also made <strong>biometrics the default</strong> for authorizing Play Store purchases — face or fingerprint instead of a password.</p>

        <h2>What changes for companies WITH an app</h2>
        <p>If your company distributes an app on the Play Store, the Digital ECA stops being abstract: <strong>the app will know each user\'s age bracket — and with that comes duties</strong>. Content, ads, features and data collection must respect the received bracket. It\'s the same pattern as LGPD for small businesses: received data is assumed responsibility. What to do now:</p>
        <ul>
          <li>Review how your app treats minors today — ads, chat, adult content, data collection</li>
          <li>Talk to your developer about receiving and handling the new age-bracket field</li>
          <li>Document the handling — the Digital ECA operates in the same territory as data-protection law</li>
        </ul>

        <h2>And for companies WITHOUT an app?</h2>
        <p>Still worth watching: the Digital ECA is proof that Brazilian digital compliance is moving from paper to practice. The same logic — minimum age, parental consent, platform responsibility — tends to reach e-commerce, social media and online services. Companies that already handle data protection properly are halfway there; those that ignore it accumulate risk that eventually bills.</p>''',
 'faq':[
   ('What will the Play Store change in January?','It will share the user\'s age bracket (under 13, 13-15, 16-17, 18+) with apps — without revealing birthdate or other data. The change complies with Brazil\'s Digital ECA and equivalent laws, and cannot be disabled.'),
   ('What is Brazil\'s Digital ECA (Lei Felca)?','The Brazilian law imposing digital protection for children and teens: age-based content restriction, platform duties and parental consent. The age-bracket requirement on the Play Store is its first large-scale enforcement.'),
   ('Is my app affected? What should I do?','If your app is on the Play Store, it will start receiving users\' age brackets — and gains the duty to treat content, ads and data according to age. Review minor-related handling, align with your developer and document it.'),
   ('Can users block the age-bracket sharing?','The sharing itself cannot be disabled (legal requirement), but users get global settings to require apps to ask before receiving the bracket.'),
 ],
 'related':[],
},
'reforma-tributaria-servicos':{
 'slug':'reforma-tributaria-servicos','cat':'Trend',
 'title':'Brazil\'s tax reform delayed to March: what changes for clinics, salons and service businesses',
 'title_tag':'Tax reform × service businesses | VoipSimples Blog',
 'desc':'IBS and CBS start March 1, 2027. What changes for clinics, salons and service businesses — rates, reducers and pricing.',
 'breadcrumb':'Tax reform × services',
 'readtime':'7 min read',
 'prose':'''
        <p>"Tax reform" spiked in searches for a concrete reason: on Christmas Eve, the Federal Revenue and the IBS Management Committee <a href="https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs" rel="noopener">confirmed in a joint statement</a> that collection of the new taxes begins on <strong>March 1, 2027</strong> — no longer in January. The agreement was ratified by the Supreme Court and defined as a "definitive and non-extendable" start.</p>

        <h2>What happens in January then</h2>
        <p>January and February become a <strong>testing phase</strong>: invoices will display reference rates — 10.4% CBS and 0.1% IBS (state+municipal) — but <strong>with no collection</strong>: the amounts don't enter the invoice total and can't be passed to customers. PIS, Cofins, IPI and IOF-Insurance keep applying normally until February 28. Useful detail: PIS/Cofins credits accrued in Jan-Feb can offset the CBS due from March.</p>

        <h2>What the reform changes (30-second version)</h2>
        <p>Five consumption taxes — PIS, Cofins, ICMS, ISS and IPI — become two: <strong>CBS</strong> (federal) and <strong>IBS</strong> (state+municipal). The estimated combined rate hovers around <strong>26.5%-28%</strong>. In exchange: broad credits — almost everything the company buys becomes deductible — and destination-based taxation (where the customer is), not origin.</p>

        <h2>And for those who live on services — service, bookings, consultations?</h2>
        <p>It\'s exactly the sector that most needs to redo the math, because services are the most "handcrafted" fiscally:</p>
        <ul>
          <li><b>Today</b>: services pay ISS (2-5% depending on the municipality) + PIS/Cofins (3.65% cumulative or 9.25% non-cumulative). Effective burden well below the ~26.5% reference</li>
          <li><b>The risk</b>: a service company\'s cost is concentrated in <strong>people</strong> — receptionist, agent, the professional doing the work. And payroll generates no credits. Little input to deduct = the high rate hurts more</li>
          <li><b>The reliefs</b>: the complementary law created reducers for specific sectors — <strong>health and education get a 60% reduction</strong> on the reference rate (clinics fall here), and regulated professional activities get 30%. Depending on the CNAE code, the math changes a lot</li>
          <li><b>Simples stays</b>: a Simples Nacional company can stay in it (paying per annex, as today) or opt for normal IBS/CBS assessment — whichever is cheaper. For most small providers, Simples tends to keep winning</li>
          <li><b>The hidden gain</b>: everything that generates no ISS credit today — materials, rent, energy, contracted systems, the very booking and service software — starts generating it. For those outside Simples, the effective burden lands well below 26.5%</li>
        </ul>

        <h2>How much to charge: the "inside" trap</h2>
        <p>IBS and CBS are computed <strong>inside the base</strong> — the tax enters its own calculation base, like ICMS today. In practice: if a consultation/package needs to yield R$ 100 net, the list price isn\'t 100 + 26.5%, it\'s ~100 ÷ (1 − 0.265) ≈ <strong>R$ 136</strong>. Pricing by "adding the rate on top" leaves ~7% of revenue on the table — an expensive mistake for thin margins.</p>

        <h2>What to do now</h2>
        <ul>
          <li>January-February: configure your invoice issuer for the test rates — errors in this period carry no penalty</li>
          <li>Re-run the regime simulation with your accountant (Simples vs. presumed vs. real profit) — broad credits change the answer</li>
          <li>Check if your activity has a reducer (health, education, regulated profession)</li>
          <li>Map creditable inputs — including the systems you already pay for (booking, service, accounting)</li>
        </ul>
        <p>The delay is a 2-month breather, not a cancellation. Those who already adapted their fiscal systems gain an edge; those who haven\'t started yet — the real deadline is March.</p>''',
 'faq':[
   ('Was Brazil\'s tax reform delayed?','Yes — the Federal Revenue and CGIBS confirmed on Dec 23, 2026: IBS, CBS and the Selective Tax collection starts March 1, 2027 (previously January), defined as "definitive and non-extendable". January and February become invoice testing phase with no collection.'),
   ('How much will a service company pay under the reform?','The estimated combined reference rate (IBS+CBS) is ~26.5-28%, with broad input credits. Services suffer because the biggest cost is payroll (no credits) — but there are reducers (health/education -60%, regulated professions -30%) and Simples Nacional remains an option.'),
   ('Do clinics and medical offices get a lower rate?','Yes — health and education services get a 60% reduction on the IBS/CBS reference rate, and regulated professional activities get 30%. Confirm with your accountant whether your CNAE qualifies.'),
   ('How to price with the new tax?','IBS/CBS are computed "inside" the base. To keep R$ 100 of margin at ~26.5% burden, the price is ~R$ 136, not R$ 126.50. Adding the rate on top leaves revenue on the table.'),
   ('What should I do before March 2027?','Configure invoicing with test rates (10.4% CBS + 0.1% IBS, no collection), simulate the cheapest regime with your accountant (Simples still exists), check CNAE reducers and map inputs that become credits — including systems you already pay.'),
 ],
 'related':['eca-digital-play-store'],
},
}

ES = {
'eca-digital-play-store':{
 'slug':'eca-digital-play-store','cat':'Tendencia',
 'title':'Play Store enviará la franja etaria de los usuarios a las apps en enero: la primera aplicación del ECA Digital',
 'title_tag':'ECA Digital: la Play Store cambia en enero | VoipSimples Blog',
 'desc':'La Play Store informará la franja etaria de los usuarios a las apps en enero — primera aplicación del ECA Digital. Qué cambia para quien tiene app.',
 'breadcrumb':'ECA Digital × Play Store',
 'readtime':'6 min de lectura',
 'prose':'''
        <p>En diciembre, Google anunció que a partir de enero de 2027 <a href="https://mobilebit.com.br/apps/2026/12/17/google-play-store-envio-idade/" rel="noopener">la Play Store compartirá la franja etaria de los usuarios con las apps</a> — cumpliendo el ECA Digital brasileño, la "Ley Felca" que impone restricción de contenido por edad. Es la primera aplicación a gran escala de la ley, y cambia el juego para cualquier empresa con una app.</p>

        <h2>Qué pasará en la práctica</h2>
        <ul>
          <li><b>4 franjas, sin fecha de nacimiento</b>: la app solo recibe la franja — menor de 13, 13-15, 16-17 o 18+. Nombre, email y fecha exacta no se envían</li>
          <li><b>No se puede desactivar</b>: como responde a leyes (Brasil y California), el envío no es opcional — ni para el usuario, ni para la app</li>
          <li><b>Franja dinámica</b>: calculada por la actividad de la cuenta Google; los cumpleaños cambian la franja con un pequeño retraso deliberado</li>
          <li><b>Ajustes globales para el usuario</b>: la persona puede exigir que la app pregunte antes de recibir la franja</li>
        </ul>
        <p>En el mismo mes, Google también hizo la <strong>biometría el método predeterminado</strong> para autorizar compras en la Play Store — rostro o huella en lugar de contraseña.</p>

        <h2>Qué cambia para quien TIENE una app</h2>
        <p>Si tu empresa distribuye una app en la Play Store, el ECA Digital deja de ser abstracto: <strong>la app pasará a saber la franja etaria de cada usuario — y con eso asume deberes</strong>. Contenido, anuncios, funciones y recolección de datos deben respetar la franja recibida. Es el mismo patrón de la LGPD: dato recibido es responsabilidad asumida. Qué hacer ya:</p>
        <ul>
          <li>Revisa cómo tu app trata a menores hoy — anuncios, chat, contenido adulto, recolección de datos</li>
          <li>Habla con tu desarrollador sobre recibir y tratar el nuevo campo de franja etaria</li>
          <li>Documenta el tratamiento — el ECA Digital opera en el mismo terreno de la protección de datos</li>
        </ul>

        <h2>¿Y para quien NO tiene app?</h2>
        <p>Aun así vale seguirlo: el ECA Digital es prueba de que el cumplimiento digital brasileño está saliendo del papel. La misma lógica — edad mínima, consentimiento parental, responsabilidad de la plataforma — tiende a llegar al e-commerce, redes sociales y servicios online. La empresa que ya trata bien la protección de datos va a medio camino; la que lo ignora acumula riesgo que un día cobra.</p>''',
 'faq':[
   ('¿Qué cambiará la Play Store en enero?','Compartirá la franja etaria del usuario (menor de 13, 13-15, 16-17, 18+) con las apps — sin revelar fecha de nacimiento ni otros datos. El cambio responde al ECA Digital brasileño y leyes equivalentes, y no puede desactivarse.'),
   ('¿Qué es el ECA Digital (Ley Felca)?','La ley brasileña que impone protección digital a niños y adolescentes: restricción de contenido por edad, deberes de las plataformas y consentimiento parental. La exigencia de franja etaria en la Play Store es su primera aplicación a gran escala.'),
   ('¿Mi app es afectada? ¿Qué debo hacer?','Si tu app está en la Play Store, pasará a recibir la franja etaria de los usuarios — y asume el deber de tratar contenido, anuncios y datos según la edad. Revisa el tratamiento de menores, alinea con tu desarrollador y documenta.'),
   ('¿El usuario puede impedir el envío de la franja etaria?','El envío en sí no puede desactivarse (exigencia legal), pero el usuario tiene ajustes globales para exigir que la app pregunte antes de recibir la franja.'),
 ],
 'related':[],
},
'reforma-tributaria-servicos':{
 'slug':'reforma-tributaria-servicos','cat':'Tendencia',
 'title':'Reforma tributaria aplazada a marzo: qué cambia para clínicas, salones y servicios',
 'title_tag':'Reforma tributaria × servicios | VoipSimples Blog',
 'desc':'IBS y CBS empiezan el 1 de marzo de 2027. Qué cambia para clínicas, salones y servicios — alícuotas, reductores y precios.',
 'breadcrumb':'Reforma tributaria × servicios',
 'readtime':'7 min de lectura',
 'prose':'''
        <p>La "reforma tributaria" disparó en las búsquedas por un motivo concreto: en víspera de Navidad, la Receita Federal y el Comité Gestor del IBS <a href="https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs" rel="noopener">confirmaron en comunicado conjunto</a> que el cobro de los nuevos impuestos empieza el <strong>1 de marzo de 2027</strong> — y ya no en enero. El acuerdo fue homologado por el STF y definido como "inicio definitivo e improrrogable".</p>

        <h2>Qué pasa en enero entonces</h2>
        <p>Enero y febrero se convierten en <strong>fase de prueba</strong>: las notas fiscales pasan a destacar las alícuotas de referencia — 10,4% de CBS y 0,1% de IBS (estatal+municipal) — pero <strong>sin cobro</strong>: los valores no entran en el total ni pueden trasladarse al cliente. PIS, Cofins, IPI e IOF-Seguros siguen valiendo normalmente hasta el 28 de febrero. Detalle útil: los créditos de PIS/Cofins de ene-feb podrán abatir el CBS debido desde marzo.</p>

        <h2>Qué cambia la reforma (versión de 30 segundos)</h2>
        <p>Cinco impuestos sobre consumo — PIS, Cofins, ICMS, ISS e IPI — se convierten en dos: <strong>CBS</strong> (federal) e <strong>IBS</strong> (estatal+municipal). La alícuota combinada estimada ronda <strong>26,5%-28%</strong>. A cambio: crédito amplio — casi todo lo que la empresa compra se vuelve deducible — y cobro en el destino (donde está el cliente), no en el origen.</p>

        <h2>¿Y para quien vive de servicios — atención, agenda, consultas?</h2>
        <p>Es exactamente el sector que más necesita rehacer la cuenta, porque el servicio es lo más "artesanal" fiscalmente:</p>
        <ul>
          <li><b>Hoy</b>: el servicio paga ISS (2-5% según el municipio) + PIS/Cofins (3,65% acumulativo o 9,25% no acumulativo). Carga efectiva muy por debajo de la referencia de ~26,5%</li>
          <li><b>El riesgo</b>: el costo de una empresa de servicios se concentra en <strong>gente</strong> — recepcionista, agente, el profesional que ejecuta. Y la nómina no genera crédito. Poco insumo para deducir = la alícuota alta duele más</li>
          <li><b>Los alivios</b>: la ley complementaria creó reductores para sectores específicos — <strong>salud y educación tienen reducción del 60%</strong> sobre la alícuota de referencia (las clínicas entran aquí), y las actividades profesionales reguladas tienen 30%. Según el CNAE, la cuenta cambia mucho</li>
          <li><b>El Simples continúa</b>: la empresa del Simples Nacional puede quedarse en él (pagando por anexo, como hoy) u optar por la liquidación normal de IBS/CBS — vale lo que salga más barato. Para la mayoría de los pequeños prestadores, el Simples tiende a seguir ganando</li>
          <li><b>La ganancia escondida</b>: todo lo que hoy no genera crédito de ISS — material, alquiler, energía, sistemas contratados, el propio software de agenda y atención — pasa a generarlo. Para quien sale del Simples, la carga efectiva queda muy por debajo del 26,5%</li>
        </ul>

        <h2>Cuánto cobrar: la trampa del "por dentro"</h2>
        <p>IBS y CBS se calculan <strong>por dentro</strong> — el impuesto entra en su propia base de cálculo, como el ICMS hoy. En la práctica: si la consulta/paquete necesita rendir R$ 100 libres, el precio de lista no es 100 + 26,5%, es ~100 ÷ (1 − 0,265) ≈ <strong>R$ 136</strong>. Fijar el precio "sumando la alícuota encima" deja ~7% de la facturación en la mesa — error caro para quien vive de margen fino.</p>

        <h2>Qué hacer ahora</h2>
        <ul>
          <li>Enero-febrero: configura tu emisor de notas con las alícuotas de prueba — el error en este período no genera sanción</li>
          <li>Rehaz la simulación de régimen con tu contador (Simples vs. presumido vs. real) — el crédito amplio cambia la respuesta</li>
          <li>Verifica si tu actividad tiene reductor (salud, educación, profesión regulada)</li>
          <li>Mapea insumos deducibles — incluidos los sistemas que ya pagas (agenda, atención, contabilidad)</li>
        </ul>
        <p>El aplazamiento es un respiro de 2 meses, no una cancelación. Quien ya adaptó su sistema fiscal gana ventaja; quien aún no empezó, el plazo real es marzo.</p>''',
 'faq':[
   ('¿Se aplazó la reforma tributaria de Brasil?','Sí — la Receita Federal y el CGIBS confirmaron el 23/12/2026: el cobro de IBS, CBS e Impuesto Selectivo empieza el 1 de marzo de 2027 (antes era enero), definido como "definitivo e improrrogable". Enero y febrero son fase de prueba en las notas, sin cobro.'),
   ('¿Cuánto pagará una empresa de servicios con la reforma?','La alícuota de referencia combinada estimada es ~26,5-28%, con crédito amplio sobre insumos. El servicio sufre porque el mayor costo es nómina (sin crédito) — pero hay reductores (salud/educación -60%, profesiones reguladas -30%) y el Simples Nacional sigue como opción.'),
   ('¿Clínicas y consultorios tienen alícuota menor?','Sí — servicios de salud y educación tienen reducción del 60% sobre la alícuota de referencia de IBS/CBS, y actividades profesionales reguladas tienen 30%. Confirma con tu contador si tu CNAE encuadra.'),
   ('¿Cómo fijar precios con el nuevo impuesto?','IBS/CBS se calculan "por dentro" de la base. Para mantener R$ 100 de margen con ~26,5% de carga, el precio es ~R$ 136, no R$ 126,50. Sumar la alícuota por fuera deja dinero en la mesa.'),
   ('¿Qué debo hacer antes de marzo de 2027?','Configurar la nota fiscal con las alícuotas de prueba (10,4% CBS + 0,1% IBS, sin cobro), simular con el contador el régimen más barato (el Simples sigue existiendo), verificar reductores de tu CNAE y mapear insumos que se vuelven crédito — incluidos tus sistemas contratados.'),
 ],
 'related':['eca-digital-play-store'],
},
}

I18N_PAGES = {
'en':{
 'sobre':{'title':'About','title_tag':'About | VoipSimples Blog','desc':'Who writes VoipSimples Blog and why it exists.',
  'body':'''        <p><strong>VoipSimples Blog</strong> is an editorial publication about software-as-a-service — SaaS, microSaaS and the tools small businesses use to work.</p>
        <p>Our focus is content written without jargon: explaining the SaaS model plainly, showing the metrics that matter, helping choose tools without falling into traps, and mapping the software niches worth building for.</p>
        <p>We write for two audiences: the small-business owner who needs to decide which software to use — and the entrepreneur who wants to build the next niche microSaaS.</p>'''},
 'contato':{'title':'Contact','title_tag':'Contact | VoipSimples Blog','desc':'Reach the VoipSimples Blog team.',
  'body':'''        <p>Story suggestions, corrections and content partnerships:</p>
        <p><a href="mailto:contato@voipsimples.com.br">contato@voipsimples.com.br</a></p>
        <p>We reply on business days. For guest post proposals, send the topic and a summary — we evaluate content that adds value to readers, not advertorials.</p>'''},
 'privacidade':{'title':'Privacy Policy','title_tag':'Privacy Policy | VoipSimples Blog','desc':'How VoipSimples Blog handles reader data.',
  'body':'''        <p>VoipSimples Blog collects the minimum needed to run: anonymized browsing data (analytics) and the email you voluntarily send us.</p>
        <p>We do not sell data and do not share it with third parties for marketing.</p>
        <p><strong>Advertising</strong>: this site may display third-party ads (e.g. Google AdSense). When active, those services use cookies to personalize ads — a consent notice appears on the site in that case. You can disable personalized ads in your Google ad settings.</p>
        <p>Under Brazil\'s LGPD, you can request access, correction or deletion of your data anytime at <a href="mailto:contato@voipsimples.com.br">contato@voipsimples.com.br</a>.</p>'''},
 'termos':{'title':'Terms of Use','title_tag':'Terms of Use | VoipSimples Blog','desc':'Terms of use of VoipSimples Blog.',
  'body':'''        <p>The content of VoipSimples Blog is informative and editorial — it does not constitute specific legal, accounting or technical advice. Business decisions should consider your context.</p>
        <p>Mentions of third-party products and services are made with editorial purpose; a link does not imply endorsement or commercial relationship, unless stated.</p>
        <p>Reproduction of excerpts is allowed with attribution and a link to the source.</p>'''},
},
'es':{
 'sobre':{'title':'Acerca de','title_tag':'Acerca de | VoipSimples Blog','desc':'Quién escribe el VoipSimples Blog y por qué existe.',
  'body':'''        <p><strong>VoipSimples Blog</strong> es una publicación editorial sobre software como servicio — SaaS, microSaaS y las herramientas que las pequeñas empresas usan para trabajar.</p>
        <p>Nuestro foco es el contenido escrito sin jerga: explicar el modelo SaaS de forma simple, mostrar las métricas que importan, ayudar a elegir herramientas sin caer en errores y mapear los nichos de software que valen la pena.</p>
        <p>Escribimos para dos públicos: el dueño de pequeña empresa que debe decidir qué software usar — y el emprendedor que quiere construir el próximo microSaaS de nicho.</p>'''},
 'contato':{'title':'Contacto','title_tag':'Contacto | VoipSimples Blog','desc':'Habla con el equipo del VoipSimples Blog.',
  'body':'''        <p>Sugerencias de pauta, correcciones y alianzas de contenido:</p>
        <p><a href="mailto:contato@voipsimples.com.br">contato@voipsimples.com.br</a></p>
        <p>Respondemos en días hábiles. Para propuestas de guest post, envía el tema y un resumen — evaluamos contenido que aporte al lector, no piezas publicitarias.</p>'''},
 'privacidade':{'title':'Política de Privacidad','title_tag':'Política de Privacidad | VoipSimples Blog','desc':'Cómo el VoipSimples Blog trata los datos de los lectores.',
  'body':'''        <p>VoipSimples Blog recopila lo mínimo necesario para funcionar: datos de navegación anonimizados (analítica) y el correo que nos envías voluntariamente.</p>
        <p>No vendemos datos ni los compartimos con terceros para marketing.</p>
        <p><strong>Publicidad</strong>: este sitio puede mostrar anuncios de terceros (ej.: Google AdSense). Cuando están activos, esos servicios usan cookies para personalizar anuncios — un aviso de consentimiento aparece en el sitio en ese caso. Puedes desactivar anuncios personalizados en la configuración de anuncios de Google.</p>
        <p>Bajo la LGPD de Brasil, puedes pedir acceso, corrección o eliminación de tus datos en <a href="mailto:contato@voipsimples.com.br">contato@voipsimples.com.br</a>.</p>'''},
 'termos':{'title':'Términos de Uso','title_tag':'Términos de Uso | VoipSimples Blog','desc':'Términos de uso del VoipSimples Blog.',
  'body':'''        <p>El contenido del VoipSimples Blog es informativo y editorial — no constituye asesoramiento jurídico, contable o técnico específico. Las decisiones de negocio deben considerar tu contexto.</p>
        <p>Las menciones de productos y servicios de terceros tienen propósito editorial; un enlace no implica respaldo ni relación comercial, salvo que se indique.</p>
        <p>Se permite reproducir fragmentos con atribución y enlace a la fuente.</p>'''},
},
}
