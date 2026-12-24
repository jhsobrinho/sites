# -*- coding: utf-8 -*-
# Leva 3 do blog satelite VoipSimples — posts 23-30, fechando 30 artigos (marco AdSense)
# Regra de linkagem (PRD §4 + playbook R1): links externos SOMENTE pra fontes oficiais/
# institucionais (Meta, Google, WhatsApp, Instagram, registro.br, gov.br, Sebrae) e pros
# nossos sites (~1 a cada 5 posts, ancora variada). NUNCA link pra concorrente — nome no texto, sem href.
# Links nesta leva: 'marketing-whatsapp-permitido' -> post do algo (disparo em massa),
# 'agendamento-online' -> post do algo (reduzir faltas em clinicas).

POSTS3 = [
{
 'slug':'saas-vs-planilha',
 'cat':'Escolha',
 'title':'SaaS vs planilha: quando a planilha vira o problema',
 'title_tag':'SaaS vs planilha | VoipSimples Blog',
 'desc':'A planilha é o primeiro "sistema" de toda empresa — e o primeiro a quebrar. Os sinais exatos de que ela virou o gargalo.',
 'breadcrumb':'SaaS vs planilha',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Toda empresa brasileira começa na planilha: controle de estoque, lista de clientes, contas a pagar. Ela é grátis, flexível e todo mundo sabe usar — por isso dura tanto. Mas a mesma flexibilidade que a faz boa no início é o que a derruba quando a operação cresce.</p>

        <h2>Os sinais de que quebrou</h2>
        <ul>
          <li><b>Versões paralelas</b>: "planilha_final_v3_REVISADA(2).xlsx" — ninguém sabe qual é a verdade</li>
          <li><b>Dois editores, um conflito</b>: alguém sobrescreveu o dado de alguém e a informação morreu</li>
          <li><b>Zero ação</b>: a planilha registra, mas não lembra, não dispara, não alerta — tudo depende de alguém olhar</li>
          <li><b>Dependência de dono</b>: só o fulano que fez entende a lógica — ele saiu de férias e o processo parou</li>
          <li><b>Sem histórico</b>: o que mudou, quando, por quem — não existe rastro</li>
        </ul>

        <h2>O que o SaaS resolve estruturalmente</h2>
        <p>O SaaS resolve o que a planilha não tem como resolver: <strong>uma verdade só</strong> (todos veem o mesmo dado ao mesmo tempo), <strong>ação automática</strong> (lembrete, cobrança, status mudando sozinho), <strong>permissão</strong> (cada um vê e edita o que deve) e <strong>histórico</strong> (auditoria de tudo). E a parte menos óbvia: o processo vira <em>propriedade da empresa</em>, não da memória de um funcionário.</p>

        <h2>Onde a planilha continua certa</h2>
        <p>Análise pontual, rascunho, cálculo rápido, importação/exportação de dados — a planilha morre como <em>sistema</em> e continua ótima como <em>ferramenta</em>. O erro não é usar planilha; é usar planilha como espinha dorsal de processo que exige ação e controle. Regra prática: se o processo tem dono, prazo e consequência de erro — ele merece um sistema.</p>''',
 'faq':[
   ('Quando a planilha deixa de ser suficiente?','Quando aparecem os sinais: versões paralelas e conflito de edição, zero automação (nada dispara sozinho), dependência de quem criou o arquivo, e ausência de histórico de quem mudou o quê.'),
   ('O que um SaaS faz que a planilha não faz?','Uma única fonte de verdade em tempo real, automação (lembretes, cobranças, status), permissões por papel e auditoria completa. O processo vira ativo da empresa em vez de morar na memória de um funcionário.'),
   ('Devo abandonar planilha de vez?','Não — a planilha continua excelente pra análise pontual e rascunho. O que muda é o papel dela: sai de "sistema que roda o processo" pra "ferramenta de análise e exportação".'),
   ('Qual o maior risco da planilha como sistema?','A dependência de dono: quando o criador sai (férias, desligamento), a lógica do processo sai junto. Processo crítico merece estar num sistema que qualquer um opera — não num arquivo que só um entende.'),
 ],
 'related':['o-que-e-crm','o-que-e-saas','erp-o-que-e'],
},
{
 'slug':'erp-o-que-e',
 'cat':'Fundamentos',
 'title':'O que é ERP: o sistema que liga as partes da empresa',
 'title_tag':'O que é ERP | VoipSimples Blog',
 'desc':'ERP é o sistema que integra financeiro, estoque, vendas e operação num dado só — a diferença entre "cada setor com sua planilha" e "uma verdade só".',
 'breadcrumb':'O que é ERP',
 'readtime':'6 min de leitura',
 'prose':'''
        <p>ERP é Enterprise Resource Planning — planejamento dos recursos da empresa. Nome pomposo pra uma ideia simples: <strong>um sistema só onde entra a venda, baixa o estoque, gera o financeiro e emite a nota</strong> — cada setor vendo a mesma informação em vez de manter a sua versão.</p>

        <h2>O problema que ele resolve</h2>
        <p>Sem ERP, cada setor tem sua verdade: vendas tem a planilha de vendas, estoque tem a de estoque, financeiro a de contas. O produto vende sem baixar, o cliente fatura sem cobrar, e a reunião de fechamento é três números diferentes pra mesma pergunta. O ERP não é um software a mais — é <strong>a eliminação da pergunta "qual número é o certo?"</strong></p>

        <h2>O que um ERP típico cobre</h2>
        <ul>
          <li><b>Financeiro</b>: contas a pagar/receber, fluxo de caixa, conciliação</li>
          <li><b>Vendas</b>: pedidos, orçamentos, emissão de nota fiscal</li>
          <li><b>Estoque e compras</b>: entrada/saída, inventário, reposição</li>
          <li><b>Fiscal</b>: obrigações, SPED, integração com contador</li>
        </ul>

        <h2>ERP não é sinônimo de gigante</h2>
        <p>A fama do ERP é de projeto caro e demorado — verdade pra SAP e similares em indústria grande. Pra pequeno negócio existem ERPs SaaS leves: implantação em dias, mensalidade acessível, cobertura do essencial (venda → estoque → financeiro → nota). A régua é o mesmo princípio de todo software: <strong>compre o tamanho do seu problema, não o do problema do gigante</strong>.</p>

        <h2>Quando é a hora</h2>
        <p>Três gatilhos típicos: o financeiro parou de fechar sem retrabalho; o estoque passou a desmentir a prateleira; ou a nota fiscal virou gargalo manual diário. Antes disso, ferramentas separadas resolvem; depois disso, cada mês sem ERP é dinheiro saindo pelo vão entre as planilhas.</p>''',
 'faq':[
   ('O que é ERP?','ERP é Enterprise Resource Planning — sistema que integra financeiro, estoque, vendas e fiscal num banco de dados único. Todos os setores veem o mesmo número; a venda baixa o estoque e gera o contas a receber automaticamente.'),
   ('Pequena empresa precisa de ERP?','Precisa quando as partes deixam de conversar: estoque desmente prateleira, financeiro não fecha sem retrabalho, nota fiscal vira gargalo manual. Existem ERPs SaaS leves feitos pra pequeno negócio — não é coisa de empresa grande.'),
   ('Qual a diferença entre ERP e CRM?','O CRM cuida do relacionamento com o cliente (leads, funil, histórico). O ERP cuida da operação interna (estoque, financeiro, fiscal). Empresas maduras usam os dois integrados — a venda fecha no CRM e dispara o pedido no ERP.'),
   ('ERP substitui o contador?','Não — o ERP organiza e automatiza a operação fiscal (notas, obrigações), mas o contador continua como responsável técnico e estratégico. O ERP faz o contador trabalhar melhor, não o dispensa.'),
 ],
 'related':['o-que-e-crm','saas-vs-planilha','api-e-integracao'],
},
{
 'slug':'agendamento-online',
 'cat':'Operação',
 'title':'Agendamento online: como tirar a marcação de horário do telefone',
 'title_tag':'Agendamento online | VoipSimples Blog',
 'desc':'Toda clínica, salão e consultório conhece o custo: telefone tocando pra marcar horário. O agendamento online transforma isso em fluxo que se resolve sozinho.',
 'breadcrumb':'Agendamento online',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Se você atende por horário — clínica, salão, consultório, assistência — conhece a matemática ruim: cada agendamento é uma ligação ou troca de mensagens, cada falta é uma cadeira vazia e dinheiro perdido, e o recepcionista passa o dia <strong>sendo uma agenda humana</strong>. O agendamento online resolve as três coisas de uma vez.</p>

        <h2>O que muda na operação</h2>
        <ul>
          <li><b>O cliente marca sozinho</b>: vê os horários livres e agenda — às 23h, no feriado, sem esperar você atender</li>
          <li><b>A confirmação é automática</b>: lembrete no dia anterior; quem não confirma libera o horário pra outro</li>
          <li><b>A falta cai</b>: confirmação automática reduz no-show drasticamente — no segmento de saúde, um terço das faltas some só com lembrete</li>
          <li><b>O remanejo é instantâneo</b>: remarcar vira dois cliques, não nova ligação</li>
        </ul>

        <h2>A parte que ninguém olha: o filtro</h2>
        <p>Agendamento online sem filtro vira bagunça — o cliente marca errado, no serviço errado, no profissional errado. O desenho certo tem <strong>regras na frente</strong>: duração por serviço, janela mínima pra remarcar, e um filtro de qualificação (o que o cliente precisa?) antes de oferecer horário. É aí que a automação com IA no <a href="https://www.whatsapp.com/business/" rel="noopener">WhatsApp</a> se destaca: o bot qualifica, oferece horário e confirma — sem ninguém tocar no processo.</p>

        <h2>A métrica que muda tudo: a taxa de falta</h2>
        <p>No-show é a métrica mais subestimada do setor — cada falta é receita direta perdida. As alavancas que funcionam: lembrete automático, confirmação ativa (o cliente precisa responder SIM), e política de remarcação fácil (o cliente que remarca não falta — falta quem desiste de avisar). Uma <a href="https://algoritmovivo.com.br/blog/reduzir-faltas-clinicas.html" rel="noopener">análise detalhada das táticas anti-falta</a> mostra o quanto essa conta movimenta numa clínica real.</p>''',
 'faq':[
   ('O que é agendamento online?','É o sistema que permite o cliente marcar horário sozinho — vê a agenda livre, agenda, recebe lembrete e confirma automaticamente. Elimina a marcação por telefone e reduz faltas com confirmação ativa.'),
   ('Agendamento online reduz falta?','Sim — o lembrete automático e a confirmação ativa (o cliente responde SIM pra manter o horário) derrubam drasticamente o no-show. Somado à remarcação fácil, o cliente que avisa deixa de ser falta.'),
   ('Preciso de site pra ter agendamento online?','Não — plataformas de agendamento funcionam por link direto (o cliente recebe no WhatsApp e marca), ou integradas ao atendimento: a IA qualifica e agenda dentro da conversa, sem site nenhum.'),
   ('Como evitar que o cliente marque errado?','Com regras na frente: duração certa por serviço, janela mínima de remarcação e qualificação antes de oferecer horário (o que ele precisa, com quem, quando). Automação bem desenhada filtra antes de agendar.'),
 ],
 'related':['metricas-de-atendimento','automacao-whatsapp-empresas','o-que-e-chatbot'],
},
{
 'slug':'lgpd-pequenas-empresas',
 'cat':'Operação',
 'title':'LGPD para pequenas empresas: o que você precisa fazer (sem pânico)',
 'title_tag':'LGPD para pequenas empresas | VoipSimples Blog',
 'desc':'A LGPD vale pra empresa de 2 pessoas também. O mínimo honesto pra estar do lado certo da lei sem projeto de compliance de multinacional.',
 'breadcrumb':'LGPD pequenas empresas',
 'readtime':'6 min de leitura',
 'prose':'''
        <p>LGPD — Lei Geral de Proteção de Dados — vale pra quem trata dado pessoal no Brasil. Nome, telefone, e-mail, CPF de cliente: se a sua empresa tem uma lista de clientes, <strong>você trata dado pessoal e a lei se aplica</strong> — não importa o tamanho.</p>

        <h2>O que a lei pede na prática</h2>
        <p>A LGPD gira em torno de três ideias: <strong>base legal</strong> (você precisa de motivo pra ter o dado — consentimento, contrato, obrigação legal), <strong>finalidade</strong> (só usar o dado pro que declarou) e <strong>direitos do titular</strong> (o cliente pode pedir pra ver, corrigir ou apagar os dados dele). A autoridade que fiscaliza é a <a href="https://www.gov.br/anpd/pt-br" rel="noopener">ANPD</a>.</p>

        <h2>O mínimo pra pequena empresa</h2>
        <ul>
          <li><b>Saiba o que você tem</b>: onde mora dado de cliente — planilha, WhatsApp, sistema, papel</li>
          <li><b>Tenha motivo pra ter</b>: o dado existe pra atender o cliente (contrato) — escreva isso: é sua base legal</li>
          <li><b>Não use pra outra coisa</b>: a lista de clientes não é lista de marketing sem consentimento</li>
          <li><b>Proteja o básico</b>: senha nos sistemas, acesso limitado, backup — vazamento de dado de cliente é incidente com notificação obrigatória</li>
          <li><b>Tenha canal pro titular</b>: alguém pediu pra apagar os dados — você precisa conseguir atender</li>
          <li><b>Política de privacidade</b>: se tem site, ela precisa existir e dizer o que você faz com dados</li>
        </ul>

        <h2>O que NÃO precisa</h2>
        <p>Pânico. A lei escala com o tamanho do risco — a ANPD tem tratamento simplificado pra pequenas empresas. Não precisa de consultoria de R$ 50 mil nem de "projeto de compliance": precisa dos cuidados básicos acima feitos de verdade. O maior risco da pequena empresa não é a multa — é <strong>vazar dado de cliente por descuido</strong>, que é dano de confiança antes de ser dano legal.</p>''',
 'faq':[
   ('LGPD vale pra empresa pequena?','Sim — a lei se aplica a qualquer um que trata dado pessoal, sem piso de tamanho. A ANPD tem tratamento diferenciado e simplificado pra pequenas empresas, mas a obrigação existe.'),
   ('O que é preciso fazer pra estar em conformidade?','O essencial: saber onde estão os dados de clientes, ter base legal pra tê-los, usar só pra finalidade declarada, proteger o básico (senha, acesso, backup), atender pedidos do titular e ter política de privacidade se tiver site.'),
   ('Posso usar a lista de clientes pra mandar marketing?','Só com base legal clara — consentimento ou relação legítima bem embasada. A lista que existe pra atender o cliente não é automaticamente lista de marketing; usar sem base legal é o erro mais comum.'),
   ('O que acontece se vazar dado de cliente?','Vazamento é incidente de segurança com dever de notificação à ANPD e aos titulares afetados quando houver risco. Além da questão legal, é um dano de confiança difícil de reparar — proteção básica (senha, acesso limitado, backup) é o mínimo.'),
 ],
 'related':['seguranca-saas-lgpd','api-e-integracao','o-que-e-crm'],
},
{
 'slug':'churn-reduzir',
 'cat':'Métricas',
 'title':'Churn: como descobrir e reduzir a taxa de cancelamento',
 'title_tag':'Churn: como reduzir | VoipSimples Blog',
 'desc':'Churn é a métrica que decide se SaaS vive ou morre — e as alavancas pra baixá-la são mais comportamentais que tecnológicas.',
 'breadcrumb':'Reduzir churn',
 'readtime':'6 min de leitura',
 'prose':'''
        <p>Churn é a taxa de cancelamento — quantos % dos seus clientes saem por mês. É a métrica que decide se um negócio de assinatura vive ou morre: <strong>com churn alto, o crescimento é encher um balde furado</strong>.</p>

        <h2>A matemática cruel</h2>
        <p>Churn de 5%/mês significa perder metade da base por ano — pra crescer, você precisa repor metade <em>antes</em> de adicionar qualquer cliente novo. Churn de 2% já é outro mundo: a base se sustenta e tudo que entra é crescimento. A diferença de 5% pra 2% não é detalhe — é a diferença entre um negócio que rala pra ficar no lugar e um que compõe receita.</p>

        <h2>Por que o cliente cancela</h2>
        <ul>
          <li><b>Nunca ativou</b>: assinou, não configurou, não viu valor — cancela no primeiro boleto. O churn mais comum e o mais evitável</li>
          <li><b>Parou de usar</b>: usava, a rotina mudou, esqueceu — cancela na fatura seguinte</li>
          <li><b>Não viu o valor</b>: usava, mas não conectava uso com resultado — cancela na revisão de custos</li>
          <li><b>Achou alternativa</b>: o concorrente ofereceu mais — o único churn verdadeiramente competitivo</li>
        </ul>

        <h2>As alavancas de redução</h2>
        <p><strong>Onboarding que ativa</strong>: o cliente que chega no primeiro resultado rápido fica — o que cancela no mês 1 morreu no dia 1. <strong>Sinal de uso</strong>: quem parou de usar mostra antes de cancelar — log semanal vazio é alarme pra contato proativo. <strong>Recuperação de falha</strong>: cartão que falha não é cliente que quis sair — régua de retentativa e aviso salva uma fatia grande de churn involuntário. E a menos técnica de todas: <strong>perguntar na saída</strong> — o motivo do cancelamento é o mapa do que consertar.</p>''',
 'faq':[
   ('O que é churn?','Churn é a taxa de cancelamento: o percentual de clientes que deixam de assinar num período. Num negócio de assinatura é a métrica que define se a receita cresce — churn alto obriga repor a base antes de crescer.'),
   ('Qual uma taxa de churn boa?','Depende do mercado, mas as faixas de referência: acima de 5%/mês é preocupante; 2-3%/mês é saudável pra SMB; abaixo de 1-2%/mês é excelente. O número certo é o que permite crescer — churn menor que a taxa de novos clientes.'),
   ('Qual a principal causa de churn?','Não-ativação: o cliente assinou e nunca chegou ao primeiro valor. O churn do primeiro mês costuma ser o maior — e o mais evitável com onboarding que leva o cliente ao resultado rápido.'),
   ('Como reduzir churn?','Ataque as causas: onboarding que ativa rápido (contra não-ativação), monitoramento de uso e contato proativo (contra abandono silencioso), recuperação de falha de pagamento (contra churn involuntário) e pesquisa de motivo na saída (pra saber o que consertar).'),
 ],
 'related':['metricas-saas','metricas-de-atendimento','nichos-para-microsaas'],
},
{
 'slug':'trabalho-remoto-ferramentas',
 'cat':'Operação',
 'title':'Ferramentas de trabalho remoto: o stack mínimo pra equipe distribuída',
 'title_tag':'Ferramentas trabalho remoto | VoipSimples Blog',
 'desc':'Equipe remota não precisa de 15 ferramentas — precisa de 4 funções resolvidas: conversar, organizar, documentar e atender.',
 'breadcrumb':'Ferramentas remotas',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>A tentação do trabalho remoto é a ferramenta: tem app pra tudo, e cada um promete salvar a equipe. A realidade é mais simples — <strong>equipe distribuída precisa de quatro funções resolvidas</strong>, e cada função adicional mal resolvida é atrito, não ganho.</p>

        <h2>As quatro funções</h2>
        <ul>
          <li><b>Conversar</b>: canal de texto da equipe (Slack, <a href="https://workspace.google.com/" rel="noopener">Google Chat/Workspace</a>, Teams) — a conversa rápida que seria corredor</li>
          <li><b>Organizar</b>: gestão de tarefas (Trello, Asana, Notion) — quem faz o quê, até quando, em que estado</li>
          <li><b>Documentar</b>: wiki e arquivos (Drive, Notion) — a decisão e o procedimento escritos, não na memória de quem saiu</li>
          <li><b>Atender</b>: o canal com o cliente — e aqui mora a diferença: reunião interna remota é resolvida, mas <strong>atendimento remoto sem sistema é caos</strong></li>
        </ul>

        <h2>Onde o remoto quebra de verdade</h2>
        <p>A falha mais cara da equipe remota não é a reunião — é o <strong>atendimento</strong>: o WhatsApp da empresa num celular na casa de alguém, o telefone fixo tocando num escritório vazio, o cliente atendido por quem tinha o aparelho na mão. É por isso que atendimento em nuvem (WhatsApp via plataforma, telefone via VoIP) mudou de "opcional" pra infraestrutura — a equipe remota só funciona quando <strong>o cliente chega no sistema, não num dispositivo</strong>.</p>

        <h2>O erro clássico</h2>
        <p>Ferramenta demais: cada uma nova exige login, hábito e contexto — e a equipe pequena paga atrito duplicado. A regra prática: uma ferramenta por função, adotada de verdade, vale mais que três por função adotadas pela metade. E a decisão mais importante não é qual app — é <strong>o acordo de uso</strong>: onde mora cada tipo de conversa e informação, pra ninguém procurar em quatro lugares.</p>''',
 'faq':[
   ('Quais ferramentas uma equipe remota precisa?','Quatro funções: conversar (Slack, Teams, Google Chat), organizar trabalho (Trello, Asana, Notion), documentar (Drive, wiki) e atender o cliente (plataforma de atendimento + VoIP). Mais que isso costuma ser atrito, não ganho.'),
   ('Como fazer atendimento ao cliente com equipe remota?','Não no celular pessoal de alguém — com plataforma de atendimento: WhatsApp via API + telefone via VoIP fazem o cliente chegar no sistema, onde qualquer membro da equipe atende de onde estiver.'),
   ('Vale a pena ter várias ferramentas de comunicação?','Não — múltiplos canais internos fragmentam a informação ("tá no Slack ou no WhatsApp?"). Uma ferramenta por função com acordo claro de uso vale mais que stack grande mal adotada.'),
   ('O que mais quebra numa equipe remota pequena?','Atendimento ao cliente e documentação. A reunião interna todo mundo resolve; o cliente ligando pro escritório vazio e o procedimento só na cabeça de quem saiu são as falhas que custam.'),
 ],
 'related':['atendimento-multicanal','o-que-e-voip','stack-saas-pequena-empresa'],
},
{
 'slug':'precificar-microsaas',
 'cat':'Modelos',
 'title':'Como precificar um microSaaS: o preço que sustenta o negócio',
 'title_tag':'Como precificar microSaaS | VoipSimples Blog',
 'desc':'Preço de microSaaS não é "o que o mercado cobra" — é o que sustenta o negócio no nicho: a conta reversa que todo fundador devia fazer antes.',
 'breadcrumb':'Precificar microSaaS',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>A pergunta "quanto cobrar" do fundador de microSaaS quase sempre começa pelo lado errado: olha o concorrente, copia o preço, reza. A conta certa é reversa — <strong>parte do que o negócio precisa pra existir</strong>.</p>

        <h2>A conta reversa</h2>
        <p>Pergunta um: quanto o negócio precisa render? Digamos R$ 15 mil/mês pra pagar o fundador e as ferramentas. Pergunta dois: quantos clientes o nicho consegue dar? Digamos 200. Conta: R$ 15.000 ÷ 200 = <strong>R$ 75/mês de ticket mínimo</strong>. Se o nicho só tolera R$ 30/mês, a conta não fecha — e é melhor saber antes de construir que depois.</p>

        <h2>Por que preço baixo mata o microSaaS</h2>
        <ul>
          <li><b>Custo por cliente não cai</b>: suporte, onboarding e infra existem por cliente — ticket de R$ 20 não paga nem o suporte</li>
          <li><b>Cliente barato é o mais exigente</b>: paradoxo documentado — quem paga pouco cobra mais suporte e cancela mais rápido</li>
          <li><b>Churn não perdoa</b>: a R$ 30/mês, cada cliente precisa ficar muito tempo pra pagar o custo de adquiri-lo</li>
          <li><b>Preço é posicionamento</b>: barato lê-se "frágil"; caro demais lê-se "enganação" — o preço certo lê-se "ferramenta séria"</li>
        </ul>

        <h2>As âncoras que funcionam</h2>
        <p>Preço se comunica com referência: "custa menos que uma hora de funcionário", "paga um café por dia", "custeia-se com uma falta evitada por mês". Pra microSaaS de nicho, a âncora mais honesta é <strong>o custo do problema</strong>: o cliente que perde R$ 800/mês com faltas não discute R$ 150 de assinatura. Precifique contra a dor, não contra o concorrente.</p>''',
 'faq':[
   ('Como definir o preço de um microSaaS?','Pela conta reversa: receita necessária ÷ clientes que o nicho dá = ticket mínimo. Se o nicho não tolera esse preço, o modelo não fecha — e isso se descobre antes de construir, não depois.'),
   ('Por que não cobrar barato pra ganhar volume?','Porque o microSaaS não tem volume — tem nicho. Custo por cliente (suporte, onboarding, infra) não cai com o preço; e o cliente barato historicamente exige mais suporte e cancela mais. Preço baixo demais inviabiliza a operação.'),
   ('Qual o preço típico de microSaaS?','A faixa comum de nicho é R$ 50-300/mês — o suficiente pra sustentar 1-3 pessoas com algumas centenas de clientes. Abaixo de ~R$ 50 fica difícil o cliente pagar o custo de servi-lo.'),
   ('Como justificar o preço pro cliente?','Ancorando no custo do problema: "custa menos que uma falta por mês", "menos que uma hora de funcionário". O cliente que perde R$ 800 com a dor não discute R$ 150 de solução — precifique contra a dor, não contra o concorrente.'),
 ],
 'related':['metricas-saas','nichos-para-microsaas','o-que-e-microsaas'],
},
{
 'slug':'marketing-whatsapp-permitido',
 'cat':'Operação',
 'title':'Marketing no WhatsApp: o que a Meta permite (e o que bane seu número)',
 'title_tag':'Marketing no WhatsApp permitido | VoipSimples Blog',
 'desc':'Disparo em massa, templates, opt-in: a linha entre o marketing no WhatsApp que a Meta permite e o que ban o número da empresa.',
 'breadcrumb':'Marketing WhatsApp',
 'readtime':'6 min de leitura',
 'prose':'''
        <p>O WhatsApp é o canal onde o cliente brasileiro realmente está — e todo negócio quer usá-lo pra falar com sua base. O problema: <strong>a Meta tem regras duras</strong>, e "mandar mensagem pra todo mundo" sem saber delas é o caminho mais curto pra perder o número. A linha entre o permitido e o banido é bem desenhada — vale conhecê-la.</p>

        <h2>O permitido</h2>
        <ul>
          <li><b>Responder o cliente</b>: dentro da janela de 24h depois que ele falou com você — livre e grátis</li>
          <li><b>Mensagem de utilidade</b>: confirmação de pedido, lembrete de consulta, status — com template aprovado, a qualquer momento</li>
          <li><b>Marketing com opt-in</b>: o cliente <em>aceitou</em> receber suas mensagens — aí o disparo de template de marketing é permitido, com custo por conversa</li>
          <li><b>Broadcast na API oficial</b>: a Meta permite envio em massa via API oficial — com templates aprovados e destinatários que deram opt-in</li>
        </ul>

        <h2>O que bane</h2>
        <ul>
          <li><b>Disparo sem opt-in</b>: lista comprada, contato que nunca pediu — denúncia garantida e número banido</li>
          <li><b>Automação não-oficial</b>: ferramenta que simula o app (não-oficial) — viola os termos direto, banimento certo em flagra</li>
          <li><b>Volume anômalo</b>: conta nova mandando milhares de mensagens — o sistema lê como spam mesmo com boa intenção</li>
          <li><b>Conteúdo denunciado</b>: bloqueios e reports acumulam — basta uma fração dos destinatários denunciar</li>
        </ul>

        <h2>A régua de qualidade da Meta</h2>
        <p>O WhatsApp mede a "qualidade" do seu número pelos sinais dos destinatários: bloqueios e denúncias derrubam a nota, respostas e opt-outs respeitados a mantêm. Qualidade baixa = limite de envio reduzido; qualidade muito baixa = número fora. O detalhamento das <a href="https://algoritmovivo.com.br/blog/disparo-em-massa-whatsapp.html" rel="noopener">regras e boas práticas de disparo em massa</a> cobre o passo a passo de fazer campanha sem queimar o número.</p>

        <h2>O marketing que funciona no WhatsApp</h2>
        <p>O WhatsApp não é canal de interrupção como anúncio — é canal de <strong>relacionamento</strong>. O que converte: base que pediu pra ouvir de você, mensagem útil antes de comercial, reativação de cliente que já comprou. O disparo frio pra quem não te conhece é o que a Meta mais pune — e também o que menos converte.</p>''',
 'faq':[
   ('Posso fazer disparo em massa no WhatsApp?','Sim, via API oficial: com templates aprovados pela Meta e destinatários que deram opt-in. Disparo pra quem nunca pediu, lista comprada ou ferramenta não-oficial → denúncias e banimento do número.'),
   ('O que é opt-in no WhatsApp?','É o consentimento do cliente pra receber suas mensagens — cadastro no site, checkbox, primeiro contato dele. Sem opt-in, o envio de marketing viola a política da Meta e coloca o número em risco.'),
   ('O que faz o número ser banido?','Sinais de spam: disparo sem opt-in, ferramentas não-oficiais que simulam o app, volume anômalo em conta nova e acúmulo de bloqueios/denúncias dos destinatários. A Meta mede a "qualidade" do número por esses sinais.'),
   ('Quanto custa enviar mensagem de marketing?','A Meta cobra por conversa iniciada pela empresa com template — marketing tem tarifa própria por categoria. Respostas dentro da janela de 24h do cliente custam menos. O valor exato está na tabela oficial do WhatsApp Business.'),
 ],
 'related':['automacao-whatsapp-empresas','whatsapp-business-api','atendimento-multicanal'],
},
]
