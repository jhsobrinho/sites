import io, re, os, json

SITES = r'F:\projetos_novos\sites'
report = []

# ============ A) mavix /es/lp/whatsapp/ : ../../ -> ../../../ em assets/links ============
p = SITES + r'\mavix\public\es\lp\whatsapp\index.html'
s = io.open(p, encoding='utf-8').read()
n0 = s.count('../../')
# assets e src
s = s.replace('href="../../assets/', 'href="../../../assets/')
s = s.replace('src="../../', 'src="../../../')
# links de secoes/ferramentas/legais (NÃO tocar ../../index.html -> /es/ home, correto)
for frag in ['../../solucoes/','../../ferramentas/','../../termos-uso.html','../../privacidade.html','../../calculadora.html']:
    s = s.replace('href="'+frag, 'href="../'+frag)
io.open(p,'w',encoding='utf-8',newline='').write(s)
report.append('mavix es-LP: '+str(n0)+' refs ../../ -> corrigidas seletivamente')

# ============ B) mavix i18n posts: slugs PT-BR -> ../../blog/ ============
fixed_b = 0
for loc in ['en','es','it','pt']:
    d = SITES + r'\mavix\public\\' + loc + r'\blog'
    for f in os.listdir(d):
        if not f.endswith('.html') or f == 'index.html': continue
        fp = d + '\\' + f
        s = io.open(fp, encoding='utf-8').read()
        s2 = s.replace('href="chatbot-whatsapp-api-oficial.html"', 'href="../../blog/chatbot-whatsapp-api-oficial.html"')
        s2 = s2.replace('href="varios-atendentes-whatsapp.html"', 'href="../../blog/varios-atendentes-whatsapp.html"')
        if s2 != s:
            io.open(fp,'w',encoding='utf-8',newline='').write(s2); fixed_b += 1
report.append('mavix i18n posts link-fix: '+str(fixed_b)+' arquivos')

# ============ C) golpe posts: quotes nao escapadas em meta description/og:description ============
for site in ['algoritmovivo','mavix']:
    fp = SITES + '\\' + site + r'\public\blog\golpe-atualizacao-falsa-whatsapp.html'
    s = io.open(fp, encoding='utf-8').read()
    s = re.sub(r'<meta name="description" content="[^"]*"[^>]*>',
        '<meta name="description" content="Recebeu &quot;sua vers&atilde;o do WhatsApp n&atilde;o &eacute; compat&iacute;vel, clique pra atualizar&quot;? &Eacute; golpe: o link instala app malicioso que rouba senhas e se manda pros seus contatos. Veja os sinais e o que fazer." />', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*"[^>]*>',
        '<meta property="og:description" content="Recebeu &quot;sua vers&atilde;o do WhatsApp n&atilde;o &eacute; compat&iacute;vel&quot;? &Eacute; golpe — o link instala malware que rouba senhas. Veja os sinais." />', s, count=1)
    io.open(fp,'w',encoding='utf-8',newline='').write(s)
    report.append(site+' golpe: meta quotes escapadas')
