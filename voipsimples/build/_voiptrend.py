# -*- coding: utf-8 -*-
# Posts de tendencia do VoipSimples — publicados SEMPRE (fora do gate publish_count.txt).
# Cada post aqui foi escrito no dia da tendencia, capturando o pico + relevante depois.
# Regra: a tendencia precisa cruzar o nicho (SaaS/atendimento/WhatsApp/compliance digital).

TREND_POSTS = [
{
 'slug':'eca-digital-play-store',
 'cat':'Tendência',
 'title':'Play Store vai enviar a faixa etária dos usuários aos apps em janeiro: a primeira aplicação do ECA Digital',
 'title_tag':'ECA Digital: Play Store muda em janeiro | VoipSimples Blog',
 'desc':'Play Store vai informar a faixa etária dos usuários aos apps em janeiro — primeira aplicação do ECA Digital. O que muda pra quem tem app.',
 'breadcrumb':'ECA Digital × Play Store',
 'readtime':'6 min de leitura',
 'prose':'''
        <p>Em dezembro o Google anunciou que, a partir de janeiro de 2027, <a href="https://mobilebit.com.br/apps/2026/12/17/google-play-store-envio-idade/" rel="noopener">a Play Store vai compartilhar a faixa etária dos usuários com os aplicativos</a> — atendendo ao ECA Digital, a "Lei Felca" brasileira que impõe restrição de conteúdo por idade. É a primeira aplicação em larga escala da lei, e ela muda o jogo pra qualquer empresa que tenha um app.</p>

        <h2>O que vai acontecer na prática</h2>
        <ul>
          <li><b>4 faixas, sem data de nascimento</b>: o app recebe só a faixa — menor de 13, 13-15, 16-17 ou 18+. Nome, e-mail e data exata não são enviados</li>
          <li><b>Não dá pra desligar</b>: como atende lei (Brasil e Califórnia), o envio não é opcional — nem pro usuário, nem pro app</li>
          <li><b>Faixa dinâmica</b>: calculada pela atividade da conta Google; quem faz aniversário muda de faixa com um pequeno atraso de propósito</li>
          <li><b>Configurações globais pro usuário</b>: a pessoa pode exigir que o app pergunte antes de receber a faixa</li>
        </ul>
        <p>No mesmo mês, o Google também tornou a <strong>biometria o método padrão</strong> pra autorizar compras na Play Store — rosto ou digital em vez de senha.</p>

        <h2>O que muda pra quem TEM app</h2>
        <p>Se sua empresa distribui app na Play Store, o ECA Digital deixa de ser abstrato: <strong>o app vai passar a saber a faixa etária de cada usuário — e com isso passa a ter deveres</strong>. Conteúdo, anúncios, funcionalidades e coleta de dados precisam respeitar a faixa recebida. É o mesmo padrão do que já cobrimos em <a href="/artigos/lgpd-pequenas-empresas.html">LGPD pra pequenas empresas</a>: dado recebido é responsabilidade assumida. O que fazer já:</p>
        <ul>
          <li>Revise como seu app trata menores hoje — anúncios, chat, conteúdo adulto, coleta de dados</li>
          <li>Converse com o desenvolvedor sobre receber e tratar o novo campo de faixa etária</li>
          <li>Documente o tratamento — o ECA Digital opera no mesmo terreno da LGPD (e da ANPD)</li>
        </ul>

        <h2>E pra quem NÃO tem app?</h2>
        <p>Mesmo assim vale acompanhar: o ECA Digital é a prova de que a compliance digital brasileira está saindo do papel. A mesma lógica — idade mínima, consentimento parental, responsabilidade da plataforma — tende a bater em e-commerce, rede social e serviço online. A empresa que já trata LGPD direito está a meio caminho; a que ignora acumula risco que uma hora cobra.</p>''',
 'faq':[
   ('O que a Play Store vai mudar em janeiro?','Passa a compartilhar a faixa etária do usuário (menor de 13, 13-15, 16-17, 18+) com os apps — sem revelar data de nascimento ou outros dados. A mudança atende ao ECA Digital brasileiro e a leis equivalentes, e não pode ser desligada.'),
   ('O que é o ECA Digital (Lei Felca)?','A lei brasileira que impõe proteção digital a crianças e adolescentes: restrição de conteúdo por idade, deveres das plataformas e consentimento parental. A exigência de faixa etária na Play Store é sua primeira aplicação em larga escala.'),
   ('Meu app é afetado? O que preciso fazer?','Se seu app está na Play Store, ele passará a receber a faixa etária dos usuários — e passa a ter o dever de tratar conteúdo, anúncios e dados conforme a idade. Revise o tratamento de menores, alinhe com o desenvolvedor e documente (terreno da LGPD).'),
   ('O usuário pode impedir o envio da faixa etária?','O envio em si não pode ser desligado (é exigência legal), mas o usuário tem configurações globais pra exigir que o app pergunte antes de receber a faixa.'),
 ],
 'related':['lgpd-pequenas-empresas','seguranca-conta-whatsapp','quando-saas-nao-resolve'],
},
{
 'slug':'reforma-tributaria-servicos',
 'cat':'Tendência',
 'title':'Reforma tributária adiada pra março: o que muda pra clínicas, salões e empresas de serviço',
 'title_tag':'Reforma tributária × empresas de serviço | VoipSimples Blog',
 'desc':'IBS e CBS só começam em 1º de março de 2027. O que muda pra clínicas, salões e empresas de serviço — alíquotas, redutores e como precificar.',
 'breadcrumb':'Reforma tributária × serviços',
 'readtime':'7 min de leitura',
 'prose':'''
        <p>A "reforma tributária" disparou nas buscas por um motivo concreto: na véspera de Natal, a Receita Federal e o Comitê Gestor do IBS <a href="https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs" rel="noopener">confirmaram em comunicado conjunto</a> que a cobrança dos novos impostos começa em <strong>1º de março de 2027</strong> — e não mais em janeiro. O acordo foi homologado pelo STF e definido como "início definitivo e improrrogável".</p>

        <h2>O que acontece em janeiro então</h2>
        <p>Janeiro e fevereiro viram <strong>fase de teste</strong>: as notas fiscais passam a destacar as alíquotas de referência — 10,4% de CBS e 0,1% de IBS (estadual+municipal) — mas <strong>sem cobrança</strong>: os valores não entram no total da nota e não podem ser repassados ao cliente. PIS, Cofins, IPI e IOF-Seguros continuam valendo normalmente até 28 de fevereiro. Detalhe útil: créditos de PIS/Cofins apurados em jan-fev poderão abater da CBS devida a partir de março.</p>

        <h2>O que a reforma muda (versão de 30 segundos)</h2>
        <p>Cinco impostos sobre consumo — PIS, Cofins, ICMS, ISS e IPI — viram dois: <strong>CBS</strong> (federal) e <strong>IBS</strong> (estadual+municipal). A alíquota combinada estimada gira em torno de <strong>26,5%-28%</strong>. Em troca: crédito amplo — quase tudo que a empresa compra vira abatimento do imposto — e cobrança no destino (onde o cliente está), não na origem.</p>

        <h2>E pra quem vive de serviço — atendimento, agenda, consulta?</h2>
        <p>É exatamente o setor que mais precisa refazer a conta, porque serviço é o mais "artesanal" fiscalmente:</p>
        <ul>
          <li><b>Hoje</b>: serviço paga ISS (2-5% conforme o município) + PIS/Cofins (3,65% cumulativo ou 9,25% não-cumulativo). Carga efetiva bem abaixo da referência de ~26,5%</li>
          <li><b>O risco</b>: o custo de uma empresa de serviço é concentrado em <strong>gente</strong> — recepcionista, atendente, profissional que executa. E folha não gera crédito. Pouco insumo pra abater = alíquota alta dói mais</li>
          <li><b>Os alívios</b>: a lei complementar criou redutores pra setores específicos — <strong>saúde e educação têm redução de 60%</strong> sobre a alíquota de referência (clínicas entram aqui), e atividades profissionais regulamentadas têm redução de 30%. A depender do CNAE, a conta muda bastante</li>
          <li><b>O Simples continua</b>: empresa do Simples Nacional pode permanecer nele (pagando por anexo, como hoje) ou optar pela apuração normal de IBS/CBS — vale o que for mais barato. Pra maioria dos pequenos prestadores, o Simples tende a continuar vencendo</li>
          <li><b>O ganho escondido</b>: tudo que hoje não gera crédito de ISS — material, aluguel, energia, sistemas contratados, o próprio software de agendamento e atendimento — passa a gerar. Pra quem sai do Simples, a carga efetiva fica bem abaixo dos 26,5%</li>
        </ul>

        <h2>Quanto cobrar: a pegadinha do "por dentro"</h2>
        <p>IBS e CBS são calculados <strong>por dentro</strong> — o imposto entra na própria base de cálculo, como o ICMS hoje. Na prática: se a consulta/pacote precisa render R$ 100 livres, o preço de tabela não é 100 + 26,5%, é ~100 ÷ (1 − 0,265) ≈ <strong>R$ 136</strong>. Precificar "somando a alíquota em cima" deixa ~7% da receita na mesa — erro caro pra quem vive de margem fina.</p>

        <h2>O que fazer agora</h2>
        <ul>
          <li>Janeiro-fevereiro: configure o emissor de nota pras alíquotas de teste — erro nesse período não gera punição</li>
          <li>Refaça a simulação de regime com o contador (Simples vs. presumido vs. real) — o crédito amplo muda a resposta</li>
          <li>Verifique se sua atividade tem redutor (saúde, educação, profissão regulamentada)</li>
          <li>Mapeie insumos creditáveis — inclusive os sistemas que você já paga (agendamento, atendimento, contabilidade)</li>
        </ul>
        <p>O adiamento é respiro de 2 meses, não cancelamento. Quem já adaptou o sistema fiscal ganha vantagem; quem ainda não começou, o prazo real é março.</p>''',
 'faq':[
   ('A reforma tributária foi adiada?','Sim — Receita Federal e CGIBS confirmaram em 23/12/2026: a cobrança de IBS, CBS e Imposto Seletivo começa em 1º de março de 2027 (antes era janeiro), definida como "definitiva e improrrogável". Janeiro e fevereiro viram fase de teste nas notas fiscais, sem cobrança.'),
   ('Quanto uma empresa de serviços vai pagar com a reforma?','A alíquota de referência combinada estimada é ~26,5-28%, com crédito amplo sobre insumos. Serviço sofre porque o maior custo é folha (sem crédito) — mas há redutores (saúde/educação -60%, profissões regulamentadas -30%) e o Simples Nacional continua como opção.'),
   ('Clínica e consultório têm alíquota menor?','Sim — serviços de saúde e educação têm redução de 60% sobre a alíquota de referência do IBS/CBS, e atividades profissionais regulamentadas têm redução de 30%. Confirme com o contador se seu CNAE se enquadra.'),
   ('Como precificar com o novo imposto?','IBS/CBS são calculados "por dentro" (o imposto entra na própria base). Pra manter R$ 100 de margem com ~26,5% de carga, o preço é ~R$ 136, não R$ 126,50. Somar a alíquota por fora deixa receita na mesa.'),
   ('O que devo fazer antes de março de 2027?','Configurar a nota fiscal com as alíquotas de teste (10,4% CBS + 0,1% IBS, sem cobrança), simular com o contador o regime mais barato (Simples segue existindo), verificar redutores do seu CNAE e mapear insumos que viram crédito — incluindo seus sistemas contratados.'),
 ],
 'related':['eca-digital-play-store','lgpd-pequenas-empresas','agendamento-online'],
},
]
