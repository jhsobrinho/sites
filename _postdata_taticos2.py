# -*- coding: utf-8 -*-
# Rodada de taticos — selo verde, flows, templates meta, api vs baileys
POSTS_ALGO = [
{
 'slug':'selo-verde-whatsapp',
 'tag':'WhatsApp',
 'title':'Selo verde no WhatsApp: o que é, quem consegue e como pedir o verificado',
 'title_tag':'Selo verde no WhatsApp | Algoritmo Vivo',
 'desc':'O selo verde do WhatsApp (check de conta verificada) não é pra todo mundo: requisitos reais, diferença pra conta comum e o caminho pra solicitar.',
 'breadcrumb':'Selo verde no WhatsApp',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Todo empresário já viu: o WhatsApp de certas empresas mostra o <strong>nome da marca em vez do número</strong>, com um <strong>selo de verificação</strong> ao lado. É o "selo verde" — e ele muda a conversa: cliente confia antes mesmo de ler a primeira mensagem. Mas ele não é um botão que se compra — <strong>é um status que a Meta concede, e não pra qualquer conta.</strong></p>

      <h2>O que o selo verde realmente significa</h2>
      <p>O selo verde é o marcador de <strong>Official Business Account (OBA)</strong> — a Meta confirmou que aquela conta pertence a uma marca real e notável. O efeito prático mais importante não é o ícone: é que <strong>o nome da empresa aparece no lugar do número</strong>, inclusive pra quem nunca salvou o contato. Em termos de credibilidade e taxa de resposta, é a diferença entre "empresa" e "número desconhecido".</p>

      <h2>Os requisitos reais (sem lenda)</h2>
      <ul>
        <li><b>Estar na API oficial do WhatsApp Business</b> — o app gratuito não tem como; o selo só existe pra contas na API (via BSP/provedor oficial).</li>
        <li><b>Conta verificada no Meta Business Manager</b> — empresa validada com documentação (CNPJ, site, dados comerciais).</li>
        <li><b>Verificação em 2 etapas ativada</b> no número.</li>
        <li><b>Notabilidade da marca</b> — o requisito subjetivo: a Meta quer prova de que a empresa é conhecida (menções em mídia, presença online consistente). Não é exigência de tamanho mínimo, mas marca sem nenhuma referência pública tende a ser negada.</li>
      </ul>
      <p>Importante: <strong>não custa nada e não dá pra "comprar"</strong>. Qualquer serviço vendendo selo verde garantido é golpe — a concessão é exclusiva da Meta.</p>

      <h2>Como pedir (o caminho honesto)</h2>
      <ol>
        <li>Migre pra API oficial através de um provedor autorizado — a conta vira WABA.</li>
        <li>Complete a verificação da empresa no Meta Business Manager (documentos, site ativo).</li>
        <li>Construa notabilidade: site, Google Meu Negócio, menções, presença consistente.</li>
        <li>Peça a OBA no painel do provedor/WABA — a Meta analisa e responde em semanas.</li>
      </ol>
      <p>Se negarem? Dá pra pedir de novo depois — normalmente o que falta é notabilidade, então o trabalho é reforçar presença pública antes da nova tentativa.</p>

      <h2>Por que vale o esforço</h2>
      <p>A taxa de abertura e resposta do WhatsApp Business depende de <strong>confiança</strong>. Número desconhecido pedindo Pix é ignorado; marca verificada com nome exibido é respondida. O selo é o atalho pra essa confiança — e é grátis, só exige estar na API e ter marca verificável.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('O selo verde do WhatsApp é pago?','Não — a concessão é gratuita e feita exclusivamente pela Meta. Não existe "comprar" o selo; qualquer serviço cobrando pra "garantir" o verificado é golpe. O único caminho é a API oficial + verificação da empresa + notabilidade da marca.'),
   ('Meu WhatsApp Business comum consegue o selo?','Não — o selo verde só existe pra contas na API oficial do WhatsApp Business (WABA), acessada via provedor autorizado. O app gratuito não tem como solicitar.'),
   ('O que muda na prática com o selo verde?','O efeito principal: o nome da empresa aparece no lugar do número de telefone pra qualquer contato — inclusive quem não salvou. Isso aumenta confiança e taxa de resposta, além do selo visual de verificação.'),
   ('Minha empresa pequena consegue?','Pode conseguir — não há exigência de tamanho mínimo formal. Mas a Meta pede "notabilidade": a marca precisa ter presença pública verificável (site, Google Meu Negócio, menções). Empresa sem nenhuma referência online tende a ser negada na primeira tentativa.'),
 ],
 'cta':('Estar na API é o primeiro passo pro selo.','Quero migrar pra API oficial'),
 'related':[
   ('chatbot-whatsapp-api-oficial.html','Chatbot com API oficial','A base técnica pra tudo isso'),
   ('numero-banido-whatsapp.html','Número banido?','O que derruba a conta'),
   ('varios-atendentes-whatsapp.html','Vários atendentes','Time inteiro no mesmo número'),
 ],
},
{
 'slug':'whatsapp-flows',
 'tag':'WhatsApp',
 'title':'WhatsApp Flows: o formulário dentro da conversa que ninguém abandona',
 'title_tag':'WhatsApp Flows | Algoritmo Vivo',
 'desc':'WhatsApp Flows é o formulário nativo do WhatsApp: agendar, orçar, cadastrar sem o cliente sair da conversa — e sem o abandono do link externo.',
 'breadcrumb':'WhatsApp Flows',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Toda empresa já passou por isso: cliente quer agendar/orçar/cadastrar, você manda um link — e a conversa morre ali. <strong>O link externo é o maior abandono do WhatsApp</strong>: a pessoa sai da conversa, abre uma página, trava e não volta. O <strong>WhatsApp Flows</strong> resolve isso colocando o formulário <strong>dentro</strong> da conversa.</p>

      <h2>O que é o Flows</h2>
      <p>É o formulário nativo do WhatsApp Business — telas com campos (texto, data, múltipla escolha, dropdown) que abrem dentro do próprio chat. O cliente preenche sem sair da conversa, e a empresa recebe as respostas estruturadas — não texto solto pra alguém copiar.</p>

      <h2>Onde ele ganha na prática</h2>
      <ul>
        <li><b>Agendamento</b> — escolhe data e horário num seletor, sem vai-e-vem de "qual dia pode?"</li>
        <li><b>Orçamento</b> — coleta o que falta (tipo, quantidade, medida) antes de chegar no humano</li>
        <li><b>Cadastro/lead</b> — nome, contato, interesse — capturado estruturado, direto pro CRM</li>
        <li><b>Pesquisa/NPS</b> — nota e comentário no chat, taxa de resposta muito maior que link externo</li>
      </ul>

      <h2>Por que a conversão é melhor que link externo</h2>
      <ol>
        <li><b>Zero saída</b>: o cliente nunca deixa o WhatsApp — não tem página lenta, login ou formulário externo quebrando o fluxo.</li>
        <li><b>Contexto mantido</b>: a conversa continua na mesma tela — a IA ou o atendente já pega as respostas e continua o atendimento.</li>
        <li><b>Dado estruturado</b>: resposta vem campo a campo, pronta pro sistema — não um textão pra interpretar.</li>
      </ol>

      <h2>A combinação que muda o jogo: IA + Flows</h2>
      <p>O poder real é quando a <strong>IA decide quando disparar o Flow</strong>: cliente quer agendar? a IA manda o formulário de data. Pediu orçamento? o Flow coleta os dados e a IA já passa qualificado. O cliente sente que "conversou e resolveu" — nunca que "preencheu formulário".</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('O que é o WhatsApp Flows?','É o formulário nativo do WhatsApp Business: telas com campos (texto, data, escolha, dropdown) que o cliente preenche dentro da própria conversa, sem abrir link externo. As respostas chegam estruturadas pra empresa.'),
   ('Precisa da API pra usar Flows?','Sim — o Flows só funciona na API oficial do WhatsApp Business (WABA). O app gratuito não tem esse recurso.'),
   ('Que tipo de formulário dá pra fazer?','Agendamento (data/hora), cadastro de lead, orçamento com campos, pesquisa de satisfação — qualquer coleta de dados que hoje é feita por link externo ou vai-e-vem de mensagens.'),
   ('O cliente precisa sair do WhatsApp pra preencher?','Não — é exatamente o ponto: o formulário abre dentro da conversa. Não há saída pra página externa, que é onde a maioria dos leads se perde.'),
 ],
 'cta':('Formulário dentro do chat, dado estruturado.','Quero ver o Flows na prática'),
 'related':[
   ('chatbot-whatsapp-api-oficial.html','API oficial','A base pra rodar Flows'),
   ('ia-para-clinicas.html','IA para clínicas','Agendamento é Flows na veia'),
   ('pdv-cardapio-digital.html','Cardápio digital','O formulário virando pedido'),
 ],
},
{
 'slug':'templates-meta-whatsapp',
 'tag':'WhatsApp',
 'title':'Templates Meta: como escrever mensagem de WhatsApp que aprova de primeira',
 'title_tag':'Templates Meta | Algoritmo Vivo',
 'desc':'Templates de mensagem do WhatsApp Business: o que a Meta aprova, o que rejeita e a estrutura que passa de primeira — pra disparo e automação.',
 'breadcrumb':'Templates Meta',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Pra disparar mensagem pro cliente fora da janela de 24h, o WhatsApp Business (API) exige <strong>templates aprovados pela Meta</strong> — modelos pré-definidos que passam por análise. <strong>E a maior parte dos templates é reprovada por erros evitáveis</strong>: texto promocional demais, formatação errada, pedido de dado sensível. Saber o que a Meta quer é a diferença entre aprovar em minutos e brigar com rejeição por dias.</p>

      <h2>Os 3 tipos de template</h2>
      <ul>
        <li><b>Utilidade (Utility)</b> — confirmação, status, lembrete, recibo. O mais fácil de aprovar.</li>
        <li><b>Marketing</b> — promoção, oferta, reengajamento. O mais vigiado e mais rejeitado.</li>
        <li><b>Autenticação</b> — código de verificação, login.</li>
      </ul>
      <p>A categoria importa porque muda o custo por mensagem e a chance de aprovação — e a Meta recategoriza automaticamente se achar que você classificou errado.</p>

      <h2>O que a Meta rejeita (e por quê)</h2>
      <ul>
        <li><b>Promocional disfarçado de utilidade</b> — "seu pedido saiu, aproveite e compre mais!" vira marketing (ou é rejeitado).</li>
        <li><b>Pedido de dado sensível</b> — CPF completo, senha, dados de cartão: proibido.</li>
        <li><b>Texto ameaçador ou alarmista</b> — pressão falsa, urgência artificial.</li>
        <li><b>Gramática/formatação ruim</b> — erros ortográficos, variável vazia, url suspeita.</li>
        <li><b>Spam de variáveis</b> — template que é só placeholder sem contexto.</li>
      </ul>

      <h2>A estrutura que aprova de primeira</h2>
      <ol>
        <li><b>Contexto claro no topo</b>: "Olá {{1}}, sobre seu pedido na Loja X..." — o cliente sabe de onde veio.</li>
        <li><b>Variáveis com propósito</b>: {{1}} = nome, {{2}} = nº do pedido — nunca variável solta sem sentido.</li>
        <li><b>Uma ação só</b>: botão ou resposta clara — não 3 pedidos diferentes no mesmo texto.</li>
        <li><b>Opt-out implícito ou explícito</b>: tom não-spam, deixando claro que o cliente pediu aquele contato.</li>
        <li><b>Curto e útil</b>: a Meta premia mensagem que o cliente acharia razoável receber.</li>
      </ol>

      <h2>O teste mental</h2>
      <p>Antes de enviar, pergunte: <strong>"se eu recebesse isso de um número que conheço, eu acharia OK ou spam?"</strong> Se a resposta hesita, a Meta vai rejeitar. Template bom é o que o cliente queria receber — confirmação, status, lembrete que ele pediu.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('Por que meu template do WhatsApp foi rejeitado?','Os motivos mais comuns: conteúdo promocional classificado como utilidade, pedido de dado sensível (CPF, senha), texto alarmista, erros de gramática, variáveis vazias ou URL suspeita. A Meta reprova automático nesses casos.'),
   ('Quanto tempo a Meta leva pra aprovar um template?','Normalmente de minutos a algumas horas — templates de utilidade bem escritos costumam passar rápido. Templates de marketing podem demorar mais ou ser rejeitados com mais frequência.'),
   ('Posso mandar promoção por template?','Sim — mas precisa ser classificado como Marketing (não Utility). Template de marketing é permitido, só mais vigiado: não pode prometer falso, pressionar ou pedir dado sensível.'),
   ('Template é obrigatório pra qualquer mensagem?','Não — dentro da janela de 24h (cliente mandou mensagem nas últimas 24h) você responde livre. Template só é obrigatório pra iniciar conversa fora da janela: disparo, lembrete, notificação.'),
 ],
 'cta':('Template aprovado é disparo que chega.','Quero automatizar meus envios'),
 'related':[
   ('disparo-em-massa-whatsapp.html','Disparo em massa','Onde o template entra'),
   ('numero-banido-whatsapp.html','Número banido?','O erro que custa a conta'),
   ('follow-up-de-orcamento-automatico.html','Follow-up automático','Template na prática'),
 ],
},
{
 'slug':'api-oficial-vs-baileys',
 'tag':'WhatsApp',
 'title':'API oficial vs Baileys: o que ninguém conta sobre o risco real de banimento',
 'title_tag':'API oficial vs Baileys | Algoritmo Vivo',
 'desc':'Baileys e automações "piratas" de WhatsApp funcionam até serem banidas — o custo real da gambiarra vs a API oficial, e por que a conta some sem aviso.',
 'breadcrumb':'API oficial vs Baileys',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Quem pesquisa automação de WhatsApp rápido encontra a tentação: Baileys, Evolution API, "conexão pirata" — <strong>robôs que simulam o app do WhatsApp sem passar pela Meta</strong>. Funciona, é de graça ou barato, e promete tudo que a API oficial cobra. Até o dia em que a conta simplesmente para — <strong>banida, sem aviso e sem o número de volta</strong>.</p>

      <h2>O que é o Baileys (e similares)</h2>
      <p>Baileys é uma biblioteca não-oficial que finge ser o WhatsApp Web — conecta sua conta e deixa automatizar envio sem a API oficial. Atraente porque pula custos e aprovações. O problema: <strong>viola os termos de serviço do WhatsApp</strong>. A Meta detecta (padrão de uso robótico, conexões simultâneas, volume anormal) e bane — o número inteiro, não a automação.</p>

      <h2>O custo real da gambiarra</h2>
      <ul>
        <li><b>Banimento sem aviso</b>: a conta para de funcionar de um dia pro outro — e o número comercial que o cliente conhece some.</li>
        <li><b>Sem suporte</b>: não tem a quem recorrer — você usou um método não-autorizado.</li>
        <li><b>Instabilidade constante</b>: cada atualização do WhatsApp quebra a gambiarra; o sistema fica caindo.</li>
        <li><b>Escalabilidade zero</b>: volume alto = banimento mais rápido. Crescer na gambiarra é acelerar pra parede.</li>
      </ul>

      <h2>O que a API oficial dá de volta</h2>
      <ol>
        <li><b>A conta é sua, autorizada</b> — não corre risco de ser derrubada por automação legítima.</li>
        <li><b>Escalável</b> — os limites crescem com a qualidade do número (tiers de envio), não quebram.</li>
        <li><b>Recursos de verdade</b> — Flows, templates, múltiplos atendentes, verificação de marca (selo verde).</li>
        <li><b>Suporte e SLA</b> — via provedor oficial, não fórum de GitHub.</li>
      </ol>

      <h2>A conta que fecha</h2>
      <p>A pergunta certa não é "funciona?" — é <strong>"quanto custa perder meu número comercial?"</strong> Se o número do WhatsApp é ativo da empresa (clientes salvos, histórico, reputação), o risco da gambiarra não compensa a economia. A API oficial custa por mensagem de negócio — e é o único caminho que não pode sumir amanhã.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('Baileys é ilegal ou só arriscado?','Não é ilegal, mas viola os termos de serviço do WhatsApp — a Meta bane contas detectadas usando automação não-oficial. O risco não é multa: é perder o número comercial sem aviso.'),
   ('Minha conta pode ser banida usando Baileys?','Sim — e é o risco real. A Meta detecta padrões de uso robótico e conexões não-oficiais; o banimento atinge o número inteiro, sem aviso e com pouca chance de recuperação.'),
   ('Por que tanta gente ainda usa Baileys?','Porque funciona de graça e rápido — atrai quem quer testar ou economizar. Mas a conta fica sempre sob risco; quem escala acaba sendo banido ou migrando pra API oficial depois de perder o número.'),
   ('A API oficial é muito cara?','O custo é por conversa iniciada pela empresa (template) — geralmente centavos por mensagem. Contra o custo de perder um número comercial ativo, o preço da API oficial é seguro, não gasto.'),
 ],
 'cta':('Não arrisque seu número comercial na gambiarra.','Quero a API oficial com suporte'),
 'related':[
   ('numero-banido-whatsapp.html','Número banido?','O que fazer quando já caiu'),
   ('chatbot-whatsapp-api-oficial.html','API oficial na prática','O que ela entrega'),
   ('selo-verde-whatsapp.html','Selo verde','Só existe na API oficial'),
 ],
},
]

