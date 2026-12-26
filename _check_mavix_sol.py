import io,re,glob,os
os.chdir(r"F:\projetos_novos\sites\mavix\public")
# links solucoes na home es
h=io.open('es/index.html',encoding='utf-8').read()
print("es/index:", sorted(set(re.findall(r'href="[^"]*solucoes[^"]*"',h)))[:10])
tot={}; links={}
for f in glob.glob('*/*.html')+glob.glob('*/*/*.html'):
    loc=f.split(os.sep)[0]
    if loc not in ('en','es','it','pt','fr'): continue
    c=io.open(f,encoding='utf-8').read()
    for m in re.findall(r'href="[^"]*solucoes/([a-z-]+\.html)"',c):
        tot[loc]=tot.get(loc,0)+1
        links.setdefault(loc,set()).add(m)
for loc in sorted(tot):
    print(loc, tot[loc], "files? ->", len(links[loc]),"slugs:",sorted(links[loc]))
