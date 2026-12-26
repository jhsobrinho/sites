import sys,io,os,glob
sys.path.insert(0,r"F:\projetos_novos\sites\algoritmovivo\_dev\build")
from i18n_dict import HOME_T,POST_T
for f in sorted(glob.glob(r"F:\projetos_novos\sites\algoritmovivo\_dev\build\i18n_p_*.py")):
    mod=__import__(os.path.basename(f)[:-3])
    POST_T.update(getattr(mod,"POST_T",{}))
print("POST_T total:",len(POST_T))
# en/blog tem quantos?
en=len(glob.glob(r"F:\projetos_novos\sites\mavix\public\en\blog\*.html"))
print("en/blog files:",en)
linked=set()
for f in glob.glob(r"F:\projetos_novos\sites\mavix\public\solucoes\*.html"):
    h=io.open(f,encoding="utf-8").read()
    linked.update(re.findall(r'\.\./blog/([a-z0-9-]+)\.html',h)) if False else linked.update(__import__("re").findall(r'\.\./blog/([a-z0-9-]+)\.html',h))
print("com i18n:",sorted(linked&set(POST_T)))
print("sem i18n:",sorted(linked-set(POST_T)))
