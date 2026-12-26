# -*- coding: utf-8 -*-
import io,re,os,sys
sys.path.insert(0,r"F:\projetos_novos\sites\algoritmovivo\_dev\build")
import gen_mavix_i18n as G
from mavix_i18n_p_solucoes import S_META
PUB=r"F:\projetos_novos\sites\mavix\public"; SITE="https://mavix-ai.com.br"
SLUGS=["whatsapp-chatbot","agente-de-ia","crm-embarcado","plataforma-omnichannel",
       "integracao-erp","sistemas-clinicas","telefonia-voip","voicebot"]
LOCS=list(G.LOCALES)
LT=os.path.join(PUB,"llms.txt"); t=io.open(LT,encoding="utf-8").read()
SEC_LABEL={"en":"Solutions","es":"Soluciones","it":"Soluzioni","pt":"Soluções","fr":"Solutions"}
sec_names={"en":"English — en/","es":"Español — es/","it":"Italiano — it/","pt":"Português (Portugal) — pt/","fr":"Français — fr/"}
for loc in LOCS:
    if '/%s/solucoes/whatsapp-chatbot.html'%(loc) in t:
        print(loc,"ja"); continue
    label=SEC_LABEL[loc]
    bullets="".join('  - [%s](%s/%s/solucoes/%s.html): %s\n'%(S_META[s]["name"][loc],SITE,loc,s,S_META[s]["ogdesc"][loc]) for s in SLUGS)
    block='- **%s**:\n%s'%(label,bullets)
    si=t.index('### '+sec_names[loc])
    nxt=t.find('### ',si+5); nxt2=t.find('\n## ',si+5)
    end=min(x for x in (nxt,nxt2) if x>0)
    t=t[:end]+block+t[end:]
io.open(LT,"w",encoding="utf-8").write(t)
print("llms.txt done")

LF=os.path.join(PUB,"llms-full.txt")
lf=io.open(LF,encoding="utf-8").read() if os.path.exists(LF) else ""
def page_text(path):
    h=io.open(path,encoding="utf-8").read()
    art=re.search(r'<article class="servico-prose">(.*?)</article>',h,re.S)
    body=art.group(1) if art else ""
    body=re.sub(r'<aside.*?</aside>','',body,flags=re.S)
    body=re.sub(r'<[^>]+>','\n',body)
    return "\n".join(l.strip() for l in body.splitlines() if l.strip())
out=[]
for loc in LOCS:
    for slug in SLUGS:
        p=os.path.join(PUB,loc,"solucoes",slug+".html")
        h=io.open(p,encoding="utf-8").read()
        title=re.search(r'<title>([^<]*)</title>',h).group(1)
        h1=re.search(r'<h1>([^<]+)</h1>',h).group(1)
        out.append("---\n\n## %s\nSource: %s/%s/solucoes/%s.html\n\n# %s\n\n%s\n"%(title,SITE,loc,slug,h1,page_text(p)))
if '/en/solucoes/whatsapp-chatbot.html' not in lf:
    lf=lf.rstrip()+"\n\n"+"".join(out)+"\n"
    io.open(LF,"w",encoding="utf-8").write(lf)
    print("llms-full +%d secoes"%len(out))
else: print("llms-full ja tinha")
