import io,re,os,sys
sys.path.insert(0,r"F:\projetos_novos\sites\algoritmovivo\_dev\build")
import gen_mavix_i18n as G
PUB=r"F:\projetos_novos\sites\mavix\public"; SITE="https://mavix-ai.com.br"
SLUGS=["whatsapp-chatbot","agente-de-ia","crm-embarcado","plataforma-omnichannel",
       "integracao-erp","sistemas-clinicas","telefonia-voip","voicebot"]
LF=os.path.join(PUB,"llms-full.txt"); lf=io.open(LF,encoding="utf-8").read()
# corta tudo desde a primeira secao solucoes i18n
i=lf.find("Source: https://mavix-ai.com.br/en/solucoes/")
j=lf.rfind("\n---\n\n##",0,i)
lf=lf[:j]
def page_text(path):
    h=io.open(path,encoding="utf-8").read()
    art=re.search(r'<article class="servico-prose">(.*?)</article>',h,re.S)
    body=art.group(1) if art else ""
    body=re.sub(r'<aside.*?</aside>','',body,flags=re.S); body=re.sub(r'<[^>]+>','\n',body)
    return "\n".join(l.strip() for l in body.splitlines() if l.strip())
out=[]
for loc in G.LOCALES:
    for slug in SLUGS:
        p=os.path.join(PUB,loc,"solucoes",slug+".html"); h=io.open(p,encoding="utf-8").read()
        title=re.search(r'<title>([^<]*)</title>',h).group(1); h1=re.search(r'<h1>([^<]+)</h1>',h).group(1)
        out.append("---\n\n## %s\nSource: %s/%s/solucoes/%s.html\n\n# %s\n\n%s\n"%(title,SITE,loc,slug,h1,page_text(p)))
lf=lf.rstrip()+"\n\n"+"".join(out)+"\n"
io.open(LF,"w",encoding="utf-8").write(lf); print("ok",len(out))
