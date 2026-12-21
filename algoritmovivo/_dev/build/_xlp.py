import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
h = open(r'F:\projetos_novos\sites\mavix\public\lp\whatsapp\index.html',encoding='utf-8').read()
h2 = re.sub(r'<script[^>]*>.*?</script>','',h,flags=re.S)
h2 = re.sub(r'<style[^>]*>.*?</style>','',h2,flags=re.S)
h2 = re.sub(r'<!--.*?-->','',h2,flags=re.S)
seen=[]
for t in re.findall(r'>([^<>{]+)<', h2):
    t=t.strip()
    if not t or t in '✦★➤': continue
    if re.match(r'^[\d\s.,:;+−%x/]+$',t): continue
    if t not in seen: seen.append(t)
open(r'F:\projetos_novos\sites\algoritmovivo\_dev\build\_lp_strings.txt','w',encoding='utf-8').write('\n'.join(seen))
print(len(seen),'lp strings')
