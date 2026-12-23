import io, re, json

def patch_head(s, slug, domain, sitename, title, desc, og_title, date, crumb):
    s = re.sub(r'<title>.*?</title>', '<title>'+title+'</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*"', '<meta name="description" content="'+desc+'"', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*"', '<link rel="canonical" href="https://'+domain+'/blog/'+slug+'.html"', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*"[^/]*/>', '<meta property="og:title" content="'+og_title+'" />', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*"', '<meta property="og:description" content="'+desc+'"', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*"', '<meta property="og:url" content="https://'+domain+'/blog/'+slug+'.html"', s, count=1)
    s = re.sub(r'<meta property="og:image" content="[^"]*"', '<meta property="og:image" content="https://'+domain+'/assets/img/og-image.png"', s, count=1)
    graph = {"@context":"https://schema.org","@graph":[
        {"@type":"BlogPosting","@id":"https://"+domain+"/blog/"+slug+".html#article","headline":og_title,"description":desc,"datePublished":date,"dateModified":date,"inLanguage":"pt-BR","author":{"@id":"https://"+domain+"/#organization"},"publisher":{"@id":"https://"+domain+"/#organization"},"mainEntityOfPage":"https://"+domain+"/blog/"+slug+".html","image":"https://"+domain+"/assets/img/og-image.png"},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"In\u00edcio","item":"https://"+domain+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":"https://"+domain+"/blog/"},{"@type":"ListItem","position":3,"name":crumb,"item":"https://"+domain+"/blog/"+slug+".html"}]}
    ]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n'+json.dumps(graph, ensure_ascii=False, indent=2)+'\n</script>', s, count=1, flags=re.S)
    return s

def patch_headblock(s, h1, crumb, date_txt, mins):
    s = re.sub(r'<span class="current">[^<]*</span>', '<span class="current">'+crumb+'</span>', s, count=1)
    s = re.sub(r'<h1>[^<]*</h1>', '<h1>'+h1+'</h1>', s, count=1)
    s = re.sub(r'(<div class="article-meta">\s*<span>)[^<]*(</span>\s*<span>)[^<]*(</span>)', r'\g<1>'+date_txt+r'\g<2>'+mins+r' min de leitura\g<3>', s, count=1)
    return s

TPL_ALGO = r'F:\projetos_novos\sites\algoritmovivo\public\blog\ia-para-autopecas.html'
TPL_MAVIX = r'F:\projetos_novos\sites\mavix\public\blog\alternativa-ao-megazap.html'
ta = io.open(TPL_ALGO, encoding='utf-8').read()
tm = io.open(TPL_MAVIX, encoding='utf-8').read()

def algo(slug,title,desc,og,h1,crumb,mins,body,cta_p,cta_btn,cta_href,related):
    s = patch_head(ta, slug, 'algoritmovivo.com.br','Algoritmo Vivo', title, desc, og, '2026-12-23', crumb)
    s = patch_headblock(s, h1, crumb, '23 de dezembro de 2026', mins)
    s = re.sub(r'<article class="container article-body">.*?</article>',
        '<article class="container article-body">\n'+body+'\n\n      <div style="margin-top:36px; padding:18px 20px; border-left:3px solid var(--teal); background:var(--paper-soft); border-radius:12px;">\n        <p style="margin:0; font-size:14px; color:var(--muted);"><b style="color:var(--ink)">Sobre a Algoritmo Vivo</b> \u2014 empresa especializada em automa\u00e7\u00f5es com IA e sistemas omnichannel, criadora do sistema Mavix. De S\u00e3o Lu\u00eds - MA, do Brasil para o mundo. Pare de perder clientes.</p>\n      </div>\n    </article>', s, count=1, flags=re.S)
    s = re.sub(r'<div class="servico-cta">.*?</div>', '<div class="servico-cta">\n          <p>'+cta_p+'</p>\n          <a href="'+cta_href+'" class="btn btn--primary btn--lg">'+cta_btn+'</a>\n        </div>', s, count=1, flags=re.S)
    s = re.sub(r'<div class="related">.*?</div>', '<div class="related">\n'+related+'\n        </div>', s, count=1, flags=re.S)
    io.open(r'F:\projetos_novos\sites\algoritmovivo\public\blog\\'+slug+'.html','w',encoding='utf-8',newline='').write(s)
    print('algo', slug)

def mavix(slug,title,desc,og,h1,crumb,mins,body):
    s = patch_head(tm, slug, 'mavix-ai.com.br','Mavi', title, desc, og, '2026-12-23', crumb)
    s = patch_headblock(s, h1, crumb, '23 de dezembro de 2026', mins)
    s = re.sub(r'<div class="servico-prose">.*?</div>', '<div class="servico-prose">\n'+body+'\n          </div>', s, count=1, flags=re.S)
    io.open(r'F:\projetos_novos\sites\mavix\public\blog\\'+slug+'.html','w',encoding='utf-8',newline='').write(s)
    print('mavix', slug)

body_a = '''
      <p>Você abre uma conversa no WhatsApp e encontra um card branco, com cara de aviso oficial: <em>"Você recebeu uma mensagem, mas sua versão do WhatsApp não é compatível. Atualizar o WhatsApp."</em> Aperta o link — e aí é tarde: em vez de baixar uma atualização, você instalou um <strong>aplicativo malicioso</strong> que lê suas mensagens, rouba senhas e ainda se autopropaga pra sua lista de contatos.</p>

      <h2>Como o golpe funciona</h2>
      <p>O criminoso envia uma mensagem que imita a interface do próprio WhatsApp — mesmo fundo, mesmo estilo, ícone de imagem quebrada. Quem recebe acha que é o aplicativo pedindo a atualização. O botão "Atualizar" não vai pra Play Store: vai pra uma <strong>página clonada ou download direto de APK</strong> hospedado num domínio falso.</p>
      <p>Uma vez instalado, o app pede permissões amplas (acessibilidade, leitura de notificações, SMS). Com isso ele:</p>
      <ul>
        <li>lê seus códigos de confirmação por SMS — inclusive o do próprio WhatsApp</li>
        <li>rouba senhas digitadas em apps de banco</li>
        <li>envia a mesma mensagem falsa pra todos os seus contatos, usando o seu número</li>
        <li>em algumas variações, instala spyware que acompanha tela, câmera e teclado</li>
      </ul>

      <h2>5 sinais de que é golpe</h2>
      <ul>
        <li><b>WhatsApp nunca pede atualização dentro da conversa.</b> Atualização é só na Play Store ou App Store — ponto final.</li>
        <li><b>O aviso chega como "mensagem"</b> de um contato ou número desconhecido, não como notificação do sistema.</li>
        <li><b>O link não leva a google.com ou apple.com</b> — antes de clicar, segure o link e veja o endereço. Qualquer outro domínio é falso.</li>
        <li><b>Pede instalação de APK fora da loja.</b> Android pedindo "permitir fontes desconhecidas" pra atualizar o WhatsApp = golpe 100%.</li>
        <li><b>Urgência fabricada:</b> "você recebeu uma mensagem que não pode ler" — pressa é a ferramenta do golpista.</li>
      </ul>

      <h2>Cliquei. E agora?</h2>
      <ol>
        <li><b>Desinstale o app instalado</b> (normalmente aparece como "WhatsApp" ou "Atualização"). Se não desinstala, entre em modo segurança e remova.</li>
        <li><b>Rode um antivírus confiável</b> — Play Protect (Configurações → Segurança → Google Play Protect) já detecta muita coisa.</li>
        <li><b>Troque as senhas críticas</b> de outro aparelho: banco, e-mail, redes sociais.</li>
        <li><b>Revise o WhatsApp Web/Desktop</b> em Aparelhos conectados — desconecte tudo o que não reconhecer.</li>
        <li><b>Avise seus contatos</b> que sua conta pode ter disparado a mensagem falsa — quebra a cadeia de propagação.</li>
        <li><b>Ative a verificação em 2 etapas</b> (WhatsApp → Configurações → Conta → Verificação em duas etapas) se ainda não tiver.</li>
      </ol>

      <h2>Por que empresas precisam ligar pra isso</h2>
      <p>Se a sua operação usa WhatsApp pessoal pra atender clientes, um funcionário clicando nesse golpe entrega <strong>o canal inteiro</strong>: histórico de clientes, conversas de orçamento, dados de contato. É outro motivo pra rodar o atendimento na <strong>API oficial</strong> — não existe "mensagem de atualização" num app que nem é o app do consumidor, e a conta não depende do celular de uma pessoa.</p>
'''
algo('golpe-atualizacao-falsa-whatsapp',
     'Golpe no WhatsApp: a falsa mensagem "atualize o app" que infecta o celular — Blog Algoritmo Vivo',
     'Recebeu "sua versão do WhatsApp não é compatível, clique pra atualizar"? É golpe: o link instala app malicioso que rouba senhas e se manda pros seus contatos. Veja os sinais e o que fazer.',
     'Golpe no WhatsApp: o falso "atualize o app" que infecta o celular',
     'Golpe no WhatsApp: o falso "atualize o app" que infecta o celular',
     'Golpe do WhatsApp falso', '5', body_a,
     'Seu atendimento <b>blindado na API oficial</b>.',
     'Ver como funciona', '../lp/whatsapp/',
     '''<a class="related__link" href="disparo-em-massa-whatsapp.html"><b>Disparo em massa</b><small>Sem risco de banimento</small></a>
          <a class="related__link" href="chatbot-whatsapp-api-oficial.html"><b>API oficial</b><small>Conta empresarial segura</small></a>
          <a class="related__link" href="../solucoes/whatsapp-chatbot.html"><b>WhatsApp oficial</b><small>Canal do cliente</small></a>''')

body_m = '''
          <p>Chega na conversa um card com cara de sistema: <em>"Você recebeu uma mensagem, mas sua versão do WhatsApp não é compatível. Atualizar o WhatsApp."</em> Parece aviso do próprio app — mas é golpe. Clicar baixa um app malicioso que rouba senhas, lê SMS e se espalha pelos seus contatos.</p>
          <h2>O truque visual</h2>
          <p>A mensagem copia o layout do WhatsApp: fundo bege, ícone de imagem quebrada, link azul. O detalhe que entrega: <strong>o WhatsApp de verdade nunca pede atualização dentro de uma conversa</strong>. Atualização existe só na Play Store ou App Store — qualquer "atualizar" dentro do chat é falso, sem exceção.</p>
          <h2>O que o clique instala</h2>
          <ul>
            <li><strong>APK malicioso</strong> que se passa por "WhatsApp atualizado"</li>
            <li>Pede permissões de acessibilidade e leitura de notificações</li>
            <li>Captura seus códigos de verificação por SMS — inclusive pra clonar seu WhatsApp</li>
            <li>Rouba senhas digitadas em apps de banco</li>
            <li>Reenvia o mesmo golpe pra toda a sua lista de contatos, com sua cara</li>
          </ul>
          <h2>Checklist pra não cair</h2>
          <ul>
            <li>"Atualização" dentro de conversa → golpe, sempre</li>
            <li>Link que não termina em google.com ou apple.com → falso</li>
            <li>Pedido pra instalar APK fora da loja → golpe confirmado</li>
            <li>Pressa e mistério ("mensagem que você não pode ler") → técnica do golpista</li>
          </ul>
          <h2>Se já clicou</h2>
          <p>Desinstale o app suspeito, rode o Play Protect, troque senhas de banco e e-mail <strong>por outro aparelho</strong>, desconecte sessões estranhas em "Aparelhos conectados" no WhatsApp e avise seus contatos. Depois, ative a verificação em 2 etapas.</p>
          <h2>O recado pra empresas</h2>
          <p>Atendimento em WhatsApp pessoal tem esse risco: um clique do funcionário e o canal inteiro — clientes, orçamentos, histórico — vai junto. Na API oficial da Meta (onde a Mavi roda) não existe "mensagem de atualização" porque o atendimento não mora num app de celular. <a href="../lp/whatsapp/">Quer migrar a operação?</a></p>
'''
mavix('golpe-atualizacao-falsa-whatsapp',
     'Golpe no WhatsApp: a falsa mensagem "atualize o app" que infecta o celular — Blog Mavi',
     'A mensagem "sua versão do WhatsApp não é compatível" é golpe: o link instala malware que rouba senhas e se propaga. Veja como identificar e o que fazer se clicou.',
     'Golpe no WhatsApp: o falso "atualize o app" que infecta o celular',
     'Golpe no WhatsApp: o falso "atualize o app" que infecta o celular',
     'Golpe do WhatsApp falso', '4', body_m)
