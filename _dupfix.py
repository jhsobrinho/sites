import io, re, os
SITES = r'F:\projetos_novos\sites'

# A) mavix ferramentas: agentes-de-ia -> agente-de-ia
n=0
for tool in ['calculadora-de-inadimplencia','gerador-de-link-whatsapp','gerador-de-mensagem-de-cobranca','gerador-de-mensagem-de-confirmacao','gerador-de-qr-code-whatsapp','mensagens-prontas-whatsapp']:
    p = SITES + r'\mavix\public\ferramentas\\' + tool + r'\index.html'
    s = io.open(p,encoding='utf-8').read()
    s2 = s.replace('solucoes/agentes-de-ia.html','solucoes/agente-de-ia.html')
    if s2!=s: io.open(p,'w',encoding='utf-8',newline='').write(s2); n+=1
print('ferramentas mavix link fix:', n)

def set_title(fp, t):
    s = io.open(fp,encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', '<title>'+t+'</title>', s, count=1, flags=re.S)
    io.open(fp,'w',encoding='utf-8',newline='').write(s)

# B) algo i18n blog index titles localizados
for loc,t in {'en':'Automation Blog | Algoritmo Vivo','es':'Blog de automatización | Algoritmo Vivo','it':'Blog di automazione | Algoritmo Vivo','pt':'Blog de automação | Algoritmo Vivo'}.items():
    set_title(SITES + r'\algoritmovivo\public\\'+loc+r'\blog\index.html', t)
    print('algo',loc,'blog title ok')

# C) LP niche titles unicos nos 2 sites
lp_titles = {'farmacias':'Quantos atendimentos no balcão você perdeu?','imobiliarias':'Quantas visitas você perdeu hoje?','revendas':'Quantas propostas você perdeu hoje?'}
for site,brand in [('algoritmovivo','Algoritmo Vivo'),('mavix','Mavi')]:
    for niche,main in lp_titles.items():
        set_title(SITES + '\\' + site + r'\public\lp\whatsapp\\'+niche+r'\index.html', main+' | '+brand)
        print(site,niche,'title ok')

# D) mavix pt-PT post: title diferente do PT-BR
set_title(SITES + r'\mavix\public\pt\blog\chatbot-whatsapp-sem-codigo.html', 'Chatbot WhatsApp sem programar | Mavi')
print('mavix pt post title ok')

# E) mavix it blog index H1 (era igual ao pt)
p = SITES + r'\mavix\public\it\blog\index.html'
s = io.open(p,encoding='utf-8').read()
s = re.sub(r'<h1>[^<]*</h1>', '<h1>Blog Mavi — intelligenza artificiale e WhatsApp</h1>', s, count=1)
io.open(p,'w',encoding='utf-8',newline='').write(s)
print('mavix it blog H1 ok')
