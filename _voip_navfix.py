import io,re
for loc,word in [("en","Articles"),("es","Artículos")]:
    p=r"F:\projetos_novos\sites\voipsimples\public\%s\artigos\index.html"%loc
    h=io.open(p,encoding="utf-8").read()
    h=re.sub(r'<a href="/%s/">%s</a>'%(loc,word),'<a href="/%s/artigos/">%s</a>'%(loc,word),h,count=1)
    io.open(p,"w",encoding="utf-8",newline="\n").write(h)
    print(loc,"ok")
