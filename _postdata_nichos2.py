# -*- coding: utf-8 -*-
# Rodada 2 de nichos — pautas-seo.md (farmacias, transportadoras, condominios, oticas,
# escolas de idiomas, moveis planejados, buffets). DATE fixo 23/dez.
DATE = '2026-12-23'
DATE_HUMAN = '23 de dezembro de 2026'

POSTS_ALGO = [
{
 'slug':'ia-para-farmacias',
 'tag':'Nichos',
 'title':'IA para farmácias: atender receita, recompra e delivery sem segurar o balcão',
 'title_tag':'IA para farmácias | Algoritmo Vivo',
 'desc':'IA para farmácia no WhatsApp: responder sobre remédio, orçamento de receita, recompra de uso contínuo e delivery — sem tirar ninguém do balcão.',
 'breadcrumb':'IA para farmácias',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>A farmácia tem uma particularidade que nenhum outro varejo tem: <strong>o cliente pergunta antes de comprar</strong> — tem esse remédio? quanto custa? precisa de receita? entrega? E pergunta no WhatsApp, quase sempre enquanto o balcão está cheio. <strong>Quem responde primeiro, vende — e quem demora, perde pro concorrente da esquina.</strong></p>

      <h2>O que consome o WhatsApp da farmácia</h2>
      <ul>
        <li><b>"Tem X? Quanto custa?"</b> — consulta de preço e disponibilidade, dezenas por dia</li>
        <li><b>Orçamento de receita</b> — foto da receita no WhatsApp, cliente esperando valor</li>
        <li><b>Recompra</b> — cliente de remédio contínuo que a farmácia nunca lembra de comprar de novo</li>
        <li><b>Delivery</b> — status do pedido, horário, forma de pagamento</li>
      </ul>
      <p>Tudo isso é repetitivo — e exatamente por isso é o tipo de demanda que uma IA resolve na hora, sem encostar no balcão.</p>

      <h2>O que a IA faz na prática</h2>
      <ol>
        <li><b>Responde preço e disponibilidade</b> na hora, a partir do catálogo — o cliente decide ali, não espera.</li>
        <li><b>Recebe a foto da receita</b>, identifica os itens e já organiza o orçamento pro balcão só confirmar.</li>
        <li><b>Lembra a recompra</b>: quem compra remédio de uso contínuo recebe mensagem automática no ciclo certo ("seu Omeprazol deve estar acabando — já separo?").</li>
        <li><b>Atualiza o delivery</b> sozinha — pedido saiu, tempo estimado, sem o cliente precisar ligar.</li>
      </ol>
      <p>Observação importante: a IA orquestra o atendimento e a informação — <strong>não recomenda medicamento nem interpreta receita</strong>. Qualquer decisão farmacêutica continua sendo do farmacêutico; a IA só tira o gargalo operacional.</p>

      <h2>Por onde começar</h2>
      <p>Automatize primeiro as duas perguntas que mais chegam (preço/disponibilidade + delivery). Depois ative a recompra programada — é onde está o dinheiro parado: cliente fiel que a farmácia simplesmente esquece de lembrar.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA pode indicar remédio pro cliente?','Não — a IA atende a parte operacional: preço, disponibilidade, recebimento da foto da receita, status do delivery e lembretes de recompra. Indicação farmacêutica, dose e interpretação de receita seguem exclusivamente com o farmacêutico.'),
   ('Como funciona o lembrete de recompra?','A partir do histórico de compra, o sistema calcula o ciclo do medicamento de uso contínuo (ex.: caixa para 30 dias) e dispara mensagem automática no WhatsApp quando o remédio está próximo de acabar — aumentando recompra sem esforço do balcão.'),
   ('Funciona com WhatsApp comum ou precisa da API?','Pra automação de verdade (resposta automática, lembretes, histórico) é preciso a API oficial do WhatsApp Business — o app gratuito não permite esse nível de automação e ainda corre risco de bloqueio se usado com ferramentas piratas.'),
   ('Quanto custa automatizar o WhatsApp da farmácia?','Depende do volume e das integrações (catálogo, delivery, CRM), mas geralmente sai por uma fração do custo de um atendente dedicado — e atende 24h, inclusive no horário de pico do balcão.'),
 ],
 'cta':('Sua farmácia vendendo enquanto o balcão atende.','Quero automatizar o WhatsApp'),
 'related':[
   ('ia-para-clinicas-veterinarias.html','IA para veterinárias','Nicho vizinho: agenda e pós-atendimento'),
   ('cliente-nao-responde-whatsapp.html','Cliente não responde?','Roteiro de follow-up que funciona'),
   ('quanto-custa-automatizar-whatsapp.html','Quanto custa automatizar','Os números antes de decidir'),
 ],
},
{
 'slug':'ia-para-transportadoras',
 'tag':'Nichos',
 'title':'IA para transportadoras: o fim do "onde tá minha carga?" no telefone',
 'title_tag':'IA para transportadoras | Algoritmo Vivo',
 'desc':'IA para transportadora no WhatsApp: rastreio automático, status de coleta e entrega, documentação e comunicação com motorista — sem atendente repetindo status o dia todo.',
 'breadcrumb':'IA para transportadoras',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>O cliente da transportadora quer uma coisa só: saber onde está a carga. E pergunta ligando, mandando WhatsApp, cobrando — várias vezes ao dia. <strong>Na maioria das transportadoras, uma pessoa passa o dia inteiro repetindo status de entrega.</strong> Esse é exatamente o trabalho que uma IA elimina.</p>

      <h2>As 4 conversas que ocupam a operação</h2>
      <ul>
        <li><b>"Onde tá minha carga?"</b> — status de rastreio, de longe a maior demanda</li>
        <li><b>"Já coletou? Quando entrega?"</b> — previsão e agendamento</li>
        <li><b>Documentos</b> — nota, CTe, comprovante de entrega que o cliente pede de novo</li>
        <li><b>Cotação</b> — preço de frete respondido um a um no WhatsApp</li>
      </ul>

      <h2>O que a IA resolve sozinha</h2>
      <ol>
        <li><b>Responde status na hora</b>: cliente manda o número da carga/nota e recebe a posição atual automaticamente — sem esperar atendente.</li>
        <li><b>Avisa proativamente</b>: coletou, saiu pra entrega, entregou — o cliente é notificado antes de precisar perguntar.</li>
        <li><b>Envia documentos</b>: comprovante de entrega e notas reenviados na hora, sem "deixa eu verificar".</li>
        <li><b>Pré-qualifica a cotação</b>: coleta origem, destino, tipo de carga e passa pro comercial já com os dados prontos.</li>
      </ol>
      <p>O efeito é duplo: o cliente para de ligar (é informado antes de perguntar) e o time de atendimento volta a focar em exceção — atraso, avaria, negociação — em vez de repetir "saiu pra entrega" 40 vezes.</p>

      <h2>Onde começa</h2>
      <p>O primeiro passo é sempre o status automático — é 70% da demanda e o alívio mais imediato. Depois vêm os avisos proativos (que cortam a pergunta antes dela existir) e a cotação pré-qualificada.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA integra com o sistema de rastreio da transportadora?','Sim — a IA consulta o TMS/ERP ou a fonte de rastreio e responde o status atual da carga automaticamente no WhatsApp. Sem integração, também funciona com atualização de status cadastrada pela própria operação.'),
   ('O cliente consegue receber avisos automáticos do pedido?','Sim — em cada mudança de status (coletado, em trânsito, saiu pra entrega, entregue) o sistema dispara a notificação pro cliente no WhatsApp antes que ele precise perguntar.'),
   ('Funciona pra transportadora pequena?','Funciona — e é onde mais faz diferença. Na operação pequena, a mesma pessoa atende telefone, WhatsApp e motorista; automatizar o status libera horas por dia sem contratar ninguém.'),
   ('A IA consegue responder cotação de frete?','Ela coleta as informações da cotação (origem, destino, tipo e peso da carga) e entrega a demanda qualificada pro comercial — ou responde direto quando a tabela de frete for parametrizável.'),
 ],
 'cta':('Cliente informado sem atendente repetindo status.','Quero ver na minha operação'),
 'related':[
   ('numero-banido-whatsapp.html','Número banido?','Previna antes de perder o canal'),
   ('atendimento-omnichannel.html','Atendimento omnichannel','WhatsApp + telefone + site juntos'),
   ('recuperar-pedido-abandonado-whatsapp.html','Pedido abandonado','Recupere a venda no WhatsApp'),
 ],
},
{
 'slug':'ia-para-condominios',
 'tag':'Nichos',
 'title':'IA para condomínios e síndicos: boleto, reserva e reclamação sem sobrecarregar a portaria',
 'title_tag':'IA para condomínios | Algoritmo Vivo',
 'desc':'IA para condomínio no WhatsApp: segunda via de boleto, reserva de área comum, registro de reclamação e avisos — sem a portaria ou o síndico virarem central de atendimento.',
 'breadcrumb':'IA para condomínios',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>A portaria do condomínio atende visitante, controla entrega, recebe encomenda — e ainda responde morador perguntando boleto, reclamando de barulho e querendo reservar o salão. <strong>O síndico e a portaria viraram uma central de atendimento que nunca foi contratada pra isso.</strong> A IA tira esse peso.</p>

      <h2>O que mais chega no WhatsApp do condomínio</h2>
      <ul>
        <li><b>Segunda via do boleto</b> — o pedido mais repetido de todos</li>
        <li><b>Reserva de área comum</b> — churrasqueira, salão, quadra: data livre? como reserva?</li>
        <li><b>Reclamação e ocorrência</b> — barulho, vaga ocupada, lâmpada queimada</li>
        <li><b>Avisos</b> — manutenção da piscina, desligamento de água, assembleia</li>
      </ul>

      <h2>O que a IA resolve</h2>
      <ol>
        <li><b>Boleto na hora</b>: morador pede, recebe a segunda via automaticamente — sem a portaria precisar parar o que está fazendo.</li>
        <li><b>Reserva de área comum</b>: consulta data disponível e registra a reserva na hora, com as regras do espaço já informadas.</li>
        <li><b>Registro formal de reclamação</b>: recebe a ocorrência, classifica e encaminha pro responsável certo — com protocolo, não em conversa solta.</li>
        <li><b>Avisos em massa</b>: comunicado oficial do condomínio disparado pra todos os moradores de uma vez.</li>
      </ol>

      <h2>O ganho real</h2>
      <p>Não é só economia de tempo — é <strong>rastreabilidade</strong>. Reclamação registrada com protocolo vira histórico; aviso disparado vira comprovação de que o morador foi comunicado. O que antes se perdia em conversa de WhatsApp vira registro organizado que o síndico usa na assembleia.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA consegue mandar a segunda via do boleto do condomínio?','Sim — integrada ao sistema de gestão ou recebendo os boletos cadastrados, ela identifica o morador e envia a segunda via automaticamente no WhatsApp.'),
   ('Funciona pra reserva de churrasqueira e salão?','Sim — a IA consulta a agenda do espaço, informa as datas livres e regras, e registra a reserva na hora, eliminando o "pergunta na portaria".'),
   ('Como fica o registro de reclamação?','Cada ocorrência vira um registro com data, morador e classificação — encaminhada pro responsável e com protocolo pro morador acompanhar. Acaba a reclamação perdida em conversa.'),
   ('O síndico precisa de WhatsApp Business?','Pra automação (boleto, reserva, aviso em massa) é preciso a API oficial do WhatsApp Business. O WhatsApp comum do zelador não permite essa automação de forma segura.'),
 ],
 'cta':('Portaria e síndico livres do atendimento repetitivo.','Quero automatizar o condomínio'),
 'related':[
   ('automacao-para-imobiliarias.html','Automação p/ imobiliárias','Segmento vizinho'),
   ('cobranca-automatica-para-contadores.html','Cobrança automática','Mesma lógica do boleto do condomínio'),
   ('disparo-em-massa-whatsapp.html','Disparo em massa','Avisos pros moradores de uma vez'),
 ],
},
{
 'slug':'ia-para-oticas',
 'tag':'Nichos',
 'title':'IA para óticas: orçamento, status da lente e retorno sem perder cliente no WhatsApp',
 'title_tag':'IA para óticas | Algoritmo Vivo',
 'desc':'IA para ótica no WhatsApp: orçamento de armação e lente, aviso de "seus óculos chegaram", retorno anual de exame e agendamento — automatizado.',
 'breadcrumb':'IA para óticas',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Quem compra óculos não compra na hora — experimenta, orça, pensa e volta. E no meio do caminho pergunta no WhatsApp: quanto fica a lente? a armação chegou? meus óculos estão prontos? <strong>A ótica que responde na hora fecha; a que demora perde o cliente pro concorrente do mesmo shopping.</strong></p>

      <h2>As demandas que travam o atendimento</h2>
      <ul>
        <li><b>Orçamento</b> — foto da receita + "quanto fica?", repetido o dia todo</li>
        <li><b>"Meus óculos chegaram?"</b> — status do laboratório cobrado pelo cliente</li>
        <li><b>Lembretes</b> — retorno anual de exame que a ótica nunca lembra</li>
        <li><b>Agendamento</b> — ajuste, troca, consulta de acompanhamento</li>
      </ul>

      <h2>O que a IA automatiza</h2>
      <ol>
        <li><b>Orçamento assistido</b>: recebe a foto da receita, identifica o tipo de lente e organiza o orçamento — o cliente não fica esperando.</li>
        <li><b>Aviso de chegada</b>: o laboratório entregou? o sistema avisa o cliente "seus óculos estão prontos" sem ninguém ligar um a um.</li>
        <li><b>Retorno programado</b>: quem fez exame há um ano recebe o lembrete de revisão automaticamente — a receita da ótica que ela não lembra de cobrar.</li>
        <li><b>Agendamento</b>: horário de ajuste e acompanhamento marcado no chat, sem ligação.</li>
      </ol>
      <p>O ponto alto é a <strong>receita recorrente parada</strong>: cliente que precisa de exame anual e de óculos novos é receita quase garantida — mas a maioria das óticas simplesmente nunca entra em contato de novo.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA consegue orçar a lente pela foto da receita?','A IA recebe a foto da receita, extrai os dados (grau, tipo) e monta o orçamento base — ou já responde na hora quando a tabela de lentes está parametrizada. Casos especiais seguem pro balconista.'),
   ('Como aviso o cliente que os óculos chegaram?','Quando o laboratório entrega, o status muda e o sistema dispara o aviso automático no WhatsApp do cliente — sem ligação manual, com registro do aviso.'),
   ('Vale a pena pra ótica pequena?','Principalmente pra pequena: nela, o mesmo balconista atende loja e WhatsApp. A IA assume o orçamento repetitivo e o aviso de chegada — e a recompra anual que nunca acontecia.'),
   ('O lembrete de exame anual é automático?','Sim — a partir da data da última consulta/exame, o sistema dispara o lembrete no ciclo certo (ex.: 11 meses depois), reengajando o cliente sem esforço.'),
 ],
 'cta':('Não deixe a receita do retorno anual parada.','Quero ver na minha ótica'),
 'related':[
   ('ia-para-clinicas.html','IA para clínicas','Agendamento e retorno — mesmo padrão'),
   ('recuperar-pedido-abandonado-whatsapp.html','Recuperar pedido','O cliente que esfriou'),
   ('follow-up-de-orcamento-automatico.html','Follow-up de orçamento','O cliente que sumiu depois do preço'),
 ],
},
{
 'slug':'ia-para-escolas-de-idiomas',
 'tag':'Nichos',
 'title':'IA para escolas de idiomas: matrícula, mensalidade e o aluno que não abandona',
 'title_tag':'IA para escolas de idiomas | Algoritmo Vivo',
 'desc':'IA para escola de idiomas no WhatsApp: captar aluno novo, cobrar mensalidade, lembrar rematrícula e reengajar quem sumiu — automatizado.',
 'breadcrumb':'IA para escolas de idiomas',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Escola de idiomas vive de retenção: o aluno que rematricula todo semestre paga o ano. Mas a maior parte do WhatsApp da secretaria é atendimento repetitivo — preço, horário de turma, segunda via, "tem vaga?" — e a rematrícula e o aluno sumido ficam pra depois. <strong>A IA assume o repetitivo pra secretaria cuidar da retenção.</strong></p>

      <h2>O que ocupa a secretaria</h2>
      <ul>
        <li><b>"Quanto custa? Tem turma de noite?"</b> — captação respondida um a um</li>
        <li><b>Mensalidade</b> — cobrança manual, segunda via, negociação</li>
        <li><b>Rematrícula</b> — o aluno que simplesmente não volta porque ninguém lembrou</li>
        <li><b>Faltou, sumiu</b> — o aluno que abandona aos poucos e ninguém reengaja</li>
      </ul>

      <h2>O que a IA resolve</h2>
      <ol>
        <li><b>Capta o lead novo na hora</b>: responde preço, turmas e horários, e já agenda a aula experimental — sem o lead esfriar esperando retorno.</li>
        <li><b>Cobra a mensalidade</b>: lembrete antes do vencimento, segunda via automática, follow-up do atrasado.</li>
        <li><b>Puxa a rematrícula</b>: no fim do período, o sistema convida o aluno pra rematricular — antes dele esquecer.</li>
        <li><b>Reengaja o sumido</b>: quem faltou 2 semanas recebe mensagem de retorno antes de virar evasão.</li>
      </ol>

      <h2>O dinheiro está na retenção</h2>
      <p>A conta é simples: <strong>retomar um aluno custa muito menos que captar um novo</strong>. Cada rematrícula que a IA lembra e cada aluno reengajado antes de abandonar é receita preservada — e é exatamente o trabalho que a secretaria não tem tempo de fazer manualmente.</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA capta aluno novo no WhatsApp?','Sim — responde preço, turmas e horários na hora, qualifica o interesse e agenda a aula experimental, sem o lead esperar retorno da secretaria.'),
   ('Consegue cobrar a mensalidade automaticamente?','Sim — dispara lembrete antes do vencimento, envia segunda via do boleto/pix e faz o follow-up do aluno em atraso.'),
   ('Como funciona a rematrícula automática?','No fim do período/semestre, o sistema identifica os alunos ativos e envia o convite de rematrícula com prazo — reengajando quem normalmente não voltaria por simples esquecimento.'),
   ('E o aluno que está abandonando?','A IA detecta o padrão (faltas seguidas, sem resposta) e dispara mensagem de reengajamento antes da evasão — ou alerta a coordenação pra contato humano quando necessário.'),
 ],
 'cta':('Menos evasão, mais rematrícula — sem sobrecarregar a secretaria.','Quero ver na minha escola'),
 'related':[
   ('automacao-para-escolas.html','Automação p/ escolas','Segmento educação mais amplo'),
   ('cobranca-automatica-para-contadores.html','Cobrança automática','Mesma lógica da mensalidade'),
   ('cliente-nao-responde-whatsapp.html','Cliente não responde?','O aluno que sumiu'),
 ],
},
{
 'slug':'ia-para-moveis-planejados',
 'tag':'Nichos',
 'title':'IA para móveis planejados: o orçamento por foto que não morre no WhatsApp',
 'title_tag':'IA para móveis planejados | Algoritmo Vivo',
 'desc':'IA para marcenaria e móveis planejados no WhatsApp: receber foto/medida, qualificar o projeto, dar pré-orçamento e agendar visita — sem a serralheria virar call center.',
 'breadcrumb':'IA para móveis planejados',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Pedir móvel planejado hoje começa no WhatsApp: o cliente manda foto do ambiente, medida aproximada, referência do Pinterest — e espera um "quanto custa mais ou menos?". <strong>Na maioria das marcenarias, esse pedido morre na fila: quem faz o orçamento é a mesma pessoa que projeta e produz.</strong> A IA segura esse funil.</p>

      <h2>O funil que trava a marcenaria</h2>
      <ul>
        <li><b>"Quanto fica um assim?"</b> — foto + medida esperando orçamento por dias</li>
        <li><b>Qualificação repetida</b> — metragem, material, prazo, cidade perguntados um a um</li>
        <li><b>Follow-up do orçamento</b> — o projeto que ficou parado e ninguém cobrou</li>
        <li><b>Agendar visita</b> — medição no local marcada em conversa solta</li>
      </ul>

      <h2>O que a IA resolve</h2>
      <ol>
        <li><b>Recebe foto e medida</b> e já coleta o que falta (ambiente, material, prazo) — o projeto chega qualificado pro projetista.</li>
        <li><b>Dá pré-orçamento</b>: com tabela parametrizada, responde uma faixa de preço na hora — o cliente não espera dias pra saber se cabe no bolso.</li>
        <li><b>Faz o follow-up</b>: o orçamento enviado e não respondido ganha cadência automática — o projeto não morre por esquecimento.</li>
        <li><b>Agenda a medição</b>: visita técnica marcada no chat, com dia/hora confirmados.</li>
      </ol>

      <h2>O diferencial</h2>
      <p>O projeto planejado tem <strong>ticket alto e ciclo longo</strong> — e o cliente pede orçamento em 3 lugares. Ganha quem responde primeiro com algo concreto: nem que seja um "fica entre X e Y — agenda a medição pra eu fechar o valor?".</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA consegue dar pré-orçamento pela foto?','Sim — recebendo foto e medidas, a IA coleta as informações restantes e, com a tabela de preço parametrizada, responde uma faixa de valor na hora. O orçamento fechado segue pro projetista após a medição.'),
   ('Como o cliente manda a foto do ambiente?','Pelo próprio WhatsApp — a IA recebe a imagem, registra no projeto e já pergunta o que falta (medidas, material, prazo).'),
   ('O follow-up do orçamento enviado é automático?','Sim — se o cliente não respondeu, o sistema faz a cadência (ex.: D+1, D+3, D+7) perguntando sobre o orçamento, sem depender de ninguém lembrar.'),
   ('Agenda a visita técnica de medição?','Sim — a IA oferece as datas disponíveis e marca a visita no chat, confirmando com o cliente e registrando na agenda.'),
 ],
 'cta':('Orçamento respondido na hora, projeto que não morre.','Quero ver na minha marcenaria'),
 'related':[
   ('follow-up-de-orcamento-automatico.html','Follow-up de orçamento','O cliente que sumiu depois do preço'),
   ('ia-para-oficinas-mecanicas.html','IA para oficinas','Orçamento e status — mesmo padrão'),
   ('cliente-nao-responde-whatsapp.html','Cliente não responde?','O roteiro de follow-up'),
 ],
},
{
 'slug':'ia-para-buffets-e-eventos',
 'tag':'Nichos',
 'title':'IA para buffets e eventos: orçamento, data e cardápio sem perder a festa no WhatsApp',
 'title_tag':'IA para buffets e eventos | Algoritmo Vivo',
 'desc':'IA para buffet e eventos no WhatsApp: verificar data, dar pré-orçamento, apresentar cardápio e fechar visita — sem o cliente contratar o concorrente enquanto espera.',
 'breadcrumb':'IA para buffets e eventos',
 'readtime':'5 min de leitura',
 'prose':'''
      <p>Quem organiza festa quer três respostas rápidas: <strong>tem a data? quanto custa? o que tem no cardápio?</strong> E pede em 4 buffets ao mesmo tempo no WhatsApp. Quem responde primeiro com informação concreta ganha a visita — e a festa. <strong>O buffet que "vai verificar e já responde" perde o evento.</strong></p>

      <h2>As perguntas que não podem esperar</h2>
      <ul>
        <li><b>"Tem a data X livre?"</b> — a primeira pergunta de todo cliente</li>
        <li><b>"Quanto fica uma festa de 100 pessoas?"</b> — orçamento esperado na hora</li>
        <li><b>Cardápio e pacotes</b> — opções que o cliente quer comparar</li>
        <li><b>Agendar visita</b> — conhecer o espaço é o passo que fecha</li>
      </ul>

      <h2>O que a IA resolve</h2>
      <ol>
        <li><b>Responde a data na hora</b>: consulta a agenda e diz se a data está livre — antes do cliente desistir.</li>
        <li><b>Dá pré-orçamento</b>: nº de convidados + tipo de evento = faixa de preço na hora, com o convite pra fechar na visita.</li>
        <li><b>Apresenta os pacotes</b>: cardápio e opções enviados organizados no chat — o cliente compara sem sair da conversa.</li>
        <li><b>Agenda a visita</b>: o passo que fecha vendas, marcado ali mesmo.</li>
      </ol>

      <h2>A janela é curta</h2>
      <p>A pessoa que pesquisa buffet decide rápido — geralmente em dias, não semanas. <strong>Cada hora de espera é uma cotação a mais do concorrente na frente.</strong> Responder na hora com data + pré-orçamento + convite de visita é a diferença entre fechar e ficar no "vamos pensar".</p>

      <aside style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">
        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> — empresa especializada em automações com IA e sistemas omnichannel, criadora do sistema Mavix. De São Luís - MA, do Brasil para o mundo. Pare de perder clientes.</p>
      </aside>''',
 'faq':[
   ('A IA consegue responder se a data está livre?','Sim — integrada à agenda do buffet, ela consulta a disponibilidade e responde na hora se a data está livre, já oferecendo as alternativas próximas se estiver ocupada.'),
   ('Dá pré-orçamento de festa automaticamente?','Sim — com o número de convidados e tipo de evento, responde uma faixa de preço baseada nos pacotes cadastrados, e convida o cliente pra fechar na visita ao espaço.'),
   ('Como o cliente conhece o cardápio?','A IA envia os pacotes e cardápios organizados na conversa — o cliente compara as opções sem sair do WhatsApp.'),
   ('Agenda a visita ao espaço?','Sim — a visita de fechamento é marcada no chat, com data e horário confirmados, eliminando o vai-e-vem de ligação.'),
 ],
 'cta':('Responda a data antes do concorrente.','Quero ver no meu buffet'),
 'related':[
   ('ia-para-estetica-e-saloes.html','IA para estética/salões','Agendamento — mesmo padrão'),
   ('cliente-nao-responde-whatsapp.html','Cliente não responde?','Follow-up do orçamento'),
   ('follow-up-de-orcamento-automatico.html','Follow-up de orçamento','O evento que não fecha na hora'),
 ],
},
]

