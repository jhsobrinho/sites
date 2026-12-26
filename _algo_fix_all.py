# -*- coding: utf-8 -*-
import io,os,re,sys,glob
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\algoritmovivo\public"

# 1) ferramentas: ../../../ -> ../../
n=0
for p in glob.glob(R+r"\ferramentas\*\index.html"):
    h=io.open(p,encoding="utf-8").read()
    h2=h.replace("../../../","../../")
    if h2!=h: io.open(p,"w",encoding="utf-8",newline="\n").write(h2); n+=1
print("ferramentas corrigidas:",n)

# 2) titles pt/blog >60
T={
 r"\pt\blog\automacao-para-contabilidade.html":("Automatização para empresas de contabilidade | Algoritmo Vivo","Automatização para contabilidade | Algoritmo Vivo"),
 r"\pt\blog\contratar-automacao-sem-cair-em-furada.html":("Como contratar automatização de apoio ao cliente | Algoritmo Vivo","Automatização: como contratar sem furada | Algoritmo Vivo"),
 r"\pt\blog\ia-reducao-custos-funcionarios.html":("Como a IA reduz o custo com apoio ao cliente | Algoritmo Vivo","IA reduz custos do apoio ao cliente | Algoritmo Vivo"),
}
for rel,(old,new) in T.items():
    p=R+rel; h=io.open(p,encoding="utf-8").read()
    assert "<title>"+old+"</title>" in h, rel
    h=h.replace("<title>"+old+"</title>","<title>"+new+"</title>")
    h=h.replace('og:title" content="'+old+'"','og:title" content="'+new+'"')
    h=h.replace('twitter:title" content="'+old+'"','twitter:title" content="'+new+'"')
    io.open(p,"w",encoding="utf-8",newline="\n").write(h); print(rel,"->",len(new),"chars")
