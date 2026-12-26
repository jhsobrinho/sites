import io,re,glob
bad=[]
for f in glob.glob(r"F:\projetos_novos\sites\mavix\public\*\solucoes\*.html"):
    loc=f.split("solucoes")[0].split("\\")[-2]
    h=io.open(f,encoding="utf-8").read()
    if '../solucoes/' in h or '../../solucoes/' in h: bad.append((f,"solucoes rel"))
    if 'href="../blog/' in h or 'href="../../blog/' in h: bad.append((f,"blog rel"))
    if 'nav__lang' not in h: bad.append((f,"no switcher"))
    for s in re.findall(r'related__link" href="([^"]+)"',h):
        if s.startswith("../"): bad.append((f,"rel->"+s))
    for m in re.finditer(r'>([^<>]{10,})<',h):
        t=m.group(1).strip()
        if loc!="pt" and any(w in t for w in ("você","atendimento no WhatsApp","não ","você ")): bad.append((f,"PT? "+t[:60]))
        if loc=="pt" and any(w in t for w in ("você","celular")): bad.append((f,"BR? "+t[:60]))
print(len(bad))
for b in bad[:40]: print(b)
# sibling links existem?
h=io.open(r"F:\projetos_novos\sites\mavix\public\fr\solucoes\voicebot.html",encoding="utf-8").read()
print("rel:",re.findall(r'related__link" href="([^"]+)"',h))
print("blog:",re.findall(r'href="(/fr/blog/[^"]*)"',h))
