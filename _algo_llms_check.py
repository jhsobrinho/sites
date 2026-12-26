import io,os,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=r"F:\projetos_novos\sites\algoritmovivo\public"; B="https://algoritmovivo.com.br"
def res(u):
    u=u.replace(B,"").split("#")[0].split("?")[0]
    c=os.path.normpath(os.path.join(R,u.lstrip("/")))
    if os.path.isfile(c): return True
    if u.endswith("/") and os.path.isfile(os.path.join(c,"index.html")): return True
    if os.path.isfile(c+".html"): return True
    return False
lt=io.open(R+r"\llms.txt",encoding="utf-8").read()
lf=io.open(R+r"\llms-full.txt",encoding="utf-8").read()
lt_u=set(re.findall(r'https://mavix-ai\.com\.br[^\s)\]]+',lt))
lf_u=set(re.findall(r'Source: (https://mavix-ai\.com\.br[^\s]+)',lf))
print("llms.txt:",len(lt_u),"mortos:",[u for u in lt_u if not res(u)])
print("llms-full:",len(lf_u),"mortos:",[u for u in lf_u if not res(u)])

