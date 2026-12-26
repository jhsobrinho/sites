import io,re,glob,os
pairs=set()
for f in sorted(glob.glob(r"F:\projetos_novos\sites\mavix\public\solucoes\*.html")):
    h=io.open(f,encoding="utf-8").read()
    for m in re.finditer(r'related__link" href="([^"]+)"><b>([^<]+)</b><small>([^<]+)</small>',h):
        pairs.add(m.groups())
for p in sorted(pairs,key=lambda x:x[0]): print(p)
