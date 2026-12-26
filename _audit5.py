import io
f=r"F:\projetos_novos\sites\mavix\public\llms-full.txt"
lf=io.open(f,encoding="utf-8").read()
lf2=lf.replace("Aceitar---\n","Aceitar\n\n---\n")
io.open(f,"w",encoding="utf-8").write(lf2)
import re
print("separadores:",len(re.findall(r'^---$',lf2,re.M)),"sources:",len(re.findall(r'^Source:',lf2,re.M)))
