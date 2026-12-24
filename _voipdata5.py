# -*- coding: utf-8 -*-
# Leva 5 do blog satelite VoipSimples — posts 47-61, drip de 1/dia via cron no servidor.
# 'related' so aponta pra slugs publicados antes (levas 1-4 + anteriores desta leva).
# Links nossos: custo-de-um-atendente -> mavix whatsapp-chatbot;
# saas-para-imobiliarias -> mavix plataforma-omnichannel;
# saas-para-contabilidade -> mavix blog/ia-na-contabilidade.

POSTS5 = [
{
 'slug':'onboarding-de-clientes',
 'cat':'Operação',
 'title':'Onboarding de clientes: a primeira semana que decide se ele fica',
 'title_tag':'Onboarding de clientes | VoipSimples Blog',
 'desc':'Cliente novo não compra produto — compra resultado. O onboarding é a semana que transforma compra em hábito.',
 'breadcrumb':'Onboarding de clientes',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>O cliente assinou — e é aí que a maioria dos negócios relaxa e perde. Os primeiros 7-14 dias decidem se ele vira cliente de longo prazo ou cancelamento do mês que vem: <strong>quem não chega ao primeiro resultado rápido, sai</strong>.</p>

        <h2>O "primeiro valor"</h2>
        <p>Todo produto tem um momento-aha — o ponto onde o cliente sente que valeu a pena. Pra agenda é a primeira marcação sem telefonema; pro CRM é a primeira negociação resgatada pelo lembrete. O onboarding inteiro existe pra levar o cliente a esse momento <strong>no menor tempo possível</strong> — tudo que não leva até lá é ruído.</p>

        <h2>A estrutura mínima</h2>
        <ul>
          <li><b>Dia 0</b>: boas-vindas com o primeiro passo só — uma ação, não um manual</li>
          <li><b>Dias 1-3</b>: acompanhamento ativo — "conseguiu fazer X? qualquer travada, me chama"</li>
          <li><b>Dias 4-7</b>: o segundo passo — o próximo recurso que aprofunda o uso</li>
          <li><b>Dias 8-14</b>: checagem de resultado — "já viu a diferença em Y?"</li>
        </ul>

        <h2>Onboarding também é produto</h2>
        <p>Negócio que cresce não trata onboarding como suporte — trata como função com dono, roteiro e métrica (taxa de ativação: quantos chegam ao primeiro valor). A conta que justifica: cliente ativado fica; não-ativado vira churn. Cada ponto de ativação a mais é receita recorrente a mais — sem vender um cliente novo sequer.</p>''',
 'faq':[
   ('O que é onboarding de clientes?','É o processo de levar o cliente recém-chegado ao primeiro resultado com o produto — a janela de 7-14 dias que decide se ele fica ou cancela. Meta única: menor tempo até o "primeiro valor".'),
   ('Como estruturar um onboarding simples?','Roteiro de 14 dias: dia 0 boas-vindas com UMA ação; dias 1-3 acompanhamento ativo; dias 4-7 segundo passo; dias 8-14 checagem de resultado. Uma ação por toque, nunca manual inteiro de uma vez.'),
   ('O que é "primeiro valor"?','O momento em que o cliente sente que a compra valeu: a primeira agenda sem telefonema, a primeira cobrança que voltou sozinha. O onboarding existe pra chegar aí rápido — o que não leva até ele é ruído.'),
   ('Como medir se o onboarding funciona?','Taxa de ativação: % de clientes novos que chegam ao primeiro valor nos primeiros N dias. Cliente ativado fica; não-ativado é churn adiantado — a métrica que prevê cancelamento antes da fatura.'),
 ],
 'related':['churn-reduzir','implementacao-saas-30-dias','metricas-de-atendimento'],
},
{
 'slug':'whatsapp-atendimento-boas-praticas',
 'cat':'Operação',
 'title':'Atendimento no WhatsApp: as boas práticas que separam profissional de amador',
 'title_tag':'Boas práticas WhatsApp | VoipSimples Blog',
 'desc':'O cliente julga a empresa pelo WhatsApp: tempo de resposta, tom, organização — o checklist do atendimento que passa confiança.',
 'breadcrumb':'Boas práticas WhatsApp',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>No Brasil o WhatsApp não é "um canal" — é O canal. E o cliente julga a empresa inteira por como ela se comporta ali: demora, desorganização e resposta robótica leem como "empresa desorganizada", não "WhatsApp mal usado".</p>

        <h2>O checklist do profissional</h2>
        <ul>
          <li><b>Responda rápido</b>: expectativa real do WhatsApp é minutos, não horas — a automação de primeiro atendimento existe exatamente pra isso</li>
          <li><b>Tom de conversa, não de e-mail</b>: "Oi! Como posso te ajudar?" funciona; "Prezado cliente, informamos que" soa errado no chat</li>
          <li><b>Perfil completo</b>: foto, nome, descrição, horário de funcionamento — o básico do app Business que passa credibilidade</li>
          <li><b>Identifique o atendente</b>: cliente gosta de saber com quem fala — nome no início ou assinatura</li>
          <li><b>Nada de áudio longo</b>: texto escaneia, áudio de 2 minutos é tortura — se precisar, resuma em texto depois</li>
          <li><b>Confirme entendimento</b>: "confirmando: você quer X pra sexta, certo?" — o erro mais caro é atender o pedido errado</li>
          <li><b>Feche a conversa</b>: "resolveu? qualquer coisa me chama" — conversa sem fecho fica pendente na cabeça do cliente</li>
        </ul>

        <h2>O que mata</h2>
        <p>Demora sem aviso, resposta copiada que ignora a pergunta, e o clássico: <strong>conversa que some</strong> — o cliente respondeu, ninguém viu, o assunto morreu. O WhatsApp de empresa precisa de processo (etiquetas, status, dono de cada conversa) — a conversa que depende de alguém lembrar é a que se perde.</p>''',
 'faq':[
   ('Como fazer um bom atendimento pelo WhatsApp?','Responda rápido (automação no primeiro toque), use tom de conversa, mantenha o perfil Business completo, identifique o atendente, evite áudio longo, confirme o pedido e feche a conversa com "resolveu?".'),
   ('Qual tempo de resposta ideal no WhatsApp?','A expectativa do canal é de minutos — por isso resposta automática imediata pra primeiro contato é quase obrigatória. Cliente que espera hora no WhatsApp sente que foi ignorado.'),
   ('O que evitar no atendimento por WhatsApp?','Demora sem aviso, resposta copiada que ignora a pergunta, áudios longos, conversa sem dono (ninguém assume o retorno) e usar o WhatsApp pessoal misturando vida e trabalho.'),
   ('WhatsApp Business app ou API?','O app gratuito serve pra volume pequeno (1-2 atendentes). Cresceu ou precisa de automação real (bot, IA, integrações, múltiplos atendentes com controle): a API oficial via plataforma é o caminho — sem risco de banimento.'),
 ],
 'related':['atendimento-multicanal','resposta-automatica-whatsapp','marketing-whatsapp-permitido'],
},
{
 'slug':'relatorios-de-atendimento',
 'cat':'Métricas',
 'title':'Relatórios de atendimento: os números que mostram se o suporte sustenta a empresa',
 'title_tag':'Relatórios de atendimento | VoipSimples Blog',
 'desc':'Atendimento sem relatório é esforço invisível — os números semanais que revelam se o suporte sustenta ou sabota a operação.',
 'breadcrumb':'Relatórios de atendimento',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Atendimento consome gente e tempo — e sem relatório, é impossível saber se esse esforço sustenta a empresa ou drena ela. O relatório de atendimento transforma "a gente atende bem" em número.</p>

        <h2>O relatório semanal mínimo</h2>
        <ul>
          <li><b>Volume</b>: quantas conversas/tickets entraram — por dia e por canal</li>
          <li><b>Tempo de resposta</b>: quanto o cliente esperou pela primeira resposta (a métrica que mais pesa na satisfação)</li>
          <li><b>Tempo de resolução</b>: da abertura ao fechamento — separa "respondemos rápido" de "resolvemos rápido"</li>
          <li><b>Taxa de resolução</b>: % fechado vs. pendente — o que ficou aberto e por quê</li>
          <li><b>Motivos</b>: top 5 assuntos — o relatório mais estratégico de todos</li>
        </ul>

        <h2>O relatório que vira decisão</h2>
        <p>A lista de motivos é ouro: se "status do pedido" é 40% do volume, a resposta não é mais atendente — é <strong>rastreio automático</strong> que responde sozinho. Se "segunda via de boleto" aparece toda semana, é botão de self-service. O relatório de motivos manda direto pro backlog do produto e da automação — atendimento deixa de ser custo e vira <strong>sensor de produto</strong>.</p>

        <h2>O erro comum</h2>
        <p>Medir atendente, não atendimento. Número por atendente gera competição errada (quem fecha mais ticket, não quem resolve melhor); número do conjunto gera melhoria do sistema. Meça o processo, não a pessoa — a pessoa é gerenciada por conversa, o processo por número.</p>''',
 'faq':[
   ('Quais métricas acompanhar no relatório de atendimento?','O mínimo semanal: volume por canal/dia, tempo de primeira resposta, tempo de resolução, taxa de resolução (fechado vs. pendente) e top motivos de contato — esse último é o mais estratégico.'),
   ('Como usar o relatório pra melhorar?','O top motivos aponta o que automatizar ou consertar: "status de pedido" alto → rastreio automático; "segunda via" alto → self-service. Atendimento deixa de ser custo e vira sensor de produto.'),
   ('Devo medir desempenho por atendente?','Com cuidado — número individual gera competição errada (quem fecha mais, não quem resolve melhor). Meça o processo como conjunto; desempenho individual se gerencia por conversa e acompanhamento, não por ranking público.'),
   ('Com que frequência olhar o relatório?','Semanal pro operacional (volume, tempos, motivos) e mensal pro estratégico (tendências, CSAT/NPS, custo por atendimento). Semanal pega o problema cedo; mensal mostra a direção.'),
 ],
 'related':['metricas-de-atendimento','decidir-com-dados','custo-de-um-atendente'],
},
{
 'slug':'custo-de-um-atendente',
 'cat':'Estratégia',
 'title':'Quanto custa um atendente: a conta completa (salário é só o começo)',
 'title_tag':'Quanto custa um atendente | VoipSimples Blog',
 'desc':'O salário é metade da história — encargos, estrutura, treino e rotatividade dobram a conta. O número real pra comparar com automação.',
 'breadcrumb':'Custo de um atendente',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>"Um atendente custa o salário" é a conta errada que toda empresa faz. O custo real tem camadas:</p>

        <h2>A conta completa</h2>
        <ul>
          <li><b>Salário</b>: R$ 1.800-2.500 é a faixa comum pra atendente no Brasil</li>
          <li><b>Encargos</b>: INSS, FGTS, férias, 13º, VT/VR — somam ~60-80% sobre o salário</li>
          <li><b>Estrutura</b>: estação de trabalho, equipamento, internet, sistemas — R$ 300-500/mês rateado</li>
          <li><b>Gestão</b>: tempo de quem treina, supervisiona e cobre falta/férias</li>
          <li><b>Rotatividade</b>: atendimento tem turnover alto — cada saída custa seleção + treino + meses de curva de aprendizado</li>
        </ul>
        <p>Somando: o atendente de R$ 2 mil de salário custa <strong>R$ 3.500-4.500/mês</strong> — e trabalha ~160h, não 24h.</p>

        <h2>O que ele produz</h2>
        <p>Um atendente bom resolve ~80-120 conversas/dia em canal digital (muito menos em telefone). Pra volume que passa disso, a opção binária "contrata mais um" escala linear — cada 100 conversas a mais é mais uma pessoa.</p>

        <h2>Onde a automação muda a conta</h2>
        <p>A parcela repetitiva do atendimento — FAQ, status, agendamento, segunda via — é tipicamente 50-70% do volume. Um <a href="https://mavix-ai.com.br/solucoes/whatsapp-chatbot.html" rel="noopener">chatbot de WhatsApp com IA</a> cobre essa camada por fração do custo de um posto de trabalho: o mesmo time atende 2-3x o volume, com gente só no que exige gente. A pergunta deixa de ser "contrato mais um?" e vira "quanto do volume precisa de pessoa?".</p>''',
 'faq':[
   ('Quanto custa um atendente por mês?','Salário de R$ 1.800-2.500 + 60-80% de encargos + estrutura e gestão: R$ 3.500-4.500/mês no total real — por ~160h de trabalho. Salário é metade da conta.'),
   ('Quantos atendimentos um atendente faz por dia?','Em canal digital (WhatsApp/chat), um atendente bom resolve ~80-120 conversas/dia; telefone, muito menos. Acima disso, a opção é contratar mais — ou automatizar a camada repetitiva.'),
   ('Automação substitui atendente?','Substitui a camada repetitiva (50-70% do volume típico: FAQ, status, agendamento, segunda via) — a parte com julgamento continua humana. Resultado: o mesmo time atende 2-3x mais, sem contratar.'),
   ('Qual a hora de contratar vs automatizar?','Automatize primeiro a camada repetitiva (custo marginal por conversa ~zero); contrate pra julgamento, exceção e relacionamento. A ordem invertida — contratar pra responder FAQ — é o uso mais caro de gente.'),
 ],
 'related':['contratar-ou-automatizar','relatorios-de-atendimento','resposta-automatica-whatsapp'],
},
{
 'slug':'saas-para-advocacia',
 'cat':'Nichos',
 'title':'SaaS para advocacia: software jurídico sem preço de banca grande',
 'title_tag':'SaaS para advocacia | VoipSimples Blog',
 'desc':'Escritório pequeno de advocacia tem prazo fatal, cliente ansioso e sigilo legal — o stack certo sem o software de banca de 200 advogados.',
 'breadcrumb':'SaaS para advocacia',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Advocacia pequena carrega um risco que outros negócios não têm: <strong>prazo fatal</strong>. Perdeu o prazo, perdeu o processo — e talvez a OAB. Junta isso com cliente ansioso querendo atualização e sigilo profissional obrigatório, e o software certo deixa de ser luxo.</p>

        <h2>O essencial</h2>
        <ul>
          <li><b>Gestão de prazos e processos</b>: agenda judicial com alerta — o coração do escritório, onde mora o risco real</li>
          <li><b>Comunicação organizada com o cliente</b>: a pergunta "como anda meu processo?" respondida por status automático, não por interrupção diária do advogado</li>
          <li><b>Documentos</b>: contratos e peças com template e versionamento — nunca o "peticao_final_v4_REVISADA.docx"</li>
          <li><b>Financeiro</b>: honorários, êxito, parcelamento — controle que escritório pequeno geralmente faz de cabeça</li>
        </ul>

        <h2>O ponto sensível: sigilo</h2>
        <p>Dado de cliente de advocacia é protegido por sigilo profissional + LGPD. Na escolha: onde os dados ficam, quem acessa, criptografia, backup — e exportação completa se um dia trocar de sistema.</p>

        <h2>O que é excesso</h2>
        <p>Software jurídico enterprise (gestão de centenas de processos, BI jurídico, integrações tribunal a tribunal de volume industrial) custa como banca grande pra retorno de banca pequena. O certo: prazo + cliente + documento + financeiro resolvidos bem — o resto é quando crescer.</p>''',
 'faq':[
   ('Que software um escritório pequeno de advocacia precisa?','O essencial: gestão de prazos/processos com alerta (o risco fatal), comunicação organizada com cliente (status sem interromper o advogado), gestão de documentos com template e financeiro de honorários.'),
   ('SaaS jurídico é seguro pra dados sigilosos?','Pode ser — verifique: dados criptografados, acesso por papel, backup, e LGPD com papel de operador no contrato. Dado de processo é sigilo profissional: a exigência é maior que a média.'),
   ('Como reduzir a interrupção "como anda meu processo?"','Status automático pro cliente: portal ou atualização por WhatsApp a cada movimentação. Cliente informado liga menos — e advogado sem interrupção produz mais.'),
   ('Vale software jurídico enterprise pra escritório pequeno?','Não — o enterprise cobra por volume que você não tem. Escritório pequeno precisa de prazo + cliente + documento + financeiro bem resolvidos; escala vem depois.'),
 ],
 'related':['saas-para-clinicas','lgpd-pequenas-empresas','contratos-saas-o-que-olhar'],
},
{
 'slug':'saas-para-imobiliarias',
 'cat':'Nichos',
 'title':'SaaS para imobiliárias: do lead do portal à chave entregue',
 'title_tag':'SaaS para imobiliárias | VoipSimples Blog',
 'desc':'Imobiliária perde lead por demora de resposta — o funil de segundos que separa a visita agendada da oportunidade morta.',
 'breadcrumb':'SaaS para imobiliárias',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>O mercado imobiliário tem uma matemática brutal de velocidade: o lead do portal (<a href="https://www.imovelweb.com.br/" rel="noopener">portais imobiliários</a>) manda mensagem pra 4-5 imobiliárias ao mesmo tempo — e <strong>visita quem responde primeiro</strong>. Minutos decidem; horas matam.</p>

        <h2>Onde o funil vaza</h2>
        <ul>
          <li><b>Primeira resposta lenta</b>: lead às 21h esperando até amanhã = visita do concorrente</li>
          <li><b>Lead perdido no ralo</b>: entrou pelo portal, WhatsApp, Instagram — ninguém registrou, ninguém retornou</li>
          <li><b>Follow-up zero</b>: visitou, gostou, e a imobiliária sumiu — o locador/comprador some junto</li>
          <li><b>Documentação manual</b>: vistoria, contrato, ficha — dias de papelada no que devia ser fluxo digital</li>
        </ul>

        <h2>O stack que resolve</h2>
        <p>CRM imobiliário (lead → visita → proposta → contrato, nada perdido), <strong>resposta automática imediata</strong> nos canais (a IA que atende em segundos qualifica e agenda visita), e gestão de documentos digital. Plataformas de <a href="https://mavix-ai.com.br/solucoes/plataforma-omnichannel.html" rel="noopener">atendimento omnichannel</a> unem portal + WhatsApp + Instagram num inbox só — o lead não se perde por canal.</p>

        <h2>A métrica do nicho</h2>
        <p>Tempo de primeira resposta é A métrica imobiliária: abaixo de 5 minutos dobra a chance de agendar visita vs. 30 minutos. Depois dela: taxa de visita agendada por lead e taxa de proposta por visita — o funil inteiro de 3 etapas cabe numa régua pequena.</p>''',
 'faq':[
   ('Que software uma imobiliária precisa?','CRM imobiliário (lead→visita→proposta→contrato), resposta automática imediata nos canais (lead decide em minutos), inbox unificado portal+WhatsApp+Instagram, e gestão de documentos digital.'),
   ('Por que velocidade de resposta importa tanto?','O lead do portal contata 4-5 imobiliárias juntas — agenda visita quem responde primeiro. Abaixo de 5 minutos dobra a taxa de agendamento vs. meia hora. Resposta automática ganha essa corrida sempre.'),
   ('Como não perder lead entre canais?','Inbox unificado: portal, WhatsApp e Instagram chegando numa fila só, com registro automático de cada lead. Lead que depende de alguém anotar é lead que se perde.'),
   ('Quais métricas uma imobiliária deve olhar?','Tempo de primeira resposta (a principal), leads → visitas agendadas, visitas → propostas. Três etapas cobrem o funil inteiro de venda/locação.'),
 ],
 'related':['saas-para-clinicas','pipeline-de-vendas','resposta-automatica-whatsapp'],
},
{
 'slug':'saas-para-contabilidade',
 'cat':'Nichos',
 'title':'SaaS para contabilidade: o escritório que atende 100 clientes sem enlouquecer',
 'title_tag':'SaaS para contabilidade | VoipSimples Blog',
 'desc':'Escritório contábil vive de prazo fiscal e resposta a cliente — o software que escala o atendimento sem escalar o time.',
 'breadcrumb':'SaaS para contabilidade',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Contabilidade é o nicho da régua cruel: dezenas de empresas-clientes, cada uma com prazo fiscal próprio, cada uma mandando "manda o boleto / a guia / o imposto" no WhatsApp. O escritório pequeno que atende 100 empresas com 5 pessoas só funciona com processo e software — senão é caos com certificado digital.</p>

        <h2>O essencial</h2>
        <ul>
          <li><b>Gestão de obrigações</b>: calendário fiscal por cliente com alerta — a guia que sai sozinha vs. a que vira multa</li>
          <li><b>Portal do cliente / self-service</b>: segunda via de guia, certidão, documento — o que mata 40% do volume de mensagens</li>
          <li><b>Comunicação organizada</b>: cobrança automática de documento faltante ("manda o extrato do mês") — a régua que persegue o cliente sem gastar o contador</li>
          <li><b>Financeiro</b>: honorários recorrentes, inadimplência, régua de cobrança</li>
        </ul>

        <h2>A IA no escritório contábil</h2>
        <p>A IA generativa já faz o rascunho (e-mail, comunicado, explicação de obrigação) e responde a pergunta frequente do cliente — e plataformas já trazem <a href="https://mavix-ai.com.br/blog/ia-na-contabilidade.html" rel="noopener">IA aplicada à rotina contábil</a> embutida no atendimento. O que ela NÃO faz: a responsabilidade técnica — o CRC e a assinatura continuam humanos, e devem.</p>

        <h2>O limite</h2>
        <p>Automação escala o <em>atendimento</em>, não a <em>contabilidade</em> — o julgamento fiscal é do contador. O ganho real: o mesmo time atende 2-3x a carteira porque a camada repetitiva (guia, lembrete, segunda via, resposta padrão) saiu da mesa dele.</p>''',
 'faq':[
   ('Que software um escritório contábil precisa?','Gestão de obrigações com alerta por cliente, portal self-service (segunda via, documentos), comunicação automática pra cobrar documentos faltantes e financeiro de honorários recorrentes.'),
   ('Como reduzir o volume de mensagens de clientes?','Self-service resolve o grosso: segunda via de guia, certidão e documento no portal sem precisar pedir. Soma cobrança automática de documento faltante e resposta de FAQ — tipicamente 40-60% do volume sai da mesa do contador.'),
   ('IA pode fazer contabilidade?','IA ajuda no atendimento (rascunho, FAQ, explicação de obrigação) e em leitura/organização de documentos — o julgamento fiscal e a responsabilidade técnica continuam do contador, com CRC.'),
   ('Como escalar sem contratar?','Automatizando a camada repetitiva: guias, lembretes, segunda via, respostas padrão. O mesmo time atende 2-3x a carteira quando a repetição sai da mesa — gente só no que exige julgamento.'),
 ],
 'related':['saas-para-advocacia','onboarding-de-clientes','relatorios-de-atendimento'],
},
{
 'slug':'saas-para-distribuidoras',
 'cat':'Nichos',
 'title':'SaaS para distribuidoras: pedido, estoque e rota sem a planilha infinita',
 'title_tag':'SaaS para distribuidoras | VoipSimples Blog',
 'desc':'Distribuidora pequena vive de giro: pedido rápido, estoque certo, entrega no prazo — o software que segura o trio sem ERP de milhões.',
 'breadcrumb':'SaaS para distribuidoras',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Distribuidora é operação de margem fina e giro alto: o lucro mora na velocidade e na precisão — pedido errado, estoque furado e entrega atrasada comem a margem do mês. A planilha aguenta até certo ponto; depois dela, é prejuízo diário invisível.</p>

        <h2>O trio essencial</h2>
        <ul>
          <li><b>Pedidos</b>: catálogo digital pro cliente pedir direto — sem depender de vendedor anotar no zap</li>
          <li><b>Estoque em tempo real</b>: o que vende baixa, o que falta alerta — sem "vendi o que não tinha"</li>
          <li><b>Financeiro e cobrança</b>: faturamento, boleto, régua de recebimento — capital de giro é oxigênio de distribuidora</li>
        </ul>

        <h2>Onde o SaaS médio entra</h2>
        <p>O ERP pra distribuidora pequena existe em versão SaaS leve: pedido → separação → faturamento → financeiro num fluxo só. Acima dele, WMS e TMS são pra operação maior — a régua é o volume real, não o sonho. E o ganho escondido: o vendedor que parava de vender pra anotar pedido <strong>volta a vender</strong>.</p>

        <h2>O canal que fecha o circuito</h2>
        <p>Cliente de distribuidora pede por WhatsApp — é o canal natural do setor. Pedido travado no WhatsApp pessoal do vendedor vira caos quando ele sai de férias; pedido entrando no <strong>sistema</strong> (catálogo, ou conversa organizada com registro) é processo que sobrevive a férias e rotatividade.</p>''',
 'faq':[
   ('Que software uma distribuidora pequena precisa?','O trio: pedidos digitais (catálogo pro cliente pedir direto), estoque em tempo real (baixa automática + alerta) e financeiro com régua de cobrança. ERP SaaS leve cobre isso sem custo de sistema enterprise.'),
   ('Quando a planilha deixa de dar conta?','Quando aparecem os sinais: vende o que não tem, estoque desmente prateleira, pedido perdido no WhatsApp de vendedor, cobrança manual diária. Cada sinal é margem escoando.'),
   ('WMS e TMS valem pra pequena distribuidora?','Normalmente não ainda — são pra operação de volume alto. O essencial é pedido+estoque+financeiro bem resolvidos num ERP leve; WMS/TMS entram quando o volume justifica.'),
   ('Como organizar pedidos pelo WhatsApp?','Catálogo digital pro cliente pedir direto no sistema, ou conversa organizada com registro de pedido — nunca no WhatsApp pessoal do vendedor, onde o pedido morre com férias ou rotatividade.'),
 ],
 'related':['erp-o-que-e','saas-vs-planilha','catalogo-whatsapp-business'],
},
{
 'slug':'reativacao-de-clientes',
 'cat':'Operação',
 'title':'Reativação de clientes: a mina de ouro parada na sua base',
 'title_tag':'Reativação de clientes | VoipSimples Blog',
 'desc':'O cliente que já comprou é o mais barato de vender — a campanha de reativação que recupera receita sem gastar em anúncio.',
 'breadcrumb':'Reativação de clientes',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>A base de clientes inativos é o ativo mais desperdiçado de pequena empresa: gente que já confiou, já comprou — e só parou. Reativar custa uma fração de adquirir: o CAC do cliente que volta é praticamente zero.</p>

        <h2>Por que param (e por que voltam)</h2>
        <p>A maioria não saiu por problema — saiu por esquecimento: a vida aconteceu, a necessidade passou, você sumiu. E por isso voltam: a <strong>relembrança bem feita</strong> ("sentimos sua falta") reativa uma fatia real da base. O segmento que saiu por problema precisa de outro tratamento — resolver o problema primeiro, convidar depois.</p>

        <h2>A campanha mínima</h2>
        <ul>
          <li><b>Segmente</b>: inativos 90-180 dias (quentes) vs. 180+ (frios) — abordagem diferente</li>
          <li><b>Motivo pra voltar</b>: novidade real (serviço novo, condição de retorno) — "voltamos a mandar mensagem" não é motivo</li>
          <li><b>Canal certo</b>: WhatsApp onde há opt-in; e-mail pro resto</li>
          <li><b>Sequência, não tiro único</b>: 2-3 toques espaçados — quem ignora o primeiro às vezes responde no terceiro</li>
          <li><b>Saída limpa</b>: quem não quer mais, sai da lista — respeitar opt-out protege sua reputação de envio</li>
        </ul>

        <h2>O número que muda a percepção</h2>
        <p>Base de 1.000 inativos com reativação de 10% = 100 clientes recuperados — receita que nenhum real de anúncio compraria nesse preço. E o efeito composto: reativado que volta engajado vale mais que cliente novo — ele já conhece você.</p>''',
 'faq':[
   ('O que é reativação de clientes?','É a campanha pra trazer de volta clientes inativos — base que já comprou mas parou. Custa uma fração de adquirir novo: o cliente já confia, só precisa de motivo pra voltar.'),
   ('Como reativar clientes inativos?','Segmente por tempo de inatividade, ofereça motivo real pra voltar (novidade, condição de retorno), use o canal onde há permissão (WhatsApp com opt-in, e-mail), mande sequência de 2-3 toques e respeite quem pede pra sair.'),
   ('Qual taxa de reativação esperar?','Depende da base e do motivo oferecido, mas 5-15% é faixa comum pra base quente (inativo recente). O custo por cliente recuperado é tipicamente muito menor que o CAC de aquisição.'),
   ('Cliente que saiu por problema deve ser reativado?','Depois de resolver o problema, sim — cliente recuperado de reclamação resolvida costuma ser mais fiel. Reativar sem consertar a causa só reabre a ferida.'),
 ],
 'related':['follow-up-de-vendas','marketing-whatsapp-permitido','nps-o-que-e'],
},
{
 'slug':'etiquetas-funil-whatsapp',
 'cat':'Operação',
 'title':'Etiquetas e funil no WhatsApp: organização de atendimento sem CRM complexo',
 'title_tag':'Etiquetas no WhatsApp | VoipSimples Blog',
 'desc':'Antes de comprar CRM: as etiquetas do WhatsApp Business já montam um funil simples — como usar direito.',
 'breadcrumb':'Etiquetas no WhatsApp',
 'readtime':'4 min de leitura',
 'prose':'''
        <p>O <a href="https://faq.whatsapp.com/641562844337957" rel="noopener">WhatsApp Business tem etiquetas</a> (labels) — marcações coloridas em cada conversa que montam um mini-funil sem pagar nada. Pra operação pequena, é o "CRM de mentira" que funciona de verdade.</p>

        <h2>O funil em etiquetas</h2>
        <ul>
          <li><b>Novo contato</b> → chegou, ninguém tratou</li>
          <li><b>Em atendimento</b> → conversa em andamento</li>
          <li><b>Aguardando cliente</b> → a bola está do lado dele</li>
          <li><b>Orçamento enviado</b> → proposta na mesa</li>
          <li><b>Fechado / Perdido</b> → fim do ciclo</li>
          <li><b>VIP / Urgente</b> → prioridade alta</li>
        </ul>
        <p>Filtrando por etiqueta, a tela de conversas vira o funil: você vê de relance quantos orçamentos estão pendentes, quantos clientes esperam resposta.</p>

        <h2>As regras que fazem funcionar</h2>
        <p>Etiqueta sem disciplina vira enfeite: <strong>uma conversa, uma etiqueta, sempre atualizada</strong> — a conversa mudou de estado, a etiqueta muda junto. E revisão semanal: a lista "orçamento enviado" parada há 5 dias é o follow-up da semana.</p>

        <h2>Onde a etiqueta termina</h2>
        <p>Sem relatório, sem automação, sem múltiplos atendentes com controle — a etiqueta é memória visual, não processo. Quando o volume exige que "orçamento enviado" dispare follow-up sozinho, ou que 5 atendentes dividam a fila sem pisar no pé — é quando o app grátis acabou e a plataforma começa.</p>''',
 'faq':[
   ('O que são etiquetas no WhatsApp Business?','Marcações coloridas aplicadas em cada conversa no app Business — montam um mini-funil de atendimento (novo, em atendimento, aguardando, orçamento, fechado) sem nenhum custo ou sistema extra.'),
   ('Como usar etiquetas como funil?','Defina as etapas do seu atendimento como etiquetas e aplique uma por conversa, sempre atualizada. Filtrando pela etiqueta, a lista de conversas vira a visão do funil — e a revisão semanal das etiquetas paradas vira seu follow-up.'),
   ('Quando as etiquetas não são suficientes?','Quando precisar de automação (etiqueta disparando ação), relatório de funil, ou múltiplos atendentes com controle e histórico — aí é plataforma de atendimento/CRM de verdade.'),
   ('Quantas etiquetas usar?','O mínimo que representa seu processo — tipicamente 5-8. Etiqueta demais vira complexidade sem ganho; cada etiqueta deve marcar um estado real da conversa, não categoria decorativa.'),
 ],
 'related':['pipeline-de-vendas','whatsapp-atendimento-boas-praticas','o-que-e-crm'],
},
{
 'slug':'quando-saas-nao-resolve',
 'cat':'Estratégia',
 'title':'Quando o SaaS não resolve: os problemas que software nenhum conserta',
 'title_tag':'Quando SaaS não resolve | VoipSimples Blog',
 'desc':'Software amplifica processo — o bom e o ruim. Os casos onde a resposta certa não é mais uma mensalidade.',
 'breadcrumb':'Quando SaaS não resolve',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Esse blog vende a ideia de software — então o honesto é dizer onde ela falha. SaaS é multiplicador: <strong>multiplica processo bom e processo ruim</strong>. E tem problema que não é de software.</p>

        <h2>Os casos onde SaaS não é a resposta</h2>
        <ul>
          <li><b>Processo que não existe</b>: não dá pra sistematizar o que ninguém decidiu como fazer — primeiro o processo, depois a ferramenta</li>
          <li><b>Problema de gente</b>: conflito de equipe, dono ausente, funcionário desalinhado — software nenhum resolve gestão de pessoas</li>
          <li><b>Problema de produto</b>: se ninguém quer o que você vende, CRM não cria demanda</li>
          <li><b>Processo raro e excepcional</b>: o que acontece 3x por ano não precisa de sistema — precisa de procedimento escrito</li>
          <li><b>Cedo demais</b>: empresa de 3 pessoas com 20 clientes não precisa de ERP — precisa de planilha e foco</li>
        </ul>

        <h2>O sinal de que é problema de processo</h2>
        <p>Pergunta-teste: <strong>se você tivesse 10x mais clientes amanhã, o que quebraria?</strong> Se a resposta é "a ferramenta", é caso de software. Se é "a gente não sabe como atenderia" — é processo, e o software comprado antes vira mais uma camada do caos.</p>

        <h2>A conta da pressa</h2>
        <p>SaaS mal escolhido não é só mensalidade perdida: é implantação que ocupa a equipe, dados migrados pra lugar errado, e a aversão criada ("já tentamos sistema, não funciona"). A decisão certa de NÃO comprar vale tanto quanto a de comprar — e é a que este blog sempre vai respeitar.</p>''',
 'faq':[
   ('Quando software não resolve o problema?','Quando o problema não é de ferramenta: processo inexistente, conflito de equipe, falta de demanda, tarefa rara demais ou empresa cedo demais pra complexidade. Software amplifica o que existe — inclusive o caos.'),
   ('Como saber se preciso de software ou de processo?','Pergunta-teste: "com 10x mais clientes, o que quebra?" — se a resposta é a ferramenta, é caso de software; se é "não sabemos como faríamos", é processo primeiro. Sistematizar o que não existe só cria confusão digital.'),
   ('Software resolve bagunça organizacional?','Não — multiplica. Empresa desorganizada com ERP vira bagunça com licença paga. A ordem é sempre: processo → procedimento → ferramenta.'),
   ('Qual o custo de comprar SaaS errado?','Mais que a mensalidade: tempo de implantação da equipe, dados migrados pro sistema errado, e a aversão ("sistema não funciona") que adia a próxima tentativa correta. Decidir não comprar também é decisão boa.'),
 ],
 'related':['implementacao-saas-30-dias','saas-vs-planilha','contratos-saas-o-que-olhar'],
},
{
 'slug':'custo-api-whatsapp',
 'cat':'Fundamentos',
 'title':'Quanto custa a API do WhatsApp: o modelo de cobrança explicado',
 'title_tag':'Custo da API do WhatsApp | VoipSimples Blog',
 'desc':'A API oficial do WhatsApp não é mensalidade fixa — cobra por conversa. Como a conta funciona e quanto esperar.',
 'breadcrumb':'Custo da API WhatsApp',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>A <a href="https://developers.facebook.com/docs/whatsapp/pricing" rel="noopener">API oficial do WhatsApp</a> não se compra como SaaS normal — a Meta cobra <strong>por conversa</strong>, não por mês. Entender a lógica evita susto na fatura:</p>

        <h2>Como a Meta cobra</h2>
        <ul>
          <li><b>Conversa de marketing</b>: propaganda, promoção, reativação — categoria mais cara, precisa de template aprovado</li>
          <li><b>Conversa de utilidade</b>: confirmação de pedido, lembrete de consulta, atualização — mais barata, também template</li>
          <li><b>Conversa de autenticação</b>: códigos OTP — categoria própria</li>
          <li><b>Janela de serviço (grátis)</b>: quando o CLIENTE inicia, você tem 24h pra responder livre — sem custo por mensagem</li>
        </ul>
        <p>Os valores são centavos de real por conversa e variam por categoria e país — a tabela oficial da Meta é a referência.</p>

        <h2>O custo da plataforma</h2>
        <p>A API em si não tem interface — você acessa por uma plataforma (BSP) que cobra mensalidade própria, às vezes com markup por conversa. Custo real = <strong>mensalidade da plataforma + conversas da Meta</strong>.</p>

        <h2>A conta pra pequeno negócio</h2>
        <p>Volume típico de empresa pequena: centenas de conversas/mês — a fatura da Meta costuma ficar em dezenas de reais, e a plataforma é o custo principal. A matemática que decide: custo total vs. o que uma camada de atendimento automatizado devolve (atendente a menos, resposta 24h, follow-up que não esquece) — a comparação honesta é contra o custo de gente, não contra zero.</p>''',
 'faq':[
   ('Quanto custa usar a API do WhatsApp?','A Meta cobra por conversa, por categoria: marketing (mais cara), utilidade, autenticação — valores de centavos de real. A janela de serviço (o cliente inicia, você responde em 24h) é gratuita. Some a mensalidade da plataforma que dá acesso à API.'),
   ('A API do WhatsApp é grátis?','O acesso em si não é mensalidade fixa — a Meta cobra por conversa iniciada pela empresa (marketing/utilidade/autenticação). Responder o cliente dentro da janela de 24h é grátis.'),
   ('Qual o custo mensal real pra pequena empresa?','Plataforma (BSP) + conversas cobradas pela Meta. Volume de centenas de conversas/mês gera fatura da Meta em dezenas de reais — a plataforma é o custo principal. Compare contra o custo de atendimento humano, não contra zero.'),
   ('Quem paga quando a empresa manda mensagem?','A empresa — conversas iniciadas pelo negócio (marketing, utilidade) são cobradas por template/categoria. Quando o cliente inicia, a janela de 24h de resposta é gratuita.'),
 ],
 'related':['whatsapp-business-api','marketing-whatsapp-permitido','resposta-automatica-whatsapp'],
},
{
 'slug':'voz-e-texto-integrados',
 'cat':'Fundamentos',
 'title':'Voz e texto integrados: por que telefone e WhatsApp deveriam morar no mesmo lugar',
 'title_tag':'Voz e texto integrados | VoipSimples Blog',
 'desc':'O cliente liga e depois manda WhatsApp — e a empresa trata como dois mundos. Integrar voz e texto é o fim do "me conta de novo".',
 'breadcrumb':'Voz + texto integrados',
 'readtime':'4 min de leitura',
 'prose':'''
        <p>O cliente brasileiro usa os dois: liga quando é urgente, manda WhatsApp quando é assíncrono. A empresa típica trata como dois mundos separados — e é por isso que o cliente repete a história toda vez que muda de canal.</p>

        <h2>O custo do "me conta de novo"</h2>
        <p>Ligou de manhã, explicou; mandou WhatsApp à tarde, explicou de novo — pra outra pessoa, que não viu a ligação. Cada repetição é atrito, e atrito é o que o cliente lembra de você. O atendimento fragmentado não parece "canais diferentes" pro cliente: <strong>parece empresa que não se fala</strong>.</p>

        <h2>O que integrar muda</h2>
        <ul>
          <li><b>Uma ficha só</b>: a ligação e a conversa de chat aparecem na mesma timeline do cliente — quem atende vê o todo</li>
          <li><b>Histórico completo</b>: o que foi dito em voz ontem informa o texto de hoje</li>
          <li><b>Escalonamento natural</b>: o chat que precisa de voz vira ligação sem o cliente repetir nada</li>
          <li><b>Métrica unificada</b>: o volume real de atendimento (voz+texto) aparece num lugar só</li>
        </ul>

        <h2>A tecnologia já existe</h2>
        <p>É o modelo do atendimento omnichannel: VoIP + WhatsApp + outros canais na mesma plataforma. Pra empresa pequena o ganho é desproporcional — sem integração, o "omnichannel" é duas ferramentas e um caderno de memória.</p>''',
 'faq':[
   ('O que significa integrar voz e texto?','Telefone (VoIP) e WhatsApp/chat no mesmo sistema: a ficha do cliente mostra ligações e conversas juntas, o atendente vê o histórico completo, e a conversa escala de texto pra voz sem o cliente repetir nada.'),
   ('Por que separar telefone e WhatsApp é problema?','Porque o cliente usa os dois como um canal só — separado, ele repete a história a cada troca e a empresa parece desorganizada. "Me conta de novo" é atrito que custa satisfação.'),
   ('Integração de canais é coisa de empresa grande?','Era — hoje plataformas SaaS entregam omnichannel (voz + WhatsApp + Instagram) por mensalidade acessível. Pra pequena empresa é a diferença entre atendimento confuso e profissional.'),
   ('O que é omnichannel?','Atendimento onde todos os canais (telefone, WhatsApp, chat, e-mail) compartilham a mesma ficha do cliente — não canais paralelos. Diferente de multicanal (vários canais, cada um isolado).'),
 ],
 'related':['atendimento-multicanal','telefonia-empresarial','o-que-e-voip'],
},
{
 'slug':'seguranca-conta-whatsapp',
 'cat':'Operação',
 'title':'Segurança da conta WhatsApp: como não perder o número da empresa',
 'title_tag':'Segurança no WhatsApp | VoipSimples Blog',
 'desc':'O WhatsApp da empresa é ativo crítico — clonagem e banimento derrubam o canal inteiro. A blindagem básica.',
 'breadcrumb':'Segurança WhatsApp',
 'readtime':'5 min de leitura',
 'prose':'''
        <p>Se o WhatsApp é o canal principal de atendimento, o número é ativo crítico — e dois riscos o derrubam: <strong>clonagem</strong> (alguém toma o número) e <strong>banimento</strong> (a Meta suspende). Os dois são evitáveis com cuidado básico.</p>

        <h2>Anti-clonagem</h2>
        <ul>
          <li><b>PIN de 2 fatores ativo</b>: Configurações → Conta → Verificação em duas etapas — sem ele, quem tiver o código SMS toma a conta</li>
          <li><b>Código nunca se compartilha</b>: o golpe clássico é "me manda o código que chegou aí" — o código é a chave da conta</li>
          <li><b>E-mail de recuperação</b>: cadastrado no PIN — se esquecer o PIN, é a saída</li>
          <li><b>Sessões abertas revisadas</b>: WhatsApp Web/Desktop deixa sessão em computador — revise dispositivos conectados</li>
        </ul>

        <h2>Anti-banimento</h2>
        <ul>
          <li><b>App oficial só</b>: WhatsApp modificado (GB, Plus) é banimento garantido quando pego</li>
          <li><b>Nada de disparo em massa no app normal</b>: envio em volume lê como spam — banimento por sinal</li>
          <li><b>Automação só via API oficial</b>: ferramenta não-oficial viola os termos — risco permanente</li>
          <li><b>Reputação do número</b>: bloqueios e denúncias derrubam a qualidade — conteúdo que as pessoas pediram pra receber mantém alta</li>
        </ul>

        <h2>O plano B</h2>
        <p>Se o número cair: API oficial tem recuperação via suporte da Meta/plataforma; app normal é mais frágil. E a lição estrutural: <strong>o canal crítico merece documentação</strong> — quem tem acesso, como recupera, onde mora o PIN. O dia que o WhatsApp cai não é o dia de descobrir que só o estagiário sabia a senha.</p>''',
 'faq':[
   ('Como proteger o WhatsApp da empresa contra clonagem?','Ative o PIN de verificação em duas etapas, nunca compartilhe o código SMS (é a chave da conta), cadastre e-mail de recuperação e revise as sessões WhatsApp Web abertas.'),
   ('O que faz o número ser banido?','App modificado, disparo em massa no app normal, automação não-oficial e acúmulo de bloqueios/denúncias dos destinatários. A Meta mede a "qualidade" do número por esses sinais.'),
   ('Perdi o número da empresa — e agora?','PIN/e-mail de recuperação pra conta clonada; suporte Meta/plataforma pra API oficial banida. Prevenção é muito mais barata que recuperação — documente acessos e PIN antes do problema.'),
   ('Posso usar ferramenta não-oficial de automação?','Não recomendo — viola os termos da Meta e a conta fica em risco permanente de banimento. Automação legítima = API oficial via plataforma autorizada.'),
 ],
 'related':['marketing-whatsapp-permitido','whatsapp-business-api','resposta-automatica-whatsapp'],
},
{
 'slug':'validar-ideia-microsaas',
 'cat':'Empreender',
 'title':'Validar ideia de microSaaS: como testar antes de escrever uma linha de código',
 'title_tag':'Validar ideia de microSaaS | VoipSimples Blog',
 'desc':'A ideia de microSaaS se valida conversando e vendendo — não construindo. O roteiro de 4 semanas pra saber se vale.',
 'breadcrumb':'Validar microSaaS',
 'readtime':'6 min de leitura',
 'prose':'''
        <p>O erro clássico do fundador de microSaaS: 6 meses construindo pra descobrir que ninguém pagava. A validação correta acontece <strong>antes do produto</strong> — com conversa e tentativa de venda, não código.</p>

        <h2>Semana 1-2: conversar com quem tem a dor</h2>
        <p>Encontre 15-20 pessoas do nicho e pergunte sobre o <strong>problema</strong>, não sobre sua solução: "como você resolve isso hoje? quanto te custa? o que já tentou?" — quem resolve com gambiara sofrida é sinal verde; quem diz "seria legal ter" sem dor é sinal amarelo. A pergunta proibida: "você usaria um app que...?" — todo mundo diz sim pra ideia de graça.</p>

        <h2>Semana 3: a oferta antes do produto</h2>
        <p>Monte a página simples (problema + solução + preço + "entrar na lista") e ofereça de verdade: proposta pra quem conversou, post nos grupos do nicho, anúncio pequeno. A métrica real não é clique — é <strong>compromisso</strong>: quem assina lista, quem aceita o preço, quem pergunta "quando sai?".</p>

        <h2>Semana 4: a decisão honesta</h2>
        <p>Critério de corte definido antes de começar (ex.: "10 pessoas dispostas a pagar"): passou → constrói o MVP mínimo; não passou → a ideia morreu barato, que é exatamente o objetivo da validação. <strong>Validação que sempre "passa" é racionalização</strong> — o teste existe pra matar a ideia cedo quando ela merece morrer.</p>

        <h2>O atalho que cola</h2>
        <p>Se a ideia é prosseguir um processo que você já faz manual, o microSaaS nasce do próprio serviço: entregue manual primeiro ("SaaS de concierge"), cobre por ele, e automatize só o que a operação real comprovar que dói. O código vem depois da receita — ordem invertida da que mata a maioria dos projetos.</p>''',
 'faq':[
   ('Como validar uma ideia de microSaaS?','Antes de codar: converse com 15-20 pessoas do nicho sobre o problema (não sobre sua solução), monte uma página com preço real, e ofereça de verdade. Corte definido antes: ex., "10 dispostos a pagar" — sem isso, a ideia morre barato.'),
   ('Quanto tempo leva pra validar?','4 semanas bem feitas: 1-2 de conversas com o nicho, 1 de oferta real, 1 de decisão. Validação que demora mais que isso geralmente é procrastinação com nome bonito.'),
   ('Qual o erro mais comum na validação?','Perguntar "você usaria?" — todo mundo diz sim pra ideia de graça. O sinal real é compromisso: quem paga adiantado, quem aceita preço, quem pergunta quando sai. Opinião é grátis; dinheiro não.'),
   ('O que é MVP concierge?','Entregar o resultado do software manualmente antes de construí-lo: você faz o serviço à mão, cobra por ele, e só automatiza o que a operação real mostrar que dói. Receita antes de código.'),
 ],
 'related':['nichos-para-microsaas','precificar-microsaas','o-que-e-microsaas'],
},
]
