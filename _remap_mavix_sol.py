import io,re,glob,os
base=r"F:\projetos_novos\sites\mavix\public"
n=0; files=0
for loc in ("en","es","it","pt","fr"):
    for f in glob.glob(os.path.join(base,loc,"**","*.html"),recursive=True):
        h=io.open(f,encoding="utf-8").read()
        h2,n2=re.subn(r'href="(?:\.\./)+solucoes/([a-z0-9-]+\.html)"',
                      lambda m:'href="/%s/solucoes/%s"'%(loc,m.group(1)),h)
        if n2:
            io.open(f,"w",encoding="utf-8").write(h2); n+=n2; files+=1
print("links:",n,"files:",files)
