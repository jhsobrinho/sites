import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for slug in ['varios-atendentes-whatsapp','disparo-em-massa-whatsapp','chatbot-whatsapp-sem-codigo']:
    h = open(r'F:\projetos_novos\sites\mavix\public\blog\%s.html'%slug,encoding='utf-8').read()
    h2 = re.sub(r'<script[^>]*>.*?</script>','',h,flags=re.S)
    h2 = re.sub(r'<style[^>]*>.*?</style>','',h2,flags=re.S)
    h2 = re.sub(r'<!--.*?-->','',h2,flags=re.S)
    texts = re.findall(r'>([^<>{]+)<', h2)
    seen=[]
    for t in texts:
        t=t.strip()
        if not t or t in '✦★➤': continue
        if re.match(r'^[\d\s.,:;+−%x/]+$',t): continue
        if t not in seen: seen.append(t)
    open(r'F:\projetos_novos\sites\algoritmovivo\_dev\build\_post_%s.txt'%slug,'w',encoding='utf-8').write('\n'.join(seen))
    print(slug, len(seen))