POSTS_MAVIX = [
{
 'slug':'ia-para-farmacias',
 'tag':'Nichos',
 'title':'IA para farmácias: responda preço, receita e delivery sem tirar ninguém do balcão',
 'title_tag':'IA para farmácias | Mavi',
 'desc':'IA para farmácia no WhatsApp: consulta de preço, foto de receita, recompra de remédio contínuo e delivery — automático, enquanto o balcão atende.',
 'breadcrumb':'IA para farmácias',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Farmácia tem uma pressão que nenhum varejo tem: o cliente pergunta antes de comprar — e pergunta no WhatsApp enquanto o balcão está cheio. <strong>Quem responde primeiro, vende.</strong> A IA assume essa resposta.</p>

          <h2>O que ocupa o WhatsApp</h2>
          <ul>
            <li><b>"Tem? Quanto custa?"</b> — consulta de preço e disponibilidade</li>
            <li><b>Foto da receita</b> — orçamento esperado na hora</li>
            <li><b>Recompra</b> — o remédio contínuo que a farmácia nunca lembra</li>
            <li><b>Delivery</b> — "já saiu? quanto tempo?"</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Responde preço e disponibilidade</b> na hora, a partir do catálogo.</li>
            <li><b>Organiza o orçamento de receita</b>: recebe a foto, prepara pro balcão confirmar.</li>
            <li><b>Lembra a recompra</b> no ciclo certo — o remédio de uso contínuo que virava cliente perdido.</li>
            <li><b>Avisa o delivery</b> sozinha, sem o cliente precisar ligar.</li>
          </ol>
          <p>A IA cuida da operação — <strong>não recomenda remédio nem lê receita</strong>: a decisão farmacêutica é sempre do farmacêutico.</p>
          <p><a href="../lp/whatsapp/">Veja funcionando — chama a Mavi.</a></p>''',
 'faq':[
   ('A IA pode indicar medicamento?','Não — ela atende a parte operacional: preço, disponibilidade, foto da receita, delivery e recompra. Indicação e interpretação farmacêutica são sempre do farmacêutico.'),
   ('Como funciona o lembrete de recompra?','Pelo histórico de compra, o sistema calcula o ciclo do remédio contínuo e dispara o lembrete automático quando está acabando — aumentando recompra sem esforço do balcão.'),
   ('Precisa da API do WhatsApp?','Sim — automação de resposta, lembretes e histórico só funcionam pela API oficial. O WhatsApp comum não permite e ainda arrisca bloqueio com ferramentas piratas.'),
   ('Quanto custa automatizar a farmácia?','Depende do volume e das integrações, mas sai por uma fração do custo de um atendente dedicado — e atende 24h, inclusive no pico do balcão.'),
 ],
 'cta_inline':'Veja funcionando — chama a Mavi.',
},
{
 'slug':'ia-para-transportadoras',
 'tag':'Nichos',
 'title':'IA para transportadoras: status de carga automático no WhatsApp',
 'title_tag':'IA para transportadoras | Mavi',
 'desc':'IA para transportadora no WhatsApp: rastreio de carga, avisos de coleta/entrega, documentos e cotação — sem atendente repetindo "saiu pra entrega" o dia todo.',
 'breadcrumb':'IA para transportadoras',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>O cliente da transportadora quer uma coisa: saber onde tá a carga. E pergunta várias vezes ao dia. <strong>Em muita operação, uma pessoa passa o dia repetindo status — trabalho que a IA elimina.</strong></p>

          <h2>As 4 demandas</h2>
          <ul>
            <li><b>"Onde tá minha carga?"</b> — status de rastreio</li>
            <li><b>"Coletou? Quando entrega?"</b> — previsão</li>
            <li><b>Documentos</b> — nota e comprovante reenviados</li>
            <li><b>Cotação</b> — preço de frete um a um</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Status na hora</b>: cliente manda a nota/carga e recebe a posição atual automático.</li>
            <li><b>Aviso proativo</b>: coletou → saiu → entregou, o cliente é informado antes de perguntar.</li>
            <li><b>Documento na hora</b>: comprovante e nota reenviados sem "deixa eu ver".</li>
            <li><b>Cotação qualificada</b>: origem, destino, tipo — o comercial recebe pronto.</li>
          </ol>
          <p>Cliente informado antes de perguntar = telefone que para de tocar e time focando em exceção, não em repetição.</p>
          <p><a href="../lp/whatsapp/">Veja na sua operação — chama a Mavi.</a></p>''',
 'faq':[
   ('Integra com o sistema de rastreio?','Sim — consulta o TMS/ERP ou a fonte de rastreio e responde o status no WhatsApp. Sem integração, também funciona com status atualizado pela própria operação.'),
   ('O cliente recebe avisos automáticos?','Sim — a cada mudança de status (coletado, em trânsito, saiu pra entrega, entregue) o sistema notifica antes de ele perguntar.'),
   ('Funciona pra transportadora pequena?','Funciona — e é onde mais ajuda: na operação pequena a mesma pessoa atende telefone, WhatsApp e motorista. Automatizar o status libera horas por dia.'),
   ('Responde cotação de frete?','Coleta origem, destino, tipo e peso da carga e entrega a demanda qualificada pro comercial — ou responde direto com tabela parametrizada.'),
 ],
 'cta_inline':'Veja na sua operação — chama a Mavi.',
},
{
 'slug':'ia-para-condominios',
 'tag':'Nichos',
 'title':'IA para condomínios: boleto, reserva e reclamação sem sobrecarregar a portaria',
 'title_tag':'IA para condomínios | Mavi',
 'desc':'IA para condomínio no WhatsApp: segunda via de boleto, reserva de área comum, registro de ocorrência e avisos — sem a portaria virar central de atendimento.',
 'breadcrumb':'IA para condomínios',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>A portaria atende visitante, controla entrega e ainda responde morador sobre boleto, reserva e reclamação. <strong>Síndico e portaria viraram call center sem ser contratados pra isso.</strong> A Mavi assume.</p>

          <h2>O que mais chega</h2>
          <ul>
            <li><b>Segunda via do boleto</b> — o pedido mais repetido</li>
            <li><b>Reserva de área comum</b> — churrasqueira, salão, quadra</li>
            <li><b>Ocorrência</b> — barulho, vaga, manutenção</li>
            <li><b>Avisos</b> — manutenção, assembleia, comunicados</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Boleto na hora</b>: morador pede e recebe a segunda via automático.</li>
            <li><b>Reserva organizada</b>: consulta data e registra, com as regras do espaço.</li>
            <li><b>Ocorrência com protocolo</b>: reclamação registrada e encaminhada — não perdida em conversa.</li>
            <li><b>Aviso em massa</b>: comunicado oficial pra todos os moradores de uma vez.</li>
          </ol>
          <p>O ganho não é só tempo — é <strong>rastreabilidade</strong>: tudo registrado vira histórico e comprovação pra assembleia.</p>
          <p><a href="../lp/whatsapp/">Veja no seu condomínio — chama a Mavi.</a></p>''',
 'faq':[
   ('Consegue mandar a segunda via do boleto?','Sim — identifica o morador e envia a segunda via automaticamente no WhatsApp.'),
   ('Funciona pra reserva de salão/churrasqueira?','Sim — consulta a agenda, informa datas e regras, e registra a reserva na hora.'),
   ('A reclamação fica registrada?','Sim — cada ocorrência vira registro com protocolo, encaminhada ao responsável e com acompanhamento pro morador.'),
   ('Precisa do WhatsApp Business?','Pra automação é preciso a API oficial — o WhatsApp comum não permite essa automação de forma segura.'),
 ],
 'cta_inline':'Veja no seu condomínio — chama a Mavi.',
},
{
 'slug':'ia-para-oticas',
 'tag':'Nichos',
 'title':'IA para óticas: orçamento, chegada dos óculos e retorno anual no automático',
 'title_tag':'IA para óticas | Mavi',
 'desc':'IA para ótica no WhatsApp: orçamento de lente, aviso de "seus óculos chegaram", lembrete de exame anual e agendamento — automatizado.',
 'breadcrumb':'IA para óticas',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Quem compra óculos orça, pensa e volta — e pergunta no WhatsApp. <strong>Quem responde na hora fecha; quem demora perde pro concorrente do mesmo shopping.</strong></p>

          <h2>O que trava o atendimento</h2>
          <ul>
            <li><b>Orçamento</b> — foto da receita + "quanto fica?"</li>
            <li><b>"Meus óculos chegaram?"</b> — status do laboratório</li>
            <li><b>Lembrete</b> — retorno anual que ninguém cobra</li>
            <li><b>Agendamento</b> — ajuste e acompanhamento</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Orçamento assistido</b>: recebe a foto da receita e organiza na hora.</li>
            <li><b>Aviso de chegada</b>: "seus óculos estão prontos" disparado sozinho.</li>
            <li><b>Retorno programado</b>: lembrete de exame anual automático — a receita parada.</li>
            <li><b>Agendamento</b>: ajuste e acompanhamento marcados no chat.</li>
          </ol>
          <p>O ponto alto: <strong>receita recorrente parada</strong> — cliente de óculos precisa de exame e armação novos todo ano, e a maioria das óticas nunca entra em contato.</p>
          <p><a href="../lp/whatsapp/">Veja na sua ótica — chama a Mavi.</a></p>''',
 'faq':[
   ('Orça a lente pela foto da receita?','A IA recebe a foto, extrai os dados e monta o orçamento — ou responde na hora com a tabela parametrizada. Casos especiais seguem pro balconista.'),
   ('Avisa que os óculos chegaram?','Sim — o status do laboratório dispara o aviso automático, sem ligação manual e com registro.'),
   ('Vale pra ótica pequena?','Principalmente — onde o mesmo balconista atende loja e WhatsApp, a IA assume o repetitivo e a recompra anual que nunca acontecia.'),
   ('O lembrete de exame é automático?','Sim — pela data do último exame, o sistema dispara no ciclo certo (ex.: 11 meses) e reengaja o cliente sozinho.'),
 ],
 'cta_inline':'Veja na sua ótica — chama a Mavi.',
},
{
 'slug':'ia-para-escolas-de-idiomas',
 'tag':'Nichos',
 'title':'IA para escolas de idiomas: captação, mensalidade e retenção no automático',
 'title_tag':'IA para escolas de idiomas | Mavi',
 'desc':'IA para escola de idiomas no WhatsApp: captar aluno, cobrar mensalidade, puxar rematrícula e reengajar quem sumiu — sem sobrecarregar a secretaria.',
 'breadcrumb':'IA para escolas de idiomas',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Escola de idiomas vive de retenção — o aluno que rematricula paga o ano. Mas a secretaria passa o dia em atendimento repetitivo, e a rematrícula e o aluno sumido ficam pra depois. <strong>A Mavi assume o repetitivo.</strong></p>

          <h2>O que ocupa a secretaria</h2>
          <ul>
            <li><b>"Quanto custa? Tem turma de noite?"</b> — captação um a um</li>
            <li><b>Mensalidade</b> — cobrança e segunda via manual</li>
            <li><b>Rematrícula</b> — o aluno que não volta por esquecimento</li>
            <li><b>O sumido</b> — abandono silencioso sem reengajamento</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Capta na hora</b>: preço, turmas e agendamento da aula experimental.</li>
            <li><b>Cobra a mensalidade</b>: lembrete, segunda via, follow-up do atrasado.</li>
            <li><b>Puxa a rematrícula</b> no fim do período — antes do aluno esquecer.</li>
            <li><b>Reengaja o sumido</b>: quem faltou recebe mensagem antes de virar evasão.</li>
          </ol>
          <p><strong>Retomar um aluno custa menos que captar um novo</strong> — e é exatamente o que a secretaria não tem tempo de fazer à mão.</p>
          <p><a href="../lp/whatsapp/">Veja na sua escola — chama a Mavi.</a></p>''',
 'faq':[
   ('Capta aluno novo no WhatsApp?','Sim — responde preço e turmas, qualifica e agenda a aula experimental sem o lead esperar.'),
   ('Cobra a mensalidade automaticamente?','Sim — lembrete antes do vencimento, segunda via e follow-up do atrasado.'),
   ('Como funciona a rematrícula?','No fim do período o sistema convida os alunos ativos a rematricular com prazo — reengajando quem não voltaria por esquecimento.'),
   ('E o aluno que está abandonando?','A IA detecta o padrão de faltas e dispara reengajamento — ou alerta a coordenação pra contato humano.'),
 ],
 'cta_inline':'Veja na sua escola — chama a Mavi.',
},
{
 'slug':'ia-para-moveis-planejados',
 'tag':'Nichos',
 'title':'IA para móveis planejados: orçamento por foto que não morre no WhatsApp',
 'title_tag':'IA para móveis planejados | Mavi',
 'desc':'IA para marcenaria no WhatsApp: receber foto e medida, qualificar projeto, dar pré-orçamento e agendar medição — sem o pedido morrer na fila.',
 'breadcrumb':'IA para móveis planejados',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>O pedido de móvel planejado começa no WhatsApp: foto do ambiente + medida + "quanto fica mais ou menos?". <strong>Na maioria das marcenarias esse pedido morre na fila — quem orça é quem projeta e produz.</strong></p>

          <h2>O que trava o funil</h2>
          <ul>
            <li><b>"Quanto fica um assim?"</b> — orçamento esperando dias</li>
            <li><b>Qualificação repetida</b> — metragem, material, prazo</li>
            <li><b>Follow-up parado</b> — o orçamento que ninguém cobrou</li>
            <li><b>Agendar medição</b> — marcado em conversa solta</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Recebe foto e medida</b> e já coleta o que falta — projeto qualificado.</li>
            <li><b>Pré-orçamento na hora</b>: faixa de preço pro cliente saber se cabe.</li>
            <li><b>Follow-up automático</b>: o orçamento enviado não morre por esquecimento.</li>
            <li><b>Agenda a medição</b>: visita marcada e confirmada no chat.</li>
          </ol>
          <p>Ticket alto, ciclo longo, cliente orçando em 3 lugares — <strong>ganha quem responde primeiro com algo concreto.</strong></p>
          <p><a href="../lp/whatsapp/">Veja na sua marcenaria — chama a Mavi.</a></p>''',
 'faq':[
   ('Dá pré-orçamento pela foto?','Sim — recebe foto e medidas, coleta o que falta e responde uma faixa de preço com tabela parametrizada. O fechamento segue pro projetista após a medição.'),
   ('Como o cliente manda a foto?','Pelo próprio WhatsApp — a IA recebe, registra e já pergunta o que falta (medida, material, prazo).'),
   ('O follow-up do orçamento é automático?','Sim — cadência automática (D+1, D+3, D+7) se o cliente não respondeu, sem depender de ninguém lembrar.'),
   ('Agenda a medição?','Sim — oferece as datas e marca a visita técnica confirmada no chat.'),
 ],
 'cta_inline':'Veja na sua marcenaria — chama a Mavi.',
},
{
 'slug':'ia-para-buffets-e-eventos',
 'tag':'Nichos',
 'title':'IA para buffets: data, orçamento e cardápio respondidos antes do concorrente',
 'title_tag':'IA para buffets e eventos | Mavi',
 'desc':'IA para buffet e eventos no WhatsApp: verificar data livre, pré-orçamento por nº de convidados, envio de cardápio e agendamento de visita — na hora.',
 'breadcrumb':'IA para buffets e eventos',
 'readtime':'5 min de leitura',
 'prose':'''
          <p>Quem organiza festa quer 3 respostas rápidas — <strong>tem a data? quanto custa? o que tem no cardápio?</strong> — e pede em 4 buffets ao mesmo tempo. Quem responde primeiro ganha a visita.</p>

          <h2>As perguntas que não esperam</h2>
          <ul>
            <li><b>"Tem a data livre?"</b> — a primeira de todas</li>
            <li><b>"Quanto fica 100 pessoas?"</b> — orçamento esperado na hora</li>
            <li><b>Cardápio e pacotes</b> — pra comparar</li>
            <li><b>Agendar visita</b> — o passo que fecha</li>
          </ul>

          <h2>O que a Mavi resolve</h2>
          <ol>
            <li><b>Responde a data na hora</b>: consulta a agenda e confirma.</li>
            <li><b>Pré-orçamento</b>: convidados + tipo de evento = faixa na hora.</li>
            <li><b>Cardápio enviado</b>: pacotes organizados no chat.</li>
            <li><b>Agenda a visita</b>: marcada ali mesmo.</li>
          </ol>
          <p>A janela é curta — quem pesquisa buffet decide em dias. <strong>Responder na hora com data + preço + convite é a diferença entre fechar e ficar no "vamos pensar".</strong></p>
          <p><a href="../lp/whatsapp/">Veja no seu buffet — chama a Mavi.</a></p>''',
 'faq':[
   ('Responde se a data está livre?','Sim — integrada à agenda, confirma a disponibilidade na hora e oferece datas próximas se estiver ocupada.'),
   ('Dá pré-orçamento automático?','Sim — pelo nº de convidados e tipo de evento, responde a faixa de preço dos pacotes e convida pra visita.'),
   ('Envia o cardápio?','Sim — os pacotes e cardápios chegam organizados na conversa pra o cliente comparar.'),
   ('Agenda a visita ao espaço?','Sim — a visita de fechamento é marcada e confirmada no próprio chat.'),
 ],
 'cta_inline':'Veja no seu buffet — chama a Mavi.',
},
]
