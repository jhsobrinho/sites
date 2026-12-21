import re, io, sys, html
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
h = open(r'F:\projetos_novos\sites\mavix\public\index.html',encoding='utf-8').read()
h2 = re.sub(r'<script[^>]*>.*?</script>','',h,flags=re.S)
h2 = re.sub(r'<style[^>]*>.*?</style>','',h2,flags=re.S)
h2 = re.sub(r'<!--.*?-->','',h2,flags=re.S)
texts = re.findall(r'>([^<>{]+)<', h2)
seen=[]
for t in texts:
    t=t.strip()
    if not t or t in '✦★➤': continue
    if t.startswith('/*') or re.match(r'^[\d\s.,:;+−%x/]+$',t): continue
    if t not in seen: seen.append(t)
open(r'F:\projetos_novos\sites\algoritmovivo\_dev\build\_home_strings.txt','w',encoding='utf-8').write('\n'.join(seen))
print(len(seen),'strings unicas')
