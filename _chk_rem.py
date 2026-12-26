import io,re,glob,os
base=r"F:\projetos_novos\sites\mavix\public"
left=0
for loc in ("en","es","it","pt","fr"):
    for f in glob.glob(os.path.join(base,loc,"**","*.html"),recursive=True):
        h=io.open(f,encoding="utf-8").read()
        n=len(re.findall(r'href="(?:\.\./)+solucoes/',h))+len(re.findall(r'href="/solucoes/',h.replace('mavix-ai.com.br/solucoes','XX')))
        # /solucoes/ absoluto so e valido nas flags/hreflang; checa ../ rel
        n=len(re.findall(r'href="(?:\.\./)+solucoes/',h))
        if n: left+=1; print(loc,f,n)
print("leftover rel:",left)
# links /solucoes/ absolutos fora de flags?
for loc in ("en",):
    f=os.path.join(base,loc,"index.html"); h=io.open(f,encoding="utf-8").read()
    print([m for m in re.findall(r'href="([^"]*solucoes[^"]*)"',h)][:8])
