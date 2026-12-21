import re, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
def urls(p):
    return set(re.findall(r'<loc>([^<]+)</loc>', open(p,encoding='utf-8').read()))
algo = urls(r'F:\projetos_novos\sites\algoritmovivo\public\sitemap.xml')
mavix = urls(r'F:\projetos_novos\sites\mavix\public\sitemap.xml')
# normaliza pra comparar paths
ap = {u.replace('https://algoritmovivo.com.br','') for u in algo}
mp = {u.replace('https://mavix-ai.com.br','') for u in mavix}
diff = sorted(ap - mp)
for d in diff: print(d)
print('total diff:', len(diff))
