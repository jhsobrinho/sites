import io, re, os
SITES = r'F:\projetos_novos\sites'
h2s = {
 'gerador-de-link-whatsapp':'Gere seu link de WhatsApp',
 'gerador-de-qr-code-whatsapp':'Gere seu QR code',
 'gerador-de-mensagem-de-cobranca':'Monte sua mensagem de cobrança',
 'gerador-de-mensagem-de-confirmacao':'Monte sua mensagem de confirmação',
 'mensagens-prontas-whatsapp':'Escolha e copie a mensagem',
 'calculadora-de-inadimplencia':'Calcule sua inadimplência',
}
done = 0
for site in ['algoritmovivo','mavix']:
    for tool, h2 in h2s.items():
        p = SITES + '\\' + site + r'\public\ferramentas\\' + tool + r'\index.html'
        if not os.path.exists(p): print('NAO EXISTE', site, tool); continue
        s = io.open(p, encoding='utf-8').read()
        # insere head com h2 no topo da secao da ferramenta (primeiro <section class="section")
        head = '<div class="section__head">\n          <h2 class="section__title">'+h2+'</h2>\n        </div>\n        '
        s2 = re.sub(r'(<section class="section"[^>]*>\s*<div class="container">\s*)', r'\1'+head, s, count=1)
        if s2 != s:
            io.open(p,'w',encoding='utf-8',newline='').write(s2); done += 1
        else:
            print('PADRAO NAO CASOU', site, tool)
print('ferramentas com 2o h2:', done)
