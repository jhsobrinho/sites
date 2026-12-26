# -*- coding: utf-8 -*-
import io,os,re,sys,glob
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\mavix\public"

# 1) ferramentas: ../../../ -> ../../ (1 nivel a mais)
n=0
for p in glob.glob(R+r"\ferramentas\*\index.html"):
    h=io.open(p,encoding="utf-8").read()
    h2=h.replace("../../../","../../")
    if h2!=h: io.open(p,"w",encoding="utf-8",newline="\n").write(h2); n+=1
print("ferramentas corrigidas:",n)

# 2) /pt/blog/ title 62 -> <=60
p=R+r"\pt\blog\index.html"; h=io.open(p,encoding="utf-8").read()
h=h.replace("<title>Blog — Mavi: apoio ao cliente com IA, WhatsApp e automatização</title>",
            "<title>Blog — Mavi: apoio ao cliente com IA e WhatsApp</title>")
io.open(p,"w",encoding="utf-8",newline="\n").write(h); print("pt blog title ok")

# 3) /pt/solucoes/agente-de-ia.html desc 158 -> <=155
p=R+r"\pt\solucoes\agente-de-ia.html"; h=io.open(p,encoding="utf-8").read()
old="Agente de IA e chatbot com inteligência artificial da Mavi: automatize o apoio ao cliente, responda em segundos e transfira para humanos com todo o histórico."
new="Agente de IA e chatbot da Mavi: automatize o apoio ao cliente, responda em segundos e transfira para humanos com todo o histórico."
h=h.replace('content="'+old+'"','content="'+new+'"')
h=h.replace('"description": "'+old+'"','"description": "'+new+'"')
io.open(p,"w",encoding="utf-8",newline="\n").write(h); print("pt solucoes desc ok:",len(new))