POSTS_MAVIX = [
{
 'slug':'selo-verde-whatsapp',
 'tag':'WhatsApp',
 'title':'Selo verde no WhatsApp: requisitos reais e como pedir',
 'title_tag':'Selo verde no WhatsApp | Mavi',
 'desc':'O selo verde do WhatsApp mostra o nome da marca no lugar do número — não é comprado, é concedido pela Meta. Requisitos e o caminho pra pedir.',
 'breadcrumb':'Selo verde no WhatsApp',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>O selo verde faz a marca aparecer <strong>no lugar do número</strong> no WhatsApp — cliente confia antes de ler a mensagem. Mas não é botão comprável: <strong>é status que a Meta concede, e não pra qualquer conta.</strong></p>

          <h2>O que é, sem lenda</h2>
          <p>O selo marca a <strong>Official Business Account</strong> — a Meta confirmou que a conta é de uma marca real e notável. O efeito mais valioso nem é o ícone: é o <strong>nome da empresa no lugar do número</strong>, inclusive pra quem não salvou o contato.</p>

          <h2>Requisitos reais</h2>
          <ul>
            <li><b>API oficial</b> — o app gratuito não tem como</li>
            <li><b>Empresa verificada</b> no Meta Business Manager (CNPJ, site, dados)</li>
            <li><b>2FA ativado</b> no número</li>
            <li><b>Notabilidade</b> — marca com presença pública verificável</li>
          </ul>
          <p><strong>Não custa nada e não se compra</strong> — quem vende selo verde garantido é golpe.</p>

          <h2>Como pedir</h2>
          <ol>
            <li>Migre pra API oficial (WABA via provedor).</li>
            <li>Verifique a empresa no Business Manager.</li>
            <li>Reforce a presença pública da marca.</li>
            <li>Solicite a OBA no painel — a Meta responde em semanas.</li>
          </ol>
          <p>A Mavi roda sobre a API oficial — o caminho pro selo já começa certo.</p>
          <p><a href="../lp/whatsapp/">Quero estar na API oficial — chama a Mavi.</a></p>''',
 'faq':[
   ('O selo verde é pago?','Não — é gratuito e concedido só pela Meta. Não existe "comprar"; quem vende selo garantido é golpe. O caminho é API oficial + empresa verificada + marca notável.'),
   ('O WhatsApp comum consegue o selo?','Não — o selo só existe na API oficial (WABA). O app gratuito não tem como solicitar.'),
   ('O que muda na prática?','O nome da empresa aparece no lugar do número pra qualquer contato — aumenta confiança e taxa de resposta, além do selo de verificação visual.'),
   ('Empresa pequena consegue?','Pode — sem exigência de tamanho mínimo formal. Mas a Meta pede notabilidade: presença pública verificável. Marca sem referência online tende a ser negada de início.'),
 ],
 'cta_inline':'Quero estar na API oficial — chama a Mavi.',
},
{
 'slug':'whatsapp-flows',
 'tag':'WhatsApp',
 'title':'WhatsApp Flows: formulário dentro do chat que ninguém abandona',
 'title_tag':'WhatsApp Flows | Mavi',
 'desc':'Flows é o formulário nativo do WhatsApp — agendar, orçar e cadastrar sem o cliente sair da conversa, acabando com o abandono do link externo.',
 'breadcrumb':'WhatsApp Flows',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Cliente quer agendar? Você manda um link — e a conversa morre. <strong>O link externo é o maior abandono do WhatsApp.</strong> O Flows coloca o formulário <strong>dentro</strong> da conversa.</p>

          <h2>O que é</h2>
          <p>Formulário nativo do WhatsApp Business: telas com campos (texto, data, escolha) que abrem no próprio chat. O cliente preenche sem sair, e você recebe as respostas estruturadas.</p>

          <h2>Onde ganha</h2>
          <ul>
            <li><b>Agendamento</b> — data/hora num seletor, sem vai-e-vem</li>
            <li><b>Orçamento</b> — coleta os dados antes de chegar no humano</li>
            <li><b>Cadastro</b> — lead estruturado direto pro CRM</li>
            <li><b>Pesquisa</b> — nota e comentário no chat, sem link</li>
          </ul>

          <h2>Por que converte mais</h2>
          <ol>
            <li><b>Zero saída</b> — nunca deixa o WhatsApp, não trava em página externa.</li>
            <li><b>Contexto mantido</b> — a conversa continua, a IA já pega as respostas.</li>
            <li><b>Dado estruturado</b> — campo a campo, pronto pro sistema.</li>
          </ol>
          <p>A combinação que muda o jogo: <strong>a IA decide quando mandar o Flow</strong> — e o cliente sente que conversou, não que preencheu formulário.</p>
          <p><a href="../lp/whatsapp/">Veja o Flows funcionando — chama a Mavi.</a></p>''',
 'faq':[
   ('O que é o WhatsApp Flows?','O formulário nativo do WhatsApp Business: campos que o cliente preenche dentro da própria conversa, sem link externo. As respostas chegam estruturadas.'),
   ('Precisa da API pra usar?','Sim — o Flows só existe na API oficial (WABA). O app gratuito não tem o recurso.'),
   ('Que formulário dá pra fazer?','Agendamento, cadastro, orçamento com campos, pesquisa — qualquer coleta que hoje vai por link externo ou vai-e-vem de mensagens.'),
   ('O cliente sai do WhatsApp?','Não — é o ponto: o formulário abre dentro da conversa, eliminando o abandono do link externo.'),
 ],
 'cta_inline':'Veja o Flows funcionando — chama a Mavi.',
},
{
 'slug':'templates-meta-whatsapp',
 'tag':'WhatsApp',
 'title':'Templates Meta: a estrutura de mensagem que aprova de primeira',
 'title_tag':'Templates Meta | Mavi',
 'desc':'Templates do WhatsApp Business: o que a Meta aprova, o que rejeita e a estrutura que passa rápido — pra disparo e automação fora da janela de 24h.',
 'breadcrumb':'Templates Meta',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Pra falar com o cliente fora da janela de 24h, a API exige <strong>template aprovado pela Meta</strong>. E a maioria é reprovada por erro evitável — texto promocional demais, variável vazia, pedido de dado sensível.</p>

          <h2>Os 3 tipos</h2>
          <ul>
            <li><b>Utilidade</b> — confirmação, status, lembrete. Aprova mais fácil.</li>
            <li><b>Marketing</b> — promoção, reengajamento. Mais vigiado.</li>
            <li><b>Autenticação</b> — código de verificação.</li>
          </ul>
          <p>A categoria muda o custo e a chance de aprovar — e a Meta recategoriza se você errar.</p>

          <h2>O que é rejeitado</h2>
          <ul>
            <li>Promoção disfarçada de utilidade</li>
            <li>Pedido de dado sensível (CPF, senha, cartão)</li>
            <li>Texto alarmista ou pressão falsa</li>
            <li>Erro de gramática, variável vazia, URL suspeita</li>
          </ul>

          <h2>A estrutura que passa</h2>
          <ol>
            <li><b>Contexto no topo</b>: "sobre seu pedido na Loja X" — o cliente sabe a origem.</li>
            <li><b>Variável com propósito</b>: {{1}}=nome, {{2}}=pedido.</li>
            <li><b>Uma ação só</b>: botão ou resposta clara.</li>
            <li><b>Tom de mensagem desejada</b>: algo que o cliente esperava receber.</li>
          </ol>
          <p>O teste: <strong>"eu acharia OK receber isso?"</strong> Se hesita, a Meta rejeita.</p>
          <p><a href="../lp/whatsapp/">Quero disparo que chega — chama a Mavi.</a></p>''',
 'faq':[
   ('Por que o template foi rejeitado?','Motivos comuns: promoção disfarçada de utilidade, pedido de dado sensível, texto alarmista, gramática ruim, variável vazia ou URL suspeita.'),
   ('Quanto tempo pra aprovar?','De minutos a horas — utilidade bem escrita passa rápido; marketing demora mais e rejeita mais.'),
   ('Posso mandar promoção?','Sim, mas classificado como Marketing — permitido, só mais vigiado: nada de promessa falsa ou pressão.'),
   ('Template é sempre obrigatório?','Não — dentro da janela de 24h você responde livre. Só é obrigatório pra iniciar conversa fora da janela: disparo, lembrete, notificação.'),
 ],
 'cta_inline':'Quero disparo que chega — chama a Mavi.',
},
{
 'slug':'api-oficial-vs-baileys',
 'tag':'WhatsApp',
 'title':'API oficial vs Baileys: o custo real de automatizar WhatsApp na gambiarra',
 'title_tag':'API oficial vs Baileys | Mavi',
 'desc':'Baileys e automações piratas funcionam até a conta ser banida — o risco real da conexão não-oficial vs a API oficial, sem romantismo.',
 'breadcrumb':'API oficial vs Baileys',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Baileys, Evolution API, "conexão pirata": robôs que simulam o WhatsApp sem passar pela Meta. <strong>Funciona, é barato — até a conta ser banida sem aviso, e o número comercial sumir.</strong></p>

          <h2>O que é a gambiarra</h2>
          <p>Baileys é biblioteca não-oficial que finge ser o WhatsApp Web pra automatizar envio. Atraente porque pula custo e aprovação — mas <strong>viola os termos do WhatsApp</strong>. A Meta detecta o padrão robótico e bane o número inteiro.</p>

          <h2>O custo real</h2>
          <ul>
            <li><b>Banimento sem aviso</b> — o número que o cliente conhece some</li>
            <li><b>Sem suporte</b> — método não-autorizado não tem a quem recorrer</li>
            <li><b>Instável</b> — cada update do WhatsApp quebra a gambiarra</li>
            <li><b>Não escala</b> — volume alto = banimento mais rápido</li>
          </ul>

          <h2>O que a API devolve</h2>
          <ol>
            <li><b>Conta autorizada</b> — não cai por automação legítima</li>
            <li><b>Escala de verdade</b> — tiers crescem com a qualidade</li>
            <li><b>Recursos reais</b> — Flows, templates, multi-atendente, selo</li>
            <li><b>Suporte</b> — provedor oficial, não fórum de GitHub</li>
          </ol>
          <p>A pergunta não é "funciona?" — é <strong>"quanto custa perder meu número comercial?"</strong> Se o número é ativo da empresa, a economia da gambiarra não compensa.</p>
          <p><a href="../lp/whatsapp/">Quero automação sem risco — chama a Mavi.</a></p>''',
 'faq':[
   ('Baileys é ilegal?','Não é crime — mas viola os termos de serviço do WhatsApp. O risco é banimento do número, não multa: a conta some sem aviso.'),
   ('Posso ser banido usando Baileys?','Sim — e é o risco real. A Meta detecta o padrão não-oficial e bane o número inteiro, com pouca chance de recuperação.'),
   ('Por que ainda usam?','Porque é de graça e rápido pra testar. Mas quem escala acaba banido ou migrando pra API depois de perder o número.'),
   ('A API é cara?','O custo é por conversa iniciada — centavos por mensagem. Contra perder o número comercial ativo, é seguro, não gasto.'),
 ],
 'cta_inline':'Quero automação sem risco — chama a Mavi.',
},
]
