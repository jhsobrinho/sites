import io,re
lf=io.open(r"F:\projetos_novos\sites\mavix\public\llms-full.txt",encoding="utf-8").read()
# fontes sem "---" antes
parts=re.split(r'^---\s*$',lf,flags=re.M)
print("partes:",len(parts))
for i,p in enumerate(parts):
    srcs=re.findall(r'^Source: (\S+)',p,re.M)
    if len(srcs)>1: print("parte",i,"tem",len(srcs),"sources:",srcs)
    if srcs and i==0: print("parte 0 (sem ---):",srcs)
