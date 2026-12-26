import sys; sys.path.insert(0,r"F:\projetos_novos\sites\algoritmovivo\_dev\build")
import gen_mavix_i18n as G
print(G.SLUGS.get("ia-para-clinicas"))
import io,re
h=io.open(r"F:\projetos_novos\sites\mavix\public\fr\solucoes\sistemas-clinicas.html",encoding="utf-8").read()
print(re.findall(r'href="(/fr/blog/[^"]*)"',h))
